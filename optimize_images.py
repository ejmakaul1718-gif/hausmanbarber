"""
Image optimization helper for the Hausman Barber site.

Usage:
1. Install Pillow if needed:
   pip install pillow
2. Run the script from the project root:
   python optimize_images.py

What it does:
- Scans the `img/` folder for JPG/JPEG files.
- Produces optimized JPEGs into `img/optimized/` with sanitized, lowercase filenames.
- Creates two sizes per image: a large (max width 1600px) and a thumbnail (max width 900px).
- Saves progressive, optimized JPEGs with quality=82.

Note: The script does NOT delete originals. After running, update HTML to point at files in `img/optimized/` (the site already references those updated names).
"""

from PIL import Image
import os
import re

SRC_DIR = 'img'
OUT_DIR = os.path.join('img', 'optimized')
LARGE_W = 1600
THUMB_W = 900
QUALITY = 82

os.makedirs(OUT_DIR, exist_ok=True)

def sanitize_filename(name):
    name = name.strip()
    name = name.replace('%20', ' ')
    base = os.path.basename(name)
    base = re.sub(r"\.[^\.]+$", '', base)
    # keep alphanum and dashes
    base = base.lower()
    base = re.sub(r'[^a-z0-9\s-]', '', base)
    base = re.sub(r'\s+', '-', base)
    base = re.sub(r'-{2,}', '-', base)
    return base + '.jpg'


def center_crop(im, target_w, target_h):
    w, h = im.size
    target_ratio = target_w / target_h
    src_ratio = w / h
    if src_ratio > target_ratio:
        # source is wider -> crop sides
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        im = im.crop((left, 0, left + new_w, h))
    else:
        # source is taller -> crop top/bottom
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        im = im.crop((0, top, w, top + new_h))
    return im.resize((target_w, target_h), Image.LANCZOS)

print('Scanning', SRC_DIR)
for fname in os.listdir(SRC_DIR):
    path = os.path.join(SRC_DIR, fname)
    if not os.path.isfile(path):
        continue
    if not fname.lower().endswith(('.jpg', '.jpeg', '.png')):
        continue

    out_name = sanitize_filename(fname)
    out_path_large = os.path.join(OUT_DIR, out_name)
    try:
        im = Image.open(path)
        im = im.convert('RGB')
        w, h = im.size
        # large
        if w > LARGE_W:
            new_h = int(LARGE_W * h / w)
            large = im.resize((LARGE_W, new_h), Image.LANCZOS)
        else:
            large = im.copy()
        large.save(out_path_large, 'JPEG', quality=QUALITY, optimize=True, progressive=True)

        # thumb
        out_name_thumb = out_name.replace('.jpg', '-thumb.jpg')
        out_path_thumb = os.path.join(OUT_DIR, out_name_thumb)
        if w > THUMB_W:
            new_h = int(THUMB_W * h / w)
            thumb = im.resize((THUMB_W, new_h), Image.LANCZOS)
        else:
            thumb = im.copy()
        thumb.save(out_path_thumb, 'JPEG', quality=74, optimize=True, progressive=True)

        # create fitted crop versions for consistent gallery aspect (3:2)
        fit_large_name = out_name.replace('.jpg', '-fit.jpg')
        fit_thumb_name = out_name.replace('.jpg', '-fit-thumb.jpg')
        fit_large_path = os.path.join(OUT_DIR, fit_large_name)
        fit_thumb_path = os.path.join(OUT_DIR, fit_thumb_name)
        try:
            fit_large = center_crop(im, 1200, 800)
            fit_large.save(fit_large_path, 'JPEG', quality=QUALITY, optimize=True, progressive=True)
            fit_thumb = center_crop(im, 600, 400)
            fit_thumb.save(fit_thumb_path, 'JPEG', quality=74, optimize=True, progressive=True)
        except Exception:
            # fallback to resized copies
            large.copy().save(fit_large_path, 'JPEG', quality=QUALITY, optimize=True, progressive=True)
            thumb.copy().save(fit_thumb_path, 'JPEG', quality=74, optimize=True, progressive=True)

        print(f'Processed: {fname} -> {out_name}, {out_name_thumb}')
    except Exception as e:
        print('Error processing', fname, e)

print('Done. Optimized images written to', OUT_DIR)
