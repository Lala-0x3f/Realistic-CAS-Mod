#!/usr/bin/env python3
"""
Generate 64x64 pixel art textures for bomb entities.
High-detail military ordnance with proper shading, panel lines, and markings.
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Color palettes
BODY_GRAYS = {
    'base': (112, 112, 112),      # #707070
    'highlight': (144, 144, 144),  # #909090
    'highlight2': (160, 160, 160), # #A0A0A0
    'shadow': (80, 80, 80),        # #505050
    'shadow2': (64, 64, 64),       # #404040
    'dark': (48, 48, 48),          # #303030
}

GUIDANCE_KIT = {
    'yellow': (255, 200, 0),       # #FFC800
    'yellow_highlight': (255, 215, 0),  # #FFD700
    'yellow_bright': (255, 235, 59),    # #FFEB3B
    'black': (0, 0, 0),
    'red': (255, 0, 0),
}

FINS = {
    'silver': (176, 176, 176),     # #B0B0B0
    'silver_mid': (192, 192, 192), # #C0C0C0
    'silver_light': (208, 208, 208), # #D0D0D0
    'shadow': (128, 128, 128),     # #808080
    'edge': (224, 224, 224),       # #E0E0E0
}

DETAILS = {
    'panel_line': (40, 40, 40),    # #282828
    'rivet': (80, 80, 80),         # #505050
    'white': (255, 255, 255),
}

def draw_cylinder_shading(img, x_start, x_end, y_start, y_end, base_color):
    """Draw cylindrical shading for a bomb body section."""
    pixels = img.load()
    width = x_end - x_start
    center_x = x_start + width // 2

    for y in range(y_start, y_end):
        for x in range(x_start, x_end):
            # Distance from center for shading
            dist_from_center = abs(x - center_x)
            ratio = dist_from_center / (width / 2) if width > 0 else 0

            # Light from top-right
            if x > center_x + 2:
                # Highlight side
                if ratio < 0.3:
                    pixels[x, y] = BODY_GRAYS['highlight']
                elif ratio < 0.6:
                    pixels[x, y] = base_color
                else:
                    pixels[x, y] = BODY_GRAYS['shadow2']
            elif x < center_x - 2:
                # Shadow side
                if ratio < 0.3:
                    pixels[x, y] = base_color
                elif ratio < 0.6:
                    pixels[x, y] = BODY_GRAYS['shadow']
                else:
                    pixels[x, y] = BODY_GRAYS['shadow2']
            else:
                # Center
                pixels[x, y] = base_color

def draw_panel_lines(img, y_positions, x_start=0, x_end=64):
    """Draw horizontal panel lines."""
    pixels = img.load()
    for y in y_positions:
        if 0 <= y < 64:
            for x in range(x_start, x_end):
                pixels[x, y] = DETAILS['panel_line']

def draw_vertical_panel_line(img, x, y_start, y_end):
    """Draw a vertical panel line."""
    pixels = img.load()
    for y in range(y_start, y_end):
        if 0 <= y < 64 and 0 <= x < 64:
            pixels[x, y] = DETAILS['panel_line']

def draw_rivets(img, y, x_positions):
    """Draw rivet dots at specified positions."""
    pixels = img.load()
    for x in x_positions:
        if 0 <= x < 64 and 0 <= y < 64:
            pixels[x, y] = DETAILS['rivet']

def draw_nose_cone(img, end_y, sharpness='normal'):
    """Draw the nose cone section."""
    pixels = img.load()

    if sharpness == 'sharp':
        # Very sharp penetrator tip
        tip_color = BODY_GRAYS['dark']
        for y in range(0, end_y):
            radius = int((y / end_y) * 32)
            if radius == 0:
                pixels[32, y] = tip_color
            else:
                for x in range(32 - radius, 32 + radius + 1):
                    if 0 <= x < 64:
                        # Highlight on right, shadow on left
                        if x > 32 + radius * 0.3:
                            pixels[x, y] = BODY_GRAYS['shadow']
                        elif x < 32 - radius * 0.3:
                            pixels[x, y] = BODY_GRAYS['shadow2']
                        else:
                            pixels[x, y] = BODY_GRAYS['shadow']
    elif sharpness == 'blunt':
        # Blunt JDAM nose
        for y in range(0, end_y):
            radius = int((y / end_y) * 28) + 4
            for x in range(32 - radius, 32 + radius + 1):
                if 0 <= x < 64:
                    if x > 36:
                        pixels[x, y] = BODY_GRAYS['base']
                    elif x < 28:
                        pixels[x, y] = BODY_GRAYS['shadow']
                    else:
                        pixels[x, y] = BODY_GRAYS['shadow2']
    else:
        # Standard smooth cone
        for y in range(0, end_y):
            radius = int((y / end_y) * 30)
            if radius == 0:
                pixels[32, y] = BODY_GRAYS['shadow']
            else:
                for x in range(32 - radius, 32 + radius + 1):
                    if 0 <= x < 64:
                        if x > 34:
                            pixels[x, y] = BODY_GRAYS['base']
                        elif x < 30:
                            pixels[x, y] = BODY_GRAYS['shadow2']
                        else:
                            pixels[x, y] = BODY_GRAYS['shadow']

def draw_guidance_section(img, y_start, y_end, bomb_type='standard'):
    """Draw the yellow guidance kit section."""
    pixels = img.load()

    # Black borders
    for x in range(10, 54):
        pixels[x, y_start] = GUIDANCE_KIT['black']
        pixels[x, y_start + 1] = GUIDANCE_KIT['black']
        pixels[x, y_end - 1] = GUIDANCE_KIT['black']
        pixels[x, y_end - 2] = GUIDANCE_KIT['black']

    # Yellow body
    for y in range(y_start + 2, y_end - 2):
        for x in range(10, 54):
            # Highlight on top
            if y < y_start + 4:
                pixels[x, y] = GUIDANCE_KIT['yellow_highlight']
            elif x > 36:
                pixels[x, y] = GUIDANCE_KIT['yellow']
            elif x < 28:
                pixels[x, y] = (200, 160, 0)  # Darker yellow shadow
            else:
                pixels[x, y] = GUIDANCE_KIT['yellow']

    # Details based on type
    mid_y = (y_start + y_end) // 2

    if bomb_type == 'jdam':
        # Box-shaped antenna
        for bx in range(34, 38):
            for by in range(mid_y - 1, mid_y + 2):
                if 0 <= by < 64:
                    pixels[bx, by] = GUIDANCE_KIT['black']

    # Text area markings (small boxes)
    for x in [15, 20, 25]:
        pixels[x, mid_y] = DETAILS['white']
        pixels[x + 1, mid_y] = DETAILS['white']

def draw_warning_stripe(img, y_start, y_end):
    """Draw diagonal yellow/black warning stripe."""
    pixels = img.load()

    for y in range(y_start, y_end):
        for x in range(14, 50):
            # Diagonal stripe pattern
            if ((x + y * 2) // 3) % 2 == 0:
                pixels[x, y] = GUIDANCE_KIT['yellow']
            else:
                pixels[x, y] = GUIDANCE_KIT['black']

def draw_tail_fins(img, y_start):
    """Draw tail fin section."""
    pixels = img.load()

    # Fin cross pattern
    for y in range(y_start, 64):
        # Horizontal fins
        for x in range(8, 56):
            if abs(y - (y_start + 4)) < 2:
                if x > 36:
                    pixels[x, y] = FINS['silver_light']
                elif x < 28:
                    pixels[x, y] = FINS['shadow']
                else:
                    pixels[x, y] = FINS['silver']

        # Vertical body center
        for x in range(28, 36):
            if y > y_start + 2:
                pixels[x, y] = FINS['silver_mid']

    # Fin edges highlight
    for y in range(y_start, min(y_start + 7, 64)):
        pixels[8, y] = FINS['edge']
        pixels[55, y] = FINS['shadow']

def create_gbu12():
    """Create GBU-12 Paveway II texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-12)
    draw_nose_cone(img, 12, 'normal')

    # Forward body (13-20)
    draw_cylinder_shading(img, 10, 54, 13, 20, BODY_GRAYS['base'])
    draw_panel_lines(img, [13, 20])
    draw_rivets(img, 16, [12, 18, 24, 30, 36, 42, 48, 52])

    # Guidance kit (21-32)
    draw_guidance_section(img, 21, 32, 'standard')

    # Main body (33-48)
    draw_cylinder_shading(img, 10, 54, 33, 48, BODY_GRAYS['base'])
    draw_panel_lines(img, [33, 38, 43, 48])
    draw_rivets(img, 35, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 40, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 45, [12, 20, 28, 36, 44, 52])

    # Warning stripe section
    draw_warning_stripe(img, 41, 44)

    # Tail section (49-56)
    draw_cylinder_shading(img, 10, 54, 49, 56, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [49, 56])

    # Tail fins (57-64)
    draw_tail_fins(img, 57)

    return img

