# 4-to-16 memory row decoder

**English** · [简体中文](README.zh-CN.md) · [MIT License](LICENSE)

ECE1388H · Lab 2

A row decoder converts a four-bit address into one active word line. Two smaller decoders select a group and a position. Their intersection determines which memory row to enable.

![Gate path for binary address 1011 and a matrix showing group 2, position 3 and word line 11](docs/row-selection.svg)

The diagram traces one path through the decoder. The table on the right maps all 16 input combinations to word lines. Its rows and columns represent logical selections.

## Run the check

Use Python 3.8 or later. No third-party packages are required.

```sh
python3 compare_results.py
```

The [program](compare_results.py) checks that the output mask equals `1 << address` for each possible address. The model passes **16/16 combinations**. This test covers stable logic values. It cannot detect switching glitches.

## How selection works

Each two-input NAND gate and its inverter form an AND function. Follow address `1011` through the [gate diagram](docs/row-selection.svg).

| Step | Selected signals | Result |
| --- | --- | --- |
| Group | `A[3] AND NOT A[2]` | Upper bits `10` select group 2 |
| Position | `A[1] AND A[0]` | Lower bits `11` select position 3 |
| Word line | `group[2] AND position[3]` | Row 4 × 2 + 3 = 11, mask `0x0800` |

## Why use two stages?

Each pair of address bits generates four terms. The eight terms feed 16 final gates. Each term drives four final gates, so the decoder shares the same partial result across four rows.

With both input polarities available, each path crosses four gates in sequence, `NAND → inverter → NAND → inverter`. The group and position paths operate in parallel. The Python model checks the resulting Boolean function.

## Compare delay and power

**Cases A and B use synthetic data.** They demonstrate the calculations and do not represent measured hardware or process simulations.

| Metric | A | B | Change |
| --- | ---: | ---: | ---: |
| `Word[0]` mean delay | 50 ps | 60 ps | +20% |
| `Word[15]` mean delay | 50 ps | 70 ps | +40% |
| Total power | 10 µW | 12 µW | +20% |
| Static power | 2 µW | 1.5 µW | −25% |
| Dynamic power | 8 µW | 10.5 µW | +31.25% |

For each edge, subtract the input crossing time from the output crossing time in the [timing example](examples/crossings.csv). Average the rising and falling delays for each row. In case B, row 15 takes 10 ps longer than row 0.

The [power example](examples/power.csv) supplies total power and mean static power. Their difference gives dynamic power. In case B, the 2.5 µW rise in dynamic power exceeds the 0.5 µW drop in static power.
