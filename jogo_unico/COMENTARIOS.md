# Comentários do jogo (separados do código)
Cada linha abaixo diz a linha do código original (jogo_original) e o texto.
- linha 1: -*- coding: utf-8 -*-
- linha 43: ============================================================================
- linha 44: BLOCO 01: CONSTANTES (numeros, cores, nomes dos bots, dificuldades, power-ups)
- linha 45: (era o arquivo cobrinha/constantes.py)
- linha 46: ============================================================================
- linha 48: -*- coding: utf-8 -*-
- linha 53: ============================================================
- linha 54: CONFIGURAÇÕES DE JOGO
- linha 55: ============================================================
- linha 60: teto total de comidas na arena (cada bloco de corpo solta uma)
- linha 64: amostragem leve para buscas de proximidade
- linha 65: a lógica sempre roda a 60 passos por segundo
- linha 67: Regras de nascimento (o "limite" pra ninguém nascer em cima de você)
- linha 68: frames de proteção no começo da partida
- linha 69: frames de proteção depois de morrer e renascer
- linha 70: ao renascer, nenhuma cobra pode estar a menos disso (px)
- linha 71: idem pros bots em relação a qualquer cobra
- linha 72: bots nunca nascem a menos disso da sua cabeça (px)
- linha 73: frames que o bot demora pra voltar depois de morrer
- linha 74: Justiça com quem está começando: enquanto o jogador for menor que isso, os bots não o caçam
- linha 75: (não miram a cabeça dele nem tentam cortar o caminho). Ainda desviam dele e fogem se ele crescer.
- linha 77: Movimento dos bots: curva suave com limite de giro por quadro (como o mouse do jogador),
- linha 78: decisão a cada CADENCIA_BOT quadros, e só troca de rumo quando a troca compensa de verdade.
- linha 79: rad por quadro (~13 graus): virada suave; mais lento que isso os bots batem nos corpos
- linha 80: quadros entre decisões
- linha 81: a nova direção precisa ser bem melhor para o bot mudar de rumo
- linha 82: bots não dão dash perto do jogador
- linha 84: Arquivo unico: __file__ e o proprio jogo.py, entao a config fica na mesma pasta dele.
- linha 87: ============================================================
- linha 88: CORES
- linha 89: ============================================================
- linha 104: Comida normal: bolinhas pequenas e sem vermelho, para não confundir com o power-up de velocidade.
- linha 114: 100 bots, cada um com nome fixo. O nome define a posição na lista, e a posição define a aparência
- linha 115: (cor e acessório) em PERFIS_BOTS: o mesmo bot é sempre igual, partida após partida.
- linha 156: ============================================================
- linha 157: VÍDEO / CONFIGURAÇÃO (estado global)
- linha 158: ============================================================
- linha 175: Conquistas: (id, nome, descrição). Cada uma dá 1 troféu a mais, uma única vez.
- linha 184: Missões diárias: (tipo, texto, valores possíveis). São sorteadas 3 por dia, sempre as mesmas no mesmo dia.
- linha 192: agressividade dos bots: cautelosos, normais e caçadores
- linha 193: Nível dos bots. No modo clássico todos jogam no "medio". No modo especial o jogador escolhe no menu.
- linha 194: erro:       chance, a cada decisão (a cada 4 quadros), de o bot fazer uma jogada ruim de propósito
- linha 195: percebe:    chance de o bot notar uma cabeça maior perto dele
- linha 196: caca:       tamanho mínimo para caçar (None = nunca caça)
- linha 197: cacar_todos: caça mesmo os bots que são "cautelosos"
- linha 198: previa:     se olha para onde a zona vai fechar, antes do encolhimento
- linha 199: espaco:     peso para preferir o caminho aberto (0 = ignora)
- linha 200: turbo:      multiplica o tempo de espera entre dois turbos (menor = usa turbo mais vezes)
- linha 224: frames entre encolhimentos da zona (60 s)
- linha 225: cada encolhimento mantém 80% do lado
- linha 226: a zona para de encolher em 20% do lado original
- linha 227: cinza da área fora da zona
- linha 228: linha vermelha que marca a borda da zona segura
- linha 229: parede do mapa: azul claro, para não confundir com a linha vermelha da zona
- linha 230: ao encolher, a borda nunca fecha a menos disso da cabeça
- linha 231: frames (5 s) de aviso com a borda piscando antes de encolher
- linha 232: frames (2,5 s) que a borda leva para deslizar até o novo tamanho
- linha 233: frames entre power-ups (20 s)
- linha 234: no máximo 2 power-ups no mapa ao mesmo tempo
- linha 235: frames de cada power-up (7 s)
- linha 236: Power-ups: formato grande com ícone branco, cor própria e fácil de reconhecer.
- linha 237: vermelho forte + raio  = VELOCIDADE
- linha 238: azul escuro + escudo   = ESCUDO
- linha 239: roxo + ferradura (ímã) = ÍMÃ
- linha 249: chance de a estrela aparecer no lugar de um power-up comum (é rara de propósito)
- linha 255: ============================================================
- linha 256: DESENHO DAS COBRAS
- linha 257: ============================================================
- linha 259: Catálogo de acessórios. Cada acessório é desenhado num quadrado de 48x48 com a cabeça no centro
- linha 260: e a frente da cobra apontando para a direita (+x). Depois ele é girado para a direção da cobra,
- linha 261: então sempre fica centrado e alinhado com a cabeça, qualquer que seja o lado que ela esteja olhando.
- linha 262: troféus para desbloquear cada um
- linha 265: ============================================================
- linha 266: MUNDO COMPARTILHADO (comidas, cobras, índice espacial)
- linha 267: ============================================================
- linha 268: tamanho da célula do índice espacial (px)
- linha 269: "dono" dos pontos do corpo do jogador no índice
- linha 272: rad/frame: giro máximo no mouse (~14°/frame). Vira de costas em ~13 frames, num pivô pequeno
- linha 273: mesmo limite para os bots, usado só se BOTS_COPIAM_MODO = True
- linha 274: False: bots andam como antes (decidem a cada 4 frames, 4 direções). True: bots copiam o controle do jogador.
- linha 276: distância de "bateu no corpo"
- linha 277: distância para comer comida
- linha 278: durante o turbo a coleta alcança um pouco além do toque visual (~26 px)
- linha 282: Meia largura do contorno desenhado da cobra: a cobra só é "dentro" se o contorno inteiro estiver na zona,
- linha 283: senão o desenho invade a área cinza (e a linha vermelha) sem ela perder nada.
- linha 290: ============================================================
- linha 291: PRINCIPAL
- linha 292: ============================================================
- linha 293: quantas medições seguidas fazer antes de entrar no jogo
- linha 294: tempo de cada medição (são 8 x 0,5 s = 4 s no total)
- linha 298: ============================================================================
- linha 299: BLOCO 02: ESTADO COMPARTILHADO (janela, tela, relogio, cfg, F)
- linha 300: (era o arquivo cobrinha/estado.py)
- linha 301: ============================================================================
- linha 305: configuracoes atuais
- linha 306: fontes
- linha 307: o mundo tem tamanho fixo; a resolucao so muda o quanto voce enxerga
- linha 310: Estado mutavel que varios blocos precisam ver. Uso: E.tela, E.W, E.H ...
- linha 324: ============================================================================
- linha 325: BLOCO 03: CONFIG (salvar e carregar cobrinha_config.json)
- linha 326: (era o arquivo cobrinha/config.py)
- linha 327: ============================================================================
- linha 329: -*- coding: utf-8 -*-
- linha 338: Bônus: cada conquista e cada missão concluída também vale 1 troféu.
- linha 352: Cada campo é validado sozinho: um valor ruim não impede a validação dos outros.
- linha 432: ============================================================================
- linha 433: BLOCO 04: VIDEO (janela, resolucao, tela cheia F12)
- linha 434: (era o arquivo cobrinha/video.py)
- linha 435: ============================================================================
- linha 437: -*- coding: utf-8 -*-
- linha 484: Sem quit()/init() aqui: recriar o módulo de vídeo fazia a janela nascer de novo
- linha 485: no X11 (centralizada e "pulando") ao apertar F12. set_mode direto troca o modo na mesma janela.
- linha 525: ============================================================================
- linha 526: BLOCO 05: SONS
- linha 527: (era o arquivo cobrinha/sons.py)
- linha 528: ============================================================================
- linha 530: -*- coding: utf-8 -*-
- linha 534: ============================================================
- linha 535: SONS (gerados em código, sem arquivos: onda quadrada com subida/descida de tom)
- linha 536: ============================================================
- linha 585: ============================================================================
- linha 586: BLOCO 06: UI (textos, paineis, grade, slider, icones dos power-ups)
- linha 587: (era o arquivo cobrinha/ui.py)
- linha 588: ============================================================================
- linha 590: -*- coding: utf-8 -*-
- linha 599: raio
- linha 602: escudo
- linha 605: estrela de 5 pontas
- linha 612: ímã: ferradura
- linha 618: ============================================================
- linha 619: AJUDANTES DE TEXTO E PAINÉIS (com cache, pra não gastar CPU)
- linha 620: ============================================================
- linha 705: ============================================================
- linha 706: SLIDER
- linha 707: ============================================================
- linha 740: ============================================================================
- linha 741: BLOCO 07: CONTROLE USB (PS2) e eventos globais
- linha 742: (era o arquivo cobrinha/controle.py)
- linha 743: ============================================================================
- linha 745: -*- coding: utf-8 -*-
- linha 753: ============================================================
- linha 754: CONTROLE USB (ex.: controle de PS2 genérico com adaptador USB)
- linha 755: ============================================================
- linha 756: Funciona com o direcional (D-pad) e com o analógico esquerdo. Botões:
- linha 757: nos menus:  direcional/analógico = navegar   1º botão ou START = escolher   2º botão ou SELECT = voltar
- linha 758: 3º ou 4º botão = jogar de novo (tela de fim)
- linha 759: no jogo:    direcional/analógico = mover   qualquer botão de ação ou de ombro = turbo   START ou SELECT = pausa
- linha 760: Cada controle genérico numera os botões de um jeito, por isso o turbo vale para vários botões.
- linha 762: -1 = esta versão do pygame não tem esse evento
- linha 771: o analógico só conta depois de passar disso (evita "andar sozinho")
- linha 772: SELECT e START na maioria dos controles de PS2
- linha 773: id do controle -> objeto Joystick
- linha 774: (id, eixo) -> -1, 0 ou 1: faz o menu andar uma vez por empurrão
- linha 817: direcional digital (preciso)
- linha 822: analógico (ou direcional que vira eixo)
- linha 892: o primeiro toque já veio do evento do controle
- linha 914: Nos menus, o controle vira as teclas que o menu já entende (setas, ENTER, ESC, R).
- linha 922: ============================================================================
- linha 923: BLOCO 08: PARTICULAS (explosoes e rastro do turbo)
- linha 924: (era o arquivo cobrinha/particulas.py)
- linha 925: ============================================================================
- linha 927: -*- coding: utf-8 -*-
- linha 931: ============================================================
- linha 932: PARTÍCULAS
- linha 933: ============================================================
- linha 983: ============================================================================
- linha 984: BLOCO 09: DESENHO DA COBRA (corpo, rosto, acessorios)
- linha 985: (era o arquivo cobrinha/desenho_cobra.py)
- linha 986: ============================================================================
- linha 988: -*- coding: utf-8 -*-
- linha 1013: Coroa Real: estrela dourada atrás dos olhos
- linha 1020: Óculos Escuros: duas lentes sobre os olhos
- linha 1025: Chapéu de Festa: cone rosa com pompom
- linha 1028: Bandana Ninja: faixa vermelha com pontas para trás
- linha 1032: Boné Cyber: boné azul com aba
- linha 1035: Auréola Dourada: anel de luz em volta da cabeça
- linha 1038: Chifres de Diabo
- linha 1041: Asas de Anjo
- linha 1044: Antena Robô: haste com bolinha vermelha
- linha 1048: Capacete Espacial: bolha translúcida
- linha 1052: Capa de Herói: capa vermelha esvoaçando para trás
- linha 1055: Tapa-olho Pirata
- linha 1058: Laço Rosa atrás da cabeça
- linha 1119: Corte rápido: se a cabeça está mais longe da tela do que o corpo consegue alcançar, nem desenha
- linha 1142: Linhas contínuas (uma chamada por cobra) + juntas redondas só nos pontos visíveis: sem "buracos" nas curvas.
- linha 1147: Juntas: nos pontos de curva são SEMPRE desenhadas (era ali que a faixa grossa deixava buraco por fora);
- linha 1148: nos trechos retos, uma a cada 'stride' basta.
- linha 1161: curva de mais de ~2 graus
- linha 1182: ============================================================================
- linha 1183: BLOCO 10: MUNDO (comidas, zona cinza, colisoes, nascimento, morte dos bots)
- linha 1184: (era o arquivo cobrinha/mundo.py)
- linha 1185: ============================================================================
- linha 1187: -*- coding: utf-8 -*-
- linha 1200: posição do jogador (None = jogador fora de campo)
- linha 1201: False enquanto o jogador está protegido
- linha 1204: modo de controle do jogador: os bots copiam esse modo
- linha 1205: índice espacial: célula -> [(x, y, dono, i)]
- linha 1206: posições de comida solta por cobras mortas, entram aos poucos
- linha 1207: [x0, y0, x1, y1] da zona segura (None = sem zona)
- linha 1208: encolhimento em andamento: {"de", "para", "t"}
- linha 1209: True nos 5 s antes de encolher (a borda pisca)
- linha 1210: onde a zona vai fechar (contorno tracejado no aviso)
- linha 1211: posição -> tipo ("escudo", "ima", "velocidade")
- linha 1214: nível dos bots desta partida (definido em Partida.__init__)
- linha 1264: bot morto no mesmo passo não conta mais
- linha 1340: Primeiro tenta um ponto livre de corpos: comida nova não nasce escondida embaixo de uma cobra.
- linha 1379: com a zona menor, o mapa vai tendo menos comida
- linha 1399: ============================================================
- linha 1400: NASCIMENTO E DIREÇÃO INICIAL
- linha 1401: ============================================================
- linha 1426: nada de nascer fora da zona segura
- linha 1494: ============================================================================
- linha 1495: BLOCO 11: BOTS (inteligencia dos bots)
- linha 1496: (era o arquivo cobrinha/bots.py)
- linha 1497: ============================================================================
- linha 1499: -*- coding: utf-8 -*-
- linha 1503: ============================================================
- linha 1504: BOTS
- linha 1505: ============================================================
- linha 1524: acessório fixo deste bot
- linha 1532: alterna entre atento e distraído, ~50-50
- linha 1547: cor fixa deste bot
- linha 1583: Sempre o mesmo jeito de andar: decide o rumo desejado de tempos em tempos
- linha 1584: e a cobra gira até ele com um limite de giro por quadro (curva suave, sem virada brusca).
- linha 1585: Bots longe do jogador decidem com menos frequência: a conta de desvio é o que mais pesa no processador.
- linha 1654: Olha 4 pontos à frente (2, 4, 7 e 11 blocos), para não entrar em corpo nem em parede
- linha 1660: fora da zona segura o bot perde tamanho: evita
- linha 1668: a zona vai encolher para lá: já começa a se afastar (só os níveis mais atentos percebem)
- linha 1670: Espaço livre à frente: conta 5 raios e prefere a direção com mais caminho aberto (sai de becos e cantos)
- linha 1683: Frente bloqueada: prefere a direção que ainda tem espaço livre (evita entrar em armadilha)
- linha 1699: Cautelosos fogem de mais longe (1,4x); os caçadores só fogem de perto.
- linha 1704: Escape com turbo quando a ameaça está muito colada
- linha 1709: aponta para o lado oposto da ameaça
- linha 1713: cautelosos não caçam (exceto nos níveis bom e hack): só comem
- linha 1730: Mira à frente da presa para tentar fechar o caminho dela.
- linha 1743: Comida: entre 40 amostras, vai na mais próxima que não esteja colada num corpo ou cabeça maior
- linha 1768: Distraído: não percebe ameaça e, às vezes, não vai atrás de comida
- linha 1774: Zona: o bot sabe que não pode ficar fora dela. Perto da borda ou já fora, ele só pensa em voltar ao centro.
- linha 1779: Aviso de encolhimento ativo e o bot está fora da área que vai sobrar: vai para o centro dela
- linha 1788: Pontos à frente da cabeça do jogador (se ele estiver perto): não cruzar o caminho dele.
- linha 1800: nada de meia-volta
- linha 1807: prefere ir na direção do alvo
- linha 1808: prefere manter o rumo já decidido
- linha 1813: Jogada ruim de propósito: escolhe uma direção qualquer (até as perigosas), como um jogador distraído
- linha 1820: Opção mais parecida com o rumo que o bot já tem (é para onde ele está virando agora).
- linha 1822: Trocas de rumo nunca são de mais de 90 graus em relação ao rumo atual: isso evita o "tremelique"
- linha 1823: de ir e voltar de um lado para o outro.
- linha 1828: erro ocasional, mesmo atento
- linha 1830: o rumo atual serve: não muda à toa
- linha 1834: Distraído: na maioria das vezes segue reto; às vezes troca sem muito critério.
- linha 1847: ============================================================================
- linha 1848: BLOCO 12: MISSOES DIARIAS
- linha 1849: (era o arquivo cobrinha/missoes.py)
- linha 1850: ============================================================================
- linha 1852: -*- coding: utf-8 -*-
- linha 1901: ============================================================================
- linha 1902: BLOCO 13: MENUS E TELAS (principal, personalizar, video, eventos...)
- linha 1903: (era o arquivo cobrinha/menus.py)
- linha 1904: ============================================================================
- linha 1906: -*- coding: utf-8 -*-
- linha 1910: ============================================================
- linha 1911: MENUS (genérico: teclado + mouse)
- linha 1912: ============================================================
- linha 2051: Navegação sem mouse (teclado ou controle): cima/baixo escolhe a linha, esquerda/direita muda o valor, ENTER confirma.
- linha 2052: Linhas: 0 cores prontas, 1 vermelho, 2 verde, 3 azul, 4 acessório, 5 equipar/comprar, 6 salvar e voltar.
- linha 2053: começa no acessório: ←→ e ENTER funcionam como sempre
- linha 2054: a moldura do foco só aparece depois do primeiro uso do teclado/controle
- linha 2153: cores prontas: passa para a anterior ou a próxima
- linha 2160: ajuste fino de uma cor (15 passos de ponta a ponta)
- linha 2441: ============================================================================
- linha 2442: BLOCO 14: PARTIDA (jogador, regras, zona, power-ups, arena, HUD)
- linha 2443: (era o arquivo cobrinha/partida.py)
- linha 2444: ============================================================================
- linha 2446: -*- coding: utf-8 -*-
- linha 2450: ============================================================
- linha 2451: PARTIDA
- linha 2452: ============================================================
- linha 2479: Arena cresce com o número de bots (só no modo com o evento ligado): 100 bots = 2x de lado.
- linha 2495: jogando | vitoria | derrota
- linha 2502: último quadro em que o mouse se mexeu (sem movimento, não há direção)
- linha 2503: (tipo, frames restantes) do power-up ativo
- linha 2504: texto extra no fim de jogo (ex.: "a zona te pegou")
- linha 2506: o fim da partida só é contado uma vez
- linha 2507: quando a tela de fim apareceu (o controle só vale depois de um instante)
- linha 2509: conquistas/missões desbloqueadas nesta partida (mostradas no fim)
- linha 2510: quantas vezes a zona já encolheu
- linha 2511: usos restantes da estrela dourada
- linha 2521: Primeiro o corpo do jogador entra no mundo; só depois as comidas e os bots são colocados.
- linha 2522: Assim o índice espacial já conhece o jogador e ninguém nasce em cima dele.
- linha 2532: nome fixo: sempre o mesmo bot na mesma posição
- linha 2535: cada bot novo já conta para o próximo nascer não cair em cima dele
- linha 2538: ---------- entrada ----------
- linha 2579: Mouse parado há um tempo: a cobra segue reto. Sem isso ela ficava orbitando o último ponto do cursor.
- linha 2588: Zona morta maior: perto da cabeça o ângulo muda muito a cada quadro e a cobra treme.
- linha 2591: Limite de giro por frame: sem isso o mouse faz curva instantânea, o que é injusto com o teclado.
- linha 2600: ---------- lógica ----------
- linha 2646: uma vez por frame: todas as checagens de corpo usam este índice
- linha 2649: Acabou aqui (ex.: game over pela zona): não move mais a cobra nem a deixa visível pros bots.
- linha 2663: --- jogador ---
- linha 2665: Controle USB: lido direto a cada passo. No modo mouse ele é ignorado (para não brigar com o cursor).
- linha 2672: power-up: anda rápido sem gastar tamanho
- linha 2678: Modo teclado com controle: o eixo mais forte vira uma curva de 90°, como as setas.
- linha 2717: Cruzar o próprio corpo é permitido. Só os corpos dos bots são letais.
- linha 2722: a estrela elimina a cobra que você bateu
- linha 2739: cabeça contra cabeça: a estrela decide
- linha 2753: --- bots ---
- linha 2760: Zona: bot fora da zona perde 1 bloco por segundo e morre quando não tem mais o que perder.
- linha 2783: --- comida do jogador ---
- linha 2784: No turbo a coleta tem alcance maior: o jogador "puxa" comida enquanto acelera.
- linha 2815: com 1 vida, a morte desta vez elimina a cobra de vez (sem renascer)
- linha 2829: treino não conta nada: nem troféu, nem recorde, nem conquista
- linha 2854: Zona: a cada 60 s ela encolhe 20%, até um mínimo. Antes do encolhimento há 5 s de aviso
- linha 2855: (a borda pisca), e depois a borda desliza até o novo tamanho em vez de pular de uma vez.
- linha 2870: não passa do mínimo de 20%
- linha 2884: suave no começo e no fim
- linha 2889: Comida e power-ups fora da zona final somem (só depois que a borda chegou lá).
- linha 2894: Fora da zona (pela cabeça, o mesmo ponto que aparece na tela): aviso imediato, e o dano vem a cada segundo.
- linha 2899: Dano da zona: fora dela, o jogador perde 1 bloco por segundo. Sem bloco nenhum, é game over.
- linha 2912: Power-ups: aparecem de tempos em tempos e são coletados ao passar por cima
- linha 2936: ---------- desenho ----------
- linha 2943: Desloca o mundo para baixo: a faixa superior fica reservada à HUD.
- linha 2959: Parede do mundo: faixa de 6 px DENTRO da área visível. Antes era uma linha centrada na
- linha 2960: borda; quando a câmera encostava no fim do mundo, metade dela ficava fora da tela e sumia.
- linha 2971: Zona: a área fora da zona segura fica cinza, e a borda da zona fica em vermelho.
- linha 2979: Guarda: o interior da zona é pintado de novo com as MESMAS coordenadas da regra e da linha vermelha.
- linha 2980: Assim nenhum cinza consegue ficar do lado seguro da linha, mesmo que algum retângulo saia errado.
- linha 2987: Linha vermelha da zona: 8 px, centrada na borda (metade para dentro, metade para fora),
- linha 2988: para ficar bem visível e não parecer que o cinza encosta na cobra antes da linha.
- linha 2999: cache por cor: uma cópia de imagem em vez de dois círculos por comida
- linha 3000: a comida fica no canto do bloco (x, y); o sprite tem o mesmo tamanho do bloco
- linha 3005: Power-ups: disco grande, com ícone que diz o que ele faz
- linha 3030: mesma altura da barra de cima (HUD)
- linha 3092: Dois traços desenhados (o caractere "Ⅱ" pode sair quadradinho em algumas fontes)
- linha 3130: ---------- pausa ----------
- linha 3139: O menu engole o MOUSEBUTTONUP; sem zerar aqui, o turbo do mouse ficaria preso ao voltar.
- linha 3146: ---------- laço principal ----------
- linha 3154: Controle USB: durante a partida o movimento e o turbo são lidos em passo(); aqui só entram os botões
- linha 3155: de pausa (START/SELECT) e, na tela de fim, os botões de voltar ao menu ou jogar de novo.
- linha 3169: quem estava apertando turbo na hora de morrer não pula o fim sem querer
- linha 3205: roda do mouse (botões 4 e 5) não reinicia a partida
- linha 3237: Teto de atraso: no máximo 4 passos guardados; o excedente é descartado.
- linha 3248: ============================================================================
- linha 3249: BLOCO 15: PRINCIPAL (inicio do programa, carregamento, teste de desempenho)
- linha 3250: (era o arquivo cobrinha/principal.py)
- linha 3251: ============================================================================
- linha 3253: -*- coding: utf-8 -*-
- linha 3259: evita janela borrada em Windows com escala de 125%/150%
- linha 3268: no lugar: os outros arquivos enxergam o mesmo dicionário
- linha 3315: descarta teclas e cliques: nada vaza para a partida
- linha 3318: partida de teste acabou: recomeça para medir o caso normal
- linha 3325: a bolinha gira, mas sem gastar o tempo da medição
- linha 3394: cliques e teclas de antes não podem mexer na cobra ao começar
- linha 3418: ============================================================================
- linha 3419: BLOCO 16: INICIO (executa o jogo)
- linha 3420: ============================================================================

