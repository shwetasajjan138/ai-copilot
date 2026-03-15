"""
Central database module for AI Co-Pilot.
Single SQLite file: ai_copilot.db
Tables:
  - users              : authentication
  - driving_sessions   : each monitoring session
  - drowsiness_alerts  : every drowsiness event
  - risk_events        : high/medium risk snapshots
  - trip_history       : planned trips
"""

import sqlite3
import hashlib
from datetime import datetime
from contextlib import contextmanager

DB_PATH = 'ai_copilot.db'


# ─── Connection helper ────────────────────────────────────────────────────────

@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row          # rows behave like dicts
    conn.execute("PRAGMA journal_mode=WAL") # safe for concurrent Flask threads
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


# ─── Schema ───────────────────────────────────────────────────────────────────

def init_db():
    """Create all tables if they don't exist. Safe to call on every startup."""
    with get_conn() as conn:
        conn.executescript("""
            -- Users (authentication)
            CREATE TABLE IF NOT EXISTS users (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                username    TEXT    UNIQUE NOT NULL,
                password    TEXT    NOT NULL,
                created_at  TEXT    DEFAULT (datetime('now'))
            );

            -- Driving sessions (one row per monitoring start/stop)
            CREATE TABLE IF NOT EXISTS driving_sessions (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                started_at      TEXT    NOT NULL DEFAULT (datetime('now')),
                ended_at        TEXT,
                location        TEXT,
                total_distance  REAL    DEFAULT 0,
                avg_speed       REAL    DEFAULT 0,
                avg_alertness   REAL    DEFAULT 100,
                avg_risk_score  REAL    DEFAULT 0,
                max_risk_level  INTEGER DEFAULT 0,
                alert_count     INTEGER DEFAULT 0
            );

            -- Drowsiness alerts (one row per triggered alert)
            CREATE TABLE IF NOT EXISTS drowsiness_alerts (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id      INTEGER REFERENCES driving_sessions(id),
                timestamp       TEXT    NOT NULL DEFAULT (datetime('now')),
                alert_level     INTEGER NOT NULL,   -- 1-10
                severity        TEXT    NOT NULL,   -- MILD / MODERATE / SEVERE
                ear_value       REAL,               -- Eye Aspect Ratio at time of alert
                mar_value       REAL,               -- Mouth Aspect Ratio
                alertness_score REAL,
                consecutive_frames INTEGER,
                siren_triggered INTEGER DEFAULT 0,  -- 0/1 boolean
                location        TEXT,
                action_taken    TEXT                -- voice / siren / none
            );

            -- Risk events (medium or high risk snapshots)
            CREATE TABLE IF NOT EXISTS risk_events (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id      INTEGER REFERENCES driving_sessions(id),
                timestamp       TEXT    NOT NULL DEFAULT (datetime('now')),
                risk_level      INTEGER NOT NULL,   -- 1 = medium, 2 = high
                risk_score      REAL    NOT NULL,
                risk_factors    TEXT,               -- JSON array as string
                speed           REAL,
                weather         TEXT,
                traffic_level   TEXT,
                location        TEXT
            );

            -- Trip history (planned trips)
            CREATE TABLE IF NOT EXISTS trip_history (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                planned_at      TEXT    NOT NULL DEFAULT (datetime('now')),
                mode            TEXT    NOT NULL,   -- solo / family / group
                from_city       TEXT    NOT NULL,
                to_city         TEXT    NOT NULL,
                travel_date     TEXT,
                distance_km     REAL,
                duration        TEXT,
                total_people    INTEGER DEFAULT 1,
                total_cars      INTEGER DEFAULT 1,
                fuel_cost       REAL    DEFAULT 0,
                toll_cost       REAL    DEFAULT 0,
                food_cost       REAL    DEFAULT 0,
                total_cost      REAL    DEFAULT 0
            );

            -- Intoxication / head-sway events
            CREATE TABLE IF NOT EXISTS intoxication_events (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id      INTEGER REFERENCES driving_sessions(id),
                timestamp       TEXT    NOT NULL DEFAULT (datetime('now')),
                intox_level     INTEGER NOT NULL,   -- 1=possible 2=likely 3=high
                intox_label     TEXT    NOT NULL,
                sway_score      REAL    NOT NULL,
                sway_reversals  INTEGER,
                alertness_score REAL,
                location        TEXT
            );
        """)
    print("✅ Database initialised — ai_copilot.db")


# ─── Users ────────────────────────────────────────────────────────────────────

def _hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def create_user(username: str, password: str) -> bool:
    try:
        with get_conn() as conn:
            conn.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, _hash(password))
            )
        return True
    except sqlite3.IntegrityError:
        return False

