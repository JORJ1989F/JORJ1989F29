import sys,importlib,time
from multiprocessing import Pool
import lm
def one(a):
    m,f=a;M=importlib.import_module(m);lm.start(hash(f)%99991 if False else sum(map(ord,f)));getattr(M,f)();lm.finish(f)
if __name__=='__main__':
    want=sys.argv[2:];J=[]
    for m in sys.argv[1].split(','):
        M=importlib.import_module(m);J+=[(m,f) for f in dir(M) if f.startswith(('L_','K_')) and (not want or f[2:] in want or f in want)]
    with Pool(3) as p:
        for r in [p.apply_async(one,(j,)) for j in J]:r.get()