## Documentação das funções e blocos (docstrings)

### linha 2 (modulo)
SNAKE BATTLE ROYALE  -  versao 3 (arquivo unico, organizado em blocos)

Para jogar, rode este arquivo (jogo.py).
Controles no jogo:
  Mouse ... mover   botao esquerdo ... turbo   botao direito ... pausa
  Setas/WASD ... alternativa   SHIFT ... turbo   ESC ... pausa
  Controle USB ... direcional/analogico move, qualquer botao e turbo, START pausa
  F12 ... alterna tela cheia / janela. Menus: clique, teclado ou controle.
As configuracoes sao salvas no arquivo cobrinha_config.json (fica na mesma pasta do jogo).

INDICE DOS BLOCOS (procure pelo nome "BLOCO" para ir direto)
  BLOCO 01: CONSTANTES (numeros, cores, nomes dos bots, dificuldades, power-ups)
  BLOCO 02: ESTADO COMPARTILHADO (janela, tela, relogio, cfg, F)
  BLOCO 03: CONFIG (salvar e carregar cobrinha_config.json)
  BLOCO 04: VIDEO (janela, resolucao, tela cheia F12)
  BLOCO 05: SONS
  BLOCO 06: UI (textos, paineis, grade, slider, icones dos power-ups)
  BLOCO 07: CONTROLE USB (PS2) e eventos globais
  BLOCO 08: PARTICULAS (explosoes e rastro do turbo)
  BLOCO 09: DESENHO DA COBRA (corpo, rosto, acessorios)
  BLOCO 10: MUNDO (comidas, zona cinza, colisoes, nascimento, morte dos bots)
  BLOCO 11: BOTS (inteligencia dos bots)
  BLOCO 12: MISSOES DIARIAS
  BLOCO 13: MENUS E TELAS (principal, personalizar, video, eventos...)
  BLOCO 14: PARTIDA (jogador, regras, zona, power-ups, arena, HUD)
  BLOCO 15: PRINCIPAL (inicio do programa, carregamento, teste de desempenho)
  BLOCO 16: INICIO (executa o jogo)

