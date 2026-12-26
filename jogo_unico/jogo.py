# -*- coding: utf-8 -*-
"""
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
"""

from array import array
import copy
import datetime
import json
import math
import os
import pygame
import random
import sys


# ============================================================================
# BLOCO 01: CONSTANTES (numeros, cores, nomes dos bots, dificuldades, power-ups)
# (era o arquivo cobrinha/constantes.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Constantes do jogo: tamanhos, velocidades, cores, nomes dos bots, níveis de dificuldade, power-ups...
Se você quer ajustar um número do jogo (ex.: quantidade de comida), é aqui."""


# ============================================================
# CONFIGURAÇÕES DE JOGO
# ============================================================
TAMANHO_BLOCO = 24
VELOCIDADE_NORMAL = 5
VELOCIDADE_TURBO = 8
QUANTIDADE_COMIDAS = 320
MAX_COMIDAS = 400                  # teto total de comidas na arena (cada bloco de corpo solta uma)
VIDAS_JOGADOR = 3
VIDAS_BOTS = 3
PASSOS_BLOCO = TAMANHO_BLOCO // VELOCIDADE_NORMAL
PASSO_AMOSTRA = 3             # amostragem leve para buscas de proximidade
PASSO_MS = 1000.0 / 60.0      # a lógica sempre roda a 60 passos por segundo

# Regras de nascimento (o "limite" pra ninguém nascer em cima de você)
INVULNERAVEL_INICIO = 120     # frames de proteção no começo da partida
INVULNERAVEL_RENASCER = 150   # frames de proteção depois de morrer e renascer
RAIO_LIVRE_JOGADOR = 260      # ao renascer, nenhuma cobra pode estar a menos disso (px)
RAIO_LIVRE_BOT = 170          # idem pros bots em relação a qualquer cobra
DIST_MIN_BOT_DO_JOGADOR = 500 # bots nunca nascem a menos disso da sua cabeça (px)
ESPERA_RENASCER_BOT = 90      # frames que o bot demora pra voltar depois de morrer
# Justiça com quem está começando: enquanto o jogador for menor que isso, os bots não o caçam
# (não miram a cabeça dele nem tentam cortar o caminho). Ainda desviam dele e fogem se ele crescer.
TAMANHO_PROTEGIDO_JOGADOR = 25
# Movimento dos bots: curva suave com limite de giro por quadro (como o mouse do jogador),
# decisão a cada CADENCIA_BOT quadros, e só troca de rumo quando a troca compensa de verdade.
TAXA_CURVA_BOT = 0.22         # rad por quadro (~13 graus): virada suave; mais lento que isso os bots batem nos corpos
CADENCIA_BOT = 4              # quadros entre decisões
MARGEM_TROCA_BOT = 40         # a nova direção precisa ser bem melhor para o bot mudar de rumo
RAIO_SEM_TURBO_PERTO_JOGADOR = 12 * TAMANHO_BLOCO   # bots não dão dash perto do jogador

# Arquivo unico: __file__ e o proprio jogo.py, entao a config fica na mesma pasta dele.
ARQUIVO_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cobrinha_config.json")

# ============================================================
# CORES
# ============================================================
COR_FUNDO = (12, 16, 24)
COR_FORA = (4, 6, 10)
COR_GRADE = (22, 30, 46)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
AMARELO_NEON = (255, 211, 42)
VERMELHO_BARREIRA = (255, 60, 80)
VERMELHO_ALERTA = (235, 47, 6)
AZUL_NEON = (0, 168, 255)
VERDE_NEON = (0, 255, 136)
TURBO_COR = (255, 120, 0)
CINZA_TRANSLUCIDO = (20, 26, 38, 235)
CINZA_TEXTO = (160, 175, 200)

# Comida normal: bolinhas pequenas e sem vermelho, para não confundir com o power-up de velocidade.
CORES_COMIDA = (
    (75, 207, 250), (11, 232, 129), (255, 130, 200), (255, 159, 26), (220, 220, 235)
)

DIRECOES = ((-1, 0), (1, 0), (0, -1), (0, 1))
ACESSORIOS_LISTA = ["Nenhum", "Coroa Real", "Óculos Escuros", "Chapéu de Festa", "Bandana Ninja", "Boné Cyber",
                    "Auréola Dourada", "Chifres de Diabo", "Asas de Anjo", "Antena Robô", "Capacete Espacial",
                    "Capa de Herói", "Tapa-olho Pirata", "Laço Rosa"]

# 100 bots, cada um com nome fixo. O nome define a posição na lista, e a posição define a aparência
# (cor e acessório) em PERFIS_BOTS: o mesmo bot é sempre igual, partida após partida.
NOMES_BOTS_POOL = [
    "Vipera", "Hydra", "Mamba Negra", "Naja Rei", "Snek Master", "Python X", "Jiboia Lethal",
    "Sombra Neon", "Kobra Kai", "Toxico", "Phantom", "Apex", "Vortex", "Slayer",
    "Titan", "Blitz", "Alpha Snake", "CyberViper", "Stalker", "Veneno Puro", "Anakonda",
    "Spectre", "Rattlesnake", "Zero", "Storm", "Omega", "Chaos", "GigaSnek", "Venom",
    "Overlord", "Draco", "Inferno", "Eclipse", "Rogue", "Hyperion", "Nemesis", "Viper Royale",
    "Fang", "Shadow Hunter", "Neon Snek", "Psycho", "Reaper", "Asura",
    "Cobra Dourada", "Mamba Ártica", "Víbora Lunar", "Serpente Solar", "Piton Furtivo",
    "Basilisco", "Aspide", "Cascavel Turbo", "Sucuri Pixel", "Cobra Coral", "Jararaca Rápida",
    "Boa Constrictor", "Taipan Neon", "Krait Fantasma", "Mamba Vermelha", "Najinha Pro",
    "Cobrão do Mal",
    "Serpentina", "Bicho Veloz", "Neon Viper", "Lâmina Verde", "Coral Fúria", "Pixel Mamba",
    "Trovão Azul", "Rei do Lodo", "Cascavel Nova", "Sombra Roxa", "Relâmpago", "Fantasma Gelo",
    "Dragão Mirim", "Taipan Rápido", "Mamba Dourada", "Naja Cósmica", "Bala Perdida", "Ninja Snek",
    "Mestre Verde", "Ciclone", "Jibóia Azul", "Víbora Magma", "Cobra Pirata", "Meteoro",
    "Coral Noturno", "Pitão Sideral", "Garra Afiada", "Hélice", "Cometa", "Furacão",
    "Vulcão", "Espectro Rosa", "Ouriço Snek", "Lula Cobra", "Sol Negro", "Aurora",
    "Pantera Serpente", "Gelo Eterno", "Rainha Víbora", "Raio Solar", "Tornado", "Mestre Naja",
    "Sereia Cobra", "Campeão Neon",
]


def _gerar_perfis_bots():
    """Cor e acessório fixos para cada bot. Matiz espalhado pela roleta (razão áurea) para as cores
    ficarem bem diferentes umas das outras, e um pouco de variação de tom em cada uma."""
    import colorsys
    perfis = []
    for i in range(len(NOMES_BOTS_POOL)):
        matiz = (i * 0.618033988) % 1.0
        sat = 0.70 + 0.25 * ((i * 7) % 4) / 3
        val = 0.85 + 0.15 * ((i * 5) % 3) / 2
        r, g, b = colorsys.hsv_to_rgb(matiz, sat, val)
        cor = (int(r * 255), int(g * 255), int(b * 255))
        acessorio = i % len(ACESSORIOS_LISTA)
        perfis.append((cor, acessorio))
    return perfis


PERFIS_BOTS = _gerar_perfis_bots()

# ============================================================
# VÍDEO / CONFIGURAÇÃO (estado global)
# ============================================================
RESOLUCOES_BASE = [(640, 360), (854, 480), (960, 540), (1024, 576), (1280, 720), (1366, 768), (1600, 900), (1920, 1080)]
MODOS_TELA = [("janela", "Janela"), ("tela_cheia", "Tela cheia"), ("sem_borda", "Janela sem borda")]
OPCOES_FPS = [30, 60, 120, 0]

CFG_PADRAO = {
    "modo_tela": "janela", "largura": 1280, "altura": 720, "fps_limite": 60,
    "particulas": True, "grade": True, "mostrar_fps": True,
    "bots": 25, "dificuldade_bots": "medio", "cor": [0, 255, 136], "acessorio": 0, "vitorias": 0,
    "trofeus": 0, "desbloqueados": [0],
    "recorde_tamanho": 0, "recorde_eliminacoes": 0,
    "conquistas": [], "missoes_feitas": 0,
    "missoes": {"data": "", "alvos": [], "progresso": {}, "feitas": []},
    "eventos": {"zona": True, "arena_grande": True, "power_ups": True, "missoes": True,
                "personalidade": True, "treino": False},
}

# Conquistas: (id, nome, descrição). Cada uma dá 1 troféu a mais, uma única vez.
CONQUISTAS = [
    ("primeira_vitoria", "Primeira vitória", "Vença uma partida."),
    ("comilao", "Comilão", "Coma 100 comidas numa partida."),
    ("cacador", "Caçador", "Elimine 5 bots numa partida."),
    ("gigante", "Gigante", "Chegue a 60 blocos de tamanho."),
    ("sobrevivente", "Sobrevivente", "Vença sem perder nenhuma vida."),
]

# Missões diárias: (tipo, texto, valores possíveis). São sorteadas 3 por dia, sempre as mesmas no mesmo dia.
MISSOES_TIPOS = [
    ("comer", "Coma {n} comidas", [100, 200, 300]),
    ("eliminar", "Elimine {n} bots", [2, 4, 6]),
    ("sobreviver", "Sobreviva {n} minutos", [2, 3, 5]),
    ("crescer", "Chegue a {n} blocos", [25, 40, 60]),
    ("vencer", "Vença {n} partida(s)", [1, 2, 3]),
]
PERSONALIDADES = (0.35, 0.6, 0.9)   # agressividade dos bots: cautelosos, normais e caçadores
# Nível dos bots. No modo clássico todos jogam no "medio". No modo especial o jogador escolhe no menu.
#   erro:       chance, a cada decisão (a cada 4 quadros), de o bot fazer uma jogada ruim de propósito
#   percebe:    chance de o bot notar uma cabeça maior perto dele
#   caca:       tamanho mínimo para caçar (None = nunca caça)
#   cacar_todos: caça mesmo os bots que são "cautelosos"
#   previa:     se olha para onde a zona vai fechar, antes do encolhimento
#   espaco:     peso para preferir o caminho aberto (0 = ignora)
#   turbo:      multiplica o tempo de espera entre dois turbos (menor = usa turbo mais vezes)
NIVEIS_BOTS = {
    "fraco": {"nome": "Fraco", "descr": "Erram bastante e quase não caçam. Bom para quem está começando.",
              "erro": 0.06, "percebe": 0.40, "caca": None, "cacar_todos": False, "previa": False,
              "espaco": 0, "turbo": 1.6},
    "medio": {"nome": "Mediano", "descr": "Às vezes jogam bem, às vezes erram feio.",
              "erro": 0.02, "percebe": 0.75, "caca": 13, "cacar_todos": False, "previa": True,
              "espaco": 45, "turbo": 1.0},
    "bom": {"nome": "Bom", "descr": "Jogam bem na maioria das vezes e caçam quem é menor.",
            "erro": 0.005, "percebe": 0.95, "caca": 11, "cacar_todos": True, "previa": True,
            "espaco": 60, "turbo": 0.7},
    "hack": {"nome": "Hack", "descr": "Quase não erram, reagem rápido e usam turbo o tempo todo. Para os mestres.",
             "erro": 0.0, "percebe": 1.0, "caca": 9, "cacar_todos": True, "previa": True,
             "espaco": 75, "turbo": 0.4},
}
ORDEM_NIVEIS = ["fraco", "medio", "bom", "hack"]
NOMES_EVENTOS = {
    "zona": "Zona cinza que encolhe (fora dela você perde bolinhas)",
    "arena_grande": "Arena maior com mais bots e mais bolinhas",
    "power_ups": "Power-ups (vermelho, azul, roxo e a estrela dourada rara)",
    "missoes": "Missões diárias",
    "personalidade": "Bots com personalidades diferentes",
    "treino": "Modo treino (5 bots, sem troféus)",
}
ZONA_INTERVALO = 3600           # frames entre encolhimentos da zona (60 s)
ZONA_FATOR = 0.8                # cada encolhimento mantém 80% do lado
ZONA_MIN_FRAC = 0.2             # a zona para de encolher em 20% do lado original
COR_ZONA_FORA = (58, 62, 72)    # cinza da área fora da zona
COR_BORDA_ZONA = (255, 50, 70)  # linha vermelha que marca a borda da zona segura
COR_PAREDE = (120, 200, 255)    # parede do mapa: azul claro, para não confundir com a linha vermelha da zona
ZONA_MARGEM_CABECA = 8 * TAMANHO_BLOCO   # ao encolher, a borda nunca fecha a menos disso da cabeça
ZONA_AVISO = 300                # frames (5 s) de aviso com a borda piscando antes de encolher
ZONA_ANIM = 150                 # frames (2,5 s) que a borda leva para deslizar até o novo tamanho
POWERUP_INTERVALO = 1200        # frames entre power-ups (20 s)
POWERUP_MAX = 2                 # no máximo 2 power-ups no mapa ao mesmo tempo
DURACAO_EFEITO = 420            # frames de cada power-up (7 s)
# Power-ups: formato grande com ícone branco, cor própria e fácil de reconhecer.
#   vermelho forte + raio  = VELOCIDADE
#   azul escuro + escudo   = ESCUDO
#   roxo + ferradura (ímã) = ÍMÃ
POWERUP_CORES = {"velocidade": (235, 20, 20), "escudo": (25, 70, 230), "ima": (170, 0, 230),
                 "estrela": (255, 200, 0)}
POWERUP_NOMES = {"velocidade": "Velocidade", "escudo": "Escudo", "ima": "Ímã", "estrela": "Estrela dourada"}
POWERUP_EFEITOS = {
    "velocidade": "anda rápido por 7 s, sem perder bolinhas",
    "escudo": "passa pelo corpo dos bots por 7 s",
    "ima": "puxa as bolinhas de longe por 7 s",
    "estrela": "RARÍSSIMA: 2 usos, elimina a cobra que você bater",
}
ESTRELA_CHANCE = 0.06            # chance de a estrela aparecer no lugar de um power-up comum (é rara de propósito)
ESTRELA_USOS = 2
MUNDO_LARGURA_BASE = 3840
MUNDO_ALTURA_BASE = 2160


# ============================================================
# DESENHO DAS COBRAS
# ============================================================

# Catálogo de acessórios. Cada acessório é desenhado num quadrado de 48x48 com a cabeça no centro
# e a frente da cobra apontando para a direita (+x). Depois ele é girado para a direção da cobra,
# então sempre fica centrado e alinhado com a cabeça, qualquer que seja o lado que ela esteja olhando.
CUSTO_ACESSORIO = [0, 1, 1, 2, 2, 3, 3, 4, 5, 4, 6, 7, 3, 2]   # troféus para desbloquear cada um


# ============================================================
# MUNDO COMPARTILHADO (comidas, cobras, índice espacial)
# ============================================================
CELULA_GRADE = 96                       # tamanho da célula do índice espacial (px)
DONO_JOGADOR = "jogador"                # "dono" dos pontos do corpo do jogador no índice
MODO_TECLADO = "teclado"
MODO_MOUSE = "mouse"
TAXA_CURVA_MOUSE = 0.25                 # rad/frame: giro máximo no mouse (~14°/frame). Vira de costas em ~13 frames, num pivô pequeno
TAXA_CURVA_BOT_MOUSE = 0.25             # mesmo limite para os bots, usado só se BOTS_COPIAM_MODO = True
# False: bots andam como antes (decidem a cada 4 frames, 4 direções). True: bots copiam o controle do jogador.
BOTS_COPIAM_MODO = False
RAIO_CORPO = TAMANHO_BLOCO * 0.70       # distância de "bateu no corpo"
RAIO_COLETA = TAMANHO_BLOCO * 0.70      # distância para comer comida
RAIO_IMA_TURBO = TAMANHO_BLOCO * 1.1    # durante o turbo a coleta alcança um pouco além do toque visual (~26 px)
DIRECOES_8 = tuple((math.cos(k * math.pi / 4), math.sin(k * math.pi / 4)) for k in range(8))


# Meia largura do contorno desenhado da cobra: a cobra só é "dentro" se o contorno inteiro estiver na zona,
# senão o desenho invade a área cinza (e a linha vermelha) sem ela perder nada.
MARGEM_CONTORNO_ZONA = (TAMANHO_BLOCO + 4) // 2


EVENTOS_CLASSICO = {k: False for k in NOMES_EVENTOS}


# ============================================================
# PRINCIPAL
# ============================================================
CHECAGENS_DESEMPENHO = 8        # quantas medições seguidas fazer antes de entrar no jogo
DURACAO_CHECAGEM_MS = 500       # tempo de cada medição (são 8 x 0,5 s = 4 s no total)
FPS_MINIMO = 30


# ============================================================================
# BLOCO 02: ESTADO COMPARTILHADO (janela, tela, relogio, cfg, F)
# (era o arquivo cobrinha/estado.py)
# ============================================================================

import types

cfg = dict(CFG_PADRAO)          # configuracoes atuais
F = {}                          # fontes
MUNDO_LARGURA = 3840            # o mundo tem tamanho fixo; a resolucao so muda o quanto voce enxerga
MUNDO_ALTURA = 2160

# Estado mutavel que varios blocos precisam ver. Uso: E.tela, E.W, E.H ...
E = types.SimpleNamespace(
    tela=None,
    W=1280,
    H=720,
    DESKTOP=(1920, 1080),
    relogio=None,
    _FLAGS_ATUAIS=None,
    PARTICULAS_ON=True,
    MUNDO_LARGURA=MUNDO_LARGURA,
    MUNDO_ALTURA=MUNDO_ALTURA,
)


# ============================================================================
# BLOCO 03: CONFIG (salvar e carregar cobrinha_config.json)
# (era o arquivo cobrinha/config.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Configuração salva em cobrinha_config.json: carregar, validar e salvar (recordes, bots, cor da cobra...)."""


def recalcular_trofeus(c):
    """Troféus = vitórias totais − custo dos acessórios já desbloqueados.
    Não é um contador independente, então nunca sai de sincronia com as vitórias
    (saves antigos, onde 'trofeus' ficou 0 com 28 vitórias, são corrigidos aqui)."""
    gasto = sum(CUSTO_ACESSORIO[i] for i in c["desbloqueados"] if 0 <= i < len(CUSTO_ACESSORIO))
    # Bônus: cada conquista e cada missão concluída também vale 1 troféu.
    bonus = len(c.get("conquistas", [])) + int(c.get("missoes_feitas", 0))
    c["trofeus"] = max(0, int(c["vitorias"]) + bonus - gasto)


