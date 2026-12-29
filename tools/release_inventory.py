"""Inspect the public release ZIP in memory using metadata only. Does not load assemblies."""
import hashlib
import json
from pathlib import Path
import sys
import zipfile
import dnfile

EXPECTED = 'e624039d41379571a00f17927bec0e61727785796be1bb8bbf663ddc8de06360'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def inventory(path):
    if path.stat().st_size != 431929 or sha(path.read_bytes()) != EXPECTED:
        raise ValueError('Unexpected ZIP. Check the version and integrity of your local copy.')
    result = {'archive_sha256': EXPECTED,
              'release': 'https://github.com/1a2m3/SPD-Reader-Writer/releases/tag/20231210',
              'source': '20231210.zip', 'members': []}
    with zipfile.ZipFile(path) as archive:
        for member in sorted(archive.infolist(), key=lambda item:item.filename):
            if member.is_dir():
                continue
            raw = archive.read(member)
            item = {'path':member.filename,'bytes':len(raw),'sha256':sha(raw)}
            result['members'].append(item)
            if not member.filename.lower().endswith(('.exe','.dll')):
                continue
            pe = dnfile.dnPE(data=raw)
            item['pe_machine'] = hex(pe.FILE_HEADER.Machine)
            item['cli_header'] = bool(pe.net)
            if not pe.net:
                continue
            tbl = pe.net.mdtables
            asm = tbl.Assembly.rows[0]
            item['version'] = f'{asm.MajorVersion}.{asm.MinorVersion}.{asm.BuildNumber}.{asm.RevisionNumber}'
            item['requires_32_bit'] = bool(pe.net.Flags.CLR_32BITREQUIRED)
            item['assembly_refs'] = sorted(str(r.Name) for r in tbl.AssemblyRef.rows)
            item['module_refs'] = sorted(str(r.Name) for r in tbl.ModuleRef.rows) if tbl.ModuleRef else []
            if member.filename=='spdrwcore.dll':
                methods = {}
                for row in tbl.TypeDef.rows:
                    label = str(row.TypeName)
                    if label not in ('DDR4','DDR5','Eeprom'):
                        continue
                    focus = ['Read','Write','Update','Verify'] if label=='Eeprom' else ['get_SerialNumber','set_SerialNumber','get_CrcStatus']
                    names = [str(i.row.Name) for i in row.MethodList]
                    methods[label]={m:names.count(m) for m in focus}
                item['selected_method_counts']=methods
    return result

if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('python release_inventory.py 20231210.zip OUTPUT_JSON')
    Path(sys.argv[2]).write_text(json.dumps(inventory(Path(sys.argv[1])),indent=2,sort_keys=True)+'\n',encoding='utf-8',newline='\n')