### linha 139 (funcao)
Cor e acessório fixos para cada bot. Matiz espalhado pela roleta (razão áurea) para as cores
    ficarem bem diferentes umas das outras, e um pouco de variação de tom em cada uma.

### linha 334 (funcao)
Troféus = vitórias totais − custo dos acessórios já desbloqueados.
    Não é um contador independente, então nunca sai de sincronia com as vitórias
    (saves antigos, onde 'trofeus' ficou 0 com 28 vitórias, são corrigidos aqui).

### linha 420 (funcao)
Grava em um arquivo temporário e troca de uma vez: se o jogo fechar no meio, o save antigo continua intacto.

### linha 442 (funcao)
Resoluções que cabem no monitor (na janela, deixa folga pra barra de título e barra de tarefas).

### linha 468 (funcao)
Cria/recria a janela conforme cfg. Devolve False se precisou cair pro modo seguro.
    Tela cheia usa a resolução nativa do monitor, sem escalar: escalar deixava a imagem e o mouse desalinhados.

### linha 508 (funcao)
F12: alterna entre tela cheia e janela.

### linha 595 (funcao)
Desenha um power-up: disco colorido com borda branca e um ícone que mostra o que ele faz.

### linha 637 (funcao)
Escreve texto com (x, y) = centro vertical. ancora: 'c' centro, 'e' esquerda, 'd' direita.

