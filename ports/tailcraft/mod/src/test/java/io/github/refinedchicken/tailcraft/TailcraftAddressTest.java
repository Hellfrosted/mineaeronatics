package io.github.refinedchicken.tailcraft;

import org.junit.jupiter.api.Test;
import java.util.Base64;
import static org.junit.jupiter.api.Assertions.*;

class TailcraftAddressTest {
    /** A real address produced by tailcraft-helper (throwaway key). */
    static final String REAL = "tcpGFwWCBzTJ9SkvyjxZegO0oxpSqSs1oFK280E81M9cIJyj07J2FrWCDdk_rJb4LULuZLn3QV3BUBujUsensmCFcX9TJTGCQ3GGFxWCDWUybtANWPlp7ChCee5em8rVBKGwjC0YibXz7_3YKsUWFpGQEt";

    /**
     * An address of exactly {@code bytes} decoded bytes whose first byte is {@code first}, so a
     * case can isolate one guard: the length checks, the character filter and the CBOR header
     * check all pass here.
     */
    private static String sized(int bytes, int first) {
        byte[] raw = new byte[bytes];
        raw[0] = (byte) first;
        for (int i = 1; i < bytes; i++) raw[i] = (byte) ((i * 37 + 11) & 0xFF);
        return "tc" + Base64.getUrlEncoder().withoutPadding().encodeToString(raw);
    }

    /** 80 characters (58 bytes): the shortest string the length floor admits. */
    private static final String MIN_LENGTH = sized(58, 0xA0);
    /** 1024 characters (766 bytes): the longest string the length ceiling admits. */
    private static final String MAX_LENGTH = sized(766, 0xA0);

    @Test void acceptsRealAddress() { assertTrue(TailcraftAddress.isAddress(REAL)); }
    @Test void acceptsSurroundingWhitespace() { assertTrue(TailcraftAddress.isAddress("  " + REAL + "\n")); }

    @Test void acceptsAddressesAtTheLengthBoundaries() {
        assertEquals(80, MIN_LENGTH.length());
        assertEquals(1024, MAX_LENGTH.length());
        assertTrue(TailcraftAddress.isAddress(MIN_LENGTH));
        assertTrue(TailcraftAddress.isAddress(MAX_LENGTH));
    }

    @Test void rejectsOneCharacterShortOfTheFloor() {
        String short_ = MIN_LENGTH.substring(0, MIN_LENGTH.length() - 1);
        assertEquals(79, short_.length());
        assertFalse(TailcraftAddress.isAddress(short_));
    }

    @Test void rejectsOneCharacterOverTheCeiling() {
        String long_ = MAX_LENGTH + "A";
        assertEquals(1025, long_.length());
        assertFalse(TailcraftAddress.isAddress(long_));
    }

    @Test void rejectsAShortWellFormedAddress() {
        // Valid base64url decoding to a CBOR empty-map header, but far shorter than a real one:
        // the only guard that can reject this is the length floor.
        assertFalse(TailcraftAddress.isAddress("tcoAAA"));
    }

    @Test void rejectsANonMapCborHeader() {
        assertEquals(MIN_LENGTH.length(), sized(58, 0xF6).length());
        assertFalse(TailcraftAddress.isAddress(sized(58, 0xF6)));
    }

    @Test void rejectsARightLengthAddressWithoutThePrefix() {
        // Only the prefix guard can reject this: the length, the character set, the decode and
        // the CBOR header all pass.
        String wrongPrefix = "zz" + MIN_LENGTH.substring(2);
        assertEquals(MIN_LENGTH.length(), wrongPrefix.length());
        assertFalse(TailcraftAddress.isAddress(wrongPrefix));
    }

    @Test void rejectsBase64Padding() {
        // The JDK decoder accepts '=' padding, so the character filter is what keeps a padded
        // address out; without it the result would differ from the unpadded one.
        String padded = MIN_LENGTH + "==";
        assertTrue(TailcraftAddress.isAddress(MIN_LENGTH));
        assertFalse(TailcraftAddress.isAddress(padded));
    }

    @Test void rejectsHostnames() {
        assertFalse(TailcraftAddress.isAddress("localhost"));
        assertFalse(TailcraftAddress.isAddress("tcraft.net"));
        assertFalse(TailcraftAddress.isAddress("tc"));
        assertFalse(TailcraftAddress.isAddress("tc" + "a".repeat(100)));
        assertFalse(TailcraftAddress.isAddress(REAL + ".example.com"));
        assertFalse(TailcraftAddress.isAddress(REAL + ":25565"));
        assertFalse(TailcraftAddress.isAddress(null));
    }
}
