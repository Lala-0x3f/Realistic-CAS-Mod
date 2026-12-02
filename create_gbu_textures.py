#!/usr/bin/env python3
"""
GBU Bomb Texture Generator
Creates 32x32 pixel art textures for Realistic CAS Mod
"""

from PIL import Image, ImageDraw

# Color Palette
COLORS = {
    'body_gray_1': (0x80, 0x80, 0x80),  # Lightest
    'body_gray_2': (0x70, 0x70, 0x70),
    'body_gray_3': (0x60, 0x60, 0x60),
    'body_gray_4': (0x50, 0x50, 0x50),  # Darkest body
    'nose_dark_1': (0x40, 0x40, 0x40),  # Darkest
    'nose_dark_2': (0x50, 0x50, 0x50),
    'nose_dark_3': (0x60, 0x60, 0x60),
    'yellow_1': (0xFF, 0xC8, 0x00),     # Base yellow
    'yellow_2': (0xFF, 0xD7, 0x00),     # Bright yellow
    'yellow_3': (0xFF, 0xEB, 0x3B),     # Lightest yellow
    'fin_silver_1': (0xA0, 0xA0, 0xA0), # Darkest silver
    'fin_silver_2': (0xB0, 0xB0, 0xB0),
    'fin_silver_3': (0xC0, 0xC0, 0xC0), # Lightest silver
    'black': (0x00, 0x00, 0x00),
    'panel_line': (0x30, 0x30, 0x30),
    'rivet': (0x50, 0x50, 0x50),
    'light_gray': (0x90, 0x90, 0x90),
    'very_dark': (0x40, 0x40, 0x40),
}


def create_base_image():
    """Create a 16x16 transparent image"""
    return Image.new('RGBA', (16, 16), (0, 0, 0, 0))


def set_pixel(img, x, y, color):
    """Set a single pixel with bounds checking"""
    if 0 <= x < 16 and 0 <= y < 16:
        img.putpixel((x, y), color if len(color) == 4 else color + (255,))


def draw_rectangle(img, x1, y1, x2, y2, color):
    """Draw a filled rectangle"""
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            set_pixel(img, x, y, color)


def draw_nose_cone(img, start_y, end_y, base_color, highlight, shadow):
    """Draw a tapered nose cone section"""
    height = end_y - start_y
    for y in range(start_y, end_y):
        # Calculate width based on taper (narrower at top)
        progress = (y - start_y) / height if height > 0 else 0
        half_width = int(1 + progress * 5)  # Starts narrow, gets wider (scaled for 16x16)

        center_x = 8

        # Draw the cone with shading
        for x in range(center_x - half_width, center_x + half_width + 1):
            if x < center_x - half_width + 1:
                # Left shadow
                set_pixel(img, x, y, shadow)
            elif x > center_x + half_width - 1:
                # Right shadow
                set_pixel(img, x, y, shadow)
            elif x == center_x:
                # Center highlight
                set_pixel(img, x, y, highlight)
            else:
                # Base color
                set_pixel(img, x, y, base_color)


def draw_body_section(img, start_y, end_y, base_color, highlight, shadow, panel_color):
    """Draw the main cylindrical body with panel lines"""
    for y in range(start_y, end_y):
        # Cylindrical shading from left to right
        for x in range(1, 15):
            distance_from_center = abs(x - 8)

            if distance_from_center == 0:
                # Center highlight
                set_pixel(img, x, y, highlight)
            elif distance_from_center < 2:
                # Near center
                set_pixel(img, x, y, base_color)
            elif distance_from_center < 5:
                # Mid section
                set_pixel(img, x, y, base_color)
            else:
                # Edges (shadow)
                set_pixel(img, x, y, shadow)

    # Add vertical panel lines
    for panel_x in [4, 8, 12]:
        for y in range(start_y, end_y):
            set_pixel(img, panel_x, y, panel_color)

    # Add rivets along panel lines
    for panel_x in [4, 12]:
        for y in range(start_y, end_y, 2):
            if y < end_y:
                set_pixel(img, panel_x, y, COLORS['rivet'])


