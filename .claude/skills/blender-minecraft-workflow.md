---
skill: blender-minecraft-workflow
description: Guide for using Blender in Minecraft mod development workflows
---

# Blender for Minecraft Mod Development

You are an expert in using Blender for creating and preparing 3D assets for Minecraft mods, understanding the unique constraints and workflows.

## When to Use Blender vs Blockbench

### Use Blockbench When:
- Creating standard Minecraft-style block/item models
- Working with simple cuboid-based designs
- Exporting directly to Minecraft JSON format
- Learning or prototyping quickly
- **Recommended for 90% of Minecraft mod assets**

### Use Blender When:
- Creating concept art/mockups for complex designs
- Generating textures from high-poly bakes
- Creating promotional artwork
- Modeling complex organic shapes to simplify later
- Generating reference geometry
- Creating animations for showcase videos

**Key Point:** Blender → Minecraft is not a direct pipeline. Use Blender as a support tool, not the primary workflow.

## Blender Basics for Minecraft Artists

### Essential Blender Concepts

**Navigation:**
- Middle Mouse: Rotate view
- Shift + Middle Mouse: Pan view
- Scroll: Zoom
- Numpad keys: Orthographic views (1=front, 3=right, 7=top)

**Selection:**
- Left Click: Select
- Shift + Left Click: Add to selection
- A: Select all / Deselect all
- Alt + A: Deselect all

**Transform:**
- G: Move (Grab)
- R: Rotate
- S: Scale
- X/Y/Z after transform: Lock to axis
- Shift+X/Y/Z: Lock to plane (exclude axis)

**Modeling:**
- Tab: Toggle Edit Mode
- E: Extrude
- I: Inset faces
- Ctrl+R: Loop cut
- K: Knife tool

### Modeling for Minecraft Style

**Low-Poly Principles:**
1. Keep polygon count extremely low
2. Work with quads when possible
3. Avoid smooth shading (use flat shading)
4. Think in blocks and planes
5. 90° and 45° angles are your friends

**Workflow:**
```
1. Model → Keep it simple, blocky
2. UV Unwrap → Manual control preferred
3. Texture → Export UV layout, paint in 2D
4. Export → OBJ or FBX for conversion
5. Convert → Import to Blockbench, simplify further
6. Final → Export from Blockbench to Minecraft format
```

## Creating Textures with Blender

### Baking High-Poly to Low-Poly

This is Blender's main value for Minecraft: creating detailed textures from complex models.

**Process:**
1. Create high-poly detailed model
2. Create low-poly Minecraft-style version
3. UV unwrap low-poly model
4. Bake details from high-poly to texture
5. Use texture on low-poly Minecraft model

**Baking Setup:**
```
1. Select high-poly, Shift-select low-poly (low-poly active)
2. UV unwrap low-poly model (Smart UV or manual)
3. Create new image in UV editor (1024x1024)
4. In Shader Editor: Add Image Texture node, select created image
5. Render Properties → Bake:
   - Bake Type: Diffuse (or Combined for full lighting)
   - Uncheck "Direct" and "Indirect" for color only
   - Check "Selected to Active"
   - Increase "Ray Distance" if needed
6. Click Bake
7. UV Editor → Image → Save As
```

**Post-Processing:**
- Downscale to 16x16 or 32x32 (Minecraft scale)
- Adjust colors to Minecraft palette
- Add manual pixel-art details
- Remove anti-aliasing (sharp pixels only)

### UV Unwrapping for Minecraft

**Simple Cube:**
1. Select cube in Edit Mode
2. U → Smart UV Project (Island Margin: 0.01)
3. Manual adjustment in UV Editor for efficiency

**Complex Shapes:**
1. Mark seams (select edges, Ctrl+E → Mark Seam)
2. U → Unwrap
3. Pack islands: UV → Pack Islands
4. Scale islands to use full texture space

**Minecraft-Specific Tips:**
- Align UVs to pixel grid
- Minimize UV space waste
- Keep similar faces sharing texture space
- Mirror symmetrical parts

## Blender → Blockbench Pipeline

### Export from Blender

**OBJ Export (Recommended):**
```
File → Export → Wavefront (.obj)
Settings:
- Forward: -Z Forward
- Up: Y Up
- Scale: 1.00
- Apply Modifiers: Yes
- Include UVs: Yes
- Write Materials: No (textures handled separately)
```

**FBX Export (Alternative):**
```
File → Export → FBX
Settings:
- Apply Transform: Yes
- Apply Modifiers: Yes
- Include UVs: Yes
```

### Import to Blockbench

```
Blockbench → File → Import → [Format]
- Choose Generic Model or Java Entity Model
- Scale may need adjustment
- Expect manual cleanup required
```

