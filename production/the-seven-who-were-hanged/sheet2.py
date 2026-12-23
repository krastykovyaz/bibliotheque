import glob,os,sys
from PIL import Image, ImageDraw
out=sys.argv[1]; names=sorted(os.path.basename(f)[:-4] for f in glob.glob("art/png/*.png") if not os.path.basename(f).startswith("cover"))
lo=sys.argv[2] if len(sys.argv)>2 else ""
names=[n for n in names if n>=lo]
for k in range(0,len(names),12):
    sheet=Image.new("RGB",(1620,4*322),"white"); d=ImageDraw.Draw(sheet)
    for i,n in enumerate(names[k:k+12]):
        x,y=(i%3)*540,(i//3)*322
        sheet.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((534,300)),(x,y)); d.text((x+4,y+303),n,fill="black")
    sheet.save(f"{out}/sheet_{names[k][:2]}.png")
