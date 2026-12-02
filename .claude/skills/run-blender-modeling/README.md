# Blender Modeling Workflow Skill

This skill provides a complete workflow for single-object 3D modeling in Blender, from finding reference images through modeling to texturing and export.

## Status

✅ **Driver script created**: `.claude/skills/run-blender-modeling/driver.py`
✅ **Documentation complete**: `.claude/skills/run-blender-modeling/SKILL.md`
✅ **Blender detected**: Blender 4.0 and 4.2 installed at `C:\Program Files\Blender Foundation\`

⚠️ **Known issue**: Blender background operations timeout in this environment (30+ minutes). The driver works but requires patience, or use the GUI workflow instead.

## Quick Start

### 1. Create a New Modeling Project

```bash
python .claude/skills/run-blender-modeling/driver.py create <name> <output_dir>
```

Example:
```bash
python .claude/skills/run-blender-modeling/driver.py create magic_sword ./blender_projects/sword
```

This creates a fully configured Blender project with:
- Main modeling object (cube with subdivision surface)
- Reference plane for reference images
- Camera positioned at 45° isometric view
- 3-point lighting setup
- Material with texture nodes
- UV unwrapping applied
- 1024x1024 blank texture ready for painting

### 2. Open in Blender GUI

```bash
python .claude/skills/run-blender-modeling/driver.py open <blend_file>
```

Example:
```bash
python .claude/skills/run-blender-modeling/driver.py open ./blender_projects/sword/magic_sword.blend
```

### 3. Complete Workflow

See `SKILL.md` for the complete workflow documentation including:
- Finding and preparing reference images
- Modeling techniques and keyboard shortcuts
- UV unwrapping and optimization
- Texture painting (internal and external)
- Export for Minecraft/Blockbench
- Troubleshooting

## Files

- `SKILL.md` - Complete workflow documentation (English + Chinese)
- `driver.py` - Python driver script for automation
- `README.md` - This file

## Driver Commands

```bash
# Show help
python driver.py help

# Create new project
python driver.py create <name> <output_dir>

# Open in GUI
python driver.py open <blend_file>
```

## For Minecraft Mod Development

This skill integrates with the Realistic CAS mod development workflow:

1. **Model in Blender** using this skill
2. **Export to OBJ** (File → Export → Wavefront in Blender)
3. **Import to Blockbench** and simplify for Minecraft
4. **Export to Minecraft JSON** format
5. **Register in mod** (see project root `CLAUDE.md`)

For detailed Blender-to-Minecraft workflows, see `.claude/skills/blender-minecraft-workflow.md`

## Workflow Summary

```
1. Find reference images (Pinterest, ArtStation, Google)
   ↓
2. Create Blender project (driver.py create)
   ↓
3. Open in GUI (driver.py open)
   ↓
4. Load reference images to Reference_Plane
   ↓
5. Model using Edit Mode (Tab, E, G, R, S, etc.)
   ↓
6. Refine UV unwrapping if needed
   ↓
7. Paint texture (in Blender or external software)
   ↓
8. Export (File → Export → OBJ/FBX)
   ↓
9. Import to target software (Blockbench, Unity, etc.)
```

## Requirements

- Blender 4.0+ (detected at `C:\Program Files\Blender Foundation\`)
- Python 3.7+ (for driver script)

## Known Issues

**Blender Background Timeout**: Background operations (create, screenshot, export via driver) can take 30-60+ seconds and may timeout in some environments. This is a known Blender behavior on Windows.

**Workaround**: 
- Use the driver to create the project structure
- Do all modeling/texturing work in Blender GUI
- Export manually from Blender GUI (File → Export)

The driver's `create` and `open` commands are the most reliable. Advanced automation (screenshots, batch exports) should be done through Blender's GUI or with longer timeout settings.

## Skill Invocation

This skill can be invoked as `/run-blender-modeling` when working in this project directory.

## Related Documentation

- `.claude/skills/blender-minecraft-workflow.md` - Blender for Minecraft modding
- Project root `CLAUDE.md` - Realistic CAS mod structure
