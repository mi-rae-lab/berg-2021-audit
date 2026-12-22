"""Optional aggregate image check. Supply a local, lawfully obtained journal PDF."""
from hashlib import sha256
from pathlib import Path
from statistics import mean
from math import sqrt
from subprocess import run
from tempfile import TemporaryDirectory
import sys
from PIL import Image

def midpoint(image, x, guess, axis=False):
    # Search a seven-row neighborhood of the manually located tick or cap.
    left, width, threshold, count = (x,11,100,11) if axis else (x-15,31,80,26)
    selected = [row for row in range(guess-3,guess+4)
                if sum(image.getpixel((col,row))<threshold
                       for col in range(left,left+width))>=count]
    if not (3<=len(selected)<=6 and selected==list(range(min(selected),max(selected)+1))):
        raise ValueError("Inspect changed image or stroke alignment")
    return mean(selected)

def read(image, size, ticks, xs, tops, bottoms, span):
    assert image.size==size and image.mode=="L"
    x0,zero,high = ticks
    zero,high = [midpoint(image,x0,y,True) for y in (zero,high)]
    u = [midpoint(image,x,y) for x,y in zip(xs,tops)]
    v = [midpoint(image,x,y) for x,y in zip(xs,bottoms)]
    print("axis zero, maximum",zero,high,"caps",u,v)
    factor = span/(zero-high)
    values = [(zero-(a+b)/2)*factor for a,b in zip(u,v)]
    half = [(b-a)/2 for a,b in zip(u,v)]
    print("means",values,"SEMs",[x*factor for x in half])
    return values,half,zero-high

def rms(xs):
    return sqrt(mean(x*x for x in xs))

def main(pdf):
    digest=sha256(pdf.read_bytes()).hexdigest()
    print("PDF SHA256",digest)
    if not __debug__ or digest!="8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197":
        raise SystemExit("Use the inspected PDF version with assertions enabled")
    with TemporaryDirectory() as directory:
        dest = Path(directory)/"fig"
        run(["pdfimages","-png","-f","6","-l","7",str(pdf.resolve()),str(dest)],check=True)
        with Image.open(str(dest)+"-000.png") as im:
            m,h,s = read(im,(1553,1145),(808,1030,548),[869,1015,1161,1308],
                         [878,807,791,765],[955,891,857,842],100)
        assert all(abs(a-b)<0.5 for a,b in zip(m,[23,37,43,47]))
        want = sqrt((35+10.06)*sum((a-mean(m))**2 for a in m)/(36*(4*4.07-10.06)))
        obs = rms(h)*100/s
        change = abs(want/obs-1)*max(h)
        print("RMS read, required, largest cap shift in pixels",obs,want,change)
        assert change<1
        for e in [1,2]:
            print("RMS sensitivity",e,"px",rms([v-e for v in h])*100/(s+2*e),
                  rms([v+e for v in h])*100/(s-2*e))
        with Image.open(str(dest)+"-001.png") as im:
            q,_,s = read(im,(1553,1077),(128,962,554),[185,324,463,602],
                         [929,829,827,810],[956,880,874,859],10)
        for e in [1,2,3]:
            print("Noise SQ midpoint uncertainty",e,"px",20*e/s,
                  "overlap with nearest tenth bins",
                  [abs(a-b)<=.05+20*e/s for a,b in zip(q,[.6,2.7,2.9,3.4])])
if __name__=="__main__":
    main(Path(sys.argv[1]))
