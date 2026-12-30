# title: PIGEON POST
# author: A-shan
# desc: Three pigeon puzzles and a birthday letter.
# version: 1.1
import pyxel as P
from glyphs import GLYPHS
from itertools import permutations
W,H=256,248
ANS=['ACEDB','D','GECAB']
WORDS=['ROOST ORDER','THE WITNESSES','RING CIPHER']
ROWS=[('ABCDE',1,3),('DEFGC',1,2),('BAGFC',0,4),('GABDE',1,3),('ACFGE',0,4),('BEGAD',2,2)]
HINTS=['hint1','hint2','hint3']
BUTTON_GLYPHS={'BEGIN': ['00000000000000000000000000000000000000000000', '01100001100001100011000010001100000111111000', '01100001110001100101000011111100000000111000', '01101111110001100110000011111110000001100000', '01100001000001100000000011011011000011111000', '01100001100001100000000111111011000111001100', '01100001100001100000000101110001001100000110', '01101111100001100001000100110011001001110110', '01101101110001100011100111110011000011110110', '01101111000001111111000111001110000011011100', '00000000000000111110000000001100000001111000'], 'BACK': ['000000000000000000111111111000000000000', '001100000000000000000000000000111111000', '011100000111111000111111111000000111000', '000100011111011100110000011000001100000', '000100011000001100111111111000011111000', '000100000000001100110011000000111001100', '000100000000001100110011000001100000110', '000100000000011100111111111001001110110', '001110000011111000110011100000011110110', '011111000011100000101110110000011011100', '000000000000000001111100011000001111000', '000000000000000000000000000000000000000'], 'CHECK': ['0000000000000000000000000000000000000000000000000000000', '0110001100000001000000000011100000001000000000000000000', '0111111111100011111000000111110000001000000000110001000', '1111011110000000000000001110111000111100000000010001000', '0000111000000000011000011100011100111111110000111111110', '0011101100000111111000111111111100001110011011111111100', '0111111111000000110000000000000000011000001000110001000', '0100000001000001100000001111111000111000001000010111000', '0011111110000011110000001100011000111000011000010000000', '0011000110000110010000001000001000101000111000010000000', '0011000110001100011110001100011000001001110000011111100', '0011111110000000000100001111111000001000000000000000000', '0000000000000000000000000000000000000000000000000000000'], 'HINT': ['000000000000000000000000000000000', '001100000000010000000000011000000', '001100001000011000000000011000000', '001100111000001100001000011000000', '001111110000000100011000011110000', '001110000000000000111000011111100', '001100000000000001110000011001100', '001100000000000111100000011000000', '001100000000011110000000011000000', '001111111100011000000000011000000', '000001110000000000000000000000000'], 'NEXT': ['0000000000000000000000', '0000110000000000000000', '0110110000000000000000', '0110111111000001000000', '0001101111000011100000', '0001101111000110110000', '0000001100001100011000', '0010011100001100001100', '0110011100001000001110', '1100110110000000000111', '0001100011000000000010', '0001000001000000000000', '0000000000000000000000'], 'PLAY AGAIN': ['00000000000000000000000000000000000000000000', '00001000000000100000000000000000000000110000', '00011000000000111110000000000000001111111111', '01111000000000000000000000000000001101101100', '01111110000001111110000000000000001111111110', '00011000000001111111000111111111001101101100', '01111001100000000011001111111111101101111100', '01111110110000000011000000000000001000000000', '00010000110000000011000000000000001111111110', '00011000110000001110000000000000001001101100', '00011111100000111100000000000000011001111100', '00001111000000010000000000000000011111101110', '00000000000000000000000000000000000000000000'], 'A': ['000011110000', '000111110000', '000111111000', '000111111000', '001110111000', '001110011100', '001110011100', '011111111100', '011100001110', '011000001110', '111000001110'], 'B': ['01111111100', '01110001110', '01110001110', '01110001110', '01110001110', '01111111100', '01110001110', '01110001110', '01110001110', '01110001110', '01111111100'], 'C': ['00001111110', '00111000010', '01110000000', '01110000000', '01110000000', '01110000000', '01110000000', '01110000000', '01110000000', '00111000010', '00001111110'], 'D': ['011111111000', '011100011100', '011100001110', '011100001110', '011100000111', '011100000111', '011100000111', '011100001110', '011100001110', '011100011100', '011111111000'], 'E': ['0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111111110'], 'F': ['0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111000000'], 'G': ['000011111110', '001111000110', '011100000000', '011100000000', '011100000000', '011100011110', '011100001110', '011100001110', '011100001110', '001110001110', '000011111110']}

