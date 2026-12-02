package realistic_cas.item;

/**
 * Types of laser designators with different characteristics
 */
public enum LaserDesignatorType {
    // Portable handheld
    LLDR("LLDR", 100, 5, false, 1),
    LLDR_2H("LLDR 2H", 150, 3, false, 2),

    // Tripod-mounted
    GLTD_II("GLTD II", 300, 1, true, 3),
    GLTD_III("GLTD III", 400, 0.5f, true, 4),
    JTAC_LTD("JTAC LTD", 500, 0.3f, true, 5);

    private final String displayName;
    private final double maxRange;
    private final float shakeAmount; // Crosshair shake
    private final boolean requiresTripod;
    private final int powerLevel; // 1-5, affects accuracy

    LaserDesignatorType(String displayName, double maxRange, float shakeAmount,
                        boolean requiresTripod, int powerLevel) {
        this.displayName = displayName;
        this.maxRange = maxRange;
        this.shakeAmount = shakeAmount;
        this.requiresTripod = requiresTripod;
        this.powerLevel = powerLevel;
    }

    public String getDisplayName() { return displayName; }
    public double getMaxRange() { return maxRange; }
    public float getShakeAmount() { return shakeAmount; }
    public boolean requiresTripod() { return requiresTripod; }
    public int getPowerLevel() { return powerLevel; }
}
