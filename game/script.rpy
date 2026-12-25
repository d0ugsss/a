label start:
    $ s = v.fresh()
    scene black
    show screen ambiente
    with dissolve
    menu:
        "Capítulo 1   •   A caderneta verde":
            jump ch01_casa_01
        "Prólogo breve   •   Escolher o que aconteceu no primeiro dia":
            jump resumo
label resumo:
    "A casa em que Mila nascera valia quatrocentas moedas para Tobias. Fora esse o preço que o pai dera ao lugar quando assinara o empréstimo."
    "Trinta dias. Rosa pôs o contrato na mesa e afastou a chaleira para o papel não enrolar."
    menu:
        "Remendar o avental e entregar os oito bolsos em casa. Abater oito moedas.":
            $ s = v.change(s,rebate=8,friend="Rosa",love=3)
            $ s = v.change(s,friend="Bento",love=3)
            $ s = v.change(s,friend="Tobias",love=1)
        "Trabalhar para Tobias e Anselmo e abater dezesseis moedas.":
            $ s = v.change(s,rebate=16,friend="Tobias",love=3)
            $ s = v.change(s,friend="Anselmo",love=1)
            $ s = v.change(s,friend="Nivaldo",love=1)
    menu:
        "Pedir a Nivaldo sete dias para chegar ao saldo de 306 moedas.":
            $ s = v.change(s,friend="Nivaldo",love=2,flag="prazo")
        "Receber propostas pela casa. A venda exige quatro votos.":
            $ s = v.change(s,friend="Rosa",love=1,flag="visita")
            $ s = v.change(s,friend="Téo",love=1)
    "De madrugada, Téo contou onde passava as noites. Vinte turnos na taverna para pagar o vidro que quebrara a pedradas."
    menu:
        "Deixar que Téo conte amanhã.":
            $ s = v.change(s,friend="Téo",love=2,flag="promessa")
        "Acordar Rosa e contar com ele.":
            $ s = v.change(s,friend="Rosa",love=1)
    jump abertura
label abertura:
    $ s = v.change(v.sleep(s),item="Caderneta verde",note="Primeira parcela registrada.")
    $ s = v.change(s,item="Ficha de jantar")
    $ foco = ""
    scene black
    show screen ambiente
    with fade
    "Mila abriu a caderneta pela última folha. Ali escreveria o que Tobias não precisava ler."
    "Mila" "Se eu chegar em casa com quinze moedas por dia, até sobra. Agora eu preciso é descobrir quem anda medindo a nossa parede."
    "A caderneta reúne as pistas e os pagamentos. Abra o mapa para viajar ou clique num rosto para conversar."
    jump explorar
label explorar:
    if s["loc"] in (1,2,4) and s["t"]<1080:
        play music "feira.ogg" if_changed fadein 1.0
    else:
        play music "vale.ogg" if_changed fadein 1.0
    hide screen ambiente
    $ especial = ""
    if s["rep"] < -8:
        jump desfecho
    if s["t"]>=1500:
        jump descanso
    call screen vila
    $ ac,alvo = _return
    show screen ambiente
    if ac=="go":
        $ s=v.travel(s,alvo)
        with Dissolve(.18)
    elif ac=="wait":
        $ s=v.change(s,alvo)
    elif ac=="sleep":
        jump descanso
    elif ac=="dress":
        $ s=v.change(s,5 if alvo!=s["dress"] else 0,dress=alvo)
        $ renpy.notify("Mila vestiu "+v.WARD[alvo]+".")
    elif ac=="pay":
        $ s=v.pay(s,alvo)
        play sound "papel.ogg"
        $ renpy.notify("Saldo da dívida: %d moedas."%s["due"])
    elif ac=="end":
        menu:
            "Ler o desfecho agora":
                jump desfecho
            "Continuar explorando":
                jump explorar
    elif ac=="sell":
        jump vender
    elif ac=="npc":
        $ foco=alvo
        jump visita
    elif ac=="work":
        jump trabalho
    elif ac=="obj":
        jump objeto
    jump explorar