### linha 675 (funcao)
Contorno tracejado (para mostrar onde a zona vai fechar).

### linha 750 (classe)
Levantada quando o jogador fecha a janela, pra sair limpo de qualquer menu.

### linha 786 (funcao)
Liga os controles que já estão conectados. Os que forem plugados depois entram por evento.

### linha 802 (funcao)
Nome do primeiro controle conectado, ou None.

### linha 812 (funcao)
Estado do primeiro controle que responder: (vx, vy, turbo).
    vx, vy: direção que o jogador está apontando (-1 a 1; tela: y positivo é para baixo), (0, 0) se solto.

### linha 835 (funcao)
Traduz um evento do controle na tecla equivalente dos menus. None se não for um dos usados.

### linha 869 (funcao)
Coloca uma tecla na fila de eventos, como se tivesse sido apertada no teclado.

### linha 877 (funcao)
Direcional ou analógico segurado nos menus: repete a tecla (primeiro uma pausa, depois a cada 0,11 s).
    Sem isso, ir de 5 a 100 bots exigiria apertar 19 vezes. Devolve a tecla a repetir ou None.

### linha 901 (funcao)
Eventos que valem em qualquer tela. Devolve True se consumiu o evento.

### linha 997 (funcao)
Contorno preto em corpos claros e branco em corpos escuros: o acessório aparece em qualquer cor de cobra.

