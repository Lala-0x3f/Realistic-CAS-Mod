import json
import os
import math

def create_detailed_bomb_model(name, real_length_ft, real_diameter_in, weight_lbs, has_guidance_kit=True, is_penetrator=False):
    """
    Create a detailed 3D Blockbench-style model for each bomb
    Based on real dimensions and characteristics with proper proportions
    """

    # Convert real dimensions to Minecraft blocks (1 block = 1 meter)
    # Increased scale factor for better visual presence
    scale_factor = 0.6 if weight_lbs < 1000 else 0.55 if weight_lbs < 10000 else 0.5

    length_blocks = (real_length_ft * 0.3048) * scale_factor
    diameter_blocks = (real_diameter_in * 0.0254) * scale_factor

    # NO artificial clamps - let bombs be appropriately sized
    # Preserve aspect ratios by scaling uniformly

    # Convert to 16ths
    length_16 = int(length_blocks * 16)
    diameter_16 = max(2, int(diameter_blocks * 16))  # Minimum 2/16 for visibility
    radius_16 = diameter_16 // 2

    # Ensure minimum width of 1 pixel
    if radius_16 < 1:
        radius_16 = 1
        diameter_16 = 2

    cx, cy = 8, 8

    # Determine detail level based on weight
    if weight_lbs >= 20000:  # MOP-class
        detail_tier = "massive"
        num_body_segments = 5
    elif weight_lbs >= 2000:  # Heavy bombs
        detail_tier = "large"
        num_body_segments = 3
    elif weight_lbs >= 1000:  # Medium bombs
        detail_tier = "medium"
        num_body_segments = 2
    else:  # Small bombs
        detail_tier = "small"
        num_body_segments = 1

    elements = []

    # 1. NOSE CONE (tapered tip)
    nose_length = max(3, length_16 // 5)
    nose_taper = max(0, radius_16 // 2 - 1)  # Reduce taper to ensure minimum width

    # Ensure nose has minimum 2-pixel width/height
    nose_from_x = cx - radius_16 + nose_taper
    nose_to_x = cx + radius_16 - nose_taper
    nose_from_y = cy - radius_16 + nose_taper
    nose_to_y = cy + radius_16 - nose_taper

    # Enforce minimum 2-pixel dimensions
    if nose_to_x - nose_from_x < 2:
        nose_from_x = cx - 1
        nose_to_x = cx + 1
    if nose_to_y - nose_from_y < 2:
        nose_from_y = cy - 1
        nose_to_y = cy + 1

    nose_width = nose_to_x - nose_from_x
    nose_height = nose_to_y - nose_from_y

    elements.append({
        "name": "nose_cone",
        "from": [nose_from_x, nose_from_y, 0],
        "to": [nose_to_x, nose_to_y, nose_length],
        "faces": {
            "north": {"uv": [0, 0, nose_width, nose_height], "texture": "#nose"},
            "east": {"uv": [0, 0, nose_length, nose_height], "texture": "#nose"},
            "south": {"uv": [0, 0, nose_width, nose_height], "texture": "#nose"},
            "west": {"uv": [0, 0, nose_length, nose_height], "texture": "#nose"},
            "up": {"uv": [0, 0, nose_width, nose_length], "texture": "#nose"},
            "down": {"uv": [0, 0, nose_width, nose_length], "texture": "#nose"}
        }
    })

    # Reinforced penetrator tip for bunker busters
    if is_penetrator:
        penetrator_length = max(2, nose_length // 2)
        elements.insert(0, {
            "name": "penetrator_tip",
            "from": [cx - 1, cy - 1, -penetrator_length],
            "to": [cx + 1, cy + 1, 0],
            "faces": {
                "north": {"uv": [0, 0, 2, 2], "texture": "#nose"},
                "east": {"uv": [0, 0, penetrator_length, 2], "texture": "#nose"},
                "south": {"uv": [0, 0, 2, 2], "texture": "#nose"},
                "west": {"uv": [0, 0, penetrator_length, 2], "texture": "#nose"},
                "up": {"uv": [0, 0, 2, penetrator_length], "texture": "#nose"},
                "down": {"uv": [0, 0, 2, penetrator_length], "texture": "#nose"}
            }
        })

    # 2. MAIN BODY (segmented for large bombs)
    body_start = nose_length
    tail_reserve = max(6, length_16 // 6)  # Reserve space for tail/fins
    body_end = max(body_start + 4, length_16 - tail_reserve)

    if num_body_segments == 1:
        # Single body segment
        elements.append({
            "name": "main_body",
            "from": [cx - radius_16, cy - radius_16, body_start],
            "to": [cx + radius_16, cy + radius_16, body_end],
            "faces": {
                "north": {"uv": [0, 0, diameter_16, diameter_16], "texture": "#body"},
                "east": {"uv": [0, 0, body_end - body_start, diameter_16], "texture": "#body"},
                "south": {"uv": [0, 0, diameter_16, diameter_16], "texture": "#body"},
                "west": {"uv": [0, 0, body_end - body_start, diameter_16], "texture": "#body"},
                "up": {"uv": [0, 0, diameter_16, body_end - body_start], "texture": "#body"},
                "down": {"uv": [0, 0, diameter_16, body_end - body_start], "texture": "#body"}
            }
        })
    else:
        # Multiple body segments for detail
        body_length = body_end - body_start
        segment_length = body_length // num_body_segments

        for i in range(num_body_segments):
            seg_start = body_start + i * segment_length
            seg_end = body_start + (i + 1) * segment_length if i < num_body_segments - 1 else body_end

            elements.append({
                "name": f"body_segment_{i+1}",
                "from": [cx - radius_16, cy - radius_16, seg_start],
                "to": [cx + radius_16, cy + radius_16, seg_end],
                "faces": {
                    "north": {"uv": [0, 0, diameter_16, diameter_16], "texture": "#body"},
                    "east": {"uv": [0, i*4, seg_end - seg_start, diameter_16], "texture": "#body"},
                    "south": {"uv": [0, 0, diameter_16, diameter_16], "texture": "#body"},
                    "west": {"uv": [0, i*4, seg_end - seg_start, diameter_16], "texture": "#body"},
                    "up": {"uv": [0, i*4, diameter_16, seg_end - seg_start], "texture": "#body"},
                    "down": {"uv": [0, i*4, diameter_16, seg_end - seg_start], "texture": "#body"}
                }
            })

    # 3. GUIDANCE KIT (JDAM strakes for applicable bombs)
    if has_guidance_kit:
        guidance_start = body_start + (body_end - body_start) // 3
        guidance_length = max(3, min(5, (body_end - body_start) // 4))
        guidance_end = guidance_start + guidance_length

        # Main guidance housing
        elements.append({
            "name": "guidance_kit",
            "from": [cx - radius_16 - 1, cy - radius_16, guidance_start],
            "to": [cx + radius_16 + 1, cy + radius_16, guidance_end],
            "faces": {
                "north": {"uv": [0, 0, diameter_16 + 2, diameter_16], "texture": "#guidance"},
                "east": {"uv": [0, 0, guidance_length, diameter_16], "texture": "#guidance"},
                "south": {"uv": [0, 0, diameter_16 + 2, diameter_16], "texture": "#guidance"},
                "west": {"uv": [0, 0, guidance_length, diameter_16], "texture": "#guidance"},
                "up": {"uv": [0, 0, diameter_16 + 2, guidance_length], "texture": "#guidance"},
                "down": {"uv": [0, 0, diameter_16 + 2, guidance_length], "texture": "#guidance"}
            }
        })

        # JDAM strakes (side protrusions)
        if weight_lbs >= 1000:  # Larger bombs get pronounced strakes
            strake_width = 2
            elements.append({
                "name": "guidance_strake_top",
                "from": [cx - 1, cy + radius_16, guidance_start],
                "to": [cx + 1, cy + radius_16 + strake_width, guidance_end],
                "faces": {
                    "north": {"uv": [0, 0, 2, strake_width], "texture": "#guidance"},
                    "east": {"uv": [0, 0, guidance_length, strake_width], "texture": "#guidance"},
                    "south": {"uv": [0, 0, 2, strake_width], "texture": "#guidance"},
                    "west": {"uv": [0, 0, guidance_length, strake_width], "texture": "#guidance"},
                    "up": {"uv": [0, 0, 2, guidance_length], "texture": "#guidance"}
                }
            })

    # 4. TAIL SECTION
    tail_start = body_end
    tail_end = min(length_16, tail_start + 4)

    # Tapered tail for aerodynamic look
    tail_taper = max(0, radius_16 // 3)
    elements.append({
        "name": "tail_section",
        "from": [cx - radius_16 + tail_taper, cy - radius_16 + tail_taper, tail_start],
        "to": [cx + radius_16 - tail_taper, cy + radius_16 - tail_taper, tail_end],
        "faces": {
            "east": {"uv": [0, 0, tail_end - tail_start, diameter_16 - 2*tail_taper], "texture": "#body"},
            "west": {"uv": [0, 0, tail_end - tail_start, diameter_16 - 2*tail_taper], "texture": "#body"},
            "up": {"uv": [0, 0, diameter_16 - 2*tail_taper, tail_end - tail_start], "texture": "#body"},
            "down": {"uv": [0, 0, diameter_16 - 2*tail_taper, tail_end - tail_start], "texture": "#body"}
        }
    })

    # 5. TAIL FINS (design varies by bomb type)
    fin_start = tail_start
    fin_length = max(4, min(8, length_16 - tail_start))
    fin_width = max(3, radius_16 + 1)

    # Small bombs (GBU-39, GBU-53) get grid fins
    if weight_lbs < 500:
        # Folding grid fins - more compact
        grid_fin_width = fin_width
        elements.extend([
            # Top grid fin
            {
                "name": "grid_fin_top",
                "from": [cx - 1, cy + radius_16 - 1, fin_start],
                "to": [cx + 1, cy + radius_16 + grid_fin_width - 1, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, 2, grid_fin_width], "texture": "#fins"},
                    "east": {"uv": [0, 0, fin_length, grid_fin_width], "texture": "#fins"},
                    "west": {"uv": [0, 0, fin_length, grid_fin_width], "texture": "#fins"},
                    "up": {"uv": [0, 0, 2, fin_length], "texture": "#fins"}
                }
            },
            # Bottom grid fin
            {
                "name": "grid_fin_bottom",
                "from": [cx - 1, cy - radius_16 - grid_fin_width + 1, fin_start],
                "to": [cx + 1, cy - radius_16 + 1, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, 2, grid_fin_width], "texture": "#fins"},
                    "east": {"uv": [0, 0, fin_length, grid_fin_width], "texture": "#fins"},
                    "west": {"uv": [0, 0, fin_length, grid_fin_width], "texture": "#fins"},
                    "down": {"uv": [0, 0, 2, fin_length], "texture": "#fins"}
                }
            },
            # Left grid fin
            {
                "name": "grid_fin_left",
                "from": [cx - radius_16 - grid_fin_width + 1, cy - 1, fin_start],
                "to": [cx - radius_16 + 1, cy + 1, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, grid_fin_width, 2], "texture": "#fins"},
                    "up": {"uv": [0, 0, grid_fin_width, fin_length], "texture": "#fins"},
                    "down": {"uv": [0, 0, grid_fin_width, fin_length], "texture": "#fins"},
                    "west": {"uv": [0, 0, fin_length, 2], "texture": "#fins"}
                }
            },
            # Right grid fin
            {
                "name": "grid_fin_right",
                "from": [cx + radius_16 - 1, cy - 1, fin_start],
                "to": [cx + radius_16 + grid_fin_width - 1, cy + 1, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, grid_fin_width, 2], "texture": "#fins"},
                    "up": {"uv": [0, 0, grid_fin_width, fin_length], "texture": "#fins"},
                    "down": {"uv": [0, 0, grid_fin_width, fin_length], "texture": "#fins"},
                    "east": {"uv": [0, 0, fin_length, 2], "texture": "#fins"}
                }
            }
        ])
    else:
        # Standard tail fins for medium/large bombs
        fin_thickness = 1

        elements.extend([
            # Top fin
            {
                "name": "fin_top",
                "from": [cx - fin_thickness/2, cy + radius_16 - 1, fin_start],
                "to": [cx + fin_thickness/2, cy + radius_16 + fin_width - 1, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, fin_thickness, fin_width], "texture": "#fins"},
                    "east": {"uv": [0, 0, fin_length, fin_width], "texture": "#fins"},
                    "west": {"uv": [0, 0, fin_length, fin_width], "texture": "#fins"},
                    "up": {"uv": [0, 0, fin_thickness, fin_length], "texture": "#fins"}
                }
            },
            # Bottom fin
            {
                "name": "fin_bottom",
                "from": [cx - fin_thickness/2, cy - radius_16 - fin_width + 1, fin_start],
                "to": [cx + fin_thickness/2, cy - radius_16 + 1, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, fin_thickness, fin_width], "texture": "#fins"},
                    "east": {"uv": [0, 0, fin_length, fin_width], "texture": "#fins"},
                    "west": {"uv": [0, 0, fin_length, fin_width], "texture": "#fins"},
                    "down": {"uv": [0, 0, fin_thickness, fin_length], "texture": "#fins"}
                }
            },
            # Left fin
            {
                "name": "fin_left",
                "from": [cx - radius_16 - fin_width + 1, cy - fin_thickness/2, fin_start],
                "to": [cx - radius_16 + 1, cy + fin_thickness/2, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, fin_width, fin_thickness], "texture": "#fins"},
                    "up": {"uv": [0, 0, fin_width, fin_length], "texture": "#fins"},
                    "down": {"uv": [0, 0, fin_width, fin_length], "texture": "#fins"},
                    "west": {"uv": [0, 0, fin_length, fin_thickness], "texture": "#fins"}
                }
            },
            # Right fin
            {
                "name": "fin_right",
                "from": [cx + radius_16 - 1, cy - fin_thickness/2, fin_start],
                "to": [cx + radius_16 + fin_width - 1, cy + fin_thickness/2, fin_start + fin_length],
                "faces": {
                    "north": {"uv": [0, 0, fin_width, fin_thickness], "texture": "#fins"},
                    "up": {"uv": [0, 0, fin_width, fin_length], "texture": "#fins"},
                    "down": {"uv": [0, 0, fin_width, fin_length], "texture": "#fins"},
                    "east": {"uv": [0, 0, fin_length, fin_thickness], "texture": "#fins"}
                }
            }
        ])

    # Reinforced tail for penetrators
    if is_penetrator:
        elements.append({
            "name": "reinforced_tail",
            "from": [cx - radius_16 - 1, cy - radius_16 - 1, tail_start - 2],
            "to": [cx + radius_16 + 1, cy + radius_16 + 1, tail_start],
            "faces": {
                "north": {"uv": [0, 0, diameter_16 + 2, diameter_16 + 2], "texture": "#body"},
                "east": {"uv": [0, 0, 2, diameter_16 + 2], "texture": "#body"},
                "south": {"uv": [0, 0, diameter_16 + 2, diameter_16 + 2], "texture": "#body"},
                "west": {"uv": [0, 0, 2, diameter_16 + 2], "texture": "#body"},
                "up": {"uv": [0, 0, diameter_16 + 2, 2], "texture": "#body"},
                "down": {"uv": [0, 0, diameter_16 + 2, 2], "texture": "#body"}
            }
        })

    model = {
        "credit": "Realistic CAS Mod - Based on real GBU specifications",
        "texture_size": [32, 32],
        "textures": {
            "nose": f"realistic-cas:item/{name}",
            "body": f"realistic-cas:item/{name}",
            "guidance": f"realistic-cas:item/{name}",
            "fins": f"realistic-cas:item/{name}",
            "particle": f"realistic-cas:item/{name}"
        },
        "elements": elements,
        "display": {
            "thirdperson_righthand": {
                "rotation": [0, 90, -35],
                "translation": [0, 2, -2],
                "scale": [0.7, 0.7, 0.7]
            },
            "firstperson_righthand": {
                "rotation": [0, -90, 25],
                "translation": [1, 3, 1],
                "scale": [0.6, 0.6, 0.6]
            },
            "ground": {
                "rotation": [0, 0, 0],
                "translation": [0, 2, 0],
                "scale": [0.4, 0.4, 0.4]
            },
            "gui": {
                "rotation": [30, 45, 0],
                "translation": [0, 0, 0],
                "scale": [0.8, 0.8, 0.8]
            }
        }
    }

    return model


