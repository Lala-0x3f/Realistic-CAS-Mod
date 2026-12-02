#!/usr/bin/env python3
"""
Create 16x16 pixel art textures for tactical equipment items.
Pure pixel art style with no anti-aliasing.
"""

from PIL import Image, ImageDraw
import os

# Color definitions
COLORS = {
    # Laser Designators
    'lldr_red': [(0xC8, 0x1E, 0x1E), (0xA0, 0x18, 0x18), (0x78, 0x12, 0x12)],
    'lldr_2h_red': [(0xA0, 0x18, 0x18), (0x78, 0x12, 0x12), (0x50, 0x0C, 0x0C)],
    'gltd_ii_orange': [(0xE6, 0x5C, 0x00), (0xC8, 0x4E, 0x00), (0xA0, 0x40, 0x00)],
    'gltd_iii_orange': [(0xFF, 0xA5, 0x00), (0xE6, 0x95, 0x00), (0xCC, 0x85, 0x00)],
    'jtac_yellow': [(0xFF, 0xB7, 0x00), (0xE6, 0xA5, 0x00), (0xCC, 0x93, 0x00)],

    # Common elements
    'lens_blue': [(0x32, 0x32, 0xFF), (0x64, 0x64, 0xFF)],
    'body_dark': [(0x30, 0x30, 0x30), (0x50, 0x50, 0x50)],

    # GPS Designator
    'gps_body': [(0x2A, 0x2A, 0x2A), (0x3A, 0x3A, 0x3A), (0x4A, 0x4A, 0x4A)],
    'lcd_blue': [(0x00, 0x96, 0xFF), (0x00, 0xBF, 0xFF), (0x87, 0xCE, 0xEB)],
    'lcd_grid': (0x00, 0x64, 0xC8),
    'buttons': [(0x60, 0x60, 0x60), (0x80, 0x80, 0x80)],

    # Radio
    'olive': [(0x3C, 0x50, 0x28), (0x4A, 0x5F, 0x32), (0x5A, 0x6F, 0x42)],
    'antenna': [(0x90, 0x90, 0x90), (0xA0, 0xA0, 0xA0), (0xB0, 0xB0, 0xB0)],
    'speaker_dark': (0x1E, 0x28, 0x14),
    'led_green': [(0x64, 0xFF, 0x64), (0x32, 0xC8, 0x32)],
    'brass': [(0xC8, 0xA0, 0x60), (0xB0, 0x90, 0x50)],
}

def create_laser_designator(colors, name, has_tripod=False):
    """Create a laser designator texture."""
    img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    pixels = img.load()

    base, mid, dark = colors
    lens_bright, lens_dim = COLORS['lens_blue']

    # Lens assembly (top, rows 2-6)
    # Lens center at (8, 4)
    for y in range(2, 7):
        for x in range(5, 12):
            dist_sq = (x - 8) ** 2 + (y - 4) ** 2
            if dist_sq <= 4:  # Lens circle
                if x >= 8 and y <= 4:
                    pixels[x, y] = lens_bright + (255,)  # Highlight
                else:
                    pixels[x, y] = lens_dim + (255,)
            elif dist_sq <= 9:  # Lens border
                pixels[x, y] = COLORS['body_dark'][0] + (255,)

    # Main body (rows 7-12)
    for y in range(7, 13):
        for x in range(4, 12):
            if x == 4 or x == 11:
                pixels[x, y] = dark + (255,)  # Side shadows
            elif x == 5:
                pixels[x, y] = mid + (255,)  # Edge highlight
            else:
                pixels[x, y] = base + (255,)

    # Panel line
    for x in range(5, 11):
        pixels[x, 9] = dark + (255,)

    # Grip/mount (rows 13-15)
    for y in range(13, 16):
        for x in range(5, 11):
            pixels[x, y] = dark + (255,)
            # Horizontal grip lines
            if y == 14 and x % 2 == 0:
                pixels[x, y] = mid + (255,)

    # Tripod mount indicator
    if has_tripod:
        pixels[7, 15] = mid + (255,)
        pixels[8, 15] = mid + (255,)

    return img

