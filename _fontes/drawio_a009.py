# -*- coding: utf-8 -*-
"""Gera os fluxogramas com repetição da Aula 9 de LOG (.drawio): o laço while é um losango com uma seta que volta.

O losango pergunta; a saída Sim leva aos passos de dentro do laço, à direita; do último passo sai a seta que volta para a
pergunta; a saída Não leva ao que vem depois do laço. Mesmos símbolos e estilos das Aulas 1, 2, 6 e 7.
Os textos seguem os programas de codigo_a009.py.
Uso: python drawio_a009.py
"""
from drawio_a001 import EST_NOTA, EST_TITULO, _celula
from drawio_a006 import CX, TAM, _arquivo, largura_de, lig, no
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_009'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'

SIM_ESQ = 570   # borda esquerda da coluna dos passos de dentro do laço


def laco(titulo, antes, pergunta, corpo, depois, nota=None, setas=True):
    """antes, corpo e depois: [(tipo, texto)]; setas=False: só as caixas, para o aluno ligar (AT01)."""
    cel, y, k = [_celula(100, titulo, EST_TITULO, 40, 20, 960, 30)], 70, 0
    ligs = []
    for tipo, txt in [('T', 'Início')] + list(antes):
        cel.append(no(k, tipo, txt, CX, y))
        if k:
            ligs.append(lig(k, k - 1, k))
        y += TAM[tipo][1] + 34
        k += 1
    y += 26                       # espaço para a seta que volta chegar em cima do losango
    d, yd = k, y
    cel.append(no(d, 'D', pergunta, CX, y))
    ligs.append(lig(d, d - 1, d))
    cy = y + TAM['D'][1] / 2
    k += 1
    larg = max(largura_de(t, x) for t, x in corpo)
    cxs, yc = SIM_ESQ + larg / 2, cy - TAM['E'][1] / 2
    for j, (tipo, txt) in enumerate(corpo):
        cel.append(no(k, tipo, txt, cxs, yc, largura=larg))
        if j == 0:
            ligs.append(lig(k, d, k, 'Sim', saida=(1, 0.5), entrada=(0, 0.5)))
        else:
            ligs.append(lig(k, k - 1, k))
        yult = yc + TAM[tipo][1] / 2
        yc += TAM[tipo][1] + 34
        k += 1
    xv, yv = SIM_ESQ + larg + 50, yd - 30
    ligs.append(lig(50, k - 1, d, saida=(1, 0.5), entrada=(0.5, 0), pontos=[(xv, yult), (xv, yv), (CX, yv)]))
    y = max(yd + TAM['D'][1] + 44, yc + 6)
    for j, (tipo, txt) in enumerate(list(depois) + [('T', 'Fim')]):
        cel.append(no(k, tipo, txt, CX, y))
        ligs.append(lig(k, d, k, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4) if j == 0 else lig(k, k - 1, k))
        y += TAM[tipo][1] + 34
        k += 1
    if nota:
        cel.append(_celula(101, nota, EST_NOTA, 40, y + 6, 960, 60))
    return _arquivo(titulo, cel + (ligs if setas else []))


VIDAS = ('Exemplo resolvido: a partida continua enquanto houver vidas (laço while)',
         [('P', 'vidas = 3')], 'vidas > 0?',
         [('E', 'Mostrar "A partida continua!"'), ('E', 'Ler quantas vidas restaram')], [('E', 'Mostrar "FIM DE JOGO"')])
VOLTAS = ('Exemplo resolvido: as voltas do treino na pista (laço while)',
          [('P', 'resposta = 1')], 'resposta = 1?',
          [('E', 'Mostrar "Mais uma volta na pista!"'), ('E', 'Ler a resposta (1 = sim, 0 = não)')],
          [('E', 'Mostrar "Treino encerrado."')])
SENHA = ('AT01 — A senha da fase', [('P', 'senha = 0')], 'senha ≠ 2027?',
         [('E', 'Ler a senha')], [('E', 'Mostrar "Fase liberada!"')])
NARRADOR = ('AT03 — O narrador da partida (fluxograma do código)', [('P', 'lance = -1')], 'lance ≠ 0?',
            [('E', 'Ler o lance'), ('E', 'Mostrar a narração do lance')], [('E', 'Mostrar "Fim da partida."')])
MENU = ('SA3 — O menu do Monitor de Turno (fluxograma do código da AT05)',
        [('E', 'Mostrar o cabeçalho'), ('P', 'opcao = -1')], 'opcao ≠ 0?',
        [('E', 'Mostrar o menu'), ('E', 'Ler a opção'), ('E', 'Mostrar a resposta da opção')], [])

ARQUIVOS = {
    ALUNO / 'Exemplo_Vidas.drawio': lambda: laco(*VIDAS, nota=(
        'A seta que volta sai do último passo de dentro do laço e chega na pergunta. Enquanto a resposta for Sim, os '
        'passos da direita se repetem.')),
    ALUNO / 'Exemplo_VoltasNaPista.drawio': lambda: laco(*VOLTAS),
    ALUNO / 'AT01_SenhaDaFase.drawio': lambda: laco(*SENHA, setas=False, nota=(
        'Ligue as caixas com setas. Escreva Sim e Não nas duas saídas do losango. Não se esqueça da seta que volta.')),
    GAB / 'AT01_SenhaDaFase_solucao.drawio': lambda: laco(*SENHA),
    GAB / 'AT03_NarradorDaPartida_fluxograma.drawio': lambda: laco(*NARRADOR, nota=(
        'O passo "Mostrar a narração do lance" resume a decisão encadeada (if e else if) que já estava pronta no '
        'programa.')),
    GAB / 'AT05_MenuMonitorDeTurno_fluxograma.drawio': lambda: laco(*MENU, nota=(
        'O passo "Mostrar a resposta da opção" resume a decisão encadeada: 1, 2, 0 ou opção inválida.')),
}


def main():
    for caminho, fazer in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(fazer(), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