### linha 1221 (funcao)
Monta o índice espacial dos corpos uma vez por frame. Evita varrer todas as cobras a cada checagem.

### linha 1255 (funcao)
True se algum corpo (de cobra em campo) está a menos de 'raio' de (x, y).
    'excluir' é uma tupla de donos a ignorar. O pescoço (1º bloco) de toda cobra é ignorado,
    porque a colisão com a cabeça é tratada à parte.

### linha 1272 (funcao)
Distância ao corpo mais próximo, limitada a 'cap' (usada só para escolher o melhor ponto de nascimento).

### linha 1287 (funcao)
True se o ponto está na zona segura (ou se não há zona nesta partida).

### linha 1295 (funcao)
Igual a dentro_zona, mas para o CENTRO da cabeça e com a margem do contorno desenhado.

### linha 1304 (funcao)
Se a cobra está fora da zona ou a menos de 6 blocos da borda, devolve o centro da zona (para voltar).

### linha 1315 (funcao)
True se o ponto está dentro da zona que vai existir depois do próximo encolhimento (com margem).
    Sem aviso ativo, qualquer ponto conta como dentro.

### linha 1324 (funcao)
Ponto aleatório alinhado à grade. Com zona ativa, a comida nasce só dentro da zona segura.

### linha 1365 (funcao)
Come as comidas a menos de 'raio' de (x, y). Só olha as células da área afetada.

