// Autopilot Visualization — Fixed detection, movement, lane change, scope
let scene, camera, renderer, car, road, lanes = [];
let vehicles = [], pedestrians = [], trafficLights = [];
let roadOffset = 0;

// Car state
let currentRiskLevel = 0;
let currentSpeed = 0;
let targetSpeed = 60;
let maxSpeed = 80;
let currentAlertness = 100;
let carLanePosition = 0;       // -1 = left, 0 = center, 1 = right
let isChangingLane = false;
let laneChangeProgress = 0;
let targetLanePosition = 0;
let laneChangeStartX = 0;

// Shared detection state (module-level so updateAutopilotScene can read it)
let closestObstacleDistance = Infinity;
let obstacleAhead = false;
let vehicleClusters = [];

const LANE_WIDTH       = 3.5;
const SAFE_DIST        = 25;   // start slowing at 25 units ahead
const CRITICAL_DIST    = 10;   // emergency brake threshold
const SCAN_RANGE       = 50;   // how far ahead to scan
const LANE_CHANGE_SPD  = 0.03; // faster lane change (was 0.015)
const CAR_Z            = 5;    // car's fixed Z position
const VEHICLE_SPEED    = 0.15; // how fast other vehicles move toward car per frame
const MIN_LC_INTERVAL  = 2500; // ms between lane changes
let lastLaneChangeTime = 0;

// ─── Init ────────────────────────────────────────────────────────────────────

function initAutopilot() {
    const container = document.getElementById('autopilotCanvas');
    if (!container) return;

    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x0a0a1a);
    scene.fog = new THREE.Fog(0x0a0a1a, 60, 160);

    camera = new THREE.PerspectiveCamera(70, container.clientWidth / container.clientHeight, 0.1, 500);
    camera.position.set(0, 9, 18);
    camera.lookAt(0, 0, 0);

    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(container.clientWidth, container.clientHeight);
    container.appendChild(renderer.domElement);

    scene.add(new THREE.AmbientLight(0xffffff, 0.5));
    const sun = new THREE.DirectionalLight(0xffffff, 0.8);
    sun.position.set(10, 20, 10);
    scene.add(sun);

    createRoad();
    createCar();
    loadEnvironment();
    animate();

    window.addEventListener('resize', onWindowResize);
}

// ─── Road ────────────────────────────────────────────────────────────────────

function createRoad() {
    const road = new THREE.Mesh(
        new THREE.PlaneGeometry(22, 300),
        new THREE.MeshStandardMaterial({ color: 0x1a1a2e, roughness: 0.8 })
    );
    road.rotation.x = -Math.PI / 2;
    road.position.z = -80;
    scene.add(road);

    // Dashed centre lane markers
    for (let i = 0; i < 30; i++) {
        const dash = new THREE.Mesh(
            new THREE.BoxGeometry(0.25, 0.05, 3.5),
            new THREE.MeshBasicMaterial({ color: 0xffffff })
        );
        dash.position.set(0, 0.05, -i * 10);
        lanes.push(dash);
        scene.add(dash);
    }

    // Road edges
    const edgeMat = new THREE.MeshBasicMaterial({ color: 0xffdd00 });
    [-10.5, 10.5].forEach(x => {
        const edge = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.1, 300), edgeMat);
        edge.position.set(x, 0.05, -80);
        scene.add(edge);
    });

    // Lane dividers (left and right of centre)
    const divMat = new THREE.MeshBasicMaterial({ color: 0x888888 });
    [-3.5, 3.5].forEach(x => {
        for (let i = 0; i < 30; i++) {
            const div = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.05, 2), divMat);
            div.position.set(x, 0.05, -i * 10);
            scene.add(div);
        }
    });
}

// ─── Player Car ──────────────────────────────────────────────────────────────

function createCar() {
    const g = new THREE.Group();
    const bodyMat = new THREE.MeshStandardMaterial({ color: 0x4F46E5, metalness: 0.7, roughness: 0.3 });

    const body = new THREE.Mesh(new THREE.BoxGeometry(2, 0.9, 4), bodyMat);
    body.position.y = 0.5;
    g.add(body);

    const roof = new THREE.Mesh(new THREE.BoxGeometry(1.7, 0.75, 2.4), bodyMat);
    roof.position.set(0, 1.35, -0.2);
    g.add(roof);

    const wMat = new THREE.MeshStandardMaterial({ color: 0x111111 });
    [[-1.1, 0.35, 1.4], [1.1, 0.35, 1.4], [-1.1, 0.35, -1.4], [1.1, 0.35, -1.4]].forEach(p => {
        const w = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.28, 14), wMat);
        w.rotation.z = Math.PI / 2;
        w.position.set(...p);
        g.add(w);
    });

    // Headlights
    const hlMat = new THREE.MeshBasicMaterial({ color: 0xffffaa });
    [[-0.6, 0.5, 2.01], [0.6, 0.5, 2.01]].forEach(p => {
        const hl = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.2, 0.05), hlMat);
        hl.position.set(...p);
        g.add(hl);
    });

    const glow = new THREE.Mesh(
        new THREE.BoxGeometry(2.6, 1.4, 4.6),
        new THREE.MeshBasicMaterial({ color: 0x10B981, transparent: true, opacity: 0.25, depthWrite: false })
    );
    glow.position.y = 0.5;
    glow.name = 'carGlow';
    g.add(glow);

    g.position.set(0, 0, CAR_Z);
    car = g;
    scene.add(car);
}

