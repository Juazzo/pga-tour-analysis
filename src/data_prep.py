from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

SG_FILES = {
    "approach": "sg_approach_2026.csv",
    "off_the_tee": "sg_off_the_tee_2026.csv",
    "around_the_green": "sg_around_the_green_2026.csv",
    "putting": "sg_putting_2026.csv",
}

SG_COLUMNS = ["rank", "rank_change", "player", "avg", "total", "measured_rounds"]


def load_sg_table(name, filename):
    """Read one strokes gained CSV and keep player + average."""
    t = pd.read_csv(RAW_DIR / filename, header=None, names=SG_COLUMNS).dropna(how="all")
    t = t[t["player"] != "Player"].copy()  # drop the header row if the file has one
    t["avg"] = pd.to_numeric(t["avg"])
    t["measured_rounds"] = pd.to_numeric(t["measured_rounds"])
    keep = ["player", "avg"] + (["measured_rounds"] if name == "approach" else [])
    return t[keep].rename(columns={"avg": f"sg_{name}"})


def merge_sg_tables():
    """Merge the four strokes gained tables by player."""
    tables = {name: load_sg_table(name, file) for name, file in SG_FILES.items()}
    merged = tables["approach"]
    for name in ["off_the_tee", "around_the_green", "putting"]:
        merged = merged.merge(tables[name], on="player", how="outer")
    return merged


def build_dataset():
    """Add the winners list and the is_winner flag."""
    merged = merge_sg_tables()
    winners = pd.read_csv(RAW_DIR / "espn_winners_2026.csv")
    final = merged.merge(winners, on="player", how="left")
    final["wins"] = final["wins"].fillna(0).astype(int)
    final["is_winner"] = final["wins"] > 0
    return final


if __name__ == "__main__":
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df = build_dataset()
    df.to_csv(PROCESSED_DIR / "pga_2026_full.csv", index=False)
    print(df.shape, "| winners:", df["is_winner"].sum())