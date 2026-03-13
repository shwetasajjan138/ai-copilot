// Three.js Autopilot Visualization
let scene, camera, renderer, car, road, lanes = [];
let vehicles = [], pedestrians = [], trafficLights = [];
let roadOffset = 0;
let currentRiskLevel = 0;

function initAutopilot() {
    const container = document.getElementById('autopilotCanvas');
    if (!container) return;

    // Scene setup
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x0a0a1a);
    scene.fog = new THREE.Fog(0x0a0a1a, 50, 150);

    // Camera
    camera = new THREE.PerspectiveCamera(75, container.clientWidth / container.clientHeight, 0.1, 1000);
    camera.position.set(0, 8, 15);
    camera.lookAt(0, 0, 0);

    // Renderer
    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(container.clientWidth, container.clientHeight);
    container.appendChild(renderer.domElement);

    // Lights
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.5);
    scene.add(ambientLight);

    const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
    directionalLight.position.set(10, 20, 10);
    scene.add(directionalLight);

    // Create road
    createRoad();

    // Create main car
    createCar();

    // Create environment
    createEnvironment();

    // Animation loop
    animate();

    // Handle window resize
    window.addEventListener('resize', onWindowResize);
}

function createRoad() {
    // Road surface
    const roadGeometry = new THREE.PlaneGeometry(20, 200);
    const roadMaterial = new THREE.MeshStandardMaterial({ 
        color: 0x1a1a2e,
        roughness: 0.8
    });
    road = new THREE.Mesh(roadGeometry, roadMaterial);
    road.rotation.x = -Math.PI / 2;
    road.position.z = -50;
    scene.add(road);

    // Road lanes
    for (let i = 0; i < 20; i++) {
        const laneGeometry = new THREE.BoxGeometry(0.3, 0.1, 4);
        const laneMaterial = new THREE.MeshBasicMaterial({ color: 0xffffff });
        const lane = new THREE.Mesh(laneGeometry, laneMaterial);
        lane.position.set(0, 0.05, -10 * i);
        lanes.push(lane);
        scene.add(lane);
    }

    // Road edges
    const edgeGeometry = new THREE.BoxGeometry(0.5, 0.2, 200);
    const edgeMaterial = new THREE.MeshBasicMaterial({ color: 0xffff00 });
    
    const leftEdge = new THREE.Mesh(edgeGeometry, edgeMaterial);
    leftEdge.position.set(-10, 0.1, -50);
    scene.add(leftEdge);

    const rightEdge = new THREE.Mesh(edgeGeometry, edgeMaterial);
    rightEdge.position.set(10, 0.1, -50);
    scene.add(rightEdge);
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

    // Car roof
    const roofGeometry = new THREE.BoxGeometry(1.8, 0.8, 2.5);
    const roof = new THREE.Mesh(roofGeometry, bodyMaterial);
    roof.position.set(0, 1.4, -0.3);
    carGroup.add(roof);

    // Wheels
    const wheelGeometry = new THREE.CylinderGeometry(0.4, 0.4, 0.3, 16);
    const wheelMaterial = new THREE.MeshStandardMaterial({ color: 0x1a1a1a });
    
    const wheelPositions = [
        [-1.2, 0.4, 1.5],
        [1.2, 0.4, 1.5],
        [-1.2, 0.4, -1.5],
        [1.2, 0.4, -1.5]
    ];

    wheelPositions.forEach(pos => {
        const wheel = new THREE.Mesh(wheelGeometry, wheelMaterial);
        wheel.rotation.z = Math.PI / 2;
        wheel.position.set(...pos);
        carGroup.add(wheel);
    });

    // Glow effect (risk indicator)
    const glowGeometry = new THREE.BoxGeometry(2.5, 1.5, 4.5);
    const glowMaterial = new THREE.MeshBasicMaterial({ 
        color: 0x10B981,
        transparent: true,
        opacity: 0.3
    });
    const glow = new THREE.Mesh(glowGeometry, glowMaterial);
    glow.position.y = 0.5;
    glow.name = 'carGlow';
    carGroup.add(glow);

    carGroup.position.set(0, 0, 5);
    car = carGroup;
    scene.add(car);
}

