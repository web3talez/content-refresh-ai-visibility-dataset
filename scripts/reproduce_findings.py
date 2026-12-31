"""Reproduce released arithmetic from public sufficient statistics. Python 3.9+."""
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def table(name, root=ROOT):
    return json.loads((root / 'data' / (name + '.json')).read_text())


def percent(before, after):
    return None if before <= 0 else (after - before) / before * 100


def reproduce(root=ROOT):
    articles = table('articles', root)
    totals = table('window_totals', root)
    groups = Counter(r['movement_group'] for r in articles)
    main = {r['metric']: r for r in totals if r['window_days'] == 28}
    output = {
        'version':'1.0.0',
        'article_count':len(articles),
        'unique_anonymous_ids':len({r['article_id'] for r in articles}),
        'movement_groups':dict(sorted(groups.items())),
        'main_metrics':{},
        'scope':'Counts derive from anonymous outcomes; exact metric arithmetic derives from released whole-cohort inputs. Individual histories are withheld.'}
    for metric, row in main.items():
        output['main_metrics'][metric] = {
            'before':row['before'],'after':row['after'],
            'absolute_change':row['after']-row['before'],
            'relative_change_percent':percent(row['before'],row['after'])}
    output['search_ctr'] = {
        'before':main['search_clicks']['before']/main['search_impressions']['before'],
        'after':main['search_clicks']['after']/main['search_impressions']['after']}
    output['search_ctr']['change_percentage_points']=(output['search_ctr']['after']-output['search_ctr']['before'])*100
    periods = {r['period']:r['ai_impressions']for r in table('ai_relative_period_totals',root)}
    output['ai_pretrend']={'earlier_before':periods['earlier_before'],'immediate_before':periods['immediate_before'],
        'relative_change_percent':percent(periods['earlier_before'],periods['immediate_before']),
        'direction_counts':{r['direction']:r['article_count']for r in table('ai_pretrend_directions',root)}}
    missing = {r['history_status']:r for r in table('ai_missingness',root)}
    output['ai_missingness']={
        'observed_articles':missing['observed_complete']['article_count'],
        'unknown_empty_histories':missing['empty_export_unknown']['article_count'],
        'eligible_articles':missing['observed_complete']['eligible_articles'],
        'unknown_share':missing['empty_export_unknown']['article_count']/missing['empty_export_unknown']['eligible_articles']}
    concentration=table('ai_concentration',root)[0]
    output['top_ten_ai_after_share']=concentration['highest_volume_after_impressions']/concentration['cohort_after_impressions']
    outlier=table('ai_outlier_summary',root)[0]
    output['excluding_ten_highest_after_ai']={**outlier,
        'relative_change_percent':percent(outlier['before_ai_impressions'],outlier['after_ai_impressions'])}
    output['fourteen_day_metrics']=[{**r,'absolute_change':r['after']-r['before'],
        'relative_change_percent':percent(r['before'],r['after'])}for r in totals if r['window_days']==14]
    output['preserved_distributions']=table('metric_distributions',root)
    output['preserved_refresh_type_summaries']=table('refresh_type_summaries',root)
    output['interpretation']='Observational association only. Google Web Search and Google AI impressions overlap; do not add them as independent reach.'
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,help='Write a JSON result outside the release to preserve checksums.')
    args=parser.parse_args()
    result=reproduce()
    text=json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+'\n'
    if args.output:
        target=args.output.resolve()
        if ROOT==target or ROOT in target.parents:
            parser.error('Choose an output path outside the release folder.')
        target.write_text(text)
    else:
        print(text,end='')


if __name__=='__main__':main()
