"""Generate self-hosted GitHub profile SVGs. No third-party Python dependencies."""
from __future__ import annotations
import argparse, calendar, json, os, re, sys
from datetime import date, datetime, timezone, timedelta
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]
THEMES = {
 'dark': dict(bg='#101e2c', fg='#e9f0ec', muted='#a3bac8', line='#385269', accent='#9dd6dc', levels=['#22394b','#28566b','#347d8b','#56a9ae','#a3d9ce']),
 'light': dict(bg='#f4f2e9', fg='#10324c', muted='#465e6d', line='#b9c9c9', accent='#176d7b', levels=['#dfe5df','#b1d4d0','#75b4b3','#3b8f99','#176070'])
}
QUERY='''query($login:String!,$from:DateTime!,$to:DateTime!) {
 user(login:$login) { contributionsCollection(from:$from,to:$to) { contributionCalendar {
 totalContributions weeks { contributionDays { date weekday contributionCount } } } } }
}'''

def api(url, token, body=None):
    req=Request(url,headers={'Accept':'application/vnd.github+json','Authorization':f'Bearer {token}','User-Agent':'Janpa-Profile-Activity'},data=None if body is None else json.dumps(body).encode())
    if body is not None: req.add_header('Content-Type','application/json')
    with urlopen(req, timeout=35) as res: return json.load(res)

def fetch(login,token):
    end=datetime.now(timezone.utc).replace(microsecond=0); start=end-timedelta(days=364)
    response=api('https://api.github.com/graphql',token,{'query':QUERY,'variables':{'login':login,'from':start.isoformat(),'to':end.isoformat()}})
    if response.get('errors') or not response.get('data',{}).get('user'):
        raise RuntimeError('GitHub GraphQL returned an error or no user. Check token access and username.')
    cal=response['data']['user']['contributionsCollection']['contributionCalendar']
    repos=[]
    for page in range(1,101):
        batch=api(f'https://api.github.com/users/{quote(login,safe="")}/repos?type=owner&per_page=100&page={page}',token)
        if not isinstance(batch,list): raise RuntimeError('Unexpected repository response')
        repos+=batch
        if len(batch)<100: break
    else: raise RuntimeError('Repository pagination exceeded limit')
    projects=[r for r in repos if not r.get('private',True) and not r.get('fork',False) and r['name'].lower()!=login.lower() and r['owner']['login'].lower()==login.lower()]
    return {'calendar':cal,'projects':len(projects),'stars':sum(r['stargazers_count'] for r in projects),'updated':end.date().isoformat()}

def txt(x,y,s,size,color,weight='400',anchor='start',mono=False):
    return f'<text x="{x}" y="{y}" font-family="{"monospace" if mono else "Arial, sans-serif"}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'

