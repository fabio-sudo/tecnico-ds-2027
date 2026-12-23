# -*- coding: utf-8 -*-
"""Gera os fluxogramas da Aula 10 de LOG (.drawio): o laço com contagem (for) é o mesmo losango com a seta que volta da
Aula 9; a novidade é a caixa da mudança (somar 1), o último passo de dentro do laço.
Os textos seguem os programas de codigo_a010.py.
Uso: python drawio_a010.py
"""
from drawio_a009 import laco
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_010'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'

AQUEC = ('Exemplo resolvido: as voltas do aquecimento', [('P', 'volta = 1')], 'volta ≤ 5?',
         [('E', 'Mostrar o número da volta'), ('P', 'volta = volta + 1')], [('E', 'Mostrar "Aquecimento completo!"')])
LARGADA = ('AT01 — A contagem da largada', [('P', 'segundo = 5')], 'segundo ≥ 1?',
           [('E', 'Mostrar o segundo'), ('P', 'segundo = segundo - 1')], [('E', 'Mostrar "LARGOU!"')])
CRAQUE = ('Exemplo resolvido: os gols do craque em 4 jogos (contador e acumulador)',
          [('P', 'jogosComGol = 0'), ('P', 'total = 0'), ('P', 'jogo = 1')], 'jogo ≤ 4?',
          [('E', 'Ler os gols do jogo'), ('P', 'Se fez gol, jogosComGol soma 1'), ('P', 'total = total + gols'),
           ('P', 'jogo = jogo + 1')], [('E', 'Mostrar jogosComGol e total')])
CAMP = ('AT03 — O campeonato (fluxograma do código)',
        [('P', 'vitorias = 0'), ('P', 'total = 0'), ('P', 'jogo = 1')], 'jogo ≤ 4?',
        [('E', 'Ler os nossos gols e os gols deles'), ('P', 'Se venceu, vitorias soma 1'), ('P', 'total = total + nossos'),
         ('P', 'jogo = jogo + 1')], [('P', 'media = total / 4.0'), ('E', 'Mostrar vitórias, gols e média')])
REGISTRAR = ('SA3 — A opção 1, Registrar leituras (fluxograma do código da AT05)',
             [('P', 'soma = 0; maxima = 0; minima = 150'), ('E', 'Ler a quantidade de leituras'), ('P', 'leitura = 1')],
             'leitura ≤ quantidade?',
             [('E', 'Ler a temperatura, até ela servir'), ('P', 'soma = soma + temperatura'),
              ('P', 'Comparar com maxima e minima'), ('P', 'leitura = leitura + 1')],
             [('E', 'Mostrar "Leituras registradas."')])

ARQUIVOS = {
    ALUNO / 'Exemplo_Aquecimento.drawio': lambda: laco(*AQUEC, nota=(
        'O fluxograma é o mesmo para o while e para o for. A última caixa de dentro do laço faz a conta que muda a '
        'variável da pergunta.')),
    ALUNO / 'Exemplo_GolsDoCraque.drawio': lambda: laco(*CRAQUE, nota=(
        'O passo "Se fez gol, jogosComGol soma 1" resume um if. O contador e o acumulador começam antes do laço, porque '
        'o programa precisa lembrar deles de uma volta para outra.')),
    ALUNO / 'AT01_ContagemDaLargada.drawio': lambda: laco(*LARGADA, setas=False, nota=(
        'Ligue as caixas com setas. Escreva Sim e Não nas duas saídas do losango. A seta que volta sai do último passo.')),
    GAB / 'AT01_ContagemDaLargada_solucao.drawio': lambda: laco(*LARGADA),
    GAB / 'AT03_Campeonato_fluxograma.drawio': lambda: laco(*CAMP, nota='O passo "Se venceu, vitorias soma 1" resume o if que já estava no programa.'),
    GAB / 'AT05_RegistrarLeituras_fluxograma.drawio': lambda: laco(*REGISTRAR, nota=(
        'O passo "Ler a temperatura, até ela servir" resume o while da recusa. O passo "Comparar com maxima e minima" '
        'resume os dois if.')),
}


def main():
    for caminho, fazer in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(fazer(), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
