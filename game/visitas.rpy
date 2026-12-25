define falas = {
    "Rosa": ("Deixei linha no peitoril. A luz anda ruim desse lado da casa.", "Você já reparou que o seu pai corta pão torto só pra ficar com a ponta menor?", "Aprendi esse ponto com a sua avó. Ela escondia o nó no meio da bainha."),
    "Nivaldo": ("Tem homem oferecendo dinheiro pelo poço sem nem olhar o telhado.", "Hoje escrevi meu nome de primeira. Botei num pedaço de tábua pra não perder.", "Se você precisar da chave do baú, fica no meu cinto."),
    "Téo": ("Não vai rir de mim. Dessa vez eu guardei uma coisa que presta.", "Beraldo me ensinou a levar quatro canecas de uma vez. Ainda volto com três.", "Se eu demorar hoje, é porque a gente tá fechando a conta dos soldados."),
    "Bento": ("Tem um peixe ali que eu guardaria pra sua mãe. Ela gosta da carne perto da cabeça.", "Aprendi a tirar espinha com um pente. Não me olha assim, comprei o pente só pra isso.", "Quando a água baixa eu sei quem andou pescando de noite. As pegadas ficam todas ali."),
    "Tobias": ("Não aceite recibo com a tinta úmida. Dá pra mexer em qualquer algarismo.", "Tem três pedidos de compra na sua rua. O mesmo homem assinou todos.", "Guarde a via menor. É essa que vale se alguém resolver rasgar a grande."),
    "Anselmo": ("A febre do beco veio da bica. Pedi que fervam a água.", "Já aproveitei o pano dos seus bolsos em duas ataduras. Não desperdiça nada, sua mãe.", "Quem entra por aquela porta às vezes precisa mais de uma cadeira do que de mim."),
    "Ysolda": ("Deixa eu ver a palma da sua mão. Você carrega vidro e ainda não sabe o que ele pesa.", "A água devolve tudo o que a gente joga nela. Só não escolhe a ordem.", "As minhas ervas você paga com moeda. O resto eu cobro em lembrança."),
    "Cássio": ("Pisa onde eu pisei. Essa folha grande esconde um palmo de lama.", "Se ouvir o assobio duas vezes, sou eu. Três vezes é o pássaro debochando de mim.", "Deixei um cobertor na cabana. Você ficou com frio da última vez."),
    "Davi": ("Eu ensaiei o caminho inteiro o que ia te dizer. Era uma coisa só. Agora sumiu.", "Contei as pedras da praça outra vez. Quando termino a primeira fileira, a mão para de tremer.", "Hoje consegui falar com o escrivão sem dobrar a carta oito vezes."),
    "Rufino": ("Os homens que frequentam minhas mesas pagam bem pra ninguém guardar o nome deles.", "O comprador da casa não bebe. Pede vinho e joga no vaso. Já me matou duas plantas.", "O segredo de um bom negócio é descobrir quem tem pressa."),
    "Beraldo": ("Seu irmão já não me deve nada. Se ainda vem, é porque gosta de ganhar.", "Tenho cinco barris e quatro torneiras. Todo dia alguém me pergunta por que um deles fica fechado.", "A porta dos fundos dá pro caminho do poço. É por isso que querem meu terreno também."),
    "Soraia": ("Se alguém pedir crédito, me chama. Você não precisa comprar briga no seu primeiro turno.", "Dá pra saber quando chega soldado antes de abrir a porta. As esporas riscam o degrau.", "Deixei duas canecas limpas embaixo do balcão. Uma é sua."),
    "Geraldo": ("O banco é público. Tenho o mesmo direito de sentar aqui que qualquer outro.", "Eu já disse ao vigia que não fui eu que arranquei a tranca dos banhos.", "Ainda estão me fazendo pergunta por causa daquela fresta."),
    "Goraz": ("Eu dormia nesse chão quando tinha tapete. Quando tiraram, fiquei.", "O rei usa sola de sapato igual à nossa. Só troca antes de furar.", "Fui eu que carreguei a primeira caixa de papéis. O menino aprendeu a ler por eles."),
    "Aldric": ("Lá fora me chamam de homem da capa. Aqui dentro prefiro ouvir meu nome.", "Demorei mais pra achar esse livro do que levei pra perder a confiança nos meus ministros.", "Uma assinatura pode atravessar um reino inteiro sem que o dono saia da cama."),
    "Nino": ("Se a senhora pedir baixo eu ouço melhor. A sala devolve a voz.", "Copiei três vezes essa rua. Só na última vi que tinham apagado o poço.", "Minha tinta não fica preta antes do meio-dia. Preciso de sol pra saber se acertei.")
}
define encontros = {
    "Cássio": ("Ele tinha amarrado uma corda entre os dois lados da ponte. A ponta mais baixa estava à altura da mão de Mila.", "Cê mediu isso quando?", "Quando te vi atravessar segurando a barra da saia com os dentes.", "Podia ter me ajudado.", "Foi o que eu pensei na volta. Quando eu vi já tinha passado a noite fazendo nó."),
    "Soraia": ("Soraia deixou a chave com Beraldo e levou Mila até o último degrau da escada dos fundos. De lá se via a vila inteira.", "Quantas vezes você vem aqui?", "Sozinha? Quase toda noite.", "E acompanhada?", "Se eu contar essa, uma."),
    "Davi": ("Davi entregou a Mila uma carta sem selo. As letras da primeira linha eram tão pequenas que ela aproximou a folha do rosto.", "Você começou pelo fim?", "Achei que não ia caber. Aí faltou coragem, sobrou papel.", "Lê pra mim o pedaço que você riscou.", "Eu queria que você ficasse mais um pouco."),
    "Ysolda": ("Ysolda tirou os grampos e soltou o cabelo sobre os ombros. Mila nunca a tinha visto sem o capuz.", "E se eu não quiser te dar outra lembrança?", "Essa hora é minha. Faço dela o que quiser.", "E o que você quer?", "Que me ensine a fazer essa trança. Já perdi a prática de cuidar de alguém.")
}

