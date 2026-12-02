package realistic_cas.util;

/**
 * Guidance types for bombs
 */
public enum BombGuidance {
    LASER("Laser-Guided", true, false),
    GPS("GPS-Guided", false, true),
    GPS_INS("GPS/INS", false, true),
    DUAL_MODE("Laser/GPS", true, true),
    MULTI_MODE("Multi-Mode", true, true);

    private final String displayName;
    private final boolean requiresLaser;
    private final boolean requiresCoordinates;

    BombGuidance(String displayName, boolean requiresLaser, boolean requiresCoordinates) {
        this.displayName = displayName;
        this.requiresLaser = requiresLaser;
        this.requiresCoordinates = requiresCoordinates;
    }

    public String getDisplayName() { return displayName; }
    public boolean requiresLaser() { return requiresLaser; }
    public boolean requiresCoordinates() { return requiresCoordinates; }
}