def create_gbu31():
    """Create GBU-31 JDAM texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Blunt nose cone (0-12)
    draw_nose_cone(img, 12, 'blunt')

    # Forward body (13-20)
    draw_cylinder_shading(img, 10, 54, 13, 20, BODY_GRAYS['base'])
    draw_panel_lines(img, [13, 20])
    draw_rivets(img, 16, [12, 18, 24, 30, 36, 42, 48, 52])

    # JDAM guidance kit (21-32) - more angular
    draw_guidance_section(img, 21, 32, 'jdam')

    # GPS antenna details
    pixels = img.load()
    for x in range(30, 34):
        for y in range(23, 26):
            pixels[x, y] = GUIDANCE_KIT['black']

    # Main body (33-48)
    draw_cylinder_shading(img, 10, 54, 33, 48, BODY_GRAYS['base'])
    draw_panel_lines(img, [33, 38, 43, 48])
    draw_rivets(img, 35, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 40, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 45, [12, 20, 28, 36, 44, 52])

    # Tail section (49-56)
    draw_cylinder_shading(img, 10, 54, 49, 56, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [49, 56])

    # Tail fins (57-64)
    draw_tail_fins(img, 57)

    return img

def create_gbu39():
    """Create GBU-39 Small Diameter Bomb texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Sharp nose cone (0-10) - shorter
    draw_nose_cone(img, 10, 'normal')

    # Forward body (11-16) - thinner
    draw_cylinder_shading(img, 16, 48, 11, 16, BODY_GRAYS['base'])
    draw_panel_lines(img, [11, 16])

    # Guidance kit (17-26) - compact
    draw_guidance_section(img, 17, 26, 'standard')

    # Main body (27-38) - sleek
    draw_cylinder_shading(img, 16, 48, 27, 38, BODY_GRAYS['base'])
    draw_panel_lines(img, [27, 32, 38])
    draw_rivets(img, 30, [18, 24, 30, 36, 42, 46])
    draw_rivets(img, 35, [18, 24, 30, 36, 42, 46])

    # Tail section (39-44)
    draw_cylinder_shading(img, 16, 48, 39, 44, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [39, 44])

    # Tail fins (45-48) - compact
    pixels = img.load()
    for y in range(45, 49):
        for x in range(12, 52):
            if abs(y - 46) < 1:
                if x > 36:
                    pixels[x, y] = FINS['silver_light']
                elif x < 28:
                    pixels[x, y] = FINS['shadow']
                else:
                    pixels[x, y] = FINS['silver']

    return img