label visita:
    $ n=foco
    $ dito=falas[n][s["visits"].get(n,0)%3]
    "[n]" "[dito]"
    if n=="Téo" and not v.flag(s,"lente"):
        jump lente
    if n=="Ysolda" and v.flag(s,"lente") and not v.flag(s,"marca"):
        jump feitico
    if n=="Aldric" and v.flag(s,"prova") and not v.flag(s,"sentenca"):
        jump tribunal
    if n in s["pairs"] and len(s["pairs"])>1 and not v.flag(s,"ciume"+n):
        call ciumes
        if s["rep"] < -8 or s["t"]>=1500:
            jump explorar
    if n=="Geraldo" and not v.flag(s,"vigia"):
        "Mila seguiu a direção do olhar dele. A tábua solta nos fundos dos banhos dava para os vestiários."
        menu:
            "Chamar as lavadeiras e pedir uma tranca":
                "Mila" "A gente só vai embora com isso aqui fechado. Traz a caixa de pregos."
                $ s=v.change(s,30,rep=2,flag="vigia",note="A fresta foi fechada por dentro.")
            "Avisar a guarda":
                "A guarda tomou o depoimento de Mila e pôs um homem na entrada até o fim das obras."
                $ s=v.change(s,15,flag="vigia",mood=1)
        jump explorar
    if s["dress"]==3 and n in v.DATES and not v.flag(s,"vinho"+n):
        "[n]" "Você mesma bordou o trigo na barra? Eu te reconheci de longe pelo jeito como ele pega a luz."
        $ s=v.change(s,friend=n,love=1,flag="vinho"+n)
    if s["dress"]==2 and n=="Cássio" and not v.flag(s,"capuz"):
        "Cássio" "Essa capa segura a chuva. Vamos por cima da pedra, ganho meia hora pra te mostrar as nascentes."
        $ s=v.change(s,friend=n,love=2,flag="capuz",item="Atalho da mata")
    $ a=s["bond"][n]
    menu:
        "Conversar durante meia hora   •   Aproximar-se" if ("fala",n) not in s["daily"]:
            $ d=dict(s["visits"])
            $ d[n]=d.get(n,0)+1
            $ s=v.change(s,30,mood=1,friend=n,love=2,once=("fala",n),visits=d)
            if n=="Rosa" and s["bond"][n]>=5 and not v.flag(s,"segredo"):
                jump segredo
            if n=="Bento" and v.flag(s,"segredo"):
                "Mila" "Não quero que mande recado dentro dos embrulhos. Se tem o que dizer pra minha mãe, diga você."
                "Bento" "Tá certo. Ela me pediu a mesma coisa."
            elif n=="Davi":
                "Mila" "Vamos até a esquina. Você conta as pedras claras e eu conto as escuras."
                "Davi" "Posso ir até a outra esquina se não der tempo de terminar?"
                "Mila" "Eu também tô sem pressa."
            elif n=="Anselmo" and "Alecrim" in s["bag"] and not v.flag(s,"ervas"):
                "Anselmo" "O alecrim está limpo. Seis moedas por esse maço e mais duas pelo desenho da folha."
                $ s=v.change(s,money=8,flag="ervas",bag=[b for b in s["bag"] if b!="Alecrim"])
            elif n=="Goraz" and "Pão de cevada" in s["bag"] and not v.flag(s,"pao"):
                "Goraz partiu o pão e guardou a outra metade para Nino."
                $ s=v.change(s,rep=2,flag="pao",bag=[b for b in s["bag"] if b!="Pão de cevada"])
            else:
                $ frase=falas[n][d[n]%3]
                "[n]" "[frase]"
            $ renpy.notify("Afeto de %s   %d / 20"%(n,s["bond"][n]))
        "Pedir ajuda na investigação   •   45 min" if a>=2 and not v.flag(s,"ajuda"+n):
            call ajuda
        "Aceitar uma entrega discreta   •   +14 moedas" if n=="Rufino" and "entrega" not in s["daily"]:
            "Mila levou o bilhete lacrado até o quarto de um cobrador. No caminho de volta, ouviu seu nome em duas mesas diferentes."
            $ s=v.change(s,60,14,rep=-2,once="entrega",style=1,note="Rufino pagou pela entrega.")
        "Convidar para um encontro   •   1 hora" if n in v.DATES and s["bond"][n]>=4 and ("date",n) not in s["daily"]:
            jump encontro
        "Passar a noite juntos" if n in s["pairs"] and a>=10 and s["t"]>=1080:
            jump intimidade
        "Terminar o relacionamento" if n in s["pairs"]:
            "Mila" "Eu não vou te pedir que fique esperando uma coisa que não quero mais."
            "[n]" "Me deixa ir primeiro. Prefiro voltar sem companhia."
            $ s=v.change(s,15,mood=-2,friend=n,love=-4,pairs=[x for x in s["pairs"] if x!=n])
        "Despedir-se":
            pass
    jump explorar