function createEnvironment() {
    // Create initial vehicles
    updateEnvironment();
}

function updateEnvironment() {
    // Clear existing objects
    vehicles.forEach(v => scene.remove(v));
    pedestrians.forEach(p => scene.remove(p));
    trafficLights.forEach(t => scene.remove(t));
    
    vehicles = [];
    pedestrians = [];
    trafficLights = [];

    // Fetch environment data
    fetch('/api/environment')
        .then(res => res.json())
        .then(data => {
            // Create vehicles
            data.vehicles.forEach(vData => {
                const vehicle = createVehicle(vData);
                vehicles.push(vehicle);
                scene.add(vehicle);
            });

            // Create pedestrians
            data.pedestrians.forEach(pData => {
                const pedestrian = createPedestrian(pData);
                pedestrians.push(pedestrian);
                scene.add(pedestrian);
            });

            // Create traffic lights
            data.traffic_lights.forEach(tData => {
                const light = createTrafficLight(tData);
                trafficLights.push(light);
                scene.add(light);
            });
        })
        .catch(err => console.error('Error fetching environment:', err));
}

function createVehicle(data) {
    const vehicleGroup = new THREE.Group();

    // Vehicle body (cyan marker)
    const geometry = new THREE.BoxGeometry(1.5, 0.8, 3);
    const material = new THREE.MeshStandardMaterial({ 
        color: 0x22D3EE,
        emissive: 0x22D3EE,
        emissiveIntensity: 0.5
    });
    const body = new THREE.Mesh(geometry, material);
    body.position.y = 0.4;
    vehicleGroup.add(body);

    // Marker
    const markerGeometry = new THREE.SphereGeometry(0.5, 16, 16);
    const markerMaterial = new THREE.MeshBasicMaterial({ 
        color: 0x22D3EE,
        transparent: true,
        opacity: 0.7
    });
    const marker = new THREE.Mesh(markerGeometry, markerMaterial);
    marker.position.y = 2;
    vehicleGroup.add(marker);

    vehicleGroup.position.set(data.position[0], data.position[1], data.position[2]);
    vehicleGroup.userData = { speed: data.speed, type: 'vehicle' };
    
    return vehicleGroup;
}

function createPedestrian(data) {
    const pedestrianGroup = new THREE.Group();

    // Body
    const bodyGeometry = new THREE.CylinderGeometry(0.3, 0.3, 1.5, 8);
    const bodyMaterial = new THREE.MeshStandardMaterial({ 
        color: 0xF59E0B,
        emissive: 0xF59E0B,
        emissiveIntensity: 0.5
    });
    const body = new THREE.Mesh(bodyGeometry, bodyMaterial);
    body.position.y = 0.75;
    pedestrianGroup.add(body);

    // Marker
    const markerGeometry = new THREE.ConeGeometry(0.5, 1, 3);
    const markerMaterial = new THREE.MeshBasicMaterial({ 
        color: 0xF59E0B,
        transparent: true,
        opacity: 0.7
    });
    const marker = new THREE.Mesh(markerGeometry, markerMaterial);
    marker.position.y = 2.5;
    pedestrianGroup.add(marker);

    pedestrianGroup.position.set(data.position[0], data.position[1], data.position[2]);
    pedestrianGroup.userData = { type: 'pedestrian' };
    
    return pedestrianGroup;
}

