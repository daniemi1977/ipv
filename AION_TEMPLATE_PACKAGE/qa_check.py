"""QA: reopen the deck, validate XML, flag any shape outside safe margins."""
from pptx import Presentation
from pptx.util import Emu
import zipfile, lxml.etree as ET

F = "AION_Design_System_Template_v2.pptx"
SW = 12192000   # EMU 13.333in
SH = 6858000
MARGIN = int(0.4 * 914400)  # 0.4in safe margin tolerance

# 1. XML well-formedness across the package
bad = 0
with zipfile.ZipFile(F) as z:
    for n in z.namelist():
        if n.endswith(".xml"):
            try:
                ET.fromstring(z.read(n))
            except Exception as e:
                print("XML ERROR", n, e); bad += 1
print("XML files validated, errors:", bad)

# 2. reopen + bounds check
prs = Presentation(F)
overflow = 0
for si, slide in enumerate(prs.slides, 1):
    for sh in slide.shapes:
        try:
            l, t, w, h = sh.left, sh.top, sh.width, sh.height
            if l is None:
                continue
        except Exception:
            continue
        # allow full-bleed backgrounds (full width, not absurdly oversized)
        is_bg = (SW * 0.98 <= w <= SW * 1.10)
        if is_bg:
            continue
        if l < -MARGIN or t < -MARGIN or (l + w) > SW + MARGIN or (t + h) > SH + MARGIN:
            overflow += 1
            print(f"  slide {si}: '{sh.shape_type}' out of bounds "
                  f"L={l/914400:.2f} T={t/914400:.2f} R={(l+w)/914400:.2f} B={(t+h)/914400:.2f}")
print("Slides:", len(prs.slides._sldIdLst), "| out-of-bounds shapes:", overflow)
print("OK" if bad == 0 and overflow == 0 else "REVIEW NEEDED")