// ─── Environment ─────────────────────────────────────────────────────────────

function loadEnvironment() {
    // Clear old objects
    vehicles.forEach(v => scene.remove(v));
    pedestrians.forEach(p => scene.remove(p));
    trafficLights.forEach(t => scene.remove(t));
    vehicles = []; pedestrians = []; trafficLights = [];

    fetch('/api/environment')
        .then(r => r.json())
        .then(data => {
            // Limit obstacle counts
            data.vehicles.slice(0, 3).forEach(d => {
                const v = makeVehicle(d);
                vehicles.push(v);
                scene.add(v);
            });
            data.pedestrians.slice(0, 1).forEach(d => {
                const p = makePedestrian(d);
                pedestrians.push(p);
                scene.add(p);
            });
            data.traffic_lights.slice(0, 2).forEach(d => {
                const t = makeTrafficLight(d);
                trafficLights.push(t);
                scene.add(t);
            });
        })
        .catch(e => console.warn('Environment fetch failed:', e));
}

function makeVehicle(data) {
    const g = new THREE.Group();
    const mat = new THREE.MeshStandardMaterial({ color: 0x22D3EE, emissive: 0x22D3EE, emissiveIntensity: 0.4 });

    const body = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.85, 3.2), mat);
    body.position.y = 0.45;
    g.add(body);

    const roof = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.6, 2), mat);
    roof.position.set(0, 1.15, 0);
    g.add(roof);

    // Marker beacon above vehicle
    const beacon = new THREE.Mesh(
        new THREE.SphereGeometry(0.4, 10, 10),
        new THREE.MeshBasicMaterial({ color: 0x22D3EE, transparent: true, opacity: 0.8 })
    );
    beacon.position.y = 2.2;
    g.add(beacon);

    // Place vehicles AHEAD of the car (negative Z = further ahead in scene)
    // Spawn range: -20 to -SCAN_RANGE so they're always ahead, never behind
    const spawnZ = -(20 + Math.random() * (SCAN_RANGE - 20)) + CAR_Z;
    const laneX = (Math.floor(Math.random() * 3) - 1) * LANE_WIDTH;
    g.position.set(laneX, 0, spawnZ);
    g.userData = { type: 'vehicle', baseSpeed: 0.08 + Math.random() * 0.1 };
    return g;
}

function makePedestrian(data) {
    const g = new THREE.Group();
    const mat = new THREE.MeshStandardMaterial({ color: 0xF59E0B, emissive: 0xF59E0B, emissiveIntensity: 0.4 });

    const body = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 1.5, 8), mat);
    body.position.y = 0.75;
    g.add(body);

    const head = new THREE.Mesh(new THREE.SphereGeometry(0.28, 8, 8), mat);
    head.position.y = 1.8;
    g.add(head);

    const beacon = new THREE.Mesh(
        new THREE.ConeGeometry(0.4, 0.8, 6),
        new THREE.MeshBasicMaterial({ color: 0xF59E0B, transparent: true, opacity: 0.7 })
    );
    beacon.position.y = 2.6;
    g.add(beacon);

    const spawnZ = -(15 + Math.random() * 25) + CAR_Z;
    const sideX = (Math.random() > 0.5 ? 1 : -1) * (3 + Math.random() * 5);
    g.position.set(sideX, 0, spawnZ);
    g.userData = { type: 'pedestrian' };
    return g;
}

