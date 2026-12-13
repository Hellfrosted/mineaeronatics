package io.mineaero.core.mixin;

import io.mineaero.core.DistanceGradient;
import io.mineaero.core.MineaeroConfig;
import java.util.Optional;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;
import java.util.concurrent.atomic.AtomicBoolean;
import net.minecraft.core.Holder;
import net.minecraft.world.level.chunk.ChunkGeneratorStructureState;
import net.minecraft.world.level.levelgen.structure.StructureSet;
import net.minecraft.world.level.levelgen.structure.placement.StructurePlacement;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(StructurePlacement.class)
public abstract class StructurePlacementMixin {
    private static final Logger LOGGER = LoggerFactory.getLogger("mineaero_core");
    private static final AtomicBoolean RAMP_WARNED = new AtomicBoolean();
    // Optional.empty caches "no registry key / no owning set" so misses do not
    // rescan every set per chunk. shortcut: a placement shared by two sets keeps
    // the first set found; no placement-level hook can tell them apart.
    private static final ConcurrentMap<StructurePlacement, Optional<String>> SET_IDS =
            new ConcurrentHashMap<>();

    @Inject(method = "isStructureChunk", at = @At("HEAD"), cancellable = true)
    private void mineaero$gradient(
            ChunkGeneratorStructureState state, int chunkX, int chunkZ, CallbackInfoReturnable<Boolean> cir) {
        if (!MineaeroConfig.ENABLED.get()) {
            return;
        }
        if (MineaeroConfig.RAMP_END_BLOCKS.get() <= MineaeroConfig.RAMP_START_BLOCKS.get()
                && RAMP_WARNED.compareAndSet(false, true)) {
            LOGGER.warn(
                    "ramp_end_blocks ({}) <= ramp_start_blocks ({}): ramp treated as empty, "
                            + "density steps at ramp_start_blocks. Fix the config values.",
                    MineaeroConfig.RAMP_END_BLOCKS.get(),
                    MineaeroConfig.RAMP_START_BLOCKS.get());
        }
        StructurePlacement self = (StructurePlacement) (Object) this;
        Optional<String> cached = SET_IDS.computeIfAbsent(
                self, placement -> Optional.ofNullable(lookupSetId(state, placement)));
        if (cached.isEmpty()) {
            return;
        }
        String setId = cached.get();
        double distance = Math.hypot(chunkX * 16.0 + 8.0, chunkZ * 16.0 + 8.0);
        boolean accepted = DistanceGradient.accepts(
                state.getLevelSeed(),
                setId,
                chunkX,
                chunkZ,
                distance,
                MineaeroConfig.SURFACE_FLOOR.get(),
                MineaeroConfig.RAMP_START_BLOCKS.get(),
                MineaeroConfig.RAMP_END_BLOCKS.get(),
                MineaeroConfig.GLOBAL_DENSITY_SCALE.get(),
                MineaeroConfig.isUnderground(setId),
                MineaeroConfig.UNDERGROUND_MULTIPLIER.get());
        if (!accepted) {
            cir.setReturnValue(false);
        }
    }

    private static String lookupSetId(ChunkGeneratorStructureState state, StructurePlacement placement) {
        for (Holder<StructureSet> holder : state.possibleStructureSets()) {
            if (holder.value().placement() == placement) {
                return holder.unwrapKey()
                        .map(key -> key.location().toString())
                        .orElse(null);
            }
        }
        return null;
    }
}
