# Data dictionary

All nine logical tables have equivalent CSV and JSON files in `data/`. CSV has a header and no index column. JSON contains an array of objects. Counts are integers; medians may be fractional. No missing AI history is represented as a zero impression count. Text is UTF-8.

## articles

313 rows, one per observed article. Primary key: `article_id`.

| Field | Meaning |
|---|---|
| article_id | New random public label; no encoding of the original key, date or order |
| movement_group | One of both_improved, search_only_improved, ai_only_improved, neither_improved |

Improvement means after-period impressions are strictly greater than before-period impressions over the main 28-day windows. “Only” means the other system did not improve. The four groups are mutually exclusive and exhaustive. These labels do not establish causal effects.

No other table exposes article membership. There is no public join to identities, exact performance figures, refresh types or outlier selection. The remaining tables describe cohorts, not individual articles.

## window_totals

Seven rows. Key: (`window_days`, `metric`).

| Field | Meaning |
|---|---|
| window_days | 28 for the main comparison or 14 for the shorter sensitivity |
| metric | search_impressions, ai_impressions, search_clicks or landing_sessions |
| article_count | 313, the shared observed cohort |
| before / after | Sum of the metric over each article's corresponding relative window |
| unit | impressions, clicks or sessions |

Landing sessions are supplied for the 28-day comparison only. No shorter-window session total is invented. Search and AI impressions overlap in reporting scope and must not be added as independent reach.

## metric_distributions

Six rows: Search impressions, Search clicks and AI impressions for both window lengths. Key: (`window_days`, `metric`).

| Field | Meaning |
|---|---|
| window_days / metric / article_count | Same definitions as window_totals |
| median_change | Median of article-level `after − before` values, calculated privately before minimization |
| improved_articles | Number with a positive change |
| declined_articles | Number with a negative change |
| unchanged_articles | Number with a zero change |

The three direction counts sum to 313 within each row. Medians cannot be reconstructed from the public two-column article table; they are preserved source statistics. Do not join these rows to articles as if they contained article-level values.

## ai_relative_period_totals

Three rows. Key: `period`.

| Field | Meaning |
|---|---|
| period | earlier_before, immediate_before or after |
| start_day / end_day | Inclusive calendar-day offsets relative to refresh day; no original date |
| article_count | 313 articles with complete coverage for each relative period |
| ai_impressions | Sum across the cohort for that relative period |

Periods are −56 to −29, −28 to −1 and +1 to +28. Day zero is excluded. Different articles' windows need not share calendar dates.

## ai_pretrend_directions

Three rows. Key: `direction`.

`direction` is increased, decreased or unchanged, comparing immediate-before AI impressions with the earlier-before period. `article_count` is the number in that direction and `denominator` is 313. The rows sum to 313. No row-level pretrend label is exposed.

## ai_missingness

Two rows. Key: `history_status`.

| Field | Meaning |
|---|---|
| history_status | observed_complete or empty_export_unknown |
| article_count | Articles in that status, 313 or 93 |
| eligible_articles | 406 calendar-eligible articles |
| median_before_search_impressions | Whole-group median of baseline Search impressions |

An empty export is missing evidence. It is not an article with confirmed zero AI impressions. Median baseline Search impressions of zero in that group concerns Search, not an imputed AI observation.

## ai_outlier_summary

One row. Key: `rule`, fixed as exclude_ten_highest_after_ai.

`retained_articles` is 303 and `excluded_articles` is 10. `before_ai_impressions` and `after_ai_impressions` are sums for the retained sample. `median_change` is its privately calculated median article-level AI change. Original ranking identities and success counts are withheld. The public data supports arithmetic on this summary, not independent selection of the original top ten.

## ai_concentration

One row. `highest_volume_articles` is 10 and `cohort_articles` is 313. `highest_volume_after_impressions` is the combined post-window total for those ten articles; `cohort_after_impressions` is the total for all 313. Their ratio is the concentration share. The selected group corresponds to the single exclusion rule above, without revealing memberships or individual rankings.

## refresh_type_summaries

Seven rows. Key: `refresh_type`.

| Field | Meaning |
|---|---|
| refresh_type | Generalized human-readable type, defined below |
| window_days | 28, the main comparison |
| article_count | Articles whose documented refresh included the type |
| median_search_impression_change | Within-type median article-level Search impression change |
| median_ai_impression_change | Within-type median article-level AI impression change |

Types describe content rewrites; descriptions/metadata; titles/headings; internal links; structured data; images; or technical/URL settings. They are overlapping marginal groups. A single article may appear in several counts, so those counts must not be summed. Original memberships, exact combinations, group sums, success rates and identifying internal labels are withheld.

These medians are descriptive source statistics, not independent tactic-effect estimates or medians recomputable from public article rows. See [refresh-type interpretation](refresh_types.md).

## Documentation and derived findings

`docs/reproduced_findings.json` is the saved output of the public reproduction script. Its changes, CTRs and shares derive from the released aggregate inputs; its preserved medians and refresh summaries remain precomputed statistics. It must not be treated as a new independent source or added to the input tables as extra observations.