function makeTrafficLight(data) {
    const g = new THREE.Group();

    const pole = new THREE.Mesh(
        new THREE.CylinderGeometry(0.1, 0.1, 5, 8),
        new THREE.MeshStandardMaterial({ color: 0x444444 })
    );
    pole.position.y = 2.5;
    g.add(pole);

    const box = new THREE.Mesh(
        new THREE.BoxGeometry(0.6, 1.8, 0.35),
        new THREE.MeshStandardMaterial({ color: 0x111111 })
    );
    box.position.y = 5.5;
    g.add(box);

    const state = data.state || 'green';
    const col = state === 'red' ? 0xEF4444 : state === 'yellow' ? 0xF59E0B : 0x10B981;
    const bulb = new THREE.Mesh(
        new THREE.SphereGeometry(0.28, 12, 12),
        new THREE.MeshBasicMaterial({ color: col })
    );
    bulb.position.y = 5.5;
    g.add(bulb);

    const glowMesh = new THREE.Mesh(
        new THREE.SphereGeometry(0.5, 12, 12),
        new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.3, depthWrite: false })
    );
    glowMesh.position.y = 5.5;
    g.add(glowMesh);

    const spawnZ = -(20 + Math.random() * 30) + CAR_Z;
    const sideX = (Math.random() > 0.5 ? 1 : -1) * 9;
    g.position.set(sideX, 0, spawnZ);
    g.userData = { type: 'trafficLight', state };
    return g;
}

// ─── Animation Loop ───────────────────────────────────────────────────────────

function animate() {
    requestAnimationFrame(animate);

    const speedFactor = currentSpeed / 60;

    // Scroll road dashes toward camera (positive Z direction)
    roadOffset += 0.45 * speedFactor;
    lanes.forEach((dash, i) => {
        // Move dashes toward camera
        dash.position.z = (CAR_Z - 5) - ((i * 10 - roadOffset) % 300);
    });

    // Move all traffic objects TOWARD the car (increasing Z)
    // This simulates the car driving forward
    vehicles.forEach(v => {
        v.position.z += VEHICLE_SPEED + speedFactor * 0.2;

        // Respawn far ahead when they pass the car
        if (v.position.z > CAR_Z + 8) {
            v.position.z = CAR_Z - SCAN_RANGE - 5 - Math.random() * 20;
            v.position.x = (Math.floor(Math.random() * 3) - 1) * LANE_WIDTH;
        }
    });

    pedestrians.forEach(p => {
        p.position.z += 0.05 + speedFactor * 0.1;
        if (p.position.z > CAR_Z + 5) {
            p.position.z = CAR_Z - 30 - Math.random() * 20;
            p.position.x = (Math.random() > 0.5 ? 1 : -1) * (3 + Math.random() * 5);
        }
    });

    trafficLights.forEach(t => {
        t.position.z += speedFactor * 0.25;
        if (t.position.z > CAR_Z + 10) {
            t.position.z = CAR_Z - 40 - Math.random() * 20;
        }
        // Pulse glow
        const glowMesh = t.children[3];
        if (glowMesh) glowMesh.material.opacity = 0.2 + Math.sin(Date.now() * 0.004) * 0.15;
    });

    // Run detection & behavior every frame
    runDetectionAndBehavior();

    // Smooth car lateral movement
    if (car) {
        if (isChangingLane) {
            doLaneChange();
        } else {
            const tx = carLanePosition * LANE_WIDTH;
            car.position.x += (tx - car.position.x) * 0.08;
        }

        const glow = car.getObjectByName('carGlow');
        if (glow) glow.material.opacity = 0.15 + Math.sin(Date.now() * 0.003) * 0.1;
    }

    renderer.render(scene, camera);
}

// ─── Detection & Behavior ─────────────────────────────────────────────────────

