#!/usr/bin/env python3
"""Convert catalog modules (sgmodule/lpx/plugin) to reka .rkmod, grouped by upstream repo."""
import json, re, hashlib, urllib.request, concurrent.futures, collections, pathlib, sys
try:
    import yaml
except ImportError:
    yaml=None
ROOT=pathlib.Path(__file__).resolve().parent.parent
CAT=json.load(open(ROOT/'catalog.json'))
OUT=ROOT/'rkmod'
REPO_SLUG={'fkingikelee/fkikelee':'kelee','Maasea/sgmodule':'maasea','fmz200/wool_scripts':'fmz200','Moli-X/Resources':'moli-x','kokoryh/Sparkle':'sparkle','Rabbit-Spec/Surge':'rabbit-spec'}
REPO_NAME={'kelee':'可莉 fkikelee','maasea':'Maasea','fmz200':'奶思 fmz200','moli-x':'Moli-X','sparkle':'Sparkle','rabbit-spec':'Rabbit-Spec Surge'}
CATMAP={'去广告':'adblock','净化':'adblock','功能增强':'enhance','工具':'tool','解锁':'unlock','凭据获取':'tool','签到任务':'tool'}
def slug(s):
    s=re.sub(r'[^A-Za-z0-9]+','-',s).strip('-').lower()
    return s or 'mod'
def fetch(e):
    url=e['source_url']
    cdn=re.sub(r'^https://raw\.githubusercontent\.com/([^/]+/[^/]+)/([^/]+)/',r'https://fastly.jsdelivr.net/gh/\1@\2/',url)
    for u in (cdn,url):
        try:
            req=urllib.request.Request(u,headers={'User-Agent':'reka-module-converter'})
            return e,urllib.request.urlopen(req,timeout=25).read().decode('utf-8','replace'),None
        except Exception as ex: err=str(ex)
    return e,None,err
def split_kv(s):
    # split commas not in quotes/brackets
    out=[];cur='';q=None;depth=0
    for ch in s:
        if q:
            cur+=ch
            if ch==q:q=None
        elif ch in '"\'':q=ch;cur+=ch
        elif ch in '([{':depth+=1;cur+=ch
        elif ch in ')]}':depth-=1;cur+=ch
        elif ch==',' and depth==0:out.append(cur);cur=''
        else:cur+=ch
    if cur:out.append(cur)
    return out
def parse_params(s):
    d={}
    for p in split_kv(s):
        if '=' in p:
            k,v=p.split('=',1);d[k.strip()]=v.strip().strip('"').strip("'")
    return d