def draw_guidance_band(img, start_y, end_y, yellow_base, yellow_bright, black):
    """Draw the yellow guidance kit band"""
    # Base yellow rectangle
    draw_rectangle(img, 2, start_y, 13, end_y, yellow_base)

    # Top highlight
    draw_rectangle(img, 2, start_y, 13, start_y, yellow_bright)

    # Black border
    for x in range(2, 14):
        set_pixel(img, x, start_y, black)
        set_pixel(img, x, end_y, black)
    for y in range(start_y, end_y + 1):
        set_pixel(img, 2, y, black)
        set_pixel(img, 13, y, black)

    # Small detail marks (simulating text/symbols)
    for x in range(5, 11, 2):
        if start_y + 1 < end_y:
            set_pixel(img, x, start_y + 1, black)


def draw_tail_fins(img, start_y, end_y, fin_light, fin_mid, fin_dark):
    """Draw tail fin section with cross pattern"""
    # Base color
    for y in range(start_y, end_y):
        for x in range(2, 14):
            set_pixel(img, x, y, fin_mid)

    # Fin outlines (cross pattern)
    # Vertical fin
    for y in range(start_y, end_y):
        set_pixel(img, 7, y, fin_dark)
        set_pixel(img, 8, y, fin_light)
        set_pixel(img, 9, y, fin_dark)

    # Horizontal fin indication
    mid_y = (start_y + end_y) // 2
    for x in range(3, 13):
        if mid_y < end_y:
            set_pixel(img, x, mid_y, fin_dark)

    # Shadow at bottom
    if end_y - 1 >= start_y:
        for x in range(2, 14):
            set_pixel(img, x, end_y - 1, fin_dark)


def draw_warning_stripe(img, start_y, end_y, yellow, black):
    """Draw diagonal yellow and black warning stripes"""
    for y in range(start_y, end_y):
        for x in range(2, 14):
            # Create diagonal pattern
            diagonal_pos = (x + y * 2) % 4
            if diagonal_pos < 2:
                set_pixel(img, x, y, yellow)
            else:
                set_pixel(img, x, y, black)


def create_gbu_12():
    """GBU-12 Paveway II - 500 lbs laser-guided"""
    img = create_base_image()

    # Nose cone (0-4)
    draw_nose_cone(img, 0, 4, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])

    # Guidance band (4-6)
    draw_guidance_band(img, 4, 6, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])

    # Main body (6-12)
    draw_body_section(img, 6, 12, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])

    # Warning stripe (9-11)
    draw_warning_stripe(img, 9, 11, COLORS['yellow_1'], COLORS['black'])

    # Tail fins (12-16)
    draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])

    return img


def create_gbu_31():
    """GBU-31 JDAM - 2000 lbs GPS-guided"""
    img = create_base_image()

    # Nose cone (0-3)
    draw_nose_cone(img, 0, 3, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])

    # Main body (3-10) - lighter gray
    draw_body_section(img, 3, 10, COLORS['body_gray_1'], COLORS['body_gray_1'], COLORS['body_gray_2'], COLORS['panel_line'])

    # Box-like guidance kit (10-12) - more rectangular
    draw_rectangle(img, 1, 10, 14, 12, COLORS['yellow_1'])
    draw_rectangle(img, 1, 10, 14, 10, COLORS['yellow_2'])
    # Border
    for x in range(1, 15):
        set_pixel(img, x, 10, COLORS['black'])
        set_pixel(img, x, 12, COLORS['black'])
    for y in range(10, 13):
        set_pixel(img, 1, y, COLORS['black'])
        set_pixel(img, 14, y, COLORS['black'])

    # Detail marks
    for x in range(4, 12, 2):
        set_pixel(img, x, 11, COLORS['black'])

    # Tail fins (12-16)
    draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])

    return img


def create_gbu_39():
    """GBU-39 SDB - 250 lbs small diameter bomb"""
    img = create_base_image()

    # Compact design - darker overall

    # Short nose cone (0-3)
    draw_nose_cone(img, 0, 3, COLORS['nose_dark_1'], COLORS['nose_dark_2'], COLORS['very_dark'])

    # Main body (3-11) - darker gray, compact
    draw_body_section(img, 3, 11, COLORS['body_gray_3'], COLORS['body_gray_2'], COLORS['body_gray_4'], COLORS['panel_line'])

    # Minimal guidance band (5-7)
    draw_rectangle(img, 3, 5, 12, 7, COLORS['yellow_1'])
    draw_rectangle(img, 3, 5, 12, 5, COLORS['yellow_2'])
    # Border
    for x in range(3, 13):
        set_pixel(img, x, 5, COLORS['black'])
        set_pixel(img, x, 7, COLORS['black'])

    # Compact tail fins (11-16)
    draw_tail_fins(img, 11, 16, COLORS['fin_silver_2'], COLORS['fin_silver_1'], COLORS['very_dark'])

    return img


