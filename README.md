# Vale-Seco · A caderneta verde

Mila tem trinta dias para pagar as quatrocentas moedas que o pai deve. Uma janela quebrada na taverna guarda a história de um terreno com dois donos.

## Jogar no Windows

No pacote Windows, extraia o ZIP inteiro e abra **ValeSeco.exe**. Os arquivos de jogo precisam permanecer ao lado do executável. O programa usa a resolução virtual de 1920 × 1080 e funciona offline.

Este repositório contém o código e os recursos do projeto. Para abrir o código-fonte, extraia o ZIP da branch main em uma pasta de projetos do Ren’Py 8.6.2 e inicie pelo launcher. Aponte o diretório de projetos para a pasta que contém a raiz do projeto. O launcher deve encontrar a subpasta game.

## Primeira partida

Escolha **Capítulo 1** para ler a história original e tomar as cinco decisões do primeiro dia. Para ir direto à exploração, use **Prólogo breve** e faça três escolhas. Na manhã do dia 2, converse com Téo antes de sair. Cada morador tem turnos próprios.

| Controle | Ação |
| --- | --- |
| M ou Mapa | Viajar entre locais disponíveis |
| C ou Caderneta | Pagar, rever as pistas, conferir os itens e os últimos registros |
| Roupas | Trocar de traje em cinco minutos |
| Vínculos | Conferir os vínculos e viajar até os moradores disponíveis |
| H | Ocultar ou mostrar o texto |
| F | Alternar tela cheia |
| Esc | Menu da partida ou voltar |
| Roda para cima | Voltar pelas falas |

O mercado e a feira fecham às 19h. A jornada acaba à 1h. A costura em casa e o trabalho na banca de peixes rendem o bastante para salvar a casa sem depender de romance. O dinheiro na bolsa só reduz a dívida quando é pago pela caderneta. Há sete desfechos principais, com variações pessoais.

A versão 0.9.1 usa seis fundos pintados, retratos clicáveis, três objetos por local e música e efeitos de ambiente. O primeiro dia é guiado. Depois dele, as atividades são livres. Os encontros de Cássio, Davi, Soraia e Ysolda têm texto e retratos. A aprovação das ilustrações íntimas está pendente.

## Arte local opcional

Para exibir ilustrações próprias, crie a pasta game/pessoal na cópia local. Use arquivos horizontais 16:9 em WebP, PNG ou JPG. O nome recebe acento em Cássio.

| Personagem | Primeiro beijo | Noite |
| --- | --- | --- |
| Cássio | cássio.webp | cássio-noite.webp |
| Davi | davi.webp | davi-noite.webp |
| Soraia | soraia.webp | soraia-noite.webp |
| Ysolda | ysolda.webp | ysolda-noite.webp |

Reinicie o jogo depois de adicionar os arquivos. As imagens pessoais entram só nas cenas correspondentes e ficam fora da distribuição e do controle de versão. Os salvamentos locais podem ter miniaturas da partida.

## Testes e distribuição

- Rode `python tests/test_regras.py` para conferir os horários, os sete resultados, a economia, a gravidez, os bônus e os limites.
- Use `renpy.sh /caminho/do/projeto lint` e `renpy.sh /caminho/do/projeto test` em ambiente de desenvolvimento isolado. O teste de persistência usa a posição 03 na página reservada 903.
- No launcher, escolha **Build Distributions** e selecione Windows. A distribuição não inclui os testes nem a pasta de salvamentos.

Fontes Lora e DM Sans sob a SIL Open Font License, com cópias em game. Ilustrações, música e efeitos preparados para este projeto. O jogo não depende de serviços externos durante a partida.

## Mudanças em 0.9.1

- O prólogo breve reproduz as contas e os vínculos das rotas correspondentes do capítulo completo.
- A previsão de moradores no mapa leva em conta o deslocamento. O painel de vínculos oferece viagem direta quando o personagem está acessível.
- A caderneta mostra o progresso do acordo do sétimo dia. Ao fechar o dia, Mila pode pagar a diferença antes da conversa com o pai.
- O vidro de Téo mostra reflexos da vila. É possível desligar os movimentos e as partículas nas opções.
- Os testes de interface incluem os sete desfechos. Alguns cenários recebem um estado de campanha preparado para verificar a decisão final.
