# Yarn to Mojang Mappings for MC 26.3

## Package Structure Changes

### Core Packages
| Yarn Mapping | Mojang Mapping |
|-------------|----------------|
| `net.minecraft.block.*` | `net.minecraft.world.level.block.*` |
| `net.minecraft.block.entity.*` | `net.minecraft.world.level.block.entity.*` |
| `net.minecraft.entity.*` | `net.minecraft.world.entity.*` |
| `net.minecraft.entity.player.*` | `net.minecraft.world.entity.player.*` |
| `net.minecraft.item.*` | `net.minecraft.world.item.*` |
| `net.minecraft.world.*` | `net.minecraft.world.level.*` or `net.minecraft.world.*` |
| `net.minecraft.state.*` | `net.minecraft.world.level.block.state.*` |
| `net.minecraft.state.property.*` | `net.minecraft.world.level.block.state.properties.*` |
| `net.minecraft.text.*` | `net.minecraft.network.chat.*` |
| `net.minecraft.util.math.*` | `net.minecraft.core.*` |

### Specific Classes
| Yarn Class | Mojang Class |
|-----------|-------------|
| `net.minecraft.block.Block` | `net.minecraft.world.level.block.Block` |
| `net.minecraft.block.BlockState` | `net.minecraft.world.level.block.state.BlockState` |
| `net.minecraft.block.entity.BlockEntity` | `net.minecraft.world.level.block.entity.BlockEntity` |
| `net.minecraft.entity.player.PlayerEntity` | `net.minecraft.world.entity.player.Player` |
| `net.minecraft.item.ItemStack` | `net.minecraft.world.item.ItemStack` |
| `net.minecraft.item.Item` | `net.minecraft.world.item.Item` |
| `net.minecraft.item.ItemPlacementContext` | `net.minecraft.world.item.context.BlockPlaceContext` |
| `net.minecraft.util.math.BlockPos` | `net.minecraft.core.BlockPos` |
| `net.minecraft.util.math.Direction` | `net.minecraft.core.Direction` |
| `net.minecraft.util.ActionResult` | `net.minecraft.world.InteractionResult` |
| `net.minecraft.util.Hand` | `net.minecraft.world.InteractionHand` |
| `net.minecraft.util.BlockMirror` | `net.minecraft.world.level.block.Mirror` |
| `net.minecraft.util.BlockRotation` | `net.minecraft.world.level.block.Rotation` |
| `net.minecraft.util.hit.BlockHitResult` | `net.minecraft.world.phys.BlockHitResult` |
| `net.minecraft.util.shape.VoxelShape` | `net.minecraft.world.phys.shapes.VoxelShape` |
| `net.minecraft.util.shape.VoxelShapes` | `net.minecraft.world.phys.shapes.Shapes` |
| `net.minecraft.world.World` | `net.minecraft.world.level.Level` |
| `net.minecraft.world.BlockView` | `net.minecraft.world.level.BlockGetter` |
| `net.minecraft.text.Text` | `net.minecraft.network.chat.Component` |
| `net.minecraft.state.StateManager` | `net.minecraft.world.level.block.state.StateDefinition` |
| `net.minecraft.state.property.Properties` | `net.minecraft.world.level.block.state.properties.BlockStateProperties` |
| `net.minecraft.state.property.DirectionProperty` | `net.minecraft.world.level.block.state.properties.DirectionProperty` |

### Common Pattern Changes
1. `PlayerEntity` → `Player`
2. `World` → `Level`
3. `ActionResult` → `InteractionResult`
4. `Hand` → `InteractionHand`
5. `Text` → `Component`
6. `BlockMirror` → `Mirror`
7. `BlockRotation` → `Rotation`

## Migration Strategy

Since MC 26.3 uses Mojang mappings by default, all code must be updated to use these package names and class names.