def create_gbu57():
    """Create GBU-57 MOP (Massive Ordnance Penetrator) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Very sharp reinforced nose (0-14)
    draw_nose_cone(img, 14, 'sharp')

    # Reinforcement rings
    pixels = img.load()
    for x in range(8, 56):
        pixels[x, 14] = BODY_GRAYS['dark']
        pixels[x, 15] = BODY_GRAYS['shadow2']

    # Thick forward body (16-22)
    draw_cylinder_shading(img, 8, 56, 16, 22, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [16, 22])
    draw_rivets(img, 19, [10, 16, 22, 28, 34, 40, 46, 52])

    # Guidance section (23-32)
    draw_guidance_section(img, 23, 32, 'standard')

    # Heavy main body (33-50)
    draw_cylinder_shading(img, 8, 56, 33, 50, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [33, 38, 43, 48, 50])

    # Heavy riveting
    for y in [35, 40, 45]:
        draw_rivets(img, y, [10, 16, 22, 28, 34, 40, 46, 52])

    # Warning markings
    draw_warning_stripe(img, 44, 47)

    # Tail section (51-56)
    draw_cylinder_shading(img, 8, 56, 51, 56, BODY_GRAYS['shadow2'])
    draw_panel_lines(img, [51, 56])

    # Tail fins (57-64)
    draw_tail_fins(img, 57)

    return img

def create_gbu2():
    """Create GBU-2 Paveway II (Mk82 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-10)
    draw_nose_cone(img, 10, 'normal')

    # Forward body (11-18)
    draw_cylinder_shading(img, 12, 52, 11, 18, BODY_GRAYS['base'])
    draw_panel_lines(img, [11, 18])
    draw_rivets(img, 14, [14, 20, 28, 36, 44, 50])

    # Guidance kit (19-30)
    draw_guidance_section(img, 19, 30, 'standard')

    # Main body (31-46)
    draw_cylinder_shading(img, 12, 52, 31, 46, BODY_GRAYS['base'])
    draw_panel_lines(img, [31, 36, 41, 46])
    draw_rivets(img, 33, [14, 22, 30, 38, 46, 50])
    draw_rivets(img, 38, [14, 22, 30, 38, 46, 50])
    draw_rivets(img, 43, [14, 22, 30, 38, 46, 50])

    # Tail section (47-54)
    draw_cylinder_shading(img, 12, 52, 47, 54, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [47, 54])

    # Tail fins (55-64)
    draw_tail_fins(img, 55)

    return img


