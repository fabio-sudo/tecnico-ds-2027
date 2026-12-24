# -*- coding: utf-8 -*-
"""Gera os fluxogramas da Aula 13 de LOG (.drawio): perguntar se o arquivo existe, ler as linhas e guardar cada valor.

Mesmos símbolos e estilos das aulas anteriores. Os textos seguem os programas de codigo_a013.py.
Uso: python drawio_a013.py
"""
from drawio_a001 import EST_NOTA, EST_TITULO, _celula
from drawio_a006 import _arquivo, lig, no
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_013'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
C1, C2 = 240, 640
V = 34


def leitura(titulo, arquivo, corpo, mostrar, nota):
    """corpo: os passos de cada linha do arquivo (o último muda o i). O aviso de arquivo ausente vai direto para o Fim."""
    cel = [_celula(100, titulo, EST_TITULO, 40, 20, 780, 30), no(0, 'T', 'Início', C1, 70), no(1, 'D', f'O arquivo {arquivo} existe?', C1, 160)]
    ligs = [lig(1, 0, 1)]
    cel.append(no(2, 'E', 'Mostrar: arquivo não encontrado', C2, 192))
    ligs.append(lig(2, 1, 2, 'Não', saida=(1, 0.5), entrada=(0, 0.5)))
    y = 160 + 120 + 44
    cel.append(no(3, 'P', 'linhas = as linhas do arquivo', C1, y))
    ligs.append(lig(3, 1, 3, 'Sim', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4))
    y += 56 + V
    cel.append(no(4, 'P', 'i = 1 (a linha 0 é o cabeçalho)', C1, y))
    ligs.append(lig(4, 3, 4))
    y += 56 + 60
    yd = y
    cel.append(no(5, 'D', 'i < quantidade de linhas?', C1, y))
    ligs.append(lig(5, 4, 5))
    k, yc, ant = 6, yd + 32, 5
    for j, t in enumerate(corpo):
        cel.append(no(k, 'P', t, C2, yc))
        ligs.append(lig(k, 5, k, 'Sim', saida=(1, 0.5), entrada=(0, 0.5)) if j == 0 else lig(k, ant, k))
        yult, ant, k, yc = yc + 28, k, k + 1, yc + 56 + V
    xv, yv = C2 + 140 + 26, yd - 26     # volta para a pergunta: sobe pela direita, sem cruzar setas
    ligs.append(lig(60, ant, 5, saida=(1, 0.5), entrada=(0.5, 0), pontos=[(xv, yult), (xv, yv), (C1, yv)]))
    y = yc + 10
    cel.append(no(k, 'E', mostrar, C1, y))
    ligs.append(lig(k, 5, k, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.7))
    y += 56 + V
    fim = k + 1
    cel.append(no(fim, 'T', 'Fim', C1, y))
    ligs.append(lig(fim, k, fim))
    xd = C2 + 140 + 60       # o aviso desce pela direita até o Fim
    ligs.append(lig(61, 2, fim, saida=(1, 0.5), entrada=(1, 0.5), pontos=[(xd, 220), (xd, y + 28)]))
    cel.append(_celula(101, nota, EST_NOTA, 40, y + 80, 780, 60))
    return _arquivo(titulo, cel + ligs)


ARQUIVOS = {
    ALUNO / 'Exemplo_LerPassos.drawio': dict(
        titulo='Exemplo: ler os passos do arquivo do relógio', arquivo='passos.csv',
        corpo=['campos = linha i cortada no ;', 'Converter o dia e os passos', 'Achar a pessoa e guardar o valor', 'i = i + 1'],
        mostrar='Mostrar a tabela dos passos',
        nota='A pergunta vem antes da leitura: se o arquivo faltar, o programa avisa e não para no meio.'),
    GAB / 'AT05_LerColetor_fluxograma.drawio': dict(
        titulo='SA3 — A opção 4 lê o arquivo do coletor (AT05)', arquivo='leituras_turno.csv',
        corpo=['campos = linha i cortada no ;', 'Converter a hora e a temperatura', 'Achar a prensa', 'tabela[maquina, hora - 1] = temperatura', 'i = i + 1'],
        mostrar='Mostrar a tabela do turno',
        nota='A temperatura tem ponto no arquivo: a conversão usa CultureInfo.InvariantCulture.'),
}


def main():
    for caminho, d in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(leitura(**d), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
