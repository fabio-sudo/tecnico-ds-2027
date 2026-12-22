# -*- coding: utf-8 -*-
"""Gera os fluxogramas com decisão da Aula 6 de LOG (.drawio): legenda com o losango, exemplos resolvidos, arquivos
iniciais das atividades e soluções do gabarito.

Símbolos convencionais (LOG-CB04, PC p. 29): terminal (oval) para Início e Fim, paralelogramo para entrada e saída,
retângulo para processo, losango para decisão, com as duas saídas rotuladas Sim e Não (critério LOG-SA2-CR03).
Os textos dos fluxogramas seguem os programas de codigo_a006.py, na mesma ordem dos testes.
Uso: python drawio_a006.py
"""
import math
import re
from xml.sax.saxutils import escape

from drawio_a001 import EST_NOTA, EST_TERM, EST_TITULO, _celula
from drawio_a001 import _arquivo as _arquivo_a4
from drawio_a002 import EST_ES, EST_PROC, EST_ROTULO
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_006'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'

EST_DEC = 'rhombus;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontSize=14;'
EST_LIG = ('edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;html=1;endArrow=classic;strokeWidth=2;'
           'strokeColor=#333333;fontSize=14;fontStyle=1;labelBackgroundColor=#ffffff;')
def _arquivo(nome_pagina, celulas):
    """Como o das Aulas 1 e 2, mas com a página do tamanho do diagrama: com o Sim à direita, o diagrama passa da
    largura do A4 e o draw.io o mostraria em duas páginas (e "Ajustar" reduziria o zoom para caber as duas)."""
    xml = _arquivo_a4(nome_pagina, celulas)
    geos = [tuple(float(v) for v in g) for g in
            re.findall(r'<mxGeometry x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', xml)]
    largura = max([827] + [math.ceil((x + w + 40) / 10) * 10 for x, y, w, h in geos])
    altura = max([600] + [math.ceil((y + h + 40) / 10) * 10 for x, y, w, h in geos])
    return xml.replace('pageWidth="827" pageHeight="1169"', f'pageWidth="{largura}" pageHeight="{altura}"')


ESTILO = {'T': EST_TERM, 'E': EST_ES, 'P': EST_PROC, 'D': EST_DEC}
TAM = {'T': (140, 56), 'E': (280, 56), 'P': (280, 56), 'D': (280, 120)}
CX = 330          # centro da coluna principal
LADO = 740        # centro da coluna do "Sim" (caixa de largura normal)
SIM_ESQ = LADO - TAM['E'][0] / 2   # borda esquerda das caixas do "Sim": a caixa larga cresce para a direita


def largura_de(tipo, texto):
    """Texto longo ganha caixa mais larga, para não encostar na borda inclinada do paralelogramo."""
    if tipo == 'E' and len(texto) > 34:
        return 400 if len(texto) > 40 else 330
    return TAM[tipo][0]


def centro_sim(texto, largura=None):
    return SIM_ESQ + (largura or largura_de('E', texto)) / 2


def no(i, tipo, texto, cx, y, largura=None):
    w, h = largura or largura_de(tipo, texto), TAM[tipo][1]
    return _celula(i, texto, ESTILO[tipo], cx - w / 2, y, w, h)


def lig(i, a, b, rotulo='', saida=None, entrada=None, pontos=(), pos=None):
    """pos: posição do rótulo ao longo da seta (-1 = na origem, 0 = no meio, 1 = no destino)."""
    extra = ''
    if saida:
        extra += f'exitX={saida[0]};exitY={saida[1]};exitDx=0;exitDy=0;'
    if entrada:
        extra += f'entryX={entrada[0]};entryY={entrada[1]};entryDx=0;entryDy=0;'
    pp = ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pontos)
    xg = f' x="{pos}"' if pos is not None else ''
    geo = (f'<mxGeometry{xg} relative="1" as="geometry"><Array as="points">{pp}</Array></mxGeometry>' if pontos
           else f'<mxGeometry{xg} relative="1" as="geometry"/>')
    return (f'<mxCell id="e{i}" value="{escape(rotulo)}" style="{EST_LIG}{extra}" edge="1" parent="1" '
            f'source="c{a}" target="c{b}">{geo}</mxCell>')


def solta(i, rotulo, x1, y, x2):
    """Seta solta (sem caixas), para a legenda: o aluno copia e cola."""
    return (f'<mxCell id="e{i}" value="{escape(rotulo)}" style="{EST_LIG}" edge="1" parent="1">'
            f'<mxGeometry relative="1" as="geometry"><mxPoint x="{x1}" y="{y}" as="sourcePoint"/>'
            f'<mxPoint x="{x2}" y="{y}" as="targetPoint"/></mxGeometry></mxCell>')


