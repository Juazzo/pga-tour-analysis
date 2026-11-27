from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
FIGURES_DIR = BASE_DIR / "reports" / "figures"

SKILLS = ["sg_off_the_tee", "sg_approach", "sg_around_the_green", "sg_putting"]

LABELS = {
    "sg_off_the_tee": "Off the tee",
    "sg_approach": "Approach",
    "sg_around_the_green": "Around the green",
    "sg_putting": "Putting",
}


def load_data():
    """Read the final dataset built by data_prep.py."""
    return pd.read_csv(PROCESSED_DIR / "pga_2026_full.csv")


def winners_gap(df):
    """Average strokes gained for winners and non-winners, and the gap between them."""
    summary = df.groupby("is_winner")[SKILLS].mean().T
    summary.columns = ["non_winners", "winners"]
    summary["gap"] = summary["winners"] - summary["non_winners"]
    return summary.round(3)


def plot_gap(summary):
    """Bar chart of the extra strokes winners gain in each area."""
    data = summary["gap"].rename(index=LABELS).sort_values()
    data.plot(kind="barh", color="seagreen")
    plt.title("Where winners gain their strokes (2026)")
    plt.xlabel("Extra strokes gained per round vs non-winners")
    plt.ylabel("")
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(FIGURES_DIR / "winners_gap_strokes_gained.png", dpi=150, bbox_inches="tight")


def plot_winner_profile(df):
    """Heatmap with the strokes gained of each winner in each area."""
    winners = df[df["is_winner"]].copy()
    winners["total_sg"] = winners[SKILLS].sum(axis=1)
    winners = winners.sort_values("total_sg", ascending=False)

    profile = winners.set_index("player")[SKILLS].round(2)
    profile.columns = [LABELS[c] for c in SKILLS]

    plt.figure(figsize=(8, 12))
    sns.heatmap(profile, annot=True, cmap="RdYlGn", center=0)
    plt.title("2026 winners: strokes gained per round by area")
    plt.ylabel("")
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(FIGURES_DIR / "winners_profile_heatmap.png", dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    df = load_data()
    summary = winners_gap(df)
    print(summary)

    plot_gap(summary)
    plt.close()
    plot_winner_profile(df)
    plt.close()