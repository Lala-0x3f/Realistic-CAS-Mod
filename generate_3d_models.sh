#!/bin/bash

# Generate 3D block models for all bombs
# Each bomb will be a 3D entity-like model when placed

MODELS_DIR="src/main/resources/assets/realistic-cas/models/block"
mkdir -p "$MODELS_DIR"

# Function to generate bomb block model
generate_bomb_model() {
    local name=$1
    local length=$2    # In 16ths of a block
    local width=$3     # In 16ths of a block
    local has_fins=$4  # true/false

    cat > "$MODELS_DIR/${name}_block.json" << EOF
{
  "parent": "minecraft:block/block",
  "textures": {
    "particle": "realistic-cas:block/${name}_block",
    "body": "realistic-cas:block/${name}_block",
    "nose": "realistic-cas:block/${name}_block",
    "fins": "realistic-cas:block/${name}_block"
  },
  "elements": [
    {
      "name": "nose_cone",
      "from": [${width}/2 - 2, 0, 2],
      "to": [${width}/2 + 2, 3, ${length} - 2],
      "rotation": {"angle": 0, "axis": "y", "origin": [8, 8, 8]},
      "faces": {
        "north": {"uv": [0, 0, 4, 3], "texture": "#nose"},
        "south": {"uv": [0, 0, 4, 3], "texture": "#nose"},
        "east": {"uv": [0, 0, ${length} - 4, 3], "texture": "#nose"},
        "west": {"uv": [0, 0, ${length} - 4, 3], "texture": "#nose"},
        "up": {"uv": [0, 0, 4, ${length} - 4], "texture": "#nose"}
      }
    },
    {
      "name": "main_body",
      "from": [${width}/2 - 2, 0, ${length} - 2],
      "to": [${width}/2 + 2, 6, 14],
      "rotation": {"angle": 0, "axis": "y", "origin": [8, 8, 8]},
      "faces": {
        "north": {"uv": [0, 4, 4, 10], "texture": "#body"},
        "south": {"uv": [0, 4, 4, 10], "texture": "#body"},
        "east": {"uv": [0, 4, 16, 10], "texture": "#body"},
        "west": {"uv": [0, 4, 16, 10], "texture": "#body"},
        "up": {"uv": [0, 0, 4, 16], "texture": "#body"},
        "down": {"uv": [0, 0, 4, 16], "texture": "#body"}
      }
    }
  ],
  "display": {
    "thirdperson_righthand": {
      "rotation": [75, 45, 0],
      "translation": [0, 2.5, 0],
      "scale": [0.375, 0.375, 0.375]
    },
    "thirdperson_lefthand": {
      "rotation": [75, 45, 0],
      "translation": [0, 2.5, 0],
      "scale": [0.375, 0.375, 0.375]
    },
    "firstperson_righthand": {
      "rotation": [0, 45, 0],
      "translation": [0, 0, 0],
      "scale": [0.40, 0.40, 0.40]
    },
    "firstperson_lefthand": {
      "rotation": [0, 225, 0],
      "translation": [0, 0, 0],
      "scale": [0.40, 0.40, 0.40]
    },
    "ground": {
      "rotation": [0, 0, 0],
      "translation": [0, 3, 0],
      "scale": [0.25, 0.25, 0.25]
    },
    "gui": {
      "rotation": [30, 225, 0],
      "translation": [0, 0, 0],
      "scale": [0.625, 0.625, 0.625]
    },
    "fixed": {
      "rotation": [0, 0, 0],
      "translation": [0, 0, 0],
      "scale": [0.5, 0.5, 0.5]
    }
  }
}
EOF
}

echo "Generating 3D block models for all bombs..."

# Small bombs (GBU-39, GBU-53)
generate_bomb_model "gbu_39" 10 3 true
generate_bomb_model "gbu_53" 10 3 true

# Medium bombs (500-1000 lbs)
generate_bomb_model "gbu_12" 12 4 true
generate_bomb_model "gbu_16" 12 4 true
generate_bomb_model "gbu_30" 12 4 true
generate_bomb_model "gbu_29" 12 4 true
generate_bomb_model "gbu_32" 12 4 true
generate_bomb_model "gbu_48" 12 4 true
generate_bomb_model "gbu_62" 12 4 true
generate_bomb_model "gbu_64" 12 4 true
generate_bomb_model "gbu_72" 12 4 true

# Large bombs (2000 lbs)
generate_bomb_model "gbu_2" 14 5 true
generate_bomb_model "gbu_5" 14 5 true
generate_bomb_model "gbu_10" 14 5 true
generate_bomb_model "gbu_24" 14 5 true
generate_bomb_model "gbu_31" 14 5 true
generate_bomb_model "gbu_49" 14 5 true

# Huge bomb (GBU-57 MOP)
generate_bomb_model "gbu_57" 16 6 true

echo "Generated 18 3D block models"