def base(w,h,c,title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">', f'<title>{escape(title)}</title>',f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="9" fill="{c["bg"]}" stroke="{c["line"]}"/>']

def dashboard(data,c):
    days=[d for w in data['calendar']['weeks'] for d in w['contributionDays']] if data else []
    stats=[('Public projects',data['projects'] if data else None),('Project stars',data['stars'] if data else None),('Contributions',data['calendar']['totalContributions'] if data else None),('Active days',sum(d['contributionCount']>0 for d in days) if data else None)]
    title='Engineering activity. '+(', '.join(f'{label}: {v}' for label,v in stats) if data else 'Awaiting first workflow run.')
    p=base(1000,195,c,title)
    p+=[txt(26,31,'LIVE TELEMETRY / GITHUB',18,c['accent'],'700',mono=True),txt(974,31,('UTC  '+data['updated']) if data else 'AWAITING FIRST SYNC',15,c['muted'],anchor='end',mono=True),f'<path d="M26 47H974" stroke="{c["line"]}"/>']
    for i,(label,v) in enumerate(stats):
        x=26+i*244
        if i: p.append(f'<path d="M{x-12} 66V144" stroke="{c["line"]}"/>')
        p+=[txt(x,101,'--' if v is None else f'{v:,}',39,c['fg'],'700'),txt(x,132,label,18,c['muted'])]
    p.append(txt(26,174,'Projects: owned public, non-fork, excluding profile repo. Contributions: last 365 days.',15,c['muted']))
    return ''.join(p+['</svg>'])

def circuit(data,c):
    p=base(1000,245,c,'Contribution circuit. '+('Awaiting first workflow run.' if not data else f'{data["calendar"]["totalContributions"]} contributions in the last 365 days.'))
    p+=[txt(26,30,'CONTRIBUTION CIRCUIT / 365 DAYS',18,c['accent'],'700',mono=True),f'<path d="M26 44H974" stroke="{c["line"]}"/>']
    if not data:
        p += [txt(500,112,'AWAITING FIRST WORKFLOW RUN',23,c['fg'],'700','middle',True),txt(500,145,'Enable Actions, then run Refresh engineering telemetry.',18,c['muted'],anchor='middle')]
        return ''.join(p+['</svg>'])
    weeks=data['calendar']['weeks']; n=len(weeks)
    if not 1<=n<=54: raise ValueError('Invalid contribution calendar week count')
    values=[d['contributionCount'] for w in weeks for d in w['contributionDays']]
    peak=max(values,default=1) or 1; step=16; left=82; top=84; s=12
    previous=None; path=[]; last_label=-99
    for i,w in enumerate(weeks):
        x=left+i*step
        for d in w['contributionDays']:
            dt=date.fromisoformat(d['date']); day=(dt.weekday()+1)%7; count=d['contributionCount']; y=top+day*step
            if dt.month!=previous and i-last_label>=3:
                p.append(txt(x,72,calendar.month_abbr[dt.month],15,c['muted'])); previous=dt.month; last_label=i
            level=0 if not count else min(4,1+int(3*count/peak))
            p.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="2" fill="{c["levels"][level]}"><title>{dt.isoformat()}: {count}</title></rect>')
    for i,name in [(1,'Mon'),(3,'Wed'),(5,'Fri')]: p.append(txt(26,top+i*step+10,name,13,c['muted']))
    # Scan route along the top of the heatmap, not a claim of contributions.
    start=left; finish=left+(n-1)*step+s; y=top-2
    p.append(f'<style>@media (prefers-reduced-motion: reduce) {{ .scan {{ display:none; }} }}</style><g class="scan"><circle r="3.5" fill="{c["accent"]}"><animateMotion dur="12s" repeatCount="indefinite" path="M{start} {y} H{finish} V{top+6*step+16} H{start} Z"/></circle></g>')
    p.append(txt(26,225,f'{data["calendar"]["totalContributions"]:,} contributions / GitHub-visible calendar',15,c['muted']))
    p.append(txt(799,225,'Less',13,c['muted'],anchor='end'))
    for i,level in enumerate(c['levels']): p.append(f'<rect x="{809+i*18}" y="213" width="13" height="13" rx="2" fill="{level}"/>')
    p.append(txt(904,225,'More',13,c['muted']))
    return ''.join(p+['</svg>'])

def render(data,output):
    output.mkdir(parents=True,exist_ok=True)
    assets={}
    for theme,c in THEMES.items():
        assets[f'telemetry-{theme}.svg']=dashboard(data,c)
        assets[f'circuit-{theme}.svg']=circuit(data,c)
    for name,svg in assets.items():
        (output/name).write_text(svg+'\n',encoding='utf-8')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--login',default='Janpa-Nguyen'); p.add_argument('--output',type=Path,default=ROOT/'generated'); p.add_argument('--placeholder',action='store_true'); p.add_argument('--fixture',type=Path,help='Local test data only; use a separate --output directory'); args=p.parse_args()
    if args.placeholder and args.fixture: p.error('Choose only one input mode')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]{0,38}',args.login): p.error('Invalid GitHub username')
    if args.fixture and args.output.resolve()==(ROOT/'generated').resolve(): p.error('Fixture tests must use a separate output directory')
    try:
        if args.placeholder: data=None
        elif args.fixture: data=json.loads(args.fixture.read_text())
        else:
            token=os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
            if not token: raise RuntimeError('GH_TOKEN is required. Use the automatic workflow token.')
            data=fetch(args.login,token)
        render(data,args.output); print('Generated 4 profile images.')
    except (HTTPError,URLError,RuntimeError,KeyError,TypeError,ValueError) as e:
        print(f'Update failed; previous images retained. {e}',file=sys.stderr); return 1
    return 0

if __name__=='__main__': raise SystemExit(main())
