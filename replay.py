"""EarthBound (US) arbitrary code execution, replayed from power-on with button presses only.

    python replay.py --rom EarthBound.sfc --snesbreaker path/to/snesbreaker

--program picks the screen: warning, gamepack or both. Results go to out/.
"""
import argparse,hashlib,os,subprocess,sys
SHA1='d67a8ef36ef616bc39306aa1b486e1bd3047815a'
# SHA-1 of the picture file SNESBreaker writes 120 frames after the last button.
PICTURE={'warning':'89cc4909c90119723102e7a1c5d0b35b7ec0f894','gamepack':'d6ae0b1029055e174086d5139e57600789d9c2e5'}
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'out')
ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--rom',required=True)
ap.add_argument('--snesbreaker',required=True,help='the snesbreaker program')
ap.add_argument('--program',choices=['warning','gamepack','both'],default='both')
A=ap.parse_args()
if hashlib.sha1(open(A.rom,'rb').read()).hexdigest()!=SHA1: sys.exit(f'Wrong ROM. It must be the US version without a header, SHA-1 {SHA1}')
os.makedirs(OUT,exist_ok=True); ok=True
for name in PICTURE if A.program=='both' else [A.program]:
    movie=os.path.join(OUT,name+'.sbm'); png=os.path.join(OUT,name+'.png'); total=0
    with open(movie,'w',newline='\n') as f:
        f.write('snesbreaker movie 1\n')
        for l in open(os.path.join(HERE,'inputs',name+'.txt')):
            a,b,n=l.split(); total+=int(n); f.write(f'{a} {b}\n'*int(n))
    if os.path.exists(png): os.remove(png)
    print(f'{name}: playing {total:,} frames. SNESBreaker prints nothing until the end.',flush=True)
    r=subprocess.run([os.path.abspath(A.snesbreaker),'run',os.path.abspath(A.rom),'--movie',movie,'--frames',str(total+120),'--png',png])
    good=r.returncode==0 and os.path.exists(png) and hashlib.sha1(open(png,'rb').read()).hexdigest()==PICTURE[name]
    ok&=good; print(f'{name}: '+(f'CODE RAN, see {png}' if good else 'FAILED'),flush=True)
sys.exit(0 if ok else 1)
