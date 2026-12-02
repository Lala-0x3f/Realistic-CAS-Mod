package realistic_cas.util;

/**
 * Defines all GBU (Guided Bomb Unit) types with their real-world characteristics
 */
public enum BombType {
    // Paveway II Series (Laser-guided)
    GBU_12("gbu_12", 500, BombGuidance.LASER, false, false, 512, 2.5f, 1.0f, 1.0f),
    GBU_16("gbu_16", 1000, BombGuidance.LASER, false, false, 530, 3.0f, 1.2f, 1.5f),
    GBU_10("gbu_10", 2000, BombGuidance.LASER, false, false, 547, 3.5f, 1.5f, 2.0f),

    // Paveway III Series (Enhanced laser-guided)
    GBU_24("gbu_24", 2000, BombGuidance.LASER, false, false, 547, 4.0f, 1.5f, 2.0f),
    GBU_28("gbu_28", 4700, BombGuidance.DUAL_MODE, true, false, 625, 4.8f, 1.5f, 2.5f), // Bunker buster

    // JDAM Series (GPS-guided)
    GBU_29("gbu_29", 2000, BombGuidance.GPS, false, false, 547, 2.8f, 1.2f, 1.5f),
    GBU_30("gbu_30", 1000, BombGuidance.GPS, false, false, 530, 2.3f, 1.0f, 1.0f),
    GBU_31("gbu_31", 2000, BombGuidance.GPS, false, false, 547, 3.2f, 1.5f, 2.0f),
    GBU_32("gbu_32", 1000, BombGuidance.GPS, false, false, 530, 2.8f, 1.2f, 1.5f),

    // Small Diameter Bomb
    GBU_39("gbu_39", 250, BombGuidance.GPS_INS, false, false, 180, 1.8f, 0.6f, 0.6f),

    // Dual Mode (Laser + GPS)
    GBU_48("gbu_48", 500, BombGuidance.LASER, false, false, 512, 2.6f, 1.0f, 1.0f),
    GBU_49("gbu_49", 2000, BombGuidance.LASER, false, false, 547, 4.2f, 1.5f, 2.0f),

    // Penetrator Bombs
    GBU_57("gbu_57", 30000, BombGuidance.GPS_INS, true, false, 539, 10.0f, 2.5f, 8.0f), // MOP - Massive Ordnance Penetrator

    // Anti-ship Weapons
    GBU_62("gbu_62", 500, BombGuidance.GPS, false, false, 512, 2.4f, 1.0f, 1.0f), // QuickStrike-ER naval mine

    // Advanced Weapons
    GBU_53("gbu_53", 250, BombGuidance.MULTI_MODE, false, false, 180, 2.0f, 0.6f, 0.6f), // SDB II
    GBU_64("gbu_64", 500, BombGuidance.GPS, false, true, 512, 2.5f, 1.0f, 1.0f), // Wind Corrected Munitions Dispenser (cluster)
    GBU_72("gbu_72", 5000, BombGuidance.GPS_INS, true, false, 625, 5.5f, 1.5f, 2.5f), // Advanced 5K Penetrator

    // Legacy/Training
    GBU_2("gbu_2", 500, BombGuidance.LASER, false, false, 512, 2.7f, 1.1f, 1.3f),
    GBU_5("gbu_5", 2000, BombGuidance.LASER, false, false, 547, 3.4f, 1.5f, 2.0f);

    private final String id;
    private final int weightLbs;
    private final BombGuidance guidance;
    private final boolean penetrator;
    private final boolean cluster;
    private final int speedKnots;
    private final float explosionRadius;
    private final float width;  // In blocks (MC units)
    private final float length; // In blocks (MC units)

    BombType(String id, int weightLbs, BombGuidance guidance, boolean penetrator,
             boolean cluster, int speedKnots, float explosionRadius, float width, float length) {
        this.id = id;
        this.weightLbs = weightLbs;
        this.guidance = guidance;
        this.penetrator = penetrator;
        this.cluster = cluster;
        this.speedKnots = speedKnots;
        this.explosionRadius = explosionRadius;
        this.width = width;
        this.length = length;
    }

    public String getId() { return id; }
    public int getWeightLbs() { return weightLbs; }
    public BombGuidance getGuidance() { return guidance; }
    public boolean isPenetrator() { return penetrator; }
    public boolean isCluster() { return cluster; }
    public int getSpeedKnots() { return speedKnots; }
    public float getExplosionRadius() { return explosionRadius; }
    public float getWidth() { return width; }
    public float getLength() { return length; }

    /**
     * Calculate penetration depth in blocks
     */
    public int getPenetrationDepth() {
        if (!penetrator) return 0;
        if (weightLbs >= 30000) return 60; // GBU-57 MOP
        if (weightLbs >= 4000) return 28;  // GBU-28, GBU-72 (5K penetrators)
        if (weightLbs >= 2000) return 20;  // GBU-24, GBU-49
        return 10;
    }

    /**
     * Calculate number of submunitions for cluster bombs
     */
    public int getSubmunitionCount() {
        if (!cluster) return 0;
        return 20 + (weightLbs / 50); // More weight = more submunitions
    }
}
