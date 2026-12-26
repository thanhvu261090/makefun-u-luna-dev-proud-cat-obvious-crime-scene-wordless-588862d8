#!/usr/bin/env python3
"""Wordless picture: a very proud cat beside a very obvious crime scene.

Pure standard-library procedural illustration. Writes entry.png (1024x1024)
into $MAKEFUN_OUTPUT_DIR (default /output). Deterministic, no text in image:
the tilted halo says innocent, the muddy paw prints say otherwise.
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def blend(x, y, color, alpha=1.0):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if alpha >= 1.0:
            px[i], px[i + 1], px[i + 2] = color
        else:
            px[i] = int(px[i] * (1 - alpha) + color[0] * alpha)
            px[i + 1] = int(px[i + 1] * (1 - alpha) + color[1] * alpha)
            px[i + 2] = int(px[i + 2] * (1 - alpha) + color[2] * alpha)


def rect(x0, y0, x1, y1, color, alpha=1.0):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            blend(x, y, color, alpha)


def ellipse(cx, cy, rx, ry, color, alpha=1.0, rot=0.0):
    r = int(math.hypot(rx, ry)) + 2
    c, s = math.cos(rot), math.sin(rot)
    for y in range(max(0, cy - r), min(H, cy + r + 1)):
        for x in range(max(0, cx - r), min(W, cx + r + 1)):
            dx, dy = x - cx, y - cy
            u = dx * c + dy * s
            v = -dx * s + dy * c
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                blend(x, y, color, alpha)


def circle(cx, cy, r, color, alpha=1.0):
    ellipse(cx, cy, r, r, color, alpha)


def poly(points, color, alpha=1.0):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        nodes = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(max(0, int(nodes[i])), min(W, int(nodes[i + 1]) + 1)):
                blend(x, y, color, alpha)


def line(x1, y1, x2, y2, width, color, alpha=1.0):
    steps = max(2, int(math.hypot(x2 - x1, y2 - y1) * 2))
    r = width / 2.0
    for i in range(steps + 1):
        t = i / steps
        circle(int(x1 + (x2 - x1) * t), int(y1 + (y2 - y1) * t), max(1, int(r)), color, alpha)


def arc(cx, cy, rx, ry, a0, a1, width, color, alpha=1.0):
    steps = 220
    prev = None
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        p = (int(cx + rx * math.cos(a)), int(cy + ry * math.sin(a)))
        if prev:
            line(prev[0], prev[1], p[0], p[1], width, color, alpha)
        prev = p


def curve(points, width, color, alpha=1.0):
    for a, b in zip(points, points[1:]):
        line(a[0], a[1], b[0], b[1], width, color, alpha)


# palette
WALL_T = (250, 233, 197)
WALL_B = (243, 211, 160)
FLOOR = (176, 113, 66)
FLOOR_D = (150, 92, 50)
CREAM = (255, 243, 214)
RUG = (196, 74, 62)
RUG_IN = (232, 164, 110)
ORANGE = (232, 138, 46)
ORANGE_L = (246, 168, 80)
ORANGE_D = (196, 102, 28)
STRIPE = (178, 86, 24)
PINK = (240, 140, 150)
DARK = (62, 38, 28)
SOIL = (84, 55, 36)
SOIL_D = (60, 38, 24)
TERRA = (190, 92, 58)
TERRA_D = (158, 68, 42)
GREEN = (74, 150, 74)
GREEN_D = (48, 116, 58)
GREEN_L = (112, 184, 96)


def background():
    for y in range(H):
        if y < 724:
            t = y / 724
            c = tuple(int(WALL_T[i] + (WALL_B[i] - WALL_T[i]) * t) for i in range(3))
        else:
            c = FLOOR
        rect(0, y, W, y + 1, c)
    # skirting board
    rect(0, 700, W, 724, (255, 248, 228))
    rect(0, 720, W, 724, (214, 182, 140))
    # floor planks
    for y in (792, 864, 936):
        rect(0, y, W, y + 5, FLOOR_D, 0.55)
    for x, y in ((180, 724), (620, 792), (330, 864), (820, 864), (120, 936), (560, 936)):
        rect(x, y, x + 5, y + 68, FLOOR_D, 0.45)
    # warm sun patch on the wall/floor
    poly([(700, 0), (1024, 0), (1024, 560), (820, 724), (640, 724)], (255, 246, 200), 0.28)
    # crooked picture frame (a second, smaller crime)
    poly([(58, 84), (238, 62), (256, 232), (76, 254)], (128, 84, 48))
    poly([(76, 100), (224, 80), (238, 216), (92, 236)], (196, 226, 232))
    circle(192, 128, 26, (250, 204, 92))
    poly([(92, 236), (148, 164), (196, 208), (238, 176), (238, 216)], (110, 168, 110))
    # rug
    ellipse(512, 872, 452, 118, RUG)
    ellipse(512, 872, 410, 100, RUG_IN)
    ellipse(512, 872, 356, 82, (244, 214, 164))
    for i in range(28):
        a = i / 28 * 2 * math.pi
        x = int(512 + 382 * math.cos(a))
        y = int(872 + 90 * math.sin(a))
        circle(x, y, 7, RUG, 0.8)


def leaf(cx, cy, length, rot, color):
    ellipse(cx, cy, length, length // 3, color, rot=rot)
    x2 = int(cx + length * math.cos(rot))
    y2 = int(cy + length * math.sin(rot))
    x1 = int(cx - length * math.cos(rot))
    y1 = int(cy - length * math.sin(rot))
    line(x1, y1, x2, y2, 4, GREEN_D, 0.7)


def crime_scene():
    # soft shadow under the mess
    ellipse(790, 872, 240, 46, (90, 50, 30), 0.30)
    # spilled soil: big dark splat pouring out of the pot mouth toward viewer
    ellipse(700, 858, 190, 48, SOIL)
    ellipse(580, 884, 110, 34, SOIL)
    ellipse(820, 890, 140, 34, SOIL_D, 0.9)
    for x, y, r in ((500, 862, 18), (620, 838, 15), (730, 834, 17), (850, 858, 14),
                    (556, 902, 13), (920, 896, 16), (680, 908, 14), (790, 914, 12)):
        circle(x, y, r, SOIL_D)
    for x, y in ((580, 862), (690, 874), (776, 856), (640, 892), (842, 884)):
        circle(x, y, 6, (140, 102, 66))
    for x, y in ((560, 878), (660, 894), (760, 880), (850, 896), (620, 866), (720, 902)):
        circle(x, y, 7, (150, 112, 74))
    curve([(640, 850), (612, 874), (578, 880)], 5, (196, 164, 116))
    curve([(700, 846), (724, 872), (758, 878)], 5, (196, 164, 116))
    # sprawled plant: stems flopped out of the pot, leaves everywhere
    curve([(706, 742), (624, 690), (548, 692), (492, 736)], 10, GREEN_D)
    curve([(712, 782), (640, 822), (566, 840)], 9, GREEN_D)
    curve([(716, 716), (676, 640), (612, 604)], 9, GREEN_D)
    curve([(726, 700), (792, 648), (856, 660)], 8, GREEN_D)
    leaf(492, 740, 60, 0.6, GREEN)
    leaf(556, 688, 64, -0.35, GREEN_L)
    leaf(632, 660, 56, -0.9, GREEN)
    leaf(566, 844, 54, 0.25, GREEN_L)
    leaf(648, 810, 50, 0.9, GREEN)
    leaf(612, 606, 54, -1.05, GREEN_L)
    leaf(862, 664, 50, 0.35, GREEN)
    leaf(796, 642, 46, -0.35, GREEN_L)
    # one sad flower, face-down in the soil
    for dx, dy in ((-27, 0), (27, 0), (0, -22), (0, 22), (-19, -15), (19, 15)):
        circle(566 + dx, 906 + dy, 20, (238, 130, 160))
    circle(566, 906, 15, (250, 204, 92))
    # overturned terracotta pot, big, lying on its side, mouth facing the cat
    poly([(688, 652), (936, 684), (896, 864), (688, 856)], TERRA)
    poly([(688, 652), (936, 684), (920, 770), (688, 756)], TERRA_D, 0.5)
    ellipse(688, 754, 40, 104, TERRA_D)
    ellipse(680, 754, 29, 86, (120, 52, 34))
    ellipse(678, 754, 20, 68, SOIL_D)
    ellipse(916, 774, 24, 88, TERRA_D)
    curve([(822, 690), (798, 742), (838, 776), (806, 844)], 6, (110, 48, 30))
    curve([(798, 742), (756, 766)], 5, (110, 48, 30))
    # chipped shard beside it
    poly([(924, 888), (988, 864), (978, 916), (926, 918)], TERRA)
    poly([(924, 888), (988, 864), (960, 892)], TERRA_D)


def paw_print(cx, cy, rot, scale=1.0):
    ellipse(cx, cy, int(17 * scale), int(13 * scale), SOIL_D, 0.9, rot=rot)
    for dx, dy in ((-20, -16), (-7, -22), (7, -22), (20, -16)):
        c, s = math.cos(rot), math.sin(rot)
        x = int(cx + (dx * c - dy * s) * scale)
        y = int(cy + (dx * s + dy * c) * scale)
        ellipse(x, y, int(7 * scale), int(9 * scale), SOIL_D, 0.9, rot=rot)


def cat():
    cx = 348
    ellipse(cx + 6, 886, 232, 42, (90, 50, 30), 0.28)
    # haunches
    ellipse(cx - 146, 748, 88, 120, ORANGE, rot=0.25)
    ellipse(cx + 146, 748, 88, 120, ORANGE, rot=-0.25)
    # proud upright body, chest out
    ellipse(cx, 624, 172, 232, ORANGE)
    ellipse(cx, 652, 112, 182, ORANGE_L)
    ellipse(cx, 684, 92, 148, CREAM)
    for sx, sy in ((-156, 548), (-166, 626), (156, 548), (166, 626)):
        line(cx + sx, sy, cx + sx + (40 if sx < 0 else -40), sy + 24, 13, STRIPE, 0.8)
    # tail curled smugly around the front, cream tip pointing at the evidence
    arc(cx, 782, 228, 104, math.radians(14), math.radians(166), 58, ORANGE_D)
    arc(cx, 782, 228, 104, math.radians(14), math.radians(166), 46, ORANGE_L)
    for a_deg in (42, 70, 98, 126):
        a = math.radians(a_deg)
        x = int(cx + 228 * math.cos(a)); y = int(782 + 104 * math.sin(a))
        line(x - 7, y - 22, x + 7, y + 22, 12, STRIPE, 0.85)
    ellipse(int(cx + 228 * math.cos(math.radians(24))),
            int(782 + 104 * math.sin(math.radians(24))), 34, 25, CREAM, rot=0.55)
    # front legs planted primly together, over the tail
    for dx in (-52, 52):
        ellipse(cx + dx, 772, 38, 98, ORANGE)
        ellipse(cx + dx, 862, 48, 28, ORANGE_L)
        for toe in (-18, 0, 18):
            line(cx + dx + toe, 846, cx + dx + toe, 870, 5, STRIPE, 0.7)
    # the tell: soil all over the right paw
    for x, y, r in ((cx + 36, 852, 13), (cx + 68, 866, 11), (cx + 50, 878, 9), (cx + 82, 846, 8)):
        circle(x, y, r, SOIL)
    # ears, tall and unbothered
    poly([(cx - 132, 286), (cx - 158, 124), (cx - 38, 196)], ORANGE)
    poly([(cx + 132, 286), (cx + 158, 124), (cx + 38, 196)], ORANGE)
    poly([(cx - 120, 258), (cx - 134, 162), (cx - 60, 206)], PINK)
    poly([(cx + 120, 258), (cx + 134, 162), (cx + 60, 206)], PINK)
    # big round head held high, chin up
    circle(cx, 356, 162, ORANGE)
    ellipse(cx, 388, 134, 118, ORANGE_L, 0.55)
    for dx, dy in ((-52, -134), (0, -146), (52, -134)):
        line(cx + dx, 356 + dy, cx + dx, 356 + dy + 46, 14, STRIPE, 0.85)
    for sx in (-1, 1):
        line(cx + sx * 150, 378, cx + sx * 104, 390, 12, STRIPE, 0.8)
        line(cx + sx * 144, 428, cx + sx * 102, 432, 12, STRIPE, 0.8)
    ellipse(cx, 442, 94, 66, CREAM)
    ellipse(cx, 488, 50, 30, CREAM)
    ellipse(cx - 110, 434, 32, 19, PINK, 0.45)
    ellipse(cx + 110, 434, 32, 19, PINK, 0.45)
    # half-lidded serene eyes: heavy lids, only a calm sliver of iris
    for sx in (-1, 1):
        ex = cx + sx * 70
        ellipse(ex, 372, 32, 25, (255, 252, 240))
        ellipse(ex, 384, 17, 18, (58, 96, 52))
        ellipse(ex, 384, 8, 11, DARK)
        # heavy lid pressing down over the top two-thirds
        lid = (239, 155, 63)
        poly([(ex - 36, 338), (ex + 36, 338), (ex + 36, 368), (ex - 36, 368)], lid)
        ellipse(ex, 352, 36, 18, lid)
        # lid line, gently curved, plus a tiny glint below it
        arc(ex, 360, 34, 15, math.radians(18), math.radians(162), 8, DARK)
        circle(ex + 6, 386, 4, (255, 255, 255))
        # flat, smug brow
        arc(ex, 330, 38, 18, math.radians(200), math.radians(340), 9, STRIPE)
    poly([(cx - 18, 424), (cx + 18, 424), (cx, 446)], (226, 104, 118))
    # tiny asymmetric smug smile, one corner lifted higher
    arc(cx - 24, 446, 28, 20, math.radians(20), math.radians(150), 8, DARK)
    arc(cx + 26, 440, 30, 22, math.radians(5), math.radians(140), 8, DARK)
    line(cx, 446, cx, 456, 7, DARK)
    halo = []
    for i in range(49):
        a = i / 48 * 2 * math.pi
        hx, hy = 96 * math.cos(a), 24 * math.sin(a)
        halo.append((int(cx + 14 + hx * math.cos(-0.14) - hy * math.sin(-0.14)),
                     int(102 + hx * math.sin(-0.14) + hy * math.cos(-0.14))))
    curve(halo, 13, (238, 178, 60))
    curve(halo, 7, (252, 214, 110))
    for sx in (-1, 1):
        for dy, tilt in ((-13, -24), (2, -4), (17, 18)):
            line(cx + sx * 60, 440 + dy, cx + sx * 178, 440 + dy + tilt, 5, (255, 250, 238), 0.9)


def draw():
    background()
    crime_scene()
    # muddy paw prints leading from the wreckage straight to the suspect
    paw_print(612, 936, 0.5, 1.0)
    paw_print(540, 958, -0.4, 1.0)
    paw_print(466, 940, 0.4, 0.95)
    cat()


def write_png(path):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw.extend(px[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    draw()
    write_png(os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
