package realistic_cas.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.component.TooltipDisplay;
import net.minecraft.world.level.Level;
import realistic_cas.block.ModBlocks;
import realistic_cas.entity.GuidedBombEntity;
import realistic_cas.util.BombType;
import realistic_cas.util.TargetingSystem;

import java.util.function.Consumer;

/**
 * Bomb item - can be placed as decoration or launched via radio
 */
public class BombItem extends BlockItem {
    private final BombType bombType;

    public BombItem(Item.Properties settings, BombType bombType) {
        super(ModBlocks.getBombBlock(bombType), settings);
        this.bombType = bombType;
    }

    @Override
    public InteractionResult use(Level world, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);

        // Check if player is holding radio in other hand
        ItemStack otherHand = player.getItemInHand(hand == InteractionHand.MAIN_HAND ? InteractionHand.OFF_HAND : InteractionHand.MAIN_HAND);

        if (otherHand.getItem() instanceof RadioItem) {
            if (!world.isClientSide()) {
                return launchBomb(world, player, stack);
            }
            return InteractionResult.SUCCESS;
        }

        // Otherwise, place as block
        return super.use(world, player, hand);
    }

    private InteractionResult launchBomb(Level world, Player player, ItemStack stack) {
        // Check guidance requirements
        var guidance = bombType.getGuidance();
        String laserTargetCode = null;
        String coordTargetCode = null;

        // Check for laser designation
        if (guidance.requiresLaser()) {
            var laserTarget = TargetingSystem.getLaserTarget(player.getUUID());
            if (laserTarget == null) {
                player.sendSystemMessage(Component.translatable("message.realistic-cas.requires_laser",
                    bombType.getId().toUpperCase())
                    .withStyle(ChatFormatting.RED));
                return InteractionResult.FAIL;
            }
            laserTargetCode = laserTarget.code;
        }

        // Check for GPS coordinates (optional fallback for dual-mode)
        if (guidance.requiresCoordinates()) {
            var coordTarget = TargetingSystem.getCoordinateTarget(player.getUUID());
            if (coordTarget == null && !guidance.requiresLaser()) {
                // GPS-only bombs require coordinates
                player.sendSystemMessage(Component.translatable("message.realistic-cas.requires_coordinates",
                    bombType.getId().toUpperCase())
                    .withStyle(ChatFormatting.RED));
                return InteractionResult.FAIL;
            }
            if (coordTarget != null) {
                coordTargetCode = coordTarget.code;
            }
        }

        // Spawn bomb entity high above player
        GuidedBombEntity bomb = new GuidedBombEntity(world, bombType);
        bomb.setPos(player.getX(), player.getY() + 150, player.getZ());
        bomb.setOwner(player);

        // Set target code - prefer laser, fallback to GPS
        String targetCode = laserTargetCode != null ? laserTargetCode : coordTargetCode;
        if (targetCode != null) {
            bomb.setTargetCode(targetCode);
        }

        world.addFreshEntity(bomb);

        // Consume item
        if (!player.isCreative()) {
            stack.shrink(1);
        }

        // Send appropriate feedback message
        String guidanceMode = laserTargetCode != null ? "LASER" : "GPS";
        player.sendSystemMessage(Component.translatable("message.realistic-cas.bomb_inbound",
            bombType.getId().toUpperCase().replace("_", "-"),
            guidanceMode)
            .withStyle(ChatFormatting.GREEN));

        return InteractionResult.SUCCESS;
    }

    @Override
    public void appendHoverText(ItemStack stack, Item.TooltipContext context, TooltipDisplay display, Consumer<Component> builder, TooltipFlag type) {
        super.appendHoverText(stack, context, display, builder, type);

        builder.accept(Component.translatable("tooltip.realistic-cas.weight",
            String.valueOf(bombType.getWeightLbs()))
            .withStyle(ChatFormatting.GRAY));
        builder.accept(Component.translatable("tooltip.realistic-cas.guidance",
            bombType.getGuidance().getDisplayName())
            .withStyle(ChatFormatting.GRAY));

        if (bombType.isPenetrator()) {
            builder.accept(Component.translatable("tooltip.realistic-cas.penetrator")
                .withStyle(ChatFormatting.YELLOW));
        }
        if (bombType.isCluster()) {
            builder.accept(Component.translatable("tooltip.realistic-cas.cluster")
                .withStyle(ChatFormatting.YELLOW));
        }

        builder.accept(Component.empty());
        builder.accept(Component.translatable("tooltip.realistic-cas.place")
            .withStyle(ChatFormatting.DARK_GRAY));
        builder.accept(Component.translatable("tooltip.realistic-cas.launch")
            .withStyle(ChatFormatting.DARK_GRAY));
    }

    public BombType getBombType() {
        return bombType;
    }
}
