# -*- coding: utf-8 -*-
"""Parâmetros do calendário e alocação dos encontros (simulação — sem calendário escolar oficial).

O briefing (seção 10) pede: "Se o calendário ainda não estiver disponível, produza inicialmente um cronograma
sequencial por aula e carga horária, deixando as datas pendentes de confirmação." Por isso cada encontro tem:
  - DataPrevista: vazia até o calendário oficial ser recebido;
  - DataSimulada: data calculada por esta simulação (grade semanal hipotética, feriados nacionais e estaduais).
Nenhuma data daqui é oficial.
"""
from datetime import date, timedelta

# Feriados e pontos facultativos que caem em dias úteis no período 2027-2028 (dia da semana conferido).
# (data, descrição, tipo, fundamento, situação)
NAO_LETIVOS = [
    (date(2027, 2, 8), 'Carnaval (segunda-feira)', 'Ponto facultativo', 'Calendário da unidade', 'Confirmar'),
    (date(2027, 2, 9), 'Carnaval (terça-feira)', 'Ponto facultativo', 'Calendário da unidade', 'Confirmar'),
    (date(2027, 3, 26), 'Sexta-feira Santa', 'Feriado religioso', 'Lei 9.093/1995', 'Confirmar'),
    (date(2027, 4, 21), 'Tiradentes', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)', 'Confirmar'),
    (date(2027, 5, 27), 'Corpus Christi', 'Ponto facultativo / feriado municipal',
     'Lei 9.093/1995 e lei municipal', 'Confirmar'),
    (date(2027, 7, 9), 'Revolução Constitucionalista', 'Feriado estadual (SP)', 'Lei estadual 9.497/1997',
     'Confirmar'),
    (date(2027, 9, 7), 'Independência do Brasil', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)',
     'Confirmar'),
    (date(2027, 10, 12), 'Nossa Senhora Aparecida', 'Feriado nacional', 'Lei 6.802/1980', 'Confirmar'),
    (date(2027, 11, 2), 'Finados', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)', 'Confirmar'),
    (date(2027, 11, 15), 'Proclamação da República', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)',
     'Confirmar'),
    (date(2028, 2, 28), 'Carnaval (segunda-feira)', 'Ponto facultativo', 'Calendário da unidade', 'Confirmar'),
    (date(2028, 2, 29), 'Carnaval (terça-feira)', 'Ponto facultativo', 'Calendário da unidade', 'Confirmar'),
    (date(2028, 4, 14), 'Sexta-feira Santa', 'Feriado religioso', 'Lei 9.093/1995', 'Confirmar'),
    (date(2028, 4, 21), 'Tiradentes', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)', 'Confirmar'),
    (date(2028, 5, 1), 'Dia do Trabalho', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)', 'Confirmar'),
    (date(2028, 6, 15), 'Corpus Christi', 'Ponto facultativo / feriado municipal',
     'Lei 9.093/1995 e lei municipal', 'Confirmar'),
    (date(2028, 9, 7), 'Independência do Brasil', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)',
     'Confirmar'),
    (date(2028, 10, 12), 'Nossa Senhora Aparecida', 'Feriado nacional', 'Lei 6.802/1980', 'Confirmar'),
    (date(2028, 11, 2), 'Finados', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)', 'Confirmar'),
    (date(2028, 11, 15), 'Proclamação da República', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)',
     'Confirmar'),
    (date(2028, 11, 20), 'Dia Nacional de Zumbi e da Consciência Negra', 'Feriado nacional', 'Lei 14.759/2023',
     'Confirmar'),
    (date(2028, 12, 25), 'Natal', 'Feriado nacional', 'Lei 662/1949 (red. Lei 10.607/2002)', 'Confirmar'),
]
# Datas que caem em fim de semana no período e não afetam a simulação (registradas para conferência).
NAO_LETIVOS_FIM_DE_SEMANA = [
    (date(2027, 5, 1), 'Dia do Trabalho (sábado)'),
    (date(2027, 11, 20), 'Dia Nacional de Zumbi e da Consciência Negra (sábado)'),
    (date(2027, 12, 25), 'Natal (sábado)'),
    (date(2028, 7, 9), 'Revolução Constitucionalista (domingo)'),
]
PENDENTES_CALENDARIO = [
    'Calendário escolar oficial da turma (início, término, férias e recessos)',
    'Feriados municipais de Sertãozinho e da unidade',
    'Horário e duração real dos encontros; intervalo',
    'Eventos institucionais, semanas de avaliação e reposições',
    'Quarta-feira de Cinzas (10/02/2027 e 01/03/2028): ponto facultativo até 14 h, conforme o horário da turma',
]

DIAS = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta']

