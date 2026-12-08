"""Youth labour market in Newfoundland and Labrador vs Canada, 2000-2025.

Data: Statistics Canada, Table 14-10-0327-01 (Labour Force Survey, annual).
Run:  python analysis.py   -> writes charts/ and prints the key findings.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA = Path("data/nl_canada_labour_force_2000_2025.csv")
OUT = Path("charts")
OUT.mkdir(exist_ok=True)

BLUE, ORANGE = "#257de0", "#f47230"
INK, MUTED, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"
NL, CA = "Newfoundland and Labrador", "Canada"
YOUTH, CORE = "15 to 24 years", "25 to 54 years"


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    return df.pivot_table(index="year", columns=["indicator", "geography", "age_group"],
                          values="value_percent")


def style(ax, title, subtitle):
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", color=INK, pad=24)
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, fontsize=9.5, color=MUTED)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(MUTED)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.tick_params(colors=MUTED, length=0)
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")


def line_chart(a, b, label_a, label_b, title, subtitle, filename):
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
    for s, color, label in ((a, BLUE, label_a), (b, ORANGE, label_b)):
        ax.plot(s.index, s.values, color=color, linewidth=2)
        ax.scatter([s.index[-1]], [s.iloc[-1]], color=color, s=28, zorder=3,
                   edgecolor="white", linewidth=1.5)
        ax.annotate(f"{label} {s.iloc[-1]:.1f}%", (s.index[-1], s.iloc[-1]),
                    xytext=(8, 0), textcoords="offset points", va="center",
                    fontsize=9.5, color=INK)
    style(ax, title, subtitle)
    ax.set_xlim(a.index.min(), a.index.max() + 6)
    ax.set_xticks(range(a.index.min(), a.index.max() + 1, 5))
    fig.text(0.01, 0.01, "Source: Statistics Canada, Table 14-10-0327-01 (Labour Force Survey, annual)",
             fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / filename)
    plt.close(fig)


def main():
    p = load()
    u = p["Unemployment rate"]
    nl_youth, ca_youth = u[NL][YOUTH], u[CA][YOUTH]
    nl_core = u[NL][CORE]

    line_chart(nl_youth, ca_youth, "NL", "Canada",
               "The gap with Canada has mostly closed",
               "Unemployment rate, ages 15-24, 2000-2025",
               "1_youth_unemployment_nl_vs_canada.png")
    line_chart(nl_youth, nl_core, "Ages 15-24", "Ages 25-54",
               "In 2025, NL youth unemployment was nearly double the rate for ages 25-54",
               "Unemployment rate in Newfoundland and Labrador, by age, 2000-2025",
               "2_nl_youth_vs_core_age.png")

    gap = (nl_youth - ca_youth).round(1)
    ratio = (nl_youth / nl_core).round(2)
    summary = pd.DataFrame({"NL 15-24": nl_youth, "Canada 15-24": ca_youth, "Gap (pts)": gap,
                            "NL 25-54": nl_core, "NL youth / NL 25-54": ratio})
    summary.to_csv("data/summary_unemployment.csv")

    print(f"Gap NL vs Canada (youth): {gap.loc[2000]} pts in 2000 -> {gap.loc[2025]} pts in 2025")
    print(f"NL youth rate 2024 -> 2025: {nl_youth.loc[2024]}% -> {nl_youth.loc[2025]}%")
    print(f"NL youth / 25-54 ratio 2025: {ratio.loc[2025]} (highest year: {ratio.idxmax()})")
    part = p["Participation rate"][NL][YOUTH]
    print(f"NL youth participation: {part.loc[2000]}% (2000) -> {part.loc[2025]}% (2025)")


if __name__ == "__main__":
    main()
