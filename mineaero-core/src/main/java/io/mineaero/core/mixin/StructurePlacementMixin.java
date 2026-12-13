package io.mineaero.core.mixin;

import io.mineaero.core.DistanceGradient;
import io.mineaero.core.MineaeroConfig;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;
import net.minecraft.core.Holder;
import net.minecraft.world.level.chunk.ChunkGeneratorStructureState;
import net.minecraft.world.level.levelgen.structure.StructureSet;
import net.minecraft.world.level.levelgen.structure.placement.StructurePlacement;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(StructurePlacement.class)
public abstract class StructurePlacementMixin {
    private static final ConcurrentMap<StructurePlacement, String> SET_IDS = new ConcurrentHashMap<>();

    @Inject(method = "isStructureChunk", at = @At("HEAD"), cancellable = true)
    private void mineaero$gradient(
            ChunkGeneratorStructureState state, int chunkX, int chunkZ, CallbackInfoReturnable<Boolean> cir) {
        if (!MineaeroConfig.ENABLED.get()) {
            return;
        }
        StructurePlacement self = (StructurePlacement) (Object) this;
        String setId = SET_IDS.computeIfAbsent(self, placement -> lookupSetId(state, placement));
        if (setId == null) {
            return;
        }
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
