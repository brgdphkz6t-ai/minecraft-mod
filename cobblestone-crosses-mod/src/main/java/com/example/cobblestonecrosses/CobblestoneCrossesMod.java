package com.example.cobblestonecrosses;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerChunkEvents;
import net.minecraft.block.Blocks;
import net.minecraft.block.SignBlock;
import net.minecraft.block.entity.SignBlockEntity;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.ChunkPos;
import net.minecraft.util.math.random.Random;

import java.util.HashSet;
import java.util.Set;

public class CobblestoneCrossesMod implements ModInitializer {
    
    private static final Set<String> GENERATED_CROSSES = new HashSet<>();
    private static final int SPAWN_INTERVAL = 500; // Every 500 blocks
    
    @Override
    public void onInitialize() {
        ServerChunkEvents.CHUNK_LOAD.register((serverWorld, chunk) -> {
            if (!serverWorld.isClient()) {
                trySpawnCross(serverWorld, chunk);
            }
        });
    }
    
    private void trySpawnCross(ServerWorld world, net.minecraft.world.chunk.Chunk chunk) {
        ChunkPos chunkPos = chunk.getPos();
        String chunkKey = chunkPos.x + "," + chunkPos.z;
        
        // Only process chunks that are multiples of the spawn interval (approx every 500 blocks)
        // Each chunk is 16x16 blocks, so we need to check chunk coordinates
        int intervalInChunks = SPAWN_INTERVAL / 16; // Approximately 31 chunks
        
        if (chunkPos.x % intervalInChunks != 0 || chunkPos.z % intervalInChunks != 0) {
            return;
        }
        
        // Use a unique key for this specific cross location within the chunk
        String crossKey = chunkKey + "_cross";
        if (GENERATED_CROSSES.contains(crossKey)) {
            return;
        }
        
        Random random = world.getRandom();
        
        // Random position within the chunk
        int x = chunkPos.getStartX() + random.nextInt(16);
        int z = chunkPos.getStartZ() + random.nextInt(16);
        
        // Find the surface Y level
        int y = world.getTopY(net.minecraft.world.Heightmap.Type.MOTION_BLOCKING, x, z);
        
        if (y < 1) {
            return; // Invalid height
        }
        
        // Mark as generated before spawning to prevent duplicates
        GENERATED_CROSSES.add(crossKey);
        
        spawnCobblestoneCross(world, new BlockPos(x, y, z));
    }
    
    private void spawnCobblestoneCross(ServerWorld world, BlockPos basePos) {
        // Clear the area first
        world.setBlockState(basePos, Blocks.COBBLESTONE.getDefaultState(), 3);
        world.setBlockState(basePos.up(), Blocks.COBBLESTONE.getDefaultState(), 3);
        world.setBlockState(basePos.up(2), Blocks.COBBLESTONE.getDefaultState(), 3);
        world.setBlockState(basePos.up(3), Blocks.COBBLESTONE.getDefaultState(), 3);
        
        // Horizontal bar of the cross at y+2
        world.setBlockState(basePos.up(2).north(), Blocks.COBBLESTONE.getDefaultState(), 3);
        world.setBlockState(basePos.up(2).south(), Blocks.COBBLESTONE.getDefaultState(), 3);
        
        // Place sign on the 3rd block up (y+3)
        BlockPos signPos = basePos.up(3);
        world.setBlockState(signPos, Blocks.OAK_SIGN.getDefaultState().with(SignBlock.ROTATION, 0), 3);
        
        // Set the sign text
        if (world.getBlockEntity(signPos) instanceof SignBlockEntity signEntity) {
            signEntity.setTextOnRow(0, Text.literal("In memory of"));
            signEntity.setTextOnRow(1, Text.literal(""));
            signEntity.setTextOnRow(2, Text.literal(""));
            signEntity.setTextOnRow(3, Text.literal(""));
            signEntity.markDirty();
        }
    }
}
