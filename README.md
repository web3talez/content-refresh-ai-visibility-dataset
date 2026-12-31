# Content Refresh & AI Visibility Dataset

Does updating an old article improve its visibility in Google Search and AI answers? We explored this at Web3talez by following 313 articles before and after content refreshes.

We compared equal 28-day windows around each refresh and examined whether Search and Google AI visibility moved together. This repository contains the data behind our findings, available for others to explore, analyse and build on.

## What's inside

Nine datasets are available in CSV and JSON formats, covering:

- Anonymized outcomes for 313 articles
- Search impressions, Google AI impressions, Search clicks and GA4 landing sessions
- Before-and-after comparisons over 28-day and 14-day windows
- Pre-refresh trends, missing observations and outlier analysis
- Seven refresh types, with article counts and median changes

The repository also includes our [methodology](docs/methodology.md), [data dictionary](docs/data_dictionary.md), [research findings](docs/findings.md), [limitations](docs/limitations.md) and Python scripts.

## What we found

| Measure | Before | After |
|---|---:|---:|
| Google Search impressions | 44,134 | 74,479 |
| Google AI impressions | 10,839 | 21,634 |
| Search clicks | 125 | 242 |
| GA4 landing sessions | 1,839 | 3,590 |

Across the 313 articles, 190 improved in both Search and AI, 30 improved in Search only, 29 improved in AI only and 64 improved in neither.

Explore the [refresh-type breakdowns](docs/refresh_types.md) to see which updates were recorded and how their outcomes varied. Articles can belong to more than one refresh type.

These results are observational and do not establish that the updates caused the changes. Google AI impressions overlap with the broader Google Search report, so the two should not be added together. See the [limitations](docs/limitations.md) for details about the study and the available data.

Read the full [Web3talez research](https://web3talez.com/research/does-fixing-old-content-actually).

## Using the data

Download the CSV or JSON files from [data/](data/) to explore the results. Start with `articles.csv` for article outcomes, `window_totals.csv` for the before-and-after figures and `refresh_type_summaries.csv` for refresh types.

To load the data, reproduce the published calculations and validate the files, use Python 3.9 or newer:

```sh
python3 scripts/load_dataset.py
python3 scripts/reproduce_findings.py
python3 scripts/validate_dataset.py
```

No additional packages or API keys are required.

## Citation and license

If you publish work using this dataset, please cite:

Web3talez (2026). *Content Refresh & AI Visibility Dataset*. Version 1.0.0.

The dataset compilation and documentation are licensed under CC BY 4.0, and the original scripts under MIT. Third-party rights remain with their respective owners.
