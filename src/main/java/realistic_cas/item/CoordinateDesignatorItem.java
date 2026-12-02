package realistic_cas.item;

import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.component.CustomData;
import net.minecraft.world.item.component.TooltipDisplay;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.HitResult;
import net.minecraft.ChatFormatting;
import realistic_cas.util.TargetingSystem;

import java.util.Random;
import java.util.function.Consumer;

/**
 * Coordinate designator for GPS-guided munitions
 * Records target coordinates - no continuous designation needed
 */
public class CoordinateDesignatorItem extends Item {
    private static final Random RANDOM = new Random();
    private static final double MAX_RANGE = 200.0;

    public CoordinateDesignatorItem(Properties settings) {
        super(settings);
    }

    @Override
    public InteractionResult use(Level world, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);

        if (world.isClientSide()) {
            return InteractionResult.SUCCESS;
        }

        // Raycast to find target block
        var start = player.getEyePosition(1.0F);
        var direction = player.getViewVector(1.0F);
        var end = start.add(direction.scale(MAX_RANGE));

        BlockHitResult hit = world.clip(new ClipContext(
            start, end,
            ClipContext.Block.OUTLINE,
            ClipContext.Fluid.NONE,
            player
        ));

        if (hit.getType() == HitResult.Type.BLOCK) {
            BlockPos targetPos = hit.getBlockPos();

            // Generate or get target code
            String targetCode = getOrCreateTargetCode(stack);

            // Store coordinates in item NBT
            var nbt = stack.getOrDefault(DataComponents.CUSTOM_DATA, CustomData.EMPTY).copyTag();
            nbt.putInt("TargetX", targetPos.getX());
            nbt.putInt("TargetY", targetPos.getY());
            nbt.putInt("TargetZ", targetPos.getZ());
            nbt.putBoolean("HasTarget", true);
            stack.set(DataComponents.CUSTOM_DATA, CustomData.of(nbt));

            // Register coordinate target
            TargetingSystem.registerCoordinateTarget(player.getUUID(), targetPos, targetCode);

            player.sendSystemMessage(Component.translatable("message.realistic-cas.coordinates_locked",
                targetCode,
                String.valueOf(targetPos.getX()),
                String.valueOf(targetPos.getY()),
                String.valueOf(targetPos.getZ()))
                .withStyle(ChatFormatting.GREEN));

            player.sendOverlayMessage(Component.translatable("message.realistic-cas.coordinates_uploaded")
                .withStyle(ChatFormatting.GRAY));

            return InteractionResult.SUCCESS;
        }

        player.sendOverlayMessage(Component.translatable("message.realistic-cas.no_target")
            .withStyle(ChatFormatting.RED));
        return InteractionResult.FAIL;
    }

    private String getOrCreateTargetCode(ItemStack stack) {
        var nbt = stack.getOrDefault(DataComponents.CUSTOM_DATA, CustomData.EMPTY);

        if (nbt.copyTag().contains("TargetCode")) {
            return nbt.copyTag().getString("TargetCode").orElse("");
        }

        // Generate 4-digit code
        String code = String.format("%04d", RANDOM.nextInt(10000));
        var newNbt = nbt.copyTag();
        newNbt.putString("TargetCode", code);
        stack.set(DataComponents.CUSTOM_DATA, CustomData.of(newNbt));

        return code;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, TooltipDisplay display, Consumer<Component> builder, TooltipFlag type) {
        super.appendHoverText(stack, context, display, builder, type);

        // Explain one-time lock functionality
        builder.accept(Component.translatable("item.realistic-cas.coordinate_designator.type")
            .withStyle(ChatFormatting.YELLOW));

        // Show range
        builder.accept(Component.translatable("item.realistic-cas.coordinate_designator.range",
            (int) MAX_RANGE).withStyle(ChatFormatting.GRAY));

        // Note that it's for fixed targets only
        builder.accept(Component.translatable("item.realistic-cas.coordinate_designator.fixed_target")
            .withStyle(ChatFormatting.GRAY));

        builder.accept(Component.empty());

        // Usage instructions
        builder.accept(Component.translatable("item.realistic-cas.coordinate_designator.usage")
            .withStyle(ChatFormatting.DARK_GRAY));

        // Show if coordinates are locked
        var nbt = stack.getOrDefault(DataComponents.CUSTOM_DATA, CustomData.EMPTY);
        if (nbt.copyTag().contains("HasTarget") && nbt.copyTag().getBoolean("HasTarget").orElse(false)) {
            builder.accept(Component.empty());
            int x = nbt.copyTag().getInt("TargetX").orElse(0);
            int y = nbt.copyTag().getInt("TargetY").orElse(0);
            int z = nbt.copyTag().getInt("TargetZ").orElse(0);
            builder.accept(Component.translatable("item.realistic-cas.coordinate_designator.locked", x, y, z)
                .withStyle(ChatFormatting.GREEN));
        }
    }
}
