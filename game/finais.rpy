define finais = {"exilio":"O portão de baixo","venda":"Quatro assinaturas","partida":"A última carroça","conselho":"A chave da fonte","par":"Duas chaves","oficina":"O nome na porta","casa":"Escritura livre"}

label intimidade:
    $ evitar=True
    if n=="Cássio":
        "Cássio guardou o arco acima da porta. A chuva já passava por baixo da soleira quando Mila tirou as botas."
        "Cássio" "Dá tempo de voltar pela estrada de cima. A água não chega lá."
        "Mila" "Eu sei o caminho."
        "Cássio" "Então por que tá me olhando assim?"
        "Mila" "Tô esperando você parar de me explicar como ir embora."
        play sound "chuva.ogg" fadein 1.0
    elif n=="Davi":
        "Davi contava as ripas da janela de um quarto alugado. Mila encostou a testa na dele."
        "Mila" "Quantas?"
        "Davi" "Onze. Eu tava tentando pensar no que fazer se você mudasse de ideia."
        "Mila" "E se você mudar?"
        "Davi" "Eu te conto."
        "Mila" "Então tá combinado."
    elif n=="Soraia":
        "Soraia soltou o último alfinete do cabelo. Havia uma marca vermelha acima da orelha. Mila passou o polegar ali."
        "Soraia" "Dói quando eu tiro. Enquanto eu tô no salão eu até esqueço."
        "Mila" "Hoje você não desce mais."
        "Soraia" "Hoje eu deixei a chave com Beraldo."
    else:
        "Ysolda virou o espelho contra a parede e esvaziou as duas tigelas de água no jardim."
        "Mila" "Você faz isso toda vez?"
        "Ysolda" "Não gosto de deixar uma lembrança minha na mão de quem vier procurar."
        "Mila" "Essa eu quero guardar."
        "Ysolda" "Guarda em você."
    "[n]" "Quer mesmo ficar comigo esta noite?"
    menu:
        "Ficar só nos beijos e dormir perto":
            "Mila" "Quero ficar. Só não quero ir mais longe hoje."
            "[n]" "Deita aqui. O lado da parede é mais quente."
            "Mila deitou com a cabeça no ombro de [n]. Por uma vez não precisou contar as horas até clarear."
            $ s=v.change(s,friend=n,love=1,mood=2)
            jump descanso
        "Dizer que quer fazer amor":
            "Mila" "Quero. Se eu pedir pra parar, a gente para. Você também pode pedir."
            "[n]" "Pode deixar."
        "Voltar para a vila":
            stop sound fadeout .6
            jump explorar
    if n in ("Cássio","Davi") and not s["expect"]:
        menu:
            "Combinar que não querem arriscar uma gravidez":
                "Mila" "Ainda não quero ter um filho. Vamos combinar isso primeiro."
                "[n]" "De acordo."
            "Aceitar juntos a possibilidade de uma gravidez":
                "Mila" "Pode acontecer de eu engravidar. Quero saber se você entende o que isso muda."
                "[n]" "Entendo. A responsabilidade é nossa."
                $ evitar=False
    $ especial=pessoal(n.lower()+"-noite")
    with dissolve
    "Mila soltou o nó na cintura. A ponta do cordão escapou por um ilhó e ela ia apanhá-la quando [n] lhe tomou a mão."
    "[n]" "Amanhã eu enfio isso de volta."
    "Mila" "Quero ver você acertar o primeiro buraco sem agulha."
    "O riso se perdeu no beijo. Mila fechou os olhos, distinguiu o gosto de cravo e o leve arranhar de uma unha na nuca."
    "Ela tirou a blusa pela cabeça. A trança ficou presa no tecido. [n] soltou os fios um por um, sem puxar."
    "Mila" "Agora vem."
    "Sentiu uma boca morna na curva do ombro, depois junto à clavícula. Quando o beijo desceu ao seio, ela apoiou a mão na beira da cama."
    "A madeira rangeu. Mila procurou um ponto firme com o calcanhar, abriu espaço entre os joelhos e puxou [n] para mais perto."
    if n=="Davi":
        "A mão de Davi parou na coxa dela."
        "Davi" "Eu nunca fiz isso."
        "Mila" "Põe a mão por cima da minha. Eu te mostro."
        "Guiou os dedos dele pelo lado de dentro da coxa até a vulva. Deixou que sentisse a pressão e o movimento antes de afastar a própria mão."
        "Davi" "Desse jeito?"
        "Mila" "Isso. Mais devagar quando eu chegar perto."
    elif n=="Cássio":
        "Cássio se ajoelhou no tapete. Desceu uma fileira de beijos pela barriga dela, afastou-lhe as coxas com as palmas abertas e levantou os olhos."
        "Mila" "Pode."
        "A primeira passagem da língua foi tão leve que Mila avançou o quadril à procura da segunda. Cássio segurou a cintura dela e voltou ao mesmo ponto."
        "Mila" "Aí. Não muda."
    elif n=="Soraia":
        "Soraia se deitou de lado. Mila sentiu o peso dos seios dela contra os seus, a perna que se acomodou entre as suas."
        "Soraia" "Me mostra onde você gosta."
        "Mila pousou dois dedos de Soraia sobre seu clitóris. Fez um círculo curto, depois outro, e tirou a mão."
        "Mila" "Mais leve. Assim."
    else:
        "Ysolda soltou a trança dela. O cabelo aberto fez cócegas nas costas de Mila quando ela se inclinou para beijar os seios da mulher."
        "Ysolda" "Posso te tocar?"
        "Mila afastou as pernas em resposta e sentiu os dedos dela entre os lábios da vulva. A pressão era firme, a ponta do polegar deslizava devagar."
        "Mila" "Pode. Fica aqui comigo."
    "Cada vez que a respiração de Mila encurtava, [n] esperava um instante. Na terceira vez ela passou a mão pelo cabelo de [n] e pediu que continuasse."
    "Mila" "Não para agora."
    "Fechou os olhos. Sentiu as coxas se contraírem, os dedos dos pés se dobrarem contra o lençol. O prazer veio em ondas curtas, uma em cima da outra."
    "Precisou de alguns segundos para soltar a beirada da cama. Abriu e fechou os dedos, meio surpresa com a marca que a madeira deixara."
    if n in ("Cássio","Davi") and not evitar:
        "Mila trouxe [n] para a cama, deitou de costas e puxou os joelhos até sentir os quadris dele entre suas pernas."
        "Mila" "Devagar, no começo."
        "Ela guiou o pênis dele com a mão. Sentiu a pressão da glande na entrada da vagina e esperou até conseguir relaxar as pernas."
        "[n]" "Tudo bem?"
        "Mila" "Agora sim."
        "Ele entrou um pouco de cada vez. Quando ela deixou a mão nas costas dele, os dois ficaram imóveis, testa contra testa."
        "Mila ergueu o quadril. Ele acompanhou o movimento, recuou e voltou a penetrá-la. Na terceira vez ela encontrou o ângulo que queria."
        "Mila" "Aí. Continua assim."
        "A cada movimento a cama batia de leve na parede. Mila firmou um pé no colchão para receber o peso dele e sentiu a respiração dele falhar junto ao seu ouvido."
        "[n]" "Mila, eu vou..."
        "Mila" "Eu quero."
        "Os músculos das costas dele endureceram debaixo dos dedos dela. Ele gozou dentro dela, ainda se movendo, e baixou a cabeça sobre o ombro de Mila."
        "Ela esperou que ele recuperasse o fôlego e soltou os joelhos. [n] saiu devagar e se deitou ao lado dela."
        if renpy.random.randint(1,4)==1:
            $ s=v.change(s,expect=(n,s["day"]+14))
    elif n in ("Cássio","Davi"):
        "Mila puxou [n] para perto e o beijou na boca. Ele deitou ao lado dela e lhe mostrou como gostava que segurasse seu pênis."
        "Ela passou o polegar pela glande úmida. Quando fechou a mão de novo, sentiu o quadril dele avançar no mesmo compasso dos seus dedos."
        "[n]" "Um pouco mais rápido."
        "Mila obedeceu. Sentiu as pernas dele enrijecerem e manteve o movimento enquanto ele gozava na mão dela. Afrouxou os dedos quando ele tocou seu pulso."
        "Ele alcançou a toalha dobrada na cabeceira. Mila enxugou a mão e o puxou de volta pelo queixo."
    else:
        "Mila passou a perna sobre a cintura de [n] e se inclinou para retribuir o beijo. Desceu pela barriga até encontrar a pele úmida entre as coxas."
        "Afastou os lábios da vulva com os dedos e tocou o clitóris com a ponta da língua. A mão de [n] pousou no alto da cabeça dela."
        "[n]" "Um pouco mais pra esquerda."
        "Mila mudou o ângulo. A cada volta da língua sentia as pernas de [n] se apertarem em torno dos seus ombros."
        "Quando [n] gozou, Mila ficou quieta, a bochecha apoiada na coxa dela. Só voltou a subir pela cama quando a mão em seu cabelo a chamou."
    "A ponta do cordão ainda pendia da beira da cama. Mila enrolou o fio no dedo indicador de [n]."
    "Mila" "Pra você não esquecer o que prometeu."
    "[n]" "Vou precisar de luz."
    "Mila" "Então fica até clarear."
    $ s=v.change(s,friend=n,love=3,mood=3,flag="noite"+n,note="Uma noite com "+n+".")
    $ especial=""
    stop sound fadeout 1.0
    jump descanso

