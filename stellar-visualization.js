let scene, camera, renderer, controls, starMesh, starLight, timeInput, timeSlider, backend_json_recd, colorList, red, green, blue;
// NOTE! get from backend
let globalStarRadius = 3;
let globalColor = new THREE.Color(0xf2eb88); 
let globalAge = 3;
let globalTemperature = 1;

let isAnimating = false;

init(globalStarRadius, globalColor);
for (let i = 0; i <= 200; i++) createStarfield();
animate();

// === SLIDER SYNC LOGIC ===
async function throw_back() {

    console.log(timeInput.value);
    let response = await fetch("http://127.0.0.1:5000/api/stellar", {method: "POST",headers: { "Content-Type": "application/json" },body: JSON.stringify({ time: timeInput.value })});
    backend_json_recd = await response.json();
    console.log("Object:  >><<  " + JSON.stringify(backend_json_recd));
    globalStarRadius = backend_json_recd["radius"];
    console.log("Radius "+globalStarRadius);
    console.log("Old colour" +globalColor) ;
    
    colorList = backend_json_recd["color"]; 
    red = colorList[0];
    green = colorList[1];
    blue = colorList[2];
    
    globalColor =new THREE.Color();
    globalColor.setRGB(red,green,blue);
    console.log("New colour" +globalColor) ;
    globalAge = backend_json_recd["age"];
    globalTemperature = backend_json_recd["temperature"];
    console.log(globalStarRadius,globalColor,globalAge,globalTemperature);
}

document.addEventListener("DOMContentLoaded", () => {
    timeInput = document.getElementById("time-input");
    timeSlider = document.getElementById("time-slider");
    throw_back();

    // link sliders and inputs
    const sync = (input, slider) => {
        input.addEventListener("input", async () => {
            slider.value = input.value;
            await throw_back();
            if (renderer) {
                renderer.dispose();
                const container = document.getElementById("canvas-container");
                container.innerHTML = ''; // remove old canvas
            }
            await init(globalStarRadius, globalColor);
            for (let i = 0; i <= 200; i++) createStarfield();
            animate();
        }
        );

        slider.addEventListener("input", async () => {
            input.value = slider.value;
            await throw_back();
            if (renderer) {
                renderer.dispose();
                const container = document.getElementById("canvas-container");
                container.innerHTML = ''; // remove old canvas
            }
            await init(globalStarRadius, globalColor);
            for (let i = 0; i <= 200; i++) createStarfield();
            animate();
        });

    };

    sync(timeInput, timeSlider);
});

