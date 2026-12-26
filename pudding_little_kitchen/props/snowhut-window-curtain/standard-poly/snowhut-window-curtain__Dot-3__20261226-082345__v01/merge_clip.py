"""Combine synchronized Blender-exported channels into one glTF clip; no binary data modified."""
import struct,json
from pathlib import Path
p=Path('snowhut-window-curtain.glb')
data=p.read_bytes();magic,version,total=struct.unpack_from('<4sII',data,0);assert magic==b'glTF' and version==2 and total==len(data)
n,t=struct.unpack_from('<II',data,12);assert t==0x4e4f534a
j=json.loads(data[20:20+n]);tail=data[20+n:]
if len(j['animations'])>1:
 a={'name':'Curtain_Open_Close','samplers':[],'channels':[]}
 for anim in j['animations']:
  offset=len(a['samplers']);a['samplers'].extend(anim['samplers'])
  for c in anim['channels']:
   c=dict(c);c['sampler']+=offset;a['channels'].append(c)
 j['animations']=[a]
 assert len(a['channels'])==8
 raw=json.dumps(j,separators=(',',':')).encode();raw+=b' '*((-len(raw))%4)
 p.write_bytes(struct.pack('<4sII',magic,version,20+len(raw)+len(tail))+struct.pack('<II',len(raw),t)+raw+tail)
print('CLIP_OK',j['animations'][0]['name'],len(j['animations'][0]['channels']))