def create_gbu_57():
    """GBU-57 MOP - 30000 lbs massive ordnance penetrator"""
    img = create_base_image()

    # Very dark, heavy-duty appearance

    # Reinforced nose cone (0-5) - longer, heavier
    draw_nose_cone(img, 0, 5, COLORS['very_dark'], COLORS['nose_dark_2'], COLORS['nose_dark_1'])

    # Massive body (5-13) - very dark base
    draw_body_section(img, 5, 13, COLORS['body_gray_4'], COLORS['body_gray_3'], COLORS['very_dark'], COLORS['panel_line'])

    # Heavy-duty guidance section (7-9)
    draw_rectangle(img, 1, 7, 14, 9, COLORS['yellow_1'])
    draw_rectangle(img, 1, 7, 14, 7, COLORS['yellow_2'])
    # Thick border
    for x in range(1, 15):
        set_pixel(img, x, 7, COLORS['black'])
        set_pixel(img, x, 9, COLORS['black'])
    for y in range(7, 10):
        set_pixel(img, 1, y, COLORS['black'])
        set_pixel(img, 14, y, COLORS['black'])

    # Warning stripes (10-12)
    draw_warning_stripe(img, 10, 12, COLORS['yellow_1'], COLORS['black'])

    # Heavy tail section (13-16)
    draw_tail_fins(img, 13, 16, COLORS['fin_silver_2'], COLORS['fin_silver_1'], COLORS['very_dark'])

    return img


def create_paveway_ii(size='medium'):
    """Create Paveway II family bombs (GBU-2, GBU-5, GBU-10, GBU-16)"""
    img = create_base_image()

    if size == 'small':  # GBU-2 (Mk82)
        draw_nose_cone(img, 0, 3, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_guidance_band(img, 3, 5, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])
        draw_body_section(img, 5, 11, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])
        draw_tail_fins(img, 11, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])
    elif size == 'large':  # GBU-10 (Mk84)
        draw_nose_cone(img, 0, 5, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_guidance_band(img, 5, 7, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])
        draw_body_section(img, 7, 12, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])
        draw_warning_stripe(img, 10, 11, COLORS['yellow_1'], COLORS['black'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])
    elif size == 'xlarge':  # GBU-5 (Mk84 variant)
        draw_nose_cone(img, 0, 5, COLORS['nose_dark_1'], COLORS['nose_dark_2'], COLORS['very_dark'])
        draw_guidance_band(img, 5, 7, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])
        draw_body_section(img, 7, 12, COLORS['body_gray_3'], COLORS['body_gray_2'], COLORS['body_gray_4'], COLORS['panel_line'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])
    else:  # medium - GBU-16 (Mk83)
        draw_nose_cone(img, 0, 4, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_guidance_band(img, 4, 6, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])
        draw_body_section(img, 6, 12, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])

    return img


def create_gbu_24():
    """GBU-24 Paveway III - larger with pop-out airfoils"""
    img = create_base_image()

    # Longer nose cone
    draw_nose_cone(img, 0, 5, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])

    # Guidance band with airfoil indication
    draw_guidance_band(img, 5, 8, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])

    # Main body - larger
    draw_body_section(img, 8, 12, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])

    # Airfoil marks (small wings)
    set_pixel(img, 1, 6, COLORS['fin_silver_3'])
    set_pixel(img, 14, 6, COLORS['fin_silver_3'])

    # Tail fins
    draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])

    return img


