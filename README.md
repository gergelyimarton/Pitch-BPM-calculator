# Pitch-BPM-calculator

BPM változtatáskor a pitch eltolódást számító CLI tool.

## Miért kell ez?

Ha tempót változtatsz (pl. DJ-ként vagy producerként), a hang magassága is változik:
- **2× gyorsabb** → +12 félhang (1 oktáv fel)
- **0.5× lassabb** → −12 félhang (1 oktáv le)

Ha a pitch-et meg akarod tartani, tudnod kell mennyit kell korrigálni.

## Képlet

```
félhang = 12 × log₂(új_BPM / régi_BPM)
```

## Telepítés

```bash
git clone https://github.com/germar-git/Pitch-BPM-calculator.git
cd Pitch-BPM-calculator
chmod +x pitch-calc.py
```

Követelmény: Python 3.x (külső dependency nincs)

## Használat

### Egyszeri számítás

```bash
python3 pitch-calc.py <eredeti_BPM> <új_BPM>
```

**Példa:**
```bash
$ python3 pitch-calc.py 120 100

  Eredeti BPM:     120.0
  Új BPM:          100.0
  Sebesség változás: -16.7%

  Pitch eltolódás: -3.16 félhang (-316 cent)
  Korrekció:       +3.16 félhang (+316 cent)

  → Jelentős korrekció, minőségromlás lehetséges
```

### Interaktív mód

```bash
python3 pitch-calc.py
```

Folyamatosan kérdezhetsz új értékeket. Kilépés: `q`

### Gyors referencia táblázat

```bash
$ python3 pitch-calc.py --table

  Sebesség    Pitch eltolódás
  ─────────────────────────────
     -50%     -12.00 félhang
     -25%     -4.98 félhang
     -10%     -1.82 félhang
      -5%     -0.89 félhang
      +0%     +0.00 félhang
      +5%     +0.84 félhang
     +10%     +1.65 félhang
     +25%     +3.86 félhang
     +50%     +7.02 félhang
    +100%     +12.00 félhang
```

## Mikor kell használni?

- Re-Pitch mód használatakor (vinyl-szerű effekt)
- DJ-style speed változtatáskor
- Ha szándékosan akarod a pitch shift-et matematikailag kontrollálni

## Mikor NEM kell számolni?

Ableton/DAW-ban ha **Warp** módot használsz (Complex/Complex Pro), automatikusan time-stretch-el pitch változás nélkül.

## Gyors mentális hack

Ha nem akarsz kalkulátort:
- **+6% speed ≈ +1 félhang**
- **+12% speed ≈ +2 félhang**
- **+100% speed = +12 félhang**