def se_senao(titulo, antes, pergunta, sim, nao, depois=(), nota=None):
    """Fluxograma com um if/else: passos antes, o losango, o caminho do Sim (à direita) e o do Não (embaixo), que se
    juntam no passo seguinte. antes/depois: [(tipo, texto)]; sim/nao: texto de uma saída (Mostrar ...)."""
    cel, y, k = [_celula(100, titulo, EST_TITULO, 40, 20, 860, 30)], 70, 0
    itens = [('T', 'Início')] + list(antes)
    for tipo, txt in itens:
        cel.append(no(k, tipo, txt, CX, y))
        if k:
            cel.append(lig(k, k - 1, k))
        y += TAM[tipo][1] + 34
        k += 1
    d = k
    cel.append(no(d, 'D', pergunta, CX, y))
    cel.append(lig(d, d - 1, d))
    cy = y + TAM['D'][1] / 2
    s, n = d + 1, d + 2
    xs = centro_sim(sim)
    cel.append(no(s, 'E', sim, xs, cy - TAM['E'][1] / 2))
    y += TAM['D'][1] + 40
    cel.append(no(n, 'E', nao, CX, y))
    cel.append(lig(s, d, s, 'Sim', saida=(1, 0.5), entrada=(0, 0.5)))
    cel.append(lig(n, d, n, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4))
    y += TAM['E'][1] + 40
    k = n + 1
    resto = list(depois) + [('T', 'Fim')]
    for j, (tipo, txt) in enumerate(resto):
        cel.append(no(k, tipo, txt, CX, y))
        if j == 0:   # junção: os dois caminhos chegam ao mesmo passo
            cel.append(lig(k, n, k))
            cel.append(lig(50, s, k, saida=(0.5, 1), entrada=(1, 0.5), pontos=[(xs, y + TAM[tipo][1] / 2)]))
        else:
            cel.append(lig(k, k - 1, k))
        y += TAM[tipo][1] + 34
        k += 1
    if nota:
        cel.append(_celula(101, nota, EST_NOTA, 40, y + 10, 860, 60))
    return _arquivo(titulo, cel)


def barra_de_energia():
    """Dois losangos: o primeiro é um if simples (o Não pula o aviso), o segundo um if/else."""
    t = 'Exemplo resolvido: a barra de energia (if simples e if/else)'
    cel = [_celula(100, t, EST_TITULO, 40, 20, 860, 30)]
    cel += [no(0, 'T', 'Início', CX, 70), no(1, 'E', 'Ler a energia', CX, 160), lig(1, 0, 1)]
    cel += [no(2, 'D', 'energia ≤ 25?', CX, 250), lig(2, 1, 2)]
    aviso, perigo = 'Mostrar "Aviso: procure um item de cura!"', 'Mostrar "Barra: PERIGO (vermelha)"'
    xa, xp = centro_sim(aviso), centro_sim(perigo)
    cel += [no(3, 'E', aviso, xa, 282),
            lig(3, 2, 3, 'Sim', saida=(1, 0.5), entrada=(0, 0.5))]
    cel += [no(4, 'D', 'energia ≤ 25?', CX, 480), lig(4, 2, 4, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.7),
            lig(51, 3, 4, saida=(0.5, 1), entrada=(0.5, 0), pontos=[(xa, 440), (CX, 440)])]
    cel += [no(5, 'E', perigo, xp, 512),
            lig(5, 4, 5, 'Sim', saida=(1, 0.5), entrada=(0, 0.5))]
    cel += [no(6, 'E', 'Mostrar "Barra: OK (verde)"', CX, 640),
            lig(6, 4, 6, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4)]
    cel += [no(7, 'E', 'Mostrar "Fim da verificação."', CX, 736), lig(7, 6, 7),
            lig(52, 5, 7, saida=(0.5, 1), entrada=(1, 0.5), pontos=[(xp, 764)])]
    cel += [no(8, 'T', 'Fim', CX, 826), lig(8, 7, 8)]
    cel.append(_celula(101, 'No primeiro losango (if simples), o caminho do Não não faz nada: ele só segue para o '
                       'próximo passo. No segundo (if/else), cada caminho mostra uma mensagem.', EST_NOTA,
                       40, 910, 860, 56))
    return _arquivo(t, cel)