# Variante principal: 3 semestres (PC p. 23). 100 encontros de 225 min por semestre (375 h presenciais).
# Grade semanal proposta: cada dia da semana tem 20 encontros por semestre, em blocos (UC, quantidade).
VARIANTE_3S = {
    'codigo': '3S', 'nome': 'Três semestres (PC p. 23)', 'situacao': 'Definida pelo docente em 15/12/2026', 'duracao_min': 225, 'intervalo_min': 15,
    'semestres': {
        1: {'inicio': date(2027, 2, 1), 'grade': {
            0: [('LOG', 20)], 1: [('SO', 20)], 2: [('RED', 20)], 3: [('REQ', 16), ('BE', 4)],
            4: [('MAR', 12), ('BE', 8)]}},
        2: {'inicio': date(2027, 8, 2), 'grade': {
            0: [('BE', 20)], 1: [('BD', 20)], 2: [('BE', 20)], 3: [('FE', 20)], 4: [('MAR', 8), ('PRJ', 12)]}},
        3: {'inicio': date(2028, 2, 1), 'grade': {
            0: [('MOB', 20)], 1: [('IOT', 20)], 2: [('MOB', 12), ('TST', 8)], 3: [('FE', 16), ('TST', 4)],
            4: [('PRJ', 20)]}},
    },
}
# Variante alternativa: 4 semestres (PC p. 24). 100 encontros de 180 min por semestre (300 h).
VARIANTE_4S = {
    'codigo': '4S', 'nome': 'Quatro semestres (PC p. 24)', 'situacao': 'Alternativa não adotada (referência)', 'duracao_min': 180, 'intervalo_min': 15,
    'semestres': {
        1: {'inicio': date(2027, 2, 1), 'grade': {
            0: [('LOG', 20)], 1: [('SO', 20)], 2: [('RED', 20)], 3: [('REQ', 20)],
            4: [('SO', 10), ('LOG', 5), ('RED', 5)]}},
        2: {'inicio': date(2027, 8, 2), 'grade': {
            0: [('BE', 20)], 1: [('BD', 20)], 2: [('MAR', 20)], 3: [('BE', 15), ('PRJ', 5)],
            4: [('PRJ', 10), ('BD', 5), ('MAR', 5)]}},
        3: {'inicio': date(2028, 2, 1), 'grade': {
            0: [('BE', 20)], 1: [('FE', 20)], 2: [('MOB', 20)], 3: [('BE', 20)], 4: [('PRJ', 15), ('FE', 5)]}},
        4: {'inicio': date(2028, 8, 1), 'grade': {
            0: [('IOT', 20)], 1: [('FE', 20)], 2: [('MOB', 20)], 3: [('TST', 15), ('IOT', 5)],
            4: [('PRJ', 15), ('FE', 5)]}},
    },
}


def dias_nao_letivos():
    return {d: desc for d, desc, *_ in NAO_LETIVOS}


def alocar(variante, presenciais):
    """Distribui os encontros presenciais de um semestre pelos dias letivos simulados.

    presenciais: {semestre: {sigla: quantidade de encontros}}.
    Regra: percorre os dias úteis a partir do início, pula os não letivos e usa o primeiro bloco do dia da
    semana que ainda tem saldo. Se o dia não tiver bloco com saldo (o dia da semana já completou a sua cota),
    o encontro vai para a UC com mais encontros pendentes no semestre e é marcado como "Realocado".
    Retorna {semestre: [(data, sigla, realocado)]}.
    """
    feriados = dias_nao_letivos()
    resultado = {}
    for sem, cfg in variante['semestres'].items():
        pend = dict(presenciais[sem])
        cota = {dia: [[s, q] for s, q in blocos] for dia, blocos in cfg['grade'].items()}
        # A grade precisa fechar com o quadro: soma das cotas por UC = encontros do quadro.
        soma = {}
        for blocos in cfg['grade'].values():
            for s, q in blocos:
                soma[s] = soma.get(s, 0) + q
        assert soma == pend, f'{variante["codigo"]} S{sem}: grade {soma} difere do quadro {pend}'
        d, lista = cfg['inicio'], []
        while sum(pend.values()) > 0:
            if d.weekday() < 5 and d not in feriados:
                escolhido, realocado = None, False
                for bloco in cota[d.weekday()]:
                    if bloco[1] > 0 and pend[bloco[0]] > 0:
                        escolhido = bloco[0]
                        bloco[1] -= 1
                        break
                if escolhido is None:
                    ordem = list(presenciais[sem])
                    escolhido = max(pend, key=lambda s: (pend[s], -ordem.index(s)))
                    realocado = True
                pend[escolhido] -= 1
                lista.append((d, escolhido, realocado))
            d += timedelta(days=1)
        resultado[sem] = lista
    return resultado


def semana_letiva(inicio, d):
    """Semana letiva contada a partir da segunda-feira da semana de início (semana 1)."""
    seg = inicio - timedelta(days=inicio.weekday())
    return (d - seg).days // 7 + 1