def truthy(v): return str(v).lower() in ('1','true','yes')
REJECT={'reject':'error','reject-200':'200','reject-img':'gif','reject-gif':'gif','reject-dict':'dict','reject-array':'array','reject-close':'close','reject-drop':'drop'}
def convert(e,text):
    warns=[];meta={};sections=collections.defaultdict(list);cur=None;args={}
    for raw in text.splitlines():
        line=raw.strip()
        if line.startswith('#!'):
            m=re.match(r'#!([\w-]+)\s*=\s*(.*)',line)
            if m:
                k,v=m.group(1).lower(),m.group(2).strip()
                if k=='arguments':
                    for p in split_kv(v):
                        if '=' in p:
                            ak,av=p.split('=',1);args[ak.strip()]=av.strip()
                        elif p.strip():args[p.strip()]=''
                else:meta[k]=v
            continue
        if not line or line.startswith('#') or line.startswith('//'):continue
        m=re.match(r'^\[(.+)\]$',line)
        if m:cur=m.group(1).strip().lower();continue
        if cur:sections[cur].append(line)
        else:warns.append('line outside section: '+line[:80])
    def sub(s): return re.sub(r'\{\{\{([\w-]+)\}\}\}',r'{{arg.\1}}',s)
    doc={'schema-version':1,'kind':'module'}
    mid=slug(REPO_SLUG[e['source_repo']]+'-'+pathlib.Path(e['source_path']).stem)
    doc['meta']={'id':mid,'name':{'zh-Hans':e['name']},'description':(e.get('description') or meta.get('desc') or '')[:300],
      'version':'1.0.0','author':e.get('author') or meta.get('author') or e['source_repo'],
      'homepage':'https://github.com/'+e['source_repo'],'category':CATMAP.get(e['category'],'tool'),
      'tags':[e['category'],e['source_repo'],e['format']],'platforms':['ios','macos']}
    for line in sections.get('argument',[]):
        if '=' in line:
            ak,av=line.split('=',1);args.setdefault(ak.strip(),av.strip())
    if args:
        doc['arguments']={}
        for k,v in args.items():
            t='bool' if v.lower() in ('true','false') else 'string'
            doc['arguments'][slug(k)]={'type':t,'default':(v.lower()=='true') if t=='bool' else v,'label':k}
    # MITM
    hosts=[]
    for sec in ('mitm',):
        for line in sections.get(sec,[]):
            m=re.match(r'hostname\s*=\s*(.*)',line,re.I)
            if m:
                v=m.group(1).replace('%APPEND%','').replace('%INSERT%','')
                hosts += [h.strip() for h in v.split(',') if h.strip()]
            elif 'skip-server-cert-verify' in line: warns.append('mitm skip-server-cert-verify dropped (needs manual)')
    if hosts:doc['mitm']={'hostnames':sorted(set(hosts))}
    # Rules
    rules=[]
    for line in sections.get('rule',[]):
        rules.append(sub(line))
    if rules:doc['rules']=rules
    # Rewrites
    http_rw=[];head_rw=[];body_rw=[];ml=[]
    def add_rw(line,sec):
        line=sub(line)
        m=re.match(r'^(request|response) if \$\{url\} ~= /(.+)/[a-z]* then (.+)$',line)
        if m:
            phase,pat,act=m.group(1),m.group(2),m.group(3).strip()
            import ast
            def unq(x):
                try:return ast.literal_eval(x)
                except Exception:return x.strip('"').strip("'")
            if act.startswith('reject'):
                resp='dict' if 'dict' in act else 'array' if 'array' in act else 'gif' if ('img' in act or 'gif' in act) else '200' if '200' in act else 'error'
                http_rw.append({'match':pat,'action':'reject','response':resp});return
            jm=re.match(r'^response\.json\.jq\((.*)\)$',act)
            if jm:body_rw.append({'match':pat,'phase':'response','jq':unq(jm.group(1))});return
            dm=re.match(r'^response\.json\.delete\((.*)\)$',act)
            if dm:
                try:paths=ast.literal_eval(dm.group(1))
                except Exception:paths=[]
                if isinstance(paths,str):paths=[paths]
                jq='del('+', '.join('.'+x if not x.startswith('.') else x for x in paths)+')' if paths else '.'
                body_rw.append({'match':pat,'phase':'response','jq':jq});return
            rm=re.match(r'^(?:response|request)\.(?:json|body)\.replace\((.*)\)$',act)
            if rm:
                # split top-level comma respecting quotes
                parts=split_kv(rm.group(1))
                if len(parts)>=2:
                    body_rw.append({'match':pat,'phase':phase,'replace':[{'pattern':unq(parts[0]),'value':unq(parts[1])}]});return
            hm=re.match(r'^(request|response)\.header\.(delete|replace|add)\((.*)\)$',act)
            if hm:
                parts=split_kv(hm.group(3));op={'delete':'del','replace':'replace','add':'add'}[hm.group(2)]
                item={'match':pat,'phase':hm.group(1),'op':op,'name':unq(parts[0])}
                if len(parts)>1:item['value']=unq(parts[1])
                head_rw.append(item);return
            mm=re.match(r'^response\.body\.mock\((.*)\)$',act)
            if mm:
                parts=split_kv(mm.group(1))
                if len(parts)>=2:ml.append({'match':pat,'data-type':unq(parts[0]),'data':unq(parts[1].strip('`'))});return
            fm=re.match(r'^response\.json\.jq_file\((.*)\)$',act)
            if fm:body_rw.append({'match':pat,'phase':'response','jq-url':unq(fm.group(1))});return
            dm2=re.match(r'^redirect\((\d+),\s*(.*)\)$',act)
            if dm2:http_rw.append({'match':pat,'action':dm2.group(1) if dm2.group(1) in ('302','307') else 'header','target':unq(dm2.group(2))});return
            warns.append('unparsed DSL rewrite: '+line[:120]);return
        jm=re.match(r"^(http-request|http-response)-jq\s+(\S+)\s+'(.*)'$",line)
        if jm:
            body_rw.append({'match':jm.group(2),'phase':'request' if jm.group(1)=='http-request' else 'response','jq':jm.group(3)});return
        # body/header rewrite surge: http-response regex pattern replacement
        m=re.match(r'^(http-request|http-response)\s+(\S+)\s+(.+)$',line)
        if sec in ('body rewrite','header rewrite') and m:
            phase='request' if m.group(1)=='http-request' else 'response'
            rest=m.group(3)
            if sec=='header rewrite':
                hm=re.match(r'^(header-add|header-del|header-replace|header-replace-regex)\s+(\S+)(?:\s+(.*))?$',rest)
                if hm:
                    op={'header-add':'add','header-del':'del','header-replace':'replace','header-replace-regex':'replace-regex'}[hm.group(1)]
                    item={'match':m.group(2),'phase':phase,'op':op,'name':hm.group(2)}
                    # fix: name is hm2, value hm3; pattern for replace-regex split
                    item['name']=hm.group(2)
                    if hm.group(3):
                        if op=='replace-regex':
                            parts=hm.group(3).rsplit(None,1)
                            if len(parts)==2:item['pattern'],item['value']=parts
                            else:item['value']=hm.group(3)
                        else:item['value']=hm.group(3)
                    head_rw.append(item);return
            else:
                parts=rest.rsplit(None,1)
                if len(parts)==2:
                    body_rw.append({'match':m.group(2),'phase':phase,'replace':[{'pattern':parts[0],'value':parts[1]}]});return
            warns.append(f'unparsed {sec}: '+line[:100]);return
        # URL rewrite: regex target status | regex - reject-x | regex reject-x
        km=re.match(r'^(\S+)\s+response-body-json-replace\s+(\S+)\s+(.+)$',line)
        if km:body_rw.append({'match':km.group(1),'phase':'response','jq':'.'+km.group(2)+' = '+km.group(3)});return
        um=re.match(r'^(\S+)\s+(\S+)\s+(302|307|header)$',line)
        if um:http_rw.append({'match':um.group(1),'action':um.group(3),'target':um.group(2)});return
        parts=line.rsplit(None,2)
        if len(parts)>=2 and parts[-1].lower() in REJECT:
            http_rw.append({'match':parts[0] if len(parts)==2 else parts[0],'action':'reject','response':REJECT[parts[-1].lower()]});return
        if len(parts)==3 and parts[-1] in ('302','307','header'):
            http_rw.append({'match':parts[0],'action':parts[-1],'target':parts[1]});return
        if len(parts)==2 and parts[-1] in ('302','307'):
            warns.append('rewrite missing target: '+line[:100]);return
        warns.append(f'unparsed rewrite ({sec}): '+line[:100])
    for sec in ('url rewrite','rewrite'):
        for line in sections.get(sec,[]):add_rw(line,sec)
    for sec in ('header rewrite','body rewrite'):
        for line in sections.get(sec,[]):add_rw(line,sec)
    if http_rw:doc['http-rewrites']=http_rw
    if head_rw:doc['header-rewrites']=head_rw
    if body_rw:doc['body-rewrites']=body_rw
    # Map Local
    for line in sections.get('map local',[]):
        m=re.match(r'^(\S+)\s+(.*)$',line)
        if m:
            p=parse_params(m.group(2))
            item={'match':sub(m.group(1)),'data-type':p.get('data-type','text'),'data':p.get('data','')}
            if p.get('status-code'):item['status-code']=int(p['status-code']) if p['status-code'].isdigit() else 200
            ml.append(item)
        else:warns.append('unparsed map-local: '+line[:100])
    if ml:doc['map-local']=ml
    # Scripts
    scripts=[];sources={}
    def add_script(name,typ,pattern,path,params):
        sid=slug(name)[:60] or f'script-{len(scripts)+1}'
        base=sid;i=2
        while any(s['id']==sid for s in scripts):sid=f'{base}-{i}';i+=1
        item={'id':sid,'name':name,'api':'legacy','format':'loon' if e['format'] in ('lpx','plugin') else 'surge'}
        t=typ.lower()
        if t in ('http-request','http-response'):
            item['on']=t
            if pattern:item['pattern']=sub(pattern)
        elif t=='cron':
            item['on']='cron';item['cronexp']=params.get('cronexp') or pattern or '0 8 * * *'
        elif t in ('event','network-changed'):
            item['on']='event';item['event']='network-changed'
        elif t in ('generic','manual'):
            item['on']='manual'
        else:
            item['on']='manual';warns.append(f'script type {typ} mapped manual: {name}')
        if truthy(params.get('requires-body',params.get('requires_body',''))):item['requires-body']=True
        if truthy(params.get('binary-body-mode','')):item['binary-body-mode']=True
        for k in ('timeout','max-size'):
            if params.get(k) and str(params[k]).isdigit():item[k]=int(params[k])
        if params.get('argument'):item['argument']=sub(params['argument'])
        if params.get('enabled','').lower()=='false':item['enabled']=False
        if path:
            if path.startswith('http'):
                src='src-'+hashlib.sha1(path.encode()).hexdigest()[:10]
                sources[src]={'url':path,'interval':86400}
                item['source']=src
            else:
                warns.append(f'local script-path not bundled: {path}');item['code']='// source script not bundled: '+path+'\n$done();'
        else:
            item['code']='$done();';warns.append(f'script without path: {name}')
        scripts.append(item)
    for line in sections.get('script',[]):
        line=re.sub(r'script-path\s*=\s*','script-path=',line);line0=line
        gm=re.match(r'^(generic|cron\s+\S+)\s+then\s+script\("([^"]+)"\)(?:\s+with\s+(.*))?$',line)
        if gm:
            p=parse_params(gm.group(3) or '')
            add_script(p.get('tag') or e['name'],'cron' if gm.group(1).startswith('cron') else 'generic',None,gm.group(2),p);continue
        if ' then script("' in line and ('request if' in line or 'response if' in line):
            head,rest=line.split(' then script("',1)
            url,_,tail=rest.partition('"')
            pat=head.split('~=/',1)[-1].rsplit('/',1)[0] if '~/' in head else None
            p=parse_params(tail.replace('with ','',1).strip(' )')) if tail else {}
            add_script(p.get('tag') or e['name'],'http-request' if head.startswith('request') else 'http-response',pat,url,p);continue
        # lpx new syntax
        m=re.match(r'^(request|response)\s+if\s+\$\{url\}\s*~=\s*/(.+?)/[a-z]*\s+then\s+script\("([^"]+)"\)(?:\s+with\s+(.*))?$',line)
        if m:
            p=parse_params(m.group(4) or '')
            add_script(p.get('tag') or e['name'],'http-'+m.group(1),m.group(2),m.group(3),p);continue
        m=re.match(r'^cron\s+"([^"]+)"\s+script-path=(\S+)(?:\s*,\s*(.*))?$',line)
        if m:
            p=parse_params(m.group(3) or '');p['cronexp']=m.group(1)
            add_script(p.get('tag') or e['name'],'cron',m.group(1),m.group(2),p);continue
        # Loon plugin: http-request pattern params
        m=re.match(r'^(http-request|http-response|cron|generic)\s+(\S+)\s+(.*)$',line)
        if m and 'script-path=' in line:
            p=parse_params(m.group(3))
            add_script(p.get('tag') or e['name'],m.group(1),m.group(2),p.get('script-path'),p);continue
        # Surge: name = type=...,pattern=...,script-path=...
        if '=' in line:
            name,rest=line.split('=',1);p=parse_params(rest)
            if 'type' in p or 'script-path' in p:
                add_script(name.strip(),p.get('type','generic'),p.get('pattern'),p.get('script-path'),p);continue
        warns.append('unparsed script: '+line0[:120])
    if sources:doc['script-sources']=sources
    if scripts:doc['scripts']=scripts
    # Panels (Surge)
    panels=[]
    for line in sections.get('panel',[]):
        if '=' in line:
            name,rest=line.split('=',1);p=parse_params(rest)
            panels.append({'id':slug(name),'title':p.get('title',name.strip()),'content':p.get('content',''),
              'interval':int(p['update-interval']) if p.get('update-interval','').isdigit() else 600})
            if p.get('script-name'):warns.append('panel script-name link needs manual check: '+name.strip())
    if panels:doc['panels']=panels
    for sec in sections:
        if sec not in ('rule','url rewrite','rewrite','header rewrite','body rewrite','script','mitm','map local','panel'):
            warns.append(f'unsupported section [{sec}] ({len(sections[sec])} lines) not converted')
    return doc,warns