def carregar_config():
    c = copy.deepcopy(CFG_PADRAO)
    try:
        with open(ARQUIVO_CONFIG, "r", encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            for k, v in dados.items():
                if k in c and type(v) == type(c[k]):
                    c[k] = v
            # Cada campo é validado sozinho: um valor ruim não impede a validação dos outros.
            for ajuste in (_ajustar_eventos, _ajustar_numeros, _ajustar_cor_acessorios,
                           _ajustar_missoes, _ajustar_modo_video):
                try:
                    ajuste(c)
                except (ValueError, TypeError, KeyError):
                    c.update({k: copy.deepcopy(CFG_PADRAO[k]) for k in ajuste.__campos__ if k in CFG_PADRAO})
            recalcular_trofeus(c)
    except (OSError, ValueError, TypeError):
        pass
    return c


def _ajustar_eventos(c):
    ev = {**CFG_PADRAO["eventos"], **{k: bool(v) for k, v in c["eventos"].items() if k in CFG_PADRAO["eventos"]}}
    c["eventos"] = ev


_ajustar_eventos.__campos__ = ("eventos",)


def _ajustar_numeros(c):
    c["conquistas"] = [x for x in c["conquistas"] if x in [q[0] for q in CONQUISTAS]]
    c["recorde_tamanho"] = max(0, int(c["recorde_tamanho"]))
    c["recorde_eliminacoes"] = max(0, int(c["recorde_eliminacoes"]))
    c["missoes_feitas"] = max(0, int(c["missoes_feitas"]))
    c["bots"] = max(5, min(100, int(c["bots"])))
    if c["fps_limite"] not in OPCOES_FPS:
        c["fps_limite"] = 60
    if c["dificuldade_bots"] not in NIVEIS_BOTS:
        c["dificuldade_bots"] = "medio"


_ajustar_numeros.__campos__ = ("conquistas", "recorde_tamanho", "recorde_eliminacoes", "missoes_feitas",
                               "bots", "fps_limite", "dificuldade_bots")


def _ajustar_cor_acessorios(c):
    if not (isinstance(c["cor"], list) and len(c["cor"]) == 3):
        c["cor"] = list(CFG_PADRAO["cor"])
    c["cor"] = [max(0, min(255, int(v))) for v in c["cor"]]
    c["acessorio"] = max(0, min(len(ACESSORIOS_LISTA) - 1, int(c["acessorio"])))
    c["desbloqueados"] = sorted({int(i) for i in c["desbloqueados"]
                                 if 0 <= int(i) < len(ACESSORIOS_LISTA)} | {0})
    if c["acessorio"] not in c["desbloqueados"]:
        c["acessorio"] = 0


_ajustar_cor_acessorios.__campos__ = ("cor", "acessorio", "desbloqueados")


def _ajustar_missoes(c):
    if not isinstance(c["missoes"], dict):
        c["missoes"] = copy.deepcopy(CFG_PADRAO["missoes"])


_ajustar_missoes.__campos__ = ("missoes",)


def _ajustar_modo_video(c):
    if c["modo_tela"] not in [m[0] for m in MODOS_TELA]:
        c["modo_tela"] = "janela"


_ajustar_modo_video.__campos__ = ("modo_tela",)


def salvar_config():
    """Grava em um arquivo temporário e troca de uma vez: se o jogo fechar no meio, o save antigo continua intacto."""
    tmp = ARQUIVO_CONFIG + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, ARQUIVO_CONFIG)
    except OSError:
        pass


# ============================================================================
# BLOCO 04: VIDEO (janela, resolucao, tela cheia F12)
# (era o arquivo cobrinha/video.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Janela e vídeo: resolução, tela cheia (F12), ícone da janela."""


def lista_resolucoes(modo):
    """Resoluções que cabem no monitor (na janela, deixa folga pra barra de título e barra de tarefas)."""
    dw, dh = E.DESKTOP
    if modo == "janela":
        dh = dh - 90
    base = set(RESOLUCOES_BASE)
    base.add(tuple(E.DESKTOP))
    lista = sorted(r for r in base if r[0] <= dw and r[1] <= dh)
    return lista or [(960, 540)]


def resolucao_mais_proxima(res, lista):
    return min(lista, key=lambda r: abs(r[0] - res[0]) + abs(r[1] - res[1]))


def _criar_icone():
    ic = pygame.Surface((32, 32), pygame.SRCALPHA)
    pygame.draw.circle(ic, (0, 120, 70), (16, 16), 15)
    pygame.draw.circle(ic, VERDE_NEON, (16, 16), 12)
    pygame.draw.circle(ic, BRANCO, (12, 12), 4)
    pygame.draw.circle(ic, BRANCO, (21, 12), 4)
    pygame.draw.circle(ic, PRETO, (13, 12), 2)
    pygame.draw.circle(ic, PRETO, (22, 12), 2)
    return ic


def aplicar_video():
    """Cria/recria a janela conforme cfg. Devolve False se precisou cair pro modo seguro.
    Tela cheia usa a resolução nativa do monitor, sem escalar: escalar deixava a imagem e o mouse desalinhados."""
    modo = cfg["modo_tela"]
    if modo == "tela_cheia":
        res = tuple(E.DESKTOP)
        flags = pygame.FULLSCREEN
    else:
        lista = lista_resolucoes(modo)
        res = (cfg["largura"], cfg["altura"])
        if res not in lista:
            res = resolucao_mais_proxima(res, lista)
        flags = pygame.NOFRAME if modo == "sem_borda" else 0

    ok = True
    os.environ["SDL_VIDEO_CENTERED"] = "1"
    try:
        # Sem quit()/init() aqui: recriar o módulo de vídeo fazia a janela nascer de novo
        # no X11 (centralizada e "pulando") ao apertar F12. set_mode direto troca o modo na mesma janela.
        try:
            pygame.display.set_icon(_criar_icone())
        except pygame.error:
            pass
        E.tela = pygame.display.set_mode(res, flags)
    except pygame.error:
        ok = False
        cfg["modo_tela"] = "janela"
        flags = 0
        res = resolucao_mais_proxima((1024, 576), lista_resolucoes("janela"))
        pygame.display.quit()
        pygame.display.init()
        E.tela = pygame.display.set_mode(res, 0)
    E._FLAGS_ATUAIS = flags
    E.W, E.H = E.tela.get_size()
    if cfg["modo_tela"] != "tela_cheia":
        cfg["largura"], cfg["altura"] = E.W, E.H
    pygame.display.set_caption("Snake Battle Royale")
    return ok


def alternar_tela_cheia():
    """F12: alterna entre tela cheia e janela."""
    if cfg["modo_tela"] == "tela_cheia":
        cfg["modo_tela"] = "janela"
        lista = lista_resolucoes("janela")
        if (cfg["largura"], cfg["altura"]) not in lista:
            r = resolucao_mais_proxima((cfg["largura"], cfg["altura"]), lista)
            cfg["largura"], cfg["altura"] = r
    else:
        cfg["modo_tela"] = "tela_cheia"
    aplicar_video()
    salvar_config()


def aplicar_preferencias():
    E.PARTICULAS_ON = bool(cfg["particulas"])


# ============================================================================
# BLOCO 05: SONS
# (era o arquivo cobrinha/sons.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Sons do jogo (gerados por código, sem arquivos de áudio)."""


# ============================================================
# SONS (gerados em código, sem arquivos: onda quadrada com subida/descida de tom)
# ============================================================
SONS = {}


def _gerar_som(f_ini, f_fim, dur_ms, vol=0.25):
    try:
        taxa, formato, canais = pygame.mixer.get_init()
        if formato != -16:
            return None
        n = int(taxa * dur_ms / 1000)
        buf = array("h")
        fase = 0.0
        for i in range(n):
            f = f_ini + (f_fim - f_ini) * i / max(1, n)
            fase += f / taxa
            onda = 1.0 if (fase % 1.0) < 0.5 else -1.0
            envelope = 1.0 - i / n
            v = int(onda * envelope * vol * 32767)
            for _ in range(canais):
                buf.append(v)
        return pygame.mixer.Sound(buffer=buf.tobytes())
    except (pygame.error, AttributeError, TypeError, ValueError):
        return None


def iniciar_sons():
    SONS.clear()
    try:
        if pygame.mixer.get_init() is None:
            return
    except pygame.error:
        return
    SONS["comer"] = _gerar_som(880, 1320, 60, 0.12)
    SONS["eliminar"] = _gerar_som(300, 600, 180, 0.2)
    SONS["perder"] = _gerar_som(400, 120, 350, 0.2)
    SONS["powerup"] = _gerar_som(600, 1200, 200, 0.2)
    SONS["vitoria"] = _gerar_som(523, 1046, 500, 0.2)
    SONS["game_over"] = _gerar_som(300, 60, 600, 0.2)


def tocar(nome):
    s = SONS.get(nome)
    if s is not None:
        try:
            s.play()
        except pygame.error:
            pass


# ============================================================================
# BLOCO 06: UI (textos, paineis, grade, slider, icones dos power-ups)
# (era o arquivo cobrinha/ui.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Peças de desenho de interface: textos, painéis, grade do fundo, slider de cor e ícones dos power-ups."""


def desenhar_powerup(surf, x, y, tipo, r):
    """Desenha um power-up: disco colorido com borda branca e um ícone que mostra o que ele faz."""
    cor = POWERUP_CORES[tipo]
    pygame.draw.circle(surf, cor, (x, y), r + 4)
    pygame.draw.circle(surf, BRANCO, (x, y), r + 4, 3)
    if tipo == "velocidade":        # raio
        pts = [(x + 3, y - 8), (x - 5, y + 1), (x, y + 1), (x - 3, y + 8), (x + 5, y - 1), (x, y - 1)]
        pygame.draw.polygon(surf, BRANCO, pts)
    elif tipo == "escudo":          # escudo
        pts = [(x - 6, y - 7), (x + 6, y - 7), (x + 6, y + 1), (x, y + 8), (x - 6, y + 1)]
        pygame.draw.polygon(surf, BRANCO, pts)
    elif tipo == "estrela":         # estrela de 5 pontas
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            rr = 9 if k % 2 == 0 else 4
            pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
        pygame.draw.polygon(surf, BRANCO, pts)
    else:                           # ímã: ferradura
        pygame.draw.line(surf, BRANCO, (x - 5, y - 7), (x - 5, y + 2), 4)
        pygame.draw.line(surf, BRANCO, (x + 5, y - 7), (x + 5, y + 2), 4)
        pygame.draw.rect(surf, BRANCO, (x - 5, y + 1, 10, 4))


# ============================================================
# AJUDANTES DE TEXTO E PAINÉIS (com cache, pra não gastar CPU)
# ============================================================
_CACHE_TXT = {}
_CACHE_PAINEL = {}


def texto(fonte, s, cor):
    k = (id(fonte), s, cor)
    sup = _CACHE_TXT.get(k)
    if sup is None:
        if len(_CACHE_TXT) > 600:
            _CACHE_TXT.clear()
        sup = fonte.render(s, True, cor)
        _CACHE_TXT[k] = sup
    return sup


