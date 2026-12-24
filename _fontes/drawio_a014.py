# -*- coding: utf-8 -*-
"""Gera os fluxogramas da Aula 14 de LOG (.drawio): a pergunta antes da conversão e a linha com defeito.

Mesmos símbolos e estilos das aulas anteriores. Os textos seguem os programas de codigo_a014.py.
Uso: python drawio_a014.py
"""
from drawio_a001 import EST_NOTA, EST_TITULO, _celula
from drawio_a006 import _arquivo, lig, no
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_014'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
C1, C2, C3 = 200, 560, 920
V = 34


def linhas_com_defeito(titulo, pergunta, sim, nao, depois, nota):
    """Coluna 1: o caminho do programa. Coluna 2: a linha boa. Coluna 3: a linha com defeito. As duas voltam para o i + 1."""
    cel = [_celula(100, titulo, EST_TITULO, 40, 20, 1000, 30), no(0, 'T', 'Início', C1, 70), no(1, 'P', 'linhas = as linhas do arquivo', C1, 160),
           no(2, 'P', 'i = 1 (a linha 0 é o cabeçalho)', C1, 160 + 56 + V)]
    ligs = [lig(1, 0, 1), lig(2, 1, 2)]
    yd = 160 + 2 * 56 + V + 60
    cel.append(no(3, 'D', 'i < quantidade de linhas?', C1, yd))
    ligs.append(lig(3, 2, 3))
    cel.append(no(4, 'P', 'campos = linha i cortada no ;', C2, yd + 32))
    ligs.append(lig(4, 3, 4, 'Sim', saida=(1, 0.5), entrada=(0, 0.5)))
    y2 = yd + 32 + 56 + V
    cel.append(no(5, 'D', pergunta, C2, y2))
    ligs.append(lig(5, 4, 5))
    k, y = 6, y2 + 120 + 44
    for j, t in enumerate(sim):
        cel.append(no(k, 'P', t, C2, y))
        ligs.append(lig(k, 5 if j == 0 else k - 1, k, 'Sim' if j == 0 else '', **(dict(saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4) if j == 0 else {})))
        k, y = k + 1, y + 56 + V
    ult, yi = k - 1, y
    cel.append(no(k, 'P', 'i = i + 1', C2, yi))
    ligs.append(lig(k, ult, k))
    fim_i, k = k, k + 1
    yn = y2 + 32
    for j, (f, t) in enumerate(nao):
        cel.append(no(k, f, t, C3, yn))
        ligs.append(lig(k, 5 if j == 0 else k - 1, k, 'Não' if j == 0 else '', **(dict(saida=(1, 0.5), entrada=(0, 0.5)) if j == 0 else {})))
        k, yn = k + 1, yn + 56 + V
    ligs.append(lig(60, k - 1, fim_i, saida=(0.5, 1), entrada=(1, 0.5), pontos=[(C3, yi + 28)]))
    xv = C3 + 140 + 40        # a volta: sai por baixo, sobe pela direita e entra por cima da pergunta, sem cruzar setas
    ligs.append(lig(61, fim_i, 3, saida=(0.5, 1), entrada=(0.5, 0), pontos=[(C2, yi + 84), (xv, yi + 84), (xv, yd - 26), (C1, yd - 26)]))
    y = yd + 120 + 44
    ant = 3
    for j, (f, t) in enumerate(depois):
        cel.append(no(k, f, t, C1, y))
        ligs.append(lig(k, ant, k, 'Não' if j == 0 else '', **(dict(saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4) if j == 0 else {})))
        ant, k, y = k, k + 1, y + 56 + V
    cel.append(no(k, 'T', 'Fim', C1, y))
    ligs.append(lig(k, ant, k))
    cel.append(_celula(101, nota, EST_NOTA, 40, max(y + 80, yi + 108), 1080, 40))
    return _arquivo(titulo, cel + ligs)


ARQUIVOS = {
    ALUNO / 'Exemplo_LinhaComDefeito.drawio': dict(
        titulo='Exemplo: ler os passos e avisar a linha com defeito', pergunta='O valor vira número?',
        sim=['Achar a pessoa', 'Guardar os passos'],
        nao=[('E', 'Mostrar: linha ignorada'), ('P', 'ignoradas = ignoradas + 1')],
        depois=[('P', 'Montar o relatório'), ('E', 'Mostrar o relatório'), ('E', 'Gravar o relatório')],
        nota='A pergunta vem antes da conversão: a linha com defeito é avisada e contada, e o programa segue para a próxima.'),
    GAB / 'AT05_RelatorioDoTurno_fluxograma.drawio': dict(
        titulo='SA3 — A opção 4 lê, avisa e grava o relatório (AT05)', pergunta='A temperatura vira número?',
        sim=['Achar a prensa', 'tabela[maquina, hora - 1] = temperatura'],
        nao=[('E', 'Mostrar: linha ignorada'), ('P', 'ignoradas = ignoradas + 1')],
        depois=[('P', 'Montar as linhas do relatório'), ('E', 'Mostrar o relatório'), ('E', 'Gravar relatorio_turno.txt')],
        nota='Antes do início deste caminho, o programa já perguntou se o arquivo existe (Aula 13).'),
}


def main():
    for caminho, d in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(linhas_com_defeito(**d), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
