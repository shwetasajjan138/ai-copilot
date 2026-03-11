// Three.js 3D Autopilot Visualization
let scene, camera, renderer, car, road, lanes = [], vehicles = [], pedestrians = [], trafficLights = [];
let animationId;
let currentRiskLevel = 0;

function initAutopilot() {
    const container = document.getElementById('autopilotCanvas');
    if (!container) return;

    // Scene setup
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x0a0a0a);
    scene.fog = new THREE.Fog(0x0a0a0a, 50, 200);

    // Camera
    camera = new THREE.PerspectiveCamera(75, container.clientWidth / container.clientHeight, 0.1, 1000);
    camera.position.set(0, 8, 15);
    camera.lookAt(0, 0, -10);

    // Renderer
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setSize(container.clientWidth, container.clientHeight);
    container.appendChild(renderer.domElement);

    // Lights
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.4);
    scene.add(ambientLight);

    const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
    directionalLight.position.set(10, 20, 10);
    scene.add(directionalLight);

    // Create road
    createRoad();
    
    // Create main car
    createCar();
    
    // Create lane markers
    createLanes();

    // Handle window resize
    window.addEventListener('resize', onWindowResize);

    // Start animation
    animate();
}

function createRoad() {
    const roadGeometry = new THREE.PlaneGeometry(20, 200);
    const roadMaterial = new THREE.MeshStandardMaterial({ 
        color: 0x1a1a1a,
        roughness: 0.8
    });
    road = new THREE.Mesh(roadGeometry, roadMaterial);
    road.rotation.x = -Math.PI / 2;
    road.position.z = -50;
    scene.add(road);
}

function createCar() {
    const carGroup = new THREE.Group();
    
    // Car body
    const bodyGeometry = new THREE.BoxGeometry(2, 1, 4);
    const bodyMaterial = new THREE.MeshStandardMaterial({ 
        color: 0x4F46E5,
        metalness: 0.7,
        roughness: 0.3
    });
    const body = new THREE.Mesh(bodyGeometry, bodyMaterial);
    body.position.y = 0.5;
    carGroup.add(body);

    // Car top
    const topGeometry = new THREE.BoxGeometry(1.6, 0.8, 2.5);
    const top = new THREE.Mesh(topGeometry, bodyMaterial);
    top.position.y = 1.4;
    top.position.z = -0.3;
    carGroup.add(top);

    // Wheels
    const wheelGeometry = new THREE.CylinderGeometry(0.4, 0.4, 0.3, 16);
    const wheelMaterial = new THREE.MeshStandardMaterial({ color: 0x222222 });
    
    const wheelPositions = [
        [-1.2, 0.4, 1.2], [1.2, 0.4, 1.2],
        [-1.2, 0.4, -1.2], [1.2, 0.4, -1.2]
    ];
    
    wheelPositions.forEach(pos => {
        const wheel = new THREE.Mesh(wheelGeometry, wheelMaterial);
        wheel.rotation.z = Math.PI / 2;
        wheel.position.set(...pos);
        carGroup.add(wheel);
    });

    // Glow effect
    const glowGeometry = new THREE.BoxGeometry(2.5, 1.5, 4.5);
    const glowMaterial = new THREE.MeshBasicMaterial({ 
        color: 0x10B981,
        transparent: true,
        opacity: 0.2
    });
    const glow = new THREE.Mesh(glowGeometry, glowMaterial);
    glow.position.y = 0.5;
    glow.name = 'carGlow';
    carGroup.add(glow);

    carGroup.position.set(0, 0, 5);
    car = carGroup;
    scene.add(car);
}

function createLanes() {
    for (let i = 0; i < 40; i++) {
        const laneGeometry = new THREE.BoxGeometry(0.3, 0.05, 3);
        const laneMaterial = new THREE.MeshBasicMaterial({ color: 0xffffff });
        const lane = new THREE.Mesh(laneGeometry, laneMaterial);
        lane.position.set(0, 0.02, -i * 10);
        lanes.push(lane);
        scene.add(lane);
    }
}

function createVehicle(x, z, color = 0x22D3EE) {
    const vehicleGroup = new THREE.Group();
    
    const bodyGeometry = new THREE.BoxGeometry(1.8, 0.8, 3.5);
    const bodyMaterial = new THREE.MeshStandardMaterial({ color });
    const body = new THREE.Mesh(bodyGeometry, bodyMaterial);
    body.position.y = 0.4;
    vehicleGroup.add(body);

    vehicleGroup.position.set(x, 0, z);
    vehicles.push(vehicleGroup);
    scene.add(vehicleGroup);
}