label ajuda:
    $ s=v.change(s,45,flag="ajuda"+n,friend=n,love=1)
    if n in ("Rosa","Nivaldo","Téo"):
        "Mila estendeu a conta na mesa. Entre os quatro acharam cinco moedas que podiam sair do fundo destinado às telhas."
        $ s=v.change(s,money=5,note="A família contribuiu com cinco moedas.")
    elif n in ("Tobias","Bento","Anselmo"):
        "A comparação dos recibos revelou uma tarifa paga duas vezes. Tobias escreveu a baixa na margem e assinou."
        $ s=v.change(s,rebate=4,note="Quatro moedas devolvidas pelo mercado.")
    elif n in ("Cássio","Davi","Ysolda"):
        "[n]" "Se quer saber onde a água vinha dar antes das obras, procura o lado da fonte que nunca seca. Nem no verão."
        $ s=v.change(s,item="Traçado da nascente",rep=1)
    elif n in ("Beraldo","Soraia","Rufino"):
        "[n]" "O homem que ofereceu dinheiro pela sua casa pagou a mesa com moeda do tesouro. Guarda uma."
        $ s=v.change(s,item="Moeda do tesouro",money=1)
    else:
        "[n]" "O registro da água ficava na gaveta mais baixa. Você vai precisar da chave dos banhos."
        $ s=v.change(s,item="Depoimento assinado",rep=1)
    return

label segredo:
    "Mila reconheceu o cordão azul de Bento na caixa de costura. Ainda trazia um resto de escama preso no nó."
    "Rosa" "Eu ia te contar quando soubesse o que fazer."
    "Mila" "Ele vem aqui?"
    "Rosa" "Nunca. Eu encontro o Bento na volta do mercado. Tem três meses."
    "Mila" "E os peixes que a gente comeu?"
    "Rosa" "Comprados. Posso te mostrar cada conta."
    menu:
        "Pedir que Rosa conte a verdade a Nivaldo":
            "Rosa" "Deixa que eu comece. Só quero que você fique por perto quando eu falar."
            $ s=v.change(s,flag="verdade",friend="Nivaldo",love=2,style=1)
        "Guardar o segredo sem aceitar favores":
            "Mila" "Eu não vou fazer o seu serviço. Nem levar bilhete de ninguém."
            $ s=v.change(s,friend="Rosa",love=2,style=-1)
    $ s=v.change(s,flag="segredo")
    jump explorar

