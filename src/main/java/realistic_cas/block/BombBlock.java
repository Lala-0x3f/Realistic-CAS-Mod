package realistic_cas.block;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.jetbrains.annotations.Nullable;
import realistic_cas.util.BombType;
import net.minecraft.world.level.block.SoundType;

/**
 * Decorative bomb block - displays bomb as a physical object
 */
public class BombBlock extends BaseEntityBlock {
    public static final EnumProperty<Direction> FACING = BlockStateProperties.HORIZONTAL_FACING;
    private final BombType bombType;

    public BombBlock(BombType bombType, ResourceKey<Block> key) {
        super(Properties.of()
            .setId(key)
            .strength(2.0f)
            .noOcclusion()
            .sound(SoundType.METAL));
        this.bombType = bombType;
        registerDefaultState(getStateDefinition().any().setValue(FACING, Direction.NORTH));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FACING);
    }

    @Nullable
    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }

    @Override
    protected BlockState rotate(BlockState state, Rotation rotation) {
        return state.setValue(FACING, rotation.rotate(state.getValue(FACING)));
    }

    @Override
    protected BlockState mirror(BlockState state, Mirror mirror) {
        return state.rotate(mirror.getRotation(state.getValue(FACING)));
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter world, BlockPos pos, CollisionContext context) {
        // Create approximate bomb shape based on dimensions
        double width = bombType.getWidth() * 16.0 / 2.0;  // Convert to pixels, center
        double length = bombType.getLength() * 16.0;
        double height = width * 2;

        double minX = 8 - width / 2;
        double maxX = 8 + width / 2;
        double minY = 0;
        double maxY = height;
        double minZ = 8 - length / 2;
        double maxZ = 8 + length / 2;

        return Shapes.box(minX / 16.0, minY / 16.0, minZ / 16.0,
                                   maxX / 16.0, maxY / 16.0, maxZ / 16.0);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level world, BlockPos pos,
                                  Player player, BlockHitResult hit) {
        if (!world.isClientSide()) {
            player.sendSystemMessage(Component.literal(String.format("§7%s - %d lbs - %s",
                bombType.getId().toUpperCase().replace("_", "-"),
                bombType.getWeightLbs(),
                bombType.getGuidance().getDisplayName())));
        }
        return InteractionResult.SUCCESS;
    }

    @Nullable
    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new BombBlockEntity(pos, state, bombType);
    }

    @Override
    protected RenderShape getRenderShape(BlockState state) {
        return RenderShape.MODEL;
    }

    public BombType getBombType() {
        return bombType;
    }
}
