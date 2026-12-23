# -*- coding: utf-8 -*-
"""Gera os fluxogramas da Aula 12 de LOG (.drawio): um laço dentro do outro, para percorrer a matriz.

À esquerda, o laço de fora (a linha); à direita, o laço de dentro (a coluna), que dá a volta completa antes de a linha
mudar. Mesmos símbolos e estilos das aulas anteriores. Os textos seguem os programas de codigo_a012.py.
Uso: python drawio_a012.py
"""
from drawio_a001 import EST_NOTA, EST_TITULO, _celula
from drawio_a006 import TAM, _arquivo, lig, no
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_012'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
C1, C2, C3 = 200, 580, 950      # laço de fora; laço de dentro; os passos de cada valor
V = 34


def dois_lacos(titulo, inicio, fora, antes, inicio2, dentro, corpo, depois, fim=(), nota=None):
    """inicio: passo antes do laço de fora; antes: passos no começo de cada volta de fora; inicio2: o 0 do laço de dentro;
    corpo: passos de cada volta de dentro; depois: passos quando o de dentro acaba (o último muda a volta de fora)."""
    cel, ligs = [_celula(100, titulo, EST_TITULO, 40, 20, 1060, 30)], []
    cel += [no(0, 'T', 'Início', C1, 70), no(1, 'P', inicio, C1, 160)]
    yd = 160 + 56 + 66
    cel.append(no(2, 'D', fora, C1, yd))
    ligs += [lig(1, 0, 1), lig(2, 1, 2)]
    # laço de dentro, à direita
    k, y, ant, prim = 3, yd + 32, 2, True
    for t, x in list(antes) + [('P', inicio2)]:
        cel.append(no(k, t, x, C2, y))
        ligs.append(lig(k, 2, k, 'Sim', saida=(1, 0.5), entrada=(0, 0.5)) if prim else lig(k, ant, k))
        prim, ant, k, y = False, k, k + 1, y + 56 + V
    y += 26
    d2, yd2 = k, y
    cel.append(no(d2, 'D', dentro, C2, y))
    ligs.append(lig(d2, ant, d2))
    k += 1
    yc, ant = yd2 + 32, d2
    for j, (t, x) in enumerate(corpo):
        cel.append(no(k, t, x, C3, yc))
        ligs.append(lig(k, d2, k, 'Sim', saida=(1, 0.5), entrada=(0, 0.5)) if j == 0 else lig(k, ant, k))
        yult, ant, k, yc = yc + 28, k, k + 1, yc + 56 + V
    xv, yv = C3 + 140 + 40, yd2 - 26
    ligs.append(lig(60, ant, d2, saida=(1, 0.5), entrada=(0.5, 0), pontos=[(xv, yult), (xv, yv), (C2, yv)]))
    y = max(yd2 + 120 + 44, yc + 6)
    for j, (t, x) in enumerate(depois):
        cel.append(no(k, t, x, C2, y))
        ligs.append(lig(k, d2, k, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4) if j == 0 else lig(k, ant, k))
        yult, ant, k, y = y + 28, k, k + 1, y + 56 + V
    xe, yv = 30, yd - 30      # volta para a pergunta de fora: passa por baixo do Fim e sobe pela esquerda, sem cruzar setas
    ligs.append(lig(61, ant, 2, saida=(0, 0.5), entrada=(0.5, 0), pontos=[(xe, yult), (xe, yv), (C1, yv)]))
    ant, yf = 2, yd + 120 + 60
    for j, (t, x) in enumerate(list(fim) + [('T', 'Fim')]):
        cel.append(no(k, t, x, C1, yf))
        ligs.append(lig(k, 2, k, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4) if j == 0 else lig(k, ant, k))
        ant, k, yf = k, k + 1, yf + 56 + V
    if nota:
        cel.append(_celula(101, nota, EST_NOTA, 40, max(y, yf) + 6, 1060, 60))
    return _arquivo(titulo, cel + ligs)


PERCORRER = dict(titulo='Exemplo resolvido: mostrar a tabela das cestas (um laço dentro do outro)', inicio='linha = 0', fora='linha < 3?', antes=[],
                 inicio2='coluna = 0', dentro='coluna < 4?', corpo=[('E', 'Mostrar cestas[linha, coluna]'), ('P', 'coluna = coluna + 1')],
                 depois=[('E', 'Mudar de linha na tela'), ('P', 'linha = linha + 1')],
                 nota='O laço de dentro mostra as 4 colunas. Só depois a linha muda. São 3 × 4 = 12 valores.')
LINHAS = dict(titulo='SA3 — Média e alertas de cada prensa (AT05, Parte C)', inicio='maquina = 0', fora='maquina < 3?', antes=[('P', 'soma = 0; alertas = 0')],
              inicio2='hora = 0', dentro='hora < 4?', corpo=[('E', 'Mostrar tabela[maquina, hora]'), ('P', 'soma = soma + tabela[maquina, hora]'), ('P', 'Se for 70 ou mais, alertas soma 1'), ('P', 'hora = hora + 1')],
              depois=[('E', 'Mostrar soma / 4 e alertas'), ('P', 'maquina = maquina + 1')],
              nota='A soma e os alertas voltam a 0 a cada prensa: por isso nascem dentro do laço de fora.')
COLUNAS = dict(titulo='SA3 — Alertas de cada hora (AT05, Parte D)', inicio='totalDeAlertas = 0; hora = 0', fora='hora < 4?', antes=[('P', 'alertasDaHora = 0')],
               inicio2='maquina = 0', dentro='maquina < 3?', corpo=[('P', 'Se tabela[maquina, hora] ≥ 70, alertasDaHora soma 1'), ('P', 'maquina = maquina + 1')],
               depois=[('E', 'Mostrar alertasDaHora'), ('P', 'totalDeAlertas soma alertasDaHora'), ('P', 'hora = hora + 1')], fim=[('E', 'Mostrar totalDeAlertas')],
               nota='Para o total da coluna, os laços trocam de lugar: a hora fica fora e a prensa, dentro.')
ARQUIVOS = {
    ALUNO / 'Exemplo_PercorrerMatriz.drawio': PERCORRER,
    GAB / 'AT05_MediaPorPrensa_fluxograma.drawio': LINHAS,
    GAB / 'AT05_AlertasPorHora_fluxograma.drawio': COLUNAS,
}


def main():
    for caminho, d in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(dois_lacos(**d), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
