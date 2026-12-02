---
skill: blockbench-modeling
description: Guide for creating Minecraft-style 3D models using Blockbench
---

# Blockbench Modeling for Minecraft

You are an expert in creating Minecraft-style 3D models using Blockbench and understanding the Minecraft aesthetic.

## Blockbench Fundamentals

**What is Blockbench:**
- Free, open-source 3D model editor focused on low-poly, cuboid-based, pixel-art assets
- Available as web app (blockbench.net) and desktop application
- Native support for Minecraft Java and Bedrock Edition model formats
- Exports to JSON format used by Minecraft

**Model Types:**
- **Java Block/Item Models** - JSON format for custom blocks and items
- **Java Entity Models** - For custom mobs and entities
- **Bedrock Models** - Geometry format for Bedrock Edition
- **Generic Models** - For other voxel/low-poly projects

## Minecraft Style Principles

### Core Aesthetic Rules

1. **Simplicity First**
   - Overall shape defined by the model
   - Detail comes from textures, not geometry
   - Keep element/cube count as LOW as possible
   - If it can be a texture detail, don't make it geometry

2. **Shape Depiction**
   - **AVOID**: Creating curves or slants using stairs/steps
   - **PREFER**: Rotating single elements to create slants
   - Spherical/cylindrical objects → single element (see: barrel, cake, pumpkin, melon)
   - Don't rotate multiple elements together to form curves

3. **Planes and Transparency**
   - Use planes (2-faced elements) for thin parts
   - Strategic transparency in textures to define complex shapes
   - Small parts can be one large element with transparent pixels

## Creating Models in Blockbench

### Java Edition Block/Item Workflow

1. **New Project**
   - Format: "Java Block/Item"
   - Set texture resolution (typically 16x16)
   - Configure UV settings

2. **Modeling**
   - Add cubes/elements (Ctrl+N)
   - Position using coordinates (X, Y, Z from 0-16)
   - Rotate elements (22.5° increments, pivot point matters)
   - Use planes for flat details

3. **UV Mapping**
   - Auto UV for simple cubes
   - Manual UV for rotated/complex elements
   - Keep texture efficient (reuse space)

4. **Texturing**
   - Paint directly in Blockbench or import texture
   - Use transparency strategically
   - Follow Minecraft's pixel art style (no anti-aliasing)

5. **Export**
   - File → Export → Export Block/Item Model
   - Generates JSON file with model definition
   - Texture saved separately (PNG)

### Best Practices

**Element Count:**
- Simple items: 1-5 elements
- Detailed items: 6-15 elements
- Complex blocks: Up to 20 elements max
- If you need more, consider using an entity model instead

**Texture Resolution:**
- Standard: 16x16 pixels
- Detailed items: 32x32 (must specify in code)
- Keep power of 2 (16, 32, 64)

**Rotation:**
- Only rotate when necessary
- Use 22.5° increments (0, 22.5, 45, 67.5, 90...)
- Set correct pivot point before rotating
- Remember: rotated elements increase visual complexity

**UV Efficiency:**
- Minimize unused texture space
- Reuse texture areas for identical faces
- Mirror-friendly designs save texture space

## Integration with Fabric Mods

### File Structure
```
resources/
├── assets/realistic-cas/
│   ├── models/
│   │   ├── block/
│   │   │   └── custom_block.json
│   │   └── item/
│   │       └── custom_item.json
│   └── textures/
│       ├── block/
│       │   └── custom_block.png
│       └── item/
│           └── custom_item.png
```

### Model JSON Format (Java Edition)
```json
{
  "parent": "item/generated",  // or "block/cube_all", "minecraft:block/block", etc.
  "textures": {
    "layer0": "realistic-cas:item/custom_item"
  },
  "elements": [
    {
      "from": [0, 0, 0],
      "to": [16, 16, 16],
      "faces": {
        "north": {"uv": [0, 0, 16, 16], "texture": "#layer0"},
        "south": {"uv": [0, 0, 16, 16], "texture": "#layer0"}
      }
    }
  ]
}
```

### Common Parents
- `item/generated` - Standard 2D item (1 layer)
- `item/handheld` - Tools, weapons (slight rotation)
- `block/cube_all` - Simple block, same texture all sides
- `block/cube` - Complex block, different textures per side
- `block/orientable` - Blocks with facing direction

## Blockbench Plugins for Fabric

**JsonEM (JSON Entity Models)**
- Allows custom entity models in Fabric using JSON
- File → Plugins → Load Plugin from File
- Export as JsonEM format for custom entities

**Fabric Exporter Plugins**
- Some plugins streamline Fabric model export
- Check Blockbench plugin repository

## Common Issues

**Model Not Appearing:**
- Check file paths match mod ID exactly
- Verify JSON syntax (use JSON validator)
- Ensure texture paths are correct
- Check parent model exists

**Texture Stretched/Wrong:**
- Verify UV coordinates (0-16 range)
- Check texture resolution matches expectations
- Ensure texture file is in correct location

**Z-Fighting/Flickering:**
- Elements overlapping exactly
- Offset by 0.001 units or use different render layers

## Blender → Blockbench Workflow

For more complex models started in Blender:

1. **Model in Blender**
   - Keep low-poly (quad-based is easier)
   - Use simple shapes
   - Export as OBJ or FBX

2. **Import to Blockbench**
   - File → Import → [Format]
   - Blockbench converts to cubes/elements
   - Expect manual cleanup needed

3. **Optimize**
   - Reduce element count
   - Fix UV mapping
   - Adjust to Minecraft aesthetic

**Note:** Direct Blender → Minecraft rarely produces good results. Blockbench-first is usually better for Minecraft's style.

## Resources

- Blockbench: https://blockbench.net
- Minecraft Style Guide: https://blockbench.net/wiki/guides/minecraft-style-guide/
- Fabric Wiki - Custom Models: https://fabricmc.net/wiki/tutorial:models
- Model Viewer: Use Minecraft's F3+T to reload models in-game

## When to Guide Users

- Creating custom block/item models for the Realistic CAS mod
- Ensuring models follow Minecraft aesthetic
- Optimizing element count and performance
- Troubleshooting model rendering issues
- Setting up proper file structure for Fabric mods
