label trabalho:
    $ tarefa,ganho,duracao=v.rates(s)
    $ s=v.work(s)
    if s["loc"]==0:
        "Mila repassou a unha nas dobras para marcar o vinco. Na última peça, finalmente acertou a largura das duas bocas sem medir."
    elif s["loc"]==1:
        "Um homem pediu que tirasse a cabeça do peixe e depois quis a cabeça de volta. Mila embrulhou as duas partes em folhas separadas."
    elif s["loc"]==2:
        "As folhas mais claras iam para o chá. As de margem dentada, para os emplastros. Mila lavou as mãos no riacho antes de receber."
    elif s["loc"]==3:
        "Mila riscou cada rodada no fundo de uma tábua. Quando o último freguês contestou a conta, mostrou a ele os riscos e as canecas."
    elif s["loc"]==4:
        "Os bordados vermelhos saíram primeiro. Uma noiva levou as duas amostras brancas para costurar no avesso do vestido."
    else:
        "Os nomes antigos davam trabalho. Mila deixou um espaço onde faltava uma letra e esperou a tinta secar."
    $ renpy.notify("+%d moedas"%ganho)
    jump explorar

label objeto:
    $ lugar=s["loc"]
    $ k=(lugar,alvo)
    if k==(0,2):
        menu:
            "Vestir a saia verde de casa":
                $ s=v.change(s,5,dress=0)
            "Pegar o avental de trabalho":
                $ s=v.change(s,5,dress=1)
            "Vestir a capa da trilha":
                $ s=v.change(s,5,dress=2)
            "Usar o vestido cor de vinho":
                $ s=v.change(s,5,dress=3)
        jump explorar
    if k==(4,1) and v.flag(s,"marca") and not v.flag(s,"agua"):
        jump fonte
    if k==(4,2):
        if s["day"]<9:
            "Havia cal fresca entre as pedras. O encarregado prometeu tirar os andaimes na manhã do nono dia."
        elif not v.flag(s,"agua"):
            "A água chegava aos banhos por baixo da fonte. Mila precisaria saber onde a canaleta começava."
        elif s["t"]<1080:
            "Um pedreiro cobria a parede com tábuas. Às seis ele levaria os cavaletes embora."
        elif not v.flag(s,"molde"):
            jump banhos
        else:
            "Alguém já tinha tapado o nicho. Mila apertou o molde no bolso."
        jump explorar
    if k==(5,2) and v.flag(s,"molde") and not v.flag(s,"prova"):
        jump arquivo
    if k==(3,2):
        $ clientes=v.CROWD[v.shift(s)]
        $ rumor=("Os lavradores discutiam o preço de um balde de água. Desde quando se pagava pela água do poço?","Dois viajantes comparavam mapas. Em ambos, a rua da casa de Mila terminava num terreno da Coroa.","Um soldado desenhou uma coroa na cerveja derramada e limpou antes que o companheiro visse.","O último freguês tinha no pescoço uma chave do tamanho de uma colher. Beraldo chamou um carro para ele.")[v.shift(s)]
        "[clientes]" "[rumor]"
        if "mesa" not in s["daily"]:
            menu:
                "Recolher os copos esquecidos   •   30 min":
                    $ s=v.change(s,30,2,rep=1,once="mesa",note="Gorjetas de fim de turno.")
                "Guardar a bolsa de um freguês distraído   •   +8 moedas":
                    $ s=v.change(s,15,8,rep=-3,style=1,once="mesa",note="A bolsa sumiu. Alguém viu.")
                "Deixar as mesas para a próxima pessoa":
                    pass
        jump explorar
    if k in s["daily"]:
        "Mila já tinha cuidado disso hoje."
        jump explorar
    $ s=v.change(s,15,once=k)
    if k==(0,0):
        "Na panela havia caldo para mais uma cuia. Mila comeu sentada no chão quente, as costas apoiadas na parede."
        $ s=v.change(s,mood=2)
    elif k==(0,1):
        if s["bond"]["Rosa"]>=5 and not v.flag(s,"oficina"):
            "Rosa tinha pregado uma tira de pano na caixa de linhas. Em pontos verdes, Mila leu os dois nomes. O dela vinha primeiro."
            $ s=v.change(s,rep=2,flag="oficina",item="Marca das duas costureiras",note="Mila e Rosa abriram uma oficina.")
        else:
            "Faltava uma agulha grossa. Mila afiou a mais velha na beirada da panela e deixou no lugar onde a mãe costumava procurar."
            $ s=v.change(s,friend="Rosa",love=1)
    elif k==(1,0):
        "Mila cobriu o último cesto com folhas molhadas. Bento pagou uma moeda pelo cuidado."
        $ s=v.change(s,money=1,friend="Bento",love=1)
    elif k==(1,1):
        "A água da bica tinha o mesmo gosto de ferro do poço de casa."
        $ s=v.change(s,mood=1)
    elif k==(1,2):
        "O peso de cinco moedas tinha um furo tampado com cera. Mila mostrou ao vendedor, que o tirou de circulação."
        $ s=v.change(s,rep=1)
    elif k==(2,0):
        "Havia uma fiada de cascas de árvore pendurada na porta. Na última alguém gravara o desenho de um olho."
        $ s=v.change(s,item="Casca gravada")
    elif k==(2,1):
        "Mila virou a primeira tábua solta. Debaixo dela encontrou uma linha de marcos que descia até os banhos."
        $ s=v.change(s,item="Croqui do riacho")
    elif k==(2,2):
        "Mila colheu alecrim sem arrancar a raiz. O cheiro ficou nos dedos."
        $ s=v.change(s,mood=1,item="Alecrim")
    elif k==(3,0):
        if "Ficha de jantar" in s["bag"]:
            "Beraldo quebrou a ficha ao meio. Vieram duas tigelas, uma para Mila e outra para o rapaz que pagara por elas."
            $ s=v.change(s,mood=3,friend="Téo",love=2,bag=[x for x in s["bag"] if x!="Ficha de jantar"])
        else:
            "Mila levou uma jarra até a mesa de fora. O viajante deixou duas moedas debaixo da alça."
            $ s=v.change(s,money=2)
    elif k==(3,1):
        "A barra da saia secou antes das meias. Mila virou o banco para dar lugar a uma senhora que tremia de frio."
        $ s=v.change(s,rep=1,mood=1)
    elif k==(4,0):
        $ pessoa=renpy.random.choice(["Uma lavadeira","Um pastor de ovelhas","Uma vendedora de maçãs"])
        if s["rep"]>=2:
            "[pessoa] guardou lugar no banco. Mila repartiu o almoço e voltou com pão para a mãe."
            $ s=v.change(s,mood=2,item="Pão de cevada")
        else:
            "[pessoa] mudou a cesta de lado quando Mila se sentou. Já sabiam do anúncio da casa até ali."
            $ s=v.change(s,mood=-1)
    elif k==(4,1):
        "A pedra debaixo da água estava gasta de tanto receber moedas. Havia uma ranhura no centro. Parecia feita para encaixar alguma coisa."
    elif k==(5,0):
        "Do alto da janela Mila avistou o quintal de casa. A distância era menor do que parecia pelo caminho da rua."
        $ s=v.change(s,mood=1)
    elif k==(5,1):
        "Um sopro úmido vinha da escada. Na pedra mais baixa, alguém riscara a profundidade do poço."
        $ s=v.change(s,item="Medida do poço")
    else:
        "O fecho de bronze tinha cinco dentes. Sem a impressão da chave seria inútil tentar abrir a gaveta."
    jump explorar

