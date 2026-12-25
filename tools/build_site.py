"""Build the public-safe reading site from the reviewed Markdown and catalog.

Only explicit sources are published. Operational files and private launch drafts
are never discovered recursively or copied into the public site.
"""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit
import argparse,csv,io,json,math,posixpath,re,shutil
import markdown
ROOT=Path(__file__).resolve().parents[1]
REPO='https://github.com/the-vibe-dev/threathive-research'
CASES=[
 ('arm-loader','Malware','One loader. Ten binaries.','Eleven exact child requests led to ten complete ELFs and architecture-matched contained starts.'),
 ('wannacry-cargo','Malware','Different wrappers, convergent cargo','Windows DLL resource lineage connected different physical archives to a shared logical inventory.'),
 ('php-archive-portal','Web attacks','Three archives. One PHP payload.','Changing ZIP names, an identical PHP member, and a callback that did not prove a remote fetch.'),
 ('ssh-propagation','Malware','After the scanner found a local success','A controlled authentication fixture exposed exact self-transfer and an execution request.'),
 ('wifi-loader','Web attacks','A downloader hidden in a Wi-Fi setting','A complete request revealed intended architecture selection; child retrieval remained unobserved.'),
 ('elf-fragments','Malware','New hashes. Incomplete captures.','Two retained ELF fragments matched exact prefixes of an older parent artifact.'),
 ('sharepoint-toolpane','Web attacks','When a short read changed the lab','A 4 KB capture led to a completeness-aware reader and a carefully bounded historical finding.'),
 ('agent-workspace','AI research','Protocol use is not AI identity','MCP tools, synthetic A2A tasks, and the evidence needed to distinguish visitors from controls.'),
]
CHAPTERS=[
 ('architecture','Architecture','Follow public observations through collection, evidence, isolated analysis and publication.'),
 ('containment','Containment & recovery','Separate collection from execution, preserve source addresses, and recover with evidence intact.'),
 ('evidence','Evidence & provenance','Understand why byte identity, transfer completeness and causal attribution are independent.'),
 ('automation','Automation & reliability','Immutable runners, verified exports, bounded retries and preserved failure receipts.'),
 ('detection','Cases & detection','Connect observations over time without promoting a candidate into a confirmed finding.'),
 ('publishing','Publishing & AI research','Keep public projections, provider context and synthetic interactions within their evidence limits.'),
]
ROUTES={'README.md':'','investigations/README.md':'investigations/','system/README.md':'system/','samples/README.md':'samples/','examples/README.md':'examples/','assets/README.md':'gallery/','REVIEW.md':'methodology/','NOTICE.md':'about/'}
ROUTES.update({f'investigations/{s}.md':f'investigations/{s}/' for s,*_ in CASES})
ROUTES.update({f'system/{s}.md':f'system/{s}/' for s,*_ in CHAPTERS})
ARROW='<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6"/></svg>'

def slug_text(text):return re.sub('<[^>]+>','',text)

