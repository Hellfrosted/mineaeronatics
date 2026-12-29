package io.mineaero.core;

/**
 * Pure distance-gradient math for structure-start acceptance.
 *
 * <p>Surface structures: acceptance probability rises smoothly from
 * {@code floor} at {@code rampStart} blocks from world origin to 1.0 at
 * {@code rampEnd} blocks (smoothstep). Beyond {@code rampEnd} the
 * effective value is {@code globalScale} (config density knob, ±20%
 * around current config density by default 1.0). Underground structures
 * additionally multiply by {@code undergroundMultiplier}.</p>
 */
public final class DistanceGradient {
    private DistanceGradient() {
    }

    public static double acceptance(
            double distanceBlocks,
            double floor,
            double rampStart,
            double rampEnd,
            double globalScale,
            boolean underground,
            double undergroundMultiplier) {
        // Swapped bounds (end <= start) collapse to a step at rampStart;
        // the mixin warns once when it sees this config.
        rampEnd = Math.max(rampEnd, rampStart);
        double base;
        if (distanceBlocks <= rampStart) {
            base = floor;
        } else if (distanceBlocks >= rampEnd) {
            base = 1.0;
        } else {
            double t = (distanceBlocks - rampStart) / (rampEnd - rampStart);
            double smooth = t * t * (3.0 - 2.0 * t);
            base = floor + (1.0 - floor) * smooth;
        }
        double result = base * globalScale;
        if (underground) {
            result *= undergroundMultiplier;
        }
        return Math.clamp(result, 0.0, 1.0);
    }

    /**
     * Deterministic roll in [0, 1) derived from world seed, structure id
     * and start chunk position, so a given start is always in or out for
     * a given seed regardless of generation order.
     */
    public static double roll(long worldSeed, String structureId, int chunkX, int chunkZ) {
        long h = worldSeed;
        h ^= structureId.hashCode() * 0x9E3779B97F4A7C15L;
        h ^= (chunkX * 0xC2B2AE3D27D4EB4FL) ^ (chunkZ * 0x165667B19E3779F9L);
        // SplitMix64 finalizer
        h ^= h >>> 30;
        h *= 0xBF58476D1CE4E5B9L;
        h ^= h >>> 27;
        h *= 0x94D049BB133111EBL;
        h ^= h >>> 31;
        return (h >>> 11) * 0x1.0p-53;
    }

    public static boolean accepts(
            long worldSeed,
            String structureId,
            int chunkX,
            int chunkZ,
            double distanceBlocks,
            double floor,
            double rampStart,
            double rampEnd,
            double globalScale,
            boolean underground,
            double undergroundMultiplier) {
        double p = acceptance(distanceBlocks, floor, rampStart, rampEnd, globalScale, underground, undergroundMultiplier);
        return roll(worldSeed, structureId, chunkX, chunkZ) < p;
    }
}
