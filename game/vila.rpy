init python:
    pontos=(((218,524),(960,581),(1460,452)),((215,606),(1055,495),(1695,472)),((372,410),(1530,510),(224,650)),((235,562),(962,501),(1600,542)),((231,644),(1052,487),(1580,482)),((250,461),(963,531),(1550,584)))
    def cap(s):
        return "Capítulo %d    /    %s"%(v.chapter(s),v.CHAPTERS[v.chapter(s)-1])
    def status(s):
        return "Dia %02d de 30     •     %s     •     %s"%(s["day"],v.clock(s),("Manhã","Tarde","Noite","Madrugada")[v.shift(s)])
    def bolsa(s):
        return "%d moedas     /     Dívida  %d"%(s["coins"],s["due"])
    def fechamento(k):
        return "Abre no dia %d"%v.START[k]

screen vila():
    default tab = ""
    $ l=s["loc"]
    $ moradores=v.roster(s)
    use ambiente
    add Solid("#0e2021f5") ysize 106
    hbox:
        pos (34,20)
        spacing 22
        textbutton "Mapa" action SetScreenVariable("tab","Mapa") text_size 31 background "#834022" hover_background "#a85c32"
        text v.LOCS[l] style "titulo" yalign .5
    text status(s) xalign .5 ypos 33 size 30
    text bolsa(s) xalign .975 ypos 34 color "#ffdf9c" size 30
    for j,title in enumerate(v.ITEMS[l]):
        $ x,y=pontos[l][j]
        textbutton ("+   "+title) anchor (.5,.5) pos (x,y) action Return(("obj",j)) background "#132321e0" hover_background "#814424" text_size 25
    if moradores:
        hbox:
            xalign .5
            yanchor 1.0
            ypos 932
            spacing 18
            for n in moradores:
                button at brilhar:
                    padding (4,4)
                    background "#1e312e"
                    hover_background "#dbb175"
                    action Return(("npc",n))
                    vbox:
                        use retrato(n,182,182)
                        text n size 25 xalign .5
    else:
        text "A rua ficou vazia." align (.5,.8) outlines [(3,"#111",0,0)]
    add Solid("#102223f9") ysize 130 yalign 1.0
    hbox:
        pos (33,975)
        spacing 10
        for label_,part in (("Caderneta","Caderneta"),("Vínculos","Vínculos"),("Roupas","Roupas")):
            textbutton label_ action SetScreenVariable("tab",part)
        $ job,gain,dur=v.rates(s)
        textbutton (v.work_reason(s) or "%s  ·  +%d  ·  %dh%02d"%(job,gain,dur//60,dur%60)) action (Return(("work",0)) if v.income_ok(s) else None) background "#684124" hover_background "#985731"
        textbutton "Esperar" action SetScreenVariable("tab","Tempo")
        textbutton "Dormir" action SetScreenVariable("tab","Dormir")
        textbutton "Salvar" action ShowMenu("save")
        textbutton "Opções" action ShowMenu("preferences")
    if not tab:
        key "K_m" action SetScreenVariable("tab","Mapa")
        key "K_c" action SetScreenVariable("tab","Caderneta")
    if tab:
        button:
            xfill True
            yfill True
            background "#091512b0"
            hover_background "#091512b0"
            action SetScreenVariable("tab","")
        key "game_menu" action SetScreenVariable("tab","")
        frame at entrar:
            xysize (1550,858)
            align (.5,.50)
            padding (52,38)
            text tab style "papel" size 49
            textbutton "Fechar" align (1.0,.0) action SetScreenVariable("tab","")
            if tab=="Mapa":
                grid 3 2:
                    ypos 97
                    spacing 21
                    for i,place in enumerate(v.LOCS):
                        $ aberto = s["day"]>=v.START[i]
                        button at brilhar:
                            action (Return(("go",i)) if v.travel_ok(s,i) else None)
                            padding (5,5)
                            fixed:
                                xysize (451,306)
                                add fundo(i,451,254)
                                if not aberto:
                                    add Solid("#091417a4")
                                add Solid("#142525ef") ysize 93 yalign 1.0
                                vbox:
                                    pos (15,221)
                                    text place style "titulo" size 29
                                    text (fechamento(i) if not aberto else "Você está aqui" if i==l else "Viagem encerrada" if not v.travel_ok(s,i) else "15 min    /    %d na chegada"%len(v.roster(s,i,15))) style "miudo"
            if tab=="Vínculos":
                text "Selecione uma pessoa em outro local para viajar." style "miudo" pos (296,23)
                grid 4 4:
                    ypos 112
                    spacing 13
                    for n,(idade,papel,rotina) in v.INFO.items():
                        $ dest=v.destination(s,n)
                        button:
                            background "#213733"
                            hover_background "#734024"
                            insensitive_background "#1b312e"
                            action (Return(("go",dest)) if dest is not None and v.travel_ok(s,dest) else None)
                            padding (15,8)
                            xysize (344,150)
                            vbox:
                                text ("%s  ·  %d"%(n,idade)) style "titulo" size 26
                                text (papel+"   ·   "+("Par  " if n in s["pairs"] else "Afeto ")+"%d / 20"%s["bond"][n]) size 21
                                text v.social(s,n) style "miudo" size 21
                                null height 5
                                bar value StaticValue(s["bond"][n],20) xsize 300 ysize 7
            if tab=="Roupas":
                hbox:
                    ypos 110
                    spacing 23
                    for i,traje in enumerate(v.WARD):
                        button:
                            padding (5,5)
                            action Return(("dress",i))
                            selected s["dress"]==i
                            vbox:
                                if i==0:
                                    fixed:
                                        xysize (331,534)
                                        add Solid("#edcca6")
                                        add Transform(Crop((77,71,300,655),"art/familia.webp"),xysize=(244,534)) xalign .5
                                else:
                                    add quadro(i-1,331,534)
                                text traje xalign .5 size 25
                                text ("Casa","Mercado","Floresta e solar","Taverna e parque")[i] style "miudo" xalign .5
            if tab=="Caderneta":
                viewport:
                    ypos 98
                    xysize (872,675)
                    mousewheel True
                    draggable True
                    vbox:
                        xsize 844
                        spacing 13
                        text cap(s) style "titulo" size 34
                        text v.need(s) size 29
                        text ("Humor  %+d     •     Reputação  %+d     •     %s"%(s["mood"],s["rep"],"Ousada" if s["style"]>1 else "Prudente" if s["style"]<0 else "Curiosa")) style "miudo" size 26
                        text "Na bolsa" style "titulo" size 30
                        text "  •  ".join(s["bag"]) size 23
                        text "Últimos registros" style "titulo" size 30
                        for registro in s["log"]:
                            text registro size 22
                vbox:
                    xpos 924
                    ypos 99
                    spacing 16
                    xsize 490
                    text bolsa(s) style "titulo" size 29
                    if s["due"]:
                        for num in (5,20,400):
                            textbutton ("Pagar até %d moedas"%num if num<400 else "Pagar o máximo") action (Return(("pay",num)) if s["coins"] else None)
                        text ("No 7º dia, o saldo deve ser de no máximo 306 moedas. Faltam abater %d."%max(0,s["due"]-306) if v.flag(s,"prazo") and s["day"]<=7 else "A cobrança termina na noite do dia 30.") size 24
                    else:
                        text "A casa está paga. Você pode continuar explorando até o dia 30." size 25
                        textbutton "Escolher o desfecho" action Return(("end",0))
                    if "visita" in s["flags"] and s["due"]:
                        textbutton "Discutir a venda" action Return(("sell",0))
                    textbutton "Como jogar" action SetScreenVariable("tab","Ajuda")
            if tab=="Ajuda":
                vbox:
                    ypos 118
                    spacing 23
                    for txt in ("Escolha um lugar no mapa. Cada viagem leva 15 minutos.","Clique nos retratos para conversar e nos nomes dos objetos para examiná-los.","Você pode fazer um turno de trabalho por local a cada dia. O mercado e o parque fecham às 19h. A jornada termina à 1h.","O traje certo rende duas moedas a mais. Boa reputação e bom humor também ajudam.","Pague a dívida pela caderneta. O objetivo é quitar 400 moedas até o fim do dia 30.","O afeto abre encontros. Cada pessoa tem sua rotina. Observe o horário e volte em outro turno.","A vila expulsa Mila se a reputação cair abaixo de −8. Não há custo de energia."):
                        text txt size 28
            if tab in ("Tempo","Dormir"):
                vbox:
                    ypos 176
                    spacing 26
                    text status(s) style "titulo"
                    if tab=="Tempo":
                        for m in (30,60,180,360):
                            textbutton ("Esperar %d minutos"%m) action (Return(("wait",m)) if s["t"]+m<=1500 else None)
                    else:
                        text ("Encerrar o dia e voltar para casa? O dinheiro na bolsa só abate a dívida quando você paga pela caderneta." if s["day"]<30 else "Encerrar a campanha? Pague pela caderneta antes de terminar o dia.") xmaximum 1150
                        textbutton "Encerrar o dia" action Return(("sleep",0))
