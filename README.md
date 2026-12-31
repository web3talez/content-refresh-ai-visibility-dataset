# Content Refresh & AI Visibility Dataset

Does improving an existing article help it become more visible in AI search? And when an article gains visibility in Google Search, does its AI visibility move in the same direction?

We explored these questions at Web3talez by comparing articles before and after documented content refreshes. The research followed 313 articles with complete Search and Google AI observations, using equal 28-day windows on either side of each refresh.

This repository contains a privacy-protected version of the data behind that research. We are sharing it so other researchers can check the published calculations, examine the limits of the comparison and build on the measurement approach.

## What's inside

Nine tables are available in both CSV and JSON:

- 313 randomly labelled articles, with the direction of their Search and AI changes
- Whole-cohort Search impressions, AI impressions, Search clicks and landing sessions
- The distribution of gains, losses and unchanged outcomes
- A shorter 14-day comparison
- AI visibility before the refresh, including an earlier comparison period
- A summary of missing AI histories
- A top-ten concentration and exclusion check
- Broad refresh-type summaries, with article counts and median changes

The files include our [methodology](docs/methodology.md), [data dictionary](docs/data_dictionary.md), [reproduced findings](docs/findings.md), [limitations](docs/limitations.md) and Python scripts for loading, validating and reproducing the released results.

## What we found

| Measure, across 313 articles | Before | After |
|---|---:|---:|
| Google Search impressions | 44,134 | 74,479 |
| Google AI impressions | 10,839 | 21,634 |
| Search clicks | 125 | 242 |
| Website landing sessions | 1,839 | 3,590 |

Of the 313 articles, 190 gained impressions in both Search and AI, 30 gained in Search only, 29 gained in AI only, and 64 improved in neither. Here, “only” means the other measure did not increase; it does not necessarily mean it fell.

The typical article gained much less than the totals might suggest. Median changes were 29 Search impressions and seven AI impressions. AI visibility was already increasing before the refreshes, and the ten highest-volume articles accounted for about 63.6% of AI impressions afterward.

These are observational results. They do not establish that the refreshes caused the changes or that a particular editing tactic works best. Google AI impressions overlap with the broader Google Web Search report, so the two totals must not be added together as independent reach. An impression is also not a visit or a conversion.

Read the [original Web3talez research](https://web3talez.com/research/does-fixing-old-content-actually) for the full account.

## Why the article table is deliberately small

Removing an article's name and URL is not enough to protect its identity. Unusual combinations of exact dates and performance figures can still make an article recognizable.

The public article table therefore contains only a new random label and its broad outcome group. Exact performance figures are retained in aggregate summaries, with no mapping back to individual articles. Original URLs, titles, identifiers, article-level refresh details, taxonomy, private source records and identifying breakdowns are excluded.

This means you can reproduce the published aggregate calculations and outcome counts from the released tables. You can also inspect [broad refresh-type summaries](docs/refresh_types.md), but their groups overlap and cannot establish the effect of any individual tactic. You cannot reconstruct individual traffic histories, rerun the original cluster bootstrap or identify articles. [Cleaning and disclosure decisions](docs/cleaning_report.md) explain the trade-off.

## Using the data

Python 3.9 or newer is enough. No API keys, extra packages or network access are needed:

```sh
python3 scripts/validate_dataset.py
python3 scripts/reproduce_findings.py
python3 scripts/load_dataset.py
```

To save a fresh reproduction outside the release files:

```sh
python3 scripts/reproduce_findings.py --output /tmp/content-refresh-findings.json
```

Start with `data/articles.csv` for outcome groups and `data/window_totals.csv` for the before-and-after counts. The paired JSON files contain the same records. The [file inventory](docs/file_inventory.json) and `SHA256SUMS` describe the published files.

## Citing this dataset

Web3talez (2026). *Content Refresh & AI Visibility Dataset*. Version 1.0.0.

Citation information is available in `CITATION.cff` and `dataset_metadata.json`. The authorized dataset compilation and documentation are licensed under CC BY 4.0. Original scripts are licensed under MIT. Third-party rights remain with their respective owners.
