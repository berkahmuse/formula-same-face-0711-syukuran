#!/usr/bin/env python3
"""One Formula, Same Face — reusable AI image recipe (@syukuran entry).

Writes the formula to /output/entry.txt (fallback: output/entry.txt).
"""
import os

ENTRY = """LOCK FACE+STYLE/LIGHT verbatim;slots only.
FACE Zola,38,S.African architect:long oval,jaw=.72x cheeks;almond eyes 1-eye apart,L amber/R brown;flat brows;nose=.38x face-ht;mouth=1.6x nose;deep-brown skin,pores;silver-streak crop,flat hairline.Marks:gold L-nostril ring,2cm L-chin scar,streak/L brow.
STYLE/LIGHT editorial medium-format Portra grain,matte;hex #2B2118 #C98A4B #E8DCC8 #5A6B5D;Rembrandt key 10:30 upper-L,4000K,key:fill4:1,R rim,soft contrast,warm shadow.
TPL [FACE][STYLE/LIGHT]{SCENE=studio}{POSE=3/4,chin-level,hands-seen}{WARDROBE=ochre suit+tee}{CAMERA=85mm f/2.8,head=1/3};seed4217,face-ref=1st render high-wt.Swap FACE only;keep seed/style/light.
SCENES 1 studio/model:streak+L ring.2 rooftop dusk:amber L eye+scar.3 concrete gallery/blueprint:heterochromia+ring.
CHECK> eyes swapped>restate L/R;mark absent>re-add;ratio>10% off>raise ref-wt;key≠10:30/fill>1:4>restate;off-hex/blue shadow>relist;plastic/extra fingers>pores/grain;≠4000K>reset WB.1 fail=reject,regen seed."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            print(f"wrote {path} ({len(text)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
