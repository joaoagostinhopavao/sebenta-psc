"""Figuras do Cap10 (recomendação, agentes, Modelo 3C, assistente e agente).
Uso: make_cap10_figuras.py [pt|en] [raiz_do_projeto]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sebenta_style import DARK, MAGENTA, PINK, GREY, NOTE_COLOR, NODE_LABEL_SIZE, apply_style

LANG = sys.argv[1] if len(sys.argv) > 1 else "pt"
RAIZ = Path(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).resolve().parents[2])
OUT = RAIZ / ("assets/images/cap10" if LANG == "pt" else "en/assets/images/cap10")
FILL = "#f4f0f6"
N = NODE_LABEL_SIZE

T = {
    "pt": dict(
        metodos=[("Recuperação\ndireta", "A Ana pesquisa\ne recebe o que\ncorresponde\nao pedido.",
                  "que a Ana saiba\no que procura"),
                 ("Filtragem\ncolaborativa", "Sugere o que\nagradou a quem\navaliou como\na Ana.",
                  "avaliações de\nmuitas pessoas"),
                 ("Filtragem\npor conteúdo", "Compara os filmes\ncom aquilo de que\na Ana já gostou.",
                  "uma boa descrição\nde cada filme")],
        precisa="Precisa de:",
        agentes=["Agente da Ana\nlivre terça e quinta", "Agente do Bruno\nlivre quinta e sexta",
                 "Agente da Carla\nlivre segunda e quinta"],
        cruzam="Os agentes\ncruzam as agendas\n\nProposta:\nquinta-feira",
        confirmam="As pessoas\nconfirmam",
        c3=[("Comunicação", "Sistemas autonómicos protegem a rede\nde perdas de informação e de ataques"),
            ("Coordenação", "Multiagentes, sistemas especialistas\ne mineração de dados"),
            ("Cooperação", "Sistemas autonómicos e agentes\n(programas ou robôs)")],
        percecao="Perceção, que atravessa as três: ontologias",
        linhas=["Assistente", "Agente"],
        assistente=[("A pessoa\nescreve", False), ("O assistente\nsugere", True),
                    ("A pessoa aceita,\naltera ou rejeita", False)],
        agente=[("A pessoa\natribui\numa tarefa", False), ("O agente\naltera\no código", True),
                ("O agente abre\num pedido\nde integração", True), ("A pessoa\nrevê", False)],
        legenda=("feito pela pessoa", "feito pela IA")),
    "en": dict(
        metodos=[("Direct\nretrieval", "Ana searches\nand receives what\nmatches the\nrequest.",
                  "Ana knowing what\nshe is looking for"),
                 ("Collaborative\nfiltering", "Suggests what was\nliked by those who\nrated like Ana.",
                  "ratings from\nmany people"),
                 ("Content-based\nfiltering", "Compares the films\nwith what Ana\nhas already liked.",
                  "a good description\nof each film")],
        precisa="It needs:",
        agentes=["Ana's agent\nfree Tuesday, Thursday", "Bruno's agent\nfree Thursday, Friday",
                 "Carla's agent\nfree Monday, Thursday"],
        cruzam="The agents\ncompare calendars\n\nProposal:\nThursday",
        confirmam="The people\nconfirm",
        c3=[("Communication", "Autonomic systems protect the network\nfrom information loss and attacks"),
            ("Coordination", "Multi-agent systems, expert systems\nand data mining"),
            ("Cooperation", "Autonomic systems and agents\n(programs or robots)")],
        percecao="Awareness, across all three: ontologies",
        linhas=["Assistant", "Agent"],
        assistente=[("The person\nwrites", False), ("The assistant\nsuggests", True),
                    ("The person accepts,\nchanges or rejects", False)],
        agente=[("The person\nassigns\na task", False), ("The agent\nchanges\nthe code", True),
                ("The agent opens\na pull\nrequest", True), ("The person\nreviews", False)],
        legenda=("done by the person", "done by the AI")),
}[LANG]


def tela(altura):
    fig, ax = plt.subplots(figsize=(11, altura))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, altura)
    ax.axis("off")
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    return fig, ax


def caixa(ax, x, y, w, h, fundo=FILL, borda=GREY):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.14",
                                facecolor=fundo, edgecolor=borda, linewidth=2))


def texto(ax, x, y, s, cor=DARK, tam=N, negrito=False, ha="center"):
    ax.text(x, y, s, ha=ha, va="center", color=cor, fontsize=tam, linespacing=1.3,
            fontweight="bold" if negrito else "normal")


def seta(ax, de, para):
    ax.annotate("", xy=para, xytext=de, arrowprops=dict(
        arrowstyle="-|>", color=MAGENTA, linewidth=2.5, mutation_scale=22, shrinkA=0, shrinkB=0))


def guardar(fig, nome):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / nome, dpi=200)
    plt.close(fig)
    print("done", OUT / nome)


def metodos():
    fig, ax = tela(5.2)
    for k, ((titulo, faz, precisa), cor) in enumerate(zip(T["metodos"], (DARK, MAGENTA, PINK))):
        x = 0.05 + k * 3.7
        caixa(ax, x, 0.05, 3.5, 5.1)
        caixa(ax, x, 3.9, 3.5, 1.25, fundo=cor, borda=cor)
        texto(ax, x + 1.75, 4.52, titulo, cor="white", tam=N + 1, negrito=True)
        texto(ax, x + 1.75, 2.78, faz, tam=N - 1)
        ax.plot([x + 0.3, x + 3.2], [1.62, 1.62], color=GREY, linewidth=1.5)
        texto(ax, x + 1.75, 1.3, T["precisa"], cor=MAGENTA, tam=N - 2, negrito=True)
        texto(ax, x + 1.75, 0.64, precisa, cor=NOTE_COLOR, tam=N - 2)
    guardar(fig, "metodos-recomendacao.png")


def agentes():
    fig, ax = tela(4.2)
    for k, rotulo in enumerate(T["agentes"]):
        y = 2.9 - k * 1.4
        caixa(ax, 0.05, y, 3.8, 1.2)
        texto(ax, 1.95, y + 0.6, rotulo, tam=N - 2)
        seta(ax, (3.93, y + 0.6), (4.72, 2.1 + (1 - k) * 0.55))
    caixa(ax, 4.8, 0.55, 3.0, 3.1, fundo=MAGENTA, borda=MAGENTA)
    texto(ax, 6.3, 2.1, T["cruzam"], cor="white", tam=N - 1, negrito=True)
    seta(ax, (7.9, 2.1), (8.6, 2.1))
    caixa(ax, 8.7, 1.4, 2.25, 1.4)
    texto(ax, 9.825, 2.1, T["confirmam"], negrito=True, tam=N - 1)
    guardar(fig, "agentes-reuniao.png")


def modelo3c():
    fig, ax = tela(4.9)
    for k, ((nome, tecnicas), cor) in enumerate(zip(T["c3"], (DARK, MAGENTA, PINK))):
        y = 3.7 - k * 1.3
        caixa(ax, 0.05, y, 3.0, 1.15, fundo=cor, borda=cor)
        texto(ax, 1.55, y + 0.575, nome, cor="white", negrito=True)
        caixa(ax, 3.2, y, 7.75, 1.15)
        texto(ax, 3.45, y + 0.575, tecnicas, tam=N - 1, ha="left")
    caixa(ax, 0.05, 0.05, 10.9, 0.8, fundo="white", borda=MAGENTA)
    texto(ax, 5.5, 0.45, T["percecao"], cor=MAGENTA, negrito=True)
    guardar(fig, "mapeamento-ia-3c.png")


def assistente_agente():
    fig, ax = tela(5.0)
    for linha, (passos, y) in enumerate(((T["assistente"], 3.05), (T["agente"], 0.75))):
        texto(ax, 0.05, y + 1.65, T["linhas"][linha], cor=MAGENTA, negrito=True, tam=N + 1, ha="left")
        n = len(passos)
        vao = 0.42
        w = (10.9 - (n - 1) * vao) / n
        for k, (rotulo, ia) in enumerate(passos):
            x = 0.05 + k * (w + vao)
            caixa(ax, x, y, w, 1.35, fundo=DARK if ia else FILL, borda=DARK if ia else GREY)
            texto(ax, x + w / 2, y + 0.675, rotulo, cor="white" if ia else DARK, tam=N - 3)
            if k < n - 1:
                seta(ax, (x + w + 0.05, y + 0.675), (x + w + vao - 0.05, y + 0.675))
    for x, rotulo, fundo, borda in ((2.6, T["legenda"][0], FILL, GREY), (6.4, T["legenda"][1], DARK, DARK)):
        caixa(ax, x, 0.1, 0.45, 0.32, fundo=fundo, borda=borda)
        texto(ax, x + 0.62, 0.26, rotulo, cor=NOTE_COLOR, tam=N - 3, ha="left")
    guardar(fig, "assistente-agente.png")


apply_style()
plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans"]  # a Helvetica do sistema não dá negrito
metodos()
agentes()
modelo3c()
assistente_agente()
