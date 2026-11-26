# PGA Tour 2026: What Do Winners Do Best?

Which parts of their game set the 2026 PGA Tour winners apart: driving distance, fairways in regulation, greens in regulation or putting?

## Questions
1. Which skill gives winners the biggest edge over non-winners?
2. Is there a common profile for winners, or does each one win in a different way?
3. What are the strongest and weakest skills of each winner?

## Data
2026 season player stats from ESPN (top 50 players by earnings). Raw data is in `data/raw/`, cleaned data in `data/processed/`.

## Tools
Python, pandas, seaborn, matplotlib, Jupyter.

## Key findings
- Winners stood out most in **greens in regulation** standardized gap of 0.24.
- **Driving distance** showed the smallest gap, and it was slightly negative: winners did not hit it longer than non-winners.
- There is **no single recipe**: each winner relied on a different mix of putting, greens, accuracy and distance.

## Charts
![Winners vs non-winners](reports/figures/winners_vs_non_winners.png)
![Winners profile](reports/figures/winners_profile_heatmap.png)

## Limitations
- The dataset covers only the top 50 players by earnings, so every player is elite, even the non-winners. This shrinks the differences between groups.
- 25 winners vs 25 non-winners is a small sample, so results are trends, not proof.
- Stats cover the full season, not the week each player won.
- ESPN has no strokes gained data, so approach play is represented by greens in regulation.
- A winner with low earnings could be missing from the top 50.

## Next steps
- Add strokes gained (especially approach) from pgatour.com.
- Include more players beyond the top 50.