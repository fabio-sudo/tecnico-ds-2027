# -*- coding: utf-8 -*-
"""Gera os fluxogramas com decisão encadeada da Aula 7 de LOG (.drawio): exemplos resolvidos e a solução da AT05.

Decisão encadeada (else if) no fluxograma: os losangos ficam em cascata, um embaixo do outro. A saída Não de um
losango leva à pergunta seguinte; a saída Sim leva à mensagem daquele caminho, à direita. Todos os caminhos se juntam
no Fim. Mesmos símbolos e estilos das Aulas 1, 2 e 6 (LOG-CB04, PC p. 29; critério LOG-SA2-CR03: saídas rotuladas e a
mesma ordem dos testes do código). Os textos seguem os programas de codigo_a007.py.
Uso: python drawio_a007.py
"""
from drawio_a001 import EST_NOTA, EST_TITULO, _celula
from drawio_a006 import CX, TAM, _arquivo, lig, no, largura_de
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_007'
ALUNO = AULA / 'Atividades' / 'drawio'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'

SIM_ESQ = 560      # borda esquerda das caixas do "Sim"
DEC_LARGO = (460, 160)


def cascata(titulo, antes, perguntas, ultima, nota=None):
    """antes: [(tipo, texto)] depois do Início; perguntas: [(pergunta, saída do Sim)], na ordem do código;
    ultima: a saída do último Não (o else). Os Sim vão para a direita; uma linha à direita junta todos no Fim."""
    cel, y, k = [_celula(100, titulo, EST_TITULO, 40, 20, 1000, 30)], 70, 0
    for tipo, txt in [('T', 'Início')] + list(antes):
        cel.append(no(k, tipo, txt, CX, y))
        if k:
            cel.append(lig(k, k - 1, k))
        y += TAM[tipo][1] + 34
        k += 1
    sims = []
    maior = max(DEC_LARGO[0] if len(p) > 40 else TAM['D'][0] for p, _ in perguntas)
    esq = max(SIM_ESQ, CX + maior / 2 + 80)   # as caixas do Sim, alinhadas, depois do losango mais largo
    for j, (pergunta, sim) in enumerate(perguntas):
        larga = len(pergunta) > 40
        w, h = DEC_LARGO if larga else TAM['D']
        d = k
        cel.append(no(d, 'D', pergunta, CX, y, largura=w).replace(f'height="{TAM["D"][1]}"', f'height="{h}"')
                   if larga else no(d, 'D', pergunta, CX, y))
        if j == 0:
            cel.append(lig(d, d - 1, d))
        else:
            cel.append(lig(d, d - 2, d, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4))   # do losango anterior
        cy = y + h / 2
        ws = largura_de('E', sim)
        s = d + 1
        cel.append(no(s, 'E', sim, esq + ws / 2, cy - TAM['E'][1] / 2))
        cel.append(lig(s, d, s, 'Sim', saida=(1, 0.5), entrada=(0, 0.5)))
        sims.append((s, cy, esq + ws))
        y += h + 40
        k += 2
    ult = k
    cel.append(no(ult, 'E', ultima, CX, y))
    cel.append(lig(ult, k - 2, ult, 'Não', saida=(0.5, 1), entrada=(0.5, 0), pos=-0.4))
    y += TAM['E'][1] + 40
    fim = ult + 1
    cel.append(no(fim, 'T', 'Fim', CX, y))
    cel.append(lig(fim, ult, fim))
    yf = y + TAM['T'][1] / 2
    xbus = max(x for _, _, x in sims) + 40
    for n, (s, cy, _) in enumerate(sims):
        cel.append(lig(60 + n, s, fim, saida=(1, 0.5), entrada=(1, 0.5), pontos=[(xbus, cy), (xbus, yf)]))
    y += TAM['T'][1] + 30
    if nota:
        cel.append(_celula(101, nota, EST_NOTA, 40, y, 1000, 60))
    return _arquivo(titulo, cel)


BARRA = ('Exemplo resolvido: a barra de energia completa (decisão encadeada)', [('E', 'Ler a energia')],
         [('energia ≤ 0?', 'Mostrar "FIM DE JOGO"'), ('energia ≤ 25?', 'Mostrar "Barra: PERIGO (vermelha)"')],
         'Mostrar "Barra: OK (verde)"')
PARTIDA = ('Exemplo resolvido: o resultado da partida (futsal)',
           [('E', 'Ler os gols do nosso time'), ('E', 'Ler os gols do adversário')],
           [('gols do time > gols do adversário?', 'Mostrar "VITÓRIA: +3 pontos"'),
            ('gols do time = gols do adversário?', 'Mostrar "EMPATE: +1 ponto"')],
           'Mostrar "DERROTA: 0 pontos"')
NIVEL = ('AT02 — O nível do jogador (fluxograma do código)', [('E', 'Ler o XP')],
         [('xp ≥ 1000?', 'Mostrar "Nível: OURO"'), ('xp ≥ 500?', 'Mostrar "Nível: PRATA"'),
          ('xp ≥ 100?', 'Mostrar "Nível: BRONZE"')], 'Mostrar "Nível: INICIANTE"')
P07 = ('SA2 — Prensa P-07: recusa e três faixas (solução da AT05, Aula 7)',
       [('E', 'Mostrar o cabeçalho da P-07'), ('E', 'Ler a temperatura do óleo'), ('E', 'Ler a vibração')],
       [('temperatura fora de 0 a 150 OU vibração fora de 0 a 50?',
         'Mostrar "Leitura inválida: confira o sensor."'),
        ('temperatura ≥ 85 OU vibração ≥ 11?', 'Mostrar "Faixa: CRÍTICO"'),
        ('temperatura ≥ 70 OU vibração ≥ 7?', 'Mostrar "Faixa: ATENÇÃO"')],
       'Mostrar "Faixa: NORMAL"')

ARQUIVOS = {
    ALUNO / 'Exemplo_BarraCompleta.drawio': lambda: cascata(*BARRA, nota=(
        'A pergunta da situação mais grave vem primeiro. O segundo losango só é perguntado quando o primeiro deu Não: '
        'é o else if.')),
    ALUNO / 'Exemplo_ResultadoDaPartida.drawio': lambda: cascata(*PARTIDA),
    GAB / 'AT02_NivelDoJogador_fluxograma.drawio': lambda: cascata(*NIVEL),
    GAB / 'AT05_P07_TresFaixas_solucao.drawio': lambda: cascata(*P07, nota=(
        'A recusa é a primeira pergunta: uma leitura impossível (500 °C) não pode virar CRÍTICO. Depois, a faixa mais '
        'grave (CRÍTICO) vem antes da ATENÇÃO. Faixa do sensor: dado didático, fictício.')),
}


def main():
    for caminho, fazer in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(fazer(), encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