def create_gbu5():
    """Create GBU-5 Paveway II (Mk84 variant) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-13)
    draw_nose_cone(img, 13, 'normal')

    # Forward body (14-22)
    draw_cylinder_shading(img, 10, 54, 14, 22, BODY_GRAYS['base'])
    draw_panel_lines(img, [14, 22])
    draw_rivets(img, 18, [12, 18, 24, 30, 36, 42, 48, 52])

    # Guidance kit (23-34)
    draw_guidance_section(img, 23, 34, 'standard')

    # Main body (35-50)
    draw_cylinder_shading(img, 10, 54, 35, 50, BODY_GRAYS['base'])
    draw_panel_lines(img, [35, 40, 45, 50])
    draw_rivets(img, 37, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 42, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 47, [12, 20, 28, 36, 44, 52])

    # Tail section (51-57)
    draw_cylinder_shading(img, 10, 54, 51, 57, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [51, 57])

    # Tail fins (58-64)
    draw_tail_fins(img, 58)

    return img


def create_gbu10():
    """Create GBU-10 Paveway II (Mk84 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-14)
    draw_nose_cone(img, 14, 'normal')

    # Forward body (15-22)
    draw_cylinder_shading(img, 10, 54, 15, 22, BODY_GRAYS['base'])
    draw_panel_lines(img, [15, 22])
    draw_rivets(img, 18, [12, 18, 24, 30, 36, 42, 48, 52])

    # Guidance kit (23-34)
    draw_guidance_section(img, 23, 34, 'standard')

    # Main body (35-50)
    draw_cylinder_shading(img, 10, 54, 35, 50, BODY_GRAYS['base'])
    draw_panel_lines(img, [35, 40, 45, 50])
    draw_rivets(img, 37, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 42, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 47, [12, 20, 28, 36, 44, 52])

    # Warning stripe
    draw_warning_stripe(img, 43, 46)

    # Tail section (51-57)
    draw_cylinder_shading(img, 10, 54, 51, 57, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [51, 57])

    # Tail fins (58-64)
    draw_tail_fins(img, 58)

    return img