function createPedestrian(x, z) {
    const pedestrianGeometry = new THREE.ConeGeometry(0.4, 1.5, 8);
    const pedestrianMaterial = new THREE.MeshStandardMaterial({ color: 0xF59E0B });
    const pedestrian = new THREE.Mesh(pedestrianGeometry, pedestrianMaterial);
    pedestrian.position.set(x, 0.75, z);
    pedestrians.push(pedestrian);
    scene.add(pedestrian);
}

function createTrafficLight(x, z, state = 'green') {
    const lightGroup = new THREE.Group();
    
    // Pole
    const poleGeometry = new THREE.CylinderGeometry(0.1, 0.1, 5);
    const poleMaterial = new THREE.MeshStandardMaterial({ color: 0x333333 });
    const pole = new THREE.Mesh(poleGeometry, poleMaterial);
    pole.position.y = 2.5;
    lightGroup.add(pole);

    // Light
    const lightGeometry = new THREE.SphereGeometry(0.5, 16, 16);
    const lightColors = { red: 0xEF4444, yellow: 0xF59E0B, green: 0x10B981 };
    const lightMaterial = new THREE.MeshBasicMaterial({ color: lightColors[state] });
    const light = new THREE.Mesh(lightGeometry, lightMaterial);
    light.position.y = 5;
    light.name = 'lightBulb';
    lightGroup.add(light);

    lightGroup.position.set(x, 0, z);
    lightGroup.userData.state = state;
    trafficLights.push(lightGroup);
    scene.add(lightGroup);
}

function updateEnvironment(envData) {
    if (!envData) return;

    // Clear existing objects
    vehicles.forEach(v => scene.remove(v));
    pedestrians.forEach(p => scene.remove(p));
    trafficLights.forEach(t => scene.remove(t));
    vehicles = [];
    pedestrians = [];
    trafficLights = [];

    // Add new vehicles
    if (envData.vehicles) {
        envData.vehicles.forEach(v => {
            createVehicle(v.position[0], v.position[2]);
        });
    }

    // Add pedestrians
    if (envData.pedestrians) {
        envData.pedestrians.forEach(p => {
            createPedestrian(p.position[0], p.position[2]);
        });
    }

    // Add traffic lights
    if (envData.traffic_lights) {
        envData.traffic_lights.forEach(t => {
            createTrafficLight(t.position[0], t.position[2], t.state);
        });
    }
}

function updateRiskVisualization(riskLevel) {
    currentRiskLevel = riskLevel;
    
    // Update car glow
    if (car) {
        const glow = car.getObjectByName('carGlow');
        if (glow) {
            if (riskLevel === 0) {
                glow.material.color.setHex(0x10B981); // Green
            } else if (riskLevel === 1) {
                glow.material.color.setHex(0xF59E0B); // Yellow
            } else {
                glow.material.color.setHex(0xEF4444); // Red
            }
        }
    }

    // Update lane colors
    lanes.forEach(lane => {
        if (riskLevel === 0) {
            lane.material.color.setHex(0x10B981);
        } else if (riskLevel === 1) {
            lane.material.color.setHex(0xF59E0B);
        } else {
            lane.material.color.setHex(0xEF4444);
        }
    });
}

function animate() {
    animationId = requestAnimationFrame(animate);

    // Move lanes forward
    lanes.forEach(lane => {
        lane.position.z += 0.5;
        if (lane.position.z > 20) {
            lane.position.z = -380;
        }
    });

    // Move vehicles
    vehicles.forEach(vehicle => {
        vehicle.position.z += 0.3;
        if (vehicle.position.z > 30) {
            vehicle.position.z = -100;
        }
    });

    // Move pedestrians
    pedestrians.forEach(pedestrian => {
        pedestrian.position.z += 0.2;
        if (pedestrian.position.z > 30) {
            pedestrian.position.z = -80;
        }
    });

    // Move traffic lights
    trafficLights.forEach(light => {
        light.position.z += 0.3;
        if (light.position.z > 30) {
            light.position.z = -100;
        }
    });

    renderer.render(scene, camera);
}

function onWindowResize() {
    const container = document.getElementById('autopilotCanvas');
    if (!container) return;

    camera.aspect = container.clientWidth / container.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(container.clientWidth, container.clientHeight);
}

function updateAutopilotScene(data) {
    if (!data) return;
    updateRiskVisualization(data.risk.level);
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAutopilot);
} else {
    initAutopilot();
}

// Fetch and update environment periodically
setInterval(() => {
    fetch('/api/environment')
        .then(res => res.json())
        .then(data => updateEnvironment(data))
        .catch(err => console.error('Error fetching environment:', err));
}, 5000);
