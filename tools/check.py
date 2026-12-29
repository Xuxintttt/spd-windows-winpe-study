"""Offline checks for tables, code references, line indexes and synthetic test results.
Uses only Python 3.10+ standard library. No upstream code or hardware access.
"""
import binascii
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

BASE=Path(__file__).resolve().parents[1]
REV='cf9bc8ee08962096db8c5727c0f0d339ccabc662'
ANCHOR=re.compile(r'/blob/'+REV+r'/([^#)]+)#L(\d+)(?:-L(\d+))?')
DOCS={'architecture':(25,199),'structure':(30,312),'comparison':(9,84),'state':(8,24)}

def require(condition, message):
    if not condition: raise ValueError(message)

def vector(data):
    # Independent bit recurrence, for known synthetic strings only.
    state=0
    for octet in data:
        state ^= octet<<8
        for bit in range(8):
            state = ((state<<1) ^ (0x1021 if state & 0x8000 else 0)) & 65535
    return state

def run(root=None):
    rows=list(csv.DictReader((BASE/'data/source.csv').read_text(encoding='utf-8').splitlines()))
    length={s['path']:int(s['n_lines']) for s in rows}
    require((len(length),sum(length.values()))==(27,17564),'unexpected source size')
    for row in rows:
        file=row['path']
        mapping=BASE/'lines'/(Path(file).name+'.tsv')
        with mapping.open(encoding='utf-8',newline='') as stream:
            labels=list(csv.reader(stream,delimiter='\t'))[1:]
        require([int(line[0]) for line in labels]==list(range(1,length[file]+1)),file)
        require(all(len(line)==4 and all(line) for line in labels),file)
        if root:
            data=(root/file).read_bytes()
            require(len(data)==int(row['bytes']) and len(data.splitlines())==length[file],file)
            require(hashlib.sha256(data).hexdigest()==row['sha256'],file)
            require(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest()==row['git_blob'],file)
            if file.startswith('src/'):
                require(not re.search(rb'WinPE|Windows PE|MiniNT',data,re.I),'new literal in '+file)
    print('index',len(length),sum(length.values()),'source bytes checked:',bool(root))
    visited=set()
    for name,expected in DOCS.items():
        text=(BASE/'analysis'/(name+'.md')).read_text(encoding='utf-8')
        n=0;sections=0
        for section in re.split(r'(?m)^### ',text)[1:]:
            src,low,hi=ANCHOR.search(section).groups()
            a,b=int(low),int(hi or low)
            require(src in length and 1<=a<=b<=length[src],(src,a,b))
            lines=[int(v) for v in re.findall(r'(?m)^\|\s*(\d+)\s*\|',section)]
            require(lines==list(range(a,b+1)),(src,a,b,lines))
            for number in lines:
                require((src,number) not in visited,('duplicate',src,number))
                visited.add((src,number))
            n+=len(lines);sections+=1
        require((sections,n)==expected,(name,sections,n))
        print(name,sections,n)
    print('distinct annotated source lines',len(visited),'files',len(set(src for src,num in visited)))
    for doc in BASE.rglob('*.md'):
        text=doc.read_text(encoding='utf-8')
        for url in re.findall(r'\]\(([^)]+)\)',text):
            if url.startswith(('https://','http://','#')): continue
            require((doc.parent/unquote(url.split('#')[0])).is_file(),(doc,url))
        for file,a,b in ANCHOR.findall(text):
            if file in length:require(1<=int(a)<=int(b or a)<=length[file],(doc,file,a,b))
    vectors=[(b'123456789',0x31C3),(bytes(126),0),(bytes(510),0),
             (b'\x01'+bytes(125),0x407E),(b'\x01'+bytes(509),0x5B41)]
    for data,expected in vectors:
        require(binascii.crc_hqx(data,0)==vector(data)==expected,len(data))
    with (BASE/'data/state.csv').open(encoding='ascii') as stream:
        require(list(csv.reader(stream))[1:]==[[s,'11','22','22','11'] for s in ('AA','AB','BA','BB')],'state')
    meta=json.loads((BASE/'data/release.json').read_text(encoding='utf-8'))
    require(len(meta['members'])==7,'release members')
    files={s['path']:s for s in meta['members']}
    for name in ['spdrwcli.exe','spdrwgui.exe','spdrwcore.dll']:
        require(files[name]['version']=='2.23.12.10' and files[name]['requires_32_bit'],name)
    counts=files['spdrwcore.dll']['selected_method_counts']
    require(counts['Eeprom']=={'Read':4,'Write':4,'Update':4,'Verify':4},'overloads')
    for name in ('DDR4','DDR5'):
        require(counts[name]['get_SerialNumber']==1 and counts[name]['set_SerialNumber']==0,name)
    print('CRC vectors 5/5; state table 4/4; metadata and relative links OK')
if __name__=='__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else None)
