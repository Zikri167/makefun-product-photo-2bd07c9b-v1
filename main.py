import os

TEXT = (
    "Template: Swap only [PRODUCT + COLOR/MATERIAL/FINISH]; keep the rest unchanged. "
    "Centered studio e-commerce hero, square crop, filling 75% of frame, label to camera. "
    "Lighting: softbox upper-left, white bounce fill right, soft contact shadow, reflections "
    "controlled for matte, gloss, glass or metal. Background: seamless warm-white sweep, "
    "no horizon line. Angle: eye-level three-quarter. Lens: 85mm, f/8, product and label "
    "tack-sharp. Style: clean premium marketplace, true color; no hands, props, text, "
    "watermark or distortion. Example: small amber glass dropper bottle, glossy finish, black "
    "cap, cream label, warm-white sweep, softbox upper-left with white bounce fill, eye-level "
    "three-quarter, 85mm f/8, clean premium style, reflections controlled, label sharp, soft shadow."
)


def main():
    assert 1 <= len(TEXT) <= 780, len(TEXT)
    assert len(TEXT.split()) < 120, len(TEXT.split())
    assert TEXT.strip()
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