def dump(doc):
    if yaml:return yaml.safe_dump(doc,allow_unicode=True,sort_keys=False,width=1000)
    return json.dumps(doc,ensure_ascii=False,indent=2)
def main():
    entries=CAT['entries']
    with concurrent.futures.ThreadPoolExecutor(24) as ex:
        results=list(ex.map(fetch,entries))
    report=[];used={}
    for e,text,err in results:
        repo=REPO_SLUG[e['source_repo']]
        if text is None:
            report.append({**{k:e[k] for k in ('name','category','risk','format','source_repo','source_path','source_url')},'status':'FAILED','warnings':['fetch failed: '+str(err)]});continue
        doc,warns=convert(e,text)
        fname=slug(pathlib.Path(e['source_path']).stem)+'.rkmod'
        rel=f"{repo}/{fname}"
        if rel in used:
            fname=slug(pathlib.Path(e['source_path']).stem)+'-'+hashlib.sha1(e['source_path'].encode()).hexdigest()[:6]+'.rkmod';rel=f"{repo}/{fname}"
        used[rel]=1
        p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True)
        header=f"# Converted to reka .rkmod from {e['source_repo']} {e['source_path']}\n# Source: {e['source_url']}\n# Category: {e['category']} Risk: {e['risk']} (MITM/remote JS: review before enabling)\n"
        if warns:header+="# Conversion warnings:\n"+"\n".join('# - '+w.replace('\n',' ') for w in warns)+"\n"
        p.write_text(header+dump(doc),encoding='utf-8')
        status='WARN' if warns else 'OK'
        cdn=f"https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/{rel}"
        report.append({**{k:e[k] for k in ('name','category','risk','format','source_repo','source_path','source_url')},
          'status':status,'warnings':warns,'rkmod_path':'modules/rkmod/'+rel,'cdn_url':cdn,
          'counts':{k:len(doc.get(k,[])) for k in ('rules','http-rewrites','header-rewrites','body-rewrites','scripts','map-local')},
          'mitm_hosts':len(doc.get('mitm',{}).get('hostnames',[]))})
    (ROOT/'rkmod-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf-8')
    # indexes per repo
    for repo in REPO_SLUG.values():
        items=[r for r in report if REPO_SLUG[r['source_repo']]==repo]
        lines=[f"# {REPO_NAME[repo]} — reka .rkmod（{len(items)}）\n"]
        for r in sorted(items,key=lambda x:x['name']):
            lines.append(f"- [{r['name']}]({r['cdn_url']}) · {r['category']} · {r['risk']} · {r['status']}" if 'cdn_url' in r else f"- {r['name']} · FAILED")
        (OUT/repo/'README.md').write_text("\n".join(lines)+"\n",encoding='utf-8')
    cnt=collections.Counter(r['status'] for r in report)
    lines=["# reka .rkmod 模块库（1097 转换）\n","按上游库分类，每模块单独 CDN 链接，点开复制链接到 reka 导入。未安装，装前看 Import Report，MITM 主机需确认。\n"]
    for repo in REPO_SLUG.values():
        items=[r for r in report if REPO_SLUG[r['source_repo']]==repo]
        lines.append(f"- [{REPO_NAME[repo]}]({repo}/README.md)：{len(items)} 个")
    lines.append(f"\n状态：{dict(cnt)}。明细 `../rkmod-report.json`，转换器 `../scripts/convert.py`。")
    (OUT/'README.md').write_text("\n".join(lines)+"\n",encoding='utf-8')
    print(cnt);print(collections.Counter(REPO_SLUG[r['source_repo']] for r in report))
    print('warn samples', [r['warnings'][:2] for r in report if r['warnings']][:5])
if __name__=='__main__':main()