def create_gbu16():
    """Create GBU-16 Paveway II (Mk83 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-11)
    draw_nose_cone(img, 11, 'normal')

    # Forward body (12-19)
    draw_cylinder_shading(img, 11, 53, 12, 19, BODY_GRAYS['base'])
    draw_panel_lines(img, [12, 19])
    draw_rivets(img, 15, [13, 19, 25, 31, 37, 43, 49])

    # Guidance kit (20-31)
    draw_guidance_section(img, 20, 31, 'standard')

    # Main body (32-47)
    draw_cylinder_shading(img, 11, 53, 32, 47, BODY_GRAYS['base'])
    draw_panel_lines(img, [32, 37, 42, 47])
    draw_rivets(img, 34, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 39, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 44, [13, 21, 29, 37, 45, 51])

    # Tail section (48-55)
    draw_cylinder_shading(img, 11, 53, 48, 55, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [48, 55])

    # Tail fins (56-64)
    draw_tail_fins(img, 56)

    return img


def create_gbu24():
    """Create GBU-24 Paveway III texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Longer nose cone (0-14)
    draw_nose_cone(img, 14, 'normal')

    # Forward body (15-22)
    draw_cylinder_shading(img, 9, 55, 15, 22, BODY_GRAYS['base'])
    draw_panel_lines(img, [15, 22])
    draw_rivets(img, 18, [11, 17, 23, 29, 35, 41, 47, 53])

    # Guidance kit with airfoils (23-35)
    draw_guidance_section(img, 23, 35, 'standard')

    # Airfoil indicators (pop-out wings)
    pixels = img.load()
    for x in range(6, 9):
        for y in range(27, 31):
            pixels[x, y] = FINS['silver_mid']
    for x in range(55, 58):
        for y in range(27, 31):
            pixels[x, y] = FINS['silver_mid']

    # Main body (36-51)
    draw_cylinder_shading(img, 9, 55, 36, 51, BODY_GRAYS['base'])
    draw_panel_lines(img, [36, 41, 46, 51])
    draw_rivets(img, 38, [11, 19, 27, 35, 43, 51])
    draw_rivets(img, 43, [11, 19, 27, 35, 43, 51])
    draw_rivets(img, 48, [11, 19, 27, 35, 43, 51])

    # Tail section (52-58)
    draw_cylinder_shading(img, 9, 55, 52, 58, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [52, 58])

    # Tail fins (59-64)
    draw_tail_fins(img, 59)

    return img


