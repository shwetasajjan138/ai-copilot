// Global state
let isMonitoring = false;
let updateInterval = null;

// Utility functions
function formatNumber(num, decimals = 1) {
    return Number(num).toFixed(decimals);
}

function getRiskColor(level) {
    switch(level) {
        case 0: return '#10B981'; // Green
        case 1: return '#F59E0B'; // Yellow
        case 2: return '#EF4444'; // Red
        default: return '#94A3B8';
    }
}

function getRiskLabel(level) {
    switch(level) {
        case 0: return 'Low Risk';
        case 1: return 'Medium Risk';
        case 2: return 'High Risk';
        default: return 'Unknown';
    }
}

// Alert system
class AlertManager {
    constructor() {
        this.alerts = [];
        this.maxAlerts = 5;
    }

    addAlert(type, title, message) {
        const alert = {
            id: Date.now(),
            type,
            title,
            message,
            timestamp: new Date()
        };

        this.alerts.unshift(alert);
        if (this.alerts.length > this.maxAlerts) {
            this.alerts.pop();
        }

        this.render();
        this.playSound(type);
    }

    render() {
        const container = document.getElementById('aiAlerts');
        if (!container) return;

        container.innerHTML = this.alerts.map(alert => `
            <div class="ai-alert ai-alert-${alert.type}">
                <div class="ai-alert-title">${alert.title}</div>
                <div class="ai-alert-message">${alert.message}</div>
            </div>
        `).join('');
    }

    playSound(type) {
        // Optional: Add sound alerts
        if (type === 'danger') {
            // Play warning sound
        }
    }
}

const alertManager = new AlertManager();

// Voice Assistant
class VoiceAssistant {
    constructor() {
        this.recognition = null;
        this.synthesis = window.speechSynthesis;
        this.isListening = false;

        if ('webkitSpeechRecognition' in window) {
            this.recognition = new webkitSpeechRecognition();
            this.recognition.continuous = false;
            this.recognition.lang = 'en-US';
            this.recognition.interimResults = false;

            this.recognition.onresult = (event) => {
                const command = event.results[0][0].transcript.toLowerCase();
                this.handleCommand(command);
            };

            this.recognition.onerror = (event) => {
                console.error('Speech recognition error:', event.error);
                this.isListening = false;
            };

            this.recognition.onend = () => {
                this.isListening = false;
            };
        }
    }

    startListening() {
        if (this.recognition && !this.isListening) {
            this.recognition.start();
            this.isListening = true;
            this.speak('Listening');
        }
    }

    handleCommand(command) {
        console.log('Voice command:', command);

        if (command.includes('start monitoring')) {
            this.speak('Monitoring started. Drive safely.');
        } else if (command.includes('stop monitoring')) {
            this.speak('Monitoring stopped.');
        } else if (command.includes('status')) {
            this.speak('All systems operational. Drive safely.');
        } else if (command.includes('help')) {
            this.speak('You can say: start monitoring, stop monitoring, or status.');
        } else {
            this.speak('Command not recognized. Say help for available commands.');
        }
    }

    speak(text) {
        if (this.synthesis) {
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.rate = 1.0;
            utterance.pitch = 1.0;
            utterance.volume = 1.0;
            this.synthesis.speak(utterance);
        }
    }
}

const voiceAssistant = new VoiceAssistant();

function toggleVoiceAssistant() {
    voiceAssistant.startListening();
}

// Data fetching
async function fetchDashboardData(city = 'Hubli') {
    try {
        const response = await fetch(`/api/data?city=${city}`);
        if (!response.ok) throw new Error('Failed to fetch data');
        return await response.json();
    } catch (error) {
        console.error('Error fetching data:', error);
        return null;
    }
}

async function fetchEnvironmentData() {
    try {
        const response = await fetch('/api/environment');
        if (!response.ok) throw new Error('Failed to fetch environment data');
        return await response.json();
    } catch (error) {
        console.error('Error fetching environment:', error);
        return null;
    }
}

// Update UI elements
function updateMetrics(data) {
    if (!data) return;

    // Speed
    const speedEl = document.getElementById('speed');
    if (speedEl) speedEl.textContent = `${formatNumber(data.driving.speed)} km/h`;

    const speedDisplayEl = document.getElementById('speedDisplay');
    if (speedDisplayEl) speedDisplayEl.textContent = Math.round(data.driving.speed);

    // Weather
    const weatherEl = document.getElementById('weather');
    if (weatherEl) weatherEl.textContent = data.driving.weather;

    // Temperature
    const tempEl = document.getElementById('temperature');
    if (tempEl) tempEl.textContent = `${formatNumber(data.driving.temperature)}°C`;

    // Traffic
    const trafficEl = document.getElementById('traffic');
    if (trafficEl) trafficEl.textContent = data.driving.traffic_level;

    // Alertness
    const alertnessEl = document.getElementById('alertness');
    if (alertnessEl) alertnessEl.textContent = `${formatNumber(data.driver.alertness)}%`;

    // Risk Score
    const riskScoreEl = document.getElementById('riskScore');
    if (riskScoreEl) riskScoreEl.textContent = formatNumber(data.risk.score);

    // Mode
    const modeEl = document.getElementById('modeDisplay');
    if (modeEl) modeEl.textContent = data.suggested_mode;

    // Update risk card color
    const riskCard = document.getElementById('riskCard');
    if (riskCard) {
        riskCard.style.borderColor = getRiskColor(data.risk.level);
    }
}

function updateAlerts(data) {
    if (!data) return;

    // Clear existing alerts
    alertManager.alerts = [];

    // Add new alerts based on data
    if (data.driver.fatigue_detected) {
        alertManager.addAlert('danger', 'Driver Drowsy', 'Please pull over and rest immediately');
    }

    if (data.driver.eyes_closed) {
        alertManager.addAlert('warning', 'Eyes Closed', 'Keep your eyes on the road');
    }

    if (data.risk.level === 2) {
        alertManager.addAlert('danger', 'High Risk Detected', data.risk.factors.join(', '));
    } else if (data.risk.level === 1) {
        alertManager.addAlert('warning', 'Medium Risk', data.risk.factors.join(', '));
    }

    // Add recommendations
    data.recommendations.forEach(rec => {
        const type = rec.includes('⚠️') ? 'danger' : rec.includes('⚡') ? 'warning' : 'info';
        alertManager.addAlert(type, 'Recommendation', rec);
    });
}

// Initialize page-specific functionality
function initPage() {
    const path = window.location.pathname;

    if (path === '/dashboard') {
        initDashboard();
    } else if (path === '/detection') {
        initDetection();
    } else if (path === '/reports') {
        initReports();
    }
}

function initDashboard() {
    console.log('Dashboard initialized');
    // Dashboard-specific initialization handled in dashboard.html
}

function initDetection() {
    console.log('Detection page initialized');
    // Detection-specific initialization handled in detection.html
}

function initReports() {
    console.log('Reports page initialized');
    // Reports-specific initialization handled in reports.html
}

// Highlight active nav link
function highlightActiveNav() {
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');

    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.style.color = 'var(--primary)';
        }
    });
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    highlightActiveNav();
    initPage();
});

// Export functions for use in other scripts
window.alertManager = alertManager;
window.voiceAssistant = voiceAssistant;
window.fetchDashboardData = fetchDashboardData;
window.fetchEnvironmentData = fetchEnvironmentData;
window.updateMetrics = updateMetrics;
window.updateAlerts = updateAlerts;