def score(a,b):
    return sum(x==y for x,y in zip(a,b)),sum(x!=y and x in b for x,y in zip(a,b))
def verify_puzzles():
    a=[''.join(p) for p in permutations('ABCDE') if p.index('B')==p.index('D')+1 and p.index('E')==p.index('A')+2 and p.index('C')<p.index('D') and p.index('C')!=0]
    b=[x for x in 'ABCDEF' if sum([x in 'BF',x not in 'AE',x in 'AD',x in 'CF',x not in 'BC',x!='E'])==4]
    c=[''.join(p) for p in permutations('ABCDEFG',5) if all(score(''.join(p),g)==(x,y) for g,x,y in ROWS)]
    assert [a,b,c]==[[x] for x in ANS], (a,b,c)

def jp(key,x,y,col=7,center=False):
    rows=GLYPHS[key]
    if center:x=(W-len(rows[0]))//2
    for yy,row in enumerate(rows):
        for xx,v in enumerate(row):
            if v=='1':P.pset(x+xx,y+yy,col)

def pigeon(x,y,c=7,wing=0):
    P.elli(x-15,y+14,44,7,1);P.tri(x-14,y+9,x-1,y+4,x+2,y+14,5)
    P.elli(x-2,y,29,20,c);P.elli(x+14,y-11,17,18,6);P.elli(x+2,y+3-wing,17,12,5)
    P.line(x+5,y+8-wing,x+15,y+10-wing,12);P.rect(x+19,y-5,8,7,10);P.rect(x+25,y-4,2,2,0);P.tri(x+30,y-2,x+36,y+1,x+30,y+4,9)
    P.line(x+7,y+19,x+5,y+23,8);P.line(x+15,y+19,x+14,y+23,8);P.line(x+3,y+23,x+8,y+23,8);P.line(x+12,y+23,x+17,y+23,8)

def little_pigeon(x,y,c=7,wing=0):
    # A small, animated passenger with a tail, iridescent neck and pink feet.
    P.elli(x-11,y+10,27,4,1)
    P.tri(x-12,y+4,x-2,y+1,x-1,y+10,5)
    P.elli(x-6,y,19,12,c)
    P.elli(x+6,y-6,10,11,6)
    P.elli(x-2,y+2-wing,12,7,5)
    P.line(x+8,y+1,x+11,y+3,11)
    P.pset(x+12,y-3,0)
    P.tri(x+15,y-2,x+19,y,x+15,y+1,9)
    P.line(x,y+11,x-1,y+14,8);P.line(x+6,y+11,x+5,y+14,8)
    P.pset(x-2,y+14,8);P.pset(x+4,y+14,8)

def letter(x,y):
    P.rect(x,y,23,15,7);P.rectb(x,y,23,15,9);P.line(x,y,x+11,y+9,9);P.line(x+22,y,x+11,y+9,9);P.circ(x+11,y+9,3,8)

