package io.mineaero.core;

import java.util.List;
import net.neoforged.neoforge.common.ModConfigSpec;

public final class MineaeroConfig {
    public static final ModConfigSpec SPEC;

    public static final ModConfigSpec.DoubleValue SURFACE_FLOOR;
    public static final ModConfigSpec.DoubleValue RAMP_START_BLOCKS;
    public static final ModConfigSpec.DoubleValue RAMP_END_BLOCKS;
    public static final ModConfigSpec.DoubleValue GLOBAL_DENSITY_SCALE;
    public static final ModConfigSpec.DoubleValue UNDERGROUND_MULTIPLIER;
    public static final ModConfigSpec.ConfigValue<List<? extends String>> UNDERGROUND_STRUCTURE_SETS;
    public static final ModConfigSpec.BooleanValue ENABLED;
    public static final ModConfigSpec.BooleanValue EMI_STACK_DEDUPE_ENABLED;
    public static final ModConfigSpec.BooleanValue EMI_STACK_DEDUPE_LOG_METRICS;

    static {
        ModConfigSpec.Builder builder = new ModConfigSpec.Builder();

        ENABLED = builder
                .comment("Enable the structure distance gradient gate.")
                .define("enabled", true);

        EMI_STACK_DEDUPE_ENABLED = builder
                .comment("Client-only: canonicalize/dedupe EMI recipe/index stacks to cut ItemEmiStack retention. Runtime kill-switch; false restores stock EMI behavior.")
                .define("emi_stack_dedupe_enabled", true);

        EMI_STACK_DEDUPE_LOG_METRICS = builder
                .comment("Log canonical-stack and tag-cache hit/miss counters after each EMI reload.")
                .define("emi_stack_dedupe_log_metrics", true);

        SURFACE_FLOOR = builder
                .comment("Surface acceptance probability at/below ramp start (near spawn).")
                .defineInRange("surface_floor", 0.25, 0.0, 1.0);

        RAMP_START_BLOCKS = builder
                .comment("Distance from world origin (blocks) where the ramp begins.")
                .defineInRange("ramp_start_blocks", 1000.0, 0.0, 1_000_000.0);

        RAMP_END_BLOCKS = builder
                .comment("Distance from world origin (blocks) where full density is reached.")
                .defineInRange("ramp_end_blocks", 15000.0, 0.0, 1_000_000.0);

        GLOBAL_DENSITY_SCALE = builder
                .comment("Global density scale applied at/beyond ramp end (1.0 = current config density).")
                .defineInRange("global_density_scale", 1.0, 0.0, 5.0);

        UNDERGROUND_MULTIPLIER = builder
                .comment("Extra multiplier for structures classified as underground (see underground_structure_sets).")
                .defineInRange("underground_multiplier", 0.7, 0.0, 1.0);

        UNDERGROUND_STRUCTURE_SETS = builder
                .comment(
                        "Structure set IDs treated as underground for the multiplier. "
                                + "Globs are not supported; exact IDs. Vanilla examples: "
                                + "minecraft:mineshafts, minecraft:ancient_cities.")
                .defineList("underground_structure_sets", List.of(
                        "minecraft:mineshafts",
                        "minecraft:ancient_cities",
                        "minecraft:trial_chambers"), () -> "", o -> o instanceof String);

        SPEC = builder.build();
    }

    private MineaeroConfig() {
    }

    public static boolean isUnderground(String structureSetId) {
        for (String id : UNDERGROUND_STRUCTURE_SETS.get()) {
            if (id.equals(structureSetId)) {
                return true;
            }
        }
        return false;
    }
}