async function init(starRadius, color) {
    // Grab the canvas container from HTML
    const container = document.getElementById("canvas-container");

    // Create the scene
    scene = new THREE.Scene();

    // Add a camera
    camera = new THREE.PerspectiveCamera(
        60, // FOV
        container.clientWidth / container.clientHeight, // aspect ratio
        0.1, // near clipping
        1000 // far clipping 
    );
    camera.position.set(0, 0, 30);

    // Init grid
    const gridHelperx = new THREE.GridHelper(container.clientHeight, container.clientHeight / 2);
    gridHelperx.rotation.x = Math.PI / 2;

    const gridHelpery = new THREE.GridHelper(container.clientHeight, container.clientHeight / 2);
    gridHelpery.rotation = (0, Math.PI / 2, 0);

    const gridHelperz = new THREE.GridHelper(container.clientHeight, container.clientHeight / 2);
    gridHelperz.rotation.z = Math.PI / 2;

    gridHelperx.material.transparent = true;
    gridHelpery.material.transparent = true;
    gridHelperz.material.transparent = true;

    gridHelperz.material.opacity = 0.5
    gridHelperx.material.opacity = 0.5
    gridHelpery.material.opacity = 0.5

    // === renderer ===
    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(container.clientWidth, container.clientHeight);
    renderer.setPixelRatio(window.devicePixelRatio);
    container.appendChild(renderer.domElement);

    // === orbit controls (for rotation) and configure properly ===
    controls = new THREE.OrbitControls(camera, renderer.domElement);

    // === Background ===
    const spaceTexture = new THREE.TextureLoader().load('background.jpg');
    scene.background = spaceTexture;

    //== Star colour ===
    const emissiveColor = color.clone();

    let h = emissiveColor.getHSL({}).h; // get hue
    let s = emissiveColor.getHSL({}).s; //hsl = hue sat lightness
    let l = emissiveColor.getHSL({}).l;
    
    h = (h - 0.08 + 1) % 1; // Shift hue by -0.05 (~redder), clamp between 0 and 1

    emissiveColor.setHSL(h, s, l * 0.8); // slightly darker too

    // === Textures and Geometry ===
    const textureLoader = new THREE.TextureLoader();
    const starTexture = textureLoader.load('texture.jpg');
    const starMaterial = new THREE.MeshStandardMaterial({
        map: starTexture,
        emissive: emissiveColor, // gives a warm star glow
        emissiveIntensity: 1.5,
        color: color,    // overall star color
    });

    const starGeometry = new THREE.SphereGeometry(starRadius, 128, 128); //1st para indicates radius

    starMesh = new THREE.Mesh(starGeometry, starMaterial);
    scene.add(starMesh, gridHelperz, gridHelperx, gridHelpery);
    starMesh.rotation.y = 0;
    starMesh.rotation.z = 0;

    // === also added a corona by using a transparent sphere ===
    const glowGeometry = new THREE.SphereGeometry(starRadius * 1.1, 128, 128);
    const glowMaterial = new THREE.MeshBasicMaterial({
        color: color,
        transparent: true,
        opacity: 0.3,
        blending: THREE.AdditiveBlending,
        side: THREE.BackSide,  // makes glow appear on the outside
    });

    const glowGeometry2 = new THREE.SphereGeometry(starRadius * 1.5, 128, 128);
    const glowMaterial2 = new THREE.MeshBasicMaterial({
        color: color,
        transparent: true,
        opacity: 0.1,
        blending: THREE.AdditiveBlending,
        side: THREE.BackSide,  // makes glow appear on the outside
    });

    const glowMesh = new THREE.Mesh(glowGeometry, glowMaterial);
    glowMesh.position.copy(starMesh.position);

    const glowMesh2 = new THREE.Mesh(glowGeometry2, glowMaterial2);
    glowMesh.position.copy(starMesh.position);
    scene.add(glowMesh, glowMesh2);

    // === Lighting ===
    const ambient = new THREE.AmbientLight(0x404040, 3);
    scene.add(ambient);

    // === Resize Handling ===
    window.addEventListener("resize", onWindowResize);
}

function onWindowResize() {
    const container = document.getElementById("canvas-container");
    camera.aspect = container.clientWidth / container.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(container.clientWidth, container.clientHeight);
    const gridHelperx = new THREE.GridHelper(container.clientHeight, container.clientHeight / 2);
    gridHelperx.rotation.x = Math.PI / 2;

    const gridHelpery = new THREE.GridHelper(container.clientHeight, container.clientHeight / 2);
    gridHelpery.rotation = (0, Math.PI / 2, 0);


    const gridHelperz = new THREE.GridHelper(container.clientHeight, container.clientHeight / 2);
    gridHelperz.rotation.z = Math.PI / 2;
}

function createStarfield() {
    const geometry = new THREE.SphereGeometry(0.175, 24, 24);
    const material = new THREE.MeshBasicMaterial({ color: 0xffffff })
    const star = new THREE.Mesh(geometry, material);

    const [x, y, z] = Array(3).fill().map(() => THREE.MathUtils.randFloatSpread(100));
    star.position.set(x, y, z);
    scene.add(star);
}

function animate() {
    if (isAnimating) return; // prevent multiple loops
    isAnimating = true;

    function loop() {
        requestAnimationFrame(loop);

        // Slight rotation for a lively look
        if (starMesh) {
            starMesh.rotation.y += 0.01;
            starMesh.rotation.z += 0.02;
        }

        controls.update();
        renderer.render(scene, camera);
    }

    loop();
}