function runDetectionAndBehavior() {
    if (!car) return;

    // Use actual car X for detection (accounts for mid-lane-change position)
    const carX = car.position.x;
    const carZ = car.position.z; // always CAR_Z but use variable for clarity

    closestObstacleDistance = Infinity;
    obstacleAhead = false;
    let obstacleType = null;
    let obstacleInLane = false;

    // ── Vehicles ──
    vehicles.forEach(v => {
        // Object is AHEAD if its Z is LESS than car Z (further from camera)
        const dz = carZ - v.position.z;   // positive = object is ahead
        const dx = Math.abs(carX - v.position.x);

        if (dz > 0 && dz < SCAN_RANGE) {
            const inLane = dx < LANE_WIDTH * 0.65;
            if (inLane && dz < closestObstacleDistance) {
                closestObstacleDistance = dz;
                obstacleType = 'vehicle';
                obstacleInLane = true;
            }
        }
    });

    // ── Pedestrians ──
    pedestrians.forEach(p => {
        const dz = carZ - p.position.z;
        const dx = Math.abs(carX - p.position.x);

        if (dz > 0 && dz < SCAN_RANGE * 0.7) {
            const inLane = dx < LANE_WIDTH * 0.7;
            if (inLane && dz < closestObstacleDistance) {
                closestObstacleDistance = dz;
                obstacleType = 'pedestrian';
                obstacleInLane = true;
            }
        }
    });

    // ── Red lights ──
    trafficLights.forEach(t => {
        if (t.userData.state !== 'red') return;
        const dz = carZ - t.position.z;
        if (dz > 0 && dz < SCAN_RANGE) {
            if (dz < closestObstacleDistance) {
                closestObstacleDistance = dz;
                obstacleType = 'red_light';
                obstacleInLane = false; // red lights don't trigger lane change
            }
        }
    });

    obstacleAhead = obstacleInLane && closestObstacleDistance < SAFE_DIST;

    // ── Lane change decision ──
    const now = Date.now();
    if (obstacleInLane &&
        !isChangingLane &&
        closestObstacleDistance < SAFE_DIST &&
        obstacleType !== 'red_light' &&
        now - lastLaneChangeTime > MIN_LC_INTERVAL) {
        pickAndChangeLane(carX, carZ);
        lastLaneChangeTime = now;
    }

    // ── Speed control ──
    adjustSpeed(closestObstacleDistance, obstacleType, obstacleInLane);
    currentSpeed = Math.max(0, currentSpeed + (currentSpeed < targetSpeed ? 0.6 : (targetSpeed === 0 ? -3.0 : -1.0)));
    currentSpeed = Math.min(currentSpeed, targetSpeed);

    // ── Cluster detection ──
    detectClusters();

    // ── Alerts ──
    if (isChangingLane) {
        showAlert('🔄 Changing lane — obstacle ahead', 'warning');
    } else if (obstacleInLane && closestObstacleDistance < CRITICAL_DIST) {
        showAlert('🛑 Obstacle very close! Braking hard', 'danger');
    } else if (obstacleInLane && closestObstacleDistance < SAFE_DIST) {
        showAlert('⚡ Obstacle ahead — slowing down', 'warning');
    } else if (obstacleType === 'red_light' && closestObstacleDistance < SAFE_DIST) {
        showAlert('🚦 Red light ahead — stopping', 'danger');
    } else if (vehicleClusters.length > 0) {
        showAlert('🚗 Traffic cluster detected', 'info');
    }

    if (currentAlertness < 50) showAlert('😴 Driver fatigue — take a break!', 'danger');
}

// ─── Lane Change ──────────────────────────────────────────────────────────────

function pickAndChangeLane(carX, carZ) {
    const lanes = [-1, 0, 1];
    let bestLane = null;
    let bestScore = -Infinity;

    lanes.forEach(lane => {
        if (lane === carLanePosition) return;

        const laneX = lane * LANE_WIDTH;
        let score = 100;

        // Penalise for vehicles in this lane within scan range
        vehicles.forEach(v => {
            const dz = carZ - v.position.z;
            const dx = Math.abs(laneX - v.position.x);
            if (dx < LANE_WIDTH * 0.65) {
                if (dz > 0 && dz < SCAN_RANGE) score -= (SCAN_RANGE - dz) * 2; // ahead
                if (dz < 0 && dz > -12)        score -= 80;                      // right behind
            }
        });

        pedestrians.forEach(p => {
            const dz = carZ - p.position.z;
            const dx = Math.abs(laneX - p.position.x);
            if (dx < LANE_WIDTH * 0.7 && dz > 0 && dz < SCAN_RANGE * 0.7) score -= 60;
        });

        if (score > bestScore) {
            bestScore = score;
            bestLane = lane;
        }
    });

    // Only change if the best lane is meaningfully better (score > 20)
    if (bestLane !== null && bestScore > 20) {
        targetLanePosition = bestLane;
        laneChangeStartX = car.position.x;
        isChangingLane = true;
        laneChangeProgress = 0;
    }
}

function doLaneChange() {
    laneChangeProgress = Math.min(1, laneChangeProgress + LANE_CHANGE_SPD);

    const endX = targetLanePosition * LANE_WIDTH;
    car.position.x = laneChangeStartX + (endX - laneChangeStartX) * easeInOut(laneChangeProgress);

    if (laneChangeProgress >= 1) {
        carLanePosition = targetLanePosition;
        isChangingLane = false;
        laneChangeProgress = 0;
    }
}

function easeInOut(t) {
    return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
}

// ─── Speed Control ────────────────────────────────────────────────────────────

