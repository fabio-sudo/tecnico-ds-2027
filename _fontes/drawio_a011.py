# -*- coding: utf-8 -*-
"""Gera os fluxogramas da Aula 11 de LOG (.drawio): percorrer um vetor é o laço com contagem da Aula 10, agora de 0 até antes
do tamanho. Os textos seguem os programas de codigo_a011.py.
Uso: python drawio_a011.py
"""
from drawio_a009 import laco
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_011'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'

PERCORRER = ('Exemplo resolvido: mostrar todos os armários do vetor', [('P', 'i = 0')], 'i < 5?',
             [('E', 'Mostrar camisas[i]'), ('P', 'i = i + 1')], [])
RANKING = ('AT04 — O ranking da rodada (fluxograma do código)',
           [('P', 'recorde = 0; melhorPartida = 1; partidasBoas = 0'), ('P', 'i = 0')], 'i < 5?',
           [('E', 'Mostrar pontos[i]'), ('P', 'Se pontos[i] > recorde, guardar o recorde e a partida'),
            ('P', 'Se pontos[i] ≥ 2000, partidasBoas soma 1'), ('P', 'i = i + 1')],
           [('E', 'Mostrar recorde, melhorPartida e partidasBoas')])
RESUMO = ('SA3 — A opção 2, Ver resumo do turno (fluxograma do código da AT05)',
          [('P', 'soma = 0; maxima = 0; minima = 150; alertas = 0'), ('P', 'i = 0')], 'i < quantidade?',
          [('P', 'soma = soma + temperaturas[i]'), ('P', 'Comparar temperaturas[i] com maxima e minima'),
           ('P', 'Se temperaturas[i] ≥ 70, alertas soma 1'), ('P', 'i = i + 1')],
          [('P', 'media = soma / quantidade'), ('E', 'Mostrar o resumo do turno')])

ARQUIVOS = {
    ALUNO / 'Exemplo_PercorrerVetor.drawio': lambda: laco(*PERCORRER, nota=(
        'O vetor tem 5 posições: 0, 1, 2, 3 e 4. O laço começa em 0 e para quando i chega a 5, que não existe no vetor.')),
    GAB / 'AT04_RankingDaRodada_fluxograma.drawio': lambda: laco(*RANKING, nota=(
        'Os passos que começam com "Se" resumem os dois if. A partida guardada é i + 1, porque a posição 0 é a partida 1.')),
    GAB / 'AT05_ResumoDoTurno_fluxograma.drawio': lambda: laco(*RESUMO, nota=(
        'Os passos "Comparar..." e "Se..." resumem os if. As leituras já estão no vetor: esta opção não pergunta nada.')),
}


def main():
    for caminho, fazer in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(fazer(), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
