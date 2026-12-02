package realistic_cas.item;

import net.minecraft.ChatFormatting;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.component.CustomData;
import net.minecraft.world.item.component.TooltipDisplay;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;
import realistic_cas.util.TargetingSystem;

import java.util.Random;
import java.util.function.Consumer;

/**
 * Laser designator for guiding laser-guided munitions
 * Requires continuous line of sight to target
 */
public class LaserDesignatorItem extends Item {
    private final LaserDesignatorType type;
    private static final Random RANDOM = new Random();

    public LaserDesignatorItem(Properties settings, LaserDesignatorType type) {
        super(settings);
        this.type = type;
    }

    @Override
    public InteractionResult use(Level world, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);

        if (world.isClientSide()) {
            return InteractionResult.SUCCESS;
        }

        // Check if player is crouching for tripod-mounted designators
        if (type.requiresTripod() && !player.isShiftKeyDown()) {
            player.sendOverlayMessage(Component.translatable("message.realistic-cas.laser_requires_deployment", type.getDisplayName())
                .withStyle(ChatFormatting.RED));
            return InteractionResult.FAIL;
        }

        // Start continuous use
        player.startUsingItem(hand);
        return InteractionResult.CONSUME;
    }

    private void updateLaserDesignation(Level world, Player player, ItemStack stack) {
        // Perform raycast to find target
        Vec3 start = player.getEyePosition(1.0F);
        Vec3 direction = player.getViewVector(1.0F);
        Vec3 end = start.add(direction.scale(type.getMaxRange()));

        HitResult hit = world.clip(new ClipContext(
            start, end,
            ClipContext.Block.OUTLINE,
            ClipContext.Fluid.NONE,
            player
        ));

        if (hit.getType() != HitResult.Type.MISS) {
            Vec3 targetPos = hit.getLocation();

            // Add shake/inaccuracy for handheld designators
            if (type.getShakeAmount() > 0 && !player.isShiftKeyDown()) {
                targetPos = targetPos.add(
                    (RANDOM.nextDouble() - 0.5) * type.getShakeAmount(),
                    (RANDOM.nextDouble() - 0.5) * type.getShakeAmount(),
                    (RANDOM.nextDouble() - 0.5) * type.getShakeAmount()
                );
            }

            // Generate target code from NBT or create new one
            String targetCode = getOrCreateTargetCode(stack);

            // Register laser target
            TargetingSystem.registerLaserTarget(player.getUUID(), targetPos, targetCode);

            // Send feedback every 20 ticks (1 second)
            if (player.tickCount % 20 == 0) {
                player.sendOverlayMessage(Component.translatable("message.realistic-cas.lasing_target",
                    targetCode,
                    String.format("%.1f", targetPos.x),
                    String.format("%.1f", targetPos.y),
                    String.format("%.1f", targetPos.z))
                    .withStyle(ChatFormatting.GREEN));
            }
        } else if (player.tickCount % 20 == 0) {
            player.sendOverlayMessage(Component.translatable("message.realistic-cas.no_target")
                .withStyle(ChatFormatting.RED));
        }
    }

    @Override
    public void onUseTick(Level world, LivingEntity user, ItemStack stack, int remainingUseTicks) {
        // Continuously update laser designation while held
        if (!world.isClientSide() && user instanceof Player player) {
            updateLaserDesignation(world, player, stack);
        }
    }

    @Override
    public int getUseDuration(ItemStack stack, LivingEntity user) {
        return 72000; // Can be used continuously (1 hour)
    }

    @Override
    public ItemStack finishUsingItem(ItemStack stack, Level world, LivingEntity user) {
        // Clear laser target when user stops lasing
        if (!world.isClientSide() && user instanceof Player player) {
            TargetingSystem.clearLaserTarget(player.getUUID());
            player.sendOverlayMessage(Component.translatable("message.realistic-cas.laser_designation_ended")
                .withStyle(ChatFormatting.RED));
        }
        return stack;
    }

    @Override
    public boolean releaseUsing(ItemStack stack, Level world, LivingEntity user, int remainingUseTicks) {
        // Clear laser target when user stops lasing
        if (!world.isClientSide() && user instanceof Player player) {
            TargetingSystem.clearLaserTarget(player.getUUID());
            player.sendOverlayMessage(Component.translatable("message.realistic-cas.laser_designation_ended")
                .withStyle(ChatFormatting.RED));
        }
        return true;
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

    public LaserDesignatorType getType() {
        return type;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, TooltipDisplay display, Consumer<Component> builder, TooltipFlag flag) {
        super.appendHoverText(stack, context, display, builder, flag);

        // Show type (Handheld vs Tripod-Mounted)
        String typeKey = this.type.requiresTripod() ?
            "item.realistic-cas.laser_designator.type.tripod" :
            "item.realistic-cas.laser_designator.type.handheld";
        builder.accept(Component.translatable(typeKey).withStyle(ChatFormatting.YELLOW));

        // Display max range
        builder.accept(Component.translatable("item.realistic-cas.laser_designator.range",
            (int) this.type.getMaxRange()).withStyle(ChatFormatting.GRAY));

        // Show accuracy level
        if (this.type.getShakeAmount() > 0) {
            builder.accept(Component.translatable("item.realistic-cas.laser_designator.accuracy.unstable")
                .withStyle(ChatFormatting.YELLOW));
        } else {
            builder.accept(Component.translatable("item.realistic-cas.laser_designator.accuracy.stable")
                .withStyle(ChatFormatting.GREEN));
        }

        builder.accept(Component.empty());

        // Usage instructions
        if (this.type.requiresTripod()) {
            builder.accept(Component.translatable("item.realistic-cas.laser_designator.usage.tripod")
                .withStyle(ChatFormatting.DARK_GRAY));
        } else {
            builder.accept(Component.translatable("item.realistic-cas.laser_designator.usage.handheld")
                .withStyle(ChatFormatting.DARK_GRAY));
        }
        builder.accept(Component.translatable("item.realistic-cas.laser_designator.usage.continuous")
            .withStyle(ChatFormatting.DARK_GRAY));
    }
}