### linha 1385 (funcao)
Quando a cobra morre, enfileira uma comida por bloco do corpo. Elas entram no mundo aos poucos.

### linha 1403 (funcao)
True se alguma cabeça de cobra em campo está a menos de 'raio'. corpo_perto ignora as cabeças
    (elas são tratadas nas colisões de cabeça), então o nascimento precisa checar à parte.

### linha 1419 (funcao)
Procura um nascimento sem cobras por perto. Se o mapa estiver lotado, usa o ponto menos perigoso.

### linha 1441 (funcao)
Direção com espaço livre à frente (sem parede nem cobra).

### linha 1458 (funcao)
Sonda de perigo para o planejamento dos bots (usa o índice espacial, então é barata).

### linha 1467 (funcao)
Qual bot tem corpo neste ponto (None se nenhum). Só é chamada em colisões, então é barata.

### linha 1507 (classe)
Bots. Se o jogador está no teclado, o bot anda como o teclado: 4 direções, curva só em
    intervalos de um bloco, nunca dá meia-volta. Se o jogador está no mouse, o bot curva
    suavemente com o mesmo limite de giro do jogador.

### linha 1620 (funcao)
Cabeças de cobras bem maiores que esta, perto o bastante para serem ameaça: (x, y, distância).

### linha 1638 (funcao)
Penaliza andar em direção a uma cabeça maior que está perto.