def check_user(username: str, password: str) -> bool:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE username=? AND password=?",
            (username, _hash(password))
        ).fetchone()
    return row is not None


# ─── Driving sessions ─────────────────────────────────────────────────────────

def start_session(location: str = None) -> int:
    """Open a new driving session and return its id."""
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO driving_sessions (location) VALUES (?)",
            (location,)
        )
        return cur.lastrowid

def end_session(session_id: int, stats: dict):
    """Close a session with aggregated stats."""
    with get_conn() as conn:
        conn.execute("""
            UPDATE driving_sessions
            SET ended_at=datetime('now'),
                avg_speed=:avg_speed,
                avg_alertness=:avg_alertness,
                avg_risk_score=:avg_risk_score,
                max_risk_level=:max_risk_level,
                alert_count=:alert_count
            WHERE id=:id
        """, {**stats, 'id': session_id})

def get_sessions(limit: int = 50) -> list:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM driving_sessions ORDER BY started_at DESC LIMIT ?",
            (limit,)
        ).fetchall()
    return [dict(r) for r in rows]


# ─── Drowsiness alerts ────────────────────────────────────────────────────────

def save_drowsiness_alert(data: dict) -> int:
    """
    Insert one drowsiness alert row.
    data keys: session_id, alert_level, severity, ear_value, mar_value,
               alertness_score, consecutive_frames, siren_triggered,
               location, action_taken
    """
    with get_conn() as conn:
        cur = conn.execute("""
            INSERT INTO drowsiness_alerts
                (session_id, alert_level, severity, ear_value, mar_value,
                 alertness_score, consecutive_frames, siren_triggered,
                 location, action_taken)
            VALUES
                (:session_id, :alert_level, :severity, :ear_value, :mar_value,
                 :alertness_score, :consecutive_frames, :siren_triggered,
                 :location, :action_taken)
        """, {
            'session_id':         data.get('session_id'),
            'alert_level':        data.get('alert_level', 0),
            'severity':           data.get('severity', 'MILD'),
            'ear_value':          data.get('ear_value'),
            'mar_value':          data.get('mar_value'),
            'alertness_score':    data.get('alertness_score'),
            'consecutive_frames': data.get('consecutive_frames'),
            'siren_triggered':    1 if data.get('siren_triggered') else 0,
            'location':           data.get('location'),
            'action_taken':       data.get('action_taken', 'none'),
        })
        return cur.lastrowid

def get_drowsiness_alerts(session_id: int = None, limit: int = 100) -> list:
    with get_conn() as conn:
        if session_id:
            rows = conn.execute(
                "SELECT * FROM drowsiness_alerts WHERE session_id=? ORDER BY timestamp DESC LIMIT ?",
                (session_id, limit)
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM drowsiness_alerts ORDER BY timestamp DESC LIMIT ?",
                (limit,)
            ).fetchall()
    return [dict(r) for r in rows]

def get_drowsiness_summary() -> dict:
    """Aggregate stats used by the reports page."""
    with get_conn() as conn:
        total = conn.execute("SELECT COUNT(*) FROM drowsiness_alerts").fetchone()[0]
        by_severity = conn.execute("""
            SELECT severity, COUNT(*) as cnt
            FROM drowsiness_alerts GROUP BY severity
        """).fetchall()
        siren_count = conn.execute(
            "SELECT COUNT(*) FROM drowsiness_alerts WHERE siren_triggered=1"
        ).fetchone()[0]
        recent = conn.execute("""
            SELECT timestamp, severity, alert_level, ear_value, alertness_score, action_taken
            FROM drowsiness_alerts
            ORDER BY timestamp DESC LIMIT 20
        """).fetchall()
        daily = conn.execute("""
            SELECT date(timestamp) as day, COUNT(*) as cnt
            FROM drowsiness_alerts
            GROUP BY day ORDER BY day DESC LIMIT 7
        """).fetchall()

    return {
        'total_alerts':  total,
        'siren_count':   siren_count,
        'by_severity':   {r['severity']: r['cnt'] for r in by_severity},
        'recent_alerts': [dict(r) for r in recent],
        'daily_counts':  [dict(r) for r in daily],
    }


# ─── Risk events ──────────────────────────────────────────────────────────────