def create_jdam_family(size='medium'):
    """Create JDAM family (GBU-29, GBU-30, GBU-32)"""
    img = create_base_image()

    if size == 'small':  # GBU-32 (Mk83)
        draw_nose_cone(img, 0, 3, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_body_section(img, 3, 10, COLORS['body_gray_1'], COLORS['light_gray'], COLORS['body_gray_2'], COLORS['panel_line'])
        draw_rectangle(img, 2, 10, 13, 12, COLORS['yellow_1'])
        for x in range(2, 14):
            set_pixel(img, x, 10, COLORS['black'])
            set_pixel(img, x, 12, COLORS['black'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])
    elif size == 'large':  # GBU-29 (Mk84)
        draw_nose_cone(img, 0, 4, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_body_section(img, 4, 10, COLORS['body_gray_1'], COLORS['light_gray'], COLORS['body_gray_2'], COLORS['panel_line'])
        draw_rectangle(img, 1, 10, 14, 12, COLORS['yellow_1'])
        for x in range(1, 15):
            set_pixel(img, x, 10, COLORS['black'])
            set_pixel(img, x, 12, COLORS['black'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])
    else:  # medium - GBU-30 (Mk82)
        draw_nose_cone(img, 0, 3, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_body_section(img, 3, 10, COLORS['body_gray_1'], COLORS['light_gray'], COLORS['body_gray_2'], COLORS['panel_line'])
        draw_rectangle(img, 2, 10, 13, 12, COLORS['yellow_1'])
        for x in range(2, 14):
            set_pixel(img, x, 10, COLORS['black'])
            set_pixel(img, x, 12, COLORS['black'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])

    return img


def create_dual_mode(variant='48'):
    """Create dual mode bombs (GBU-48, GBU-49) - Paveway + GPS"""
    img = create_base_image()

    if variant == '49':  # GBU-49 (Mk83)
        draw_nose_cone(img, 0, 4, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_guidance_band(img, 4, 7, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])
        # GPS antenna marking
        set_pixel(img, 8, 5, COLORS['black'])
        draw_body_section(img, 7, 12, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])
    else:  # GBU-48 (Mk82)
        draw_nose_cone(img, 0, 4, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_guidance_band(img, 4, 6, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])
        # GPS antenna marking
        set_pixel(img, 8, 5, COLORS['black'])
        draw_body_section(img, 6, 12, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])

    return img


def create_gbu_53():
    """GBU-53 StormBreaker - advanced small diameter bomb"""
    img = create_base_image()

    # Sharp nose cone - compact
    draw_nose_cone(img, 0, 3, COLORS['nose_dark_1'], COLORS['nose_dark_2'], COLORS['very_dark'])

    # Tri-mode seeker section
    draw_rectangle(img, 3, 3, 12, 5, COLORS['very_dark'])

    # Main body - sleek
    draw_body_section(img, 5, 11, COLORS['body_gray_3'], COLORS['body_gray_2'], COLORS['body_gray_4'], COLORS['panel_line'])

    # Minimal guidance band
    draw_rectangle(img, 3, 7, 12, 8, COLORS['yellow_1'])
    for x in range(3, 13):
        set_pixel(img, x, 7, COLORS['black'])
        set_pixel(img, x, 8, COLORS['black'])

    # Compact tail fins
    draw_tail_fins(img, 11, 16, COLORS['fin_silver_2'], COLORS['fin_silver_1'], COLORS['very_dark'])

    return img


def create_gbu_28():
    """GBU-28 Bunker Buster - 4700 lbs penetrator (similar to GBU-57 but smaller)"""
    img = create_base_image()

    # Hardened penetrator nose - sharp and dark
    draw_nose_cone(img, 0, 5, COLORS['very_dark'], COLORS['nose_dark_2'], COLORS['nose_dark_1'])

    # Heavy penetrator body - dark steel appearance
    draw_body_section(img, 5, 12, COLORS['body_gray_4'], COLORS['body_gray_3'], COLORS['very_dark'], COLORS['panel_line'])

    # Minimal guidance section
    draw_rectangle(img, 2, 7, 13, 9, COLORS['yellow_1'])
    draw_rectangle(img, 2, 7, 13, 7, COLORS['yellow_2'])
    for x in range(2, 14):
        set_pixel(img, x, 7, COLORS['black'])
        set_pixel(img, x, 9, COLORS['black'])

    # Warning stripe
    draw_warning_stripe(img, 10, 11, COLORS['yellow_1'], COLORS['black'])

    # Heavy tail section
    draw_tail_fins(img, 12, 16, COLORS['fin_silver_2'], COLORS['fin_silver_1'], COLORS['very_dark'])

    return img


def create_gbu_72():
    """GBU-72 Advanced 5K Penetrator"""
    img = create_base_image()

    # Very sharp penetrator nose
    draw_nose_cone(img, 0, 5, COLORS['very_dark'], COLORS['nose_dark_1'], COLORS['black'])

    # Heavy body
    draw_body_section(img, 5, 12, COLORS['body_gray_4'], COLORS['body_gray_3'], COLORS['very_dark'], COLORS['panel_line'])

    # Minimal guidance section
    draw_rectangle(img, 2, 7, 13, 9, COLORS['yellow_1'])
    for x in range(2, 14):
        set_pixel(img, x, 7, COLORS['black'])
        set_pixel(img, x, 9, COLORS['black'])

    # Warning stripe
    draw_warning_stripe(img, 10, 11, COLORS['yellow_1'], COLORS['black'])

    # Heavy tail
    draw_tail_fins(img, 12, 16, COLORS['fin_silver_1'], COLORS['very_dark'], COLORS['black'])

    return img


def create_cluster_bomb(variant='62'):
    """Create cluster/special bombs (GBU-62, GBU-64)"""
    img = create_base_image()

    if variant == '64':  # GBU-64 Tactical Munition
        draw_nose_cone(img, 0, 3, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_body_section(img, 3, 11, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])
        # Dispenser markings
        for y in range(5, 10, 2):
            set_pixel(img, 4, y, COLORS['yellow_1'])
            set_pixel(img, 11, y, COLORS['yellow_1'])
        draw_tail_fins(img, 11, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])
    else:  # GBU-62 Quick Strike
        draw_nose_cone(img, 0, 4, COLORS['nose_dark_2'], COLORS['nose_dark_3'], COLORS['nose_dark_1'])
        draw_guidance_band(img, 4, 6, COLORS['yellow_1'], COLORS['yellow_2'], COLORS['black'])
        draw_body_section(img, 6, 12, COLORS['body_gray_2'], COLORS['body_gray_1'], COLORS['body_gray_3'], COLORS['panel_line'])
        # Mine markings
        for x in range(4, 12, 2):
            set_pixel(img, x, 8, COLORS['yellow_1'])
        draw_tail_fins(img, 12, 16, COLORS['fin_silver_3'], COLORS['fin_silver_2'], COLORS['fin_silver_1'])

    return img


