"""Write a beginner Santal 33-inspired perfume recipe (100 g batch)."""

import os

ENTRY = """Santal 33 at the Kitchen Table — Beginner Batch (100.0 g)
Weigh into a clean glass bottle: perfumer's alcohol 82.0 g; sandalwood oil 5.0 g; cedarwood oil 2.0 g; Iso E Super 3.2 g; ambroxan solution (10% in DPG) 2.5 g; leather accord 0.6 g; cypriol/papyrus accord 0.3 g; iris/orris accord (10% in DPG) 1.2 g; violet accord 0.8 g; cardamom oil 0.4 g; DPG 2.0 g. Total: 100.0 g.
Buy the iris, violet, leather and papyrus as ready-made accords — no home extraction needed.
Method: add alcohol first, then base notes (sandalwood, cedar, ambrox, leather, papyrus), heart notes (iris, violet), and cardamom last. Cap tightly and shake 30 seconds.
Maceration/curing: store dark and cool for 3 weeks, shaking gently every few days. Coffee-filter if cloudy, rest 2 more days, then decant into a spray bottle.
Safety: flammable and for external use only. Patch-test one spray inside the elbow, wait 24 hours, and do not use wider if it itches or reddens. Avoid eyes and broken skin; check supplier IFRA limits."""


def main() -> None:
    # Ingredient weights sum to exactly 100.0 g.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
