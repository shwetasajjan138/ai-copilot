# 3D Car Model

## car.glb

This folder should contain a 3D car model in GLB format.

### How to add a car model:

1. **Download a free car model:**
   - Sketchfab: https://sketchfab.com/3d-models?features=downloadable&sort_by=-likeCount&type=models&q=car
   - Free3D: https://free3d.com/3d-models/car
   - TurboSquid: https://www.turbosquid.com/Search/3D-Models/free/car

2. **Convert to GLB format:**
   - Use online converter: https://products.aspose.app/3d/conversion/obj-to-glb
   - Or use Blender (File > Export > glTF 2.0)

3. **Place the file:**
   - Save as `car.glb` in this folder
   - The autopilot.js will automatically load it

### Note:
The current implementation uses procedural geometry (built with Three.js primitives) as a fallback.
Adding a GLB model will enhance the visual quality.

### Recommended model specifications:
- Format: GLB (binary glTF)
- Polygons: < 50,000 (for performance)
- Size: < 5MB
- Centered at origin
- Facing forward (+Z direction)
