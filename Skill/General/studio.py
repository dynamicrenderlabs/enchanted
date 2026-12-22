"""Build Enchanted Studio from its fixed sibling template and a small JSON change.
Usage: python studio.py PROJECT_FOLDER change.json [--image KEY=FILE ...]
"""
import argparse
import base64
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
import tempfile

OPEN = '<script id="data" type="application/json">'
END = '</script>'
TEMPLATE = Path(__file__).with_name("Studio.html")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def write_atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(data)
        except Exception:
            f.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def image_url(path):
    data = path.read_bytes()
    if data.startswith(b'\xff\xd8\xff'):
        kind = 'jpeg'
    elif data.startswith(b'\x89PNG\r\n\x1a\n'):
        kind = 'png'
    elif data.startswith(b'RIFF') and data[8:12] == b'WEBP':
        kind = 'webp'
    elif data[4:12] in (b'ftypavif', b'ftypavis'):
        kind = 'avif'
    else:
        raise ValueError('Use JPEG, PNG, WebP or AVIF input images')
    return 'data:image/' + kind + ';base64,' + base64.b64encode(data).decode('ascii')


def check_report(v):
    def texts(field):
        val = v.get(field)
        vals = val.values() if isinstance(val, dict) else [val]
        require(vals and all(isinstance(s, str) and s.strip() for s in vals),
                'Provide a descriptive headline and an objective for this prompt')
        return {s.strip().casefold() for s in vals}
    require(texts('headline').isdisjoint(texts('objective')), 'Explain the purpose separately from the title')


# Local working folders store each distinct approved original once in a
# sandboxed data page. No web server or cross-file fetch permission is needed.
ASSET_PREFIX = b"""<!doctype html><meta charset="utf-8"><script>parent.postMessage('"""
ASSET_SUFFIX = b"""','*')</script>"""


def stage_assets(folder, d):
    assets = folder / 'Assets'
    require(not assets.is_symlink() and assets.resolve().parent == folder.resolve(), 'Invalid asset directory')
    assets.mkdir(exist_ok=True)
    for k, value in d['assets'].items():
        if value.startswith('Assets/'):
            require(re.fullmatch(r'Assets/[0-9a-f]{64}\.html', value), 'Invalid asset link')
            path=folder/value
            require(path.is_file() and not path.is_symlink() and path.resolve().parent==assets.resolve(), 'Missing or invalid asset. Restore the Assets folder.')
            payload=path.read_bytes()
            data=payload[len(ASSET_PREFIX):-len(ASSET_SUFFIX)]
            require(payload==ASSET_PREFIX+data+ASSET_SUFFIX and hashlib.sha256(data).hexdigest()==path.stem,'Invalid old asset')
            d['assets'][k]=data.decode('ascii')

def checkpoint(shot):
    done=set()
    for e in reversed(shot['history']):
        kind=e['kind']
        if kind=='analysis':
            done={'analysis'}
        elif kind=='recommendations' and 'analysis' in done:
            done={'analysis','recommendations'}
        elif kind=='summary' and 'recommendations' in done:
            done.add('summary')
    return done


def register_workflow(d):
    # Saved history is newest first. Process in creation order so shared
    # references appear at first use and later revisions reuse the same event.
    for shot in d['shots']:
        views = {v['id']:v for v in d['views'] if v['shot']==shot['id']}
        events = list(reversed(shot['history']))
        ids = {e['id'] for e in events}
        if shot.get('analysis') and not any(e['kind']=='analysis' for e in events):
            a=shot['analysis']
            key=a.get('id','analysis')
            if key not in ids:
                events.insert(1,dict(id=key,kind='analysis',title=a.get('title',{'en':'Analysis','fr':'Analyse','fa':'تحلیل'}),analysis=a))
                ids.add(key)
        used, timeline = {}, []
        for e in events:
            k=e['kind']
            v=views.get(e.get('viewId'))
            if k=='prompt' and v:
                links=[]
                for ref in v.get('refs',[]):
                    src=ref.get('src')
                    if not src or src==shot.get('source') or not src.startswith('@') or src[1:] not in d['assets']:
                        continue
                    if src not in used:
                        eid='ref-'+src[1:]
                        while eid in ids:
                            eid+='-input'
                        ids.add(eid)
                        label=ref.get('label') or ref.get('role') or ref.get('file')
                        used[src]=eid
                        timeline.append(dict(kind='reference',id=eid,title=label,src=src,firstUse=True))
                    if used[src] not in links:
                        links.append(used[src])
                e['inputs']=links
            elif k in ('reference','board','result') and e.get('src'):
                used[e['src']]=e['id']
            if v and v.get('task') and k in ('prompt','board','result','feedback','review'):
                e['task']=v['task']
            timeline.append(e)
        shot['history']=timeline[::-1]