label descanso:
    show screen ambiente
    if s["rep"] < -8:
        jump desfecho
    if s["day"]>=30:
        if s["coins"] and s["due"]:
            menu:
                "Entregar a Tobias todo o dinheiro necessário antes do prazo":
                    $ s=v.pay(s,400)
                "Ficar com o dinheiro":
                    pass
        jump desfecho
    if s["day"]==2:
        if v.flag(s,"promessa"):
            "Téo" "Pai, o vidro da taverna fui eu que quebrei. Também fui eu que paguei. Vim te contar porque amanhã eu volto lá por salário."
        else:
            "Rosa" "Téo, repete pro seu pai o que me contou ontem. Ele precisa ouvir de você."
            "Téo" "Arranjei serviço na taverna. A primeira coisa que fiz foi pagar a janela que quebrei."
        "Nivaldo" "E você fazia o caminho de volta sozinho?"
        "Téo" "Fazia."
        "Nivaldo" "Então deixa a chave do portão comigo. Saio pra te buscar quando acabar o turno."
        $ s=v.change(s,friend="Téo",love=1)
    if s["day"]==7 and v.flag(s,"prazo"):
        if s["due"]>306 and s["coins"]:
            menu:
                "Abater o que falta para cumprir a promessa a Nivaldo":
                    $ s=v.pay(s,s["due"]-306)
                "Guardar as moedas e admitir que não cumpriu o acordo":
                    pass
        if s["due"]<=306:
            "Nivaldo puxou o papel do anúncio de dentro do cinto. Rasgou em quatro para acender o fogo."
            "Nivaldo" "Confere. Chegou no que prometeu. Amanhã vou com você cobrar o resto das encomendas."
            $ s=v.change(s,rep=2,friend="Nivaldo",love=3,money=5,note="A família manteve a casa fora da venda.")
        else:
            "Nivaldo" "A conta não fechou. A gente abre a porta pra quem vier olhar. Vender é outra conversa."
            $ s=v.change(s,flag="visita",mood=-2,note="A casa está recebendo propostas.")
    $ anterior=v.chapter(s)
    $ s=v.sleep(s)
    with fade
    if v.chapter(s)!=anterior:
        $ titulo=cap(s)
        "[titulo]"
        if s["day"]==5:
            "Os feirantes levaram os toldos para o parque. Na beira da fonte, um rapaz distribuía os primeiros bilhetes de cobrança de água."
        elif s["day"]==9:
            "Do quintal dava para ouvir as marretas. À tarde, os homens tirariam os andaimes da casa de banhos."
        else:
            "Uma parte do muro do velho solar caiu durante a noite. Da rua do poço já dava para passar a pé."
    if v.flag(s,"gravidez") and not v.flag(s,"noticia"):
        call noticia
    jump explorar

label vender:
    if s["bond"]["Rosa"]<2 or s["bond"]["Nivaldo"]<1 or s["bond"]["Téo"]<1:
        "Rosa" "Primeiro a gente precisa conseguir conversar sem ninguém levantar da mesa. Depois a gente vota."
        "Mila anotou de quem precisava se aproximar. Rosa precisava de dois pontos de afeto, Nivaldo e Téo de um cada."
        jump explorar
    "Nivaldo" "Ofereceram quatrocentas e vinte. Paga o que falta e ainda sobra algum pro aluguel."
    "Rosa" "Se a oficina vier junto, eu vou."
    "Téo" "Minha parte eu ponho nas telhas do lugar novo."
    menu:
        "Dar o quarto voto e vender a casa agora":
            $ s=v.change(s,flag="venda",money=420-s["due"])
            jump desfecho
        "Pedir mais tempo":
            jump explorar
