# Reproduced findings

## Main comparison: 313 articles, equal 28-day windows

| Metric | Before | After | Absolute change | Relative change |
|---|---:|---:|---:|---:|
| Search impressions | 44,134 | 74,479 | +30,345 | +68.8% |
| Google AI impressions | 10,839 | 21,634 | +10,795 | +99.6% |
| Search clicks | 125 | 242 | +117 | +93.6% |
| Landing sessions | 1,839 | 3,590 | +1,751 | +95.2% |

Search CTR, calculated from aggregate clicks and impressions, was approximately 0.2832% before and 0.3249% after: a gain of approximately 0.0417 percentage points. An impression, click and session are different measures. Google AI impressions overlap the broader Web Search report; the two impression totals must not be added together.

## Outcome groups

| Outcome | Articles | Share of 313 |
|---|---:|---:|
| Both Search and AI improved | 190 | 60.7% |
| Search only improved | 30 | 9.6% |
| AI only improved | 29 | 9.3% |
| Neither improved | 64 | 20.4% |

“Improved” means a positive impression change. “Only” means the other measure was unchanged or declined. These groups are counted directly from the anonymous article records.

The source distributions record 220 Search impression gains, 83 declines and 10 unchanged outcomes. AI impression outcomes were 219 gains, 39 declines and 55 unchanged. Median changes were +29 Search impressions and +7 AI impressions. The public release preserves these median summaries without releasing their underlying article-level numeric histories.

## Earlier AI trend

AI impressions rose from 8,698 in days −56 to −29 to 10,839 in days −28 to −1, an increase of about 24.6% before the refresh. Pretrend changes were positive for 103 articles, negative for 95 and unchanged for 115.

The subsequent total was 21,634. The larger later increase does not isolate the effect of the refresh from momentum or other factors.

## Missing histories

Of 406 calendar-eligible AI histories, 313 were complete and 93 were empty: approximately 22.9% missing. Empty means unknown, not zero. Median baseline Search impressions were 22 for complete histories and zero for empty-history articles. The observed sample therefore differs systematically from the missing group.

## Concentration and one broad exclusion check

The ten articles with the highest after-period AI volume contributed 13,762 of 21,634 impressions, or about 63.6%. Excluding those ten leaves 303 articles, with 1,740 before-period and 7,872 after-period AI impressions: about 352.4% growth from a much smaller baseline. Their median change was +6 impressions.

The larger percentage after excluding high-volume articles is a denominator effect, not evidence that low-volume articles received more absolute exposure. No article membership, individual ranking or narrow outcome complement is released.

## Shorter windows

Over equal 14-day windows, Search impressions rose from 21,511 to 38,362 (+78.3%), AI impressions from 5,949 to 9,369 (+57.5%), and Search clicks from 54 to 101 (+87.0%). Median Search and AI impression changes were +4 and +1. This is a different comparison window for the same cohort, not an additional independent sample.

## Refresh types

The [refresh-type table](refresh_types.md) preserves broad article counts and median changes. These overlapping summaries describe what was recorded, not which individual tactic caused a result. They cannot be ranked as controlled treatment effects.

## How these results are reproduced

Run `python3 scripts/reproduce_findings.py`. The script counts the 313 anonymous outcomes and calculates changes, CTR and shares from released aggregate inputs. The saved output is [reproduced_findings.json](reproduced_findings.json).

Published medians and type summaries are precomputed statistics checked privately against source evidence. The public scripts do not recover private article values, rebuild original cluster intervals or independently select the source outliers. The design is observational and does not establish causation.
