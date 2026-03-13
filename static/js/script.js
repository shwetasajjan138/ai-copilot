// Global state
let isMonitoring = false;
let updateInterval = null;
let currentCity = 'Hubballi';  // Default city

// Make currentCity accessible globally
window.currentCity = currentCity;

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

        // Fetch current data for intelligent responses
        fetch(`/api/data?city=${window.currentDistrict || 'Hubballi'}`)
            .then(res => {
                console.log('Voice API response status:', res.status);
                if (!res.ok) {
                    throw new Error(`HTTP error! status: ${res.status}`);
                }
                return res.json();
            })
            .then(data => {
                console.log('Voice API data received:', data);
                const response = this.processCommand(command, data);
                console.log('Voice response:', response);
                this.speak(response);
            })
            .catch(err => {
                console.error('Error fetching data for voice command:', err);
                const fallbackResponse = this.processFallbackCommand(command);
                console.log('Voice fallback response:', fallbackResponse);
                this.speak(fallbackResponse);
            });
    }

    processCommand(command, data) {
        try {
            // Normalize command
            const cmd = command.toLowerCase().trim();

            // Start/Stop monitoring
            if (cmd.includes('start monitoring') || cmd.includes('start monitor')) {
                return 'Monitoring started. Drive safely.';
            }
            
            if (cmd.includes('stop monitoring') || cmd.includes('stop monitor')) {
                return 'Monitoring stopped.';
            }

            // Risk score queries
            if (cmd.includes('risk score') || cmd.includes('risk level') || (cmd.includes('what') && cmd.includes('risk')) || cmd.includes('current risk')) {
                const riskScore = Math.round(data.risk.score);
                const riskLevel = getRiskLabel(data.risk.level);
                const condition = data.risk.level === 0 ? 'safe' : data.risk.level === 1 ? 'moderate' : 'dangerous';
                return `The current risk score is ${riskScore}. Risk level is ${riskLevel}. Driving conditions are ${condition}.`;
            }

            // Speed queries
            if (cmd.includes('speed') || cmd.includes('how fast')) {
                const speed = Math.round(data.driving.speed);
                const speedStatus = speed > 100 ? 'You are driving very fast' : speed > 80 ? 'You are driving fast' : 'Speed is normal';
                return `The vehicle speed is ${speed} kilometers per hour. ${speedStatus}.`;
            }

            // Traffic queries
            if (cmd.includes('traffic')) {
                const trafficLevel = data.driving.traffic_level;
                const trafficDensity = Math.round(data.driving.traffic);
                return `The current traffic level is ${trafficLevel}. Traffic density is ${trafficDensity} percent.`;
            }

            // Weather queries
            if (cmd.includes('weather') || cmd.includes('temperature')) {
                const weather = data.driving.weather;
                const temp = Math.round(data.driving.temperature);
                const humidity = data.driving.humidity;
                return `The weather condition is ${weather} with temperature ${temp} degrees celsius and humidity ${humidity} percent.`;
            }

            // Alertness queries
            if (cmd.includes('alertness') || cmd.includes('alert') || cmd.includes('drowsy') || cmd.includes('fatigue')) {
                const alertness = Math.round(data.driver.alertness);
                const status = alertness > 75 ? 'You are alert and focused' : alertness > 50 ? 'Your alertness is moderate' : 'You are showing signs of fatigue';
                return `The driver alertness level is ${alertness} percent. ${status}.`;
            }

            // Status query
            if (cmd.includes('status') || cmd.includes('report') || cmd.includes('summary')) {
                const speed = Math.round(data.driving.speed);
                const riskLevel = getRiskLabel(data.risk.level);
                const alertness = Math.round(data.driver.alertness);
                const traffic = data.driving.traffic_level;
                return `System status: Speed ${speed} kilometers per hour. Risk level ${riskLevel}. Alertness ${alertness} percent. Traffic is ${traffic}. All systems operational.`;
            }

            // Help query
            if (cmd.includes('help') || cmd.includes('command')) {
                return 'You can ask about risk score, vehicle speed, traffic conditions, weather, driver alertness, or system status. You can also say start monitoring or stop monitoring.';
            }

            // Default response
            return 'Command not recognized. Say help to hear available commands.';
        } catch (error) {
            console.error('Error processing command:', error);
            return 'Sorry, I had trouble processing that command. Please try again.';
        }
    }

    processFallbackCommand(command) {
        const cmd = command.toLowerCase().trim();

        if (cmd.includes('start monitoring')) {
            return 'Monitoring started. Drive safely.';
        }
        if (cmd.includes('stop monitoring')) {
            return 'Monitoring stopped.';
        }
        if (cmd.includes('help')) {
            return 'You can ask about risk score, vehicle speed, traffic, weather, alertness, or status.';
        }
        return 'Unable to fetch data. Please try again.';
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
    if (speedDisplayEl) {
        speedDisplayEl.textContent = Math.round(data.driving.speed);
        // Animate speed change
        speedDisplayEl.style.transform = 'scale(1.1)';
        setTimeout(() => speedDisplayEl.style.transform = 'scale(1)', 200);
    }

    // Weather
    const weatherEl = document.getElementById('weather');
    if (weatherEl) weatherEl.textContent = data.driving.weather;

    // Temperature
    const tempEl = document.getElementById('temperature');
    if (tempEl) tempEl.textContent = `${formatNumber(data.driving.temperature)}°C`;

    // Humidity
    const humidityEl = document.getElementById('humidity');
    if (humidityEl) humidityEl.textContent = `${data.driving.humidity}%`;

    // Wind Speed
    const windEl = document.getElementById('windSpeed');
    if (windEl) windEl.textContent = `${formatNumber(data.driving.wind_speed)} m/s`;

    // Traffic
    const trafficEl = document.getElementById('traffic');
    if (trafficEl) trafficEl.textContent = data.driving.traffic_level;

    // Alertness
    const alertnessEl = document.getElementById('alertness');
    if (alertnessEl) {
        alertnessEl.textContent = `${formatNumber(data.driver.alertness)}%`;
        // Color code alertness
        const alertnessCard = document.getElementById('alertnessCard');
        if (alertnessCard) {
            if (data.driver.alertness < 50) {
                alertnessCard.style.borderColor = '#EF4444';
            } else if (data.driver.alertness < 75) {
                alertnessCard.style.borderColor = '#F59E0B';
            } else {
                alertnessCard.style.borderColor = '#10B981';
            }
        }
    }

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

    // Update traffic card color
    const trafficCard = document.getElementById('trafficCard');
    if (trafficCard) {
        if (data.driving.traffic_color === 'red') {
            trafficCard.style.borderColor = '#EF4444';
        } else if (data.driving.traffic_color === 'yellow') {
            trafficCard.style.borderColor = '#F59E0B';
        } else {
            trafficCard.style.borderColor = '#10B981';
        }
    }
}

