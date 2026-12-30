# title: PIGEON POST
# author: A-shan
# desc: Three pigeon puzzles and a birthday letter.
# version: 1.2
import pyxel as P
from glyphs import GLYPHS
from itertools import permutations
import random,time
from datetime import datetime,date,timezone,timedelta
W,H=256,248
BONUS_LIMIT_SECONDS=300
ANS=['ACEDB','D','GECAB','23549']
WORDS=['ROOST ORDER','THE WITNESSES','RING CIPHER','SECRET NEST']
ROWS=[('ABCDE',1,3),('DEFGC',1,2),('BAGFC',0,4),('GABDE',1,3),('ACFGE',0,4),('BEGAD',2,2)]
HINTS=['hint1','hint2','hint3','secret_hint']
BUTTON_GLYPHS={'BEGIN': ['00000000000000000000000000000000000000000000', '01100001100001100011000010001100000111111000', '01100001110001100101000011111100000000111000', '01101111110001100110000011111110000001100000', '01100001000001100000000011011011000011111000', '01100001100001100000000111111011000111001100', '01100001100001100000000101110001001100000110', '01101111100001100001000100110011001001110110', '01101101110001100011100111110011000011110110', '01101111000001111111000111001110000011011100', '00000000000000111110000000001100000001111000'], 'BACK': ['000000000000000000111111111000000000000', '001100000000000000000000000000111111000', '011100000111111000111111111000000111000', '000100011111011100110000011000001100000', '000100011000001100111111111000011111000', '000100000000001100110011000000111001100', '000100000000001100110011000001100000110', '000100000000011100111111111001001110110', '001110000011111000110011100000011110110', '011111000011100000101110110000011011100', '000000000000000001111100011000001111000', '000000000000000000000000000000000000000'], 'CHECK': ['0000000000000000000000000000000000000000000000000000000', '0110001100000001000000000011100000001000000000000000000', '0111111111100011111000000111110000001000000000110001000', '1111011110000000000000001110111000111100000000010001000', '0000111000000000011000011100011100111111110000111111110', '0011101100000111111000111111111100001110011011111111100', '0111111111000000110000000000000000011000001000110001000', '0100000001000001100000001111111000111000001000010111000', '0011111110000011110000001100011000111000011000010000000', '0011000110000110010000001000001000101000111000010000000', '0011000110001100011110001100011000001001110000011111100', '0011111110000000000100001111111000001000000000000000000', '0000000000000000000000000000000000000000000000000000000'], 'HINT': ['000000000000000000000000000000000', '001100000000010000000000011000000', '001100001000011000000000011000000', '001100111000001100001000011000000', '001111110000000100011000011110000', '001110000000000000111000011111100', '001100000000000001110000011001100', '001100000000000111100000011000000', '001100000000011110000000011000000', '001111111100011000000000011000000', '000001110000000000000000000000000'], 'NEXT': ['0000000000000000000000', '0000110000000000000000', '0110110000000000000000', '0110111111000001000000', '0001101111000011100000', '0001101111000110110000', '0000001100001100011000', '0010011100001100001100', '0110011100001000001110', '1100110110000000000111', '0001100011000000000010', '0001000001000000000000', '0000000000000000000000'], 'PLAY AGAIN': ['00000000000000000000000000000000000000000000', '00001000000000100000000000000000000000110000', '00011000000000111110000000000000001111111111', '01111000000000000000000000000000001101101100', '01111110000001111110000000000000001111111110', '00011000000001111111000111111111001101101100', '01111001100000000011001111111111101101111100', '01111110110000000011000000000000001000000000', '00010000110000000011000000000000001111111110', '00011000110000001110000000000000001001101100', '00011111100000111100000000000000011001111100', '00001111000000010000000000000000011111101110', '00000000000000000000000000000000000000000000'], 'A': ['000011110000', '000111110000', '000111111000', '000111111000', '001110111000', '001110011100', '001110011100', '011111111100', '011100001110', '011000001110', '111000001110'], 'B': ['01111111100', '01110001110', '01110001110', '01110001110', '01110001110', '01111111100', '01110001110', '01110001110', '01110001110', '01110001110', '01111111100'], 'C': ['00001111110', '00111000010', '01110000000', '01110000000', '01110000000', '01110000000', '01110000000', '01110000000', '01110000000', '00111000010', '00001111110'], 'D': ['011111111000', '011100011100', '011100001110', '011100001110', '011100000111', '011100000111', '011100000111', '011100001110', '011100001110', '011100011100', '011111111000'], 'E': ['0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111111110'], 'F': ['0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111111110', '0111000000', '0111000000', '0111000000', '0111000000', '0111000000'], 'G': ['000011111110', '001111000110', '011100000000', '011100000000', '011100000000', '011100011110', '011100001110', '011100001110', '011100001110', '001110001110', '000011111110'], '1': ['0001111000', '0010111000', '0000111000', '0000111000', '0000111000', '0000111000', '0000111000', '0000111000', '0000111000', '0000111000', '0011111111'], '2': ['0011111000', '0110011110', '0000001110', '0000001110', '0000001110', '0000011100', '0000111100', '0001111000', '0011110000', '0111100000', '0111111110'], '3': ['0011111100', '0110011110', '0000001110', '0000001110', '0000011110', '0001111100', '0000011110', '0000001110', '0000001110', '0100011110', '0011111100'], '4': ['0000011100', '0000111100', '0001111100', '0011111100', '0011011100', '0111011100', '0110011100', '0111111111', '0000011100', '0000011100', '0000011100'], '5': ['0111111110', '0111000000', '0111000000', '0111000000', '0111111100', '0110011110', '0000001110', '0000001111', '0000001110', '0110011110', '0011111100'], '6': ['0001111100', '0011100010', '0111000000', '0111000000', '0111111100', '0111101110', '0111000111', '0111000111', '0111000111', '0011101110', '0001111100'], '7': ['0111111110', '0000001110', '0000001110', '0000011110', '0000011100', '0000111100', '0000111000', '0001111000', '0001110000', '0001110000', '0011100000'], '8': ['0011111100', '0111001110', '0111001110', '0111001110', '0011001110', '0011111100', '0111001110', '0111000111', '0111000111', '0111001110', '0011111100'], '9': ['0001111000', '0111001100', '0111001110', '0111001110', '0111001111', '0111001111', '0011111111', '0000001110', '0000001110', '0110011100', '0011111000']}

