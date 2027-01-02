# Packs DIAPER DEMOLITION into one HTML file. Run with any Python 3: python build.py [test.html out.html]
import base64,json,sys,pathlib
s=pathlib.Path(__file__).resolve().parent;a=s.parent/'assets'
A=json.dumps({'models':base64.b64encode((a/'models.glb').read_bytes()).decode()})
lib='\n'.join((s/n).read_text() for n in('three.min.js','GLTFLoader.js'))
game='\n'.join((s/n).read_text() for n in('1_core.js','2_world.js','3_enemies.js','4_weapons.js','5_touch.js','5_main.js'))
h=(s/'template.html').read_text();test=pathlib.Path(sys.argv[1]).read_text() if len(sys.argv)>1 else ''
for k,v in(('/*LIB*/',lib),('/*ASSETS*/',A),('/*GAME*/',game),('/*TEST*/',test)):h=h.replace(k,v,1)
o=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else s.parent/'Diaper Demolition.html';o.write_text(h);print(o,len(h)//1024,'KB')
