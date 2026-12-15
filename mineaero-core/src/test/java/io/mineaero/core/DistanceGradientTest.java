package io.mineaero.core;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

class DistanceGradientTest {
    private static final double EPS = 1e-9;

    @Test
    void floorAtOriginAndFullBeyondRamp() {
        assertEquals(0.25, DistanceGradient.acceptance(0, 0.25, 1000, 15000, 1.0, false, 0.7), EPS);
        assertEquals(1.0, DistanceGradient.acceptance(15000, 0.25, 1000, 15000, 1.0, false, 0.7), EPS);
        assertEquals(1.0, DistanceGradient.acceptance(1_000_000, 0.25, 1000, 15000, 1.0, false, 0.7), EPS);
    }

    @Test
    void smoothstepMidpointAndUndergroundMultiplier() {
        // t=0.5 -> smoothstep 0.5 -> 0.25 + 0.75*0.5
        assertEquals(0.625, DistanceGradient.acceptance(8000, 0.25, 1000, 15000, 1.0, false, 0.7), EPS);
        assertEquals(0.625 * 0.7, DistanceGradient.acceptance(8000, 0.25, 1000, 15000, 1.0, true, 0.7), EPS);
    }

    @Test
    void globalScaleAndClamp() {
        assertEquals(0.5, DistanceGradient.acceptance(20000, 0.25, 1000, 15000, 0.5, false, 0.7), EPS);
        assertEquals(1.0, DistanceGradient.acceptance(20000, 0.25, 1000, 15000, 5.0, false, 0.7), EPS);
        assertEquals(0.0, DistanceGradient.acceptance(0, 0.0, 1000, 15000, 1.0, false, 0.7), EPS);
    }

    @Test
    void rollIsDeterministicAndInRange() {
        double a = DistanceGradient.roll(20261124L, "alexscaves:ocean_trench", 17, -42);
        double b = DistanceGradient.roll(20261124L, "alexscaves:ocean_trench", 17, -42);
        assertEquals(a, b, EPS);
        assertTrue(a >= 0.0 && a < 1.0);
        // accepts() must agree with roll < p at the floor.
        boolean expected = a < 0.25;
        assertEquals(expected, DistanceGradient.accepts(20261124L, "alexscaves:ocean_trench", 17, -42, 0, 0.25, 1000, 15000, 1.0, false, 0.7));
    }
}