def score(a,b):
    return sum(x==y for x,y in zip(a,b)),sum(x!=y and x in b for x,y in zip(a,b))
def verify_puzzles():
    a=[''.join(p) for p in permutations('ABCDE') if p.index('B')==p.index('D')+1 and p.index('E')==p.index('A')+2 and p.index('C')<p.index('D') and p.index('C')!=0]
    b=[x for x in 'ABCDEF' if sum([x in 'BF',x not in 'AE',x in 'AD',x in 'CF',x not in 'BC',x!='E'])==4]
    c=[''.join(p) for p in permutations('ABCDEFG',5) if all(score(''.join(p),g)==(x,y) for g,x,y in ROWS)]
    d=[''.join(map(str,p)) for p in permutations(range(1,10),5) if p[0]+p[1]==p[2] and p[2]+p[3]==p[4] and p[1]+p[3]==7 and p[0]*p[3]==8]
    assert [a,b,c,d]==[[x] for x in ANS], (a,b,c,d)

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

BIRTHDAY=date(2026,12,31)
JST=timezone(timedelta(hours=9))
def birthday_open():
    return datetime.now(JST).date()>=BIRTHDAY

def make_round(previous=None):
    # Relabel each logical puzzle independently; one-to-one renaming preserves
    # the unique solution and clue difficulty while changing the actual answers.
    maps=[]
    answers=[]
    for i,letters in enumerate(('ABCDE','ABCDEF','ABCDEFG')):
        while True:
            perm=list(letters);random.shuffle(perm)
            m=dict(zip(letters,perm))
            ans=''.join(m[c] for c in ANS[i])
            if previous is None or ans!=previous[i]:break
        maps.append(m);answers.append(ans)
    a,b,c=maps
    clues=[f"{a['B']}は{a['D']}のすぐ右。",f"{a['E']}は{a['A']}の2つ右。",f"{a['C']}は{a['D']}より左、先頭ではない。"]
    def msg(*xs):return ''.join(b[x] for x in xs)
    statements={
        b['A']:f"{b['B']}か{b['F']}が持つ",
        b['B']:f"{b['A']}でも{b['E']}でもない",
        b['C']:f"{b['A']}か{b['D']}が持つ",
        b['D']:f"{b['C']}か{b['F']}が持つ",
        b['E']:f"{b['B']}でも{b['C']}でもない",
        b['F']:f"{b['E']}ではない"
    }
    testimonies=[f"{k}: {v}" for k,v in sorted(statements.items())]
    rows=[(''.join(c[x] for x in g),x,y) for g,x,y in ROWS]
    random.shuffle(rows)
    return answers+[ANS[3]],clues,testimonies,rows

