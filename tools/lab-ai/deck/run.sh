cd /home/claude/deck; python3 build.py && python3 /mnt/skills/public/pptx/scripts/office/validate.py SANDBOX_LAB.pptx; python3 /mnt/skills/public/pptx/scripts/office/soffice.py --headless --convert-to pdf SANDBOX_LAB.pptx >/dev/null; rm -f s-*.jpg; pdftoppm -jpeg -r 75 SANDBOX_LAB.pdf s
python3 -c "
from PIL import Image
import glob
F=sorted(glob.glob('s-*.jpg'));I=[Image.open(f) for f in F];w,h=I[0].size;o=Image.new('RGB',(w*2+10,(h+10)*4),'#888')
for i,x in enumerate(I):o.paste(x,(i%2*(w+10),i//2*(h+10)))
o.save('G.png');print(len(I),w,h)"
