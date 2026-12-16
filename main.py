"""Kitchen candle: original inspired-by Mahogany Teakwood recipe."""

LINE = (
    "Kitchen Candle — inspired-by Mahogany Teakwood (an original blend "
    "from its public notes, not the proprietary formula). Makes one "
    "184g jar candle.\n"
    "You need: 170g soy wax; 14g fragrance oil (8% load: rich mahogany "
    "5g, black teakwood 4g, dark oak 3g, frosted lavender 2g); one "
    "cotton wick for a 7cm jar (about 1g); a 184g heat-safe jar.\n"
    "1. Stick the wick to the jar centre. Melt the wax in a jug set in "
    "simmering water to 75C; never over direct heat.\n"
    "2. Off the heat, cool to 60C, then stir in the fragrance for 2 "
    "minutes so the lavender stays bright over the woods.\n"
    "3. Pour slowly at 55C, centre the wick with a peg, and leave "
    "undisturbed for 24 hours.\n"
    "4. Trim the wick to 5mm. Cure 7-14 days before the first burn, "
    "lid on, so the woods settle under the lavender.\n"
    "Safety: burn on a heatproof surface, never unattended, at most 4 "
    "hours, and stop with 1cm of wax left."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