def build(output:Path,base='/threathive-research/'):
    if not base.startswith('/') or not base.endswith('/') or '..' in base:raise ValueError('base must be a safe absolute path ending in /')
    output.mkdir(parents=True,exist_ok=True)
    def url(path=''):return base+path.lstrip('/')
    def put(path,text):
        p=output/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
    def link(path,text,cls=''):return f'<a class="{cls}" href="{url(path)}">{text}</a>'
    def shell(title,body,section='',desc='',article=False,item_name='results'):
        nav=''.join(f'<a href="{url(path)}"'+(' aria-current="page"' if section==key else '')+f'>{label}</a>' for path,key,label in [('', 'home','Overview'),('investigations/','investigations','Investigations'),('system/','system','System'),('samples/','samples','Samples')])
        return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(desc,quote=True)}"><meta name="theme-color" content="#17313d"><title>{escape(title)} · ThreatHive Research</title><link rel="icon" href="{url('assets/thumb.png')}"><link rel="stylesheet" href="{url('assets/site.css')}"><script src="{url('assets/site.js')}" defer></script></head><body class="{'article-bg' if article else ''}" data-item-name="{item_name}"><a class="skip" href="#main">Skip to content</a>{'<div class="reading-progress" aria-hidden="true"></div>' if article else ''}<header class="header"><div class="header-inner"><a class="brand" href="{url()}"><img src="{url('assets/thumb.png')}" alt="" width="44" height="44"><span><b>THREATHIVE</b><small>Research</small></span></a><button class="menu-button" aria-expanded="false" aria-controls="navigation">Menu</button><nav class="nav" id="navigation" aria-label="Primary">{nav}</nav><a class="external" href="https://research.sechive.ai/">Live research {ARROW}</a></div></header><main id="main">{body}</main><footer class="footer"><div class="container footer-inner"><span><strong>ThreatHive</strong> · Evidence first. Claims bounded.</span><div>{link('methodology/','Methodology')}{link('examples/','Code examples')}{link('about/','About')}<a href="{REPO}">GitHub</a></div></div></footer></body></html>'''
    def page(route,title,body,**kwargs):put(route+'index.html',shell(title,body,**kwargs))
    def intro(title,summary):return f'<div class="intro"><h1>{title}</h1><p>{summary}</p></div>'
    def band():return f'<section class="band"><div><h2>Understand the system behind the findings.</h2><p>Six chapters on collection, containment, evidence and engineering.</p></div>{link("system/","Explore system design "+ARROW,"text-link")}</section>'
    def chain():return '<div class="chain" aria-label="Historical ARM loader evidence chain"><div><strong>11</strong><span>exact child requests</span></div><div><strong>10</strong><span>unique, complete ELFs</span></div><div><strong>10</strong><span>contained application starts</span></div></div>'
    def read_time(path):return max(1,math.ceil(len((ROOT/path).read_text().split())/210))
    def entry(i,slug,category,title,description,chapter=False):
        folder='system' if chapter else 'investigations';body=re.sub(r'<!-- repo-nav:start -->.*?<!-- repo-nav:end -->', '', (ROOT/f'{folder}/{slug}.md').read_text(), flags=re.S);search=escape((title+' '+description+' '+body).lower(),quote=True)
        return f'<a class="entry" data-item data-category="{escape(category)}" data-search-text="{search}" href="{url(folder+"/"+slug+"/")}"><span class="number">{i:02}</span><div><h3>{title}</h3><p>{description}</p><div class="meta"><span>{category}</span><span>{read_time(f"{folder}/{slug}.md")} min read</span></div></div>{ARROW}</a>'
    def featured():return f'<section class="feature"><div><h2>One loader. Ten binaries.</h2><p>Eleven exact child requests yielded ten unique, complete ELFs. Architecture-matched experiments established contained starts, with explicit limits on what those observations prove.</p>{link("investigations/arm-loader/","Read the investigation "+ARROW,"text-link")}</div>{chain()}</section>'
    page('', 'Evidence-led malware research',f'''<div class="container"><section class="hero"><div><h1>The internet knocked.<br>We kept the evidence.</h1><p>A research portfolio connecting public observations to isolated malware analysis, engineering decisions, and findings you can inspect.</p><div class="actions">{link('investigations/','Explore investigations '+ARROW,'button')}{link('system/','Meet the system','text-link')}</div></div><div class="hero-media"><img src="{url('assets/architecture.svg')}" alt="Public sources flow through isolated collection, verified evidence, approved analysis and reviewed publication" width="900" height="535"></div></section><div class="stats"><div><b>8</b><span>investigations</span></div><div><b>6</b><span>system chapters</span></div><div><b>24</b><span>reviewed artifact identities</span></div></div><section class="section"><div class="section-heading"><h2>Start with the evidence.</h2>{link('investigations/','View all investigations '+ARROW,'text-link')}</div>{featured()}{entry(2,*CASES[2])}{entry(3,*CASES[6])}</section>{band()}<section class="section"><div class="section-heading"><h2>A research practice you can inspect.</h2></div><p class="lead">Hash-bound sources. Complete and incomplete captures kept distinct. Controlled experiments labeled. Negative results preserved.</p><div class="subnav">{link('methodology/','How to read the findings '+ARROW)}{link('samples/','Browse sample identities '+ARROW)}{link('gallery/','See the public interface '+ARROW)}</div></section></div>''',section='home',desc='ThreatHive: evidence-led investigations, isolated malware analysis and the engineering behind the research.')
    controls='<div class="toolbar js-only"><label for="case-search" class="sr-only">Search investigations</label><input class="search" id="case-search" type="search" placeholder="Search investigations" data-search></div><div class="tabs js-only" role="group" aria-label="Filter investigations">'+''.join(f'<button data-filter="{value}" aria-pressed="{str(value=="all").lower()}">{label}</button>' for value,label in [('all','All investigations'),('Malware','Malware'),('Web attacks','Web attacks'),('AI research','AI research')])+'</div>'
    entries=''.join(entry(i,*row) for i,row in enumerate(CASES,1))
    page('investigations/','Investigations',f'<div class="container">{intro("Follow the evidence.","Eight investigations. From the first retained request to the limits of what we can prove.")}{controls}{featured()}<section class="section"><h2>The investigation library</h2><p class="result-count js-only" data-count aria-live="polite"></p>{entries}<p class="empty" data-empty hidden>No investigations match. Try another search or choose All investigations.</p></section>{band()}</div>',section='investigations',desc='Browse eight evidence-led malware, web attack and AI-workspace investigations.',item_name='investigations')
    page('system/','System design',f'<div class="container">{intro("The system behind the research.","Four collection sensors. Isolated execution lanes. One principle: preserve the evidence before interpreting it.")}<div class="chapter-list">'+''.join(entry(i,s,'System design',t,d,True) for i,(s,t,d) in enumerate(CHAPTERS,1))+f'</div><section class="band"><div><h2>Small controls. Explicit boundaries.</h2><p>Explore the offline examples behind evidence handling and reporting.</p></div>{link("examples/","Read the code examples "+ARROW,"text-link")}</section></div>',section='system',desc='Explore ThreatHive architecture, containment, provenance, automation, detection and publication.')
    class Rewrite(HTMLParser):
        def __init__(self,source):super().__init__(convert_charrefs=False);self.source=source;self.parts=[]
        def address(self,value):
            u=urlsplit(value)
            if u.scheme or u.netloc or value.startswith('#'):return value
            target=posixpath.normpath(posixpath.join(posixpath.dirname(self.source),u.path))
            if target in ROUTES:dest=url(ROUTES[target])
            elif target.endswith('.md'):dest=REPO+'/blob/main/'+target
            else:dest=url(target)
            return dest+('?' + u.query if u.query else '')+('#'+u.fragment if u.fragment else '')
        def handle_starttag(self,tag,attrs):
            attrs=[(k,self.address(v) if k in ('href','src') and v else v) for k,v in attrs]
            if tag=='table':self.parts.append('<div class="table-wrap" tabindex="0" role="region" aria-label="Evidence table, scroll horizontally on small screens">')
            self.parts.append('<'+tag+''.join(' '+k+(f'="{escape(v,quote=True)}"' if v is not None else '') for k,v in attrs)+'>')
        def handle_endtag(self,tag):self.parts.append('</'+tag+'>');self.parts.append('</div>' if tag=='table' else '')
        def handle_data(self,data):self.parts.append(data)
        def handle_entityref(self,name):self.parts.append('&'+name+';')
        def handle_charref(self,name):self.parts.append('&#'+name+';')
    def render(text,source):
        md=markdown.Markdown(extensions=['tables','fenced_code','toc','sane_lists']);raw=md.convert(text);parser=Rewrite(source);parser.feed(raw)
        return ''.join(parser.parts),md.toc_tokens
    for folder,rows in [('investigations',CASES),('system',CHAPTERS)]:
        for idx,row in enumerate(rows):
            slug=row[0];category=row[1] if folder=='investigations' else 'System design';desc=row[-1];src=f'{folder}/{slug}.md';text=re.sub(r'<!-- repo-nav:start -->.*?<!-- repo-nav:end -->', '', (ROOT/src).read_text(), flags=re.S);title=text.splitlines()[0].removeprefix('# ');text=text.split('\n',1)[1].strip()
            if text.startswith('> '):lead,text=text.split('\n\n',1);desc=lead.removeprefix('> ')
            text=text.replace('**Research question.** ','## Research question\n\n').replace('**Evidence scope.** ','**Evidence scope.** ')
            text=re.sub(r'\s*·?\s*\[All investigations\]\(README.md\)','',text)
            body,toc=render(text,src)
            body=re.sub(r'<p><strong>Evidence scope\.</strong>(.*?)</p>', r'<aside class="evidence-callout"><strong>Evidence scope.</strong>\1</aside>', body, flags=re.S)
            heading=escape(title).replace('CPU-matched', '<span class="nowrap">CPU-matched</span>')
            anchors=''.join(f'<a href="#{x["id"]}">{escape(slug_text(x["name"]))}</a>' for x in toc if x['level']==2)
            side=''.join(f'<a href="{url(folder+"/"+r[0]+"/")}"'+(' aria-current="page"' if r[0]==slug else '')+f'>{escape(r[2] if folder=="investigations" else r[1])}</a>' for r in rows)
            prev=rows[idx-1] if idx>0 else None;nxt=rows[idx+1] if idx+1<len(rows) else None
            def neighbor(r,caption):return link(folder+'/'+r[0]+'/',f'<small>{caption}</small>'+escape(r[2] if folder=='investigations' else r[1])) if r else link(folder+'/',f'<small>{caption}</small>Back to '+folder)
            pager=f'<nav class="pager" aria-label="Continue reading">{neighbor(prev,"Previous")}{neighbor(nxt,"Next")}</nav>'
            page(folder+'/'+slug+'/',title,f'<div class="article-shell"><div class="article-heading"><nav class="breadcrumbs" aria-label="Breadcrumb">{link("","Home")}<span>/</span>{link(folder+"/",folder.title())}</nav><h1>{heading}</h1><p class="lead">{escape(desc)}</p><div class="article-meta"><span>{category}</span><span>{read_time(src)} min read</span><span>Reviewed Dec 25, 2026</span></div></div><div class="reading-layout"><aside class="side-nav" aria-label="Related reading"><strong>{"Investigations" if folder=="investigations" else "System chapters"}</strong>{side}</aside><div><details class="mobile-contents"><summary>On this page</summary>{anchors}</details><article class="prose">{body}{pager}</article></div><aside class="toc"><strong>On this page</strong><nav aria-label="On this page">{anchors}</nav></aside></div></div>',section=folder,desc=desc,article=True)
    samples=list(csv.DictReader(io.StringIO((ROOT/'samples/catalog.csv').read_text())));states=sorted({r['capture_completeness'] for r in samples});table=''
    for r in samples:
        h=r['sha256'];state=r['capture_completeness'];table+=f'<tr data-item data-state="{escape(state)}" data-search-text="{escape(" ".join(r.values()).lower(),quote=True)}"><td><code>{h}</code><br><button class="js-only" data-copy="{h}" aria-label="Copy hash {h[:12]}">Copy hash</button></td><td>{escape(r["classification"]).replace("_"," ")}</td><td>{escape(r["architecture"])}</td><td>{escape(r["capture_date"])}</td><td>{escape(state).replace("_"," ")}</td><td>{escape(r["execution_status"]).replace("_"," ")}</td></tr>'
    opts=''.join(f'<option value="{escape(s)}">{escape(s).replace("_"," ")}</option>' for s in states)
    page('samples/','Artifact catalog',f'<div class="container">{intro("Every identity has a context.","24 reviewed artifact identities. Complete files, request bodies and capture fragments retain their own evidence states.")}<div class="note">A matching hash identifies retained bytes. It does not prove transfer completeness or grant execution eligibility. Historical run labels describe the recorded experiment.</div><div class="toolbar js-only"><label class="sr-only" for="sample-search">Search sample identities</label><input id="sample-search" class="search" type="search" placeholder="Search by hash, architecture, date or class" data-search><label class="sr-only" for="sample-state">Capture completeness</label><select id="sample-state" class="select" data-select><option value="">All capture states</option>{opts}</select></div><div class="section-heading"><p class="result-count js-only" data-count aria-live="polite"></p>{link("samples/catalog.csv","Download CSV "+ARROW,"text-link")}</div><p class="sr-only" data-copy-status role="status"></p><div class="table-wrap" tabindex="0" role="region" aria-label="Sample catalog, scroll horizontally for all columns"><table class="sample-table"><thead><tr><th scope="col">SHA-256 identity</th><th scope="col">Artifact class</th><th scope="col">Architecture</th><th scope="col">Capture date</th><th scope="col">Completeness</th><th scope="col">Recorded analysis</th></tr></thead><tbody>{table}</tbody></table></div><p class="empty" data-empty hidden>No identities match. Clear the search or select All capture states.</p><p class="result-count">The December 14 correction adds six SMB identities to the earlier window. The December 16 Wi-Fi capture and selected historical identities are included separately.</p><div class="subnav">{link("evidence/catalog-reconciliation.json","Inspect reconciliation")}{link("methodology/","Read the evidence rules")}</div></div>',section='samples',desc='Search ThreatHive reviewed artifact hashes with capture completeness, architecture and historical analysis context.',item_name='identities')
    methodology='''## Evidence before interpretation

A retained object has a byte identity, a transfer state and a structural assessment. These facts are independent. A partial artifact remains partial even when its bytes match a known parent. A later reacquisition is a new object with its own provenance.

## Read every claim in its window

Capture dates, analysis dates and publication dates are distinct. Historical statements describe retained observations, not current uptime. Controlled responses and stimulated branches are labeled separately from ordinary contained behavior.

## Known limits

The retained December 24 fleet gate passed at 04:45:08 UTC. The standalone isolation receipt is historical, dated September 2. This portfolio review did not conduct a fresh live containment audit.

The retained December 21 case audit reports 178 reference errors: 122 hash mismatches and 56 missing references. Featured articles were checked against independently retained source packages; that scoped check does not certify the entire case store.

Protocol use does not establish AI identity. A request trait does not establish successful exploitation. External provider classifications are context, not process-attributed behavior.

## Inspect the source identities

Article footers link to sanitized extracts and original source hashes. The public extracts are deliberately smaller than the private evidence collection. No malware bytes or operational credentials are distributed.

## Verification for this edition

The retained public release's 221 files matched its manifest. Four approved source files, seven supporting evidence objects, and ten selected members across four historical archives matched their expected hashes. Publication checks and offline examples provide additional reviewable controls.
'''
    body,_=render(methodology,'REVIEW.md');page('methodology/','Evidence and methodology',f'<div class="container"><div class="method">{intro("A finding is only as strong as its evidence.","How to read the research, follow its sources, and understand its limits.")}<div class="prose">{body}</div></div></div>',desc='ThreatHive evidence standards, provenance checks and explicitly preserved research limitations.')
    for route,src,title,lead in [('examples/','examples/README.md','Small controls. Explicit boundaries.','Three offline examples show conservative eligibility, ordered finalization and public projection.'),('about/','NOTICE.md','Built to connect evidence and decisions.','ThreatHive is a security engineering and malware research project by Charles Vosburgh.')]:
        text=(ROOT/src).read_text().split('\n',1)[1];body,_=render(text,src)
        if route=='examples/':body+='<h2 id="implementation">Read the implementation</h2><pre><code>'+escape((ROOT/'examples/controls.py').read_text())+'</code></pre>'+link('examples/controls.py','Download Python example')
        page(route,title,f'<div class="container"><div class="method">{intro(title,lead)}<div class="prose">{body}</div></div></div>',desc=lead)
    gallery=''.join(f'<figure><img src="{url("assets/"+name+".png")}" alt="{caption}" loading="lazy"><figcaption>{caption}</figcaption></figure>' for name,caption in [('homepage','Public research homepage · retained December 24 release'),('investigation','PHP archive investigation · retained December 24 release'),('live-interface','Live-feed interface · separately verified December 25 snapshot')])
    page('gallery/','Public research interface',f'<div class="container">{intro("From evidence to a public research surface.","Screenshots of the retained public site. Capture date and dataset date are separate.")}<div class="gallery">{gallery}</div><p class="note">These screenshots were rendered locally with external requests blocked. The feed is a dated sanitized snapshot, not a live connection. {link("assets/screenshot-receipt.json","Inspect capture provenance")}</p></div>',desc='Dated screenshots of the ThreatHive public research interface with retained source identities.')
    put('404.html',shell('Page not found',f'<div class="container">{intro("This trail ends here.","The page may have moved. Return to the investigation library or start with the system design.")}<div class="actions">{link("investigations/","Browse investigations "+ARROW,"button")}{link("system/","Explore the system","text-link")}</div></div>'))
    # Explicit publish allowlist: no recursive copy of the repository.
    for name in ['thumb.png','architecture.svg','evidence.svg','publishing.svg','homepage.png','investigation.png','live-interface.png','screenshot-receipt.json']:
        dest=output/'assets'/name;dest.parent.mkdir(exist_ok=True);shutil.copyfile(ROOT/'assets'/name,dest)
    for source,dest in [('site/style.css','assets/site.css'),('site/app.js','assets/site.js'),('samples/catalog.csv','samples/catalog.csv'),('examples/controls.py','examples/controls.py'),('LICENSE','LICENSE')]:
        target=output/dest;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/source,target)
    for p in (ROOT/'evidence').glob('*.json'):
        target=output/'evidence'/p.name;target.parent.mkdir(exist_ok=True);shutil.copyfile(p,target)
    put('.nojekyll','')
    return {'html_pages':len(list(output.rglob('*.html'))),'base':base}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=ROOT/'docs');parser.add_argument('--base',default='/threathive-research/');args=parser.parse_args();print(json.dumps(build(args.output,args.base)))
