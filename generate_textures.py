"""Generate realistic flooring texture images for Floors By Ferg."""
import random
import math
from PIL import Image, ImageDraw, ImageFilter

random.seed(42)

W, H = 1400, 900


def add_noise(img, intensity=15):
    """Add subtle grain to make textures feel real (luminance only)."""
    pixels = img.load()
    for x in range(0, img.width, 2):
        for y in range(0, img.height, 2):
            r, g, b = pixels[x, y][:3]
            n = random.randint(-intensity, intensity)
            pixels[x, y] = (
                max(0, min(255, r + n)),
                max(0, min(255, g + n)),
                max(0, min(255, b + n)),
            )
    return img


def wood_grain_lines(draw, x0, y0, x1, y1, base_color, dark_color):
    """Draw wood grain lines within a plank."""
    h = y1 - y0
    w = x1 - x0
    if h < 8 or w < 20:
        return
    # Long grain lines
    for _ in range(random.randint(6, 11)):
        gy = random.randint(y0 + 2, y1 - 2)
        # Wavy line
        prev_x = x0
        prev_y = gy
        for i in range(1, w, 4):
            wave = math.sin(i * 0.04 + random.random()) * 1.2
            curr_x = x0 + i
            curr_y = gy + wave + random.uniform(-0.4, 0.4)
            shade = random.randint(8, 22)
            line_color = (
                max(0, base_color[0] - shade),
                max(0, base_color[1] - shade),
                max(0, base_color[2] - shade),
            )
            draw.line([(prev_x, prev_y), (curr_x, curr_y)], fill=line_color, width=1)
            prev_x, prev_y = curr_x, curr_y

    # Knots rarely
    if random.random() < 0.08:
        kx = random.randint(x0 + 20, x1 - 20)
        ky = random.randint(y0 + 5, y1 - 5)
        kr = random.randint(2, 4)
        knot_color = (
            max(0, base_color[0] - 35),
            max(0, base_color[1] - 28),
            max(0, base_color[2] - 22),
        )
        draw.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], fill=knot_color)


def make_wood_floor(filename, palette, plank_w_range=(180, 280), plank_h_range=(70, 95)):
    """Generate a realistic wood plank floor texture."""
    img = Image.new("RGB", (W, H), palette[0])
    draw = ImageDraw.Draw(img)

    y = 0
    row_idx = 0
    while y < H:
        ph = random.randint(*plank_h_range)
        # Stagger every other row
        offset = (row_idx % 3) * 80
        x = -offset
        while x < W:
            pw = random.randint(*plank_w_range)
            x1 = min(x + pw, W)
            y1 = min(y + ph, H)
            # Pick a base color from palette
            base = random.choice(palette)
            # Single-channel luminance shift only, no chromatic drift
            shift = random.randint(-7, 7)
            base = (
                max(0, min(255, base[0] + shift)),
                max(0, min(255, base[1] + shift)),
                max(0, min(255, base[2] + shift)),
            )
            draw.rectangle([x, y, x1, y1], fill=base)
            # Skip grain if plank is too small (clipped at edge)
            if y1 - y < 10 or x1 - x < 30:
                x += pw
                continue
            # Grain
            dark = (max(0, base[0] - 60), max(0, base[1] - 50), max(0, base[2] - 40))
            wood_grain_lines(draw, x, y, x1, y1, base, dark)
            # Plank seam (darker line at bottom and right)
            seam_color = (
                max(0, base[0] - 80),
                max(0, base[1] - 65),
                max(0, base[2] - 50),
            )
            draw.line([(x, y1 - 1), (x1, y1 - 1)], fill=seam_color, width=1)
            draw.line([(x1 - 1, y), (x1 - 1, y1)], fill=seam_color, width=1)
            x += pw
        y += ph
        row_idx += 1

    img = img.filter(ImageFilter.SMOOTH)
    img.save(filename, quality=88, optimize=True)
    print(f"Generated {filename}")


