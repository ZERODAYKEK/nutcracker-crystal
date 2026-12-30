"""power-on -> CLARA's bedroom, with the trainer ID and clock the letter needs"""
from route import *
import glob
HOUR,MINUTE=23,28
def a_bedroom(src):
    r=get(src); 
    for i in range(10):
        r.f(A,1)
        if '>NEW GAME' not in r.text(): break
    until(r,('Boy',)); r.f(0,6); press(r,D,lambda:'>Girl' in r.text()); r.f(0,2); press(r,A,lambda:'Girl' not in r.text())
    until(r,("o'clock",'What time')); r.f(0,8)
    k = D if HOUR>12 else U
    dial(r,'wInitHourBuffer',HOUR,k); r.f(0,6); r.tap(A,2,4)
    until(r,('What?','YES')); r.f(0,6); r.tap(A,2,4)
    until(r,('minutes','min.')); r.f(0,8); dial(r,'wInitMinuteBuffer',MINUTE,D if MINUTE>30 else U); r.f(0,6); r.tap(A,2,4)
    until(r,('Whoa','YES')); r.f(0,6); r.tap(A,2,4)
    print('clock set at frame',r.g.frames,'id',r.w('wPlayerID',2).hex())
    name_clara(r)
    for i in range(6000):
        if r.w('wMapStatus')==2 and r.w('wMapNumber') and r.w('wScriptRunning')==0 and '|' not in r.text(): break
        r.f((A,B)[i&1],1)
    r.f(0,8); print('bedroom',r.g.frames,'at',r.w('wXCoord'),r.w('wYCoord'),'map',r.w('wMapGroup'),r.w('wMapNumber'),'name',r.w('wPlayerName',8).hex(),'id',r.w('wPlayerID',2).hex(),'clock',r.w('hHours') if 'hHours' in S and False else '')
    return r
if __name__=='__main__':
    r=a_bedroom('id_d5c0_477_36'); put(r,'F_bedroom'); r.shot('/tmp/bed.png')
