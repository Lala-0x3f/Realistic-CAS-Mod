package realistic_cas.entity;

import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.entity.projectile.ProjectileUtil;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.storage.ValueInput;
import net.minecraft.world.level.storage.ValueOutput;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.EntityHitResult;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;
import realistic_cas.util.BombType;
import realistic_cas.util.TargetingSystem;

/**
 * Guided bomb entity - flies toward target and explodes on impact
 */
public class GuidedBombEntity extends Projectile {
    private static final EntityDataAccessor<String> TARGET_CODE = SynchedEntityData.defineId(
        GuidedBombEntity.class, EntityDataSerializers.STRING);
    private static final EntityDataAccessor<Integer> BOMB_TYPE_ID = SynchedEntityData.defineId(
        GuidedBombEntity.class, EntityDataSerializers.INT);

    private BombType bombType;
    private Vec3 targetPosition;
    private int ticksInAir = 0;
    private boolean hasImpacted = false;

    public GuidedBombEntity(EntityType<? extends GuidedBombEntity> entityType, Level level) {
        super(entityType, level);
        this.bombType = BombType.GBU_12;
    }

    public GuidedBombEntity(Level level, BombType bombType) {
        super(ModEntities.GUIDED_BOMB, level);
        this.bombType = bombType;
        this.entityData.set(BOMB_TYPE_ID, bombType.ordinal());
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder builder) {
        builder.define(TARGET_CODE, "");
        builder.define(BOMB_TYPE_ID, 0);
    }

    public void setTargetCode(String code) {
        this.entityData.set(TARGET_CODE, code);
    }

    public String getTargetCode() {
        return this.entityData.get(TARGET_CODE);
    }

    @Override
    public void tick() {
        super.tick();

        if (hasImpacted) {
            return;
        }

        ticksInAir++;

        // Update bomb type from synched data
        if (this.level().isClientSide()) {
            int typeId = this.entityData.get(BOMB_TYPE_ID);
            if (typeId >= 0 && typeId < BombType.values().length) {
                this.bombType = BombType.values()[typeId];
            }
        }

        // Find target position (update every 10 ticks to align with 500ms timeout)
        if (targetPosition == null || ticksInAir % 10 == 0) {
            String code = getTargetCode();
            if (!code.isEmpty()) {
                Vec3 newTarget = TargetingSystem.findTargetByCode(code);
                if (newTarget != null) {
                    targetPosition = newTarget;
                }
            }
        }

        // Apply guidance
        if (targetPosition != null) {
            Vec3 currentPos = this.position();
            Vec3 direction = targetPosition.subtract(currentPos).normalize();

            // Terminal guidance gets more accurate
            double accuracy = Math.min(1.0, ticksInAir / 100.0);

            // Current velocity
            Vec3 velocity = this.getDeltaMovement();

            // Mix gravity and guidance
            double terminalVelocity = bombType.getSpeedKnots() / 20.0; // Convert to blocks/tick
            Vec3 targetVelocity = direction.scale(terminalVelocity);

            // Blend current velocity with target velocity
            Vec3 newVelocity = velocity.scale(1.0 - accuracy * 0.1)
                .add(targetVelocity.scale(accuracy * 0.1))
                .add(0, -0.05, 0); // Gravity

            this.setDeltaMovement(newVelocity);
        } else {
            // No guidance - just fall
            this.addDeltaMovement(new Vec3(0, -0.08, 0));
        }

        // Particle effects
        if (this.level().isClientSide() && ticksInAir % 2 == 0) {
            this.level().addParticle(ParticleTypes.SMOKE,
                this.getX(), this.getY(), this.getZ(),
                0, 0, 0);
        }

        // Check collision
        HitResult hitResult = ProjectileUtil.getHitResultOnMoveVector(this, this::canHitEntity);
        if (hitResult.getType() != HitResult.Type.MISS) {
            this.onHit(hitResult);
        }

        // Move
        Vec3 movement = this.getDeltaMovement();
        this.setPos(this.getX() + movement.x,
                    this.getY() + movement.y,
                    this.getZ() + movement.z);

        // Despawn if too old
        if (ticksInAir > 1200) { // 60 seconds
            this.discard();
        }
    }

    @Override
    protected void onHitBlock(BlockHitResult blockHitResult) {
        super.onHitBlock(blockHitResult);
        if (!this.level().isClientSide() && !hasImpacted) {
            explode();
        }
    }

    @Override
    protected void onHitEntity(EntityHitResult entityHitResult) {
        super.onHitEntity(entityHitResult);
        if (!this.level().isClientSide() && !hasImpacted) {
            explode();
        }
    }

    private void explode() {
        hasImpacted = true;
        Level level = this.level();

        if (level instanceof ServerLevel serverLevel) {
            BlockPos impactPos = this.blockPosition();

            // Handle penetrator bombs
            if (bombType.isPenetrator()) {
                int penetrationDepth = bombType.getPenetrationDepth();
                impactPos = impactPos.below(penetrationDepth);
            }

            // Create explosion
            float power = bombType.getExplosionRadius();
            serverLevel.explode(
                this,
                this.getX(),
                impactPos.getY(),
                this.getZ(),
                power,
                Level.ExplosionInteraction.TNT
            );

            // Handle cluster bombs
            if (bombType.isCluster()) {
                int submunitions = bombType.getSubmunitionCount();
                for (int i = 0; i < submunitions; i++) {
                    double offsetX = (level().getRandom().nextDouble() - 0.5) * 20;
                    double offsetZ = (level().getRandom().nextDouble() - 0.5) * 20;

                    serverLevel.explode(
                        this,
                        this.getX() + offsetX,
                        this.getY() - 10,
                        this.getZ() + offsetZ,
                        2.0f,
                        Level.ExplosionInteraction.TNT
                    );
                }
            }
        }

        this.discard();
    }

    @Override
    public void addAdditionalSaveData(ValueOutput output) {
        super.addAdditionalSaveData(output);
        output.putString("TargetCode", getTargetCode());
        output.putString("BombType", bombType.name());
        output.putInt("TicksInAir", ticksInAir);
    }

    @Override
    public void readAdditionalSaveData(ValueInput input) {
        super.readAdditionalSaveData(input);
        if (input.getString("TargetCode").isPresent()) {
            setTargetCode(input.getStringOr("TargetCode", ""));
        }
        if (input.getString("BombType").isPresent()) {
            try {
                this.bombType = BombType.valueOf(input.getStringOr("BombType", BombType.GBU_12.name()));
                this.entityData.set(BOMB_TYPE_ID, bombType.ordinal());
            } catch (IllegalArgumentException e) {
                this.bombType = BombType.GBU_12;
            }
        }
        this.ticksInAir = input.getIntOr("TicksInAir", 0);
    }

    @Override
    public boolean isPickable() {
        return !hasImpacted;
    }

    @Override
    protected boolean canHitEntity(Entity entity) {
        return super.canHitEntity(entity) && !entity.isSpectator();
    }

    public BombType getBombType() {
        return bombType;
    }
}
