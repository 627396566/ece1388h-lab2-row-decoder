# 4-to-16 memory row decoder

**English** · [简体中文](README.zh-CN.md) · [MIT License](LICENSE)

ECE1388H · Lab 2

A row decoder converts a four-bit address into one active word line. This project checks all 16 addresses with a Boolean model. It also shows how to compare propagation delay and power between two designs.

## Run the check

Use Python 3.8 or later. No third-party packages are required.

```sh
python3 compare_results.py
```

The [program](compare_results.py) checks that the output mask equals `1 << address` for each possible address. The model passes **16/16 combinations**. This test covers stable logic values. It cannot detect switching glitches.

## How selection works

Split the address into two pairs of bits. Each pair selects one of four signals. A word line goes high only when both its group and its position are selected.

```text
Address 1011
    10  →  group 2       ┐
                          AND  →  Word[11]  →  0x0800
    11  →  position 3    ┘
```

For group 2 and position 3, the row index is 4 × 2 + 3 = 11. The low four bits of the address cover all combinations of group and position.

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