label noticia:
    "As contas de Mila já ocupavam duas páginas. Embaixo do prazo da casa, havia dias, ela marcava outra data."
    "Mila" "Mãe, meu sangue não veio. Eu quero conversar com a parteira."
    "Rosa" "Eu posso ir junto?"
    menu:
        "Ir com Rosa":
            $ s=v.change(s,friend="Rosa",love=3)
            "Mila" "Pode. Mas deixa eu falar primeiro."
        "Ir sozinha e contar a notícia em casa":
            $ s=v.change(s,style=1)
            "Mila" "Dessa vez eu vou sozinha. Na volta a gente senta na cozinha."
    "Na caderneta Mila reservou uma página para a criança. Na primeira linha escreveu quanto custava alugar o quarto de cima durante o inverno."
    $ pai=s["expect"][0]
    "Mila" "Eu vou falar com [pai]. A gente tem outras contas pra fazer."
    $ s=v.change(s,flag="noticia",item="Lista da parteira",note="Mila começou a preparar a chegada da criança.")
    return

label desfecho:
    stop sound fadeout .6
    $ especial=""
    $ fim=v.outcome(s)
    $ persistent.galeria.add(fim)
    $ s=v.change(s,loc=4 if fim=="conselho" else 0)
    show screen ambiente
    with fade
    $ titulo=finais[fim]
    "[titulo]"
    if fim=="exilio":
        "A guarda entregou a ordem no portão de baixo. O papel trazia o nome de Mila por inteiro, escrito por alguém que conhecia até o apelido da mãe."
        "Rosa" "Vou te encontrar na primeira parada. Não sai de lá antes do meio-dia."
        "Mila levou a agulha grande, uma muda de roupa e a caderneta. Dessa vez não deixou endereço no varal."
    elif fim=="venda":
        "O comprador chegou antes de a família acabar de comer. Rosa fez questão de lhe servir uma tigela. Teria de esperar por eles."
        "Téo" "No lugar novo eu fico com o quarto que dá pra escada."
        "Nivaldo" "Só tem um quarto."
        "Téo" "Então eu fico com a escada."
        "O dinheiro que sobrou da venda pagou a mudança. Mila entrou no quarto alugado com a chave no bolso e a mesa de costura atravessada nos braços."
        $ s=v.change(s,due=0)
    elif fim=="partida":
        "A carroça tinha espaço para a cama ou para a mesa de costura. Mila subiu na carroceria e pegou a ponta da mesa."
        "Nivaldo" "Eu queria ter deixado uma casa pra vocês."
        "Mila" "Me ajuda a virar de lado, pai. Se soltar os pés, acho que cabem as duas."
        "O último objeto a sair foi o gancho do poço. Nivaldo o guardou na bolsa do cinto."
    elif fim=="conselho":
        "Na primeira reunião do conselho da água, Mila encontrou sua cadeira encostada na parede, junto aos baldes. Arrastou a cadeira até a mesa."
        "Tobias" "Falta alguém pra guardar a chave."
        "Mila" "Duas pessoas. Uma de cada rua."
        "O escrivão já tinha escrito um nome. Riscou, abriu outra linha e entregou a pena a ela."
        "Naquela tarde ninguém pagou para encher o cantil. Mila ficou até o último balde, só pelo prazer de ouvir a água cair."
    elif fim=="par":
        $ amor=max(s["pairs"],key=lambda n:s["bond"][n])
        "A segunda chave não abria a porta até o fim. [amor] precisou passar a lima três vezes no dente mais comprido."
        "Mila" "Agora tenta do lado de fora."
        "Quando a chave virou, ela abriu a porta por dentro."
        "[amor]" "Ainda dá tempo de escolher onde vai a cadeira?"
        "Mila" "Põe perto da minha."
    elif fim=="oficina":
        "Rosa cortou a fita com a tesoura boa. Na placa de madeira, os dois nomes tinham o mesmo tamanho."
        "Rosa" "A primeira encomenda é de doze bolsos. Posso prometer pra quinta?"
        "Mila" "Pode prometer pra sexta. Quinta a gente descansa."
        "Foi a primeira vez que Mila marcou um dia de folga antes de aceitar trabalho."
    else:
        "Tobias escreveu a última linha e virou o livro. Mila conferiu o zero e pediu que ele escrevesse por extenso."
        "Tobias" "Nada a pagar."
        "Mila" "Agora põe a data."
        "Na cozinha, Nivaldo afixou a escritura acima da mesa. A folha ficou torta. Ninguém quis tirar para acertar."
    if v.flag(s,"verdade"):
        "Rosa contou a Nivaldo sobre Bento. Por um tempo os dois só se falavam na presença dos filhos. No inverno voltaram a tomar café na mesma mesa."
    elif v.flag(s,"segredo"):
        "Quando Rosa voltou do mercado com o cordão azul no pulso, Mila não perguntou o preço do peixe."
    if v.flag(s,"esqueceu"):
        "Rosa lhe mostrou uma boneca de braço curto. Mila reconheceu o ponto de costura, mas nem por um instante se lembrou de ter sido dona dela."
    if s["expect"]:
        $ pai=s["expect"][0]
        if s["bond"][pai]>=12 and pai in s["pairs"]:
            "Meses mais tarde, [pai] apareceu com uma peça de madeira lisa, curva nas duas pontas. A primeira das duas que fariam o berço balançar."
        else:
            "Quando a gravidez começou a aparecer, Mila escreveu a [pai] com a lista de despesas. A primeira resposta veio em moedas, a segunda numa carta de quatro folhas."
    if s["style"]>=2:
        "Na folha nova, Mila escreveu o preço da própria hora. Já não esperava que outro fizesse a oferta."
    elif s["style"]<0:
        "Mila reservou as últimas páginas para nomes de pessoas em quem ainda confiava. Quase todos couberam numa folha."
    $ balanco="Dia %d   •   Dívida restante: %d   •   Moedas: %d   •   Reputação: %+d"%(s["day"],s["due"],s["coins"],s["rep"])
    "Fim   •   [titulo]" "[balanco]"
    jump creditos
label creditos:
    hide screen ambiente
    scene black with fade
    return