def time_text(seconds):
    return f"{int(seconds)//60:02d}:{seconds%60:04.1f}"

CHAR_BITMAPS={'F': (6, ['000000', '000000', '000000', '000000', '011111', '011111', '011000', '011000', '011111', '011110', '011000', '011000', '011000']), 'D': (8, ['00000000', '00000000', '00000000', '00000000', '01111100', '01111110', '01100110', '01100110', '01100110', '01100110', '01100110', '01111110', '01111100']), 'が': (11, ['00000000000', '00000000000', '00000000000', '00000000110', '00011000111', '00011000100', '01111110110', '01111111110', '00110011011', '00110011010', '00100010000', '01100110000', '01111110000']), 'は': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '01100001100', '01100001110', '01101111110', '01100001100', '01100001100', '01100001100', '01101111100', '01101101110', '01101111000']), 'で': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '01111111110', '01111111100', '00000100010', '00001101110', '00001000100', '00001000000', '00001100000', '00001110000', '00000111100']), 'E': (7, ['0000000', '0000000', '0000000', '0000000', '0111110', '0111110', '0110000', '0111100', '0111110', '0110000', '0110000', '0111110', '0111110']), 'も': (11, ['00000000000', '00000000000', '00000000000', '00001000000', '00011000000', '01111000000', '01111110000', '00011000000', '01111001100', '01111110110', '00010000110', '00011000110', '00011111100']), 'り': (11, ['00000000000', '00000000000', '00000000000', '00010000000', '00110111000', '00111111100', '00111001100', '00110001100', '00110001100', '00110001100', '00000001100', '00000011000', '00001110000']), 'C': (7, ['0000000', '0000000', '0000000', '0000000', '0011110', '0111111', '0110000', '0110000', '1100000', '0110000', '0110000', '0111111', '0011110']), '持': (11, ['00000000000', '00000000000', '00000000000', '01100001000', '01101111110', '11110011000', '01100011000', '01101111111', '01110000110', '11111111111', '01100100110', '01100110110', '01100110100']), '右': (11, ['00000000000', '00000000000', '00000000000', '00001100000', '00001000000', '11111111111', '00011000000', '00110000000', '00111111110', '01111000110', '11110000110', '00010000110', '00011111110']), ':': (4, ['0000', '0000', '0000', '0000', '0000', '0000', '0000', '0110', '0110', '0000', '0000', '0110', '0110']), 'か': (11, ['00000000000', '00000000000', '00000000000', '00001000000', '00011000000', '00011000100', '01111110110', '01110011010', '00110011011', '00110011010', '00110011000', '01100110000', '01101110000']), 'の': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '00001111000', '00111111100', '00110100110', '01101100110', '01001100010', '01001100110', '01111000110', '01111001110', '00110111100']), '先': (11, ['00000000000', '00000000000', '00000000000', '00110100000', '00111110000', '00111111110', '01100100000', '01000100000', '11111111111', '00011011000', '00011011000', '00110011010', '01110011011']), 'B': (7, ['0000000', '0000000', '0000000', '0000000', '0111110', '0110111', '0110011', '0110110', '0111110', '0110011', '0110011', '0110111', '0111110']), '、': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '01100000000', '01110000000']), ' ': (2, ['00', '00', '00', '00', '00', '00', '00', '00', '00', '00', '00', '00', '00']), '。': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '01100000000', '11010000000', '10010000000']), 'よ': (11, ['00000000000', '00000000000', '00000000000', '00000100000', '00000100000', '00000100000', '00000111100', '00000100000', '00000100000', '00001100000', '00111110000', '01100111100', '01111101110']), '頭': (11, ['00000000000', '00000000000', '00000000000', '00000111111', '11111001100', '00000111110', '01111110010', '01011111110', '01111110010', '01010111110', '01010110010', '01011111110', '11111010110']), 'ぐ': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '00000010000', '00000111000', '00001100100', '00011011100', '00110001000', '00110000000', '00011100000', '00001110000', '00000111000']), 'つ': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '00000000000', '00011111100', '01111111110', '01100000110', '00000000110', '00000000110', '00000001110', '00001111100', '00001110000']), 'す': (11, ['00000000000', '00000000000', '00000000000', '00000010000', '00000110000', '01111111110', '00000110000', '00001110000', '00011110000', '00011011000', '00011111000', '00000110000', '00011100000']), '2': (6, ['000000', '000000', '000000', '000000', '011110', '011110', '000011', '000011', '000110', '000110', '001100', '011110', '111111']), 'A': (7, ['0000000', '0000000', '0000000', '0000000', '0011100', '0011100', '0010100', '0110110', '0110110', '0111110', '0100111', '1100011', '1100011']), 'い': (11, ['00000000000', '00000000000', '00000000000', '00000000000', '01100000000', '01100001100', '01100000100', '01100000110', '01100000110', '01100100110', '00101100010', '00111100000', '00011000000']), 'な': (11, ['00000000000', '00000000000', '00000000000', '00001000000', '00011100000', '01111101110', '00110000110', '00110011000', '00110011000', '01100011000', '01101111000', '01011011110', '00011011110']), '左': (11, ['00000000000', '00000000000', '00000000000', '00001000000', '00011000000', '11111111111', '00011000000', '00010000000', '00111111110', '00110011000', '01100011000', '01100011000', '11000011000'])}

