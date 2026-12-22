# -*- coding: utf-8 -*-
"""Gera os arquivos da Aula 2 de LOG: fluxogramas (.drawio) e pseudocódigos (.txt) prontos, arquivos iniciais e soluções.

Fluxograma com os símbolos convencionais: terminal (oval) para Início/Fim, paralelogramo para entrada e saída,
retângulo para processo, setas para o fluxo (LOG-CB04, PC p. 29). Recorte aprovado pelo docente em 18/12/2026:
duas contas (peças boas e percentual de refugo); as outras duas ficam para a atividade complementar e para a Aula 4.
Uso: python drawio_a002.py
"""
import random

import drawio_a001 as a1
from drawio_a001 import EST_NOTA, EST_SETA, EST_TERM, EST_TITULO, _arquivo, _celula, _seta
from estilo import RAIZ
import sa1_dados as sd

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_002'
ALUNO = AULA / 'Atividades' / 'drawio'
ALUNO_TXT = AULA / 'Atividades' / 'pseudocodigo'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
GAB_TXT = AULA / 'Material_do_Docente' / 'Gabaritos' / 'pseudocodigo'

EST_ES = ('shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fixedSize=1;size=18;'
          'fillColor=#fff2cc;strokeColor=#d6b656;fontSize=15;')
EST_PROC = 'rounded=0;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;fontSize=15;'
EST_ROTULO = 'text;html=1;align=left;verticalAlign=middle;whiteSpace=wrap;fontSize=13;fontColor=#333333;'
ESTILO = {'E': EST_ES, 'P': EST_PROC}
LARG, ALT, PASSO_Y, X0 = 300, 56, 90, 120


def legenda(x0, y0, base=200):
    """Três símbolos com rótulo. Ficam no arquivo para o aluno copiar (Ctrl+C, Ctrl+V)."""
    cel = [_celula(base, 'Símbolos (copie e cole)', EST_TITULO, x0, y0, 260, 26)]
    itens = [(EST_TERM, 'Início', 'Início e Fim'), (EST_ES, 'Ler...', 'Entrada ou saída: ler, mostrar'),
             (EST_PROC, 'Calcular...', 'Processo: calcular')]
    for k, (est, txt, rot) in enumerate(itens):
        y = y0 + 40 + k * 80
        cel.append(_celula(base + 1 + 2 * k, txt, est, x0, y, 130, 50))
        cel.append(_celula(base + 2 + 2 * k, rot, EST_ROTULO, x0 + 145, y, 150, 50))
    return cel


def fluxo(titulo, passos, nota=None, com_legenda=False, faltando=()):
    """Fluxograma resolvido. passos: [(tipo, texto)], tipo E (entrada/saída) ou P (processo).
    faltando: índices i para os quais a seta i -> i+1 não é desenhada (usado no arquivo com erros)."""
    cel, y = [_celula(100, titulo, EST_TITULO, 40, 20, 560, 30)], 70
    itens = [('T', 'Início')] + list(passos) + [('T', 'Fim')]
    for i, (tipo, txt) in enumerate(itens):
        w = 140 if tipo == 'T' else LARG
        cel.append(_celula(i, txt, EST_TERM if tipo == 'T' else ESTILO[tipo], X0 + (LARG - w) / 2, y, w, ALT))
        y += PASSO_Y
    cel += [_seta(i, i, i + 1) for i in range(len(itens) - 1) if i not in faltando]
    if nota:
        cel.append(_celula(101, nota, EST_NOTA, 40, y, 560, 70))
    if com_legenda:
        cel += legenda(500, 70)
    return _arquivo(titulo, cel)


