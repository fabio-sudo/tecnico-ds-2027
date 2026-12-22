# -*- coding: utf-8 -*-
"""Dados fictícios da LOG-SA1 (Metalúrgica Horizonte): constantes do turno, casos da ficha e cálculo dos indicadores.

Fonte única para os gabaritos das aulas 1 a 4 e para conferir o programa de demonstração em C#.
Todos os valores são fictícios, criados para fins didáticos.
"""
DURACAO_TURNO_MIN = 480     # turno de 8 h de tempo programado (constante da SA1)
META_POR_HORA = 120         # peças boas por hora (constante da SA1)

# Casos da ficha do turno: (id, turno, produzidas, refugadas, minutos de parada, uso)
CASOS = [
    ('Caso 1', 'Turno A', 900, 27, 45, 'Aula 1: ficha do desafio'),
    ('Caso 2', 'Turno B', 1000, 50, 0, 'Aula 4: caso de teste'),
    ('Caso 3', 'Turno C', 410, 41, 240, 'Aula 4: caso de teste'),
]
# Valores que o líder anotou à mão no Caso 1 (um deles está errado de propósito: não descontou a parada).
# Turno de demonstração (abertura da Aula 1). Não é o turno A: os valores do turno A são a resposta do desafio
# AT05 e não podem aparecer antes dele.
CASO_DEMO = ('Demonstração', 'Turno de demonstração', 800, 16, 30, 'Aula 1: abertura (E1, slide 8)')

# Aula 1 (v0.2, simplificada): só a conta das peças boas. O líder anotou 927 porque somou em vez de subtrair.
FICHA_AULA1 = {'turno': 'A', 'produzidas': 900, 'refugadas': 27, 'boas_anotada_lider': 927}

LIDER_CASO1 = {'liquida': 873, 'refugo_pct': 3.0, 'por_hora': 109.1, 'meta_pct': 90.9}

# Exemplo da demonstração (aula 1): tempo para produzir um lote
LOTE = {'pecas': 1200, 'pecas_por_golpe': 2, 'golpes_por_min': 20}


def indicadores(produzidas, refugadas, parada_min):
    liquida = produzidas - refugadas
    refugo_pct = refugadas / produzidas * 100
    horas_efetivas = (DURACAO_TURNO_MIN - parada_min) / 60
    por_hora = liquida / horas_efetivas
    meta_turno = META_POR_HORA * DURACAO_TURNO_MIN / 60
    meta_pct = liquida / meta_turno * 100
    return {'liquida': liquida, 'refugo_pct': refugo_pct, 'horas_efetivas': horas_efetivas,
            'por_hora': por_hora, 'meta_turno': meta_turno, 'meta_pct': meta_pct}


if __name__ == '__main__':
    for c in CASOS:
        r = indicadores(*c[2:5])
        print(c[0], c[1], {k: round(v, 4) for k, v in r.items()})
    g = LOTE['pecas'] / LOTE['pecas_por_golpe']
    print('lote: golpes', g, 'min', g / LOTE['golpes_por_min'], 'h', g / LOTE['golpes_por_min'] / 60)
    print('lider errou por_hora: 873/8 =', 873 / 8)