def legenda(x0, y0, base=200):
    """Os quatro símbolos e as duas setas rotuladas. Ficam no arquivo para o aluno copiar (Ctrl+C, Ctrl+V)."""
    cel = [_celula(base, 'Símbolos (copie e cole)', EST_TITULO, x0, y0, 300, 26)]
    itens = [(EST_TERM, 'Início', 'Início e Fim', 130, 50), (EST_ES, 'Ler...', 'Entrada ou saída: ler, mostrar', 130, 50),
             (EST_PROC, 'Calcular...', 'Processo: calcular', 130, 50),
             (EST_DEC, 'pergunta?', 'Decisão: pergunta de sim ou não, com duas saídas', 150, 80)]
    y = y0 + 40
    for k, (est, txt, rot, w, h) in enumerate(itens):
        cel.append(_celula(base + 1 + 2 * k, txt, est, x0, y, w, h))
        cel.append(_celula(base + 2 + 2 * k, rot, EST_ROTULO, x0 + w + 15, y, 170, h))
        y += h + 30
    cel.append(solta(base + 20, 'Sim', x0, y + 10, x0 + 130))
    cel.append(solta(base + 21, 'Não', x0, y + 60, x0 + 130))
    cel.append(_celula(base + 22, 'Setas rotuladas: clique duas vezes na seta para escrever Sim ou Não',
                       EST_ROTULO, x0 + 145, y - 5, 170, 80))
    return cel


def inicio_com_legenda(titulo, instrucao):
    cel = [_celula(100, titulo, EST_TITULO, 40, 20, 820, 30), _celula(101, instrucao, EST_NOTA, 40, 60, 820, 80),
           no(0, 'T', 'Início', CX, 170), no(1, 'T', 'Fim', CX, 900)]
    cel += legenda(940, 170)
    return _arquivo(titulo, cel)


def legenda_sozinha():
    return _arquivo('Legenda dos símbolos (Aula 6)', legenda(40, 20))


# ---------- conteúdos (iguais aos programas de codigo_a006.py)
PASSA = ('Exemplo resolvido: passa de fase?', [('E', 'Ler as moedas'), ('E', 'Ler a energia')],
         'moedas ≥ 100 E energia > 0?', 'Mostrar "PASSOU DE FASE!"', 'Mostrar "Ainda não: tente de novo."')
CARTOES = ('Exemplo resolvido: o jogador é expulso? (futsal)', [('E', 'Ler os cartões amarelos'),
                                                               ('E', 'Ler os cartões vermelhos')],
           'amarelos ≥ 2 OU vermelhos ≥ 1?', 'Mostrar "EXPULSO: o jogador sai da quadra."',
           'Mostrar "O jogador continua em quadra."')
BONUS = ('AT03 — O bônus do artilheiro (solução)', [('E', 'Mostrar o título do campeonato'),
                                                    ('E', 'Ler os gols'), ('E', 'Ler as assistências')],
         'gols ≥ 3 OU assistências ≥ 2?', 'Mostrar "Bônus do artilheiro: +10 pontos no ranking!"',
         'Mostrar "Sem bônus nesta partida."')
P07 = ('SA2 — Prensa P-07: CRÍTICO ou não (solução da AT05, Aula 6)', [('E', 'Mostrar o cabeçalho da P-07'),
                                                                     ('E', 'Ler a temperatura do óleo'),
                                                                     ('E', 'Ler a vibração')],
       'temperatura ≥ 85 OU vibração ≥ 11?', 'Mostrar "Faixa: CRÍTICO"', 'Mostrar "Faixa: NÃO CRÍTICO"')

ARQUIVOS = {
    ALUNO / 'Legenda_Simbolos_com_Decisao.drawio': legenda_sozinha,
    ALUNO / 'Exemplo_BarraDeEnergia.drawio': barra_de_energia,
    ALUNO / 'Exemplo_PassaDeFase.drawio': lambda: se_senao(*PASSA),
    ALUNO / 'Exemplo_CartoesFutsal.drawio': lambda: se_senao(*CARTOES),
    ALUNO / 'AT03_BonusArtilheiro_inicio.drawio': lambda: inicio_com_legenda(
        'AT03 — O bônus do artilheiro', 'Desenhe o fluxograma do programa da AT02, na mesma ordem do código: o '
        'cabeçalho, as duas leituras, a decisão (losango com as saídas Sim e Não), as duas mensagens e a mensagem '
        '"Fim da partida.". Copie os símbolos da legenda (Ctrl+C, Ctrl+V).'),
    ALUNO / 'AT05_P07_inicio.drawio': lambda: inicio_com_legenda(
        'SA2 — Prensa P-07: CRÍTICO ou não', 'AT05, Parte B. Desenhe a decisão da faixa CRÍTICO: o cabeçalho, as '
        'leituras da temperatura e da vibração, o losango com a pergunta da faixa CRÍTICO e as duas saídas rotuladas. '
        'Salve na pasta do repositório da SA1 com o nome SA2_Fluxograma_P07.drawio.'),
    GAB / 'AT03_BonusArtilheiro_solucao.drawio': lambda: se_senao(*BONUS, depois=[('E', 'Mostrar "Fim da partida."')]),
    GAB / 'AT05_P07_Critico_solucao.drawio': lambda: se_senao(*P07, nota=(
        'A faixa ATENÇÃO entra na Aula 7: o caminho do Não ganha uma segunda pergunta (decisão encadeada).')),
}


def main():
    for caminho, fazer in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(fazer(), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
