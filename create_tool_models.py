import json
import os

def create_laser_designator_model(name, is_tripod=False):
    """Create detailed 3D model for laser designators"""

    elements = []

    if is_tripod:
        # Tripod-mounted - larger, more detailed
        # Main body (rectangular box)
        elements.append({
            "name": "body",
            "from": [5, 4, 4],
            "to": [11, 10, 12],
            "faces": {
                "north": {"uv": [0, 0, 6, 6], "texture": "#layer0"},
                "east": {"uv": [0, 0, 8, 6], "texture": "#layer0"},
                "south": {"uv": [0, 0, 6, 6], "texture": "#layer0"},
                "west": {"uv": [0, 0, 8, 6], "texture": "#layer0"},
                "up": {"uv": [0, 0, 6, 8], "texture": "#layer0"},
                "down": {"uv": [0, 0, 6, 8], "texture": "#layer0"}
            }
        })

        # Lens assembly
        elements.append({
            "name": "lens",
            "from": [6, 5, 2],
            "to": [10, 9, 4],
            "faces": {
                "north": {"uv": [0, 8, 4, 12], "texture": "#layer0"},
                "east": {"uv": [0, 8, 2, 12], "texture": "#layer0"},
                "south": {"uv": [0, 8, 4, 12], "texture": "#layer0"},
                "west": {"uv": [0, 8, 2, 12], "texture": "#layer0"},
                "up": {"uv": [0, 8, 4, 10], "texture": "#layer0"},
                "down": {"uv": [0, 8, 4, 10], "texture": "#layer0"}
            }
        })

        # Tripod legs (3)
        for i in range(3):
            angle = i * 120
            elements.append({
                "name": f"leg_{i}",
                "from": [7.5, 0, 7.5],
                "to": [8.5, 4, 8.5],
                "rotation": {"angle": angle, "axis": "y", "origin": [8, 2, 8]},
                "faces": {
                    "north": {"uv": [12, 0, 13, 4], "texture": "#layer0"},
                    "south": {"uv": [12, 0, 13, 4], "texture": "#layer0"},
                    "east": {"uv": [12, 0, 13, 4], "texture": "#layer0"},
                    "west": {"uv": [12, 0, 13, 4], "texture": "#layer0"}
                }
            })
    else:
        # Handheld - compact
        # Main body
        elements.append({
            "name": "body",
            "from": [6, 2, 4],
            "to": [10, 8, 12],
            "faces": {
                "north": {"uv": [0, 0, 4, 6], "texture": "#layer0"},
                "east": {"uv": [0, 0, 8, 6], "texture": "#layer0"},
                "south": {"uv": [0, 0, 4, 6], "texture": "#layer0"},
                "west": {"uv": [0, 0, 8, 6], "texture": "#layer0"},
                "up": {"uv": [0, 0, 4, 8], "texture": "#layer0"},
                "down": {"uv": [0, 0, 4, 8], "texture": "#layer0"}
            }
        })

        # Lens
        elements.append({
            "name": "lens",
            "from": [6.5, 3, 2],
            "to": [9.5, 7, 4],
            "faces": {
                "north": {"uv": [4, 6, 7, 10], "texture": "#layer0"},
                "east": {"uv": [4, 6, 6, 10], "texture": "#layer0"},
                "south": {"uv": [4, 6, 7, 10], "texture": "#layer0"},
                "west": {"uv": [4, 6, 6, 10], "texture": "#layer0"}
            }
        })

        # Grip
        elements.append({
            "name": "grip",
            "from": [6.5, 0, 8],
            "to": [9.5, 2, 11],
            "faces": {
                "north": {"uv": [8, 0, 11, 2], "texture": "#layer0"},
                "east": {"uv": [8, 0, 11, 2], "texture": "#layer0"},
                "south": {"uv": [8, 0, 11, 2], "texture": "#layer0"},
                "west": {"uv": [8, 0, 11, 2], "texture": "#layer0"},
                "down": {"uv": [8, 0, 11, 3], "texture": "#layer0"}
            }
        })

    model = {
        "credit": "Realistic CAS Mod",
        "parent": "minecraft:item/handheld",
        "texture_size": [16, 16],
        "textures": {
            "layer0": f"realistic-cas:item/{name}",
            "particle": f"realistic-cas:item/{name}"
        },
        "elements": elements,
        "display": {
            "thirdperson_righthand": {
                "rotation": [0, 90, 0],
                "translation": [0, 4, 2],
                "scale": [0.7, 0.7, 0.7]
            },
            "firstperson_righthand": {
                "rotation": [0, -90, 25],
                "translation": [1, 2, 0],
                "scale": [0.6, 0.6, 0.6]
            },
            "gui": {
                "rotation": [30, 45, 0],
                "scale": [0.9, 0.9, 0.9]
            }
        }
    }

    return model