def create_gbu29():
    """Create GBU-29 JDAM (Mk84 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Blunt nose cone (0-13)
    draw_nose_cone(img, 13, 'blunt')

    # Forward body (14-21)
    draw_cylinder_shading(img, 10, 54, 14, 21, BODY_GRAYS['base'])
    draw_panel_lines(img, [14, 21])
    draw_rivets(img, 17, [12, 18, 24, 30, 36, 42, 48, 52])

    # JDAM guidance kit (22-33)
    draw_guidance_section(img, 22, 33, 'jdam')

    # GPS antenna
    pixels = img.load()
    for x in range(30, 34):
        for y in range(24, 27):
            pixels[x, y] = GUIDANCE_KIT['black']

    # Main body (34-49)
    draw_cylinder_shading(img, 10, 54, 34, 49, BODY_GRAYS['base'])
    draw_panel_lines(img, [34, 39, 44, 49])
    draw_rivets(img, 36, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 41, [12, 20, 28, 36, 44, 52])
    draw_rivets(img, 46, [12, 20, 28, 36, 44, 52])

    # Tail section (50-57)
    draw_cylinder_shading(img, 10, 54, 50, 57, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [50, 57])

    # Tail fins (58-64)
    draw_tail_fins(img, 58)

    return img


def create_gbu30():
    """Create GBU-30 JDAM (Mk82 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Blunt nose cone (0-11)
    draw_nose_cone(img, 11, 'blunt')

    # Forward body (12-19)
    draw_cylinder_shading(img, 11, 53, 12, 19, BODY_GRAYS['base'])
    draw_panel_lines(img, [12, 19])
    draw_rivets(img, 15, [13, 19, 25, 31, 37, 43, 49])

    # JDAM guidance kit (20-31)
    draw_guidance_section(img, 20, 31, 'jdam')

    # GPS antenna
    pixels = img.load()
    for x in range(30, 34):
        for y in range(22, 25):
            pixels[x, y] = GUIDANCE_KIT['black']

    # Main body (32-47)
    draw_cylinder_shading(img, 11, 53, 32, 47, BODY_GRAYS['base'])
    draw_panel_lines(img, [32, 37, 42, 47])
    draw_rivets(img, 34, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 39, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 44, [13, 21, 29, 37, 45, 51])

    # Tail section (48-55)
    draw_cylinder_shading(img, 11, 53, 48, 55, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [48, 55])

    # Tail fins (56-64)
    draw_tail_fins(img, 56)

    return img


def create_gbu32():
    """Create GBU-32 JDAM (Mk83 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Blunt nose cone (0-12)
    draw_nose_cone(img, 12, 'blunt')

    # Forward body (13-20)
    draw_cylinder_shading(img, 11, 53, 13, 20, BODY_GRAYS['base'])
    draw_panel_lines(img, [13, 20])
    draw_rivets(img, 16, [13, 19, 25, 31, 37, 43, 49])

    # JDAM guidance kit (21-32)
    draw_guidance_section(img, 21, 32, 'jdam')

    # GPS antenna
    pixels = img.load()
    for x in range(30, 34):
        for y in range(23, 26):
            pixels[x, y] = GUIDANCE_KIT['black']

    # Main body (33-48)
    draw_cylinder_shading(img, 11, 53, 33, 48, BODY_GRAYS['base'])
    draw_panel_lines(img, [33, 38, 43, 48])
    draw_rivets(img, 35, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 40, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 45, [13, 21, 29, 37, 45, 51])

    # Tail section (49-56)
    draw_cylinder_shading(img, 11, 53, 49, 56, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [49, 56])

    # Tail fins (57-64)
    draw_tail_fins(img, 57)

    return img


def create_gbu48():
    """Create GBU-48 Dual Mode (Mk82 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-11)
    draw_nose_cone(img, 11, 'normal')

    # Forward body (12-19)
    draw_cylinder_shading(img, 11, 53, 12, 19, BODY_GRAYS['base'])
    draw_panel_lines(img, [12, 19])
    draw_rivets(img, 15, [13, 19, 25, 31, 37, 43, 49])

    # Dual mode guidance kit (20-31)
    draw_guidance_section(img, 20, 31, 'standard')

    # GPS antenna marking
    pixels = img.load()
    for x in range(30, 33):
        for y in range(23, 25):
            pixels[x, y] = GUIDANCE_KIT['black']

    # Main body (32-47)
    draw_cylinder_shading(img, 11, 53, 32, 47, BODY_GRAYS['base'])
    draw_panel_lines(img, [32, 37, 42, 47])
    draw_rivets(img, 34, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 39, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 44, [13, 21, 29, 37, 45, 51])

    # Tail section (48-55)
    draw_cylinder_shading(img, 11, 53, 48, 55, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [48, 55])

    # Tail fins (56-64)
    draw_tail_fins(img, 56)

    return img


def create_gbu49():
    """Create GBU-49 Dual Mode (Mk83 base) texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-12)
    draw_nose_cone(img, 12, 'normal')

    # Forward body (13-20)
    draw_cylinder_shading(img, 11, 53, 13, 20, BODY_GRAYS['base'])
    draw_panel_lines(img, [13, 20])
    draw_rivets(img, 16, [13, 19, 25, 31, 37, 43, 49])

    # Dual mode guidance kit (21-33)
    draw_guidance_section(img, 21, 33, 'standard')

    # GPS antenna marking
    pixels = img.load()
    for x in range(30, 33):
        for y in range(24, 26):
            pixels[x, y] = GUIDANCE_KIT['black']

    # Main body (34-49)
    draw_cylinder_shading(img, 11, 53, 34, 49, BODY_GRAYS['base'])
    draw_panel_lines(img, [34, 39, 44, 49])
    draw_rivets(img, 36, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 41, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 46, [13, 21, 29, 37, 45, 51])

    # Tail section (50-57)
    draw_cylinder_shading(img, 11, 53, 50, 57, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [50, 57])

    # Tail fins (58-64)
    draw_tail_fins(img, 58)

    return img


def create_gbu53():
    """Create GBU-53 StormBreaker texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Sharp nose cone (0-10)
    draw_nose_cone(img, 10, 'normal')

    # Tri-mode seeker section (11-16)
    draw_cylinder_shading(img, 18, 46, 11, 16, BODY_GRAYS['dark'])

    # Forward body (17-24)
    draw_cylinder_shading(img, 18, 46, 17, 24, BODY_GRAYS['base'])
    draw_panel_lines(img, [17, 24])

    # Guidance kit (25-34)
    draw_guidance_section(img, 25, 34, 'standard')

    # Main body (35-42)
    draw_cylinder_shading(img, 18, 46, 35, 42, BODY_GRAYS['base'])
    draw_panel_lines(img, [35, 42])
    draw_rivets(img, 38, [20, 26, 32, 38, 44])

    # Tail section (43-48)
    draw_cylinder_shading(img, 18, 46, 43, 48, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [43, 48])

    # Compact tail fins (49-52)
    pixels = img.load()
    for y in range(49, 53):
        for x in range(14, 50):
            if abs(y - 50) < 1:
                if x > 36:
                    pixels[x, y] = FINS['silver_light']
                elif x < 28:
                    pixels[x, y] = FINS['shadow']
                else:
                    pixels[x, y] = FINS['silver']

    return img


def create_gbu62():
    """Create GBU-62 Quick Strike mine texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-11)
    draw_nose_cone(img, 11, 'normal')

    # Forward body (12-19)
    draw_cylinder_shading(img, 11, 53, 12, 19, BODY_GRAYS['base'])
    draw_panel_lines(img, [12, 19])
    draw_rivets(img, 15, [13, 19, 25, 31, 37, 43, 49])

    # Guidance kit (20-31)
    draw_guidance_section(img, 20, 31, 'standard')

    # Main body (32-47)
    draw_cylinder_shading(img, 11, 53, 32, 47, BODY_GRAYS['base'])
    draw_panel_lines(img, [32, 37, 42, 47])
    draw_rivets(img, 34, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 39, [13, 21, 29, 37, 45, 51])
    draw_rivets(img, 44, [13, 21, 29, 37, 45, 51])

    # Mine markings (yellow dots)
    pixels = img.load()
    for x in range(16, 48, 8):
        for y in range(36, 44, 4):
            pixels[x, y] = GUIDANCE_KIT['yellow']
            pixels[x+1, y] = GUIDANCE_KIT['yellow']

    # Tail section (48-55)
    draw_cylinder_shading(img, 11, 53, 48, 55, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [48, 55])

    # Tail fins (56-64)
    draw_tail_fins(img, 56)

    return img


def create_gbu64():
    """Create GBU-64 tactical munition texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Nose cone (0-10)
    draw_nose_cone(img, 10, 'normal')

    # Forward body (11-18)
    draw_cylinder_shading(img, 12, 52, 11, 18, BODY_GRAYS['base'])
    draw_panel_lines(img, [11, 18])
    draw_rivets(img, 14, [14, 20, 28, 36, 44, 50])

    # Main body (19-50)
    draw_cylinder_shading(img, 12, 52, 19, 50, BODY_GRAYS['base'])
    draw_panel_lines(img, [19, 28, 37, 46, 50])
    draw_rivets(img, 24, [14, 22, 30, 38, 46, 50])
    draw_rivets(img, 33, [14, 22, 30, 38, 46, 50])
    draw_rivets(img, 42, [14, 22, 30, 38, 46, 50])

    # Dispenser markings (yellow stripes)
    pixels = img.load()
    for y in range(22, 48, 6):
        for x in range(14, 18):
            pixels[x, y] = GUIDANCE_KIT['yellow']
            pixels[x, y+1] = GUIDANCE_KIT['yellow']
        for x in range(46, 50):
            pixels[x, y] = GUIDANCE_KIT['yellow']
            pixels[x, y+1] = GUIDANCE_KIT['yellow']

    # Tail section (51-57)
    draw_cylinder_shading(img, 12, 52, 51, 57, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [51, 57])

    # Tail fins (58-64)
    draw_tail_fins(img, 58)

    return img


def create_gbu72():
    """Create GBU-72 Advanced 5K Penetrator texture."""
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))

    # Very sharp penetrator nose (0-16)
    draw_nose_cone(img, 16, 'sharp')

    # Reinforcement rings
    pixels = img.load()
    for x in range(10, 54):
        pixels[x, 16] = BODY_GRAYS['dark']
        pixels[x, 17] = BODY_GRAYS['shadow2']

    # Thick forward body (18-26)
    draw_cylinder_shading(img, 10, 54, 18, 26, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [18, 26])
    draw_rivets(img, 22, [12, 18, 24, 30, 36, 42, 48, 52])

    # Guidance section (27-36)
    draw_guidance_section(img, 27, 36, 'standard')

    # Heavy main body (37-52)
    draw_cylinder_shading(img, 10, 54, 37, 52, BODY_GRAYS['shadow'])
    draw_panel_lines(img, [37, 42, 47, 52])

    # Heavy riveting
    for y in [39, 44, 49]:
        draw_rivets(img, y, [12, 18, 24, 30, 36, 42, 48, 52])

    # Warning markings
    draw_warning_stripe(img, 46, 49)

    # Tail section (53-58)
    draw_cylinder_shading(img, 10, 54, 53, 58, BODY_GRAYS['shadow2'])
    draw_panel_lines(img, [53, 58])

    # Tail fins (59-64)
    draw_tail_fins(img, 59)

    return img