def create_gps_designator():
    """Create the coordinate designator (GPS) texture."""
    img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    pixels = img.load()

    body_dark, body_mid, body_light = COLORS['gps_body']
    lcd_base, lcd_mid, lcd_bright = COLORS['lcd_blue']

    # Antenna stub (rows 1-2)
    for y in range(1, 3):
        for x in range(7, 9):
            pixels[x, y] = COLORS['antenna'][1] + (255,)

    # LCD screen (rows 3-10)
    for y in range(3, 11):
        for x in range(4, 12):
            if y == 3 or y == 10 or x == 4 or x == 11:
                pixels[x, y] = body_dark + (255,)  # Border
            else:
                pixels[x, y] = lcd_base + (255,)

    # LCD grid pattern
    for x in range(5, 11):
        pixels[x, 6] = COLORS['lcd_grid'] + (255,)  # Horizontal line
    for y in range(4, 10):
        pixels[8, y] = COLORS['lcd_grid'] + (255,)  # Vertical line

    # LCD highlights
    pixels[5, 4] = lcd_bright + (255,)
    pixels[6, 4] = lcd_mid + (255,)

    # Body section (rows 11-13)
    for y in range(11, 14):
        for x in range(4, 12):
            if x == 4 or x == 11:
                pixels[x, y] = body_dark + (255,)
            elif x == 5:
                pixels[x, y] = body_light + (255,)
            else:
                pixels[x, y] = body_mid + (255,)

    # Buttons (rows 14-15)
    # Left button
    for y in range(14, 16):
        for x in range(5, 7):
            pixels[x, y] = COLORS['buttons'][0] + (255,)
    # Right button
    for y in range(14, 16):
        for x in range(9, 11):
            pixels[x, y] = COLORS['buttons'][0] + (255,)

    # Button highlights
    pixels[5, 14] = COLORS['buttons'][1] + (255,)
    pixels[9, 14] = COLORS['buttons'][1] + (255,)

    return img

def create_radio():
    """Create the radio texture."""
    img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    pixels = img.load()

    olive_base, olive_mid, olive_light = COLORS['olive']
    antenna_dark, antenna_mid, antenna_light = COLORS['antenna']

    # Antenna (rows 0-3)
    for y in range(0, 4):
        pixels[8, y] = antenna_mid + (255,)
        if y < 3:
            pixels[9, y] = antenna_light + (255,)  # Highlight

    # Speaker grille (rows 4-7)
    for y in range(4, 8):
        for x in range(5, 11):
            pixels[x, y] = olive_base + (255,)

    # Speaker holes (horizontal lines)
    for x in range(6, 10):
        pixels[x, 5] = COLORS['speaker_dark'] + (255,)
        pixels[x, 6] = COLORS['speaker_dark'] + (255,)

    # Display section (rows 8-11)
    for y in range(8, 12):
        for x in range(5, 11):
            pixels[x, y] = olive_mid + (255,)

    # LED display (centered, 4x2 pixels)
    led_bright, led_dim = COLORS['led_green']
    for y in range(9, 11):
        for x in range(6, 10):
            if x == 6 or y == 9:
                pixels[x, y] = led_bright + (255,)
            else:
                pixels[x, y] = led_dim + (255,)

    # Black border around display
    for x in range(5, 11):
        pixels[x, 8] = (0, 0, 0, 255)
        pixels[x, 11] = (0, 0, 0, 255)
    for y in range(8, 12):
        pixels[5, y] = (0, 0, 0, 255)
        pixels[10, y] = (0, 0, 0, 255)

    # Body details (rows 12-15)
    for y in range(12, 16):
        for x in range(4, 12):
            pixels[x, y] = olive_light + (255,)

    # Control dial (circular, brass, centered at x=7, y=13)
    brass_bright, brass_dark = COLORS['brass']
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            if dx*dx + dy*dy <= 2:
                x, y = 7 + dx, 13 + dy
                if dx >= 0 and dy <= 0:
                    pixels[x, y] = brass_bright + (255,)
                else:
                    pixels[x, y] = brass_dark + (255,)

    # Side button
    pixels[10, 13] = (0x50, 0x50, 0x50, 255)
    pixels[10, 14] = (0x60, 0x60, 0x60, 255)

    return img

def main():
    """Generate all tactical equipment textures."""
    output_dir = "F:/Git/Realistic-CAS-Mod/src/main/resources/assets/realistic-cas/textures/item"
    os.makedirs(output_dir, exist_ok=True)

    textures = {
        'lldr.png': lambda: create_laser_designator(COLORS['lldr_red'], 'LLDR'),
        'lldr_2h.png': lambda: create_laser_designator(COLORS['lldr_2h_red'], 'LLDR 2H'),
        'gltd_ii.png': lambda: create_laser_designator(COLORS['gltd_ii_orange'], 'GLTD II', has_tripod=True),
        'gltd_iii.png': lambda: create_laser_designator(COLORS['gltd_iii_orange'], 'GLTD III', has_tripod=True),
        'jtac_ltd.png': lambda: create_laser_designator(COLORS['jtac_yellow'], 'JTAC LTD'),
        'coordinate_designator.png': create_gps_designator,
        'radio.png': create_radio,
    }

    for filename, create_func in textures.items():
        output_path = os.path.join(output_dir, filename)
        img = create_func()
        img.save(output_path)
        print(f"[OK] Created: {filename}")

    print(f"\n[OK] All 7 tactical equipment textures created in:")
    print(f"  {output_dir}")

if __name__ == '__main__':
    main()
