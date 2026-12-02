#!/bin/bash

# Generate item models for all items
items=(
  "lldr"
  "lldr_2h"
  "gltd_ii"
  "gltd_iii"
  "jtac_ltd"
  "coordinate_designator"
  "radio"
  "gbu_2"
  "gbu_5"
  "gbu_10"
  "gbu_12"
  "gbu_16"
  "gbu_24"
  "gbu_29"
  "gbu_30"
  "gbu_31"
  "gbu_32"
  "gbu_39"
  "gbu_48"
  "gbu_49"
  "gbu_53"
  "gbu_57"
  "gbu_62"
  "gbu_64"
  "gbu_72"
)

MODEL_DIR="src/main/resources/assets/realistic-cas/models/item"
mkdir -p "$MODEL_DIR"

for item in "${items[@]}"; do
  cat > "$MODEL_DIR/${item}.json" << EOF
{
  "parent": "item/generated",
  "textures": {
    "layer0": "realistic-cas:item/${item}"
  }
}
EOF
done

echo "Generated ${#items[@]} item models"
