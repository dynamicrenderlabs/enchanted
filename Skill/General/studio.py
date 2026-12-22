"""Build Enchanted Studio from its fixed sibling template and a small JSON change.
Usage: python studio.py PROJECT_FOLDER change.json [--image KEY=FILE ...]
"""
import argparse
import base64
import hashlib
import json
import os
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


def merge(d, change, images):
    require(set(change) <= {'project', 'brief', 'lang', 'shot', 'view', 'event', 'page', 'viewId', 'shotId', 'eventId'},
            'Unexpected field in change')
    for key, path in images.items():
        require(key and key not in d['assets'], 'Use a new asset key or reuse the existing @key')
        d['assets'][key] = image_url(path)
    for k in ('project', 'brief', 'lang'):
        if k in change:
            d[k] = change[k]
    require(d.get('lang') in ('fa', 'en') and d.get('project'), 'A project name and fa/en language are required')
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
        if event.get('kind')=='result':
            require(event.get('src'), 'Attach the actual result')
        asset(event.get('src'))
        shot['history'].insert(0,event)
        d['eventId']=event['id']
    if not shot['history']:
        record(dict(id='source',kind='source',title=shot['name']))
    if 'analysis' in fields:
        a=fields['analysis']
        require(a.get('id') and a.get('findings'), 'Analysis requires a unique id and findings')
        record(dict(id=a['id'],kind='analysis',title=a.get('title',{'fa':'تحلیل','en':'Analysis'}),analysis=a))
    if 'view' in change:
        v=change['view']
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


def build(folder, change, images):
    folder.mkdir(parents=True,exist_ok=True)
    page=folder/'Enchanted-Studio-Chat.html'
    template=TEMPLATE.read_bytes()
    head, tail=template.split((OPEN+'DATA_JSON'+END).encode())
    if page.exists():
        original=page.read_bytes()
        left, body=original.split(OPEN.encode(),1)
        payload, right=body.split(END.encode(),1)
        if left != head or right != tail:
            # Upgrade only the exact 2.1.2 release and its approved Timeline preview.
            shell = left + (OPEN + 'DATA_JSON' + END).encode() + right
            require(hashlib.sha256(shell).hexdigest() in {
                'b3c28beab2dee5f691894b6d15ff4c32e303d79c1c6302161e04437ea0c451b4',
                'fb0b8eb5661b7dcaa52c0a2e524543e4160ea044a419cf2298729e4762e7a7ae',
            }, 'Different template. Keep this page and use a separate project folder.')
        del original, body
        d=json.loads(payload)
        del payload
    else:
        d=dict(assets={},shots=[],views=[],brief='')
    merge(d,change,images)
    d.pop('revision',None)
    digest = hashlib.sha256()
    for chunk in json.JSONEncoder(sort_keys=True).iterencode(d):
        digest.update(chunk.encode())
    d['revision'] = digest.hexdigest()[:12]
    encoded=json.dumps(d,ensure_ascii=False,allow_nan=False,separators=(',',':')).replace('<',r'\u003c').encode()
    write_atomic(page,head+OPEN.encode()+encoded+END.encode()+tail)
    n=int(d['revision'][:6],16)
    marker=f'<svg xmlns="http://www.w3.org/2000/svg" width="{n//4096+1}" height="{n%4096+1}"/>'
    write_atomic(page.with_suffix('.revision.svg'),marker.encode())
    print(page, d['revision'], d['lang'], d['shotId'], d['page'])


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    parser.add_argument('change',type=Path)
    parser.add_argument('--image',action='append',default=[])
    args=parser.parse_args()
    files={}
    for spec in args.image:
        key,sep,path=spec.partition('=')
        require(sep and key and key not in files,'Use unique KEY=FILE arguments')
        files[key]=Path(path)
    build(args.folder,json.loads(args.change.read_text('utf-8-sig')),files)