def merge(d, change, images, stamp=None):
    if 'reports' in change:
        reports = change['reports']
        require(set(change) == {'reports'} and isinstance(reports, dict) and reports and not images,
                'Use a separate reports-only change')
        by_id = {v['id']: v for v in d['views']}
        for key, fields in reports.items():
            require(key in by_id and isinstance(fields, dict) and set(fields) == {'headline', 'objective'},
                    'Use an existing prompt id with headline and objective only')
            check_report(fields)
            by_id[key].update(fields)
        return
    require(set(change) <= {'project', 'brief', 'lang', 'ui', 'shot', 'view', 'event', 'page', 'viewId', 'shotId', 'eventId'},
            'Unexpected field in change')
    for key, path in images.items():
        require(key and key not in d['assets'], 'Use a new asset key or reuse the existing @key')
        d['assets'][key] = image_url(path)
    if d.get('shots') and 'lang' in change:
        require(change['lang']==d.get('lang','en'),'Language is fixed for this report')
    for k in ('project', 'brief', 'lang'):
        if k in change:
            d[k] = change[k]
    lang = d.setdefault('lang','en')
    require(isinstance(lang,str) and re.fullmatch('[a-z]{2}', lang) and d.get('project'), 'Use a project name and two-letter language code')
    if 'ui' in change:
        labels = change['ui']
        require(isinstance(labels,dict) and all(isinstance(v,str) for v in labels.values()), 'Use plain text labels')
        d.setdefault('uiByLang',{})[lang] = labels
    if set(change) <= {'lang','ui'} and d['shots'] and not images:
        return
    fields = change.get('shot', {})
    sid = fields.get('id', change.get('shotId', d.get('shotId')))
    require(sid, 'Specify the shot id')
    shot = next((s for s in d['shots'] if s['id'] == sid), None)
    if shot is None:
        require(fields.get('name') and 'source' in fields, 'New shot requires name and source')
        shot = dict(id=sid, steps=[['Analysis', 'pending']], images=0, status='', history=[])
        d['shots'].append(shot)
    require(set(fields) <= {'id','name','source','analysis','images','steps','status'}, 'Unsupported shot update')
    if 'source' in shot:
        require(fields.get('source',shot['source']) == shot['source'], 'Create a separate shot for a new original')
    shot.update(fields)
    d.update(shotId=sid, page='analysis', eventId=None)
    def asset(key):
        require(not key or (isinstance(key,str) and key.startswith('@') and key[1:] in d['assets']), 'Missing @asset key')
    asset(shot['source'])
    def record(event):
        require(event.get('title') and event.get('id'), 'A history title and id are required')
        require(not any(e['id']==event['id'] for e in shot['history']), 'Duplicate history id')
        if event.get('viewId'):
            require(any(v['id']==event['viewId'] and v['shot']==sid for v in d['views']), 'Unknown prompt for shot')
        if stamp:
            event.setdefault('createdAt',stamp)
        if event.get('kind') in ('reference','board'):
            require(event.get('src'), 'Reference and board events require an actual image')
        kind=event['kind']
        if kind in ('recommendations','summary'):
            previous='analysis' if kind=='recommendations' else 'recommendations'
            require(previous in checkpoint(shot), f'Record {previous} for this view first')
            detail=event.get('detail')
            values=list(detail.values()) if isinstance(detail,dict) else [detail]
            require(values and all(isinstance(v,str) and v.strip() for v in values),'Provide the actual stage details')
        if kind=='result':
            require(shot['source'], 'A render comparison needs the original image')
            event.setdefault('compare',True)
            require(event.get('src'), 'Attach the actual result')
        asset(event.get('src'))
        shot['history'].insert(0,event)
        d['eventId']=event['id']
    if not shot['history']:
        record(dict(id='source',kind='source',title=shot['name']))
    if 'analysis' in fields:
        a=fields['analysis']
        require(a.get('id') and a.get('findings'), 'Analysis requires a unique id and findings')
        record(dict(id=a['id'],kind='analysis',title=a.get('title',{'fa':'تحلیل','en':'Analysis','fr':'Analyse'}),analysis=a))
    if 'view' in change:
        v=change['view']
        task=str(v.get('task','')).strip().lower()
        require(task,'Specify the prompt task, e.g. argon, v6 or moodboard')
        v['task']=task
        if task.startswith(('argon','v6','final','enhance')) or re.search(r'(?i)\b(?:argon|v6)\b',str(v['name'])+' '+v.get('prompt','')[:160]) and task not in ('edit','rebuild'):
            require('summary' in checkpoint(shot),'Complete Analysis, Enchanted Recommendations and Summary on this view before the enhancement prompt')
        check_report(v)
        # Catch accidental Persian instructions without rejecting quoted signage.
        language=v.setdefault('promptLang','en')
        require(isinstance(language,str) and re.fullmatch('[a-z]{2}',language),'Use a two-letter promptLang')
        if language=='en':
            prose=re.sub(r'"[^"\n]*"|«[^»\n]*»|“[^”\n]*”',' ',v.get('prompt',''))
            if re.search(r'[\u0600-\u06ff]',prose):
                require(re.search(r'[a-zA-Z]{2,}',prose) and not re.search(r'(?:[\u0620-\u06ff\u200c]+[ \t،.]+){6}[\u0620-\u06ff]+',prose),
                        'Write executable instructions in English. Quote literal signage. Set promptLang separately only for an explicitly requested prompt language.')
        require(v.get('id') and v.get('name') and v.get('edit') and v.get('prompt','').strip(),'Incomplete prompt')
        require(not any(x['id']==v['id'] for x in d['views']), 'New revisions require fresh view ids')
        require(v.get('shot',sid)==sid, 'Mismatched shot')
        v['shot']=sid
        for ref in v.setdefault('refs',[]):
            require(ref.get('file') and ref.get('role'), 'Specify input filename and role')
            asset(ref.get('src'))
        d['views'].insert(0,v)
        record(dict(id='prompt-'+v['id'],kind='prompt',viewId=v['id'],title=v['name'],detail=v['edit']))
        d['page']='prompts'
    if 'event' in change:
        record(change['event'])
        d['page']='history'
    d['page']=change.get('page',d['page'])
    require(d['page'] in ('analysis','history','prompts'), 'Unknown page')
    if 'eventId' in change:
        require(any(e['id']==change['eventId'] for e in shot['history']), 'Unknown event')
        d['eventId']=change['eventId']
    selected=change.get('viewId') or change.get('event',{}).get('viewId') or change.get('view',{}).get('id')
    idx=next((i for i,v in enumerate(d['views']) if v['shot']==sid and (not selected or v['id']==selected)),None)
    require(not selected or idx is not None, 'Unknown view id')
    d['active']=idx if idx is not None else 0
    used={r['src'] for v in d['views'] if v['shot']==sid for r in v['refs'] if r.get('src')}
    if shot['source']:
        used.add(shot['source'])
    if 'images' not in fields:
        shot['images']=len(used)
    used_all={s['source'] for s in d['shots']} | {e.get('src') for s in d['shots'] for e in s['history']} | {r.get('src') for v in d['views'] for r in v['refs']}
    require(all('@'+key in used_all for key in images),'Unused image supplied')


