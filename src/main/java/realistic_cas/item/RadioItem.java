package realistic_cas.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.component.TooltipDisplay;
import net.minecraft.world.level.Level;
import realistic_cas.util.TargetingSystem;

import java.util.function.Consumer;

/**
 * Radio for calling in airstrikes
 * Opens UI to select bomb type and target
 */
public class RadioItem extends Item {

    public RadioItem(Properties properties) {
        super(properties);
    }

    @Override
    public InteractionResult use(Level world, Player player, InteractionHand hand) {
        if (world.isClientSide()) {
            return InteractionResult.SUCCESS;
        }

        // Check if player has any active targets
        boolean hasLaser = TargetingSystem.getLaserTarget(player.getUUID()) != null;
        boolean hasCoords = TargetingSystem.getCoordinateTarget(player.getUUID()) != null;

        if (!hasLaser && !hasCoords) {
            player.sendOverlayMessage(Component.translatable("message.realistic-cas.no_active_targets")
                .withStyle(ChatFormatting.RED));
            return InteractionResult.FAIL;
        }

        // Open radio UI (will be implemented in client side)
        if (player instanceof ServerPlayer serverPlayer) {
            // For now, send info message
            player.sendOverlayMessage(Component.translatable("message.realistic-cas.radio_online")
                .withStyle(ChatFormatting.GREEN));
            if (hasLaser) {
                var target = TargetingSystem.getLaserTarget(player.getUUID());
                player.sendOverlayMessage(Component.translatable("message.realistic-cas.laser_target_info",
                    target.code,
                    String.format("%.1f", target.position.x),
                    String.format("%.1f", target.position.y),
                    String.format("%.1f", target.position.z))
                    .withStyle(ChatFormatting.GRAY));
            }
            if (hasCoords) {
                var target = TargetingSystem.getCoordinateTarget(player.getUUID());
                player.sendOverlayMessage(Component.translatable("message.realistic-cas.gps_target_info",
                    target.code,
                    String.valueOf(target.position.getX()),
                    String.valueOf(target.position.getY()),
                    String.valueOf(target.position.getZ()))
                    .withStyle(ChatFormatting.GRAY));
            }
            player.sendOverlayMessage(Component.translatable("message.realistic-cas.right_click_bomb")
                .withStyle(ChatFormatting.GRAY));
        }

        return InteractionResult.SUCCESS;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, TooltipDisplay display, Consumer<Component> builder, TooltipFlag type) {
        super.appendHoverText(stack, context, display, builder, type);

        // Explain its role in calling strikes
        builder.accept(Component.translatable("item.realistic-cas.radio.description")
            .withStyle(ChatFormatting.GRAY));

        builder.accept(Component.empty());

        // List compatible guidance requirements
        builder.accept(Component.translatable("item.realistic-cas.radio.guidance_header")
            .withStyle(ChatFormatting.YELLOW));
        builder.accept(Component.translatable("item.realistic-cas.radio.guidance.laser")
            .withStyle(ChatFormatting.GRAY));
        builder.accept(Component.translatable("item.realistic-cas.radio.guidance.gps")
            .withStyle(ChatFormatting.GRAY));
        builder.accept(Component.translatable("item.realistic-cas.radio.guidance.dual")
            .withStyle(ChatFormatting.GRAY));

        builder.accept(Component.empty());

        // Usage instructions
        builder.accept(Component.translatable("item.realistic-cas.radio.usage.check")
            .withStyle(ChatFormatting.DARK_GRAY));
        builder.accept(Component.translatable("item.realistic-cas.radio.usage.launch")
            .withStyle(ChatFormatting.DARK_GRAY));
    }
}
