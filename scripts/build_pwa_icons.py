"""Build maskable app icons from the cloud, rain and leaf brand mark.

Run with Pillow available: .venv/bin/python scripts/build_pwa_icons.py
The supplied full brand artwork stays untouched in static/brand/.
"""

from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1] / 'static/icons'
ROOT.mkdir(parents=True, exist_ok=True)
SIZE = 1024
PAPER = '#f6f9f5'
TEAL = '#078291'
GREEN = '#144631'
LEAF = '#d9eee2'


def cubic(a, b, c, d, steps=24):
    points = []
    for index in range(steps + 1):
        t = index / steps
        u = 1 - t
        points.append((
            round(u ** 3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t ** 3 * d[0]),
            round(u ** 3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t ** 3 * d[1]),
        ))
    return points


def curve(draw, parts, color, width):
    points = []
    for part in parts:
        points.extend(cubic(*part)[1:] if points else cubic(*part))
    draw.line(points, fill=color, width=width, joint='curve')
    radius = width // 2
    for x, y in (points[0], points[-1]):
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=color)


image = Image.new('RGB', (SIZE, SIZE), PAPER)
draw = ImageDraw.Draw(image)

# Keep the mark inside the central safe area used by masked mobile icons.
cloud = [
    ((260, 540), (195, 540), (165, 500), (171, 443)),
    ((171, 443), (176, 380), (219, 343), (283, 352)),
    ((283, 352), (304, 254), (378, 204), (463, 210)),
    ((463, 210), (553, 215), (619, 278), (630, 363)),
    ((630, 363), (663, 339), (702, 342), (731, 353)),
    ((731, 353), (801, 379), (837, 439), (818, 492)),
    ((818, 492), (806, 528), (773, 549), (726, 550)),
]
curve(draw, cloud, TEAL, 30)
draw.line((260, 550, 726, 550), fill=TEAL, width=30)
draw.ellipse((252, 415, 320, 483), outline=TEAL, width=23)
curve(draw, [((388, 316), (430, 278), (489, 290), (520, 334))], TEAL, 22)

for x, end in ((340, 630), (432, 654), (524, 625), (615, 650)):
    draw.line((x, 575, x, end), fill=TEAL, width=24)
    draw.ellipse((x - 12, 563, x + 12, 587), fill=TEAL)
    draw.ellipse((x - 12, end - 12, x + 12, end + 12), fill=TEAL)

# Two opposing leaves echo the supplied artwork at small icon sizes.
left_top = cubic((505, 824), (475, 722), (380, 681), (260, 690))
left_bottom = cubic((260, 690), (283, 787), (375, 842), (505, 824))
draw.polygon(left_top + left_bottom, fill=LEAF)
draw.line(left_top + left_bottom + [left_top[0]], fill=GREEN, width=25, joint='curve')
right_top = cubic((505, 824), (520, 728), (620, 683), (755, 676))
right_bottom = cubic((755, 676), (729, 780), (631, 844), (505, 824))
draw.polygon(right_top + right_bottom, fill=LEAF)
draw.line(right_top + right_bottom + [right_top[0]], fill=GREEN, width=25, joint='curve')
curve(draw, [((505, 824), (447, 745), (379, 723), (311, 716))], GREEN, 19)
curve(draw, [((505, 824), (567, 745), (634, 714), (709, 701))], GREEN, 19)

for pixels, filename in ((192, 'icon-192.png'),
                         (512, 'icon-512.png'),
                         (180, 'apple-touch-icon.png')):
    image.resize((pixels, pixels), Image.Resampling.LANCZOS).save(
        ROOT / filename, optimize=True)
