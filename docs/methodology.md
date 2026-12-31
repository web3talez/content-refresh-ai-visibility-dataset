# Methodology

## Research question and design

The study examined whether Search and Google generative-search visibility changed around documented article refreshes, and whether those changes moved together. The underlying research is a 2026 historical snapshot. Exact article and refresh dates are withheld from this public release.

For each article, the main comparison covers calendar days −28 to −1 and +1 to +28 relative to its refresh. Day zero is excluded. The shorter comparison uses −14 to −1 and +1 to +14. Earlier AI trends compare −56 to −29 with −28 to −1. All 313 observed articles have complete AI coverage for these relative windows.

The source retained a calendar date for some refreshes without a reliable timezone. Calendar reports from different systems should not be interpreted as precisely synchronized event-time measurements.

## Cohort selection

The validated Search sample contained 407 distinct articles after excluding overlapping or repeated refresh events. Of these, 406 were calendar-eligible for the available AI collection. There were 313 complete AI histories and 93 empty exports. Only the 313 observed articles form the shared main cohort.

Empty AI exports do not establish zero visibility. The missing histories disproportionately concerned articles with lower baseline Search visibility. Results for the observed cohort must not be generalized to every refreshed article.

## Metric definitions

- Search impressions and clicks come from Google Search Console's Web Search report.
- AI impressions come from the dedicated Google generative-search report. Its coverage overlaps the broader Web Search report. Keep the measures distinct and do not sum them as independent reach.
- Landing sessions come from Google Analytics 4 and represent recorded landing activity, not unique people or conversions.
- An improvement means a strictly positive change in impressions for the relevant system. Zero and negative changes are both “not improved.”
- Relative change is `(after − before) / before × 100`, only for a positive baseline. CTR is total clicks divided by total impressions, not the average of article CTRs.

## Source-grain validation

The final analysis used daily article totals for Search, excluding country/device detail rows that would otherwise duplicate activity. A preliminary analysis mixed these grains and overstated some outcomes. The integrated analysis corrected that issue without overwriting the earlier evidence.

For this publication, all eight main metric values and six shorter-window values for every shared article were independently reconciled to the appropriate daily totals: 4,382 checks. Duplicate daily records at the selected grain were also checked. Public scripts are newly written and do not contain the private collection logic or source locations.

## Pretrends, concentration and uncertainty

Whole-cohort AI impressions for the earlier, immediate-before and after windows are retained. The broad pretrend direction counts are also retained. They demonstrate that visibility was already moving before the refreshes.

The public outlier check excludes the ten articles with the most post-window AI impressions. The remaining 303 articles are summarized without identifying which articles were excluded. A matching top-ten concentration summary is retained. Other overlapping cuts and single-article concentration records are withheld to limit disclosure through differencing.

The original analysis used article medians and direction counts alongside totals because the data is highly skewed. It also used cluster bootstrap intervals based on related-language article families and descriptive rank correlations. Identifying memberships and individual values are not released, so those intervals and correlations cannot be rerun from this public package and are not presented as newly reproduced results here.

## Control-group boundary

The broader source research contained exploratory matched Search comparisons. Controls had no documented refresh, but incomplete histories could not establish that they were unchanged; subject-matter matching was weak. No credible non-refresh AI control histories were available. Control records and identifying matching dimensions are not distributed here. This release supports descriptive before-and-after analysis, not a causal estimate.

## Broad refresh-type summaries

Seven generalized types retain only their article counts and median Search/AI impression changes over the main 28-day windows. Their memberships overlap. No article-level flags, exact combinations, group sums, success rates or narrow complements are released. Counts and medians were recomputed privately and reconciled to the source summaries. They describe the recorded work and observed outcomes; they do not isolate the effect of a tactic. See [refresh types](refresh_types.md).

## Public reproducibility

Random public labels preserve one record per observed article and the four broad outcome groups. Exact values appear only in aggregate source tables. Public scripts count article groups and recalculate changes, ratios and shares from those released inputs.

The 313 source articles and every retained value were checked privately before minimization. Public users can reproduce the released arithmetic, not independently recover the original daily evidence or verify each article's assignment. This is a deliberate privacy boundary, not a synthetic reconstruction of missing data.
