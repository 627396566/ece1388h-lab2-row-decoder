"""Check a two-stage row decoder and compare two synthetic timing and power cases."""
import csv
from pathlib import Path
from statistics import mean

EXAMPLES = Path(__file__).resolve().parent / "examples"


def decode(address):
    """Return the 16 word lines as bits, with row zero in the least significant bit."""
    upper, lower = divmod(address, 4)
    high = [upper == i for i in range(4)]
    low = [lower == i for i in range(4)]
    return sum(1 << (4 * i + j) for i in range(4) for j in range(4) if high[i] and low[j])


def read_table(name):
    with (EXAMPLES / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def measurements():
    edges = {}
    for row in read_table("crossings.csv"):
        key = row["case"], row["word"], row["edge"]
        edges[key] = float(row["output_ps"]) - float(row["input_ps"])

    cases = {}
    for row in read_table("power.csv"):
        name = row["case"]
        values = {}
        for word in ("0", "15"):
            values[f"Word[{word}] delay (ps)"] = mean(
                edges[name, word, edge] for edge in ("rise", "fall")
            )
        total = float(row["total_uW"])
        static = float(row["mean_static_uW"])
        values["Total power (uW)"] = total
        values["Static power (uW)"] = static
        values["Dynamic power (uW)"] = total - static
        cases[name] = values
    return cases


if __name__ == "__main__":
    for address in range(16):
        if decode(address) != 1 << address:
            raise ValueError(f"Incorrect word selection at address {address}")
    print("PASS: 16/16 addresses select exactly one correct row")
    cases = measurements()
    print("\nSynthetic examples")
    print(f"{'Metric':<20} {'A':>8} {'B':>8} {'Change':>10}")
    for key, a in cases["A"].items():
        b = cases["B"][key]
        print(f"{key:<20} {a:8.2f} {b:8.2f} {(b / a - 1):+10.2%}")