**Post-Import Cleanup:**
1. Simplify geometry (merge unnecessary faces)
2. Convert smooth faces to cubes/planes
3. Fix UV mapping for Minecraft scale
4. Reduce element count drastically
5. Apply textures
6. Export to Minecraft format

**Reality Check:**
- Blender model: 1000+ faces
- After simplification: 50-100 faces
- Final Minecraft model: 5-20 elements

Blender gets you to simplified geometry faster than manual modeling, but expect heavy manual work in Blockbench.

## Creating Reference Geometry

### Mockup Workflow

Use Blender to quickly visualize complex multi-block structures:

1. **Model in Blender:**
   - Use 1 Blender unit = 1 Minecraft block
   - Array modifier for repeating patterns
   - Quick materials for color-coding

2. **Plan from Mockup:**
   - Screenshot from different angles
   - Count blocks needed
   - Identify repeating patterns
   - Export measurements

3. **Implement in Minecraft:**
   - Create individual block models in Blockbench
   - Code block placement logic
   - Use mockup as reference for worldgen

## Promotional Artwork Workflow

### Render Settings for Minecraft Look

**EEVEE (Fast):**
```
Render Properties:
- Render Engine: Eevee
- Ambient Occlusion: On
- Bloom: On (slight)
- Screen Space Reflections: Off
Viewport Shading:
- Flat shading for blocky look
World:
- Solid color background or sky texture
Lighting:
- Sun lamp (strength: 2-3)
- Fill light (strength: 1)
```

**Cycles (High Quality):**
```
Render Properties:
- Render Engine: Cycles
- Samples: 128-512
- Denoising: On
Material:
- Principled BSDF
- Base Color: Texture
- Roughness: 0.9-1.0 (no shine)
- Specular: 0.0
```

**Camera Setup:**
```
- Orthographic camera for isometric look
- Orthographic Scale: Adjust to frame subject
- Position: 45° angle from XY plane
- Rotation: Typical isometric (45° around Z)
```

### Minecraft-Style Lighting

```python
# Simple 3-point lighting setup
# Key light (Sun)
- Strength: 3.0
- Angle: 45° from front-right

# Fill light
- Strength: 1.0
- Angle: Opposite key light

# Rim light
- Strength: 2.0
- Angle: Behind and above
- Color: Slight blue tint
```

## Useful Blender Addons

**Node Wrangler** (Built-in):
- Ctrl+Shift+T: Add texture with auto-setup
- Ctrl+T: Add texture coordinate node setup

**TexTools** (Free):
- Advanced UV tools
- Texture baking helpers
- UV layout optimization

**Sprytile** (Free for pixel art):
- Paint 3D models with tiles
- Grid-based texture placement
- Good for Minecraft-style texturing

## Common Pitfalls

**Don't:**
- Try to export complex Blender models directly to Minecraft
- Use smooth shading for Minecraft-style models
- Ignore polygon count
- Expect Blender's materials to transfer to Minecraft
- Spend hours on details that become 1 pixel

**Do:**
- Use Blender for concept and planning
- Bake high-poly details to textures
- Simplify heavily before exporting
- Finish in Blockbench, not Blender
- Keep workflow simple: Blender → Blockbench → Minecraft

## Blender for Animation (Promotional Use)

If creating mod showcase animations:

1. **Rig Setup:**
   - Simple bone rigs for entities
   - Constrain bones to 90° rotations (Minecraft-style)

2. **Animation Principles:**
   - No smooth interpolation (stepped or linear)
   - Exaggerated movements
   - 20 FPS (Minecraft tick rate) or 24 FPS (film standard)

3. **Render:**
   - Cycles or EEVEE
   - Transparent background (RGBA)
   - Export as PNG sequence or video

4. **Post-Processing:**
   - Add motion blur (subtle)
   - Color grade to match Minecraft
   - Overlay UI elements

## Resources

- Blender Official Docs: https://docs.blender.org
- Blender for Minecraft Textures: https://www.planetminecraft.com/blog/blender-for-minecraft/
- Blockbench Import Guide: https://blockbench.net/wiki/guides/import-export/
- Low-Poly Modeling: https://www.youtube.com/results?search_query=low+poly+blender+tutorial

## When to Guide Users

- Planning complex multi-block structures
- Creating texture bakes from high-poly models
- Setting up workflows from Blender to Minecraft
- Creating promotional artwork or renders
- Troubleshooting export/import issues
- Optimizing models for Minecraft constraints
- Advising when Blender isn't the right tool (most cases)

**Default Recommendation:** "Start in Blockbench unless you have a specific reason to use Blender. Blender is powerful but overcomplicated for most Minecraft mod assets."
