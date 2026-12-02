# Package Mapping for Minecraft 26.3

## Critical Discovery

Minecraft 26.3 uses **Mojang's official mappings** (similar to MCP), NOT Yarn mappings!

## Package Changes

### Yarn (old) → Mojang (26.3)

```
net.minecraft.block.*           → net.minecraft.world.level.block.*
net.minecraft.item.*            → net.minecraft.world.item.*
net.minecraft.entity.*          → net.minecraft.world.entity.*
net.minecraft.entity.player.*   → net.minecraft.server.level.ServerPlayer (server)
                                → net.minecraft.client.player.* (client)
net.minecraft.world.World       → net.minecraft.world.level.Level
net.minecraft.block.entity.*    → net.minecraft.world.level.block.entity.*
```

## Required Changes

All Java files need package import updates to use Mojang mappings.

### Example Change

**Before (Yarn):**
```java
import net.minecraft.block.Block;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.world.World;
```

**After (Mojang):**
```java
import net.minecraft.world.level.block.Block;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.Level;
```

## Class Name Changes

### Common Classes

| Yarn Name | Mojang Name |
|-----------|-------------|
| `PlayerEntity` | `ServerPlayer` / `Player` |
| `World` | `Level` |
| `BlockState` | `BlockState` (same) |
| `BlockPos` | `BlockPos` (same) |
| `Identifier` | `ResourceLocation` |
| `ItemStack` | `ItemStack` (same) |
| `Vec3d` | `Vec3` |
| `Direction` | `Direction` (same) |

## Build Configuration

The `build.gradle` needs to specify Mojang mappings:

```gradle
dependencies {
    minecraft "com.mojang:minecraft:26.3"
    mappings loom.officialMojangMappings() // Not layered()
}
```

## Impact on Project

**All 15+ Java files need updating:**
- item/*.java (5 files)
- block/*.java (3 files)  
- entity/*.java (2 files)
- network/*.java (2 files)
- util/*.java (3 files)
- client/**/*.java (2 files)

## Automated Fix Script

```bash
#!/bin/bash
# Fix all imports for Mojang mappings

find src -name "*.java" -type f -exec sed -i \
  -e 's/net\.minecraft\.block\./net.minecraft.world.level.block./g' \
  -e 's/net\.minecraft\.item\./net.minecraft.world.item./g' \
  -e 's/net\.minecraft\.entity\.player\./net.minecraft.server.level./g' \
  -e 's/net\.minecraft\.entity\./net.minecraft.world.entity./g' \
  -e 's/net\.minecraft\.world\.World/net.minecraft.world.level.Level/g' \
  -e 's/import net\.minecraft\.util\.Identifier/import net.minecraft.resources.ResourceLocation/g' \
  -e 's/\.Identifier/\.ResourceLocation/g' \
  -e 's/import net\.minecraft\.util\.math\.Vec3d/import net.minecraft.world.phys.Vec3/g' \
  -e 's/\.Vec3d/\.Vec3/g' \
  -e 's/PlayerEntity/ServerPlayer/g' \
  -e 's/World world/Level level/g' \
  {} +
```

## Recommendation

**Option A (Recommended)**: Switch to stable Minecraft version
- Use Minecraft 1.21.4 with Yarn mappings
- Much better documentation and examples
- Current code will work with minimal changes

**Option B**: Continue with 26.3
- Manually update all imports to Mojang mappings
- Less documentation available
- Experimental features may change

## Next Steps

1. User confirms target Minecraft version
2. If staying on 26.3: Run automated fix script
3. If downgrading: Update gradle.properties only
4. Rebuild and test

---

**Status**: Code architecture is excellent, just needs mapping adjustment.