def main():
    """Generate all GBU textures"""
    base_path = "F:/Git/Realistic-CAS-Mod/src/main/resources/assets/realistic-cas/textures/item"

    textures = {
        # Paveway II family
        'gbu_2.png': create_paveway_ii('small'),
        'gbu_5.png': create_paveway_ii('xlarge'),
        'gbu_10.png': create_paveway_ii('large'),
        'gbu_12.png': create_gbu_12(),
        'gbu_16.png': create_paveway_ii('medium'),

        # Paveway III
        'gbu_24.png': create_gbu_24(),

        # JDAM family
        'gbu_29.png': create_jdam_family('large'),
        'gbu_30.png': create_jdam_family('medium'),
        'gbu_31.png': create_gbu_31(),
        'gbu_32.png': create_jdam_family('small'),

        # Small Diameter Bombs
        'gbu_39.png': create_gbu_39(),
        'gbu_53.png': create_gbu_53(),

        # Dual Mode
        'gbu_48.png': create_dual_mode('48'),
        'gbu_49.png': create_dual_mode('49'),

        # Penetrators
        'gbu_28.png': create_gbu_28(),
        'gbu_57.png': create_gbu_57(),
        'gbu_72.png': create_gbu_72(),

        # Cluster/Special
        'gbu_62.png': create_cluster_bomb('62'),
        'gbu_64.png': create_cluster_bomb('64'),
    }

    for filename, img in textures.items():
        filepath = f"{base_path}/{filename}"
        img.save(filepath, 'PNG')
        print(f"Created: {filepath}")

    print("\nAll GBU textures created successfully!")
    print("16x16 pixel art, no anti-aliasing, Minecraft-style")
    print(f"Total textures: {len(textures)}")


if __name__ == '__main__':
    main()