function adjustSpeed(dist, type, inLane) {
    maxSpeed = currentRiskLevel === 2 ? 40 : currentRiskLevel === 1 ? 60 : 80;
    if (currentAlertness < 50) maxSpeed = Math.min(maxSpeed, 30);
    else if (currentAlertness < 70) maxSpeed = Math.min(maxSpeed, 50);

    if (type === 'red_light' && dist < SAFE_DIST) {
        targetSpeed = dist < 8 ? 0 : maxSpeed * (dist / SAFE_DIST) * 0.3;
    } else if (inLane) {
        if (isChangingLane) {
            targetSpeed = Math.min(55, maxSpeed * 0.75);
        } else if (dist < CRITICAL_DIST) {
            targetSpeed = 0;
        } else if (dist < SAFE_DIST * 0.5) {
            targetSpeed = Math.min(25, maxSpeed * 0.35);
        } else if (dist < SAFE_DIST) {
            targetSpeed = Math.min(45, maxSpeed * 0.6);
        } else {
            targetSpeed = maxSpeed * 0.85;
        }
    } else {
        targetSpeed = maxSpeed;
    }
}

// ─── Cluster Detection ────────────────────────────────────────────────────────

function detectClusters() {
    vehicleClusters = [];
    const seen = new Set();

    vehicles.forEach((v, i) => {
        if (seen.has(i)) return;
        const cluster = [v];
        seen.add(i);

        vehicles.forEach((u, j) => {
            if (seen.has(j)) return;
            const d = Math.hypot(v.position.x - u.position.x, v.position.z - u.position.z);
            if (d < 12) { cluster.push(u); seen.add(j); }
        });

        if (cluster.length > 1) vehicleClusters.push(cluster);
    });
}

// ─── Glow / Risk ─────────────────────────────────────────────────────────────

function updateCarGlow(riskLevel) {
    if (!car) return;
    currentRiskLevel = riskLevel;

    const glow = car.getObjectByName('carGlow');
    if (!glow) return;

    const col = riskLevel === 2 ? 0xEF4444 : riskLevel === 1 ? 0xF59E0B : 0x10B981;
    glow.material.color.setHex(col);

    lanes.forEach(d => d.material.color.setHex(
        riskLevel === 2 ? 0xEF4444 : riskLevel === 1 ? 0xF59E0B : 0xffffff
    ));
}

// ─── Alert Banner ─────────────────────────────────────────────────────────────

let _alertTimeout = null;
function showAlert(msg, type) {
    let el = document.querySelector('.ap-alert');
    if (el && el.dataset.msg === msg) return; // same message, skip
    if (el) el.remove();
    if (_alertTimeout) clearTimeout(_alertTimeout);

    const bg = type === 'danger' ? 'rgba(239,68,68,0.95)'
             : type === 'warning' ? 'rgba(245,158,11,0.95)'
             : 'rgba(34,211,238,0.95)';

    el = document.createElement('div');
    el.className = 'ap-alert';
    el.dataset.msg = msg;
    el.textContent = msg;
    el.style.cssText = `
        position:fixed;top:110px;left:50%;transform:translateX(-50%);
        background:${bg};color:#fff;padding:.75rem 1.75rem;
        border-radius:10px;font-size:1rem;font-weight:600;
        z-index:9999;box-shadow:0 6px 24px rgba(0,0,0,.35);
        pointer-events:none;white-space:nowrap;
    `;
    document.body.appendChild(el);

    _alertTimeout = setTimeout(() => { if (el.parentNode) el.remove(); }, 2800);
}

// ─── External update (called from dashboard.html) ────────────────────────────

function updateAutopilotScene(data) {
    if (!data) return;

    updateCarGlow(data.risk.level);
    currentAlertness = data.driver.alertness || 100;

    const speedEl = document.getElementById('speedDisplay');
    if (speedEl) speedEl.textContent = Math.round(currentSpeed);

    let mode = 'Normal Mode';
    if (isChangingLane)                              mode = '🔄 Lane Change';
    else if (vehicleClusters.length > 1)             mode = '🚦 Heavy Traffic';
    else if (currentRiskLevel === 2 || currentAlertness < 50) mode = '⚠️ Caution Mode';
    else if (obstacleAhead)                          mode = '🚗 Adaptive Cruise';

    const modeEl = document.getElementById('modeDisplay');
    if (modeEl) modeEl.textContent = mode;
}

// ─── Resize ───────────────────────────────────────────────────────────────────

function onWindowResize() {
    const c = document.getElementById('autopilotCanvas');
    if (!c || !camera || !renderer) return;
    camera.aspect = c.clientWidth / c.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(c.clientWidth, c.clientHeight);
}

// ─── Boot ─────────────────────────────────────────────────────────────────────

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAutopilot);
} else {
    initAutopilot();
}

// Refresh environment objects every 12 seconds
setInterval(loadEnvironment, 12000);