label encontro:
    $ s=v.change(s,60,friend=n,love=3,mood=2,once=("date",n))
    if n in s["pairs"]:
        if s["bond"][n]>=15 and not v.flag(s,"chave"+n):
            "[n]" "Quero um lugar na sua vida quando acabarem esses trinta dias. Nem que seja só uma cadeira perto da porta."
            "Mila" "Perto da porta entra vento. Eu já sei onde pôr sua cadeira."
            $ s=v.change(s,flag="chave"+n,item="Chave de "+n)
        else:
            $ frase={"Cássio":"Cássio ensinou Mila a distinguir as pegadas de uma lebre das marcas de chuva. Ela acertou as três últimas sem ajuda.","Soraia":"Mila contou o dinheiro. Soraia contou as histórias de quem tinha deixado cada moeda. Uma delas levou quase a hora inteira.","Davi":"Davi chegou com um envelope vazio. Dessa vez disse de cabeça tudo o que queria dizer.","Ysolda":"Com os olhos fechados, Mila reconheceu o alecrim, o cravo e por último o sabonete que Ysolda usava no cabelo."}[n]
            "[frase]"
            "Mila" "Mais cinco minutos. A conta pode esperar cinco minutos."
        jump explorar
    $ cena=encontros[n]
    "[cena[0]]"
    "Mila" "[cena[1]]"
    "[n]" "[cena[2]]"
    "Mila" "[cena[3]]"
    "[n]" "[cena[4]]"
    menu:
        "Dizer que quer ficar e pedir um beijo":
            "Mila" "Eu queria te beijar. Você quer?"
            "[n]" "Quero."
            if n=="Cássio":
                play sound "chuva.ogg" fadein 1.0
            $ especial=pessoal(n.lower()) or (Transform("art/chuva.webp",xysize=(1920,1080)) if n=="Cássio" and renpy.loadable("art/chuva.webp") else None)
            with dissolve
            "Mila encostou a mão na nuca de [n]. O primeiro beijo saiu torto. Quando se afastaram, os dois estavam rindo."
            "Mila" "Espera. Dessa vez deixa eu acertar."
            $ persistent.galeria.add(n)
            $ s=v.change(s,flags={f for f in s["flags"] if not f.startswith("ciume")})
            $ s=v.change(s,pairs=s["pairs"]+[n],friend=n,love=2,style=1,note="Primeiro beijo com "+n+".")
            $ especial=""
            stop sound fadeout 1.0
        "Dizer que gostaria de continuar a amizade":
            "Mila" "Gosto da sua companhia. Não quero que você confunda isso com uma promessa."
            "[n]" "Então eu prometo só te acompanhar até a esquina."
            $ s=v.change(s,rep=1,style=-1)
    jump explorar

label ciumes:
    $ outro=next(x for x in s["pairs"] if x!=n)
    "[n]" "Eu ouvi falar de você e de [outro]. Larguei a mesa no meio da conversa. Preferi vir ouvir de você."
    menu:
        "Contar a verdade e perguntar como continuar":
            "Mila" "Tem outra pessoa, sim. Eu devia ter falado antes."
            "[n]" "Quero saber por você quando as coisas mudarem. Não me faça ouvir isso na rua outra vez."
            $ s=v.change(s,rep=1,friend=n,love=-1)
        "Encerrar o outro relacionamento":
            "Mila procurou [outro] naquela tarde. Voltou sem a fita que costumava levar presa à trança."
            $ s=v.change(s,60,friend=outro,love=-4,pairs=[x for x in s["pairs"] if x!=outro])
        "Negar o que aconteceu":
            "[n]" "Eu estava na rua quando vocês saíram. Você nem olhou pra ver quem vinha atrás."
            $ s=v.change(s,rep=-3,mood=-2,friend=n,love=-5)
    $ s=v.change(s,flag="ciume"+n)
    return