### linha 1690 (funcao)
True se o jogador está perto o bastante para o bot não dar dash (evita surpresa de velocidade).

### linha 1697 (funcao)
Devolve (x, y) para onde o bot quer ir. Foge se há cabeça maior perto, senão caça ou come.

### linha 1755 (funcao)
Penaliza seguir numa direção que cruza o caminho à frente da cabeça do jogador.

### linha 1857 (funcao)
As 3 missões do dia. Sorteadas com a data como semente: o mesmo dia tem sempre as mesmas missões.

### linha 1914 (funcao)
itens: lista de dicts {"txt": função->texto, "tipo": "acao" | "sel", "fn": função(direção)}.
    Se fn devolver algo diferente de None, o menu fecha e devolve esse valor.

### linha 2282 (funcao)
Deixa o jogador escolher entre teclado tradicional, mouse com direção 360° e controle USB.

### linha 2320 (funcao)
Liga e desliga cada evento do modo especial. Devolve os eventos escolhidos, ou None para voltar.

### linha 2359 (funcao)
Explica cada cor e símbolo do jogo, com o desenho de cada um. Clique, ENTER ou ESC volta.

### linha 2399 (funcao)
Painel com as missões de hoje, os recordes e as conquistas. Clique, ENTER ou ESC volta.

