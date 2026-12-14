import os

ENTRY = (
    "Swap only [PRODUCT]; keep defaults or change any slot.\n"
    "TEMPLATE: Studio e-commerce photo of [PRODUCT], centered, small "
    "margins, main face forward, [LIGHTING=diffused softbox 45° "
    "front-left, white reflector right], [BACKGROUND=seamless pure-white "
    "sweep, soft contact shadow], [ANGLE=eye-level front three-quarter], "
    "[LENS=85mm at f/8, fully sharp], [STYLE=clean catalog, true color, "
    "no props, hands, text, or watermark].\n"
    "EXAMPLE: Studio e-commerce photo of an amber glass serum dropper "
    "bottle, centered, small margins, label forward, diffused softbox "
    "45° front-left, white reflector right, seamless pure-white sweep, "
    "soft contact shadow, eye-level front three-quarter, 85mm at f/8, "
    "fully sharp, clean catalog, true color, no props, hands, text, or "
    "watermark.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
