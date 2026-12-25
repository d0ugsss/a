init python:
    import math as geometria

    class Particulas(renpy.Displayable):
        """Pontos de luz, fagulhas e poeira. A posição depende só do tempo de exibição."""
        def __init__(self, tipo, **kwargs):
            super(Particulas,self).__init__(**kwargs)
            self.tipo=tipo

        def render(self,width,height,st,at):
            out=renpy.Render(1920,1080)
            c=out.canvas()
            fogo=self.tipo in (0,3)
            for i in range(23 if fogo else 31):
                r=(i*137%101)/100.
                r2=(i*47%131)/130.
                r3=(i*73%109)/108.
                dt=(st/(1.9+1.5*r3 if fogo else 7.+10.*r3)+r)%1.
                brilho=geometria.sin(dt*3.14159)
                if fogo:
                    origem=(138,518) if self.tipo==0 else (926,555)
                    x=origem[0]+(r2-.48)*143+geometria.sin(5*dt+5*r)*24*dt
                    y=origem[1]-dt*(80+r3*150)+dt*dt*24
                    cor=(255,185+int(r*60),105,int(210*brilho))
                else:
                    x=100+r2*1690+geometria.sin(dt*5+6*r)*32
                    y=106+r3*702-dt*96+geometria.cos(dt*9+r2*17)*12
                    cor=(255,231,149,int((80+75*r)*brilho))
                pos=(int(x),int(y))
                c.circle(cor[:3]+(int(cor[3]*.15),),pos,5)
                c.circle(cor,pos,1+int(r*1.9))
            renpy.redraw(self,.05)
            return out

    class Vidro(renpy.Displayable):
        """Caco irregular com borda de chumbo e o sinal de cinco dentes."""
        def __init__(self, modo, **kwargs):
            super(Vidro,self).__init__(**kwargs)
            self.modo=modo
        def render(self,width,height,st,at):
            out=renpy.Render(1920,1080)
            c=out.canvas()
            tempo=st if persistent.efeitos else 3.
            forma=[(324,239),(842,81),(1400,127),(1590,308),(1480,557),(1140,713),(472,663),(302,527)]
            c.polygon((89,165,183,41),forma)
            c.polygon((35,48,52,255),forma,13)
            c.polygon((179,224,217,240),forma,4)
            c.lines((182,240,247,146),False,[(324,239),(566,274),(636,402),(718,442)],4)
            c.lines((187,228,240,152),False,[(566,274),(618,218),(670,205)],2)
            c.lines((210,236,247,150),False,[(1480,557),(1371,564),(1232,510)],4)
            if self.modo=="selo":
                for j in range(5):
                    a=min(1.,max(0.,(tempo-.11*j)*3))
                    if a<=0: continue
                    x=846+j*57
                    y=420-(48 if j==2 else 0)
                    fim=int(y-(142 if j==2 else 86)*a)
                    c.line((28,49,51,220),(x+3,y+4),(x+3,fim+4),10)
                    c.line((255,209,133,253),(x,y),(x,fim),6)
                    c.circle((255,232,189,240),(x,fim),7,2)
                if tempo<1.0: renpy.redraw(self,.033)
            return out

transform chegada_vidro:
    subpixel True
    align (.5,.5)
    alpha 0.0
    zoom 1.04
    easein .40 zoom 1.0 alpha 1.0

transform lembranca:
    subpixel True
    align (.5,.35)
    zoom 1.02
    ease 8.0 zoom 1.10

screen memoria_vidro(lugar,modo="reflexo"):
    zorder 0
    if persistent.efeitos:
        add fundo(lugar) at lembranca
    else:
        add fundo(lugar)
    add Solid("#0e203d66")
    if persistent.efeitos:
        add Vidro(modo) at chegada_vidro
    else:
        add Vidro(modo)