class Game:
    def __init__(self,auto=False):
        verify_puzzles();P.init(W,H,title='PIGEON POST | Birthday Puzzle',fps=30,display_scale=3)
        P.colors[:]=[0x15293c,0x243d50,0x375469,0x7491a1,0xa1c5c7,0x8ca3ac,0xcbd4ce,0xffefd2,0xe27981,0xf0ae6b,0xe2d6c3,0x5b786c,0x596c8e,0xf1bcc2,0xdec690,0xb6d3a4]
        self.stage=-1;self.answer='';self.cursor=0;self.feedback='';self.hint=False;self.auto=auto;self.tick=0;self.auto_index=0;self.buttons=[]
        P.mouse(True);P.run(self.update,self.draw)
    def reset(self):self.stage=-1;self.answer='';self.cursor=0;self.feedback='';self.hint=False
    def select(self,s):
        n=len(ANS[self.stage])
        if s not in self.answer and len(self.answer)<n:self.answer+=s;self.feedback=''
    def check(self):
        if self.answer==ANS[self.stage]:self.feedback='good'
        else:self.feedback='retry'
    def next(self):
        self.stage+=1;self.answer='';self.feedback='';self.hint=False;self.cursor=0
    def activate(self,label):
        if self.stage==-1:self.next();return
        if self.stage==3:self.reset();return
        if self.feedback=='good':self.next();return
        if label=='BACK':self.answer=self.answer[:-1];self.feedback=''
        elif label=='CHECK':self.check()
        elif label=='HINT':self.hint=not self.hint
        else:self.select(label)
    def update(self):
        self.tick+=1
        if self.auto:
            if self.tick==15:self.next()
            if self.tick==35:P.screen.save('puzzle1.png',scale=3);self.select("B");self.check();assert self.feedback=="retry";self.answer="";[self.select(c) for c in ANS[0]];self.check();assert self.feedback=="good"
            if self.tick==50:self.next()
            if self.tick==70:P.screen.save('puzzle2.png',scale=3);self.select(ANS[1]);self.check();assert self.feedback=="good"
            if self.tick==85:self.next()
            if self.tick==105:P.screen.save('puzzle3.png',scale=3);[self.select(c) for c in ANS[2]];self.check();assert self.feedback=="good"
            if self.tick==120:self.next()
            if self.tick==140:P.screen.save('birthday.png',scale=3);P.quit()
            return
        if P.btnp(P.KEY_R):self.reset();return
        if not self.buttons:return
        if P.btnp(P.KEY_LEFT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_LEFT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_UP,8,4):self.cursor=(self.cursor-1)%len(self.buttons)
        if P.btnp(P.KEY_RIGHT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_RIGHT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_DOWN,8,4):self.cursor=(self.cursor+1)%len(self.buttons)
        if P.btnp(P.KEY_RETURN) or P.btnp(P.KEY_SPACE) or P.btnp(P.GAMEPAD1_BUTTON_A) or P.btnp(P.GAMEPAD1_BUTTON_START):self.activate(self.buttons[min(self.cursor,len(self.buttons)-1)][4]);return
        if 0<=self.stage<3 and self.feedback!='good':
            if P.btnp(P.GAMEPAD1_BUTTON_B) or P.btnp(P.GAMEPAD1_BUTTON_BACK):self.activate('BACK');return
            if P.btnp(P.GAMEPAD1_BUTTON_X):self.activate('CHECK');return
            if P.btnp(P.GAMEPAD1_BUTTON_Y):self.activate('HINT');return
        if P.btnp(P.MOUSE_BUTTON_LEFT):
            for i,(x,y,w,h,label) in enumerate(self.buttons):
                if x<=P.mouse_x<x+w and y<=P.mouse_y<y+h:self.cursor=i;self.activate(label);return
    def btn(self,x,y,w,h,label):
        i=len(self.buttons);self.buttons.append((x,y,w,h,label))
        selected=i==self.cursor
        P.rect(x,y,w,h,12 if selected else 2);P.rectb(x,y,w,h,14 if selected else 3)
        if selected:P.rect(x+1,y+1,w-2,2,14)
        if label in BUTTON_GLYPHS:
            rows=BUTTON_GLYPHS[label];xx=x+(w-len(rows[0]))//2;yy=y+(h-len(rows))//2
            for j,row in enumerate(rows):
                for k,v in enumerate(row):
                    if v=='1':P.pset(xx+k,yy+j,7)
        else:
            # Twice-size letter from the 4x6 Pyxel font, using an independent image.
            P.text(x+(w-4)//2,y+(h-6)//2,label,7)
            # High contrast selected letters are also underlined.

    def header(self):
        P.rect(0,0,W,26,1);P.text(8,5,'PIGEON POST',7);P.text(8,15,'BIRTHDAY DELIVERY / 2026',4)
        for i in range(3):P.rect(199+16*i,8,11,11,9 if i<=self.stage-1 else 2);P.text(202+16*i,11,str(i+1),0 if i<self.stage else 4)
    def flock(self,t):
        P.rect(0,214,W,34,1);P.line(0,244,W,244,3)
        n=5 if self.stage in (-1,0) else 6 if self.stage==1 else 7
        for i in range(n):
            x=(i+0.5)*W/n
            y=227+((t//15+i)%3==0)
            little_pigeon(int(x)-3,y,[7,6,10,5,7,6,10][i],(t//8+i)%2)
    def draw(self):
        P.cls(0);self.buttons=[];self.header();t=self.tick;self.flock(t)
        if self.stage==-1:
            P.rect(8,33,240,178,1);P.rectb(8,33,240,178,3)
            P.elli(31,45,76,25,2);P.elli(160,47,66,18,2)
            little_pigeon(44,86,6,(t//10)%2);little_pigeon(193,89,10,(t//11)%2)
            pigeon(109,78,7,(t//10)%3);letter(152,93)
            P.text(88,44,'SPECIAL DELIVERY',9);jp('intro',18,122);jp('intro2',18,140);P.text(80,159,'3 LOGIC PUZZLES',4)
            self.btn(69,177,118,25,'BEGIN');return
        if self.stage==3:
            P.rect(8,33,240,178,1);P.rectb(8,33,240,178,14)
            for i in range(55):
                x=(i*37+7)%230+12;y=38+(i*29+t*(1+i%3))%147;P.rect(x,y,2,3,[8,9,14,15][i%4])
            pigeon(106,52,7,(t//9)%3);letter(150,66)
            little_pigeon(43,64,6,(t//9)%2);little_pigeon(203,66,10,(t//9+1)%2)
            P.rect(20,95,216,58,0);jp('clear',0,100,9,True);jp('final',0,130,7,True);P.text(88,161,'HAPPY BIRTHDAY!',13);self.btn(73,183,110,20,'PLAY AGAIN');return
        P.rect(6,31,244,180,1);P.rectb(6,31,244,180,3);P.text(12,36,'0'+str(self.stage+1)+' / '+WORDS[self.stage],9)
        if self.stage==0:
            jp('route',12,47)
            for i,k in enumerate(['r1','r2','r3']):jp(k,12,65+16*i)
            for i in range(5):
                x=25+42*i;P.rect(x,116,35,24,0);P.rectb(x,116,35,24,3);P.text(x+15,124,self.answer[i] if i<len(self.answer) else '_',9)
        elif self.stage==1:
            jp('truth',12,47);jp('truth2',12,61)
            for i,k in enumerate(['t1','t2','t3','t4','t5','t6']):jp(k,14+(i%2)*119,78+(i//2)*15)
            P.rect(95,126,66,17,0);P.text(110,132,'LETTER: '+self.answer,9)
        else:
            jp('code',12,47);jp('code2',12,61)
            for i,(g,x,y) in enumerate(ROWS):
                yy=79+i*10;P.text(25,yy,g,7);P.text(75,yy,str(x)+' / '+str(y),9)
            P.rect(143,82,90,49,0);P.text(151,88,'RING SEQUENCE',4);P.text(153,110,self.answer+'_'*(5-len(self.answer)),9)
        if self.feedback=='good':
            P.rect(12,140,232,41,0);jp('good',0,145,15,True);self.btn(82,160,92,18,'NEXT');return
        if self.feedback=='retry':jp('retry',12,142,13)
        elif self.hint:jp(HINTS[self.stage],12,142,15)
        else:P.text(12,145,'TAP A BUTTON / USE ARROWS',4)
        letters='ABCDE' if self.stage==0 else 'ABCDEF' if self.stage==1 else 'ABCDEFG'
        for i,s in enumerate(letters):
            x=11+i*34;self.btn(x,159,30,20,s)
            if s in self.answer:P.line(x+6,176,x+23,176,8)
        self.btn(12,187,66,18,'BACK');self.btn(84,187,78,18,'CHECK');self.btn(168,187,76,18,'HINT')

if __name__=='__main__':
    import sys
    Game('--auto-smoke' in sys.argv)

