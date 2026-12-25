init python:
    def mensagem_pt(message):
        txt=str(message).lower()
        for chave,trad in (("quit","Sair de Vale-Seco?"),("overwrite","Substituir a partida salva?"),("delete","Apagar a partida salva?"),("main menu","Voltar ao menu inicial? O progresso não salvo será perdido."),("load","Carregar esta partida? O progresso não salvo será perdido.")):
            if chave in txt: return trad
        return message
    def fundo(l, w=1920,h=1080):
        sheet=("aldeia","caminhos","segredos")[l//2]
        return Transform(Crop((73,627*(l%2)+2,1108,623),"art/"+sheet+".webp"),xysize=(w,h))

    def quadro(i,w,h):
        return Transform(Crop((i*512+6,8,500,1008),"art/trajes.webp"),xysize=(w,h))

    def pessoal(nome):
        for ext in ("webp","png","jpg"):
            file="pessoal/"+nome+"."+ext
            if renpy.loadable(file):
                return Transform(file,xysize=(1920,1080),fit="cover")
        return None

    elenco=("Bento","Tobias","Anselmo","Soraia","Ysolda","Cássio","Davi","Rufino","Beraldo","Geraldo","Goraz","Aldric","Nino")
    def expressao(n,line):
        if n=="Mila":
            if any(x in line for x in ("pode deixar","melhor assim","obrigada","sorte","que bom","acertar o primeiro")): return 13
            if any(x in line for x in ("nunca mais","não vendo","eu não vou","não quero","agora põe","de ninguém")): return 14
            if any(x in line for x in ("beijar","comigo","assim.","perto","agora vem","não para","eu quero","devagar","quero.")): return 15
        return int("?" in line or "..." in line)

    def rosto(n,w,h,d=0,emotion=0):
        if n in elenco or emotion>=13:
            k=elenco.index(n) if n in elenco else emotion
            box=(round(313.5*(k%4))+3,round(313.5*(k//4))+3,307,307)
            return Transform(Crop(box,"art/rostos.webp"),xysize=(w,h),fit="fill")
        alt="art/"+n.lower()+".webp"
        if renpy.loadable(alt):
            return Transform(alt,xysize=(w,h),fit="fill")
        if n=="Mila" and d:
            return Transform(Crop(((d-1)*512+65,8,382,420),"art/trajes.webp"),xysize=(w,h),fit="fill")
        if n in ("Mila","Rosa","Nivaldo","Téo"):
            i=("Mila","Rosa","Nivaldo","Téo").index(n)
            box=((92,62,280,304),(440,43,308,334),(782,8,317,344),(1137,46,306,332))[i]
            if emotion: box=((91,775,248,246),(456,778,245,244),(797,776,241,245),(1135,779,250,242))[i]
            return Transform(Crop(box,"art/familia.webp"),xysize=(w,h),fit="fill")
        return None

    def tom(s):
        return ("#e9913010","#bd551218","#321b3e66","#10173596")[v.shift(s)]

transform aproximar:
    subpixel True
    align (.5,.42)
    zoom 1.0
    ease 11.0 zoom 1.055
transform entrar:
    alpha 0.0
    yoffset 12
    ease .22 alpha 1.0 yoffset 0
transform brilhar:
    on hover:
        ease .14 matrixcolor BrightnessMatrix(.12)
    on idle:
        ease .14 matrixcolor BrightnessMatrix(0)

style default:
    font "sans.ttf"
    color "#fff4dc"
    size 30
    language "unicode"
style button:
    padding (22,13)
    background Solid("#192e2bee")
    hover_background Solid("#824827")
    selected_background Solid("#774124")
    insensitive_background Solid("#201e1cce")
style button_text:
    size 27
    color "#fff1ce"
    hover_color "#fff"
    insensitive_color "#b4a99b"
    yalign .5
style frame:
    padding (30,26)
    background Solid("#122324f5")
style papel is default:
    font "serif.ttf"
    size 52
    color "#ffe3a9"
style titulo is papel:
    size 36
style miudo is default:
    color "#e8c892"
    size 23
style choice_button is button:
    xsize 1170
    padding (34,20)
    background Solid("#132525fa")
    hover_background Solid("#864323")
style choice_button_text is button_text:
    size 32
    xalign .5
    textalign .5
style bar:
    bar_vertical False
    ysize 20
    left_bar Solid("#e3b575")
    right_bar Solid("#4c544c")
    thumb Solid("#f5d4a0",xsize=14)
style slider is bar
style window:
    background None
    xfill True
    yfill True

screen retrato(nome,w,h,emo=0):
    $ pic=rosto(nome,w,h,s["dress"],emo)
    fixed:
        xysize (w,h)
        if pic:
            add pic
        else:
            add Solid("#533325")
            text nome[0] style "papel" size int(h*.55) align (.5,.45)

screen ambiente():
    add fundo(s["loc"])
    add Solid(tom(s))
    if persistent.efeitos and not especial:
        add Particulas(s["loc"])
    if especial:
        if persistent.efeitos:
            add especial at aproximar
        else:
            add especial

screen say(who, what):
    $ falante = str(who) if who else ""
    $ face = not especial and (falante in v.INFO or falante=="Mila")
    window:
        id "window"
        fixed:
            xysize (1820,268)
            align (.5,.96)
            add Solid("#101e1ef5")
            add Solid("#cf9a55") ysize 3
            if face:
                frame:
                    pos (24,22)
                    padding (3,3)
                    background "#c18e58"
                    use retrato(falante,210,216,expressao(falante,str(what).lower()))
            vbox:
                xpos (268 if face else 58)
                ypos 21
                spacing 10
                xsize (1490 if face else 1700)
                if who:
                    text who id "who" style "titulo" size 35
                text what id "what" size 32 color "#fff7e8" line_spacing 3
            hbox:
                align (.985,.97)
                spacing 25
                for title,act in (("Voltar",Rollback()),("Pular",Skip()),("Auto",Preference("auto-forward","toggle")),("Salvar",ShowMenu("save")),("Opções",ShowMenu("preferences"))):
                    textbutton title action act background None padding (4,3) text_size 21 text_color "#d9bd91" text_hover_color "#fff"

screen choice(items):
    add Solid("#100b0777")
    vbox at entrar:
        align (.5,.46)
        spacing 14
        for i in items:
            textbutton i.caption action i.action style "choice_button" text_style "choice_button_text"

screen main_menu():
    tag menu
    add fundo(2)
    add Solid("#16191265")
    for i in range(3):
        add quadro(i,380,766) xpos (680+403*i) ypos (128 if i==1 else 170)
    add Solid("#0d2121f5") xsize 631
    add Solid("#cea967") xpos 631 xsize 3
    vbox:
        pos (83,160)
        spacing 16
        text "U M A   H I S T Ó R I A   D E   M I L A" style "miudo"
        text "Vale-Seco" style "papel" size 91
        text "A caderneta verde" size 35 font "serif.ttf"
        null height 56
        for t,a in (("Começar",Start()),("Continuar",ShowMenu("load")),("Galeria",ShowMenu("memorias")),("Opções",ShowMenu("preferences")),("Sair",Quit(confirm=True))):
            textbutton t action a xsize 440 text_size 32
    text "30 DIAS     /     400 MOEDAS" style "miudo" pos (89,973)

screen menu_base(t):
    tag menu
    add fundo(0)
    add Solid("#0b1a1def")
    text t style "papel" pos (130,80)
    hbox:
        pos (130,945)
        spacing 14
        textbutton "Voltar" action Return()
        if not main_menu:
            textbutton "Salvar" action ShowMenu("save")
        textbutton "Carregar" action ShowMenu("load")
        textbutton "Opções" action ShowMenu("preferences")
        if not main_menu:
            textbutton "Menu inicial" action MainMenu()
    transclude

screen save():
    tag menu
    use arquivos("Salvar partida")
screen load():
    tag menu
    use arquivos("Carregar partida")
screen arquivos(t):
    use menu_base(t):
        grid 4 2:
            pos (130,218)
            spacing 26
            for n in range(1,9):
                button:
                    action FileAction(n)
                    xysize (386,294)
                    vbox:
                        spacing 10
                        text ("Posição %02d"%n) style "miudo"
                        add FileScreenshot(n) xysize (320,180)
                        text FileTime(n,format="%d/%m/%Y   %H:%M",empty="Vazio") size 22
                    key "save_delete" action FileDelete(n)
        hbox:
            pos (130,875)
            spacing 6
            for pg in ("auto","1","2","3","4","5","6"):
                textbutton ("Auto" if pg=="auto" else pg) action FilePage(pg) text_size 22 padding (19,6)
screen preferences():
    tag menu
    use menu_base("Opções"):
        vbox:
            pos (130,225)
            spacing 30
            hbox:
                spacing 20
                textbutton "Janela" action Preference("display","window")
                textbutton "Tela cheia" action Preference("display","fullscreen")
            for name,prop in (("Música","music volume"),("Efeitos","sound volume"),("Velocidade do texto","text speed"),("Avanço automático","auto-forward time")):
                text name style "titulo" size 30
                bar value Preference(prop) xsize 730
            textbutton ("Partículas e reflexos   •   "+("Ativos" if persistent.efeitos else "Desativados")) action ToggleField(persistent,"efeitos")
            textbutton "Pular também falas inéditas" action Preference("skip","toggle")
        vbox:
            pos (1070,238)
            spacing 24
            text "Controles" style "titulo"
            for t in ("Clique ou Enter    Avançar","Esc    Abrir menu ou voltar","Roda para cima    Rever fala","H    Ocultar a interface","F    Alternar tela cheia","Ctrl    Acelerar o diálogo"):
                text t size 28
screen confirm(message,yes_action,no_action):
    modal True
    zorder 200
    add Solid("#0e130fbc")
    frame:
        align (.5,.5)
        xsize 960
        padding (54,50)
        vbox:
            xalign .5
            spacing 36
            text mensagem_pt(message) text_align .5 xalign .5
            hbox:
                xalign .5
                spacing 26
                textbutton "Sim" action yes_action
                textbutton "Não" action no_action
    key "game_menu" action no_action
screen notify(message):
    zorder 110
    frame at entrar:
        align (.5,.135)
        text message size 26
    timer 2.8 action Hide("notify")

screen memorias():
    tag menu
    use menu_base("Memórias de Mila"):
        hbox:
            pos (130,235)
            spacing 30
            for i in range(3):
                button:
                    padding (6,6)
                    action Show("ver_arte",imagem=quadro(i,510,1028))
                    add quadro(i,260,524)
            vbox:
                spacing 16
                text "Encontros e desfechos" style "titulo"
                for key in v.DATES:
                    $ p = pessoal(key.lower()) or (Transform("art/chuva.webp",xysize=(1920,1080)) if key=="Cássio" and renpy.loadable("art/chuva.webp") else None)
                    textbutton (key if key in persistent.galeria else "Encontro por descobrir") action (Show("ver_arte",imagem=p or rosto(key,780,780)) if key in persistent.galeria else None)
                for k,t in finais.items():
                    if k in persistent.galeria:
                        text t size 24
screen ver_arte(imagem):
    modal True
    zorder 125
    add Solid("#0b1a1d")
    add imagem align (.5,.5)
    button:
        xfill True
        yfill True
        background None
        hover_background None
        action Hide("ver_arte")
    key "game_menu" action Hide("ver_arte")
