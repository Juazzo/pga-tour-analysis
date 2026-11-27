# PGA Tour 2026: Where Do Winners Gain Their Strokes?

Which parts of their game set the 2026 PGA Tour winners apart: driving, approach play, short game or putting?

## Questions
1. Which skill gives winners the biggest edge over non-winners?
2. Is there a common profile for winners, or does each one win in a different way?
3. What are the strongest and weakest skills of each winner?

## Data
- **Strokes gained** (off the tee, approach, around the green, putting): season averages from the PGA Tour stats pages (pgatour.com), 2026 season. The tables were copied by hand because the site loads them with JavaScript, so they cannot be downloaded automatically.
- **Winners**: list of 2026 winners (at least one win) from ESPN player stats.
- The final dataset has **173 players** (32 winners and 141 non-winners), all with at least 35 measured rounds.

Strokes gained measures how many strokes per round a player gains or loses compared with the rest of the field, so all four skills share the same unit and higher is always better.

Raw files are in `data/raw/`, cleaned data in `data/processed/`.

## Project structure
- `notebooks/01_data_collection.ipynb` and `02_analysis.ipynb`: first version of the project, using ESPN stats for the top 50 players by earnings.
- `notebooks/03_pgatour_collection.ipynb`: collects and merges the strokes gained data and the winners list.
- `notebooks/04_analysis.ipynb`: final analysis with the larger sample, built on the functions in `src/analysis.py`.
- `dashboard/`: Power BI file (`.pbix`, opens only in Power BI Desktop) and screenshots.
- `src/data_prep.py`: reads the strokes gained tables and the winners list and builds the final dataset. Run it with `python src/data_prep.py`.
- `src/analysis.py`: functions for the winners comparison and the charts. The notebook `04_analysis.ipynb` uses them.

## Tools
Python, pandas, seaborn, matplotlib, Jupyter, Power BI Desktop.

## Key findings
- Winners gained about **0.56 more strokes per round** than non-winners, summing the four areas.
- **Approach** is the biggest edge (+0.26 strokes per round), followed by **off the tee** (+0.20). Putting (+0.07) and around the green (+0.03) matter much less.
- Almost half of the winners' total edge comes from approach play.
- There is **no single recipe**: Scottie Scheffler is strong across every area, while Brandt Snedeker lost about 0.68 strokes per round off the tee and made it up with his short game and putting.

## Charts
![Where winners gain their strokes](reports/figures/winners_gap_strokes_gained.png)
![Winners profile](reports/figures/winners_profile_heatmap.png)

## Dashboard
Interactive dashboard built in Power BI Desktop. The file is in `dashboard/pga_2026_dashboard.pbix`.

![Dashboard overview](dashboard/Overview.png)
![Winners table](dashboard/Winners.png)

## Limitations
- The differences are comparisons of averages between 32 winners and 141 non-winners. No statistical tests were run, so these are trends, not proof.
- Winning more does not mean one skill causes the wins: players who are good overall tend to be good in several areas and also win more.
- Stats cover the full season, not the week each player won.
- Two winners (Stefano Mazzoli and Jackson Koivun) are not in the strokes gained tables, so they are left out.
- The PGA Tour tables only include players with enough measured rounds, so players with few events are not in the sample.
- Data was copied manually, so updating it means repeating that step.

## Next steps
- Add more seasons to see if the same skills separate winners every year.