def save_risk_event(data: dict) -> int:
    import json
    with get_conn() as conn:
        cur = conn.execute("""
            INSERT INTO risk_events
                (session_id, risk_level, risk_score, risk_factors,
                 speed, weather, traffic_level, location)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get('session_id'),
            data.get('risk_level', 1),
            data.get('risk_score', 0),
            json.dumps(data.get('risk_factors', [])),
            data.get('speed'),
            data.get('weather'),
            data.get('traffic_level'),
            data.get('location'),
        ))
        return cur.lastrowid

def get_risk_summary() -> dict:
    with get_conn() as conn:
        total = conn.execute("SELECT COUNT(*) FROM risk_events").fetchone()[0]
        by_level = conn.execute("""
            SELECT risk_level, COUNT(*) as cnt FROM risk_events GROUP BY risk_level
        """).fetchall()
        avg_score = conn.execute(
            "SELECT AVG(risk_score) FROM risk_events"
        ).fetchone()[0] or 0
        daily = conn.execute("""
            SELECT date(timestamp) as day, AVG(risk_score) as avg_score
            FROM risk_events GROUP BY day ORDER BY day DESC LIMIT 7
        """).fetchall()
    return {
        'total_events': total,
        'by_level':     {r['risk_level']: r['cnt'] for r in by_level},
        'avg_score':    round(avg_score, 1),
        'daily_avg':    [dict(r) for r in daily],
    }


# ─── Trip history ─────────────────────────────────────────────────────────────

def save_trip(data: dict) -> int:
    with get_conn() as conn:
        cur = conn.execute("""
            INSERT INTO trip_history
                (mode, from_city, to_city, travel_date, distance_km, duration,
                 total_people, total_cars, fuel_cost, toll_cost, food_cost, total_cost)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get('mode', 'solo'),
            data.get('from_city', ''),
            data.get('to_city', ''),
            data.get('travel_date'),
            data.get('distance_km', 0),
            data.get('duration', ''),
            data.get('total_people', 1),
            data.get('total_cars', 1),
            data.get('fuel_cost', 0),
            data.get('toll_cost', 0),
            data.get('food_cost', 0),
            data.get('total_cost', 0),
        ))
        return cur.lastrowid

def get_trip_history(limit: int = 20) -> list:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM trip_history ORDER BY planned_at DESC LIMIT ?",
            (limit,)
        ).fetchall()
    return [dict(r) for r in rows]

def get_trip_summary() -> dict:
    with get_conn() as conn:
        total_trips = conn.execute("SELECT COUNT(*) FROM trip_history").fetchone()[0]
        total_km    = conn.execute("SELECT SUM(distance_km) FROM trip_history").fetchone()[0] or 0
        total_cost  = conn.execute("SELECT SUM(total_cost) FROM trip_history").fetchone()[0] or 0
        by_mode     = conn.execute("""
            SELECT mode, COUNT(*) as cnt FROM trip_history GROUP BY mode
        """).fetchall()
    return {
        'total_trips': total_trips,
        'total_km':    round(total_km, 1),
        'total_cost':  round(total_cost, 1),
        'by_mode':     {r['mode']: r['cnt'] for r in by_mode},
    }


# ─── Intoxication events ──────────────────────────────────────────────────────

def save_intoxication_event(data: dict) -> int:
    with get_conn() as conn:
        cur = conn.execute("""
            INSERT INTO intoxication_events
                (session_id, intox_level, intox_label, sway_score,
                 sway_reversals, alertness_score, location)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get('session_id'),
            data.get('intox_level', 1),
            data.get('intox_label', ''),
            data.get('sway_score', 0),
            data.get('sway_reversals', 0),
            data.get('alertness_score'),
            data.get('location'),
        ))
        return cur.lastrowid

def get_intoxication_summary() -> dict:
    with get_conn() as conn:
        total    = conn.execute("SELECT COUNT(*) FROM intoxication_events").fetchone()[0]
        by_level = conn.execute("""
            SELECT intox_level, COUNT(*) as cnt
            FROM intoxication_events GROUP BY intox_level
        """).fetchall()
        recent   = conn.execute("""
            SELECT timestamp, intox_level, intox_label, sway_score, alertness_score
            FROM intoxication_events ORDER BY timestamp DESC LIMIT 20
        """).fetchall()
    return {
        'total_events': total,
        'by_level':     {r['intox_level']: r['cnt'] for r in by_level},
        'recent':       [dict(r) for r in recent],
    }


# ─── Reports combined ─────────────────────────────────────────────────────────

def get_full_report() -> dict:
    """Single call that returns everything the reports page needs."""
    return {
        'drowsiness':   get_drowsiness_summary(),
        'risk':         get_risk_summary(),
        'trips':        get_trip_summary(),
        'sessions':     get_sessions(limit=10),
        'intoxication': get_intoxication_summary(),
    }
