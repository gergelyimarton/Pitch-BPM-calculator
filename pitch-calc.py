#!/usr/bin/env python3
"""
BPM → Pitch korrekció kalkulátor

Képlet: félhang = 12 × log₂(új_BPM / régi_BPM)

Ha tempót változtatsz és a pitch-et meg akarod tartani,
ennyivel kell ellentétes irányba pitch-elni.
"""

import math
import sys
from typing import Optional


def calculate_pitch_shift(old_bpm: float, new_bpm: float) -> float:
    """
    Kiszámítja a pitch eltolódást félhangokban.

    Pozitív érték = magasabb hang
    Negatív érték = mélyebb hang
    """
    if old_bpm <= 0 or new_bpm <= 0:
        raise ValueError("BPM értékek pozitívak kell legyenek")

    ratio = new_bpm / old_bpm
    semitones = 12 * math.log2(ratio)
    return semitones


def calculate_speed_ratio(old_bpm: float, new_bpm: float) -> float:
    """Sebesség arány százalékban."""
    return (new_bpm / old_bpm - 1) * 100


def semitones_to_cents(semitones: float) -> float:
    """Félhang → cent (1 félhang = 100 cent)."""
    return semitones * 100


def format_result(shift: float) -> str:
    """Formázott eredmény félhangban és centben."""
    cents = semitones_to_cents(shift)
    sign = "+" if shift >= 0 else ""
    return f"{sign}{shift:.2f} félhang ({sign}{cents:.0f} cent)"


def print_result(old_bpm: float, new_bpm: float) -> None:
    """Teljes eredmény kiírása."""
    shift = calculate_pitch_shift(old_bpm, new_bpm)
    correction = -shift
    speed_change = calculate_speed_ratio(old_bpm, new_bpm)

    print()
    print(f"  Eredeti BPM:     {old_bpm}")
    print(f"  Új BPM:          {new_bpm}")
    print(f"  Sebesség változás: {speed_change:+.1f}%")
    print()
    print(f"  Pitch eltolódás: {format_result(shift)}")
    print(f"  Korrekció:       {format_result(correction)}")
    print()

    # Gyakorlati javaslat
    if abs(shift) < 0.1:
        print("  → Nincs érdemi pitch változás")
    elif abs(shift) <= 1:
        print("  → Kis korrekció, könnyen kezelhető")
    elif abs(shift) <= 3:
        print("  → Mérsékelt korrekció")
    elif abs(shift) <= 6:
        print("  → Jelentős korrekció, minőségromlás lehetséges")
    else:
        print("  → Extrém korrekció, artifact-ok várhatók")
    print()


def print_quick_reference() -> None:
    """Gyors referencia táblázat."""
    print()
    print("  ─── Gyors referencia ───")
    print()
    print("  Sebesség    Pitch eltolódás")
    print("  ─────────────────────────────")

    ratios = [0.5, 0.75, 0.9, 0.95, 1.0, 1.05, 1.1, 1.25, 1.5, 2.0]
    for ratio in ratios:
        semitones = 12 * math.log2(ratio)
        speed_pct = (ratio - 1) * 100
        sign = "+" if semitones >= 0 else ""
        print(f"  {speed_pct:+6.0f}%     {sign}{semitones:.2f} félhang")
    print()


def interactive_mode() -> None:
    """Interaktív mód."""
    print()
    print("  ═══ BPM → Pitch Kalkulátor ═══")
    print("  'q' = kilépés | 't' = táblázat")
    print()

    while True:
        try:
            old_input = input("  Eredeti BPM: ").strip().lower()
            if old_input == 'q':
                break
            if old_input == 't':
                print_quick_reference()
                continue

            old_bpm = float(old_input)

            new_input = input("  Új BPM: ").strip().lower()
            if new_input == 'q':
                break
            if new_input == 't':
                print_quick_reference()
                continue

            new_bpm = float(new_input)

            print_result(old_bpm, new_bpm)

        except ValueError as e:
            print(f"  Hiba: {e}")
        except KeyboardInterrupt:
            print("\n")
            break


def print_usage() -> None:
    """Használati útmutató."""
    print("""
  Használat:
    pitch-calc.py                    # interaktív mód
    pitch-calc.py <régi> <új>        # egyszeri számítás
    pitch-calc.py --table            # gyors referencia táblázat

  Példa:
    pitch-calc.py 120 100
    → 120 BPM-ről 100 BPM-re lassítás pitch kompenzációja
""")


def main() -> None:
    args = sys.argv[1:]

    if not args:
        interactive_mode()
        return

    if args[0] in ['-h', '--help']:
        print_usage()
        return

    if args[0] in ['-t', '--table']:
        print_quick_reference()
        return

    if len(args) == 2:
        try:
            old_bpm = float(args[0])
            new_bpm = float(args[1])
            print_result(old_bpm, new_bpm)
        except ValueError:
            print("  Hiba: Érvénytelen BPM érték")
            sys.exit(1)
        return

    print_usage()
    sys.exit(1)


if __name__ == "__main__":
    main()