def main():
    """Generate all bomb textures."""
    output_dir = "F:/Git/Realistic-CAS-Mod/src/main/resources/assets/realistic-cas/textures/entity/bomb"

    bombs = {
        # Paveway II family
        'gbu_2': create_gbu2(),
        'gbu_5': create_gbu5(),
        'gbu_10': create_gbu10(),
        'gbu_12': create_gbu12(),
        'gbu_16': create_gbu16(),

        # Paveway III
        'gbu_24': create_gbu24(),

        # JDAM family
        'gbu_29': create_gbu29(),
        'gbu_30': create_gbu30(),
        'gbu_31': create_gbu31(),
        'gbu_32': create_gbu32(),

        # Small Diameter Bombs
        'gbu_39': create_gbu39(),
        'gbu_53': create_gbu53(),

        # Dual Mode
        'gbu_48': create_gbu48(),
        'gbu_49': create_gbu49(),

        # Penetrators
        'gbu_57': create_gbu57(),
        'gbu_72': create_gbu72(),

        # Cluster/Special
        'gbu_62': create_gbu62(),
        'gbu_64': create_gbu64(),
    }

    for name, img in bombs.items():
        filepath = os.path.join(output_dir, f"{name}.png")
        img.save(filepath)
        print(f"Created: {filepath}")

    print("\nAll bomb textures generated successfully!")
    print("Resolution: 64x64 pixels")
    print("Style: Professional military ordnance pixel art")
    print(f"Total textures: {len(bombs)}")

if __name__ == "__main__":
    main()
