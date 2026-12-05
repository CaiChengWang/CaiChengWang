"""Build the NIGHT SHIFT pixel scene. Install Pillow, then run this file with Python."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw

WIDTH, HEIGHT = 480, 210
SCALE = 2
FRAMES = 96
OUTPUT = Path(__file__).resolve().parents[1] / "assets"

# All sprites, including the sign lettering, live on this grid.
COLORS = """
090f20 10152b 151b34 19203d 202846 293657 354161 405270
362e50 493451 674262 9c5b71 d58180 f9a887 ffd4a2 fff1d0
102432 143441 194751 245862 307079 428e91 6cb5ad 9edace
233246 304259 41566a 596c7b 738594 b1b7b0 e7debd fff2cf
3e293f 683344 984454 cd5361 f07576 ff9589 ffc3a0 ffe6bb
1b4054 235977 367b91 41a3ac 64ced1 9be9db d7f9dc 24223b
""".split()
PALETTE = bytes.fromhex("".join(COLORS)).ljust(768, b"\0")
GLYPHS = {
    "N": ["10001","11001","11001","10101","10011","10011","10001"],
    "I": ["111","010","010","010","010","010","111"],
    "G": ["01111","11000","10000","10111","10001","11001","01111"],
    "H": ["10001","10001","10001","11111","10001","10001","10001"],
    "T": ["11111","00100","00100","00100","00100","00100","00100"],
    "S": ["01111","11000","10000","01110","00001","00011","11110"],
    "F": ["11111","10000","10000","11110","10000","10000","10000"],
}
def lettering(d, word, x, y, size, color):
    for char in word:
        rows = GLYPHS[char]
        for row, bits in enumerate(rows):
            for col, bit in enumerate(bits):
                if bit == "1":
                    px, py = x + col*size, y + row*size
                    d.rectangle((px, py, px+size-1, py+size-1), fill=color)
        x += (len(rows[0])+1)*size

def facade(d, x, roof, w, bottom, style, rng):
    """A tower with lit rooms, stepped parapet and mechanical rooftop."""
    face, shade, trim, lights = style
    d.rectangle((x, roof, x+w, bottom), fill=face)
    d.rectangle((x+w-4, roof+3, x+w, bottom), fill=shade)
    d.line((x, roof, x+w-4, roof), fill=trim)
    d.rectangle((x+3, roof-3, x+w//2, roof-1), fill=face)
    if w > 12:
        mast = x+w//2
        d.line((mast, roof-1, mast, roof-rng.randrange(4,15)), fill=trim)
    for y in range(roof+5, bottom-1, 5):
        for col in range(x+2, x+w-4, 4):
            if rng.random() < .40:
                d.line((col,y,col+rng.choice((0,1,1,2)),y),fill=rng.choice(lights))

def cable(d, a, b, sag, color):
    pts = []
    for x in range(a[0], b[0]+1):
        t=(x-a[0])/(b[0]-a[0])
        pts.append((x,round(a[1]*(1-t)+b[1]*t+4*sag*t*(1-t))))
    d.line(pts, fill=color)

def billboard(d):
    # A roof-mounted lightbox, with an offset housing and independent tube lettering.
    for x in (22, 133):
        d.rectangle((x,111,x+3,140),fill=0)
        d.line((x,136,x+13,112),fill=25)
    d.polygon([(10,27),(149,27),(155,33),(155,109),(149,115),(10,115),(6,111),(6,31)],fill=0)
    d.line([(8,33),(13,28),(148,28),(152,32)],fill=26)
    d.line([(152,34),(152,109),(148,112),(11,112)],fill=18)
    for y in range(34,109,3):
        d.line((11,y,148,y),fill=1)
    for label,y in (("NIGHT",37),("SHIFT",73)):
        lettering(d,label,19,y+2,4,34)
        lettering(d,label,18,y+1,4,36)
        lettering(d,label,17,y,4,31)
    for x in range(132,146,4):
        d.line((x,103,x+2,101), fill=35)
    for x,y in ((10,32),(149,32),(10,108),(149,108)):
        d.point((x,y),fill=27)

def street(d, rng):
    d.rectangle((0,162,WIDTH,HEIGHT),fill=1)
    for y in range(165,HEIGHT):
        for _ in range(11):
            x=rng.randrange(WIDTH)
            d.line((x,y,min(WIDTH,x+rng.randint(1,11)),y),fill=rng.choice((2,3,16,24,1)))
    for x,pool in ((53,(33,34,35)),(179,(17,19,20)),(279,(24,40,42)),(397,(33,34,36)),(453,(18,20,22))):
        for _ in range(100):
            y=rng.randint(165,208); spread=(y-160)//3+2
            start=x+rng.randint(-spread,spread)
            d.line((start,y,start+rng.randint(1,6),y),fill=rng.choice(pool))
    # A tiny late-night kiosk and its reflected light.
    d.rectangle((11,158,90,191),fill=0)
    d.rectangle((16,164,58,181),fill=34)
    d.rectangle((18,166,55,177),fill=13)
    for x in (20,27,36,43,50):
        d.rectangle((x,169,x+3,177), fill=rng.choice((33,34,10,11)))
        d.line((x,168,x+3,168),fill=14)
    for x in (16,34,54):
        d.rectangle((x,163,x+2,182),fill=24)
    d.rectangle((15,181,59,184),fill=25)
    d.rectangle((62,164,80,181),fill=17)
    for y in range(167,180,3): d.line((63,y,78,y),fill=24)
    d.polygon([(7,161),(15,154),(85,154),(92,161)],fill=33)
    d.line((11,160,89,160),fill=37)
    d.line((15,155,84,155),fill=36)
    # Near-side rail and transverse expansion joints.
    d.line([(307,209),(389,190),(479,182)],fill=25)
    for x in (314,350,391,437,473):
        y=round(207-(x-314)*.15)
        d.rectangle((x,y-8,x+1,y+2),fill=0)
    d.line([(305,201),(388,182),(479,174)],fill=26)
    d.line([(305,202),(388,183),(479,175)],fill=0)

def background():
    rng=Random(89)
    im=Image.new("P",(WIDTH,HEIGHT),0)
    im.putpalette(PALETTE)
    d=ImageDraw.Draw(im)
    for top,bottom,col in [(0,28,2),(29,51,3),(52,70,4),(71,99,5),(100,128,6)]:
        d.rectangle((0,top,WIDTH,bottom),fill=col)
    for _ in range(105):
        d.point((rng.randrange(WIDTH),rng.randrange(83)),fill=rng.choice((4,5,6,27)))
    # Dither the edge of each band at pixel scale.
    for y,col in [(29,2),(52,3),(71,4)]:
        for x in range(0,WIDTH,2): d.point((x,y),fill=col)
    d.ellipse((306,8,369,71),fill=12)
    for y in range(10,71):
        for x in range(307,370):
            if (x-337.5)**2+(y-39.5)**2 < 31**2:
                if y<38: c=14 if (x+y)%6 else 13
                else: c=13 if y<53 else (12 if y%4 else 10)
                d.point((x,y),fill=c)
    for x,y,length in [(289,28,37),(325,47,66),(311,59,34),(355,17,29)]:
        d.line((x,y,x+length,y),fill=5 if y>40 else 4)
    for x in range(-4,WIDTH,10):
        roof=rng.randrange(66,103)
        facade(d,x,roof,rng.randint(8,15),126,(5,4,6,(6,7,26)),rng)
    mid=[(-8,64,29),(19,59,24),(56,80,25),(86,53,24),(119,67,25),(151,57,19),
         (176,81,16),(197,48,20),(222,42,28),(254,64,20),(281,54,22),(310,86,15),
         (332,76,20),(357,65,23),(383,44,22),(408,55,24),(444,58,31)]
    for x,y,w in mid: facade(d,x,y,w,136,(24,3,26,(25,26,27,20,11,42)),rng)
    near=[(-8,39,30),(44,67,26),(96,69,28),(152,90,30),(187,66,18),
          (240,56,28),(277,87,19),(299,70,19),(368,57,24),(410,27,29),(448,38,34)]
    for x,y,w in near: facade(d,x,y,w,151,(16,1,18,(17,19,20,21,34,42)),rng)
    # Bespoke silhouettes: a split-crown tower, neon fins, and a hanging sign.
    d.rectangle((219,49,232,135),fill=17)
    d.polygon([(219,49),(219,38),(223,35),(223,49)],fill=25)
    d.line((220,40,220,83),fill=43)
    for y in range(55,125,4): d.line((222,y,229,y),fill=19 if y%3 else 21)
    d.rectangle((257,70,262,91),fill=32)
    for y in range(72,89,4): d.line((258,y,261,y),fill=37)
    d.line((426,27,426,10),fill=25);d.point((426,9),fill=36)
    d.line((413,30,413,104),fill=42);d.line((415,32,415,50),fill=44)
    for y in range(49,114,8): d.line((449,y,466,y),fill=20)
    d.rectangle((391,83,398,111),fill=33)
    for y in (86,93,100):d.line([(393,y),(396,y),(396,y+3),(393,y+3)],fill=37)
    billboard(d)
    cable(d,(0,11),(202,-6),13,0);cable(d,(0,13),(202,-6),14,1)
    cable(d,(296,-7),(479,6),10,1)
    for x in range(0,WIDTH,17):
        d.rectangle((x,146,x+11,166),fill=0)
        d.line((x+1,148,x+1,165),fill=24)
    street(d,rng)
    return im

def viaduct(d):
    d.rectangle((0,145,479,151),fill=1)
    d.line((0,145,479,145),fill=22)
    d.line((0,147,479,147),fill=25)
    for x in range(-20,500,25):
        d.line([(x,149),(x+10,155),(x+22,149)],fill=25)
    for x in (102,211,329,453):
        d.polygon([(x-9,151),(x+12,151),(x+5,159),(x+4,177),(x,178),(x-1,159)],fill=24)
        d.line((x+4,160,x+4,176),fill=18)
    for x in range(6,480,28):
        d.line((x,142,x,144),fill=24)

def train(d, front):
    """A right-facing three-car electric train in night livery."""
    length=45
    for car in range(3):
        end=front-car*(length+2)
        start=end-length
        if end<0 or start>=WIDTH: continue
        points=[(start,142),(start,134),(start+3,130),(end-7,130),(end,136),(end,142)]
        d.polygon(points,fill=34)
        d.line((start+3,130,end-7,130),fill=29)
        d.rectangle((start+2,134,end-6,137),fill=17)
        for x in range(start+4,end-9,6):
            d.rectangle((x,133,x+3,136),fill=23 if (x-start)%3 else 44)
            d.point((x+2,136),fill=20)
        d.line((start+2,138,end-2,138),fill=37)
        d.rectangle((start+2,141,end-1,143),fill=24)
        for x in (start+5,end-9):d.rectangle((x,143,x+4,144),fill=0)
        if car==0:
            d.line([(end-7,131),(end-3,134),(end-2,135)],fill=44)
            d.line((end-2,138,end,138),fill=31)

def render(base, step, drops):
    im=base.copy();d=ImageDraw.Draw(im)
    # 96 steps x 6 columns equals one exact traversal of the repeat interval.
    x=(383+step*6)%576
    for front in (x-576,x,x+576): train(d,front)
    viaduct(d)
    for a,b in drops:
        px=(a-step*5)%WIDTH;py=(b+step*7)%168
        # Rain is deliberately sparse across the billboard lettering.
        if 7<=px<=154 and 25<=py<=114:continue
        d.line((px,py,px-1,py+2),fill=25 if py<90 else 19)
    for x,y,phase in [(178,192,0),(392,198,3),(274,185,5)]:
        age=(step+phase*4)%24
        if age<10:
            w=1+age//2
            d.line((x-w,y,x+w,y),fill=19 if age<6 else 17)
    return im.resize((WIDTH*SCALE,HEIGHT*SCALE),Image.Resampling.NEAREST)

def main():
    OUTPUT.mkdir(exist_ok=True)
    base=background();rng=Random(406)
    drops=[(rng.randrange(WIDTH),rng.randrange(168)) for _ in range(44)]
    frames=[render(base,i,drops) for i in range(FRAMES)]
    frames[0].save(OUTPUT/"night-shift.png",optimize=True)
    frames[0].save(OUTPUT/"night-shift.gif",save_all=True,append_images=frames[1:],
                   duration=100,loop=0,disposal=1,optimize=True)

if __name__=="__main__":
    main()