def create_gps_designator_model():
    """Create GPS coordinate designator model"""

    elements = [
        # Main device body
        {
            "name": "body",
            "from": [4, 2, 5],
            "to": [12, 10, 11],
            "faces": {
                "north": {"uv": [0, 0, 8, 8], "texture": "#layer0"},
                "east": {"uv": [0, 0, 6, 8], "texture": "#layer0"},
                "south": {"uv": [0, 0, 8, 8], "texture": "#layer0"},
                "west": {"uv": [0, 0, 6, 8], "texture": "#layer0"},
                "up": {"uv": [0, 0, 8, 6], "texture": "#layer0"},
                "down": {"uv": [0, 0, 8, 6], "texture": "#layer0"}
            }
        },
        # Screen
        {
            "name": "screen",
            "from": [4.5, 5, 10.5],
            "to": [11.5, 9, 11],
            "faces": {
                "north": {"uv": [8, 0, 15, 4], "texture": "#layer0"},
                "south": {"uv": [8, 0, 15, 4], "texture": "#layer0"}
            }
        }
    ]

    model = {
        "credit": "Realistic CAS Mod",
        "parent": "minecraft:item/handheld",
        "texture_size": [16, 16],
        "textures": {
            "layer0": "realistic-cas:item/coordinate_designator",
            "particle": "realistic-cas:item/coordinate_designator"
        },
        "elements": elements,
        "display": {
            "thirdperson_righthand": {
                "rotation": [0, 90, 0],
                "translation": [0, 3, 1],
                "scale": [0.7, 0.7, 0.7]
            },
            "firstperson_righthand": {
                "rotation": [0, -90, 15],
                "translation": [0, 2, 0],
                "scale": [0.6, 0.6, 0.6]
            },
            "gui": {
                "rotation": [30, 45, 0],
                "scale": [0.9, 0.9, 0.9]
            }
        }
    }

    return model

def create_radio_model():
    """Create radio model"""

    elements = [
        # Radio body
        {
            "name": "body",
            "from": [5, 2, 5],
            "to": [11, 12, 10],
            "faces": {
                "north": {"uv": [0, 0, 6, 10], "texture": "#layer0"},
                "east": {"uv": [0, 0, 5, 10], "texture": "#layer0"},
                "south": {"uv": [0, 0, 6, 10], "texture": "#layer0"},
                "west": {"uv": [0, 0, 5, 10], "texture": "#layer0"},
                "up": {"uv": [0, 0, 6, 5], "texture": "#layer0"},
                "down": {"uv": [0, 0, 6, 5], "texture": "#layer0"}
            }
        },
        # Antenna
        {
            "name": "antenna",
            "from": [7.5, 12, 7],
            "to": [8.5, 18, 8],
            "faces": {
                "north": {"uv": [6, 0, 7, 6], "texture": "#layer0"},
                "east": {"uv": [6, 0, 7, 6], "texture": "#layer0"},
                "south": {"uv": [6, 0, 7, 6], "texture": "#layer0"},
                "west": {"uv": [6, 0, 7, 6], "texture": "#layer0"}
            }
        }
    ]

    model = {
        "credit": "Realistic CAS Mod",
        "parent": "minecraft:item/handheld",
        "texture_size": [16, 16],
        "textures": {
            "layer0": "realistic-cas:item/radio",
            "particle": "realistic-cas:item/radio"
        },
        "elements": elements,
        "display": {
            "thirdperson_righthand": {
                "rotation": [0, 90, 0],
                "translation": [0, 3, 1],
                "scale": [0.6, 0.6, 0.6]
            },
            "firstperson_righthand": {
                "rotation": [0, -90, 15],
                "translation": [0, 1, 0],
                "scale": [0.5, 0.5, 0.5]
            },
            "gui": {
                "rotation": [30, 45, 0],
                "scale": [0.8, 0.8, 0.8]
            }
        }
    }

    return model

print("Creating detailed 3D models for tools...")

# Create laser designator models
models = {
    'lldr': create_laser_designator_model('lldr', False),
    'lldr_2h': create_laser_designator_model('lldr_2h', False),
    'gltd_ii': create_laser_designator_model('gltd_ii', True),
    'gltd_iii': create_laser_designator_model('gltd_iii', True),
    'jtac_ltd': create_laser_designator_model('jtac_ltd', True),
    'coordinate_designator': create_gps_designator_model(),
    'radio': create_radio_model()
}

for name, model in models.items():
    with open(f"src/main/resources/assets/realistic-cas/models/item/{name}.json", 'w') as f:
        json.dump(model, f, indent=2)
    print(f"  Created {name}")

print(f"\nCreated {len(models)} detailed tool models")
print("\nAll items now have full 3D Blockbench-style models!")