def make_carpet(filename, color_base):
    """Generate a textured carpet."""
    img = Image.new("RGB", (W, H), color_base)
    pixels = img.load()
    # Fiber texture: small luminance variations
    for y in range(H):
        for x in range(W):
            n = random.randint(-18, 18)
            pixels[x, y] = (
                max(0, min(255, color_base[0] + n)),
                max(0, min(255, color_base[1] + n)),
                max(0, min(255, color_base[2] + n)),
            )
    # Add directional fiber strokes
    draw = ImageDraw.Draw(img)
    for _ in range(8000):
        x = random.randint(0, W)
        y = random.randint(0, H)
        length = random.randint(3, 8)
        angle = random.uniform(-0.3, 0.3) + math.pi / 2  # mostly vertical
        x2 = x + length * math.cos(angle)
        y2 = y + length * math.sin(angle)
        shade = random.randint(-25, 15)
        c = (
            max(0, min(255, color_base[0] + shade)),
            max(0, min(255, color_base[1] + shade)),
            max(0, min(255, color_base[2] + shade)),
        )
        draw.line([(x, y), (x2, y2)], fill=c, width=1)
    img = img.filter(ImageFilter.GaussianBlur(radius=0.8))
    img.save(filename, quality=85, optimize=True)
    print(f"Generated {filename}")


def make_linoleum(filename, base_color, vein_color):
    """Generate a clean stone-like linoleum/sheet vinyl."""
    img = Image.new("RGB", (W, H), base_color)
    pixels = img.load()
    # Soft cloudy variation across surface
    for y in range(H):
        for x in range(W):
            # Low-frequency noise via sine waves
            wave = (
                math.sin(x * 0.008 + y * 0.005) * 8
                + math.sin(x * 0.015 - y * 0.012) * 5
                + random.uniform(-6, 6)
            )
            shade = int(wave)
            pixels[x, y] = (
                max(0, min(255, base_color[0] + shade)),
                max(0, min(255, base_color[1] + shade)),
                max(0, min(255, base_color[2] + shade - 1)),
            )
    # Soft veining
    draw = ImageDraw.Draw(img)
    for _ in range(8):
        x = random.randint(0, W)
        y = random.randint(0, H)
        prev = (x, y)
        steps = random.randint(80, 160)
        for i in range(steps):
            x += random.randint(-12, 12)
            y += random.randint(-3, 3)  # mostly horizontal flow
            shade = random.randint(-6, 6)
            c = (
                max(0, min(255, vein_color[0] + shade)),
                max(0, min(255, vein_color[1] + shade)),
                max(0, min(255, vein_color[2] + shade)),
            )
            draw.line([prev, (x, y)], fill=c, width=1)
            prev = (x, y)
    img = img.filter(ImageFilter.GaussianBlur(radius=1.2))
    img.save(filename, quality=85, optimize=True)
    print(f"Generated {filename}")


# Generate the textures
OUT = "/home/claude/floors-by-ferg/images"

# Hero — rich warm oak (single cohesive tone)
make_wood_floor(
    f"{OUT}/hero-floor.jpg",
    palette=[(155, 110, 73), (162, 116, 78), (148, 104, 68)],
    plank_w_range=(260, 380),
    plank_h_range=(95, 120),
)

# Hardwood — classic medium oak
make_wood_floor(
    f"{OUT}/hardwood.jpg",
    palette=[(160, 115, 75), (155, 110, 72), (165, 120, 80)],
    plank_w_range=(220, 300),
    plank_h_range=(80, 100),
)

# Engineered — sophisticated cool walnut
make_wood_floor(
    f"{OUT}/engineered.jpg",
    palette=[(95, 70, 55), (102, 76, 60), (88, 65, 50)],
    plank_w_range=(240, 340),
    plank_h_range=(85, 105),
)

# Laminate — warm honey wood
make_wood_floor(
    f"{OUT}/laminate.jpg",
    palette=[(195, 148, 95), (188, 142, 90), (200, 152, 100)],
    plank_w_range=(220, 310),
    plank_h_range=(80, 100),
)

# Vinyl plank — gray modern
make_wood_floor(
    f"{OUT}/vinyl.jpg",
    palette=[(140, 130, 122), (135, 125, 117), (148, 138, 130)],
    plank_w_range=(240, 340),
    plank_h_range=(85, 105),
)

# Install/craftsman shot — darker espresso
make_wood_floor(
    f"{OUT}/install-craftsman.jpg",
    palette=[(120, 82, 55), (115, 78, 52), (125, 86, 58)],
    plank_w_range=(220, 320),
    plank_h_range=(85, 110),
)

# Carpet — warm beige
make_carpet(f"{OUT}/carpet.jpg", color_base=(175, 158, 138))

# Linoleum — soft cream with subtle veining
make_linoleum(
    f"{OUT}/linoleum.jpg",
    base_color=(228, 218, 198),
    vein_color=(195, 182, 158),
)

print("\nAll textures generated.")
