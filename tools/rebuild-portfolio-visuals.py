from pathlib import Path
import fitz, hashlib, sys, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT=Path(sys.argv[1]); OUT=Path(sys.argv[2]); OUT.mkdir(parents=True,exist_ok=True)
old=ROOT/'portfolio-v9.pdf'; title=ROOT/'game-title.jpg'; skill=ROOT/'game-skill.jpg'
expected={old:'9314241211a8a09e6a9f11c1b998ad15c1d3eb6439275cbc1fc8bf5b3e9e1d2b',title:'b86ecf5489b2bcb728849dd493b0c00c8202c8b679298f88ffb3bfa5d5572c9b',skill:'27f7adaed9eaba8722db374cf1075e5b6fc774e4ff789146b4fb23a81d3fa2ee'}
for p,h in expected.items(): assert hashlib.sha256(p.read_bytes()).hexdigest()==h,p
for p in [title,skill]: assert Image.open(p).size==(1600,900)
d=fitz.open(old); assert len(d)==4
original=[p.get_pixmap().samples for p in d]; orig_text=[p.get_text() for p in d]
thumb1=d.extract_image(48)['image']; thumb2=d.extract_image(49)['image']
DARK=(.078431,.160784,.137255); PANEL=(.090196,.160784,.137255); LINE=(.341176,.431373,.376471); LIGHT=(.952941,.941176,.905882)
def frame(page,r,source):
 r=fitz.Rect(r); page.draw_rect(r,color=LINE,fill=PANEL,width=.75,overlay=True); page.insert_image(r+(.75,.75,-.75,-.75),stream=source,keep_proportion=True,overlay=True)
def clean(page,r,fill):
 page.add_redact_annot(fitz.Rect(r),fill=fill,cross_out=False); page.apply_redactions(images=1,graphics=0,text=0)
def cap(page,x,y,s,color): page.insert_text((x,y),s,fontname='japan',fontsize=8,color=color,overlay=True)
p=d[0]; clean(p,(398,95,797,449),DARK)
frame(p,(398.55,95.42,796.68,319.84),title.read_bytes());cap(p,398.55,335.8,'THE WINDBOUND OATH / 公開版タイトル画面',(214/255,223/255,209/255))
frame(p,(398.55,347.61,589.65,466.67),thumb1);frame(p,(600.99,347.61,792.09,466.67),thumb2)
cap(p,398.55,482.5,'学習アプリ / 実画面',(214/255,223/255,209/255));cap(p,600.99,482.5,'ゲーム公式サイト / 実画面',(214/255,223/255,209/255))
p=d[2]; clean(p,(45.35,130.75,398.41,331.2),LIGHT)
frame(p,(45.35,130.75,398.41,312.17),skill.read_bytes());cap(p,45.35,328.13,'公開版・戦闘スキル「一閃」 / 検証用の戦闘条件を設定',(.322,.412,.369))
d.save(OUT/'portfolio-v10.pdf',garbage=4,deflate=True); d.close()
d=fitz.open(OUT/'portfolio-v10.pdf'); assert len(d)==4
for i in [1,3]: assert d[i].get_pixmap().samples==original[i] and d[i].get_text()==orig_text[i]
assert '公開版タイトル画面' in d[0].get_text() and '戦闘スキル' in d[2].get_text()
for i in range(4): d[i].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(OUT/f'page{i+1}.png')
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; bold='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
for name,src,label in [('title',title,'公開版タイトル画面'),('skill',skill,'戦闘スキル「一閃」｜検証用の戦闘条件を設定')]:
 im=Image.new('RGB',(1280,720),'#101918'); dr=ImageDraw.Draw(im)
 dr.text((58,25),'DAICHI HIRANO  /  SELECTED WORKS 2026',font=ImageFont.truetype(bold,18),fill='#d9bd83')
 dr.line((58,59,1222,59),fill='#384742',width=2)
 shot=Image.open(src).convert('RGB').resize((1024,576),Image.Resampling.LANCZOS); im.paste(shot,(128,72));dr.rectangle((127,71,1152,648),outline='#384742',width=1)
 dr.text((58,666),label,font=ImageFont.truetype(font,18),fill='#b9c6bd');dr.text((1158,666),'01 / 04',font=ImageFont.truetype(bold,18),fill='#d9bd83')
 im.save(OUT/f'{name}.png')
Image.open(OUT/'title.png').save(OUT/'reel-poster.webp',quality=90)
cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-framerate','24','-t','2','-i',str(OUT/'title.png'),'-loop','1','-framerate','24','-t','2','-i',str(OUT/'skill.png'),'-ss','4','-i',str(ROOT/'selected-works.mp4'),'-filter_complex','[0:v]format=yuv420p,setsar=1[a];[1:v]format=yuv420p,setsar=1[b];[2:v]fps=24,format=yuv420p,setsar=1,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0[v]','-map','[v]','-an','-c:v','libx264','-crf','20','-preset','fast','-t','16','-movflags','+faststart',str(OUT/'selected-works.mp4')];subprocess.run(cmd,check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(OUT/'selected-works.mp4')]));v=probe['streams'];assert len(v)==1 and v[0]['codec_name']=='h264' and int(v[0]['width'])==1280 and abs(float(v[0]['duration'])-16)<.05
print(json.dumps({k:hashlib.sha256((OUT/k).read_bytes()).hexdigest() for k in ['portfolio-v10.pdf','reel-poster.webp','selected-works.mp4']},indent=2))
