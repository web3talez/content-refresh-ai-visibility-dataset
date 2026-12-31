"""Validate public schemas, mirrors, integrity and released findings offline."""
import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode=True
from reproduce_findings import reproduce

ROOT=Path(__file__).resolve().parents[1]
SCHEMAS={
 'articles':{'article_id':str,'movement_group':str},
 'window_totals':{'window_days':int,'metric':str,'article_count':int,'before':int,'after':int,'unit':str},
 'metric_distributions':{'window_days':int,'metric':str,'article_count':int,'median_change':float,'improved_articles':int,'declined_articles':int,'unchanged_articles':int},
 'ai_relative_period_totals':{'period':str,'start_day':int,'end_day':int,'article_count':int,'ai_impressions':int},
 'ai_pretrend_directions':{'direction':str,'article_count':int,'denominator':int},
 'ai_missingness':{'history_status':str,'article_count':int,'eligible_articles':int,'median_before_search_impressions':float},
 'ai_outlier_summary':{'rule':str,'retained_articles':int,'excluded_articles':int,'before_ai_impressions':int,'after_ai_impressions':int,'median_change':float},
 'ai_concentration':{'highest_volume_articles':int,'cohort_articles':int,'highest_volume_after_impressions':int,'cohort_after_impressions':int},
 'refresh_type_summaries':{'refresh_type':str,'window_days':int,'article_count':int,'median_search_impression_change':float,'median_ai_impression_change':float}}
COUNTS={'articles':313,'window_totals':7,'metric_distributions':6,'ai_relative_period_totals':3,
        'ai_pretrend_directions':3,'ai_missingness':2,'ai_outlier_summary':1,'ai_concentration':1,'refresh_type_summaries':7}


