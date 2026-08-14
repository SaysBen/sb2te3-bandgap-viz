"""
Load the tidy Sb2Te3 band-gap-vs-strain dataset into SQLite, query it, and
plot it.

Input: band_data.csv, produced by parse_bands.py in the companion repo
       https://github.com/SaysBen/sb2te3-band-extraction (a copy is checked
       in here so this repo runs standalone).

Usage:
    python load_and_plot.py
Outputs:
    band_data.db   (SQLite, table: band_gaps)
    bandgap_vs_strain.png
"""
import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent


def load_to_sqlite(csv_path: Path, db_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    with sqlite3.connect(db_path) as conn:
        df.to_sql("band_gaps", conn, if_exists="replace", index=False)

        print("Band gap by strain (SQL query against band_gaps):\n")
        query = """
            SELECT strain_pct, soc, band_gap_eV
            FROM band_gaps
            ORDER BY soc, strain_pct
        """
        for strain, soc, gap in conn.execute(query):
            label = "with SOC" if soc else "no SOC"
            print(f"  strain={strain:>4.1f}%  ({label:8s})  gap = {gap:.4f} eV")

    return df


def plot(df: pd.DataFrame, out_path: Path):
    fig, ax = plt.subplots(figsize=(6, 4.5))

    for soc, group in df.groupby("soc"):
        group = group.sort_values("strain_pct")
        label = "With SOC" if soc else "No SOC"
        marker = "o" if soc else "s"
        ax.plot(
            group["strain_pct"],
            group["band_gap_eV"],
            marker=marker,
            label=label,
            linewidth=1.8,
        )

    ax.set_xlabel("Uniaxial strain (%)")
    ax.set_ylabel("Band gap (eV)")
    ax.set_title("Sb$_2$Te$_3$ monolayer: DFT band gap vs. strain")
    ax.legend(frameon=False)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    print(f"\nWrote {out_path.name}")


def main():
    csv_path = HERE / "band_data.csv"
    if not csv_path.exists():
        raise SystemExit(
            "band_data.csv not found -- see sb2te3-band-extraction if you "
            "need to regenerate it from the raw QE JSON exports."
        )
    df = load_to_sqlite(csv_path, HERE / "band_data.db")
    plot(df, HERE / "bandgap_vs_strain.png")


if __name__ == "__main__":
    main()
