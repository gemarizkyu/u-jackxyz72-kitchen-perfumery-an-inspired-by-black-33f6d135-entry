"""Write the beginner inspired-by perfume recipe to /output/entry.txt."""

import os

ENTRY = """Midnight Kitchen, inspired-by (not a replica): 50.0 g batch, about 55 ml.
Weigh (0.1 g scale): perfumer's alcohol (96% ethanol/SDA) 42.5 g; vanillin 1.4 g; ethyl vanillin 0.6 g; coffee absolute/CO2 0.9 g; jasmine absolute 1.0 g; orange blossom absolute 0.8 g; patchouli oil 1.0 g; cedarwood oil 0.9 g; pink pepper oil 0.5 g; isoamyl acetate (pear ester) 0.4 g. Total 50.0 g, 15% fragrance.
"""
ENTRY += """1) In a clean glass bottle, dissolve vanillins in alcohol, swirling in a warm (not hot) water bath. 2) Add patchouli, cedarwood, coffee, then jasmine and orange blossom; swirl each time. 3) Add pink pepper and pear ester last; cap, shake 30 sec. Macerate dark/cool 14 days, shake daily in week 1, cure 7 more days. Filter only if cloudy; bottle with headspace.
Safety: flammable, no flame/heat. Check supplier IFRA/SDS limits. Patch-test a drop inside elbow, wait 24 h; stop if red/itchy. Avoid eyes/broken skin; keep from children. Too strong? Add alcohol 2.0 g at a time, rest 3 days.
"""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
