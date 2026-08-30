import json
import base64
import struct

# Create a 5x4x5 structure (width=5/x, height=4/y, depth=5/z)
# Cross shape: vertical pillar in center, horizontal bar at y=2 (3rd block up)
# Sign on the front of the center block at y=2

size = [5, 4, 5]  # x, y, z
blocks = {}  # (x, y, z) -> block_id

# Block IDs: 0 = cobblestone, 1 = oak_sign
COBBLESTONE = 0
OAK_SIGN = 1

# Build the cross
# Vertical pillar at center (x=2, z=2) from y=0 to y=3
for y in range(4):
    blocks[(2, y, 2)] = COBBLESTONE

# Horizontal bar at y=2 (3rd level), extending north and south (z direction)
# From z=0 to z=4 at y=2, x=2 (but center already done)
for z in range(5):
    if z != 2:  # Skip center, already placed
        blocks[(2, 2, z)] = COBBLESTONE

# Place sign on the 3rd block up (y=2), facing outward on one end
# Let's put it at the south end (z=4), facing south
blocks[(2, 2, 4)] = OAK_SIGN

# Convert to block_indices format
# Layer by layer (y=0, y=1, y=2, y=3), each layer is z then x
def create_block_indices():
    indices_3d = []
    
    for y in range(size[1]):  # y from 0 to 3
        layer = []
        for z in range(size[2]):  # z from 0 to 4
            for x in range(size[0]):  # x from 0 to 4
                if (x, y, z) in blocks:
                    layer.append(blocks[(x, y, z)])
                else:
                    layer.append(-1)  # air
        indices_3d.append(layer)
    
    return indices_3d

block_indices = create_block_indices()

# Create palette
palette = {
    "format_version": "1.17.0",
    "structure_world_origin": [0, 0, 0],
    "structure": {
        "hardcoded_seeding": False,
        "palette": {
            "default": {
                "block_palette": [
                    {"name": "minecraft:cobblestone", "namespace": "MINECRAFT"},
                    {"name": "minecraft:oak_sign", "namespace": "MINECRAFT"}
                ],
                "block_states": []
            }
        },
        "size": size,
        "structure": {
            "block_indices": block_indices
        }
    }
}

# For signs, we need block states
# Oak sign has rotation and waterlogged properties
# Let's add proper block states
sign_state = {"rotation": 0, "waterlogged": False}  # Facing south

palette["structure"]["palette"]["default"]["block_states"] = [
    {},  # cobblestone - no states
    sign_state  # oak_sign with rotation 0
]

with open('/workspace/bedrock_cross_mod/structures/cross.mcstructure', 'w') as f:
    json.dump(palette, f, indent=2)

print("Structure file created!")
print(f"Dimensions: {size}")
print(f"Total blocks placed: {len(blocks)}")
