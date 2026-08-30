import json
import zipfile
import os
import shutil

# First, let's fix the structure file to have proper sign text
# Read the current structure
with open('/workspace/bedrock_cross_mod/structures/cross.mcstructure', 'r') as f:
    structure = json.load(f)

# The sign needs to have text "In memory of" with empty lines after
# In Bedrock, signs store text in block entity data, not in the structure palette
# We'll need to add a block_entities section

# Update structure to include block entity for sign
structure["structure"]["block_entities"] = [
    {
        "x": 2,
        "y": 2,
        "z": 4,
        "id": "Sign",
        "Text1": "In memory of",
        "Text2": "",
        "Text3": "",
        "Text4": ""
    }
]

with open('/workspace/bedrock_cross_mod/structures/cross.mcstructure', 'w') as f:
    json.dump(structure, f, indent=2)

print("Structure updated with sign text!")

# Now create the .mcpack file
pack_dir = '/workspace/bedrock_cross_mod'
output_path = '/workspace/CobblestoneCross.mcpack'

# Remove old pack if exists
if os.path.exists(output_path):
    os.remove(output_path)

# Create zip file
with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(pack_dir):
        for file in files:
            if file.endswith('.py'):
                continue  # Skip python scripts
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, pack_dir)
            zipf.write(file_path, arcname)

print(f"\nCreated MCPack: {output_path}")
print("\nTo install:")
print("1. Copy CobblestoneCross.mcpack to your device")
print("2. Open it with Minecraft Bedrock Edition")
print("3. Enable the pack in your world settings")
print("\nNote: The spacing is set to ~512 blocks (32 chunks * 16 blocks)")