def embaralhado(titulo, instrucao, passos, semente):
    cel = [_celula(100, titulo, EST_TITULO, 40, 20, 640, 30), _celula(101, instrucao, EST_NOTA, 40, 60, 640, 60)]
    caixas = list(passos)
    random.Random(semente).shuffle(caixas)
    for k, (tipo, txt) in enumerate(caixas):
        col, lin = k % 2, k // 2
        cel.append(_celula(k, txt, ESTILO[tipo], 40 + col * 340, 150 + lin * 90, LARG, ALT))
    y = 150 + ((len(caixas) + 1) // 2) * 90 + 20
    cel.append(_celula(50, 'Início', EST_TERM, 120, y, 140, ALT))
    cel.append(_celula(51, 'Fim', EST_TERM, 460, y, 140, ALT))
    return _arquivo(titulo, cel)


def inicio_fim_com_legenda(titulo, instrucao):
    cel = [_celula(100, titulo, EST_TITULO, 40, 20, 700, 30), _celula(101, instrucao, EST_NOTA, 40, 60, 700, 80),
           _celula(0, 'Início', EST_TERM, X0 + (LARG - 140) / 2, 170, 140, ALT),
           _celula(1, 'Fim', EST_TERM, X0 + (LARG - 140) / 2, 760, 140, ALT)]
    cel += legenda(500, 170)
    return _arquivo(titulo, cel)


# ---------- conteúdos ----------
SALDO = [('E', 'Ler os gols marcados'), ('E', 'Ler os gols sofridos'),
         ('P', 'Calcular saldo = gols marcados − gols sofridos'), ('E', 'Mostrar o saldo de gols')]
PONTOS = [('E', 'Ler os pontos da fase 1'), ('E', 'Ler os pontos da fase 2'),
          ('P', 'Calcular total = pontos da fase 1 + pontos da fase 2'), ('E', 'Mostrar o total de pontos')]
DOIS_TURNOS = [('E', 'Ler as peças produzidas no turno A'), ('E', 'Ler as peças produzidas no turno B'),
               ('P', 'Calcular total = turno A + turno B'), ('E', 'Mostrar o total de peças')]
INSPECAO = [('E', 'Ler o código do lote'), ('E', 'Ler a espessura medida (mm)'),
            ('P', 'Calcular diferença = espessura medida − 2,0 mm'), ('E', 'Mostrar a diferença')]
INSPECAO_ERROS = [('E', 'Ler o código do lote'), ('P', 'Ler a espessura medida (mm)'), ('E', 'Mostrar a diferença'),
                  ('P', 'Calcular diferença = espessura medida − 2,0 mm')]
FECHAMENTO = [('E', 'Ler as peças produzidas'), ('E', 'Ler as peças refugadas'),
              ('P', 'Calcular peças boas = produzidas − refugadas'),
              ('P', 'Calcular % de refugo = refugadas ÷ produzidas × 100'),
              ('E', 'Mostrar as peças boas'), ('E', 'Mostrar o % de refugo')]
META_TURNO = sd.META_POR_HORA * sd.DURACAO_TURNO_MIN // 60
FECHAMENTO_4 = [('E', 'Ler as peças produzidas'), ('E', 'Ler as peças refugadas'), ('E', 'Ler os minutos de parada'),
                ('P', 'Calcular peças boas = produzidas − refugadas'),
                ('P', 'Calcular % de refugo = refugadas ÷ produzidas × 100'),
                ('P', f'Calcular horas efetivas = ({sd.DURACAO_TURNO_MIN} − minutos de parada) ÷ 60'),
                ('P', 'Calcular produção por hora = peças boas ÷ horas efetivas'),
                ('P', f'Calcular % da meta = peças boas ÷ {META_TURNO} × 100'),
                ('E', 'Mostrar as peças boas'), ('E', 'Mostrar o % de refugo'),
                ('E', 'Mostrar a produção por hora'), ('E', 'Mostrar o % da meta')]

def br(x, casas):
    return f'{x:.{casas}f}'.replace('.', ',')


c1 = sd.CASOS[0]
ind = sd.indicadores(c1[2], c1[3], c1[4])
DRAWIO = {
    ALUNO / 'Legenda_Simbolos_Fluxograma.drawio': _arquivo('Símbolos do fluxograma', legenda(40, 20)),
    ALUNO / 'Exemplo_Saldo_de_Gols.drawio': fluxo(
        'Exemplo resolvido: saldo de gols', SALDO,
        'Teste: o time marcou 3 e sofreu 1. Saldo = 3 − 1 = 2. Ler e mostrar são paralelogramos; calcular é retângulo.'),
    ALUNO / 'Exemplo_Pontuacao_Videogame.drawio': fluxo(
        'Exemplo resolvido: pontuação no videogame', PONTOS,
        'Teste: fase 1 = 1.500 pontos e fase 2 = 2.300 pontos. Total = 3.800 pontos.'),
    ALUNO / 'AT02_Dois_Turnos_para_converter.drawio': a1.sequencia(
        'AT02 — Transforme em fluxograma: total de peças de dois turnos', [t for _, t in DOIS_TURNOS],
        'Este é o diagrama de passos da Aula 1. Troque as caixas de LER e de MOSTRAR por paralelogramos e a de '
        'CALCULAR por um retângulo. Copie os símbolos do arquivo Legenda_Simbolos_Fluxograma.drawio.'),
    ALUNO / 'AT04_Inspecao_com_erros.drawio': fluxo(
        'AT04 — Caça aos erros: inspeção da primeira peça', INSPECAO_ERROS,
        'Este fluxograma tem 3 erros: um símbolo errado, dois passos fora de ordem e uma seta faltando. Encontre e '
        'corrija.', faltando=(1,)),
    ALUNO / 'AT05_Fechamento_inicio.drawio': inicio_fim_com_legenda(
        'AT05 — Desafio: fluxograma do fechamento do turno (versão 1)',
        'Monte o fluxograma das peças boas e do percentual de refugo. Use os símbolos da legenda (selecione, Ctrl+C, '
        'Ctrl+V). Leia a ficha do turno A e teste o fluxograma com os números dela.'),
    ALUNO / 'AT07_Fechamento_embaralhado.drawio': embaralhado(
        'AT07 — Apoio: fluxograma do fechamento do turno',
        'Os símbolos já estão prontos e certos, mas fora de ordem. Organize de cima para baixo e ligue com setas, de '
        'Início até Fim.', FECHAMENTO, 5),
    GAB / 'AT02_Dois_Turnos_solucao.drawio': fluxo(
        'Solução da AT02: total de peças de dois turnos', DOIS_TURNOS,
        'Teste: 900 + 1.000 = 1.900 peças.'),
    GAB / 'AT04_Inspecao_corrigido.drawio': fluxo(
        'Solução da AT04: inspeção da primeira peça', INSPECAO,
        'Erros: (1) "Ler a espessura" estava em retângulo, deve ser paralelogramo; (2) "Mostrar" vinha antes de '
        '"Calcular"; (3) faltava a seta entre "Ler o código" e "Ler a espessura". Teste: 2,3 − 2,0 = 0,3 mm.'),
    GAB / 'AT05_Fechamento_solucao.drawio': fluxo(
        'Solução da AT05 e da AT07: fechamento do turno (versão 1)', FECHAMENTO,
        f'Teste com a ficha do turno A: peças boas = {c1[2]} − {c1[3]} = {ind["liquida"]}; '
        f'% de refugo = {c1[3]} ÷ {c1[2]} × 100 = {ind["refugo_pct"]:.0f} %.'),
    GAB / 'AT06_Fechamento_4_contas_solucao.drawio': fluxo(
        'Solução da AT06: fechamento do turno com as quatro contas', FECHAMENTO_4,
        f'Teste (turno A): {ind["liquida"]} peças boas; {br(ind["refugo_pct"], 0)} % de refugo; '
        f'{br(ind["horas_efetivas"], 2)} h efetivas; {br(ind["por_hora"], 2)} peças/h; {br(ind["meta_pct"], 2)} % da meta.'),
}

TXT = {
    ALUNO_TXT / 'Exemplo_saldo_de_gols.txt': """// Exemplo resolvido: saldo de gols (esporte)
algoritmo saldo_de_gols
inicio
    leia gols_marcados
    leia gols_sofridos
    saldo <- gols_marcados - gols_sofridos
    escreva saldo
fim
""",
    ALUNO_TXT / 'Exemplo_total_dois_turnos.txt': """// Exemplo resolvido: total de peças de dois turnos (fábrica)
algoritmo total_dois_turnos
inicio
    leia pecas_turno_a
    leia pecas_turno_b
    total <- pecas_turno_a + pecas_turno_b
    escreva total
fim
""",
    ALUNO_TXT / 'AT07_fechamento_lacunas.txt': """// AT07 - Apoio: complete as lacunas (troque cada ____ pelo que falta)
algoritmo fechamento_do_turno
inicio
    leia pecas_produzidas
    leia ____
    pecas_boas <- pecas_produzidas - ____
    percentual_refugo <- pecas_refugadas / pecas_produzidas * ____
    escreva ____
    escreva percentual_refugo
fim
""",
    GAB_TXT / 'AT03_pontuacao_videogame_solucao.txt': """// Solução da AT03: pontuação no videogame
algoritmo pontuacao_videogame
inicio
    leia pontos_fase1
    leia pontos_fase2
    total <- pontos_fase1 + pontos_fase2
    escreva total
fim
""",
    GAB_TXT / 'AT05_fechamento_solucao.txt': """// Solução da AT05 e da AT07: fechamento do turno (versão 1)
algoritmo fechamento_do_turno
inicio
    leia pecas_produzidas
    leia pecas_refugadas
    pecas_boas <- pecas_produzidas - pecas_refugadas
    percentual_refugo <- pecas_refugadas / pecas_produzidas * 100
    escreva pecas_boas
    escreva percentual_refugo
fim
""",
    GAB_TXT / 'AT06_fechamento_4_contas_solucao.txt': f"""// Solução da AT06: fechamento do turno com as quatro contas
algoritmo fechamento_do_turno_completo
inicio
    leia pecas_produzidas
    leia pecas_refugadas
    leia minutos_parada
    pecas_boas <- pecas_produzidas - pecas_refugadas
    percentual_refugo <- pecas_refugadas / pecas_produzidas * 100
    horas_efetivas <- ({sd.DURACAO_TURNO_MIN} - minutos_parada) / 60
    producao_por_hora <- pecas_boas / horas_efetivas
    percentual_meta <- pecas_boas / {META_TURNO} * 100
    escreva pecas_boas
    escreva percentual_refugo
    escreva producao_por_hora
    escreva percentual_meta
fim
""",
}


def main():
    for caminho, conteudo in list(DRAWIO.items()) + list(TXT.items()):
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(conteudo, encoding='utf-8')
        print('gerado:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