### linha 2457 (funcao)
Comida desenhada uma vez por cor. O bloco da comida tem TAMANHO_BLOCO px, então o sprite também.

### linha 2550 (funcao)
Coloca uma curva de 90° na fila (no máximo 3), sem meia-volta e sem repetir a mesma.

### linha 2557 (funcao)
Direção 360° pelo analógico do controle: a cobra vira até onde o stick aponta, com o mesmo
        limite de giro por quadro do mouse. Stick solto: segue reto.

### linha 2570 (funcao)
Guarda o cursor; a direção é recalculada a cada passo, sem fila de giro.

### linha 2576 (funcao)
Direção contínua 360°: o vetor aponta da cabeça até o cursor, sem quantizar em 4 lados.

### linha 2813 (funcao)
Usa 1 dos 2 usos da estrela: a cobra ia é eliminada de vez e você continua vivo.

### linha 2821 (funcao)
Chamado uma vez quando a partida acaba: vitórias, recordes, conquistas e missões.

### linha 2852 (funcao)
Zona, dano da zona, power-ups e efeitos. Roda no começo de cada passo.

### linha 3282 (funcao)
Tela de carregamento com bolinha girando e barra de progresso. Não mostra a arena.

### linha 3298 (funcao)
Roda a arena de verdade (lógica + desenho), sem limite de FPS, em 8 medições seguidas.
    O desenho da arena vai para uma superfície escondida: o jogador vê só a tela de carregamento.
    Devolve a média dos FPS medidos. Usa a mesma arena (tamanho e eventos) que a partida real.

### linha 3342 (funcao)
Aviso grande na entrada. Não bloqueia: o jogador pode entrar mesmo assim. Devolve True para entrar.
