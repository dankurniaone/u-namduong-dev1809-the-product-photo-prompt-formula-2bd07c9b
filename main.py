import os

ENTRY = (
    "Swap only [PRODUCT] + [FINISH: matte/glossy/clear/metal]; rest locked:\n"
    '"[PRODUCT] ([FINISH]), centered hero shot, 75% of square 1:1 frame, label to '
    "camera, legible. LIGHTING: big softbox 45° left, 5500K, white bounce "
    "right, soft contact shadow. BACKGROUND: seamless matte #F7F7F7 sweep, "
    "no horizon. ANGLE: three-quarter, 15° above. LENS: 85mm, f/8, sharp "
    "front-to-back. STYLE: premium e-commerce, true color, faint base "
    'reflection. No hands, props, text, watermark, duplicates."\n'
    'Example: "Unlit amber glass candle jar (glossy), centered hero shot, '
    "75% of square frame, label to camera; softbox 45° left at 5500K, "
    "bounce right, seamless #F7F7F7, three-quarter from 15° above, 85mm "
    "f/8, premium e-commerce, true color, soft shadow, faint base "
    'reflection, no hands/props/text."'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