function updateAlerts(data) {
    if (!data) return;

    // Clear existing alerts
    alertManager.alerts = [];

    let hasAlerts = false;

    // Priority 1: Critical driver state alerts
    if (data.driver.fatigue_detected) {
        alertManager.addAlert('danger', '🚨 CRITICAL: Driver Drowsy', 'PULL OVER IMMEDIATELY and rest. Driving while drowsy is extremely dangerous!');
        hasAlerts = true;
    }

    if (data.driver.eyes_closed) {
        alertManager.addAlert('danger', '⚠️ DANGER: Eyes Closed', 'EYES ON THE ROAD! Keep your eyes open at all times!');
        hasAlerts = true;
    }

    if (data.driver.yawn_detected) {
        alertManager.addAlert('warning', '🥱 WARNING: Yawning Detected', 'You are showing signs of fatigue. Consider taking a break soon.');
        hasAlerts = true;
    }

    // Priority 2: Distraction alerts
    if (data.driver.head_turned) {
        const direction = data.driver.head_direction || 'away';
        alertManager.addAlert('warning', `👀 ATTENTION: Head Turned ${direction.toUpperCase()}`, 'Keep your eyes focused on the road ahead!');
        hasAlerts = true;
    }

    if (data.driver.phone_detected) {
        alertManager.addAlert('danger', '📱 DANGER: Phone Usage', 'Put your phone away immediately! Focus on driving!');
        hasAlerts = true;
    }

    // Priority 3: Alertness level warnings
    if (data.driver.alertness < 50 && !data.driver.fatigue_detected) {
        alertManager.addAlert('danger', '⚠️ LOW ALERTNESS', `Alertness at ${Math.round(data.driver.alertness)}%. Take a break immediately!`);
        hasAlerts = true;
    } else if (data.driver.alertness < 70 && !data.driver.fatigue_detected && !data.driver.yawn_detected) {
        alertManager.addAlert('warning', '⚡ MODERATE ALERTNESS', `Alertness at ${Math.round(data.driver.alertness)}%. Stay focused and consider resting soon.`);
        hasAlerts = true;
    }

    // Priority 4: Risk level alerts
    if (data.risk.level === 2) {
        const factors = data.risk.factors.join(', ');
        alertManager.addAlert('danger', '🚨 HIGH RISK SITUATION', `Risk Score: ${Math.round(data.risk.score)}. Factors: ${factors}. Reduce speed and drive carefully!`);
        hasAlerts = true;
    } else if (data.risk.level === 1) {
        const factors = data.risk.factors.join(', ');
        alertManager.addAlert('warning', '⚠️ MODERATE RISK', `Risk Score: ${Math.round(data.risk.score)}. Factors: ${factors}. Stay alert!`);
        hasAlerts = true;
    }

    // Priority 5: Speed warnings
    if (data.driving.speed > 100) {
        alertManager.addAlert('danger', '🚗 EXCESSIVE SPEED', `Current speed: ${Math.round(data.driving.speed)} km/h. Slow down immediately!`);
        hasAlerts = true;
    } else if (data.driving.speed > 80 && data.risk.level >= 1) {
        alertManager.addAlert('warning', '🚗 HIGH SPEED WARNING', `Speed: ${Math.round(data.driving.speed)} km/h in risky conditions. Reduce speed!`);
        hasAlerts = true;
    }

    // Priority 6: Weather warnings
    const badWeather = ['Rain', 'Heavy Rain', 'Storm', 'Fog', 'Snow'];
    if (badWeather.includes(data.driving.weather)) {
        alertManager.addAlert('warning', `🌧️ WEATHER ALERT: ${data.driving.weather}`, 'Drive slowly and maintain safe distance. Use appropriate lights.');
        hasAlerts = true;
    }

    // Priority 7: Traffic warnings
    if (data.driving.traffic_level === 'Very High' || data.driving.traffic_level === 'High') {
        alertManager.addAlert('info', `🚦 TRAFFIC: ${data.driving.traffic_level}`, `Traffic density: ${Math.round(data.driving.traffic)}%. Expect delays and drive patiently.`);
        hasAlerts = true;
    }

    // Priority 8: Actionable recommendations (only top 2)
    if (data.recommendations && data.recommendations.length > 0) {
        data.recommendations.slice(0, 2).forEach(rec => {
            // Determine type based on content
            let type = 'info';
            if (rec.includes('⚠️') || rec.includes('STOP') || rec.includes('PULL OVER')) {
                type = 'danger';
            } else if (rec.includes('⚡') || rec.includes('REDUCE') || rec.includes('SLOW')) {
                type = 'warning';
            }
            alertManager.addAlert(type, '💡 AI Recommendation', rec);
            hasAlerts = true;
        });
    }

    // If no alerts, show safe status
    if (!hasAlerts) {
        alertManager.addAlert('success', '✅ ALL SYSTEMS NORMAL', 'Driving conditions are safe. Stay alert and drive carefully!');
    }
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
