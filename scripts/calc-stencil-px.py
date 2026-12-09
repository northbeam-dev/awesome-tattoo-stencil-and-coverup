#!/usr/bin/env python3
"""Zero-dependency true-size thermal tattoo stencil canvas calculator (203 & 300 DPI)."""

import argparse
import sys

CM_PER_INCH = 2.54
LETTER_SAFE_IN = (8.0, 10.5)  # 8.5x11 in minus 0.25 in margins
LEGAL_SAFE_IN = (8.0, 13.5)   # 8.5x14 in minus 0.25 in margins


def fits(w_in, h_in, sheet_w, sheet_h):
    return (w_in <= sheet_w and h_in <= sheet_h) or (h_in <= sheet_w and w_in <= sheet_h)


def main():
    parser = argparse.ArgumentParser(
        description="Calculate exact thermal stencil pixel dimensions at 203 DPI and 300 DPI."
    )
    parser.add_argument("--width", type=float, required=True, help="Physical width")
    parser.add_argument("--height", type=float, required=True, help="Physical height")
    parser.add_argument("--unit", choices=["in", "cm"], default="in", help="Input unit (in or cm)")
    args = parser.parse_args()

    if args.width <= 0 or args.height <= 0:
        print("Error: width and height must be positive numbers.", file=sys.stderr)
        sys.exit(1)

    if args.unit == "in":
        w_in, h_in = args.width, args.height
        w_cm, h_cm = w_in * CM_PER_INCH, h_in * CM_PER_INCH
    else:
        w_cm, h_cm = args.width, args.height
        w_in, h_in = w_cm / CM_PER_INCH, h_cm / CM_PER_INCH

    print("Physical Size: {:.2f} x {:.2f} in ({:.1f} x {:.1f} cm)".format(w_in, h_in, w_cm, h_cm))
    for dpi in (203, 300):
        px_w = round(w_in * dpi)
        px_h = round(h_in * dpi)
        print("  @{} DPI: {} x {} px".format(dpi, px_w, px_h))

    if fits(w_in, h_in, *LETTER_SAFE_IN):
        sheet_msg = "Fits Spirit Letter (8.5 x 11 in) with 0.25 in safe margins."
    elif fits(w_in, h_in, *LEGAL_SAFE_IN):
        sheet_msg = "Exceeds Letter; fits Spirit Legal (8.5 x 14 in) with 0.25 in safe margins."
    else:
        sheet_msg = "Exceeds single Spirit Legal sheet; split into tiled stencil panels with alignment marks."
    print("Paper Fit:     {}".format(sheet_msg))


if __name__ == "__main__":
    main()