def build(folder, change, images, live=False, confirmed_folder=False, fonts=None):
    if not confirmed_folder and not (folder/'Enchanted-Studio-Chat.html').exists():
        path=folder.resolve().as_posix().lower()+'/'
        require(not any(x in path for x in ('/documents/codex/', '/appdata/local/temp/', '/.codex/attachments/')),
                'Choose the actual project folder. Use --confirmed-folder only if the user explicitly selected this location.')
    folder.mkdir(parents=True,exist_ok=True)
    page=folder/'Enchanted-Studio-Chat.html'
    template=TEMPLATE.read_bytes()
    head, tail=template.split((OPEN+'DATA_JSON'+END).encode())
    if page.exists():
        original=page.read_bytes()
        left, body=original.split(OPEN.encode(),1)
        payload, right=body.split(END.encode(),1)
        locked = False
        if left != head or right != tail:
            # Accept only known templates. Keep the language control hidden on locked reports.
            shell = left + (OPEN + 'DATA_JSON' + END).encode() + right
            signature = hashlib.sha256(shell).hexdigest()
            locked = signature == '4f9ce8874158e7d42b7ced7a19ec6a0d39fa88ba9c24cf560287761c3097c646'
            require(locked or signature in {
                'ff3e2df8abc479337b666dbbfb467f0095c3a315124e4169fed0fba37640f1c5',
                'a67f50339d5b01758d33d19af74dce086fab3f4699f10a9bd7368db8218382b4',
                'a0bcae2bdac316809a67ee5689491e0d3749a015270f8e188e5ea3875dee7f1e',
                '4d7ea5de2c238c6c664b2b6a6c2728952b9c38ab0fb2520bc4fa171ab3051357',
                '5060441c5457d977a60e071f0b77e9b3d5c5de121697413b3272fa0e8c7bbebe',
                '79509897f3c6f081a8530ee2c3b6a619efe2461fc815223cc69a4ed5b833c453',
                'd5fda826df37716780eab82a6500ba5d8756ead9f69d05b3800e809cd7c2c07c',
                '85500751f3a09694225eb3f7ca6ad1c8e8b864b137f69435eafff68c07ff689f',
                'b0621d09440e6e0499cebf20107f2b7683daf38d2b462831827e602db004a5b6',
                'a82fc96e0b637ba90d7e7a4f6d2b6d431a79dbf3e76ab5caaa485143e372fca8',
                '9c7c5d5e2f7c0c601ef37477f545cf9027cb179e2dedc4855a91492bbf9df7a0',
                'b3c28beab2dee5f691894b6d15ff4c32e303d79c1c6302161e04437ea0c451b4',
                'fb0b8eb5661b7dcaa52c0a2e524543e4160ea044a419cf2298729e4762e7a7ae',
            }, 'Different template. Keep this page and use a separate project folder.')
        del original, body
        d=json.loads(payload)
        if locked:
            d["languageLocked"] = True
        del payload
    else:
        d=dict(assets={},shots=[],views=[],brief='')
    online = d.pop('live',False)
    stamp = datetime.now(timezone.utc).isoformat(timespec='seconds')
    if change != {'refresh': True}:
        merge(d,change,images,stamp)
    else:
        require(page.exists() and not images, 'Refresh needs an existing project and no new images')
    if fonts:
        for spec in fonts:
            weight, sep, path = spec.partition('=')
            require(sep and weight in ('400','500','600','700','800','900'), 'Use --font WEIGHT=FILE')
            raw = Path(path).read_bytes()
            fmt = {b'wOF2':'woff2', b'wOFF':'woff', b'OTTO':'otf', bytes.fromhex('00010000'):'ttf'}.get(raw[:4])
            require(fmt, 'Expected a font file')
            d.setdefault('reportFonts', {})[weight] = 'data:font/' + fmt + ';base64,' + base64.b64encode(raw).decode('ascii')
    register_workflow(d)
    if online:
        stage_assets(folder,d)
    save(folder,d)


