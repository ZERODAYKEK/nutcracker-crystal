"""plays a recorded input log from power-on on a fresh emulator. No memory is written, nothing is loaded."""
import sys, json; from run import *
def replay(log, seed=1, onframe=None, rate=48000):
    g=boot(seed,rate)
    for e in log:
        if e[0]=='P': g.keys(0); g.run(e[1]); g.power()
        elif e[0]=='T': g.keys(e[1]); g.run(e[2])
        else:
            for _ in range(e[1]):
                g.frame(e[0])
                if onframe: onframe(g,e[0])
    return g
if __name__=='__main__':
    from steps import get
    r=get('F_stage2'); json.dump(r.log,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','evidence','route.json'),'w')); ref=r.g.w((1,0xd4f4),23)
    presses=sum(1 for i,e in enumerate(r.log) if e[0] not in('P',) and (e[1] if e[0]=='T' else e[0]) and (i==0 or r.log[i-1][0]!=e[0]))
    print('log entries',len(r.log),'approx presses',presses)
    for seed in (1,2,3,77,12345):
        g=replay(r.log,seed); print('seed',seed,'pc',hex(g.regs()['pc']),'loader ok',g.w((1,0xd4f4),23)==ref,'ticks',g.ticks,'frames',g.frames,flush=True)
