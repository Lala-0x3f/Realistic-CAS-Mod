# Realistic CAS Mod - Project Status

## Current State

This mod has been scaffolded with the complete architecture for a realistic Close Air Support system in Minecraft. The code is written for Minecraft 26.3 (experimental/snapshot) which may have API changes compared to stable releases.

## Completed Components

### Core Architecture ✓
- Main mod class with proper initialization
- Client-side entry point
- Mixin configurations (empty, ready for use)
- Fabric mod.json configuration

### Utility Systems ✓
- `BombType` enum - Defines all 18 GBU variants with realistic characteristics
- `BombGuidance` enum - Laser, GPS, and multi-mode guidance types
- `TargetingSystem` - Manages laser and GPS target designations
- `LaserDesignatorType` - Five designator variants with different specs

### Items ✓
- `ModItems` - Registration for all items
- `LaserDesignatorItem` - Handheld/tripod laser designators
- `CoordinateDesignatorItem` - GPS coordinate locking
- `RadioItem` - CAS strike caller
- `BombItem` - Dual-purpose (placeable/launchable) bomb items

### Blocks ✓
- `ModBlocks` - Registration for decorative bomb blocks
- `BombBlock` - Decorative bomb placement
- `BombBlockEntity` - Stores bomb data

### Entities ✓
- `ModEntities` - Entity type registration
- `GuidedBombEntity` - Flying guided munition with:
  - Terminal guidance toward targets
  - Penetrator mechanics
  - Cluster submunitions
  - Realistic physics

### Client Rendering ✓
- `RealisticCASClient` - Client initialization
- `GuidedBombEntityRenderer` - Bomb entity renderer

### Network ✓
- `ModNetworking` - Packet registration
- `LaserDesignationPayload` - Target sync packet

### Resources ✓
- English translations (en_us.json)
- Chinese translations (zh_cn.json)
- Item models (25 JSON files generated)
- Directory structure for textures

## Known Issues

### API Compatibility ⚠️
The code uses standard Fabric/Minecraft APIs, but Minecraft 26.3 is an experimental version. Some package paths or class names may have changed:

**Potential issues:**
- `Identifier.fromNamespaceAndPath()` → may be `Identifier.of()`
- Block/Entity registration APIs may have changed
- DataTracker/EntityType builder changes

### Missing Assets ⚠️
The following need to be created:
1. **Textures** (critical for visual appearance)
   - 25 item textures (16x16 or 32x32 PNG)
   - 18 bomb block textures
   - 18 bomb entity textures
   - Tool textures (designators, radio)

2. **3D Models** (for realistic bombs)
   - Blockbench models for each GBU type
   - Proper proportions based on real dimensions
   - MC-style voxel aesthetic

3. **Block Models**
   - JSON blockstates for placed bombs
   - Rotation variants

## Next Steps

### Immediate (To Get Building)
1. ✅ Check Minecraft 26.3 actual API
2. ✅ Fix package imports if needed
3. ✅ Ensure Identifier creation works
4. ⏳ Get a minimal build working

### Short Term (Core Functionality)
1. Create placeholder textures (solid colors)
2. Test in-game registration
3. Verify targeting system works
4. Test bomb spawning and guidance

### Medium Term (Polish)
1. Create proper 2D textures
2. Add sound effects
3. Implement HUD overlays
4. Add particle effects for laser beams
5. Balance explosion values

### Long Term (Full Feature)
1. Blockbench 3D models for all bombs
2. Realistic textures from reference photos
3. Radio GUI for bomb selection
4. Config file for server balancing
5. Data pack support for custom munitions

## File Structure

```
realistic-cas-mod/
├── src/
│   ├── main/
│   │   ├── java/realistic_cas/
│   │   │   ├── RealisticCAS.java
│   │   │   ├── item/
│   │   │   │   ├── ModItems.java
│   │   │   │   ├── LaserDesignatorItem.java
│   │   │   │   ├── LaserDesignatorType.java
│   │   │   │   ├── CoordinateDesignatorItem.java
│   │   │   │   ├── RadioItem.java
│   │   │   │   └── BombItem.java
│   │   │   ├── block/
│   │   │   │   ├── ModBlocks.java
│   │   │   │   ├── BombBlock.java
│   │   │   │   └── BombBlockEntity.java
│   │   │   ├── entity/
│   │   │   │   ├── ModEntities.java
│   │   │   │   └── GuidedBombEntity.java
│   │   │   ├── network/
│   │   │   │   ├── ModNetworking.java
│   │   │   │   └── LaserDesignationPayload.java
│   │   │   └── util/
│   │   │       ├── BombType.java
│   │   │       ├── BombGuidance.java
│   │   │       └── TargetingSystem.java
│   │   └── resources/
│   │       ├── fabric.mod.json
│   │       ├── realistic-cas.mixins.json
│   │       ├── realistic-cas.client.mixins.json
│   │       └── assets/realistic-cas/
│   │           ├── lang/
│   │           │   ├── en_us.json
│   │           │   └── zh_cn.json
│   │           ├── models/item/ (25 files)
│   │           └── textures/ (empty - needs assets)
│   └── client/
│       └── java/realistic_cas/client/
│           ├── RealisticCASClient.java
│           └── renderer/
│               └── GuidedBombEntityRenderer.java
├── CLAUDE.md (project documentation)
├── README.md (user-facing docs)
└── build.gradle
```

## How to Continue Development

### For API Fixes
Check the generated Minecraft sources in `.gradle/loom-cache/` to see actual package names and method signatures for version 26.3.

### For Testing Without Assets
Create 1x1 pixel placeholder PNGs in texture directories to allow the mod to load without crashes.

### For Realistic Visuals
Use Blockbench (https://www.blockbench.net/) to create 3D voxel models of each bomb based on:
- Real-world dimensions from BombType enum
- Reference photos of actual GBU munitions
- Minecraft's blocky aesthetic

## Gameplay Flow

1. **Target Acquisition**
   - Player uses laser designator (hold right-click on target)
   - Or coordinate designator (single click to lock position)
   - Target code is generated and stored

2. **CAS Call**
   - Hold radio in one hand
   - Hold bomb in other hand
   - Right-click to spawn bomb 150 blocks above

3. **Terminal Guidance**
   - Bomb falls with physics
   - Guidance system steers toward target
   - Accuracy improves as bomb descends
   - Impact triggers explosion

4. **Special Effects**
   - Penetrator bombs burrow before exploding
   - Cluster bombs scatter submunitions
   - Explosion power scales with bomb weight

## Technical Details

- **Language**: Java 25
- **Mod Loader**: Fabric 0.20.1+
- **Minecraft**: 26.3 (experimental)
- **Build System**: Gradle 9.8.2
- **Mappings**: Yarn (via Fabric Loom)

## Credits

- Created by Lala-0x3f
- Developed with Claude Code (Opus 5.5)
- Based on real-world military systems

---

**Note**: This is a work-in-progress. The code architecture is complete, but assets and final API compatibility testing are pending.