def dynamic_line(text,x,y,col=7):
    for ch in text:
        width,rows=CHAR_BITMAPS[ch]
        for j,row in enumerate(rows):
            for k,v in enumerate(row):
                if v=='1':P.pset(x+k,y+j,col)
        x+=width

class Game:
    def __init__(self,auto=False):
        verify_puzzles();P.init(W,H,title='PIGEON POST | Birthday Puzzle',fps=30,display_scale=3)
        P.colors[:]=[0x15293c,0x243d50,0x375469,0x7491a1,0xa1c5c7,0x8ca3ac,0xcbd4ce,0xffefd2,0xe27981,0xf0ae6b,0xe2d6c3,0x5b786c,0x596c8e,0xf1bcc2,0xdec690,0xb6d3a4]
        self.stage=-1;self.answer='';self.cursor=0;self.feedback='';self.hint=False;self.auto=auto;self.tick=0;self.auto_index=0;self.buttons=[];self.answers=None;self.started=None;self.elapsed=None;self.early=False;self.unlocked=False
        P.mouse(True);P.run(self.update,self.draw)
    def reset(self):
        self.stage=-1;self.answer='';self.cursor=0;self.feedback='';self.hint=False
        self.started=None;self.elapsed=None;self.early=False;self.unlocked=False
    def select(self,s):
        n=len(self.answers[self.stage])
        if s not in self.answer and len(self.answer)<n:self.answer+=s;self.feedback=''
    def check(self):
        if self.answer==self.answers[self.stage]:
            self.feedback='good'
            if self.stage==2 and self.elapsed is None:
                self.elapsed=max(0,time.monotonic()-self.started)
                self.early=not birthday_open()
            if self.stage==3:self.unlocked=True
        else:self.feedback='retry'
    def next(self):
        if self.stage==-1:
            self.answers,self.clues,self.testimonies,self.rows=make_round(self.answers)
            self.stage=0
        elif self.stage==2:
            self.stage=5 if self.early else 3 if self.elapsed<=BONUS_LIMIT_SECONDS else 4
        else:self.stage+=1
        self.answer='';self.feedback='';self.hint=False;self.cursor=0
    def activate(self,label):
        if self.stage==-1:self.next();return
        if self.stage in (4,5):self.reset();return
        if self.feedback=='good':self.next();return
        if label=='BACK':self.answer=self.answer[:-1];self.feedback=''
        elif label=='CHECK':self.check()
        elif label=='HINT':self.hint=not self.hint
        else:self.select(label)
    def update(self):
        self.tick+=1
        if self.auto:
            if self.tick==15:self.next()
            if self.tick==35:P.screen.save('puzzle1.png',scale=3);self.select("B");self.check();assert self.feedback=="retry";self.answer="";[self.select(c) for c in self.answers[0]];self.check();assert self.feedback=="good"
            if self.tick==50:self.next()
            if self.tick==70:P.screen.save('puzzle2.png',scale=3);self.select(self.answers[1]);self.check();assert self.feedback=="good"
            if self.tick==85:self.next()
            if self.tick==105:P.screen.save('puzzle3.png',scale=3);[self.select(c) for c in self.answers[2]];self.check();assert self.feedback=="good"
            if self.tick==120:self.next()
            if self.tick==140:P.screen.save('birthday.png',scale=3);P.quit()
            return
        if P.btnp(P.KEY_R):self.reset();return
        if not self.buttons:return
        if P.btnp(P.KEY_LEFT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_LEFT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_UP,8,4):self.cursor=(self.cursor-1)%len(self.buttons)
        if P.btnp(P.KEY_RIGHT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_RIGHT,8,4) or P.btnp(P.GAMEPAD1_BUTTON_DPAD_DOWN,8,4):self.cursor=(self.cursor+1)%len(self.buttons)
        if P.btnp(P.KEY_RETURN) or P.btnp(P.KEY_SPACE) or P.btnp(P.GAMEPAD1_BUTTON_A) or P.btnp(P.GAMEPAD1_BUTTON_START):self.activate(self.buttons[min(self.cursor,len(self.buttons)-1)][4]);return
        if 0<=self.stage<4 and self.feedback!='good':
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
        if self.started is not None:
            secs=self.elapsed if self.elapsed is not None else max(0,time.monotonic()-self.started)
            P.text(141,10,time_text(secs),9 if secs<=BONUS_LIMIT_SECONDS else 7)
        for i in range(3):P.rect(199+16*i,8,11,11,9 if i<=self.stage-1 else 2);P.text(202+16*i,11,str(i+1),0 if i<self.stage else 4)
    def flock(self,t):
        P.rect(0,214,W,34,1);P.line(0,244,W,244,3)
        n=5 if self.stage in (-1,0) else 6 if self.stage==1 else 7
        for i in range(n):
            x=(i+0.5)*W/n
            y=227+((t//15+i)%3==0)
            little_pigeon(int(x)-3,y,[7,6,10,5,7,6,10][i],(t//8+i)%2)
    def draw(self):
        if self.stage==0 and self.started is None:self.started=time.monotonic()
        P.cls(0);self.buttons=[];self.header();t=self.tick;self.flock(t)
        if self.stage==-1:
            P.rect(8,33,240,178,1);P.rectb(8,33,240,178,3)
            P.elli(31,45,76,25,2);P.elli(160,47,66,18,2)
            little_pigeon(44,86,6,(t//10)%2);little_pigeon(193,89,10,(t//11)%2)
            pigeon(109,78,7,(t//10)%3);letter(152,93)
            P.text(88,44,'SPECIAL DELIVERY',9);jp('intro',18,122);jp('intro2',18,140);P.text(80,159,'3 LOGIC PUZZLES',4)
            self.btn(69,177,118,25,'BEGIN');return
        if self.stage in (4,5):
            P.rect(8,33,240,178,1);P.rectb(8,33,240,178,14 if self.stage==4 else 3)
            for i in range(45):
                x=(i*37+7)%230+12;y=38+(i*29+t*(1+i%3))%140;P.rect(x,y,2,3,[8,9,14,15][i%4])
            pigeon(106,45,7,(t//9)%3);letter(150,59)
            little_pigeon(43,62,6,(t//9)%2);little_pigeon(203,63,10,(t//9+1)%2)
            P.rect(14,86,228,92,0)
            if self.stage==5:
                jp('early1',0,94,9,True);jp('early2',0,114,7,True);jp('early3',0,132,7,True)
                P.text(98,156,'12 / 31',14)
            else:
                jp('clear',0,90,9,True);jp('final',0,117,7,True)
                if self.unlocked:
                    jp('secret_msg1',0,137,13,True);jp('secret_msg2',0,154,13,True)
                else:
                    jp('retry_speed1',0,137,14,True);jp('retry_speed2',0,154,14,True)
            self.btn(73,184,110,20,'PLAY AGAIN');return
        P.rect(6,31,244,180,1);P.rectb(6,31,244,180,3);P.text(12,36,'0'+str(self.stage+1)+' / '+WORDS[self.stage],9)
        if self.stage==0:
            jp('route',12,47)
            for i,line in enumerate(self.clues):dynamic_line(line,12,65+16*i)
            for i in range(5):
                x=25+42*i;P.rect(x,116,35,24,0);P.rectb(x,116,35,24,3);P.text(x+15,124,self.answer[i] if i<len(self.answer) else '_',9)
        elif self.stage==1:
            jp('truth',12,47);jp('truth2',12,61)
            for i,line in enumerate(self.testimonies):dynamic_line(line,14+(i%2)*119,78+(i//2)*15)
            P.rect(95,126,66,17,0);P.text(110,132,'LETTER: '+self.answer,9)
        elif self.stage==2:
            jp('code',12,47);jp('code2',12,61)
            for i,(g,x,y) in enumerate(self.rows):
                yy=79+i*10;P.text(25,yy,g,7);P.text(75,yy,str(x)+' / '+str(y),9)
            P.rect(143,82,90,49,0);P.text(151,88,'RING SEQUENCE',4);P.text(153,110,self.answer+'_'*(5-len(self.answer)),9)
        else:
            jp('secret_intro',0,47,14,True)
            jp('secret_rule1',12,64)
            jp('secret_rule2',12,78)
            for i,eq in enumerate(['A + B = C','C + D = E','B + D = 7','A x D = 8']):
                P.text(23+(i%2)*118,96+(i//2)*12,eq,9)
            for i,c in enumerate('ABCDE'):
                x=27+42*i;P.text(x+13,119,c,4);P.rect(x,127,30,13,0)
                P.text(x+13,131,self.answer[i] if i<len(self.answer) else '_',9)
        if self.feedback=='good':
            P.rect(12,140,232,41,0);jp('good',0,145,15,True);self.btn(82,160,92,18,'NEXT');return
        if self.feedback=='retry':jp('retry',12,142,13)
        elif self.hint:jp(['newhint1','newhint2','hint3','secret_hint'][self.stage],12,142,15)
        else:P.text(12,145,'TAP A BUTTON / USE ARROWS',4)
        letters=['ABCDE','ABCDEF','ABCDEFG','123456789'][self.stage]
        step=26 if self.stage==3 else 34
        for i,s in enumerate(letters):
            x=11+i*step;self.btn(x,159,step-4,20,s)
            if s in self.answer:P.line(x+4,176,x+step-9,176,8)
        self.btn(12,187,66,18,'BACK');self.btn(84,187,78,18,'CHECK');self.btn(168,187,76,18,'HINT')

if __name__=='__main__':
    import sys
    Game('--auto-smoke' in sys.argv)