def create_block_model(name, length_16, width_16):
    """
    Create a block model for placed bombs
    Uses pre-calculated dimensions to avoid bash arithmetic issues
    """

    # Calculate positions (ensure integers and no zero-width)
    width_16 = max(4, width_16)  # Minimum 4/16 width
    length_16 = max(10, length_16)  # Minimum 10/16 length

    half_width = width_16 // 2

    # Nose cone dimensions
    nose_from_x = 8 - half_width + 1
    nose_to_x = 8 + half_width - 1
    nose_to_z = length_16 - 2

    # Main body dimensions
    body_from_x = 8 - half_width
    body_to_x = 8 + half_width
    body_from_z = length_16 - 2

    # Ensure no zero-width elements
    if nose_from_x >= nose_to_x:
        nose_from_x = 8 - 2
        nose_to_x = 8 + 2
    if body_from_x >= body_to_x:
        body_from_x = 8 - 2
        body_to_x = 8 + 2

    model = {
        "parent": "minecraft:block/block",
        "textures": {
            "particle": f"realistic-cas:block/{name}_block",
            "body": f"realistic-cas:block/{name}_block",
            "nose": f"realistic-cas:block/{name}_block",
            "fins": f"realistic-cas:block/{name}_block"
        },
        "elements": [
            {
                "name": "nose_cone",
                "from": [nose_from_x, 0, 2],
                "to": [nose_to_x, 3, nose_to_z],
                "rotation": {"angle": 0, "axis": "y", "origin": [8, 8, 8]},
                "faces": {
                    "north": {"uv": [0, 0, nose_to_x - nose_from_x, 3], "texture": "#nose"},
                    "south": {"uv": [0, 0, nose_to_x - nose_from_x, 3], "texture": "#nose"},
                    "east": {"uv": [0, 0, nose_to_z - 2, 3], "texture": "#nose"},
                    "west": {"uv": [0, 0, nose_to_z - 2, 3], "texture": "#nose"},
                    "up": {"uv": [0, 0, nose_to_x - nose_from_x, nose_to_z - 2], "texture": "#nose"}
                }
            },
            {
                "name": "main_body",
                "from": [body_from_x, 0, body_from_z],
                "to": [body_to_x, 6, 14],
                "rotation": {"angle": 0, "axis": "y", "origin": [8, 8, 8]},
                "faces": {
                    "north": {"uv": [0, 4, body_to_x - body_from_x, 10], "texture": "#body"},
                    "south": {"uv": [0, 4, body_to_x - body_from_x, 10], "texture": "#body"},
                    "east": {"uv": [0, 4, 14 - body_from_z, 10], "texture": "#body"},
                    "west": {"uv": [0, 4, 14 - body_from_z, 10], "texture": "#body"},
                    "up": {"uv": [0, 0, body_to_x - body_from_x, 14 - body_from_z], "texture": "#body"},
                    "down": {"uv": [0, 0, body_to_x - body_from_x, 14 - body_from_z], "texture": "#body"}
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

    return model


# Real GBU specifications: (length_ft, diameter_in, weight_lbs, has_guidance, is_penetrator)
gbu_specs = {
    'gbu_2': (11.75, 18, 750, True, False),
    'gbu_5': (14.0, 24, 2000, True, False),
    'gbu_10': (14.5, 24, 2000, True, False),
    'gbu_12': (10.75, 10.75, 500, True, False),
    'gbu_16': (11.8, 14, 1000, True, False),
    'gbu_24': (14.5, 24, 2000, True, True),
    'gbu_28': (19.5, 14.5, 5000, True, True),  # Bunker buster
    'gbu_29': (12.5, 16, 1000, True, False),
    'gbu_30': (11.6, 11.8, 500, True, False),
    'gbu_31': (12.5, 18, 2000, True, False),
    'gbu_32': (12.5, 16, 1000, True, False),
    'gbu_39': (5.9, 7.5, 250, True, False),
    'gbu_48': (11.3, 12, 500, True, False),
    'gbu_49': (14.5, 24, 2000, True, True),
    'gbu_53': (5.9, 7.5, 250, True, False),
    'gbu_57': (20.5, 31.5, 30000, True, True),  # Massive Ordnance Penetrator
    'gbu_62': (10.5, 10, 500, True, False),
    'gbu_64': (11.0, 11, 500, True, False),
    'gbu_72': (10.8, 10.75, 500, True, True),
}

print("=" * 60)
print("Creating detailed 3D Blockbench models with proper proportions...")
print("=" * 60)

# Create item models
os.makedirs("src/main/resources/assets/realistic-cas/models/item", exist_ok=True)
os.makedirs("src/main/resources/assets/realistic-cas/models/block", exist_ok=True)

for name, (length_ft, diam_in, weight_lbs, has_guidance, is_pen) in gbu_specs.items():
    # Calculate aspect ratio
    length_m = length_ft * 0.3048
    diam_m = diam_in * 0.0254
    aspect_ratio = length_m / diam_m

    # Create item model
    model = create_detailed_bomb_model(name, length_ft, diam_in, weight_lbs, has_guidance, is_pen)
    with open(f"src/main/resources/assets/realistic-cas/models/item/{name}.json", 'w') as f:
        json.dump(model, f, indent=2)

    # Create block model (simplified for placed blocks)
    # Calculate block model dimensions
    scale_factor = 0.6 if weight_lbs < 1000 else 0.55 if weight_lbs < 10000 else 0.5
    length_blocks = (length_ft * 0.3048) * scale_factor
    diameter_blocks = (diam_in * 0.0254) * scale_factor
    length_16 = int(length_blocks * 16)
    width_16 = max(4, int(diameter_blocks * 16))

    block_model = create_block_model(name, length_16, width_16)
    with open(f"src/main/resources/assets/realistic-cas/models/block/{name}_block.json", 'w') as f:
        json.dump(block_model, f, indent=2)

    print(f"  {name.upper():12} | {length_ft:5.2f}ft x {diam_in:5.2f}in | {weight_lbs:6}lbs | Ratio: {aspect_ratio:5.2f}:1 | Elements: {len(model['elements']):2}")

print("=" * 60)
print(f"✓ Created {len(gbu_specs)} item models with proper aspect ratios")
print(f"✓ Created {len(gbu_specs)} block models with valid JSON")
print("=" * 60)