def validate(root=ROOT):
    checks=[]
    def check(name, condition):
        checks.append({'check':name,'passed':bool(condition)})
    tables={}
    expected_data={name+extension for name in SCHEMAS for extension in ['.csv','.json']}
    check('Exact allowlisted data inventory',{p.name for p in(root/'data').iterdir()}==expected_data)
    for name,schema in SCHEMAS.items():
        records=json.loads((root/'data'/(name+'.json')).read_text())
        with(root/'data'/(name+'.csv')).open(newline='')as h:
            reader=csv.DictReader(h);header=reader.fieldnames;csv_records=list(reader)
        check(name+': exact schema',header==list(schema) and all(list(r)==list(schema) for r in records))
        check(name+': expected row count',len(records)==len(csv_records)==COUNTS[name])
        converted=[]
        for row in csv_records:
            converted.append({k:convert(row[k])for k,convert in schema.items()})
        check(name+': CSV and JSON agree',converted==records)
        check(name+': finite numeric values',all(not isinstance(v,(int,float))or not isinstance(v,bool) and math.isfinite(v)for r in records for v in r.values()))
        tables[name]=records
    articles=tables['articles'];allowed={'both_improved','search_only_improved','ai_only_improved','neither_improved'}
    check('Random anonymous label shape',all(re.fullmatch(r'article_[0-9a-f]{20}',r['article_id'])for r in articles))
    check('Unique anonymous article count',len({r['article_id']for r in articles})==313)
    check('Only broad outcome labels',all(r['movement_group']in allowed for r in articles))
    groups=Counter(r['movement_group']for r in articles)
    check('Requested four-way counts',groups=={'both_improved':190,'search_only_improved':30,'ai_only_improved':29,'neither_improved':64})
    check('Minimum broad outcome group size',min(groups.values())>=29)
    check('No row-level performance or date fields',list(SCHEMAS['articles'])==['article_id','movement_group'])
    result=reproduce(root)
    expected={'search_impressions':(44134,74479),'ai_impressions':(10839,21634),
              'search_clicks':(125,242),'landing_sessions':(1839,3590)}
    for key,(before,after)in expected.items():
        r=result['main_metrics'][key]
        check(key+': published totals',(r['before'],r['after'])==(before,after))
    check('Cohort scope and units',all(r['article_count']==313 and r['window_days']in(14,28) and r['unit']in('impressions','clicks','sessions') and r['before']>=0 and r['after']>=0 for r in tables['window_totals']))
    check('Unique total metric/window keys',len({(r['metric'],r['window_days'])for r in tables['window_totals']})==7)
    check('Exact distribution metric/window keys',{(r['metric'],r['window_days'])for r in tables['metric_distributions']}=={(m,w)for m in ['search_impressions','search_clicks','ai_impressions']for w in [14,28]})
    check('Distribution denominators',all(r['improved_articles']+r['declined_articles']+r['unchanged_articles']==r['article_count']==313 for r in tables['metric_distributions']))
    check('Distribution directional consistency',next(r for r in tables['metric_distributions']if r['metric']=='search_impressions'and r['window_days']==28)['improved_articles']==groups['both_improved']+groups['search_only_improved'] and next(r for r in tables['metric_distributions']if r['metric']=='ai_impressions'and r['window_days']==28)['improved_articles']==groups['both_improved']+groups['ai_only_improved'])
    check('Pretrend original totals',(result['ai_pretrend']['earlier_before'],result['ai_pretrend']['immediate_before'])==(8698,10839))
    check('Pretrend directions',result['ai_pretrend']['direction_counts']=={'increased':103,'decreased':95,'unchanged':115})
    check('Exact relative windows',[(r['start_day'],r['end_day'])for r in tables['ai_relative_period_totals']]==[(-56,-29),(-28,-1),(1,28)])
    check('Relative periods match main totals',[(r['period'],r['article_count'],r['ai_impressions'])for r in tables['ai_relative_period_totals']]==[('earlier_before',313,8698),('immediate_before',313,10839),('after',313,21634)])
    check('Missingness is not zero-filled',(result['ai_missingness']['observed_articles'],result['ai_missingness']['unknown_empty_histories'],result['ai_missingness']['eligible_articles'])==(313,93,406) and all('ai_impressions'not in r for r in tables['ai_missingness']))
    check('Missingness medians preserved',{r['history_status']:r['median_before_search_impressions']for r in tables['ai_missingness']}=={'observed_complete':22,'empty_export_unknown':0})
    check('Single broad outlier cut',len(tables['ai_outlier_summary'])==1 and tables['ai_outlier_summary'][0]=={'rule':'exclude_ten_highest_after_ai','retained_articles':303,'excluded_articles':10,'before_ai_impressions':1740,'after_ai_impressions':7872,'median_change':6.0})
    c=tables['ai_concentration'][0]
    check('Concentration aggregate reconciliation',c=={'highest_volume_articles':10,'cohort_articles':313,'highest_volume_after_impressions':13762,'cohort_after_impressions':21634} and c['highest_volume_after_impressions']+tables['ai_outlier_summary'][0]['after_ai_impressions']==21634)
    check('Source medians preserved',next(r for r in tables['metric_distributions']if r['metric']=='search_impressions'and r['window_days']==28)['median_change']==29 and next(r for r in tables['metric_distributions']if r['metric']=='ai_impressions'and r['window_days']==28)['median_change']==7)
    check('Search CTR uses aggregate denominators',math.isclose(result['search_ctr']['before'],125/44134)and math.isclose(result['search_ctr']['after'],242/74479))
    check('Shorter-window totals',{r['metric']:(r['before'],r['after'])for r in result['fourteen_day_metrics']}=={'search_impressions':(21511,38362),'ai_impressions':(5949,9369),'search_clicks':(54,101)})
    expected_types={'Content rewrite':(284,27,7),'Descriptions and metadata':(296,31.5,7),'Titles and headings':(263,25,6),'Internal links':(265,24,6),'Structured data':(307,31,7),'Images':(22,42.5,6.5),'Technical and URL settings':(14,21.5,5)}
    check('Broad refresh types match verified statistics',{r['refresh_type']:(r['article_count'],r['median_search_impression_change'],r['median_ai_impression_change'])for r in tables['refresh_type_summaries']}==expected_types)
    check('Refresh type group and complement protection',all(r['article_count']>=10 and 313-r['article_count']>=5 and r['window_days']==28 for r in tables['refresh_type_summaries']))
    inventory=json.loads((root/'docs/file_inventory.json').read_text())
    excluded={'docs/file_inventory.json','SHA256SUMS'}
    actual={p.relative_to(root).as_posix()for p in root.rglob('*')if p.is_file()and not set(p.relative_to(root).parts)&{'.git','__pycache__'}}
    records=inventory['files']
    check('Manifest inventory covers release',set(r['path']for r in records)==actual-excluded)
    check('Manifest sizes and hashes',all((root/r['path']).stat().st_size==r['bytes']and hashlib.sha256((root/r['path']).read_bytes()).hexdigest()==r['sha256']for r in records))
    sums={line.split('  ',1)[1]:line.split('  ',1)[0]for line in(root/'SHA256SUMS').read_text().splitlines()}
    check('Checksums cover all non-self files',set(sums)==actual-{'SHA256SUMS'})
    check('All checksums match',all(hashlib.sha256((root/name).read_bytes()).hexdigest()==digest for name,digest in sums.items()))
    check('No symlinks',not any(p.is_symlink()for p in root.rglob('*')if'.git'not in p.parts))
    return {'passed':sum(c['passed']for c in checks),'failed':sum(not c['passed']for c in checks),'checks':checks,
            'scope':'Public integrity, schema and arithmetic checks. Privacy/source review and original daily-data reconciliation were separate pre-publication steps.'}


if __name__=='__main__':
    try:
        result=validate();print(json.dumps(result,indent=2));sys.exit(1 if result['failed']else 0)
    except (AssertionError,ValueError,KeyError,OSError)as error:
        print(json.dumps({'error':str(error)}));sys.exit(2)
