package realistic_cas.util;

import net.minecraft.core.BlockPos;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/**
 * Manages targeting data for CAS operations
 */
public class TargetingSystem {
    private static final Map<UUID, LaserTarget> laserTargets = new HashMap<>();
    private static final Map<UUID, CoordinateTarget> coordinateTargets = new HashMap<>();

    /**
     * Register a laser designation
     */
    public static void registerLaserTarget(UUID playerId, Vec3 position, String targetCode) {
        laserTargets.put(playerId, new LaserTarget(position, targetCode, System.currentTimeMillis()));
    }

    /**
     * Register a coordinate designation
     */
    public static void registerCoordinateTarget(UUID playerId, BlockPos position, String targetCode) {
        coordinateTargets.put(playerId, new CoordinateTarget(position, targetCode, System.currentTimeMillis()));
    }

    /**
     * Get active laser target for a player
     */
    @Nullable
    public static LaserTarget getLaserTarget(UUID playerId) {
        LaserTarget target = laserTargets.get(playerId);
        if (target != null && System.currentTimeMillis() - target.timestamp > 500) {
            // Laser must be continuously updated (500ms timeout = 25 ticks)
            laserTargets.remove(playerId);
            return null;
        }
        return target;
    }

    /**
     * Get coordinate target for a player
     */
    @Nullable
    public static CoordinateTarget getCoordinateTarget(UUID playerId) {
        return coordinateTargets.get(playerId);
    }

    /**
     * Clear laser target
     */
    public static void clearLaserTarget(UUID playerId) {
        laserTargets.remove(playerId);
    }

    /**
     * Clear coordinate target
     */
    public static void clearCoordinateTarget(UUID playerId) {
        coordinateTargets.remove(playerId);
    }

    /**
     * Find target by code (for bomb guidance)
     */
    @Nullable
    public static Vec3 findTargetByCode(String targetCode) {
        // Check laser targets first
        for (LaserTarget target : laserTargets.values()) {
            if (target.code.equals(targetCode)) {
                return target.position;
            }
        }
        // Then coordinate targets
        for (CoordinateTarget target : coordinateTargets.values()) {
            if (target.code.equals(targetCode)) {
                return Vec3.atCenterOf(target.position);
            }
        }
        return null;
    }

    public static class LaserTarget {
        public final Vec3 position;
        public final String code;
        public final long timestamp;

        public LaserTarget(Vec3 position, String code, long timestamp) {
            this.position = position;
            this.code = code;
            this.timestamp = timestamp;
        }
    }

    public static class CoordinateTarget {
        public final BlockPos position;
        public final String code;
        public final long timestamp;

        public CoordinateTarget(BlockPos position, String code, long timestamp) {
            this.position = position;
            this.code = code;
            this.timestamp = timestamp;
        }
    }
}
