"""Build every image the Munyao Mbui Sartorial preview uses.
Sources live outside the repo in C:/Users/USER/dev/munyao-mbui-src (photos = Munyao's own; fabrics = CC0 / CC-BY / public-domain, see FABRIC_SOURCES in build.py).
Run: python tools/prep.py"""
import sys, os
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFilter
SRC = "C:/Users/USER/dev/munyao-mbui-src/"
OUT = "C:/Users/USER/dev/munyao-mbui/assets/img/"
sys.path.insert(0, SRC)
os.chdir(SRC)
import shade  # noqa: E402  (shade.swatch reads fab/raw/...; point it at fabrics/)
shade_load = shade.load

_swatch = shade.swatch

def webp(im, path, widths, q=80):
    for w in widths:
        c = im.copy()
        if c.width > w: c = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS)
        c.save(f"{path}-{w}.webp", quality=q, method=6)

# ---------- Munyao's photos ----------
os.makedirs(OUT + "p", exist_ok=True)
for i in range(1, 16):
    f = SRC + "photos/" + (f"munyao mbui{i}.webp" if i == 1 else f"munyao mbui{i}.jpg")
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    im = ImageEnhance.Contrast(im).enhance(1.04)
    webp(im, OUT + f"p/mm-{i:02d}", (480, 800, 1280))
print("photos ok")

# ---------- fabrics ----------
os.makedirs(OUT + "f", exist_ok=True)
T = SRC + "_tmp/"; os.makedirs(T, exist_ok=True)
PH = [  # id, poly haven asset, tint, extra
    ("navy-herringbone", "poly_wool_herringbone", (44, 56, 92), {}),
    ("charcoal-herringbone", "poly_wool_herringbone", (70, 70, 74), {}),
    ("grey-herringbone", "poly_wool_herringbone", None, {}),
    ("charcoal-plain", "terlenka", (64, 66, 72), {}),
    ("black-barathea", "terlenka", (30, 30, 33), {}),
    ("stone-twill", "terlenka", None, {}),
    ("sand-linen", "rough_linen", (214, 200, 172), {}),
    ("sky-linen", "rough_linen", None, {}),
    ("midnight-velvet", "velour_velvet", (36, 40, 78), {"sheen": .12}),
    ("black-damask", "floral_jacquard", None, {}),
    ("burgundy-jacquard", "quatrefoil_jacquard_fabric", (118, 24, 40), {}),
    ("ivory-satin", "crepe_satin", (238, 228, 206), {"sheen": .18}),
    ("white-poplin", "stretch_poplin", (242, 242, 238), {}),
    ("blue-poplin", "stretch_poplin", (196, 214, 236), {}),
]
for fid, asset, tint, extra in PH:
    crop = 380 if asset in ("terlenka", "stretch_poplin", "crepe_satin") else 640  # closer crop so the fine weave reads
    p = _swatch(asset=asset, tint=tint, crop=crop, out=T + fid + ".jpg", **extra)
    im = Image.open(p).convert("RGB")
    if tint is not None and sum(tint) < 260:  # dark cloths: lift so the weave reads on screen
        im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.35 if sum(tint) < 120 else 1.25)).enhance(1.5)
    webp(im, OUT + "f/" + fid, (400, 800))

CROPS = [  # id, file, box
    ("navy-chalk-stripe", "c_Pinstripe_jpg.jpg", None),
    ("prince-of-wales-check", "c_Glen_Plaid_aka_Prince_of_Wales_check_pat.jpg", "sq"),
    ("donegal-tweed", "c_Donegal_Tweed_JPG.jpg", "sq"),
    ("brown-herringbone-tweed", "c_Harris_tweed_jpg.jpg", "sq"),
    ("navy-fine-stripe", "rp_03.jpg", (0.42, 0.30, 0.58, 0.62)),
    ("blue-wax-print", "c_Wax_print_jpeg.jpg", (1060, 420, 1480, 840)),
    ("mudcloth-print", "c_Wax_print_jpeg.jpg", (90, 1030, 500, 1440)),
    ("citrus-ankara", "c_Ankara_fabrics_jpg.jpg", (350, 590, 600, 840)),
]
for fid, f, box in CROPS:
    im = Image.open(SRC + "fabrics/" + f).convert("RGB")
    w, h = im.size
    if box == "sq":
        s = min(w, h); im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2))
    elif box and all(isinstance(v, float) for v in box):
        x0, y0, x1, y1 = box; im = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
        s = min(im.size); im = im.crop((0, 0, s, s))
    elif box:
        im = im.crop(box)
    if fid == "navy-fine-stripe": im = ImageEnhance.Brightness(im).enhance(1.12)
    im = im.resize((800, 800), Image.LANCZOS)
    webp(im, OUT + "f/" + fid, (400, 800))
print("fabrics ok")

# ---------- brand ----------
B = "C:/Users/USER/dev/munyao-mbui/brand/"
mk = Image.open(B + "r_mk.png").convert("RGBA"); mk = mk.crop(mk.getbbox())
for w in (96, 192):
    c = mk.copy(); c.thumbnail((w, w), Image.LANCZOS); c.save(OUT + f"mark-{w}.png")
fv = Image.open(B + "r_fv.png").convert("RGB")
for w in (32, 180, 512): fv.resize((w, w), Image.LANCZOS).save(OUT + f"favicon-{w}.png")
Image.open(B + "r_lock.png").convert("RGBA").resize((400, 400), Image.LANCZOS).save(OUT + "logo-round.png")

# OG card: rendered from brand/render.html#og2 (Edge headless), see brand/README
Image.open(B + "r_og2.png").convert("RGB").save(OUT + "og-card.jpg", quality=88)
print("brand ok")
