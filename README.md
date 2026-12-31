# Bengaluru Lens

Who does the city work for, and who gets ignored? This repo uses public data to look at how Bengaluru's civic services perform.

## Project 1: Is anyone listening?

**Question:** which wards and which types of complaint are most likely to stay unresolved?

### Data

- [BBMP Grievances 2025](https://data.opencity.in/dataset/bbmp-grievances-data) from OpenCity: 126,974 complaints filed between 1 January and 19 June 2025.
- The main analysis uses the 79,681 complaints filed **before 1 May**, so that each had at least seven weeks to be resolved.
- **Unresolved** means the status is Registered, In Progress, ReOpen or Long Term Solution. "Non Relevant" complaints were rejected, so they are not counted as unresolved.
- Rankings include only wards and categories with at least 200 complaints. This cutoff is a judgement call.

Across the city, 4.8% of these complaints are unresolved.

### Findings

**1. Storm water drain complaints stay open far more often than average.**
About 36% are unresolved, more than seven times the city average.

![Complaint types most likely to stay unresolved](p1_grievances/worst_categories.png)

**2. Complaints filed under "Others" are almost never closed.**
Across the full dataset, 2,064 of 2,066 are still marked "Registered". Most staff remarks show only that they were assigned or forwarded.

**3. A ward's overall percentage can hide one specific problem.**
Sarakki has the highest unresolved share, at 14.1%. But all 55 of its Town Planning complaints are unresolved, and without them its share is 2.3%, below the city average.

![Wards with the highest share of unresolved complaints](p1_grievances/worst_wards.png)

The heatmap shows a similar pattern elsewhere. In Kempegowda Ward, for example, 51.6% of road maintenance complaints are unresolved.

![Unresolved share by ward and complaint type](p1_grievances/heatmap.png)

### What I got wrong first

My first ranking used every complaint, and Benniganahalli came out worst. Then I checked the unresolved share by month: it was 4% to 6% from January to April, but 29% in June. Recent complaints had not had time to be resolved, and they were distorting the ranking.

After I kept only complaints filed before 1 May, nine of the original ten wards dropped out of the top ten.

### How certain is the ranking?

I used a bootstrap with 10,000 resamples to get 95% confidence intervals:

| Ward | Unresolved | 95% interval |
|---|---|---|
| Sarakki | 14.1% | 11.0% to 17.4% |
| Shanthala Nagar | 13.7% | 10.8% to 16.7% |

Both are clearly above the city average, but the data cannot say which of the two is worse.

### Limits

- "Closed" means a complaint was marked as closed, not that the problem was fixed.
- An open status may mean that nobody updated the record.
- The data has only the filing date, so it cannot show how long a complaint took to resolve.
- Complaint times appear to have lost AM/PM, so I did not analyse the time of day.
- Few complaints does not mean few problems. Some people may not know how to complain, or may have given up.

### How to run it

1. Install the packages: `pip install -r requirements.txt`
2. Download the 2025 CSV from the link above and save it as `data/raw/grievances_2025.csv`.
3. Run any script from the main folder, for example `python p1_grievances/analyze.py`.

| Script | What it does |
|---|---|
| `load.py` | Loads the data and summarizes its columns |
| `clean.py` | Cleans the data and flags unresolved complaints |
| `analyze.py` | Ranks wards |
| `analyze_category.py` | Ranks complaint types |
| `check_recency.py` | Tests whether recent complaints distort the ranking |
| `heatmap.py` | Compares wards by complaint type |
| `bootstrap.py` | Estimates how certain the ward percentages are |
| `investigate_others.py` | Looks into the "Others" category |
| `investigate_sarakki.py` | Looks into Sarakki's unresolved complaints |
