# -*- coding: utf-8 -*-
"""Gera os fluxogramas da Aula 8 de LOG (.drawio): o exemplo da revisão (controle do videogame), a solução da AT01 (parada
nos boxes) e a solução da recuperação da SA2 (compressor de ar). Losangos em cascata, como na Aula 7 (drawio_a007.cascata).
Os textos seguem os programas de codigo_a008.py. O fluxograma da P-07 é o da Aula 7: não muda.
Uso: python drawio_a008.py
"""
from drawio_a007 import cascata
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_008'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'

CONTROLE = ('Exemplo resolvido: o controle do videogame (revisão da SA2)',
            [('E', 'Ler a bateria'), ('E', 'Ler o sinal')],
            [('bateria fora de 0 a 100 OU sinal fora de 0 a 100?', 'Mostrar "Leitura inválida: confira o controle."'),
             ('bateria ≤ 5 OU sinal ≤ 10?', 'Mostrar "SEM JOGO: carregue ou chegue mais perto."'),
             ('bateria ≤ 20 OU sinal ≤ 40?', 'Mostrar "ALERTA: salve o jogo."')],
            'Mostrar "PRONTO: pode jogar."')
BOXES = ('AT01 — A parada nos boxes (fluxograma do código)',
         [('E', 'Ler o desgaste dos pneus'), ('E', 'Ler o combustível')],
         [('desgaste fora de 0 a 100 OU combustível fora de 0 a 100?', 'Mostrar "Leitura inválida: confira o painel."'),
          ('desgaste ≥ 90 OU combustível ≤ 5?', 'Mostrar "BOX AGORA"'),
          ('desgaste ≥ 70 OU combustível ≤ 20?', 'Mostrar "PREPARE A PARADA"')],
         'Mostrar "SIGA NA PISTA"')
COMPRESSOR = ('Recuperação da SA2 — Compressor CP-02: recusa e três faixas (solução)',
              [('E', 'Mostrar o cabeçalho do CP-02'), ('E', 'Ler a pressão'), ('E', 'Ler a temperatura')],
              [('pressão fora de 0 a 16 OU temperatura fora de 0 a 150?', 'Mostrar "Leitura inválida: confira o sensor."'),
               ('pressão ≥ 10 OU temperatura ≥ 100?', 'Mostrar "Faixa: CRÍTICO"'),
               ('pressão ≥ 8 OU temperatura ≥ 80?', 'Mostrar "Faixa: ATENÇÃO"')],
              'Mostrar "Faixa: NORMAL"')

ARQUIVOS = {
    ALUNO / 'Exemplo_ControleDoVideogame.drawio': lambda: cascata(*CONTROLE, nota=(
        'Primeiro a recusa, depois a situação mais grave, depois a mais leve. Cada losango só é perguntado quando o de '
        'cima deu Não.')),
    GAB / 'AT01_ParadaNosBoxes_fluxograma.drawio': lambda: cascata(*BOXES),
    GAB / 'Recuperacao_Compressor_solucao.drawio': lambda: cascata(*COMPRESSOR),
}


def main():
    for caminho, fazer in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(fazer(), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