def save(folder,d):
    page = folder/'Enchanted-Studio-Chat.html'
    head, tail = TEMPLATE.read_bytes().split((OPEN+'DATA_JSON'+END).encode())
    d.pop('revision',None)
    digest = hashlib.sha256(head + tail)
    for chunk in json.JSONEncoder(sort_keys=True).iterencode(d):
        digest.update(chunk.encode())
    d['revision'] = digest.hexdigest()[:12]
    encoded=json.dumps(d,ensure_ascii=False,allow_nan=False,separators=(',',':')).replace('<',r'\u003c').encode()
    write_atomic(page,head+OPEN.encode()+encoded+END.encode()+tail)
    print(page, d['revision'], d['lang'], d['shotId'], d['page'])


if __name__=='__main__':
    import sys
    if sys.argv[1:] == ['--labels']:
        raw = TEMPLATE.read_text('utf8').split('const frenchLabels = ',1)[1].splitlines()[0]
        print(json.dumps({key:key for key in json.loads(raw)}, indent=2))
        sys.exit()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--confirmed-folder',action='store_true',help='User explicitly chose a session or temporary folder')
    parser.add_argument('folder',type=Path)
    parser.add_argument('change',type=Path)
    parser.add_argument('--live',action='store_true',help=argparse.SUPPRESS)
    parser.add_argument('--image',action='append',default=[])
    parser.add_argument('--font',action='append',help='Embed a user-approved font for this report, e.g. 400=regular.woff2')
    args=parser.parse_args()
    files={}
    for spec in args.image:
        key,sep,path=spec.partition('=')
        require(sep and key and key not in files,'Use unique KEY=FILE arguments')
        files[key]=Path(path)
    build(args.folder,json.loads(args.change.read_text('utf-8-sig')),files,args.live,args.confirmed_folder,args.font)