function createTrafficLight(data) {
    const lightGroup = new THREE.Group();

    // Pole
    const poleGeometry = new THREE.CylinderGeometry(0.1, 0.1, 5, 8);
    const poleMaterial = new THREE.MeshStandardMaterial({ color: 0x333333 });
    const pole = new THREE.Mesh(poleGeometry, poleMaterial);
    pole.position.y = 2.5;
    lightGroup.add(pole);

    // Light box
    const boxGeometry = new THREE.BoxGeometry(0.5, 1.5, 0.3);
    const boxMaterial = new THREE.MeshStandardMaterial({ color: 0x1a1a1a });
    const box = new THREE.Mesh(boxGeometry, boxMaterial);
    box.position.y = 5;
    lightGroup.add(box);

    // Light
    const lightGeometry = new THREE.SphereGeometry(0.3, 16, 16);
    const lightColor = data.state === 'red' ? 0xEF4444 : 
                       data.state === 'yellow' ? 0xF59E0B : 0x10B981;
    const lightMaterial = new THREE.MeshBasicMaterial({ 
        color: lightColor,
        emissive: lightColor,
        emissiveIntensity: 1
    });
    const light = new THREE.Mesh(lightGeometry, lightMaterial);
    light.position.y = 5;
    lightGroup.add(light);

    // Glow
    const glowGeometry = new THREE.SphereGeometry(0.5, 16, 16);
    const glowMaterial = new THREE.MeshBasicMaterial({ 
        color: lightColor,
        transparent: true,
        opacity: 0.3
    });
    const glow = new THREE.Mesh(glowGeometry, glowMaterial);
    glow.position.y = 5;
    lightGroup.add(glow);

    lightGroup.position.set(data.position[0], data.position[1], data.position[2]);
    lightGroup.userData = { state: data.state, type: 'trafficLight' };
    
    return lightGroup;
}

function updateCarGlow(riskLevel) {
    if (!car) return;
    
    const glow = car.getObjectByName('carGlow');
    if (!glow) return;

    currentRiskLevel = riskLevel;

    // Update glow color based on risk
    if (riskLevel === 2) {
        glow.material.color.setHex(0xEF4444); // Red
        glow.material.opacity = 0.5;
    } else if (riskLevel === 1) {
        glow.material.color.setHex(0xF59E0B); // Yellow
        glow.material.opacity = 0.4;
    } else {
        glow.material.color.setHex(0x10B981); // Green
        glow.material.opacity = 0.3;
    }

    // Update lane colors
    lanes.forEach(lane => {
        if (riskLevel === 2) {
            lane.material.color.setHex(0xEF4444);
        } else if (riskLevel === 1) {
            lane.material.color.setHex(0xF59E0B);
        } else {
            lane.material.color.setHex(0xffffff);
        }
    });
}

function animate() {
    requestAnimationFrame(animate);

    // Animate road movement
    roadOffset += 0.5;
    lanes.forEach((lane, index) => {
        lane.position.z = (-10 * index + roadOffset) % 200 - 100;
    });

    // Animate vehicles
    vehicles.forEach(vehicle => {
        vehicle.position.z += 0.3;
        if (vehicle.position.z > 20) {
            vehicle.position.z = -80;
        }
        // Slight bobbing
        vehicle.position.y = Math.sin(Date.now() * 0.001 + vehicle.position.x) * 0.1;
    });

    // Animate pedestrians
    pedestrians.forEach(pedestrian => {
        pedestrian.position.z += 0.1;
        if (pedestrian.position.z > 10) {
            pedestrian.position.z = -30;
        }
    });

    // Pulse car glow
    if (car) {
        const glow = car.getObjectByName('carGlow');
        if (glow) {
            const pulse = Math.sin(Date.now() * 0.003) * 0.1 + 0.3;
            glow.material.opacity = pulse;
        }
    }

    // Pulse traffic lights
    trafficLights.forEach(light => {
        const glowMesh = light.children[3];
        if (glowMesh) {
            const pulse = Math.sin(Date.now() * 0.005) * 0.15 + 0.3;
            glowMesh.material.opacity = pulse;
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
    
    // Update car glow based on risk level
    updateCarGlow(data.risk.level);
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAutopilot);
} else {
    initAutopilot();
}

// Update environment periodically
setInterval(updateEnvironment, 10000);