def escrever(s, fonte, cor, x, y, ancora="c", surface=None):
    """Escreve texto com (x, y) = centro vertical. ancora: 'c' centro, 'e' esquerda, 'd' direita."""
    alvo = surface if surface is not None else E.tela
    t = texto(fonte, s, cor)
    if ancora == "c":
        pos = (x - t.get_width() // 2, y - t.get_height() // 2)
    elif ancora == "e":
        pos = (x, y - t.get_height() // 2)
    else:
        pos = (x - t.get_width(), y - t.get_height() // 2)
    alvo.blit(t, pos)
    return t


def painel_alpha(w, h, cor, borda=None, raio=0):
    k = (w, h, cor, borda, raio)
    s = _CACHE_PAINEL.get(k)
    if s is None:
        if len(_CACHE_PAINEL) > 60:
            _CACHE_PAINEL.clear()
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(s, cor, (0, 0, w, h), border_radius=raio)
        if borda:
            pygame.draw.rect(s, borda, (0, 0, w, h), width=2, border_radius=raio)
        _CACHE_PAINEL[k] = s
    return s


def escurecer(c, v=50):
    return (max(0, c[0] - v), max(0, c[1] - v), max(0, c[2] - v))


def desenhar_coracao(surf, cx, cy, r, cor):
    pygame.draw.circle(surf, cor, (cx - r // 2, cy - r // 4), r // 2 + 1)
    pygame.draw.circle(surf, cor, (cx + r // 2, cy - r // 4), r // 2 + 1)
    pygame.draw.polygon(surf, cor, [(cx - r - 1, cy - r // 4 + 1), (cx + r + 1, cy - r // 4 + 1), (cx, cy + r)])


def desenhar_retangulo_tracejado(surf, rect, cor, traco=14, vazio=9):
    """Contorno tracejado (para mostrar onde a zona vai fechar)."""
    x, y, w, h = [int(v) for v in rect]
    for (ax, ay), (bx, by) in (((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)),
                               ((x + w, y + h), (x, y + h)), ((x, y + h), (x, y))):
        dx, dy = bx - ax, by - ay
        comp = max(1, int(math.hypot(dx, dy)))
        t = 0
        while t < comp:
            t2 = min(comp, t + traco)
            p1 = (ax + dx * t / comp, ay + dy * t / comp)
            p2 = (ax + dx * t2 / comp, ay + dy * t2 / comp)
            pygame.draw.line(surf, cor, p1, p2, 3)
            t = t2 + vazio


def desenhar_grade(surf, cam_x, cam_y, x0, y0, x1, y1, passo=96):
    for gx in range(-(int(cam_x) % passo), E.W + 1, passo):
        if x0 <= gx <= x1:
            pygame.draw.line(surf, COR_GRADE, (gx, y0), (gx, y1), 1)
    for gy in range(-(int(cam_y) % passo), E.H + 1, passo):
        if y0 <= gy <= y1:
            pygame.draw.line(surf, COR_GRADE, (x0, gy), (x1, gy), 1)


def desenhar_fundo_menu():
    E.tela.fill(COR_FUNDO)
    t = pygame.time.get_ticks() * 0.02
    desenhar_grade(E.tela, t, t * 0.6, 0, 0, E.W, E.H)


# ============================================================
# SLIDER
# ============================================================
class SliderRGB:
    def __init__(self, x, y, w, h, min_v, max_v, val_ini, cor_barra):
        self.rect = pygame.Rect(x, y, w, h)
        self.min_v = min_v
        self.max_v = max_v
        self.val = val_ini
        self.cor_barra = cor_barra
        self.arrastando = False

    def desenhar(self, surface):
        pygame.draw.rect(surface, (35, 45, 65), self.rect, border_radius=5)
        largura_pista = int((self.val - self.min_v) / (self.max_v - self.min_v) * self.rect.width)
        pista = pygame.Rect(self.rect.x, self.rect.y, largura_pista, self.rect.height)
        pygame.draw.rect(surface, self.cor_barra, pista, border_radius=5)
        pygame.draw.circle(surface, BRANCO, (self.rect.x + largura_pista, self.rect.centery), self.rect.height // 2 + 3)

    def atualizar(self, evento):
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            r = pygame.Rect(self.rect.x - 8, self.rect.y - 8, self.rect.width + 16, self.rect.height + 16)
            if r.collidepoint(evento.pos):
                self.arrastando = True
                self._mover(evento.pos[0])
        elif evento.type == pygame.MOUSEBUTTONUP and evento.button == 1:
            self.arrastando = False
        elif evento.type == pygame.MOUSEMOTION and self.arrastando:
            self._mover(evento.pos[0])

    def _mover(self, mx):
        rel_x = max(0, min(mx - self.rect.x, self.rect.width))
        self.val = int(self.min_v + (rel_x / self.rect.width) * (self.max_v - self.min_v))


# ============================================================================
# BLOCO 07: CONTROLE USB (PS2) e eventos globais
# (era o arquivo cobrinha/controle.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Entrada pelo controle USB (PS2) e eventos que valem em qualquer tela (fechar janela, F12)."""


class SairDoJogo(Exception):
    """Levantada quando o jogador fecha a janela, pra sair limpo de qualquer menu."""


# ============================================================
# CONTROLE USB (ex.: controle de PS2 genérico com adaptador USB)
# ============================================================
# Funciona com o direcional (D-pad) e com o analógico esquerdo. Botões:
#   nos menus:  direcional/analógico = navegar   1º botão ou START = escolher   2º botão ou SELECT = voltar
#               3º ou 4º botão = jogar de novo (tela de fim)
#   no jogo:    direcional/analógico = mover   qualquer botão de ação ou de ombro = turbo   START ou SELECT = pausa
# Cada controle genérico numera os botões de um jeito, por isso o turbo vale para vários botões.
def _tipo_evento(nome):
    return getattr(pygame, nome, -1)     # -1 = esta versão do pygame não tem esse evento


EV_JOY_ADD = _tipo_evento("JOYDEVICEADDED")
EV_JOY_REM = _tipo_evento("JOYDEVICEREMOVED")
EV_JOY_EIXO = _tipo_evento("JOYAXISMOTION")
EV_JOY_HAT = _tipo_evento("JOYHATMOTION")
EV_JOY_BOTAO = _tipo_evento("JOYBUTTONDOWN")
EVENTOS_JOY = {EV_JOY_EIXO, EV_JOY_HAT, EV_JOY_BOTAO, _tipo_evento("JOYBUTTONUP"), _tipo_evento("JOYBALLMOTION")}
JOY_ZONA_MORTA = 0.4                  # o analógico só conta depois de passar disso (evita "andar sozinho")
BOTOES_PAUSA = (8, 9)                 # SELECT e START na maioria dos controles de PS2
_CONTROLES = {}                       # id do controle -> objeto Joystick
_EIXO_ESTADO = {}                     # (id, eixo) -> -1, 0 ou 1: faz o menu andar uma vez por empurrão


def _abrir_controle(indice):
    try:
        j = pygame.joystick.Joystick(indice)
        _CONTROLES[j.get_instance_id()] = j
    except (pygame.error, AttributeError, ValueError, IndexError):
        pass


def iniciar_controles():
    """Liga os controles que já estão conectados. Os que forem plugados depois entram por evento."""
    try:
        pygame.joystick.init()
        for i in range(pygame.joystick.get_count()):
            _abrir_controle(i)
    except (pygame.error, AttributeError):
        pass


def _fechar_controle(id_controle):
    _CONTROLES.pop(id_controle, None)
    for k in [k for k in _EIXO_ESTADO if k[0] == id_controle]:
        del _EIXO_ESTADO[k]


def nome_controle():
    """Nome do primeiro controle conectado, ou None."""
    for j in list(_CONTROLES.values()):
        try:
            return j.get_name()
        except pygame.error:
            continue
    return None


def ler_controle():
    """Estado do primeiro controle que responder: (vx, vy, turbo).
    vx, vy: direção que o jogador está apontando (-1 a 1; tela: y positivo é para baixo), (0, 0) se solto."""
    for j in list(_CONTROLES.values()):
        try:
            vx = vy = 0.0
            if j.get_numhats() > 0:          # direcional digital (preciso)
                hx, hy = j.get_hat(0)
                if hx or hy:
                    n = math.hypot(hx, hy)
                    vx, vy = hx / n, -hy / n
            if vx == 0.0 and vy == 0.0 and j.get_numaxes() >= 2:     # analógico (ou direcional que vira eixo)
                ax, ay = j.get_axis(0), j.get_axis(1)
                m = math.hypot(ax, ay)
                if m >= JOY_ZONA_MORTA:
                    vx, vy = ax / m, ay / m
            turbo = any(j.get_button(b) for b in range(min(8, j.get_numbuttons())))
            return vx, vy, turbo
        except pygame.error:
            continue
    return 0.0, 0.0, False


def tecla_do_controle(ev):
    """Traduz um evento do controle na tecla equivalente dos menus. None se não for um dos usados."""
    t = ev.type
    if t == EV_JOY_HAT:
        hx, hy = ev.value
        if hy == 1:
            return pygame.K_UP
        if hy == -1:
            return pygame.K_DOWN
        if hx == -1:
            return pygame.K_LEFT
        if hx == 1:
            return pygame.K_RIGHT
        return None
    if t == EV_JOY_EIXO and ev.axis in (0, 1):
        chave = (getattr(ev, "instance_id", 0), ev.axis)
        novo = 0 if abs(ev.value) < JOY_ZONA_MORTA else (1 if ev.value > 0 else -1)
        antigo = _EIXO_ESTADO.get(chave, 0)
        _EIXO_ESTADO[chave] = novo
        if novo != 0 and novo != antigo:
            if ev.axis == 0:
                return pygame.K_RIGHT if novo > 0 else pygame.K_LEFT
            return pygame.K_DOWN if novo > 0 else pygame.K_UP
        return None
    if t == EV_JOY_BOTAO:
        if ev.button in (0, 9):
            return pygame.K_RETURN
        if ev.button in (1, 8):
            return pygame.K_ESCAPE
        if ev.button in (2, 3):
            return pygame.K_r
    return None


def postar_tecla(tecla):
    """Coloca uma tecla na fila de eventos, como se tivesse sido apertada no teclado."""
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=tecla, mod=0, unicode="", scancode=0))


_REP = {"tecla": None, "proximo": 0}


def repeticao_controle():
    """Direcional ou analógico segurado nos menus: repete a tecla (primeiro uma pausa, depois a cada 0,11 s).
    Sem isso, ir de 5 a 100 bots exigiria apertar 19 vezes. Devolve a tecla a repetir ou None."""
    if not _CONTROLES:
        return None
    vx, vy, _ = ler_controle()
    if vx == 0.0 and vy == 0.0:
        _REP["tecla"] = None
        return None
    if abs(vx) >= abs(vy):
        tecla = pygame.K_RIGHT if vx > 0 else pygame.K_LEFT
    else:
        tecla = pygame.K_DOWN if vy > 0 else pygame.K_UP
    agora = pygame.time.get_ticks()
    if tecla != _REP["tecla"]:
        _REP["tecla"] = tecla
        _REP["proximo"] = agora + 450      # o primeiro toque já veio do evento do controle
        return None
    if agora >= _REP["proximo"]:
        _REP["proximo"] = agora + 110
        return tecla
    return None


def tratar_global(ev):
    """Eventos que valem em qualquer tela. Devolve True se consumiu o evento."""
    if ev.type == pygame.QUIT:
        raise SairDoJogo()
    if ev.type == pygame.KEYDOWN and ev.key == pygame.K_F12:
        alternar_tela_cheia()
        return True
    if ev.type == EV_JOY_ADD:
        _abrir_controle(ev.device_index)
        return True
    if ev.type == EV_JOY_REM:
        _fechar_controle(ev.instance_id)
        return True
    if ev.type in EVENTOS_JOY:
        # Nos menus, o controle vira as teclas que o menu já entende (setas, ENTER, ESC, R).
        tecla = tecla_do_controle(ev)
        if tecla is not None:
            postar_tecla(tecla)
        return True
    return False


# ============================================================================
# BLOCO 08: PARTICULAS (explosoes e rastro do turbo)
# (era o arquivo cobrinha/particulas.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Efeitos de partículas: explosões e rastro do turbo."""


# ============================================================
# PARTÍCULAS
# ============================================================
class SistemaParticulas:
    LIMITE = 350

    def __init__(self):
        self.particulas = []

    def limpar(self):
        self.particulas = []

    def adicionar_explosao(self, x, y, cor, quantidade=8):
        if not E.PARTICULAS_ON or len(self.particulas) > self.LIMITE:
            return
        for _ in range(quantidade):
            ang = random.uniform(0, math.tau)
            vel = random.uniform(1.5, 3.5)
            self.particulas.append([x, y, math.cos(ang) * vel, math.sin(ang) * vel, cor,
                                    random.uniform(2, 4), random.randint(10, 20)])

    def adicionar_rastro_turbo(self, x, y, dir_x, dir_y):
        if not E.PARTICULAS_ON or len(self.particulas) > self.LIMITE:
            return
        vx = -dir_x * random.uniform(2.0, 4.0) + random.uniform(-0.8, 0.8)
        vy = -dir_y * random.uniform(2.0, 4.0) + random.uniform(-0.8, 0.8)
        cor = random.choice([TURBO_COR, AMARELO_NEON, VERMELHO_ALERTA])
        self.particulas.append([x, y, vx, vy, cor, random.uniform(3, 6), random.randint(8, 14)])

    def atualizar(self):
        novas = []
        for p in self.particulas:
            p[0] += p[2]
            p[1] += p[3]
            p[6] -= 1
            if p[6] > 0:
                novas.append(p)
        self.particulas = novas

    def desenhar(self, camera_x, camera_y):
        for p in self.particulas:
            sx = p[0] - camera_x
            sy = p[1] - camera_y
            if 0 <= sx <= E.W and 0 <= sy <= E.H:
                raio = int(p[5] * (p[6] / 14))
                if raio > 0:
                    pygame.draw.circle(E.tela, p[4], (int(sx), int(sy)), raio)


particulas_global = SistemaParticulas()


# ============================================================================
# BLOCO 09: DESENHO DA COBRA (corpo, rosto, acessorios)
# (era o arquivo cobrinha/desenho_cobra.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Desenho das cobras: corpo, rosto e acessórios."""


_OURO = (255, 211, 42)
_CACHE_ACESS = {}


def _cor_contorno(cor):
    """Contorno preto em corpos claros e branco em corpos escuros: o acessório aparece em qualquer cor de cobra."""
    lum = 0.299 * cor[0] + 0.587 * cor[1] + 0.114 * cor[2]
    return (0, 0, 0) if lum > 110 else (255, 255, 255)


def _poly(s, pts, cor, cont):
    pygame.draw.polygon(s, cont, pts, 4)
    pygame.draw.polygon(s, cor, pts)


def _circ(s, c, r, cor, cont):
    pygame.draw.circle(s, cont, c, r + 2)
    pygame.draw.circle(s, cor, c, r)


def _desenhar_acessorio_base(idx, s, cont):
    if idx == 1:  # Coroa Real: estrela dourada atrás dos olhos
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            rr = 10 if k % 2 == 0 else 5.5
            pts.append((20 + math.cos(ang) * rr, 24 + math.sin(ang) * rr))
        _poly(s, pts, _OURO, cont)
    elif idx == 2:  # Óculos Escuros: duas lentes sobre os olhos
        for y in (17, 31):
            _circ(s, (30, y), 5, (25, 25, 35), cont)
        pygame.draw.line(s, cont, (30, 17), (30, 31), 4)
        pygame.draw.line(s, (25, 25, 35), (30, 17), (30, 31), 2)
    elif idx == 3:  # Chapéu de Festa: cone rosa com pompom
        _poly(s, [(12, 15), (12, 33), (30, 24)], (255, 0, 128), cont)
        _circ(s, (12, 24), 3, _OURO, cont)
    elif idx == 4:  # Bandana Ninja: faixa vermelha com pontas para trás
        _poly(s, [(19, 6), (24, 6), (24, 42), (19, 42)], (235, 47, 6), cont)
        _poly(s, [(19, 21), (3, 12), (9, 24)], (235, 47, 6), cont)
        _poly(s, [(19, 27), (3, 36), (9, 24)], (235, 47, 6), cont)
    elif idx == 5:  # Boné Cyber: boné azul com aba
        _circ(s, (20, 24), 9, (0, 168, 255), cont)
        _poly(s, [(26, 17), (35, 20), (35, 28), (26, 31)], (0, 95, 150), cont)
    elif idx == 6:  # Auréola Dourada: anel de luz em volta da cabeça
        pygame.draw.circle(s, cont, (24, 24), 18, 6)
        pygame.draw.circle(s, _OURO, (24, 24), 18, 3)
    elif idx == 7:  # Chifres de Diabo
        _poly(s, [(18, 12), (4, 2), (10, 16)], (200, 30, 30), cont)
        _poly(s, [(18, 36), (4, 46), (10, 32)], (200, 30, 30), cont)
    elif idx == 8:  # Asas de Anjo
        _poly(s, [(22, 20), (2, 4), (6, 22), (14, 26)], (240, 246, 255), cont)
        _poly(s, [(22, 28), (2, 44), (6, 26), (14, 22)], (240, 246, 255), cont)
    elif idx == 9:  # Antena Robô: haste com bolinha vermelha
        pygame.draw.line(s, cont, (18, 24), (4, 24), 5)
        pygame.draw.line(s, (170, 180, 190), (18, 24), (4, 24), 2)
        _circ(s, (4, 24), 4, (255, 50, 50), cont)
    elif idx == 10:  # Capacete Espacial: bolha translúcida
        pygame.draw.circle(s, (120, 220, 255, 110), (24, 24), 17)
        pygame.draw.circle(s, cont, (24, 24), 17, 3)
        pygame.draw.circle(s, (255, 255, 255, 200), (17, 15), 3)
    elif idx == 11:  # Capa de Herói: capa vermelha esvoaçando para trás
        _poly(s, [(16, 12), (16, 36), (2, 44), (3, 20)], (200, 30, 40), cont)
        _circ(s, (16, 24), 3, _OURO, cont)
    elif idx == 12:  # Tapa-olho Pirata
        pygame.draw.line(s, (25, 25, 35), (30, 31), (16, 10), 4)
        _circ(s, (30, 31), 5, (25, 25, 35), cont)
    elif idx == 13:  # Laço Rosa atrás da cabeça
        _poly(s, [(16, 24), (4, 14), (6, 24)], (255, 105, 180), cont)
        _poly(s, [(16, 24), (4, 34), (6, 24)], (255, 105, 180), cont)
        _circ(s, (16, 24), 4, (255, 105, 180), cont)


def _acessorio_surface(idx, cont):
    chave = (idx, cont)
    s = _CACHE_ACESS.get(chave)
    if s is None:
        s = pygame.Surface((48, 48), pygame.SRCALPHA)
        _desenhar_acessorio_base(idx, s, cont)
        _CACHE_ACESS[chave] = s
    return s


def desenhar_rosto_e_acessorios(surface, sx, sy, dx, dy, em_turbo, acessorio_idx, cor_corpo=(0, 255, 136)):
    raio = TAMANHO_BLOCO // 2
    if dx == 0 and dy == 0:
        dx, dy = 1, 0
    norma = math.hypot(dx, dy)
    if norma > 0:
        dx, dy = dx / norma, dy / norma

    off_frente_x, off_frente_y = dx * 6, dy * 6
    per_x, per_y = -dy * 7, dx * 7

    def iponto(x, y):
        return (int(round(x)), int(round(y)))

    olho1 = (int(sx + off_frente_x + per_x), int(sy + off_frente_y + per_y))
    olho2 = (int(sx + off_frente_x - per_x), int(sy + off_frente_y - per_y))

    lx, ly = sx + dx * (raio + 8), sy + dy * (raio + 8)
    pygame.draw.line(surface, VERMELHO_BARREIRA, iponto(sx + dx * raio, sy + dy * raio), iponto(lx, ly), 2)
    pygame.draw.line(surface, VERMELHO_BARREIRA, iponto(lx, ly), iponto(lx + per_x * 0.4, ly + per_y * 0.4), 2)
    pygame.draw.line(surface, VERMELHO_BARREIRA, iponto(lx, ly), iponto(lx - per_x * 0.4, ly - per_y * 0.4), 2)

    cor_olho = AMARELO_NEON if em_turbo else BRANCO
    cor_pupila = VERMELHO_ALERTA if em_turbo else PRETO
    for o in (olho1, olho2):
        pygame.draw.circle(surface, PRETO, o, 7)
        pygame.draw.circle(surface, cor_olho, o, 5)
        pygame.draw.circle(surface, cor_pupila, (int(o[0] + dx * 2), int(o[1] + dy * 2)), 2)

    if 0 < acessorio_idx < len(ACESSORIOS_LISTA):
        surf = _acessorio_surface(acessorio_idx, _cor_contorno(cor_corpo))
        ang = math.degrees(math.atan2(dy, dx))
        rot = pygame.transform.rotate(surf, -ang)
        surface.blit(rot, rot.get_rect(center=(int(round(sx)), int(round(sy)))))


def desenhar_cobra_estilizada(surface, historico, cor_principal, cor_borda, camera_x, camera_y,
                              dx, dy, em_turbo=False, acessorio_idx=0, cortar=True):
    n = len(historico)
    if n == 0:
        return
    sw, sh = surface.get_width(), surface.get_height()
    raio = TAMANHO_BLOCO // 2
    margem = TAMANHO_BLOCO + 6

    # Corte rápido: se a cabeça está mais longe da tela do que o corpo consegue alcançar, nem desenha
    if cortar:
        alcance = n * VELOCIDADE_TURBO + TAMANHO_BLOCO * 2
        hx0, hy0 = historico[0][0] - camera_x, historico[0][1] - camera_y
        if hx0 < -alcance or hx0 > sw + alcance or hy0 < -alcance or hy0 > sh + alcance:
            return

    passo = 2 if n > 16 else 1
    idx = list(range(0, n, passo))
    if idx[-1] != n - 1:
        idx.append(n - 1)

    pts = []
    vis = []
    for i in idx:
        x, y = historico[i]
        px, py = x - camera_x + raio, y - camera_y + raio
        pts.append((int(round(px)), int(round(py))))
        vis.append(-margem <= px <= sw + margem and -margem <= py <= sh + margem)

    cabeca_x, cabeca_y = pts[0]
    if not any(vis):
        return
    # Linhas contínuas (uma chamada por cobra) + juntas redondas só nos pontos visíveis: sem "buracos" nas curvas.
    esp_borda = TAMANHO_BLOCO + 4
    esp_corpo = TAMANHO_BLOCO - 2
    if len(pts) >= 2:
        pygame.draw.lines(surface, cor_borda, False, pts, esp_borda)
    # Juntas: nos pontos de curva são SEMPRE desenhadas (era ali que a faixa grossa deixava buraco por fora);
    # nos trechos retos, uma a cada 'stride' basta.
    stride = max(1, len(pts) // 15)
    juntas = []
    ultimo = len(pts) - 1
    for k in range(len(pts)):
        if not vis[k]:
            continue
        if k % stride == 0 or k == 0 or k == ultimo:
            juntas.append(pts[k])
            continue
        ax, ay = pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]
        bx, by = pts[k + 1][0] - pts[k][0], pts[k + 1][1] - pts[k][1]
        cruz = ax * by - ay * bx
        if cruz * cruz > 0.0016 * (ax * ax + ay * ay) * (bx * bx + by * by):   # curva de mais de ~2 graus
            juntas.append(pts[k])
    for p in juntas:
        pygame.draw.circle(surface, cor_borda, p, esp_borda // 2)
    if len(pts) >= 2:
        pygame.draw.lines(surface, cor_principal, False, pts, esp_corpo)
    for p in juntas:
        pygame.draw.circle(surface, cor_principal, p, esp_corpo // 2)

    if not vis[0]:
        return
    cor_cabeca = TURBO_COR if em_turbo else cor_principal
    pygame.draw.circle(surface, cor_cabeca, (int(cabeca_x), int(cabeca_y)), raio + 1)
    if n > 1 and dx == 0 and dy == 0:
        v_dx = historico[0][0] - historico[1][0]
        v_dy = historico[0][1] - historico[1][1]
        if v_dx != 0 or v_dy != 0:
            dx, dy = v_dx, v_dy
    desenhar_rosto_e_acessorios(surface, cabeca_x, cabeca_y, dx, dy, em_turbo, acessorio_idx, cor_principal)


# ============================================================================
# BLOCO 10: MUNDO (comidas, zona cinza, colisoes, nascimento, morte dos bots)
# (era o arquivo cobrinha/mundo.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""O mundo do jogo: comidas, zona cinza, índice de colisão, nascimento das cobras e morte dos bots."""


class _Mundo:
    def __init__(self):
        self.reset()

    def reset(self):
        self.comidas = {}
        self.cache_comidas = []
        self.ias = []
        self.hist_player = []
        self.ppos = None          # posição do jogador (None = jogador fora de campo)
        self.player_letal = True  # False enquanto o jogador está protegido
        self.player_tamanho = 3
        self.player_dir = (1, 0)
        self.modo = MODO_TECLADO  # modo de controle do jogador: os bots copiam esse modo
        self.indice = {}          # índice espacial: célula -> [(x, y, dono, i)]
        self.fila_comida = []     # posições de comida solta por cobras mortas, entram aos poucos
        self.zona = None          # [x0, y0, x1, y1] da zona segura (None = sem zona)
        self.zona_anim = None     # encolhimento em andamento: {"de", "para", "t"}
        self.zona_aviso = False   # True nos 5 s antes de encolher (a borda pisca)
        self.zona_previa = None   # onde a zona vai fechar (contorno tracejado no aviso)
        self.powerups = {}        # posição -> tipo ("escudo", "ima", "velocidade")
        self.max_comidas = MAX_COMIDAS
        self.usar_personalidade = True
        self.nivel = NIVEIS_BOTS["medio"]     # nível dos bots desta partida (definido em Partida.__init__)


MUNDO = _Mundo()


def construir_indice():
    """Monta o índice espacial dos corpos uma vez por frame. Evita varrer todas as cobras a cada checagem."""
    idx = {}

    def adicionar(hist, dono):
        for i in range(0, len(hist), 2):
            x, y = hist[i]
            k = (int(x) // CELULA_GRADE, int(y) // CELULA_GRADE)
            lista = idx.get(k)
            if lista is None:
                idx[k] = [(x, y, dono, i)]
            else:
                lista.append((x, y, dono, i))

    if MUNDO.hist_player:
        adicionar(MUNDO.hist_player, DONO_JOGADOR)
    for ia in MUNDO.ias:
        if ia.em_campo and ia.historico:
            adicionar(ia.historico, ia)
    MUNDO.indice = idx


def _vizinhos(x, y, raio):
    cg = CELULA_GRADE
    idx = MUNDO.indice
    out = []
    for gx in range(int(x - raio) // cg, int(x + raio) // cg + 1):
        for gy in range(int(y - raio) // cg, int(y + raio) // cg + 1):
            lista = idx.get((gx, gy))
            if lista:
                out.extend(lista)
    return out


def corpo_perto(x, y, raio, excluir=()):
    """True se algum corpo (de cobra em campo) está a menos de 'raio' de (x, y).
    'excluir' é uma tupla de donos a ignorar. O pescoço (1º bloco) de toda cobra é ignorado,
    porque a colisão com a cabeça é tratada à parte."""
    r2 = raio * raio
    for bx, by, dono, i in _vizinhos(x, y, raio):
        if i < PASSOS_BLOCO:
            continue
        if dono in excluir:
            continue
        if dono is not DONO_JOGADOR and not dono.em_campo:   # bot morto no mesmo passo não conta mais
            continue
        if (x - bx) ** 2 + (y - by) ** 2 < r2:
            return True
    return False


def distancia_corpo_min(x, y, cap):
    """Distância ao corpo mais próximo, limitada a 'cap' (usada só para escolher o melhor ponto de nascimento)."""
    best = cap * cap
    for bx, by, _, _ in _vizinhos(x, y, cap):
        d = (x - bx) ** 2 + (y - by) ** 2
        if d < best:
            best = d
    return math.sqrt(best)


def dentro_do_mapa(px, py):
    m = TAMANHO_BLOCO * 2
    return m <= px < E.MUNDO_LARGURA - m and m <= py < E.MUNDO_ALTURA - m


def dentro_zona(px, py):
    """True se o ponto está na zona segura (ou se não há zona nesta partida)."""
    z = MUNDO.zona
    if z is None:
        return True
    return z[0] <= px <= z[2] and z[1] <= py <= z[3]


def dentro_zona_cabeca(cx, cy):
    """Igual a dentro_zona, mas para o CENTRO da cabeça e com a margem do contorno desenhado."""
    z = MUNDO.zona
    if z is None:
        return True
    m = MARGEM_CONTORNO_ZONA
    return z[0] + m <= cx <= z[2] - m and z[1] + m <= cy <= z[3] - m


def zona_centro_se_perto_da_borda(x, y):
    """Se a cobra está fora da zona ou a menos de 6 blocos da borda, devolve o centro da zona (para voltar)."""
    z = MUNDO.zona
    if z is None:
        return None
    m = 6 * TAMANHO_BLOCO
    if x - z[0] < m or z[2] - x < m or y - z[1] < m or z[3] - y < m:
        return ((z[0] + z[2]) / 2, (z[1] + z[3]) / 2)
    return None


def _dentro_previa(px, py, margem=0):
    """True se o ponto está dentro da zona que vai existir depois do próximo encolhimento (com margem).
    Sem aviso ativo, qualquer ponto conta como dentro."""
    p = MUNDO.zona_previa
    if p is None:
        return True
    return p[0] + margem <= px <= p[2] - margem and p[1] + margem <= py <= p[3] - margem


def gerar_posicao_comida():
    """Ponto aleatório alinhado à grade. Com zona ativa, a comida nasce só dentro da zona segura."""
    T = TAMANHO_BLOCO
    x0, y0, x1, y1 = T, T, E.MUNDO_LARGURA - T, E.MUNDO_ALTURA - T
    z = MUNDO.zona
    if z is not None:
        zx0 = max(T, (int(z[0]) // T) * T + T)
        zy0 = max(T, (int(z[1]) // T) * T + T)
        zx1 = min(E.MUNDO_LARGURA - T, (int(z[2]) // T) * T - T)
        zy1 = min(E.MUNDO_ALTURA - T, (int(z[3]) // T) * T - T)
        if zx1 > zx0 and zy1 > zy0:
            x0, y0, x1, y1 = zx0, zy0, zx1, zy1
    return (random.randrange(x0, x1, T), random.randrange(y0, y1, T))


def adicionar_comida(comidas):
    meia = TAMANHO_BLOCO // 2
    # Primeiro tenta um ponto livre de corpos: comida nova não nasce escondida embaixo de uma cobra.
    for _ in range(40):
        pos = gerar_posicao_comida()
        if pos in comidas:
            continue
        if corpo_perto(pos[0] + meia, pos[1] + meia, TAMANHO_BLOCO * 0.9):
            continue
        comidas[pos] = random.choice(CORES_COMIDA)
        return pos
    for _ in range(50):
        pos = gerar_posicao_comida()
        if pos not in comidas:
            comidas[pos] = random.choice(CORES_COMIDA)
            return pos
    return None


def criar_comidas():
    comidas = {}
    for _ in range(QUANTIDADE_COMIDAS):
        adicionar_comida(comidas)
    return comidas


def comer_comidas(x, y, comidas, raio=RAIO_COLETA):
    """Come as comidas a menos de 'raio' de (x, y). Só olha as células da área afetada."""
    comeu = 0
    cg = TAMANHO_BLOCO
    lim = raio * raio
    for gx in range(int(x - raio) // cg, int(x + raio) // cg + 1):
        kx = gx * cg
        for gy in range(int(y - raio) // cg, int(y + raio) // cg + 1):
            k = (kx, gy * cg)
            if k in comidas:
                dx, dy = x - k[0], y - k[1]
                if dx * dx + dy * dy < lim:
                    del comidas[k]
                    comeu += 1
    for _ in range(comeu):
        if len(comidas) < MUNDO.max_comidas:   # com a zona menor, o mapa vai tendo menos comida
            adicionar_comida(comidas)
    return comeu


def soltar_comida(historico, comidas):
    """Quando a cobra morre, enfileira uma comida por bloco do corpo. Elas entram no mundo aos poucos."""
    if not historico:
        return 0
    cg = TAMANHO_BLOCO
    criadas = 0
    for i in range(0, len(historico), PASSOS_BLOCO):
        bx, by = historico[i]
        fx = max(cg, min(E.MUNDO_LARGURA - cg * 2, (int(bx) // cg) * cg))
        fy = max(cg, min(E.MUNDO_ALTURA - cg * 2, (int(by) // cg) * cg))
        MUNDO.fila_comida.append((fx, fy))
        criadas += 1
    return criadas


# ============================================================
# NASCIMENTO E DIREÇÃO INICIAL
# ============================================================
def _cabeca_perto(x, y, raio):
    """True se alguma cabeça de cobra em campo está a menos de 'raio'. corpo_perto ignora as cabeças
    (elas são tratadas nas colisões de cabeça), então o nascimento precisa checar à parte."""
    r2 = raio * raio
    for ia in MUNDO.ias:
        if ia.em_campo and ia.historico:
            hx, hy = ia.historico[0]
            if (hx - x) ** 2 + (hy - y) ** 2 < r2:
                return True
    if MUNDO.hist_player and MUNDO.ppos is not None:
        hx, hy = MUNDO.hist_player[0]
        if (hx - x) ** 2 + (hy - y) ** 2 < r2:
            return True
    return False


def achar_ponto_spawn(raio_livre, dist_min_jogador=0):
    """Procura um nascimento sem cobras por perto. Se o mapa estiver lotado, usa o ponto menos perigoso."""
    ppos = MUNDO.ppos
    m = TAMANHO_BLOCO * 6
    melhor, melhor_score = None, -1.0
    for tentativa in range(300):
        x = random.randrange(m, E.MUNDO_LARGURA - m, TAMANHO_BLOCO)
        y = random.randrange(m, E.MUNDO_ALTURA - m, TAMANHO_BLOCO)
        if tentativa < 250 and not dentro_zona_cabeca(x + TAMANHO_BLOCO // 2, y + TAMANHO_BLOCO // 2):   # nada de nascer fora da zona segura
            continue
        if ppos is not None and dist_min_jogador and tentativa < 200:
            if (x - ppos[0]) ** 2 + (y - ppos[1]) ** 2 < dist_min_jogador ** 2:
                continue
        raio = raio_livre if tentativa < 200 else raio_livre * 0.5
        if not corpo_perto(x, y, raio) and not _cabeca_perto(x, y, raio):
            return x, y
        score = distancia_corpo_min(x, y, raio_livre)
        if score > melhor_score:
            melhor_score, melhor = score, (x, y)
    return melhor if melhor is not None else (E.MUNDO_LARGURA // 2, E.MUNDO_ALTURA // 2)


def escolher_direcao_livre(x, y):
    """Direção com espaço livre à frente (sem parede nem cobra)."""
    dirs = list(DIRECOES)
    random.shuffle(dirs)
    T = TAMANHO_BLOCO
    for dx, dy in dirs:
        ok = True
        for k in (3, 6, 9):
            px, py = x + dx * T * k, y + dy * T * k
            if not dentro_do_mapa(px, py) or corpo_perto(px, py, T * 3):
                ok = False
                break
        if ok:
            return dx, dy
    return random.choice(DIRECOES)


def ponto_perigoso_ia(px, py, bot_atual, raio=None):
    """Sonda de perigo para o planejamento dos bots (usa o índice espacial, então é barata)."""
    raio = raio or TAMANHO_BLOCO * 1.15
    if not dentro_do_mapa(px, py):
        return True
    excluir = (bot_atual,) if MUNDO.player_letal else (bot_atual, DONO_JOGADOR)
    return corpo_perto(px, py, raio, excluir)


def bot_no_ponto(x, y, raio=RAIO_CORPO):
    """Qual bot tem corpo neste ponto (None se nenhum). Só é chamada em colisões, então é barata."""
    r2 = raio * raio
    for ia in MUNDO.ias:
        if not ia.em_campo:
            continue
        for bx, by in ia.historico[::2]:
            if (bx - x) ** 2 + (by - y) ** 2 < r2:
                return ia
    return None


def matar_bot(ia):
    raio = TAMANHO_BLOCO // 2
    soltar_comida(ia.historico, MUNDO.comidas)
    for i in range(0, len(ia.historico), PASSOS_BLOCO * 2):
        bx, by = ia.historico[i]
        particulas_global.adicionar_explosao(bx + raio, by + raio, ia.cor, quantidade=2)
    ia.vidas -= 1
    ia.historico = []
    ia.usando_turbo = False
    ia.em_campo = False
    if ia.vidas > 0:
        ia.espera = ESPERA_RENASCER_BOT
    else:
        ia.ativo = False


# ============================================================================
# BLOCO 11: BOTS (inteligencia dos bots)
# (era o arquivo cobrinha/bots.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""A inteligência dos bots (classe CobrinhaIA): como decidem para onde ir, fugir, caçar e usar o turbo."""


# ============================================================
# BOTS
# ============================================================
class CobrinhaIA:
    """Bots. Se o jogador está no teclado, o bot anda como o teclado: 4 direções, curva só em
    intervalos de um bloco, nunca dá meia-volta. Se o jogador está no mouse, o bot curva
    suavemente com o mesmo limite de giro do jogador."""
    __slots__ = ("nome", "x", "y", "dir_x", "dir_y", "desejo_x", "desejo_y", "cor", "cor_escura",
                 "historico", "tamanho", "vidas", "ativo", "em_campo", "espera", "cooldown_turbo",
                 "turbo_restante", "dreno", "usando_turbo", "acessorio", "tick_pensamento", "dist_giro",
                 "atencao", "tempo_estado", "idx", "agressao")

    def __init__(self, idx, nome):
        self.idx = idx
        self.agressao = PERSONALIDADES[(idx - 1) % len(PERSONALIDADES)] if MUNDO.usar_personalidade else 0.6
        self.nome = nome
        self.vidas = VIDAS_BOTS
        self.ativo = True
        self.em_campo = False
        self.espera = 0
        self.historico = []
        self.acessorio = PERFIS_BOTS[(idx - 1) % len(PERFIS_BOTS)][1]   # acessório fixo deste bot
        self.cooldown_turbo = random.randint(60, 240)
        self.turbo_restante = 0
        self.dreno = 0
        self.usando_turbo = False
        self.tick_pensamento = random.randint(0, 4)
        self.tamanho = 5
        self.dist_giro = 0
        self.atencao = True                       # alterna entre atento e distraído, ~50-50
        self.tempo_estado = random.randint(120, 300)
        self.x, self.y = 0.0, 0.0
        self.dir_x, self.dir_y = 1.0, 0.0
        self.desejo_x, self.desejo_y = 1.0, 0.0
        self.cor = (255, 255, 255)
        self.cor_escura = (205, 205, 205)
        self.ressurgir()

    def ressurgir(self):
        x, y = achar_ponto_spawn(RAIO_LIVRE_BOT, DIST_MIN_BOT_DO_JOGADOR)
        self.x, self.y = float(x), float(y)
        dx, dy = escolher_direcao_livre(x, y)
        self.dir_x, self.dir_y = float(dx), float(dy)
        self.desejo_x, self.desejo_y = self.dir_x, self.dir_y
        self.cor = PERFIS_BOTS[(self.idx - 1) % len(PERFIS_BOTS)][0]   # cor fixa deste bot
        self.cor_escura = escurecer(self.cor)
        self.historico = [(self.x, self.y)]
        self.tamanho = random.randint(5, 12)
        self.usando_turbo = False
        self.turbo_restante = 0
        self.em_campo = True
        self.espera = 0
        self.dist_giro = 0

    def atualizar(self):
        if not self.em_campo:
            self.espera -= 1
            if self.espera <= 0:
                self.ressurgir()
            return

        if self.cooldown_turbo > 0:
            self.cooldown_turbo -= 1
        self.tick_pensamento += 1
        self.tempo_estado -= 1
        if self.tempo_estado <= 0:
            self.atencao = not self.atencao
            self.tempo_estado = random.randint(120, 300)

        self.usando_turbo = self.turbo_restante > 0 and self.tamanho > 5
        if self.turbo_restante > 0:
            self.turbo_restante -= 1
        if self.usando_turbo:
            self.dreno += 1
            if self.dreno >= 30:
                self.dreno = 0
                self.tamanho = max(5, self.tamanho - 1)

        vel = VELOCIDADE_TURBO if self.usando_turbo else VELOCIDADE_NORMAL

        # Sempre o mesmo jeito de andar: decide o rumo desejado de tempos em tempos
        # e a cobra gira até ele com um limite de giro por quadro (curva suave, sem virada brusca).
        # Bots longe do jogador decidem com menos frequência: a conta de desvio é o que mais pesa no processador.
        cadencia = CADENCIA_BOT
        if MUNDO.ppos is not None and \
                (MUNDO.ppos[0] - self.x) ** 2 + (MUNDO.ppos[1] - self.y) ** 2 > 1400 ** 2:
            cadencia = CADENCIA_BOT * 3
        if self.tick_pensamento % cadencia == 0:
            self.pensar()
        self._curvar_para_desejo(TAXA_CURVA_BOT)

        self.x += self.dir_x * vel
        self.y += self.dir_y * vel
        self.dist_giro += vel

        if self.usando_turbo and len(self.historico) > 1:
            tx, ty = self.historico[-1]
            particulas_global.adicionar_rastro_turbo(tx + TAMANHO_BLOCO // 2, ty + TAMANHO_BLOCO // 2,
                                                     self.dir_x, self.dir_y)

        self.historico.insert(0, (self.x, self.y))
        limite = self.tamanho * PASSOS_BLOCO
        while len(self.historico) > limite:
            self.historico.pop()

        for _ in range(comer_comidas(self.x, self.y, MUNDO.comidas)):
            self.tamanho += 1

    def _curvar_para_desejo(self, taxa):
        atual = math.atan2(self.dir_y, self.dir_x)
        alvo = math.atan2(self.desejo_y, self.desejo_x)
        dif = (alvo - atual + math.pi) % math.tau - math.pi
        dif = max(-taxa, min(taxa, dif))
        novo = atual + dif
        self.dir_x, self.dir_y = math.cos(novo), math.sin(novo)

    def _cabecas_maiores(self):
        """Cabeças de cobras bem maiores que esta, perto o bastante para serem ameaça: (x, y, distância)."""
        T = TAMANHO_BLOCO
        lim = 12 * T
        out = []
        for outra in MUNDO.ias:
            if outra is self or not outra.em_campo or outra.tamanho < self.tamanho + 2:
                continue
            d = math.hypot(outra.x - self.x, outra.y - self.y)
            if d < lim:
                out.append((outra.x, outra.y, d))
        if MUNDO.hist_player and MUNDO.player_letal and MUNDO.player_tamanho >= self.tamanho + 2:
            hx, hy = MUNDO.hist_player[0]
            d = math.hypot(hx - self.x, hy - self.y)
            if d < lim:
                out.append((hx, hy, d))
        return out

    def _ameaca(self, dx, dy, ameacas):
        """Penaliza andar em direção a uma cabeça maior que está perto."""
        T = TAMANHO_BLOCO
        pen = 0.0
        for hx, hy, d in ameacas:
            if d > 8 * T:
                continue
            d = d or 1.0
            prod = dx * (hx - self.x) / d + dy * (hy - self.y) / d
            if prod > 0.2:
                pen += 2500 * prod * (1 - d / (8 * T))
        return pen

    def _risco_direcao(self, dx, dy):
        T = TAMANHO_BLOCO
        risco = 0.0
        seguro = True
        # Olha 4 pontos à frente (2, 4, 7 e 11 blocos), para não entrar em corpo nem em parede
        for distancia, peso in ((2, 1.5), (4, 1.5), (7, 2.0), (11, 2.5)):
            px = self.x + dx * T * distancia
            py = self.y + dy * T * distancia
            if not dentro_do_mapa(px, py):
                return risco + 10000 * peso, False
            if not dentro_zona(px, py):      # fora da zona segura o bot perde tamanho: evita
                seguro = False
                risco += 4200 * peso
                continue
            if ponto_perigoso_ia(px, py, self):
                seguro = False
                risco += 4200 * peso
            elif MUNDO.nivel["previa"] and not _dentro_previa(px, py, 2 * T):
                # a zona vai encolher para lá: já começa a se afastar (só os níveis mais atentos percebem)
                risco += 1500 * peso
        # Espaço livre à frente: conta 5 raios e prefere a direção com mais caminho aberto (sai de becos e cantos)
        peso_espaco = MUNDO.nivel["espaco"]
        if not seguro or peso_espaco:
            livres = 0
            for ang in (-0.8, -0.4, 0.0, 0.4, 0.8):
                ca, sa = math.cos(ang), math.sin(ang)
                ex = dx * ca - dy * sa
                ey = dx * sa + dy * ca
                px = self.x + ex * T * 5
                py = self.y + ey * T * 5
                if dentro_do_mapa(px, py) and not ponto_perigoso_ia(px, py, self):
                    livres += 1
            if not seguro:
                # Frente bloqueada: prefere a direção que ainda tem espaço livre (evita entrar em armadilha)
                risco += (5 - livres) * 500
            else:
                risco += (5 - livres) * peso_espaco
        return risco, seguro

    def _jogador_perto(self):
        """True se o jogador está perto o bastante para o bot não dar dash (evita surpresa de velocidade)."""
        if MUNDO.ppos is None:
            return False
        jx, jy = MUNDO.ppos
        return (jx - self.x) ** 2 + (jy - self.y) ** 2 < RAIO_SEM_TURBO_PERTO_JOGADOR ** 2

    def _escolher_alvo(self, ameacas):
        """Devolve (x, y) para onde o bot quer ir. Foge se há cabeça maior perto, senão caça ou come."""
        T = TAMANHO_BLOCO
        # Cautelosos fogem de mais longe (1,4x); os caçadores só fogem de perto.
        limite_fuga = 6 * T * (1.4 if self.agressao < 0.5 else 1.0)
        perto = [a for a in ameacas if a[2] < limite_fuga]
        if perto:
            hx, hy, d = min(perto, key=lambda a: a[2])
            # Escape com turbo quando a ameaça está muito colada
            if d < 3 * T and self.tamanho > 10 and self.cooldown_turbo <= 0 and self.turbo_restante <= 0 \
                    and random.random() < 0.5 and not self._jogador_perto():
                self.turbo_restante = random.randint(10, 20)
                self.cooldown_turbo = random.randint(150, 300)
            return (2 * self.x - hx, 2 * self.y - hy)   # aponta para o lado oposto da ameaça

        nv = MUNDO.nivel
        pode_cacar = nv["caca"] is not None and self.tamanho >= nv["caca"] and (self.agressao >= 0.6 or nv["cacar_todos"])
        if pode_cacar:   # cautelosos não caçam (exceto nos níveis bom e hack): só comem
            alvos = []
            if MUNDO.hist_player and MUNDO.player_letal and self.tamanho >= 15 \
                    and self.tamanho > MUNDO.player_tamanho \
                    and MUNDO.player_tamanho >= TAMANHO_PROTEGIDO_JOGADOR:
                hx, hy = MUNDO.hist_player[0]
                d2 = (self.x - hx) ** 2 + (self.y - hy) ** 2
                if d2 < 560 ** 2:
                    alvos.append((d2, hx, hy, MUNDO.player_dir[0], MUNDO.player_dir[1]))
            for outra in MUNDO.ias:
                if outra is self or not outra.em_campo or outra.tamanho >= self.tamanho - 3:
                    continue
                d2 = (self.x - outra.x) ** 2 + (self.y - outra.y) ** 2
                if d2 < 520 ** 2:
                    alvos.append((d2, outra.x, outra.y, outra.dir_x, outra.dir_y))
            if alvos:
                d2, tx, ty, tdx, tdy = min(alvos, key=lambda a: a[0])
                # Mira à frente da presa para tentar fechar o caminho dela.
                antecipacao = min(9, max(3, int(math.sqrt(d2) / (T * 2.5))))
                tx += tdx * T * antecipacao
                ty += tdy * T * antecipacao
                if self.tamanho >= 18 and random.random() < 0.45:
                    tx += -tdy * T * 3
                    ty += tdx * T * 3
                if d2 < 260 ** 2 and self.cooldown_turbo <= 0 and self.tamanho > 10 and self.turbo_restante <= 0 \
                        and not self._jogador_perto():
                    self.turbo_restante = random.randint(12, 28)
                    self.cooldown_turbo = int(random.randint(220, 400) * nv["turbo"])
                return tx, ty

        # Comida: entre 40 amostras, vai na mais próxima que não esteja colada num corpo ou cabeça maior
        cache = MUNDO.cache_comidas
        if cache and random.random() < 0.85:
            amostra = random.sample(cache, min(40, len(cache)))
            amostra.sort(key=lambda c: (self.x - c[0]) ** 2 + (self.y - c[1]) ** 2)
            for c in amostra[:10]:
                if not ponto_perigoso_ia(c[0] + T / 2, c[1] + T / 2, self):
                    return c[0] + T / 2, c[1] + T / 2
            return amostra[0][0] + T / 2, amostra[0][1] + T / 2
        return None

    def _cortar_jogador(self, dx, dy, pontos_jogador):
        """Penaliza seguir numa direção que cruza o caminho à frente da cabeça do jogador."""
        T = TAMANHO_BLOCO
        pen = 0.0
        for px, py in pontos_jogador:
            for distancia in (3, 6):
                qx = self.x + dx * T * distancia
                qy = self.y + dy * T * distancia
                if (qx - px) ** 2 + (qy - py) ** 2 < (2.5 * T) ** 2:
                    pen += 1200
        return pen

    def pensar(self):
        atento = self.atencao
        # Distraído: não percebe ameaça e, às vezes, não vai atrás de comida
        nv = MUNDO.nivel
        ameacas = self._cabecas_maiores() if (atento and random.random() < nv["percebe"]) else []
        alvo = self._escolher_alvo(ameacas)
        if not atento and random.random() < 0.5:
            alvo = None
        # Zona: o bot sabe que não pode ficar fora dela. Perto da borda ou já fora, ele só pensa em voltar ao centro.
        centro_zona = zona_centro_se_perto_da_borda(self.x, self.y)
        if centro_zona is not None:
            alvo = centro_zona
        elif nv["previa"] and MUNDO.zona_previa is not None and not _dentro_previa(self.x, self.y, 4 * TAMANHO_BLOCO):
            # Aviso de encolhimento ativo e o bot está fora da área que vai sobrar: vai para o centro dela
            p = MUNDO.zona_previa
            alvo = ((p[0] + p[2]) / 2, (p[1] + p[3]) / 2)
        ax = ay = None
        if alvo is not None:
            vx, vy = alvo[0] - self.x, alvo[1] - self.y
            n = math.hypot(vx, vy) or 1.0
            ax, ay = vx / n, vy / n

        # Pontos à frente da cabeça do jogador (se ele estiver perto): não cruzar o caminho dele.
        pontos_jogador = []
        if MUNDO.ppos is not None and MUNDO.player_letal:
            T = TAMANHO_BLOCO
            jx, jy = MUNDO.ppos
            pdx, pdy = MUNDO.player_dir
            if (jx - self.x) ** 2 + (jy - self.y) ** 2 < RAIO_SEM_TURBO_PERTO_JOGADOR ** 2:
                for k in (2, 4):
                    pontos_jogador.append((jx + pdx * T * k, jy + pdy * T * k))

        cands = []
        for dx, dy in DIRECOES_8:
            if dx * self.dir_x + dy * self.dir_y < -0.5:     # nada de meia-volta
                continue
            risco, seguro = self._risco_direcao(dx, dy)
            risco += self._ameaca(dx, dy, ameacas)
            if pontos_jogador:
                risco += self._cortar_jogador(dx, dy, pontos_jogador)
            if ax is not None:
                risco -= 60 * (dx * ax + dy * ay)              # prefere ir na direção do alvo
            risco -= 35 * (dx * self.desejo_x + dy * self.desejo_y)  # prefere manter o rumo já decidido
            cands.append((risco, dx, dy, seguro))
        if not cands:
            return
        if random.random() < nv["erro"]:
            # Jogada ruim de propósito: escolhe uma direção qualquer (até as perigosas), como um jogador distraído
            _, ndx, ndy, _ = random.choice(cands)
            self.desejo_x, self.desejo_y = float(ndx), float(ndy)
            return
        seguros = [c for c in cands if c[3]]
        pool = sorted(seguros or cands, key=lambda c: c[0])
        melhor = pool[0]
        # Opção mais parecida com o rumo que o bot já tem (é para onde ele está virando agora).
        atual = max(cands, key=lambda c: c[1] * self.desejo_x + c[2] * self.desejo_y)
        # Trocas de rumo nunca são de mais de 90 graus em relação ao rumo atual: isso evita o "tremelique"
        # de ir e voltar de um lado para o outro.
        perto_do_rumo = [c for c in pool if c[1] * self.desejo_x + c[2] * self.desejo_y > 0]
        if atento:
            if random.random() < 0.12:
                quase_reto = [c for c in pool if c[1] * self.desejo_x + c[2] * self.desejo_y > 0.7]
                escolha = random.choice(quase_reto[:3] or [melhor])      # erro ocasional, mesmo atento
            elif atual[3] and atual[0] - melhor[0] < MARGEM_TROCA_BOT:
                return                                      # o rumo atual serve: não muda à toa
            else:
                escolha = melhor
        else:
            # Distraído: na maioria das vezes segue reto; às vezes troca sem muito critério.
            if atual[3] and random.random() < 0.8:
                return
            escolha = random.choice(perto_do_rumo[:2] or [melhor])
        _, ndx, ndy, _ = escolha
        self.desejo_x, self.desejo_y = float(ndx), float(ndy)

    def desenhar(self, camera_x, camera_y):
        if self.ativo and self.em_campo:
            desenhar_cobra_estilizada(E.tela, self.historico, self.cor, self.cor_escura, camera_x, camera_y,
                                      self.dir_x, self.dir_y, self.usando_turbo, self.acessorio)


# ============================================================================
# BLOCO 12: MISSOES DIARIAS
# (era o arquivo cobrinha/missoes.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Missões diárias do modo especial."""


def missoes_hoje():
    """As 3 missões do dia. Sorteadas com a data como semente: o mesmo dia tem sempre as mesmas missões."""
    hoje = datetime.date.today().isoformat()
    m = cfg["missoes"]
    if m.get("data") != hoje or not m.get("alvos"):
        rnd = random.Random(hoje)
        alvos = []
        for i in rnd.sample(range(len(MISSOES_TIPOS)), 3):
            tipo, _, valores = MISSOES_TIPOS[i]
            alvos.append([tipo, rnd.choice(valores)])
        m = {"data": hoje, "alvos": alvos, "progresso": {}, "feitas": []}
        cfg["missoes"] = m
    return m


def texto_missao(alvo):
    tipo, n = alvo
    modelo = next(t[1] for t in MISSOES_TIPOS if t[0] == tipo)
    return modelo.format(n=n)


def progredir_missoes(stats, vitoria):
    m = missoes_hoje()
    for idx, (tipo, n) in enumerate(m["alvos"]):
        if idx in m["feitas"]:
            continue
        chave = str(idx)
        p = float(m["progresso"].get(chave, 0))
        if tipo == "comer":
            p += stats["comidas"]
        elif tipo == "eliminar":
            p += stats["elim"]
        elif tipo == "sobreviver":
            p += stats["frames_vivo"] / 60.0
        elif tipo == "crescer":
            p = max(p, stats["tam_max"])
        elif tipo == "vencer":
            p += 1 if vitoria else 0
        m["progresso"][chave] = round(p, 1)
        meta = n * 60 if tipo == "sobreviver" else n
        if p >= meta:
            m["feitas"].append(idx)
            cfg["missoes_feitas"] += 1


# ============================================================================
# BLOCO 13: MENUS E TELAS (principal, personalizar, video, eventos...)
# (era o arquivo cobrinha/menus.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Todos os menus e telas de interface: principal, personalizar, vídeo, eventos, missões e legenda."""


# ============================================================
# MENUS (genérico: teclado + mouse)
# ============================================================
def rodar_menu(titulo, itens, rodape=None, esc_valor=None, fundo=None, largura=620, subtitulo=None):
    """
    itens: lista de dicts {"txt": função->texto, "tipo": "acao" | "sel", "fn": função(direção)}.
    Se fn devolver algo diferente de None, o menu fecha e devolve esse valor.
    """
    selecao = 0
    clk = pygame.time.Clock()
    n = len(itens)
    while True:
        linha_h = 46 if E.H >= 640 else 38
        topo = 92 if subtitulo is None else 112
        alt_card = topo + n * linha_h + (44 if rodape else 20)
        larg = min(largura, E.W - 30)
        x0 = E.W // 2 - larg // 2
        y0 = max(8, E.H // 2 - alt_card // 2)
        rects = [pygame.Rect(x0 + 22, y0 + topo + i * linha_h, larg - 44, linha_h - 6) for i in range(n)]

        if fundo is not None and fundo.get_size() == (E.W, E.H):
            E.tela.blit(fundo, (0, 0))
            E.tela.blit(painel_alpha(E.W, E.H, (0, 0, 0, 150)), (0, 0))
        else:
            desenhar_fundo_menu()
        E.tela.blit(painel_alpha(larg, alt_card, CINZA_TRANSLUCIDO, (0, 255, 136, 110), 16), (x0, y0))
        escrever(titulo, F[35], VERDE_NEON, E.W // 2, y0 + 40)
        if subtitulo:
            escrever(subtitulo, F[16], CINZA_TEXTO, E.W // 2, y0 + 82)

        for i, it in enumerate(itens):
            r = rects[i]
            sel = (i == selecao)
            if sel:
                E.tela.blit(painel_alpha(r.width, r.height, (0, 255, 136, 40), (0, 255, 136, 120), 8), r.topleft)
                pygame.draw.polygon(E.tela, AMARELO_NEON, [(r.x + 10, r.centery - 7), (r.x + 10, r.centery + 7),
                                                         (r.x + 21, r.centery)])
            escrever(it["txt"](), F[20], AMARELO_NEON if sel else BRANCO, r.x + 36, r.centery, "e")

        if rodape:
            msg, cor = rodape()
            escrever(msg, F[14], cor, E.W // 2, y0 + alt_card - 24)

        pygame.display.flip()
        clk.tick(60)

        for ev in pygame.event.get():
            if tratar_global(ev):
                continue
            if ev.type == pygame.KEYDOWN:
                it = itens[selecao]
                if ev.key in (pygame.K_UP, pygame.K_w):
                    selecao = (selecao - 1) % n
                elif ev.key in (pygame.K_DOWN, pygame.K_s):
                    selecao = (selecao + 1) % n
                elif ev.key in (pygame.K_LEFT, pygame.K_a) and it["tipo"] == "sel":
                    r = it["fn"](-1)
                    if r is not None:
                        return r
                elif ev.key in (pygame.K_RIGHT, pygame.K_d) and it["tipo"] == "sel":
                    r = it["fn"](1)
                    if r is not None:
                        return r
                elif ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    r = it["fn"](1 if it["tipo"] == "sel" else 0)
                    if r is not None:
                        return r
                elif ev.key == pygame.K_ESCAPE and esc_valor is not None:
                    return esc_valor
            elif ev.type == pygame.MOUSEMOTION:
                for i, r in enumerate(rects):
                    if r.collidepoint(ev.pos):
                        selecao = i
            elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                for i, r in enumerate(rects):
                    if r.collidepoint(ev.pos):
                        selecao = i
                        it = itens[i]
                        if it["tipo"] == "sel":
                            d = -1 if ev.pos[0] < r.centerx else 1
                        else:
                            d = 0
                        res = it["fn"](d)
                        if res is not None:
                            return res
                        break
        rep = repeticao_controle()
        if rep is not None:
            postar_tecla(rep)


def menu_customizacao():
    cor = list(cfg["cor"])
    acess = cfg["acessorio"]
    sr = SliderRGB(0, 0, 300, 16, 0, 255, cor[0], (255, 80, 80))
    sg = SliderRGB(0, 0, 300, 16, 0, 255, cor[1], (80, 255, 80))
    sb = SliderRGB(0, 0, 300, 16, 0, 255, cor[2], (80, 80, 255))
    presets = [("Verde Claro", (0, 255, 136)), ("Verde Escuro", (10, 120, 50)),
               ("Verde Neon", (50, 255, 20)), ("Azul Cyber", (0, 168, 255)),
               ("Rosa Neon", (255, 0, 128)), ("Amarelo Ouro", (255, 211, 42)),
               ("Roxo Obscuro", (140, 20, 250)), ("Vermelho Fogo", (255, 50, 50))]
    clk = pygame.time.Clock()
    raio = TAMANHO_BLOCO // 2
    aviso = {"txt": None, "cor": CINZA_TEXTO}
    n_acess = len(ACESSORIOS_LISTA)

    def salvar_e_sair():
        cfg["cor"] = [sr.val, sg.val, sb.val]
        cfg["acessorio"] = acess
        salvar_config()

    def status(i):
        if i == 0:
            return "Grátis"
        if i in cfg["desbloqueados"]:
            return "Desbloqueado"
        return f"Custa {CUSTO_ACESSORIO[i]} troféu(s)"

    def equipar_ou_comprar():
        nonlocal acess
        if acess in cfg["desbloqueados"]:
            cfg["acessorio"] = acess
            salvar_config()
            aviso["txt"], aviso["cor"] = "Equipado!", VERDE_NEON
            return
        custo = CUSTO_ACESSORIO[acess]
        if cfg["trofeus"] >= custo:
            cfg["desbloqueados"] = sorted(set(cfg["desbloqueados"]) | {acess})
            recalcular_trofeus(cfg)
            cfg["acessorio"] = acess
            salvar_config()
            aviso["txt"], aviso["cor"] = "Desbloqueado e equipado!", VERDE_NEON
        else:
            aviso["txt"] = f"Faltam {custo - cfg['trofeus']} troféu(s)"
            aviso["cor"] = VERMELHO_BARREIRA

    def trocar(d):
        nonlocal acess
        acess = (acess + d) % n_acess
        aviso["txt"] = None

    # Navegação sem mouse (teclado ou controle): cima/baixo escolhe a linha, esquerda/direita muda o valor, ENTER confirma.
    # Linhas: 0 cores prontas, 1 vermelho, 2 verde, 3 azul, 4 acessório, 5 equipar/comprar, 6 salvar e voltar.
    foco = 4                      # começa no acessório: ←→ e ENTER funcionam como sempre
    usando_teclado = False        # a moldura do foco só aparece depois do primeiro uso do teclado/controle
    preset_i = -1
    sliders = (sr, sg, sb)

    while True:
        cx, cy = E.W // 2, E.H // 2
        for k, s in enumerate((sr, sg, sb)):
            s.rect.x, s.rect.y = cx - 150, cy - 60 + k * 50
        btn_pres = []
        for i, (nome, c) in enumerate(presets):
            btn_pres.append((pygame.Rect(cx - 270 + (i % 4) * 140, cy + 90 + (i // 4) * 35, 130, 28), c, nome))
        btn_ant = pygame.Rect(cx - 200, cy + 160, 36, 28)
        btn_prox = pygame.Rect(cx + 164, cy + 160, 36, 28)
        btn_acao = pygame.Rect(cx - 210, cy + 224, 200, 26)
        btn_salvar = pygame.Rect(cx + 10, cy + 224, 200, 26)

        desenhar_fundo_menu()
        E.tela.blit(painel_alpha(640, 490, CINZA_TRANSLUCIDO, (0, 255, 136, 110), 16), (cx - 320, cy - 235))
        escrever("CUSTOMIZAR COBRA", F[35], AMARELO_NEON, cx, cy - 205)
        escrever(f"Troféus: {cfg['trofeus']}", F[16], AMARELO_NEON, cx, cy - 182)

        cor_atual = (sr.val, sg.val, sb.val)
        prev = [(cx + 40 - raio - i * 9, cy - 140 - raio) for i in range(11)]
        desenhar_cobra_estilizada(E.tela, prev, cor_atual, escurecer(cor_atual), 0, 0, 1, 0, False, acess, cortar=False)

        for s in (sr, sg, sb):
            s.desenhar(E.tela)
        for lab, s in (("R", sr), ("G", sg), ("B", sb)):
            escrever(f"{lab}: {s.val}", F[14], BRANCO, s.rect.x - 14, s.rect.centery, "d")

        for r_p, c_p, n_p in btn_pres:
            pygame.draw.rect(E.tela, c_p, r_p, border_radius=6)
            escrever(n_p, F[13], PRETO if sum(c_p) > 350 else BRANCO, r_p.centerx, r_p.centery)

        for b, simb in ((btn_ant, "<"), (btn_prox, ">")):
            pygame.draw.rect(E.tela, (35, 45, 65), b, border_radius=6)
            escrever(simb, F[20], AMARELO_NEON, b.centerx, b.centery)
        escrever(ACESSORIOS_LISTA[acess], F[18], AZUL_NEON, cx, cy + 186)
        if aviso["txt"]:
            escrever(aviso["txt"], F[14], aviso["cor"], cx, cy + 206)
        else:
            escrever(status(acess), F[14], CINZA_TEXTO, cx, cy + 206)

        if acess in cfg["desbloqueados"]:
            rotulo_acao = "EQUIPADO" if cfg["acessorio"] == acess else "EQUIPAR"
            cor_acao = VERDE_NEON
        else:
            rotulo_acao = f"COMPRAR ({CUSTO_ACESSORIO[acess]})"
            cor_acao = AMARELO_NEON
        pygame.draw.rect(E.tela, cor_acao, btn_acao, border_radius=8)
        escrever(rotulo_acao, F[16], PRETO, btn_acao.centerx, btn_acao.centery)
        pygame.draw.rect(E.tela, (120, 180, 255), btn_salvar, border_radius=8)
        escrever("SALVAR E VOLTAR", F[16], PRETO, btn_salvar.centerx, btn_salvar.centery)
        if usando_teclado:
            if foco == 0:
                moldura = pygame.Rect(cx - 278, cy + 84, 556, 76)
            elif foco in (1, 2, 3):
                sl = sliders[foco - 1]
                moldura = pygame.Rect(sl.rect.x - 74, sl.rect.y - 10, sl.rect.width + 88, sl.rect.height + 20)
            elif foco == 4:
                moldura = pygame.Rect(cx - 206, cy + 156, 412, 36)
            elif foco == 5:
                moldura = btn_acao.inflate(8, 8)
            else:
                moldura = btn_salvar.inflate(8, 8)
            pygame.draw.rect(E.tela, AMARELO_NEON, moldura, width=3, border_radius=10)
            dica = "CIMA/BAIXO escolhe a linha  •  ESQUERDA/DIREITA muda  •  1º botão ou ENTER confirma  •  2º botão ou ESC salva e volta"
            escrever(dica, F[14], CINZA_TEXTO, cx, min(E.H - 12, cy + 272))
        pygame.display.flip()
        clk.tick(60)

        for ev in pygame.event.get():
            if tratar_global(ev):
                continue
            if ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
                usando_teclado = False
            for s in (sr, sg, sb):
                s.atualizar(ev)
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                if btn_salvar.collidepoint(ev.pos):
                    salvar_e_sair()
                    return
                if btn_acao.collidepoint(ev.pos):
                    equipar_ou_comprar()
                if btn_ant.collidepoint(ev.pos):
                    trocar(-1)
                if btn_prox.collidepoint(ev.pos):
                    trocar(1)
                for r_p, c_p, _ in btn_pres:
                    if r_p.collidepoint(ev.pos):
                        sr.val, sg.val, sb.val = c_p
            elif ev.type == pygame.KEYDOWN:
                usando_teclado = True
                if ev.key == pygame.K_UP:
                    foco = (foco - 1) % 7
                elif ev.key == pygame.K_DOWN:
                    foco = (foco + 1) % 7
                elif ev.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    d = -1 if ev.key == pygame.K_LEFT else 1
                    if foco == 0:      # cores prontas: passa para a anterior ou a próxima
                        if preset_i == -1:
                            preset_i = 0 if d > 0 else len(presets) - 1
                        else:
                            preset_i = (preset_i + d) % len(presets)
                        sr.val, sg.val, sb.val = presets[preset_i][1]
                        aviso["txt"], aviso["cor"] = f"Cor: {presets[preset_i][0]}", CINZA_TEXTO
                    elif foco in (1, 2, 3):   # ajuste fino de uma cor (15 passos de ponta a ponta)
                        sl = sliders[foco - 1]
                        sl.val = max(0, min(255, sl.val + 17 * d))
                    else:
                        trocar(d)
                elif ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    if foco == 6:
                        salvar_e_sair()
                        return
                    equipar_ou_comprar()
                elif ev.key == pygame.K_ESCAPE:
                    salvar_e_sair()
                    return
        rep = repeticao_controle()
        if rep is not None:
            postar_tecla(rep)


def menu_video(fundo=None):
    pend = {"modo": cfg["modo_tela"], "res": (cfg["largura"], cfg["altura"])}
    estado = {"msg": None}

    def alterado():
        return pend["modo"] != cfg["modo_tela"] or pend["res"] != (cfg["largura"], cfg["altura"])

    def ciclar(lista, atual, d):
        i = lista.index(atual) if atual in lista else 0
        return lista[(i + d) % len(lista)]

    def f_modo(d):
        pend["modo"] = ciclar([m[0] for m in MODOS_TELA], pend["modo"], d)
        lst = lista_resolucoes(pend["modo"])
        if pend["res"] not in lst:
            pend["res"] = resolucao_mais_proxima(pend["res"], lst)
        estado["msg"] = None

    def f_res(d):
        pend["res"] = ciclar(lista_resolucoes(pend["modo"]), pend["res"], d)
        estado["msg"] = None

    def f_fps(d):
        cfg["fps_limite"] = ciclar(OPCOES_FPS, cfg["fps_limite"], d)
        salvar_config()

    def f_bool(chave):
        def _f(d):
            cfg[chave] = not cfg[chave]
            aplicar_preferencias()
            salvar_config()
        return _f

    def f_aplicar(d):
        cfg["modo_tela"] = pend["modo"]
        cfg["largura"], cfg["altura"] = pend["res"]
        ok = aplicar_video()
        pend["modo"], pend["res"] = cfg["modo_tela"], (cfg["largura"], cfg["altura"])
        salvar_config()
        estado["msg"] = ("Aplicado!", VERDE_NEON) if ok else ("Não deu certo, voltei pro modo janela seguro.", VERMELHO_BARREIRA)

    def f_padrao(d):
        cfg["fps_limite"] = CFG_PADRAO["fps_limite"]
        cfg["particulas"] = CFG_PADRAO["particulas"]
        cfg["grade"] = CFG_PADRAO["grade"]
        cfg["mostrar_fps"] = CFG_PADRAO["mostrar_fps"]
        aplicar_preferencias()
        pend["modo"] = "janela"
        lst = lista_resolucoes("janela")
        pend["res"] = resolucao_mais_proxima((1280, 720), lst)
        salvar_config()
        estado["msg"] = ("Padrão carregado. Escolha APLICAR pra mudar a janela.", AMARELO_NEON)

    nome_modo = dict(MODOS_TELA)

    def onoff(v):
        return "Ligado" if v else "Desligado"

    itens = [
        {"txt": lambda: f"Modo de tela:  <  {nome_modo[pend['modo']]}  >", "tipo": "sel", "fn": f_modo},
        {"txt": lambda: f"Resolução:  <  {pend['res'][0]} x {pend['res'][1]}  >", "tipo": "sel", "fn": f_res},
        {"txt": lambda: "Limite de FPS:  <  " + ("Ilimitado" if cfg["fps_limite"] == 0 else str(cfg["fps_limite"])) + "  >",
         "tipo": "sel", "fn": f_fps},
        {"txt": lambda: f"Partículas:  <  {onoff(cfg['particulas'])}  >", "tipo": "sel", "fn": f_bool("particulas")},
        {"txt": lambda: f"Grade no fundo:  <  {onoff(cfg['grade'])}  >", "tipo": "sel", "fn": f_bool("grade")},
        {"txt": lambda: f"Mostrar FPS:  <  {onoff(cfg['mostrar_fps'])}  >", "tipo": "sel", "fn": f_bool("mostrar_fps")},
        {"txt": lambda: "APLICAR MODO E RESOLUÇÃO" + ("   (alterado)" if alterado() else ""), "tipo": "acao", "fn": f_aplicar},
        {"txt": lambda: "RESTAURAR PADRÃO", "tipo": "acao", "fn": f_padrao},
        {"txt": lambda: "VOLTAR", "tipo": "acao", "fn": lambda d: "voltar"},
    ]

    def rodape():
        if alterado():
            return "Mudou modo/resolução: escolha APLICAR pra valer.", AMARELO_NEON
        if estado["msg"]:
            return estado["msg"]
        return "Resolução baixa = mais FPS. F12 troca tela cheia/janela.", CINZA_TEXTO

    rodar_menu("CONFIGURAÇÕES DE VÍDEO", itens, rodape=rodape, esc_valor="voltar", fundo=fundo, largura=680)


def menu_principal():
    def f_bots(d):
        cfg["bots"] = max(5, min(100, cfg["bots"] + 5 * d))
        salvar_config()

    def f_cust(d):
        menu_customizacao()

    def f_video(d):
        menu_video()

    itens = [
        {"txt": lambda: "INICIAR JOGO", "tipo": "acao", "fn": lambda d: "jogar"},
        {"txt": lambda: "CUSTOMIZAR COBRA & ACESSÓRIOS", "tipo": "acao", "fn": f_cust},
        {"txt": lambda: f"OPONENTES (BOTS):  <  {cfg['bots']}  >", "tipo": "sel", "fn": f_bots},
        {"txt": lambda: "CONFIGURAÇÕES DE VÍDEO", "tipo": "acao", "fn": f_video},
        {"txt": lambda: "SAIR DO JOGO", "tipo": "acao", "fn": lambda d: "sair"},
    ]
    rodape = lambda: (f"Troféus: {cfg['trofeus']}   •   Vitórias: {cfg['vitorias']}   •   Setas/WASD + ENTER, mouse ou controle   •   F12 tela cheia", CINZA_TEXTO)
    return rodar_menu("SNAKE BATTLE ROYALE", itens, rodape=rodape, esc_valor=None, largura=640)


def menu_modo_controle():
    """Deixa o jogador escolher entre teclado tradicional, mouse com direção 360° e controle USB."""
    itens = [
        {"txt": lambda: "JOGAR COM TECLADO", "tipo": "acao", "fn": lambda d: "teclado"},
        {"txt": lambda: "JOGAR COM MOUSE — MOVIMENTO 360°", "tipo": "acao", "fn": lambda d: "mouse"},
        {"txt": lambda: "JOGAR COM CONTROLE USB (PS2) — MOVIMENTO 360°", "tipo": "acao", "fn": lambda d: "controle"},
        {"txt": lambda: "VOLTAR", "tipo": "acao", "fn": lambda d: "voltar"},
    ]

    def rodape():
        nome = nome_controle()
        if nome:
            return (f"Controle: {nome[:32]}  •  botão = turbo  •  START pausa", VERDE_NEON)
        return ("Nenhum controle encontrado: plugue no USB (pode ser com o menu aberto)", CINZA_TEXTO)

    return rodar_menu(
        "COMO VOCÊ QUER JOGAR?", itens,
        subtitulo="Escolha o controle antes de entrar na arena",
        rodape=rodape,
        esc_valor="voltar", largura=780,
    )


def menu_tipo_partida():
    itens = [
        {"txt": lambda: "CLÁSSICO — sobreviver e vencer os bots", "tipo": "acao", "fn": lambda d: "classico"},
        {"txt": lambda: "BATTLE ROYALE ESPECIAL — escolher os eventos", "tipo": "acao", "fn": lambda d: "especial"},
        {"txt": lambda: "MISSÕES, RECORDES E CONQUISTAS", "tipo": "acao", "fn": lambda d: tela_missoes()},
        {"txt": lambda: "VOLTAR", "tipo": "acao", "fn": lambda d: "voltar"},
    ]
    return rodar_menu(
        "QUE TIPO DE PARTIDA?", itens,
        subtitulo="Clássico é o jogo de sempre. O especial tem zona, power-ups e missões.",
        rodape=lambda: ("No especial você escolhe quais eventos quer ligar", CINZA_TEXTO),
        esc_valor="voltar", largura=760,
    )


def menu_eventos():
    """Liga e desliga cada evento do modo especial. Devolve os eventos escolhidos, ou None para voltar."""
    ev = dict(cfg["eventos"])
    nivel = [cfg["dificuldade_bots"]]

    def alternar(chave):
        def _f(d):
            ev[chave] = not ev[chave]
            return None
        return _f

    def trocar_nivel(d):
        nivel[0] = ORDEM_NIVEIS[(ORDEM_NIVEIS.index(nivel[0]) + d) % len(ORDEM_NIVEIS)]
        return None

    def comecar(d):
        cfg["eventos"] = dict(ev)
        cfg["dificuldade_bots"] = nivel[0]
        salvar_config()
        return "comecar"

    itens = []
    for chave, nome in NOMES_EVENTOS.items():
        itens.append({"txt": (lambda c=chave, n=nome: f"{n}:   {'LIGADO' if ev[c] else 'DESLIGADO'}"),
                      "tipo": "acao", "fn": alternar(chave)})
    itens.append({"txt": lambda: f"Dificuldade dos bots:  <  {NIVEIS_BOTS[nivel[0]]['nome']}  >",
                  "tipo": "sel", "fn": trocar_nivel})
    itens.append({"txt": lambda: "O QUE CADA COR E SÍMBOLO FAZ", "tipo": "acao", "fn": lambda d: tela_legenda()})
    itens.append({"txt": lambda: "COMEÇAR", "tipo": "acao", "fn": comecar})
    itens.append({"txt": lambda: "VOLTAR", "tipo": "acao", "fn": lambda d: "voltar"})
    r = rodar_menu(
        "EVENTOS DO ESPECIAL", itens,
        subtitulo="Clique ou 1º botão liga/desliga. Depois a tela de carregamento verifica o computador.",
        rodape=lambda: (NIVEIS_BOTS[nivel[0]]["descr"], CINZA_TEXTO),
        esc_valor="voltar", largura=840,
    )
    return dict(ev) if r == "comecar" else None


def tela_legenda():
    """Explica cada cor e símbolo do jogo, com o desenho de cada um. Clique, ENTER ou ESC volta."""
    while True:
        desenhar_fundo_menu()
        larg = min(E.W - 40, 900)
        E.tela.blit(painel_alpha(larg, min(E.H - 40, 600), CINZA_TRANSLUCIDO, (0, 255, 136, 110), 16),
                  (E.W // 2 - larg // 2, 20))
        escrever("O QUE CADA COR E SÍMBOLO FAZ", F[26], VERDE_NEON, E.W // 2, 52)
        x_ic = E.W // 2 - larg // 2 + 50
        x_tx = x_ic + 46
        y = 110
        for k, tipo in enumerate(("velocidade", "escudo", "ima", "estrela")):
            yy = y + k * 60
            desenhar_powerup(E.tela, x_ic, yy, tipo, 14)
            escrever(f"{POWERUP_NOMES[tipo].upper()}: {POWERUP_EFEITOS[tipo]}", F[16], BRANCO, x_tx, yy, "e")
        yy = y + 4 * 60
        pygame.draw.circle(E.tela, CORES_COMIDA[0], (x_ic, yy), 9)
        escrever("BOLINHA COLORIDA: comida normal, dá 1 bloco (todas as cores valem igual)", F[16], BRANCO,
                 x_tx, yy, "e")
        yy = y + 5 * 60
        pygame.draw.rect(E.tela, COR_ZONA_FORA, (x_ic - 18, yy - 14, 36, 28))
        pygame.draw.rect(E.tela, VERMELHO_BARREIRA, (x_ic - 18, yy - 14, 36, 28), 3)
        escrever("CINZA: fora da zona, você perde 1 bloco por segundo", F[16], BRANCO, x_tx, yy, "e")
        yy = y + 6 * 60
        pygame.draw.rect(E.tela, VERMELHO_BARREIRA, (x_ic - 18, yy - 3, 36, 6))
        escrever("LINHA VERMELHA: é a borda da zona segura", F[16], BRANCO, x_tx, yy, "e")
        escrever("Pegue o ícone para ativar o efeito. Ele dura 7 segundos.", F[16], AMARELO_NEON,
                 E.W // 2, E.H - 110)
        escrever("Clique, ENTER, ESC ou qualquer botão do controle para voltar", F[16], CINZA_TEXTO, E.W // 2, E.H - 70)
        pygame.display.flip()
        E.relogio.tick(30)
        for ev in pygame.event.get():
            if tratar_global(ev):
                continue
            if ev.type == pygame.MOUSEBUTTONDOWN:
                return None
            if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_ESCAPE):
                return None


def tela_missoes():
    """Painel com as missões de hoje, os recordes e as conquistas. Clique, ENTER ou ESC volta."""
    m = missoes_hoje()
    while True:
        desenhar_fundo_menu()
        larg = min(E.W - 40, 860)
        altura = min(E.H - 40, 600)
        E.tela.blit(painel_alpha(larg, altura, CINZA_TRANSLUCIDO, (0, 255, 136, 110), 16), (E.W // 2 - larg // 2, 20))
        escrever("MISSÕES DE HOJE, RECORDES E CONQUISTAS", F[26], VERDE_NEON, E.W // 2, 52)
        y = 100
        escrever("Missões de hoje", F[20], AMARELO_NEON, E.W // 2, y)
        for idx, (tipo, n) in enumerate(m["alvos"]):
            feita = idx in m["feitas"]
            p = float(m["progresso"].get(str(idx), 0))
            meta = n * 60 if tipo == "sobreviver" else n
            if tipo == "sobreviver":
                andamento = f"{min(p, meta) / 60:.1f} de {n} min"
            else:
                andamento = f"{min(p, meta):.0f} de {n}"
            linha = f"{texto_missao((tipo, n))}  —  {andamento}" + ("  (feita)" if feita else "")
            escrever(linha, F[18], VERDE_NEON if feita else BRANCO, E.W // 2, y + 36 + idx * 34)
        y = 260
        escrever("Recordes", F[20], AMARELO_NEON, E.W // 2, y)
        escrever(f"Maior tamanho: {cfg['recorde_tamanho']} blocos      Mais eliminações: {cfg['recorde_eliminacoes']}",
                 F[18], BRANCO, E.W // 2, y + 36)
        y = 340
        escrever(f"Conquistas ({len(cfg['conquistas'])} de {len(CONQUISTAS)})", F[20], AMARELO_NEON, E.W // 2, y)
        for k, (cid, nome, desc) in enumerate(CONQUISTAS):
            ok = cid in cfg["conquistas"]
            escrever(f"[{'x' if ok else ' '}] {nome}: {desc}", F[16], VERDE_NEON if ok else CINZA_TEXTO,
                     E.W // 2, y + 36 + k * 30)
        escrever("Clique, ENTER, ESC ou qualquer botão do controle para voltar", F[16], CINZA_TEXTO, E.W // 2, E.H - 60)
        pygame.display.flip()
        E.relogio.tick(30)
        for ev in pygame.event.get():
            if tratar_global(ev):
                continue
            if ev.type == pygame.MOUSEBUTTONDOWN:
                return None
            if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_ESCAPE):
                return None


# ============================================================================
# BLOCO 14: PARTIDA (jogador, regras, zona, power-ups, arena, HUD)
# (era o arquivo cobrinha/partida.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""A partida: o jogador, regras, zona, power-ups, desenho da arena, HUD e o laço principal do jogo."""


# ============================================================
# PARTIDA
# ============================================================
_CACHE_COMIDA = {}


def _sprite_comida(cor):
    """Comida desenhada uma vez por cor. O bloco da comida tem TAMANHO_BLOCO px, então o sprite também."""
    s = _CACHE_COMIDA.get(cor)
    if s is None:
        r = TAMANHO_BLOCO // 2
        s = pygame.Surface((TAMANHO_BLOCO, TAMANHO_BLOCO), pygame.SRCALPHA)
        pygame.draw.circle(s, cor, (r, r), r - 2)
        pygame.draw.circle(s, (min(255, cor[0] + 90), min(255, cor[1] + 90), min(255, cor[2] + 90)),
                           (r - 2, r - 2), 3)
        _CACHE_COMIDA[cor] = s
    return s


class Partida:
    def __init__(self, num_bots, modo_controle="teclado", eventos=None, nivel="medio"):
        self.cor = tuple(cfg["cor"])
        self.cor_escura = escurecer(self.cor)
        self.acess = cfg["acessorio"]
        self.num_bots = num_bots
        self.modo_controle = modo_controle if modo_controle in ("teclado", "mouse", "controle") else "teclado"
        self.eventos = dict(EVENTOS_CLASSICO)
        self.eventos.update(eventos or {})

        # Arena cresce com o número de bots (só no modo com o evento ligado): 100 bots = 2x de lado.
        escala = 1.0 + 0.5 * max(0, num_bots - 25) / 35 if self.eventos["arena_grande"] else 1.0
        E.MUNDO_LARGURA = int(MUNDO_LARGURA_BASE * escala) // TAMANHO_BLOCO * TAMANHO_BLOCO
        E.MUNDO_ALTURA = int(MUNDO_ALTURA_BASE * escala) // TAMANHO_BLOCO * TAMANHO_BLOCO

        self.px = (E.MUNDO_LARGURA // 2 // TAMANHO_BLOCO) * TAMANHO_BLOCO
        self.py = (E.MUNDO_ALTURA // 2 // TAMANHO_BLOCO) * TAMANHO_BLOCO
        self.dir = (1, 0)
        self.hist = [(self.px, self.py)]
        self.tam = 3
        self.fila = []
        self.dist_giro = 999
        self.vidas = VIDAS_JOGADOR
        self.invul = INVULNERAVEL_INICIO
        self.turbo = False
        self.turbo_cont = 0
        self.estado = "jogando"      # jogando | vitoria | derrota
        self.frame = 0
        self.aviso = ("", 0)
        self.ranking = []
        self.mouse_ativo = self.modo_controle == "mouse"
        self.mouse_pos = (E.W // 2 + 120, E.H // 2)
        self.mouse_turbo = False
        self.mouse_mexeu = -10 ** 9   # último quadro em que o mouse se mexeu (sem movimento, não há direção)
        self.efeito = None            # (tipo, frames restantes) do power-up ativo
        self.motivo_fim = ""          # texto extra no fim de jogo (ex.: "a zona te pegou")
        self.stats = {"comidas": 0, "elim": 0, "tam_max": 3, "vidas_perdidas": 0, "frames_vivo": 0}
        self.registrado = False       # o fim da partida só é contado uma vez
        self.fim_ticks = None         # quando a tela de fim apareceu (o controle só vale depois de um instante)
        self.treino = bool(self.eventos.get("treino"))
        self.novidades = []           # conquistas/missões desbloqueadas nesta partida (mostradas no fim)
        self.encolhimentos = 0        # quantas vezes a zona já encolheu
        self.cargas = 0               # usos restantes da estrela dourada

        MUNDO.reset()
        MUNDO.modo = self.modo_controle
        particulas_global.limpar()
        MUNDO.zona = [0, 0, E.MUNDO_LARGURA, E.MUNDO_ALTURA] if self.eventos["zona"] else None
        MUNDO.powerups = {}
        MUNDO.max_comidas = 500 if self.eventos["arena_grande"] else MAX_COMIDAS
        MUNDO.usar_personalidade = self.eventos["personalidade"]
        MUNDO.nivel = NIVEIS_BOTS[nivel if nivel in NIVEIS_BOTS else "medio"]
        # Primeiro o corpo do jogador entra no mundo; só depois as comidas e os bots são colocados.
        # Assim o índice espacial já conhece o jogador e ninguém nasce em cima dele.
        MUNDO.hist_player = self.hist
        MUNDO.ppos = (self.px, self.py)
        MUNDO.player_letal = False
        MUNDO.player_tamanho = self.tam
        construir_indice()
        MUNDO.comidas = criar_comidas()
        MUNDO.cache_comidas = list(MUNDO.comidas)

        for i in range(num_bots):
            nome = NOMES_BOTS_POOL[i % len(NOMES_BOTS_POOL)]   # nome fixo: sempre o mesmo bot na mesma posição
            ia = CobrinhaIA(i + 1, nome)
            MUNDO.ias.append(ia)
            construir_indice()   # cada bot novo já conta para o próximo nascer não cair em cima dele
        self.atualizar_ranking()

    # ---------- entrada ----------
    def tratar_tecla(self, tecla):
        if self.modo_controle in ("mouse", "controle"):
            return
        mapa = {pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0), pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0),
                pygame.K_UP: (0, -1), pygame.K_w: (0, -1), pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1)}
        nd = mapa.get(tecla)
        if nd is None:
            return
        self._enfileirar_direcao(nd)

    def _enfileirar_direcao(self, nd):
        """Coloca uma curva de 90° na fila (no máximo 3), sem meia-volta e sem repetir a mesma."""
        ultima = self.fila[-1] if self.fila else self.dir
        if nd != ultima and nd != (-ultima[0], -ultima[1]) and len(self.fila) < 3:
            self.mouse_ativo = False
            self.fila.append(nd)

    def atualizar_direcao_controle(self, jx, jy):
        """Direção 360° pelo analógico do controle: a cobra vira até onde o stick aponta, com o mesmo
        limite de giro por quadro do mouse. Stick solto: segue reto."""
        if not self.hist or (jx == 0.0 and jy == 0.0):
            return
        atual = math.atan2(self.dir[1], self.dir[0])
        alvo = math.atan2(jy, jx)
        dif = (alvo - atual + math.pi) % math.tau - math.pi
        dif = max(-TAXA_CURVA_MOUSE, min(TAXA_CURVA_MOUSE, dif))
        novo = atual + dif
        self.dir = (math.cos(novo), math.sin(novo))
        self.fila.clear()

    def tratar_mouse(self, pos):
        """Guarda o cursor; a direção é recalculada a cada passo, sem fila de giro."""
        self.mouse_pos = (max(0, min(E.W - 1, int(pos[0]))), max(0, min(E.H - 1, int(pos[1]))))
        self.mouse_ativo = True
        self.mouse_mexeu = self.frame

    def atualizar_direcao_mouse(self):
        """Direção contínua 360°: o vetor aponta da cabeça até o cursor, sem quantizar em 4 lados."""
        if self.modo_controle != "mouse" or not self.hist:
            return
        # Mouse parado há um tempo: a cobra segue reto. Sem isso ela ficava orbitando o último ponto do cursor.
        if self.frame - self.mouse_mexeu > 120:
            return
        cx, cy = self.camera()
        hx = self.px - cx + TAMANHO_BLOCO / 2
        hy = self.py - cy + TAMANHO_BLOCO / 2
        dx = self.mouse_pos[0] - hx
        dy = self.mouse_pos[1] - hy
        distancia = math.hypot(dx, dy)
        # Zona morta maior: perto da cabeça o ângulo muda muito a cada quadro e a cobra treme.
        if distancia < 2 * TAMANHO_BLOCO:
            return
        # Limite de giro por frame: sem isso o mouse faz curva instantânea, o que é injusto com o teclado.
        atual = math.atan2(self.dir[1], self.dir[0])
        alvo = math.atan2(dy, dx)
        dif = (alvo - atual + math.pi) % math.tau - math.pi
        dif = max(-TAXA_CURVA_MOUSE, min(TAXA_CURVA_MOUSE, dif))
        novo = atual + dif
        self.dir = (math.cos(novo), math.sin(novo))
        self.fila.clear()

    # ---------- lógica ----------
    def atualizar_ranking(self):
        r = []
        if self.vidas > 0:
            r.append(("VOCÊ", self.tam - 3, True))
        for ia in MUNDO.ias:
            if ia.ativo:
                r.append((ia.nome, ia.tamanho - 3, False))
        r.sort(key=lambda it: it[1], reverse=True)
        self.ranking = r[:10]

    def renascer(self):
        MUNDO.hist_player = []
        MUNDO.ppos = None
        x, y = achar_ponto_spawn(RAIO_LIVRE_JOGADOR, 0)
        self.px, self.py = x, y
        self.dir = escolher_direcao_livre(x, y)
        self.hist = [(x, y)]
        MUNDO.hist_player = self.hist
        MUNDO.ppos = (x, y)
        self.tam = 3
        self.fila = []
        self.dist_giro = 999
        self.invul = INVULNERAVEL_RENASCER

    def perder_vida(self):
        raio = TAMANHO_BLOCO // 2
        soltar_comida(self.hist, MUNDO.comidas)
        for i in range(0, len(self.hist), PASSOS_BLOCO):
            bx, by = self.hist[i]
            particulas_global.adicionar_explosao(bx + raio, by + raio, self.cor, quantidade=2)
        self.vidas -= 1
        self.stats["vidas_perdidas"] += 1
        tocar("perder")
        if self.vidas <= 0:
            self.estado = "derrota"
            self.hist = []
            MUNDO.hist_player = []
            MUNDO.ppos = None
        else:
            self.renascer()
            self.aviso = (f"Você perdeu uma vida! Restam {self.vidas}.", 150)

    def passo(self):
        self.frame += 1
        T = TAMANHO_BLOCO
        construir_indice()   # uma vez por frame: todas as checagens de corpo usam este índice
        self._passo_extras()
        if self.estado != "jogando":
            # Acabou aqui (ex.: game over pela zona): não move mais a cobra nem a deixa visível pros bots.
            self.hist = []
            MUNDO.hist_player = []
            MUNDO.ppos = None
            particulas_global.atualizar()
            return
        for _ in range(min(30, len(MUNDO.fila_comida))):
            pos = MUNDO.fila_comida.pop()
            if pos not in MUNDO.comidas and len(MUNDO.comidas) < MUNDO.max_comidas \
                    and dentro_zona(pos[0] + TAMANHO_BLOCO // 2, pos[1] + TAMANHO_BLOCO // 2):
                MUNDO.comidas[pos] = random.choice(CORES_COMIDA)
        if self.frame % 4 == 0:
            MUNDO.cache_comidas = list(MUNDO.comidas)

        # --- jogador ---
        teclas = pygame.key.get_pressed()
        # Controle USB: lido direto a cada passo. No modo mouse ele é ignorado (para não brigar com o cursor).
        jx = jy = 0.0
        jturbo = False
        if _CONTROLES and self.modo_controle != "mouse":
            jx, jy, jturbo = ler_controle()
        self.turbo = bool(((teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]) or self.mouse_turbo or jturbo)
                          and self.tam > 3)
        veloz = self.efeito is not None and self.efeito[0] == "velocidade"   # power-up: anda rápido sem gastar tamanho
        vel = VELOCIDADE_TURBO if (self.turbo or veloz) else VELOCIDADE_NORMAL

        if self.modo_controle == "controle":
            self.atualizar_direcao_controle(jx, jy)
        elif self.modo_controle == "teclado" and (jx or jy):
            # Modo teclado com controle: o eixo mais forte vira uma curva de 90°, como as setas.
            if abs(jx) >= abs(jy):
                self._enfileirar_direcao((1, 0) if jx > 0 else (-1, 0))
            else:
                self._enfileirar_direcao((0, 1) if jy > 0 else (0, -1))
        if self.mouse_ativo:
            self.atualizar_direcao_mouse()
        if self.fila and self.dist_giro >= T and not self.mouse_ativo:
            nd = self.fila.pop(0)
            if nd != self.dir and nd != (-self.dir[0], -self.dir[1]):
                self.dir = nd
                self.dist_giro = 0

        self.px += self.dir[0] * vel
        self.py += self.dir[1] * vel
        self.dist_giro += vel

        if self.turbo:
            self.turbo_cont += 1
            if self.turbo_cont >= 25:
                self.turbo_cont = 0
                self.tam = max(3, self.tam - 1)
            if len(self.hist) > 1:
                tx, ty = self.hist[-1]
                a, b = self.hist[-2]
                vx, vy = a - tx, b - ty
                norm = math.hypot(vx, vy) or 1.0
                particulas_global.adicionar_rastro_turbo(tx + T // 2, ty + T // 2, vx / norm, vy / norm)

        morreu = not (T <= self.px < E.MUNDO_LARGURA - T and T <= self.py < E.MUNDO_ALTURA - T)
        if self.invul > 0:
            self.invul -= 1
        MUNDO.player_letal = self.invul <= 0
        MUNDO.ppos = (self.px, self.py)
        MUNDO.player_tamanho = self.tam
        MUNDO.player_dir = self.dir

        escudo = self.efeito is not None and self.efeito[0] == "escudo"
        if not morreu and self.invul <= 0:
            # Cruzar o próprio corpo é permitido. Só os corpos dos bots são letais.
            if corpo_perto(self.px, self.py, RAIO_CORPO, excluir=(DONO_JOGADOR,)):
                if not escudo:
                    bot = bot_no_ponto(self.px, self.py)
                    if bot is not None and self.cargas > 0:
                        self._gastar_estrela(bot)      # a estrela elimina a cobra que você bateu
                    else:
                        morreu = True
            else:
                for ia in MUNDO.ias:
                    if not ia.em_campo:
                        continue
                    ix, iy = ia.historico[0]
                    if abs(self.px - ix) < T and abs(self.py - iy) < T \
                            and (self.px - ix) ** 2 + (self.py - iy) ** 2 < (T * 0.8) ** 2:
                        if self.tam >= ia.tamanho:
                            matar_bot(ia)
                            self._contar_eliminacao()
                        else:
                            if escudo:
                                pass
                            elif self.cargas > 0:
                                self._gastar_estrela(ia)   # cabeça contra cabeça: a estrela decide
                            else:
                                morreu = True
                        break

        if morreu:
            self.perder_vida()
        else:
            self.hist.insert(0, (self.px, self.py))
            limite = self.tam * PASSOS_BLOCO
            while len(self.hist) > limite:
                self.hist.pop()
            MUNDO.hist_player = self.hist

        # --- bots ---
        for ia in MUNDO.ias:
            if not ia.ativo:
                continue
            ia.atualizar()
            if not ia.em_campo:
                continue
            # Zona: bot fora da zona perde 1 bloco por segundo e morre quando não tem mais o que perder.
            if MUNDO.zona is not None and self.frame % 60 == 0 and not dentro_zona_cabeca(ia.x + TAMANHO_BLOCO // 2, ia.y + TAMANHO_BLOCO // 2):
                if ia.tamanho <= 3:
                    matar_bot(ia)
                    continue
                ia.tamanho -= 1
            hx, hy = ia.x, ia.y
            morre = not (T <= hx < E.MUNDO_LARGURA - T and T <= hy < E.MUNDO_ALTURA - T)
            if not morre and self.estado == "jogando":
                excluir = (ia,) if MUNDO.player_letal else (ia, DONO_JOGADOR)
                morre = corpo_perto(hx, hy, RAIO_CORPO, excluir)
            if not morre:
                for outra in MUNDO.ias:
                    if outra is ia or not outra.em_campo:
                        continue
                    ox, oy = outra.historico[0]
                    if abs(hx - ox) < T and abs(hy - oy) < T \
                            and (hx - ox) ** 2 + (hy - oy) ** 2 < (T * 0.8) ** 2 and ia.tamanho <= outra.tamanho:
                        morre = True
                        break
            if morre:
                matar_bot(ia)

        # --- comida do jogador ---
        # No turbo a coleta tem alcance maior: o jogador "puxa" comida enquanto acelera.
        if self.estado == "jogando" and self.vidas > 0:
            im = self.efeito is not None and self.efeito[0] == "ima"
            raio_coleta = 3 * T if im else (RAIO_IMA_TURBO if self.turbo else RAIO_COLETA)
            ganho = comer_comidas(self.px, self.py, MUNDO.comidas, raio_coleta)
            if ganho:
                self.tam += ganho
                self.stats["comidas"] += ganho
                tocar("comer")
            self.stats["tam_max"] = max(self.stats["tam_max"], self.tam)
            self.stats["frames_vivo"] += 1

        particulas_global.atualizar()
        if self.aviso[1] > 0:
            self.aviso = (self.aviso[0], self.aviso[1] - 1)
        if self.frame % 6 == 0:
            self.atualizar_ranking()

        if self.estado == "jogando":
            if self.vidas <= 0:
                self.estado = "derrota"
            elif not any(ia.ativo for ia in MUNDO.ias):
                self.estado = "vitoria"

    def _contar_eliminacao(self):
        self.stats["elim"] += 1
        tocar("eliminar")

    def _gastar_estrela(self, ia):
        """Usa 1 dos 2 usos da estrela: a cobra ia é eliminada de vez e você continua vivo."""
        self.cargas -= 1
        ia.vidas = 1          # com 1 vida, a morte desta vez elimina a cobra de vez (sem renascer)
        matar_bot(ia)
        self._contar_eliminacao()
        self.aviso = (f"Estrela! Cobra eliminada. Restam {self.cargas} uso(s).", 180)

    def registrar_fim(self):
        """Chamado uma vez quando a partida acaba: vitórias, recordes, conquistas e missões."""
        if self.registrado or self.estado == "jogando":
            return
        self.registrado = True
        vitoria = self.estado == "vitoria"
        tocar("vitoria" if vitoria else "game_over")
        self.novidades = []
        if self.treino:
            return   # treino não conta nada: nem troféu, nem recorde, nem conquista
        cfg["recorde_tamanho"] = max(cfg["recorde_tamanho"], self.stats["tam_max"])
        cfg["recorde_eliminacoes"] = max(cfg["recorde_eliminacoes"], self.stats["elim"])
        if vitoria:
            cfg["vitorias"] += 1
        checks = {
            "primeira_vitoria": vitoria,
            "comilao": self.stats["comidas"] >= 100,
            "cacador": self.stats["elim"] >= 5,
            "gigante": self.stats["tam_max"] >= 60,
            "sobrevivente": vitoria and self.stats["vidas_perdidas"] == 0,
        }
        nomes = {c[0]: c[1] for c in CONQUISTAS}
        for cid, ok in checks.items():
            if ok and cid not in cfg["conquistas"]:
                cfg["conquistas"].append(cid)
                self.novidades.append("Conquista: " + nomes[cid])
        if self.eventos["missoes"]:
            progredir_missoes(self.stats, vitoria)
        recalcular_trofeus(cfg)
        salvar_config()

    def _passo_extras(self):
        """Zona, dano da zona, power-ups e efeitos. Roda no começo de cada passo."""
        T = TAMANHO_BLOCO
        # Zona: a cada 60 s ela encolhe 20%, até um mínimo. Antes do encolhimento há 5 s de aviso
        # (a borda pisca), e depois a borda desliza até o novo tamanho em vez de pular de uma vez.
        if MUNDO.zona is not None and self.frame > 0:
            fase = self.frame % ZONA_INTERVALO
            MUNDO.zona_aviso = fase >= ZONA_INTERVALO - ZONA_AVISO
            if fase == ZONA_INTERVALO - ZONA_AVISO:
                self.aviso = ("A zona vai encolher em 5 segundos!", 240)
                tocar("perder")
                x0, y0, x1, y1 = MUNDO.zona
                if (x1 - x0) * ZONA_FATOR >= E.MUNDO_LARGURA * ZONA_MIN_FRAC:
                    cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
                    nw, nh = (x1 - x0) * ZONA_FATOR, (y1 - y0) * ZONA_FATOR
                    MUNDO.zona_previa = [cx_ - nw / 2, cy_ - nh / 2, cx_ + nw / 2, cy_ + nh / 2]
            if fase == 0 and MUNDO.zona_anim is None:
                x0, y0, x1, y1 = MUNDO.zona
                w, h = x1 - x0, y1 - y0
                if w * ZONA_FATOR >= E.MUNDO_LARGURA * ZONA_MIN_FRAC:   # não passa do mínimo de 20%
                    cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
                    nw, nh = w * ZONA_FATOR, h * ZONA_FATOR
                    para = [cx_ - nw / 2, cy_ - nh / 2, cx_ + nw / 2, cy_ + nh / 2]
                    MUNDO.zona_previa = None
                    MUNDO.zona_anim = {"de": list(MUNDO.zona), "para": para, "t": 0}
                    self.encolhimentos += 1
                    base = 400 if self.eventos["arena_grande"] else 300
                    MUNDO.max_comidas = max(200, base - 20 * self.encolhimentos)
                    self.aviso = ("A zona encolheu!", 180)
        if MUNDO.zona_anim is not None:
            an = MUNDO.zona_anim
            an["t"] += 1
            f = min(1.0, an["t"] / ZONA_ANIM)
            f = f * f * (3 - 2 * f)                      # suave no começo e no fim
            MUNDO.zona = [a + (b - a) * f for a, b in zip(an["de"], an["para"])]
            if an["t"] >= ZONA_ANIM:
                MUNDO.zona = list(an["para"])
                MUNDO.zona_anim = None
                # Comida e power-ups fora da zona final somem (só depois que a borda chegou lá).
                for pos in [p for p in MUNDO.comidas if not dentro_zona(p[0] + T // 2, p[1] + T // 2)]:
                    del MUNDO.comidas[pos]
                for pos in [p for p in MUNDO.powerups if not dentro_zona(p[0] + T // 2, p[1] + T // 2)]:
                    del MUNDO.powerups[pos]
        # Fora da zona (pela cabeça, o mesmo ponto que aparece na tela): aviso imediato, e o dano vem a cada segundo.
        fora_zona = MUNDO.zona is not None and self.estado == "jogando" and self.vidas > 0 \
            and not dentro_zona_cabeca(self.px + TAMANHO_BLOCO // 2, self.py + TAMANHO_BLOCO // 2)
        if fora_zona and self.frame % 60 != 0 and self.aviso[1] <= 0:
            self.aviso = ("Você está fora da zona! Volte para a área segura.", 60)
        # Dano da zona: fora dela, o jogador perde 1 bloco por segundo. Sem bloco nenhum, é game over.
        if fora_zona and self.frame % 60 == 0:
            if self.tam <= 3:
                self.estado = "derrota"
                self.motivo_fim = "A zona te pegou: você perdeu todas as bolinhas."
                self.vidas = 0
                self.hist = []
                MUNDO.hist_player = []
                MUNDO.ppos = None
                tocar("game_over")
                return
            self.tam = max(3, self.tam - 1)
            self.aviso = ("Fora da zona! Você está perdendo bolinhas.", 60)
        # Power-ups: aparecem de tempos em tempos e são coletados ao passar por cima
        if self.eventos["power_ups"] and self.vidas > 0 and self.estado == "jogando":
            if self.frame % POWERUP_INTERVALO == 0 and len(MUNDO.powerups) < POWERUP_MAX:
                pos = gerar_posicao_comida()
                if pos not in MUNDO.comidas:
                    if random.random() < ESTRELA_CHANCE:
                        MUNDO.powerups[pos] = "estrela"
                    else:
                        MUNDO.powerups[pos] = random.choice(["velocidade", "escudo", "ima"])
            for pos, tipo in list(MUNDO.powerups.items()):
                if (self.px - pos[0]) ** 2 + (self.py - pos[1]) ** 2 < (T * 1.2) ** 2:
                    del MUNDO.powerups[pos]
                    tocar("powerup")
                    if tipo == "estrela":
                        self.cargas = ESTRELA_USOS
                        self.aviso = ("Estrela dourada! Você tem 2 usos.", 180)
                    else:
                        self.efeito = (tipo, DURACAO_EFEITO)
                        self.aviso = ({"escudo": "Escudo ativo!", "ima": "Ímã ativo!",
                                       "velocidade": "Velocidade ativa!"}[tipo], 150)
        if self.efeito is not None:
            tipo, resta = self.efeito
            self.efeito = (tipo, resta - 1) if resta > 1 else None

    # ---------- desenho ----------
    def camera(self):
        raio = TAMANHO_BLOCO // 2
        barra = 44 if E.W < 1100 else 58
        area_h = max(1, E.H - barra)
        cx = max(0, min(self.px + raio - E.W // 2, E.MUNDO_LARGURA - E.W))
        cy_real = max(0, min(self.py + raio - area_h // 2, E.MUNDO_ALTURA - area_h))
        # Desloca o mundo para baixo: a faixa superior fica reservada à HUD.
        return int(round(cx)), int(round(cy_real - barra))

    def desenhar(self):
        s = E.tela
        cx, cy = self.camera()
        T = TAMANHO_BLOCO
        s.fill(COR_FORA)

        ax0, ay0 = T - cx, T - cy
        ax1, ay1 = E.MUNDO_LARGURA - cx, E.MUNDO_ALTURA - cy
        rx0, ry0, rx1, ry1 = max(0, ax0), max(0, ay0), min(E.W, ax1), min(E.H, ay1)
        if rx1 > rx0 and ry1 > ry0:
            pygame.draw.rect(s, COR_FUNDO, (rx0, ry0, rx1 - rx0, ry1 - ry0))
            if cfg["grade"]:
                desenhar_grade(s, cx, cy, rx0, ry0, rx1, ry1)
            # Parede do mundo: faixa de 6 px DENTRO da área visível. Antes era uma linha centrada na
            # borda; quando a câmera encostava no fim do mundo, metade dela ficava fora da tela e sumia.
            esp = 6
            if -esp < ax0 < E.W:
                s.fill(COR_PAREDE, (max(0, ax0), ry0, esp, ry1 - ry0))
            if -esp < ax1 - esp < E.W:
                s.fill(COR_PAREDE, (max(0, ax1 - esp), ry0, esp, ry1 - ry0))
            if -esp < ay0 < E.H:
                s.fill(COR_PAREDE, (rx0, max(0, ay0), rx1 - rx0, esp))
            if -esp < ay1 - esp < E.H:
                s.fill(COR_PAREDE, (rx0, max(0, ay1 - esp), rx1 - rx0, esp))

        # Zona: a área fora da zona segura fica cinza, e a borda da zona fica em vermelho.
        if MUNDO.zona is not None:
            zx0, zy0, zx1, zy1 = [int(v) for v in MUNDO.zona]
            fora = ((0, 0, E.MUNDO_LARGURA, zy0), (0, zy1, E.MUNDO_LARGURA, E.MUNDO_ALTURA - zy1),
                    (0, zy0, zx0, zy1 - zy0), (zx1, zy0, E.MUNDO_LARGURA - zx1, zy1 - zy0))
            for fx, fy, fw, fh in fora:
                if fw > 0 and fh > 0:
                    s.fill(COR_ZONA_FORA, (fx - cx, fy - cy, fw, fh))
            # Guarda: o interior da zona é pintado de novo com as MESMAS coordenadas da regra e da linha vermelha.
            # Assim nenhum cinza consegue ficar do lado seguro da linha, mesmo que algum retângulo saia errado.
            interior = pygame.Rect(zx0 - cx, zy0 - cy, zx1 - zx0, zy1 - zy0)
            s.set_clip(interior)
            s.fill(COR_FUNDO, interior)
            if cfg["grade"]:
                desenhar_grade(s, cx, cy, interior.left, interior.top, interior.right, interior.bottom)
            s.set_clip(None)
            # Linha vermelha da zona: 8 px, centrada na borda (metade para dentro, metade para fora),
            # para ficar bem visível e não parecer que o cinza encosta na cobra antes da linha.
            cor_borda = BRANCO if (MUNDO.zona_aviso and (self.frame // 15) % 2 == 0) else COR_BORDA_ZONA
            pygame.draw.rect(s, cor_borda, (zx0 - cx - 4, zy0 - cy - 4, zx1 - zx0 + 8, zy1 - zy0 + 8), 8)

        if MUNDO.zona is not None and MUNDO.zona_aviso and MUNDO.zona_previa is not None:
            px0, py0, px1, py1 = MUNDO.zona_previa
            desenhar_retangulo_tracejado(s, (px0 - cx, py0 - cy, px1 - px0, py1 - py0), BRANCO)

        particulas_global.desenhar(cx, cy)

        r = T // 2
        sprite = _sprite_comida  # cache por cor: uma cópia de imagem em vez de dois círculos por comida
        # a comida fica no canto do bloco (x, y); o sprite tem o mesmo tamanho do bloco
        for (x, y), cor in MUNDO.comidas.items():
            if cx - 30 <= x <= cx + E.W + 30 and cy - 30 <= y <= cy + E.H + 30:
                s.blit(sprite(cor), (x - cx, y - cy))

        # Power-ups: disco grande, com ícone que diz o que ele faz
        for (x, y), tipo in MUNDO.powerups.items():
            sx, sy = int(x - cx + r), int(y - cy + r)
            if -30 <= sx <= E.W + 30 and -30 <= sy <= E.H + 30:
                desenhar_powerup(s, sx, sy, tipo, r)

        for ia in MUNDO.ias:
            ia.desenhar(cx, cy)

        if self.hist:
            piscar = self.invul > 0 and (self.frame // 6) % 2 == 0
            if not piscar:
                desenhar_cobra_estilizada(s, self.hist, self.cor, self.cor_escura, cx, cy,
                                          self.dir[0], self.dir[1], self.turbo, self.acess)
            if self.invul > 0:
                hx, hy = self.hist[0][0] - cx + r, self.hist[0][1] - cy + r
                pygame.draw.circle(s, VERDE_NEON, (int(hx), int(hy)), 24 + (self.frame // 4) % 4, 2)

        self.desenhar_hud()
        if MUNDO.zona is not None and self.estado == "jogando":
            if MUNDO.zona_anim is not None:
                msg = "Zona fechando..."
            else:
                falta = ZONA_INTERVALO - (self.frame % ZONA_INTERVALO)
                msg = f"Zona fecha em {math.ceil(falta / 60)} s"
            barra_hud = 44 if E.W < 1100 else 58          # mesma altura da barra de cima (HUD)
            escrever(msg, F[14], AMARELO_NEON if MUNDO.zona_aviso or MUNDO.zona_anim else CINZA_TEXTO,
                     E.W - 14, barra_hud + 22, "d")
        if self.cargas > 0 and self.estado == "jogando":
            escrever(f"ESTRELA DOURADA: {self.cargas} uso(s) restante(s)", F[18], POWERUP_CORES["estrela"],
                     E.W // 2, 80)
        if self.aviso[1] > 0 and self.estado == "jogando":
            t = texto(F[20], self.aviso[0], BRANCO)
            bw, bh = t.get_width() + 30, t.get_height() + 14
            s.blit(painel_alpha(bw, bh, (0, 0, 0, 170), None, 10), (E.W // 2 - bw // 2, E.H - 80))
            s.blit(t, (E.W // 2 - t.get_width() // 2, E.H - 80 + 7))

        if self.estado == "derrota":
            self.overlay_fim("FIM DE JOGO", VERMELHO_ALERTA,
                             self.motivo_fim or f"Você fez {self.tam - 3} pontos neste jogo")
        elif self.estado == "vitoria":
            self.overlay_fim("VICTORY ROYALE!", AMARELO_NEON, "Você eliminou todos os oponentes!")
        if self.estado != "jogando" and self.novidades:
            escrever(" • ".join(self.novidades), F[20], VERDE_NEON, E.W // 2, E.H // 2 + 50)

    def overlay_fim(self, titulo, cor, linha):
        E.tela.blit(painel_alpha(E.W, E.H, (0, 0, 0, 140)), (0, 0))
        escrever(titulo, F[56] if E.W >= 1100 else F[45], cor, E.W // 2, E.H // 2 - 50)
        escrever(linha, F[22], BRANCO, E.W // 2, E.H // 2 + 5)
        escrever("[ENTER] ou [ESC] volta ao menu   •   [R] joga de novo", F[18], CINZA_TEXTO, E.W // 2, E.H // 2 + 50)
        if _CONTROLES:
            escrever("Controle: 1º ou 2º botão volta ao menu   •   3º ou 4º botão joga de novo", F[14], CINZA_TEXTO,
                     E.W // 2, E.H // 2 + 78)

    def desenhar_hud(self):
        s = E.tela
        pequeno = E.W < 1100
        ft = F[20] if pequeno else F[26]
        fs = F[16] if pequeno else F[20]
        bh = 44 if pequeno else 58
        pygame.draw.rect(s, (10, 14, 22), pygame.Rect(0, 0, E.W, bh))
        pygame.draw.line(s, (0, 160, 90), (0, bh - 1), (E.W, bh - 1), 2)
        cy = bh // 2

        x = 14
        for txt, cor, f in ((f"PONTOS: {max(0, self.tam - 3)}", BRANCO, ft),
                            (f"TROFÉUS: {cfg['trofeus']}", AMARELO_NEON, ft)):
            t = texto(f, txt, cor)
            s.blit(t, (x, cy - t.get_height() // 2))
            x += t.get_width() + 26

        vivos = sum(1 for ia in MUNDO.ias if ia.ativo) + (1 if self.vidas > 0 else 0)
        t = texto(fs, f"VIVOS: {vivos}/{self.num_bots + 1}", AZUL_NEON)
        s.blit(t, (x, cy - t.get_height() // 2))
        x += t.get_width() + 26

        t = texto(fs, "VIDAS:", BRANCO)
        s.blit(t, (x, cy - t.get_height() // 2))
        x += t.get_width() + 8
        for i in range(VIDAS_JOGADOR):
            cor = (255, 70, 100) if i < self.vidas else (55, 62, 80)
            desenhar_coracao(s, x + 11 + i * 26, cy, 9, cor)
        x += VIDAS_JOGADOR * 26 + 10

        self.pause_rect = pygame.Rect(E.W - 42, 6, 36, bh - 12)
        pygame.draw.rect(s, (18, 28, 45), self.pause_rect, border_radius=8)
        pygame.draw.rect(s, AZUL_NEON, self.pause_rect, width=2, border_radius=8)
        # Dois traços desenhados (o caractere "Ⅱ" pode sair quadradinho em algumas fontes)
        pcx, pcy = self.pause_rect.centerx, self.pause_rect.centery
        pygame.draw.rect(s, BRANCO, (pcx - 7, pcy - 8, 5, 16))
        pygame.draw.rect(s, BRANCO, (pcx + 2, pcy - 8, 5, 16))
        xr = E.W - 52
        if cfg["mostrar_fps"]:
            fps = int(E.relogio.get_fps())
            lim = cfg["fps_limite"] or 60
            cor = VERDE_NEON if fps >= lim * 0.85 else (AMARELO_NEON if fps >= lim * 0.5 else VERMELHO_BARREIRA)
            if fps <= 0:
                cor = CINZA_TEXTO
            t = texto(fs, f"{fps} FPS" if fps > 0 else "-- FPS", cor)
            bw = max(t.get_width() + 20, 84)
            box = pygame.Rect(xr - bw, 6, bw, bh - 12)
            pygame.draw.rect(s, (18, 28, 45), box, border_radius=8)
            pygame.draw.rect(s, cor, box, width=2, border_radius=8)
            s.blit(t, (box.centerx - t.get_width() // 2, box.centery - t.get_height() // 2))
            xr -= bw + 14
        dica_controle = {"mouse": "[CLIQUE] TURBO • MOUSE 360°", "controle": "[BOTÃO] TURBO • CONTROLE 360°"}.get(
            self.modo_controle, "[SHIFT] TURBO • TECLADO")
        t = texto(fs, dica_controle, TURBO_COR if self.turbo else CINZA_TEXTO)
        if xr - t.get_width() > x + 10:
            s.blit(t, (xr - t.get_width(), cy - t.get_height() // 2))

        n = len(self.ranking) if E.H >= 620 else min(5, len(self.ranking))
        top = self.ranking[:n]
        larg_c, alt_c = 230, 34 + n * 22
        xt, yt = 12, bh + 10
        s.blit(painel_alpha(larg_c, alt_c, (12, 18, 28, 210), (0, 255, 136, 120), 10), (xt, yt))
        s.blit(texto(F[16], "TOP LÍDERES", AMARELO_NEON), (xt + 14, yt + 7))
        for idx, (nome, pts, eu) in enumerate(top):
            cor = VERDE_NEON if eu else (AMARELO_NEON if idx == 0 else BRANCO)
            nome_f = nome if len(nome) <= 12 else nome[:10] + ".."
            yy = yt + 32 + idx * 22
            s.blit(texto(F[14], f"#{idx + 1} {nome_f}", cor), (xt + 14, yy))
            tp = texto(F[14], f"{pts}p", cor)
            s.blit(tp, (xt + larg_c - 14 - tp.get_width(), yy))

    # ---------- pausa ----------
    def menu_pausa(self):
        snap = E.tela.copy()
        itens = [
            {"txt": lambda: "CONTINUAR", "tipo": "acao", "fn": lambda d: "continuar"},
            {"txt": lambda: "CONFIGURAÇÕES DE VÍDEO", "tipo": "acao", "fn": lambda d: menu_video(snap)},
            {"txt": lambda: "VOLTAR AO MENU PRINCIPAL", "tipo": "acao", "fn": lambda d: "menu"},
            {"txt": lambda: "SAIR DO JOGO", "tipo": "acao", "fn": lambda d: "sair"},
        ]
        # O menu engole o MOUSEBUTTONUP; sem zerar aqui, o turbo do mouse ficaria preso ao voltar.
        self.mouse_turbo = False
        r = rodar_menu("PAUSADO", itens, rodape=lambda: ("ESC, START ou 2º botão do controle continua o jogo", CINZA_TEXTO),
                       esc_valor="continuar", fundo=snap, largura=560)
        self.mouse_turbo = False
        return r

    # ---------- laço principal ----------
    def run(self):
        acum = 0.0
        dt = 0
        while True:
            if self.estado != "jogando" and self.fim_ticks is None:
                self.fim_ticks = pygame.time.get_ticks()
            for ev in pygame.event.get():
                # Controle USB: durante a partida o movimento e o turbo são lidos em passo(); aqui só entram os botões
                # de pausa (START/SELECT) e, na tela de fim, os botões de voltar ao menu ou jogar de novo.
                if ev.type in EVENTOS_JOY:
                    if ev.type == EV_JOY_BOTAO:
                        if self.estado == "jogando":
                            if ev.button in BOTOES_PAUSA:
                                r = self.menu_pausa()
                                if r != "continuar":
                                    return r
                                acum = 0.0
                                E.relogio.tick()
                        else:
                            if self.fim_ticks is None:
                                self.fim_ticks = pygame.time.get_ticks()
                            if pygame.time.get_ticks() - self.fim_ticks < 1200:
                                pass     # quem estava apertando turbo na hora de morrer não pula o fim sem querer
                            elif ev.button in (2, 3):
                                return "jogar"
                            elif ev.button in (0, 1, 8, 9):
                                return "menu"
                    continue
                if tratar_global(ev):
                    continue
                if ev.type == pygame.MOUSEMOTION and self.estado == "jogando":
                    if self.modo_controle == "mouse":
                        self.tratar_mouse(ev.pos)
                    continue
                if ev.type == pygame.MOUSEBUTTONDOWN and self.estado == "jogando":
                    if self.modo_controle == "mouse":
                        self.tratar_mouse(ev.pos)
                    if ev.button == 1:
                        if getattr(self, "pause_rect", pygame.Rect(-1, -1, 0, 0)).collidepoint(ev.pos):
                            r = self.menu_pausa()
                            if r != "continuar":
                                return r
                            acum = 0.0
                            E.relogio.tick()
                        elif self.modo_controle == "mouse":
                            self.mouse_turbo = True
                    elif ev.button == 3:
                        r = self.menu_pausa()
                        if r != "continuar":
                            return r
                        acum = 0.0
                        E.relogio.tick()
                    continue
                if ev.type == pygame.MOUSEBUTTONDOWN and self.estado != "jogando":
                    if ev.button == 1:
                        return "menu"
                    if ev.button == 3:
                        return "jogar"
                    continue     # roda do mouse (botões 4 e 5) não reinicia a partida
                if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                    self.mouse_turbo = False
                    continue
                if ev.type != pygame.KEYDOWN:
                    continue
                if ev.key == pygame.K_ESCAPE:
                    if self.estado != "jogando":
                        return "menu"
                    r = self.menu_pausa()
                    if r != "continuar":
                        return r
                    acum = 0.0
                    E.relogio.tick()
                    continue
                if self.estado != "jogando":
                    if ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        return "menu"
                    if ev.key == pygame.K_r:
                        return "jogar"
                    continue
                self.tratar_tecla(ev.key)

            if self.estado == "jogando":
                acum += min(dt, 100)
                n = 0
                while acum >= PASSO_MS and n < 4:
                    self.passo()
                    acum -= PASSO_MS
                    n += 1
                    if self.estado != "jogando":
                        break
                # Teto de atraso: no máximo 4 passos guardados; o excedente é descartado.
                acum = min(acum, PASSO_MS * 4)
                self.registrar_fim()
            else:
                particulas_global.atualizar()

            self.desenhar()
            pygame.display.flip()
            dt = E.relogio.tick(cfg["fps_limite"])


# ============================================================================
# BLOCO 15: PRINCIPAL (inicio do programa, carregamento, teste de desempenho)
# (era o arquivo cobrinha/principal.py)
# ============================================================================

# -*- coding: utf-8 -*-
"""Início do programa: tela de carregamento, teste de desempenho e a função principal() que liga tudo."""


def iniciar():
    if sys.platform.startswith("win"):
        try:  # evita janela borrada em Windows com escala de 125%/150%
            import ctypes
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass
    pygame.init()
    iniciar_sons()
    iniciar_controles()
    cfg.clear()
    cfg.update(carregar_config())    # no lugar: os outros arquivos enxergam o mesmo dicionário
    try:
        E.DESKTOP = tuple(pygame.display.get_desktop_sizes()[0])
    except Exception:
        info = pygame.display.Info()
        E.DESKTOP = (info.current_w, info.current_h)
    for tam in (13, 14, 16, 18, 20, 22, 26, 28, 35, 45, 56):
        F[tam] = pygame.font.SysFont("arial", tam, bold=True)
    E.relogio = pygame.time.Clock()
    aplicar_video()
    aplicar_preferencias()


def tela_carregando(superficie, titulo, fracao):
    """Tela de carregamento com bolinha girando e barra de progresso. Não mostra a arena."""
    superficie.fill(COR_FUNDO)
    cx, cy = E.W // 2, E.H // 2
    superficie.blit(painel_alpha(560, 230, CINZA_TRANSLUCIDO, (0, 255, 136, 110), 16), (cx - 280, cy - 115))
    escrever("CARREGANDO", F[35], AMARELO_NEON, cx, cy - 75, surface=superficie)
    escrever(titulo, F[18], BRANCO, cx, cy - 25, surface=superficie)
    ang = (pygame.time.get_ticks() / 250.0) % math.tau
    pygame.draw.arc(superficie, VERDE_NEON, pygame.Rect(cx - 24, cy + 6, 48, 48), ang, ang + 4.2, 6)
    pygame.draw.rect(superficie, COR_GRADE, (cx - 200, cy + 100, 400, 14), border_radius=7)
    preenchido = int(400 * max(0.0, min(1.0, fracao)))
    if preenchido > 0:
        pygame.draw.rect(superficie, VERDE_NEON, (cx - 200, cy + 100, preenchido, 14), border_radius=7)
    pygame.display.flip()


def medir_desempenho(eventos=None, num_bots=None, modo_controle="teclado"):
    """Roda a arena de verdade (lógica + desenho), sem limite de FPS, em 8 medições seguidas.
    O desenho da arena vai para uma superfície escondida: o jogador vê só a tela de carregamento.
    Devolve a média dos FPS medidos. Usa a mesma arena (tamanho e eventos) que a partida real."""
    real = E.tela
    arena = pygame.Surface((E.W, E.H))
    total = CHECAGENS_DESEMPENHO
    try:
        tela_carregando(real, "Preparando a arena...", 0.0)
        E.tela = arena
        bots = num_bots or cfg["bots"]
        p = Partida(bots, modo_controle=modo_controle, eventos=eventos)
        medidas = []
        for k in range(total):
            quadros = 0
            t0 = pygame.time.get_ticks()
            ultimo_quadro_tela = -1000
            while True:
                for ev in pygame.event.get():          # descarta teclas e cliques: nada vaza para a partida
                    if ev.type == pygame.QUIT:
                        raise SairDoJogo()
                if p.estado != "jogando":               # partida de teste acabou: recomeça para medir o caso normal
                    p = Partida(bots, modo_controle=modo_controle, eventos=eventos)
                p.passo()
                p.desenhar()
                quadros += 1
                agora = pygame.time.get_ticks()
                decorrido = agora - t0
                if agora - ultimo_quadro_tela >= 100:  # a bolinha gira, mas sem gastar o tempo da medição
                    E.tela = real
                    tela_carregando(real, f"Verificando desempenho ({k + 1} de {total})", (k + decorrido / DURACAO_CHECAGEM_MS) / total)
                    E.tela = arena
                    ultimo_quadro_tela = agora
                if decorrido >= DURACAO_CHECAGEM_MS:
                    break
            medidas.append(quadros * 1000.0 / max(1, decorrido))
        E.tela = real
        tela_carregando(real, "Pronto!", 1.0)
        pygame.time.wait(300)
        return sum(medidas) / len(medidas)
    finally:
        E.tela = real


def aviso_desempenho_baixo(fps):
    """Aviso grande na entrada. Não bloqueia: o jogador pode entrar mesmo assim. Devolve True para entrar."""
    largura = min(E.W - 40, 820)
    while True:
        desenhar_fundo_menu()
        E.tela.blit(painel_alpha(largura, 330, CINZA_TRANSLUCIDO, AMARELO_NEON, 16),
                  (E.W // 2 - largura // 2, E.H // 2 - 165))
        escrever("SEU JOGO VAI RODAR COM DESEMPENHO BAIXO", F[28], AMARELO_NEON, E.W // 2, E.H // 2 - 110)
        escrever(f"Medimos cerca de {fps:.0f} FPS. O ideal é 30 ou mais.", F[18], BRANCO, E.W // 2, E.H // 2 - 40)
        escrever("Você pode entrar mesmo assim, mas a partida pode travar", F[16], CINZA_TEXTO, E.W // 2, E.H // 2 + 5)
        escrever("Dica: ESC volta ao menu, e em Configurações de vídeo você pode baixar a resolução.", F[16],
                 CINZA_TEXTO, E.W // 2, E.H // 2 + 30)
        escrever("CLIQUE, ENTER ou 1º botão do controle para entrar mesmo assim", F[18], VERDE_NEON, E.W // 2, E.H // 2 + 85)
        escrever("ESC ou 2º botão do controle para voltar", F[14], CINZA_TEXTO, E.W // 2, E.H // 2 + 120)
        pygame.display.flip()
        E.relogio.tick(30)
        for ev in pygame.event.get():
            if tratar_global(ev):
                continue
            if ev.type == pygame.MOUSEBUTTONDOWN:
                return True
            if ev.type == pygame.KEYDOWN:
                if ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    return True
                if ev.key == pygame.K_ESCAPE:
                    return False


def principal():
    try:
        iniciar()
        while True:
            escolha = menu_principal()
            if escolha != "jogar":
                break
            modo = menu_modo_controle()
            if modo == "voltar":
                continue
            tipo = menu_tipo_partida()
            if tipo == "voltar":
                continue
            if tipo == "especial":
                eventos = menu_eventos()
                if eventos is None:
                    continue
                nivel = cfg["dificuldade_bots"]
            else:
                eventos = dict(EVENTOS_CLASSICO)
                nivel = "medio"
            n_bots = 5 if eventos.get("treino") else cfg["bots"]
            fps = medir_desempenho(eventos, n_bots, modo)
            if fps < FPS_MINIMO and not aviso_desempenho_baixo(fps):
                continue
            pygame.event.clear()   # cliques e teclas de antes não podem mexer na cobra ao começar
            r = "jogar"
            while r == "jogar":
                r = Partida(n_bots, modo_controle=modo, eventos=eventos, nivel=nivel).run()
            if r == "sair":
                break
    except SairDoJogo:
        pass
    except Exception as exc:
        import traceback
        log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "erro_jogo.log")
        try:
            with open(log_path, "w", encoding="utf-8") as log:
                log.write("Erro inesperado no Snake Battle Royale\n")
                log.write(f"{type(exc).__name__}: {exc}\n\n")
                traceback.print_exc(file=log)
        except OSError:
            traceback.print_exc()
        raise
    finally:
        salvar_config()
        pygame.quit()


# ============================================================================
# BLOCO 16: INICIO (executa o jogo)
# ============================================================================

if __name__ == "__main__":
    principal()
