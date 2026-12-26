# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 10 de Programação Back-End (consultas na lista com LINQ; Etapa 4 da SA2) e testa tudo.

Sequência: três perguntas e três foreach (AT01); as cartas do campeonato, sem computador (AT02); quem passou do limite, exemplo resolvido; as
mesmas 12 cartas no programa (AT03); os montes, só o que interessa e a classe de dentro (AT04, no mesmo projeto, com o exemplo da súmula);
os cartões do supervisor, em dupla, na oficina (AT05); a biblioteca de jogos, para responder sozinho (AT06).

Regras únicas da aula: a seta faz a mesma pergunta para cada item da lista; consulta que devolve uma lista termina com ToList(); var só
aparece quando o nome do tipo é comprido demais (o monte do GroupBy) ou não existe (o tipo anônimo).

Uso: python codigo_be_a010.py                    gera os arquivos
     python codigo_be_a010.py testar NOME...     refaz só os programas indicados
     python codigo_be_a010.py testar             compila e executa tudo em build/be_a010 e refaz o roteiro do Git
"""
import re
import shutil
import subprocess
import sys

import codigo_a009 as cg9
import codigo_be_a005 as c5
import codigo_be_a009 as c9
import codigo_be_base as base
from codigo_be_a001 import UC
from codigo_be_a004 import SOLUCAO, com_using, gaveta, mude, renomeie

AULA = UC / 'Aula_010'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a010'

# ---------------------------------------------------------------- as 12 cartas: a mesma lista em papel e no programa (dados fictícios)
JOGADORES = (('Bia', 'Azul', 7, 1), ('Caio', 'Azul', 0, 0), ('Duda', 'Azul', 2, 5), ('Rafa', 'Azul', 4, 2),
             ('Iara', 'Verde', 5, 1), ('Téo', 'Verde', 1, 3), ('Lia', 'Verde', 3, 0), ('Zeca', 'Verde', 0, 2),
             ('Nina', 'Laranja', 6, 2), ('Otto', 'Laranja', 2, 4), ('Gil', 'Laranja', 3, 1), ('Mel', 'Laranja', 1, 0))
JOGADOR = '''class Jogador
{
    public string Nome { get; private set; }
    public string Time { get; private set; }
    public int Gols { get; private set; }
    public int Faltas { get; private set; }

    public Jogador(string nome, string time, int gols, int faltas)
    {
        Nome = nome;
        Time = time;
        Gols = gols;
        Faltas = faltas;
    }
}
'''
_lista = lambda nome, quem: f'List<Jogador> {nome} = new List<Jogador>();\n' + ''.join(f'{nome}.Add(new Jogador("{n}", "{t}", {g}, {f}));\n' for n, t, g, f in quem)

# ---------------------------------------------------------------- AT01 — três perguntas, três foreach (retomada)
_P1 = 'AT01_TresPerguntas'
AT01 = {'Program.cs': com_using(_P1, '''// AT01 - Três perguntas, três foreach
// O último número é o de faltas. Hoje ele não entra na conta.

''' + _lista('time', JOGADORES[:4]) + '''
// Bloco A
foreach (Jogador jogador in time)
{
    if (jogador.Gols > 3)
    {
        Console.WriteLine($"A: {jogador.Nome}");
    }
}

// Bloco B
int b = 0;

foreach (Jogador jogador in time)
{
    if (jogador.Gols == 0)
    {
        b = b + 1;
    }
}

Console.WriteLine($"B: {b}");

// Bloco C
int c = 0;

foreach (Jogador jogador in time)
{
    c = c + jogador.Gols;
}

Console.WriteLine($"C: {c}");
''', 'Jogadores'), 'Jogadores/Jogador.cs': gaveta(_P1, 'Jogadores', JOGADOR)}

# ---------------------------------------------------------------- exemplo resolvido — quem passou do limite?
_PQ = 'Exemplo_QuemPassouDoLimite'
PRENSA_Q = '''class Prensa
{
    public string Nome { get; private set; }
    public int Limite { get; private set; }    // em °C
    public int Leitura { get; private set; }   // em °C
    public int Ano { get; private set; }

    public Prensa(string nome, int limite, int leitura, int ano)
    {
        Nome = nome;
        Limite = limite;
        Leitura = leitura;
        Ano = ano;
    }

    public int CalcularExcesso()
    {
        return Leitura - Limite;
    }
}
'''
EXEMPLO_LIMITE = {'Program.cs': com_using(_PQ, '''// Exemplo: a mesma pergunta, com foreach e com LINQ

List<Prensa> prensas = new List<Prensa>();
prensas.Add(new Prensa("PRENSA-02", 80, 86, 2015));
prensas.Add(new Prensa("PRENSA-05", 95, 31, 2019));
prensas.Add(new Prensa("PRENSA-08", 70, 90, 2012));
prensas.Add(new Prensa("PRENSA-11", 85, 88, 2021));
prensas.Add(new Prensa("PRENSA-12", 75, 75, 2023));

// 1. Quais passaram do limite? Do jeito que a gente já sabia
List<Prensa> acima = new List<Prensa>();

foreach (Prensa prensa in prensas)
{
    if (prensa.Leitura > prensa.Limite)
    {
        acima.Add(prensa);
    }
}

Console.WriteLine($"Com foreach: {acima.Count} acima do limite");

// 2. A mesma pergunta, em uma linha
List<Prensa> quentes = prensas.Where(prensa => prensa.Leitura > prensa.Limite).ToList();

Console.WriteLine($"Com LINQ: {quentes.Count} acima do limite");

// 3. Da pior para a melhor
List<Prensa> daPior = quentes.OrderByDescending(prensa => prensa.CalcularExcesso()).ToList();

foreach (Prensa prensa in daPior)
{
    Console.WriteLine($"- {prensa.Nome}: {prensa.CalcularExcesso()} °C acima");
}

// 4. Quantas são de antes de 2016?
Console.WriteLine($"De antes de 2016: {prensas.Count(prensa => prensa.Ano < 2016)}");
''', 'Maquinas'), 'Maquinas/Prensa.cs': gaveta(_PQ, 'Maquinas', PRENSA_Q)}

# ---------------------------------------------------------------- AT03 — as perguntas do campeonato
_P3 = 'AT03_PerguntasDoCampeonato'
_COMECO3 = '''// AT03 - As perguntas do campeonato: as mesmas 12 cartas, agora no programa
// Cada linha tem o nome, o time, os gols e as faltas.

''' + _lista('campeonato', JOGADORES) + '''
Console.WriteLine($"Jogadores: {campeonato.Count}");
'''
_proj3 = lambda prog: {'Program.cs': com_using(_P3, prog, 'Jogadores'), 'Jogadores/Jogador.cs': gaveta(_P3, 'Jogadores', JOGADOR)}
AT03 = _proj3(_COMECO3)
_MOSTRA = '''
Console.WriteLine();
Console.WriteLine("ARTILHEIROS");

foreach (Jogador jogador in artilheiros)
{
    Console.WriteLine($"{jogador.Nome,-8}{jogador.Gols} gols");
}
'''
_SO_WHERE = '\nList<Jogador> artilheiros = campeonato.Where(jogador => jogador.Gols > 3).ToList();\n'
_FILA = '''
List<Jogador> artilheiros = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .ToList();
'''
_CONTAS = '''
int semGol = campeonato.Count(jogador => jogador.Gols == 0);
int gols = campeonato.Sum(jogador => jogador.Gols);

Console.WriteLine();
Console.WriteLine($"Sem gol: {semGol}");
Console.WriteLine($"Gols no campeonato: {gols}");
'''
_VERDE = '''
int verdes = campeonato.Count(jogador => jogador.Time == "Verde" && jogador.Gols > 0);

Console.WriteLine($"Do time Verde, com gol: {verdes}");
'''
_FALTAS = '''
List<Jogador> faltosos = campeonato
    .Where(jogador => jogador.Faltas > 2)
    .OrderByDescending(jogador => jogador.Faltas)
    .ToList();

Console.WriteLine();
Console.WriteLine("MAIS DE DUAS FALTAS");

foreach (Jogador jogador in faltosos)
{
    Console.WriteLine($"{jogador.Nome,-8}{jogador.Faltas} faltas");
}
'''
_AINDA = '\nConsole.WriteLine($"Continuam na lista: {campeonato.Count}");\n'
AT03_P1 = _proj3(_COMECO3 + _SO_WHERE + _MOSTRA)
AT03_P2 = _proj3(_COMECO3 + _SO_WHERE + _MOSTRA + _AINDA)
AT03_P3 = _proj3(_COMECO3 + _SO_WHERE + _MOSTRA + _AINDA + _CONTAS)
AT03_P4 = _proj3(_COMECO3 + _FILA + _MOSTRA + _AINDA + _CONTAS + _VERDE)
AT03_SOL = _proj3(_COMECO3 + _FILA + _MOSTRA + _AINDA + _CONTAS + _VERDE + _FALTAS)

# ---------------------------------------------------------------- AT04 — montes, só o que interessa e a classe de dentro
_MONTES = '''
Console.WriteLine();
Console.WriteLine("GOLS POR TIME");

foreach (var monte in campeonato.GroupBy(jogador => jogador.Time))
{
    Console.WriteLine($"{monte.Key,-10}{monte.Sum(jogador => jogador.Gols)} gols");
}
'''
_MONTES_2 = _MONTES.replace('gols");', 'gols, {monte.Count(jogador => jogador.Gols > 0)} fizeram gol");')
_MURAL = '''
var mural = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .Select(jogador => new { jogador.Nome, jogador.Gols })
    .ToList();

Console.WriteLine();
Console.WriteLine("MURAL DA QUADRA");

foreach (var linha in mural)
{
    Console.WriteLine($"{linha.Nome}: {linha.Gols}");
}
'''
_MURAL_2 = _MURAL.replace('new { jogador.Nome, jogador.Gols }', 'new { jogador.Nome, Saldo = jogador.Gols - jogador.Faltas }').replace('linha.Gols', 'linha.Saldo')
_ate = AT03_SOL['Program.cs'].split('\n\n', 1)[1]
AT04_A = _proj3(_ate + _MONTES)
AT04_A2 = _proj3(_ate + _MONTES_2)
AT04_B = _proj3(_ate + _MONTES_2 + _MURAL)
AT04_SOL = _proj3(_ate + _MONTES_2 + _MURAL_2)

# ---------------------------------------------------------------- exemplo — a súmula do jogo (classe aninhada)
_PS = 'Exemplo_SumulaDoJogo'
PARTIDA = '''class Partida
{
    public string Nome { get; private set; }
    private List<Gol> gols = new List<Gol>();

    public Partida(string nome)
    {
        Nome = nome;
    }

    public void MarcarGol(string jogador, int minuto)
    {
        gols.Add(new Gol(jogador, minuto));
    }

    public void MostrarSumula()
    {
        Console.WriteLine(Nome);

        foreach (Gol gol in gols)
        {
            Console.WriteLine($"- {gol.Minuto} min, {gol.Jogador}");
        }
    }

    private class Gol   // a classe de dentro: só a Partida usa
    {
        public string Jogador { get; private set; }
        public int Minuto { get; private set; }

        public Gol(string jogador, int minuto)
        {
            Jogador = jogador;
            Minuto = minuto;
        }
    }
}
'''
EXEMPLO_SUMULA = {'Program.cs': com_using(_PS, '''// Exemplo: a classe Gol mora dentro da classe Partida

Partida jogo = new Partida("Azul x Verde");
jogo.MarcarGol("Bia", 8);
jogo.MarcarGol("Iara", 15);
jogo.MarcarGol("Bia", 31);

jogo.MostrarSumula();
''', 'Jogos'), 'Jogos/Partida.cs': gaveta(_PS, 'Jogos', PARTIDA)}

# ---------------------------------------------------------------- AT05 — os cartões do supervisor, na oficina da dupla
_OS, _EQ, _PR, _TO, _IN, _QU = 'Ordens/OrdemDeServico.cs', 'Maquinas/Equipamento.cs', 'Maquinas/Prensa.cs', 'Maquinas/Torno.cs', 'Inspecoes/IInspecionavel.cs', 'Inspecoes/QuadroDeFerramentas.cs'
_CONTADOR = ('int emManutencao = 0;   // contador\n\n', '')
_SOMA_1 = ('''
    if (equipamento.Status == StatusDaMaquina.EmManutencao)
    {
        emManutencao = emManutencao + 1;
    }
''', '')
_CONTA = ('Console.WriteLine($"Em manutenção: {emManutencao}");\n', '''int emManutencao = equipamentos.Count(equipamento => equipamento.Status == StatusDaMaquina.EmManutencao);

Console.WriteLine($"Em manutenção: {emManutencao}");
''')
_ACUMULA = ('''            int total = 0;   // acumulador

            foreach (Servico servico in Servicos)
            {
                total = total + servico.Minutos;
            }

            return total;
''', '            return Servicos.Sum(servico => servico.Minutos);\n')
BLOCO_1 = '''// chegaram mais cinco ordens
OrdemDeServico ordem106 = new OrdemDeServico(106, torno01);
ordem106.AdicionarServico("Trocar o óleo", 35);
ordem106.Iniciar(davi.Nome);
ordem106.Concluir();

OrdemDeServico ordem107 = new OrdemDeServico(107, prensa08);
ordem107.AdicionarServico("Trocar a válvula de pressão", 40);
ordem107.AdicionarServico("Testar a pressão", 10);
ordem107.Iniciar(carla.Nome);

OrdemDeServico ordem108 = new OrdemDeServico(108, prensa02);
ordem108.AdicionarServico("Regular o freio", 40);
ordem108.Iniciar(davi.Nome);

OrdemDeServico ordem109 = new OrdemDeServico(109, prensa11);
ordem109.AdicionarServico("Apertar os parafusos da base", 15);

OrdemDeServico ordem110 = new OrdemDeServico(110, torno02);
ordem110.AdicionarServico("Alinhar o eixo", 70);

ordens.Add(ordem106);
ordens.Add(ordem107);
ordens.Add(ordem108);
ordens.Add(ordem109);
ordens.Add(ordem110);
'''
CARTAO = {
    1: '''
Console.WriteLine();
Console.WriteLine("1. O QUE AINDA NÃO FOI CONCLUÍDO?");

List<OrdemDeServico> pendentes = ordens.Where(ordem => ordem.Status != StatusDaOrdem.Concluida).ToList();

foreach (OrdemDeServico ordem in pendentes)
{
    Console.WriteLine($"{ordem.Numero}  {ordem.Equipamento.Nome,-12}{ordem.DescreverStatus()}");
}
''',
    2: '''
Console.WriteLine();
Console.WriteLine("2. QUAL É A MAIS DEMORADA?");

List<OrdemDeServico> fila = pendentes.OrderByDescending(ordem => ordem.CalcularMinutos()).ToList();

foreach (OrdemDeServico ordem in fila)
{
    Console.WriteLine($"{ordem.Numero}  {ordem.Equipamento.Nome,-12}{ordem.CalcularMinutos()} min");
}
''',
    3: '''
int minutosQueFaltam = pendentes.Sum(ordem => ordem.CalcularMinutos());
int semTecnico = pendentes.Count(ordem => ordem.Tecnico == "");

Console.WriteLine();
Console.WriteLine("3. QUANTO TRABALHO FALTA?");
Console.WriteLine($"{minutosQueFaltam} min. Sem técnico: {semTecnico} ordens");
''',
    4: '''
Console.WriteLine();
Console.WriteLine("4. QUANTO CADA TÉCNICO PEGOU?");

foreach (var monte in ordens.Where(ordem => ordem.Tecnico != "").GroupBy(ordem => ordem.Tecnico))
{
    Console.WriteLine($"{monte.Key,-14}{monte.Count()} ordens, {monte.Sum(ordem => ordem.CalcularMinutos())} min");
}
''',
    5: '''
var mural = ordens
    .Where(ordem => ordem.Tecnico == "")
    .Select(ordem => new { ordem.Numero, Maquina = ordem.Equipamento.Nome, Minutos = ordem.CalcularMinutos() })
    .ToList();

Console.WriteLine();
Console.WriteLine("5. O MURAL DA OFICINA");

foreach (var linha in mural)
{
    Console.WriteLine($"{linha.Numero}  {linha.Maquina,-12}{linha.Minutos} min");
}
'''}
_MONTE_SEM_NOME = CARTAO[4].replace('.Where(ordem => ordem.Tecnico != "")', '')
_LINHA_9 = '// Aula 9: o mesmo pedido, "faça a sua inspeção", e cada um responde do seu jeito.\n'
_FIM_ORDENS = 'ordens.Add(ordem105);\n'


def parte_a(t):
    """Menos linhas, a mesma tela: o contador e o acumulador viram Count e Sum."""
    p = mude(c9.OFICINA_9[t], 'Program.cs', _CONTADOR, _SOMA_1, _CONTA, (_LINHA_9, _LINHA_9 + '// Aula 10: a lista responde às perguntas do supervisor.\n'))
    return mude(p, _OS, _ACUMULA)


def com_cartoes(t, *cartoes):
    """A Parte A, mais o Bloco 1 e as perguntas indicadas, no fim do programa."""
    p = mude(parte_a(t), 'Program.cs', (_FIM_ORDENS, _FIM_ORDENS + '\n' + BLOCO_1))
    return {**p, 'Program.cs': p['Program.cs'] + ''.join(CARTAO[k] if isinstance(k, int) else k for k in cartoes)}


# a pergunta de uma dupla para a outra (exemplo do gabarito) e o cartão extra, com a segunda promessa do contrato
CARTAO_D = '''
Console.WriteLine();
Console.WriteLine("DA OUTRA DUPLA: QUANTAS ORDENS TEM CADA MÁQUINA?");

foreach (var monte in ordens.GroupBy(ordem => ordem.Equipamento.Nome))
{
    Console.WriteLine($"{monte.Key,-12}{monte.Count()}");
}
'''
CARTAO_EXTRA = '''
List<IInspecionavel> atencao = inspecoes.Where(item => item.PrecisaDeAtencao()).ToList();

Console.WriteLine();
Console.WriteLine("QUEM PRECISA DE ATENÇÃO HOJE?");

foreach (IInspecionavel item in atencao)
{
    Console.WriteLine($"{item.Nome,-12}{item.Inspecionar()}");
}
'''


def com_atencao(t):
    """O cartão extra: IInspecionavel promete PrecisaDeAtencao, cada um responde, e a lista inspecoes separa com Where."""
    p = com_cartoes(t, 1, 2, 3, 4, 5, CARTAO_EXTRA)
    p = mude(p, _IN, ('        string Inspecionar();\n', '        string Inspecionar();\n        bool PrecisaDeAtencao();\n'))
    p = mude(p, _EQ, ('        public abstract string Inspecionar();\n', '        public abstract string Inspecionar();\n        public abstract bool PrecisaDeAtencao();\n'))
    for a, conta, palavra in ((_PR, 'UltimaLeitura > LimiteDeTemperatura || UltimaVibracao > LimiteDeVibracao', 'override '),
                              (_TO, 'UltimaRotacao > LimiteDeRotacao || Desgaste > DesgasteMaximo', 'override '), (_QU, 'Penduradas < Ganchos', '')):
        novo = f'        public {palavra}bool PrecisaDeAtencao()\n        {{\n            return {conta};\n        }}\n\n        public {palavra}string Inspecionar()'
        p = mude(p, a, (f'            if ({conta})', '            if (PrecisaDeAtencao())'), (f'        public {palavra}string Inspecionar()', novo))
    return p


A, B1, B12, B, C4, OFICINA_10 = ({t: f(t) for t in 'XY'} for f in (parte_a, lambda t: com_cartoes(t, 1), lambda t: com_cartoes(t, 1, 2), lambda t: com_cartoes(t, 1, 2, 3),
                                                                   lambda t: com_cartoes(t, 1, 2, 3, 4), lambda t: com_cartoes(t, 1, 2, 3, 4, 5)))
BLOCOS = f'''AULA 10 - BLOCO PARA COPIAR (AT05, Parte B)
Copie só o que está entre as duas linhas de sinais de igual.

========== no Program.cs, logo abaixo de ordens.Add(ordem105); ==========

{BLOCO_1.strip()}

=========================================================================
'''


def caso_da_oficina(linha, projeto=None):
    """O teste da dupla: a linha entra logo depois do Bloco 1."""
    return mude(projeto or OFICINA_10['X'], 'Program.cs', ('ordens.Add(ordem110);\n', 'ordens.Add(ordem110);\n' + linha + '\n'))


# ---------------------------------------------------------------- AT06 — a biblioteca de jogos (títulos inventados)
_P6 = 'AT06_BibliotecaDeJogos'
JOGO = '''class Jogo
{
    public string Titulo { get; private set; }
    public string Genero { get; private set; }
    public int Horas { get; private set; }     // horas jogadas
    public bool Zerado { get; private set; }   // chegou ao fim?

    public Jogo(string titulo, string genero, int horas, bool zerado)
    {
        Titulo = titulo;
        Genero = genero;
        Horas = horas;
        Zerado = zerado;
    }
}
'''
JOGOS = (('Reino de Barro', 'aventura', 42, 'true'), ('Placar Final', 'esporte', 65, 'false'), ('Curva Molhada', 'corrida', 18, 'false'), ('Torre dos Ecos', 'aventura', 27, 'false'),
         ('Quadra 9', 'esporte', 12, 'true'), ('Ponte de Papel', 'quebra-cabeça', 6, 'true'), ('Rali do Sertão', 'corrida', 33, 'true'), ('Farol Azul', 'aventura', 3, 'false'))
_COMECO6 = '''// AT06 - A biblioteca de jogos (complementar)
// Cada linha tem o título, o gênero, as horas jogadas e se já foi zerado.

List<Jogo> biblioteca = new List<Jogo>();
''' + ''.join(f'biblioteca.Add(new Jogo("{t}", "{g}", {h}, {z}));\n' for t, g, h, z in JOGOS) + '''
Console.WriteLine($"Jogos: {biblioteca.Count}");
'''
_SOL6 = '''
List<Jogo> porZerar = biblioteca.Where(jogo => jogo.Zerado == false).ToList();

Console.WriteLine();
Console.WriteLine("FALTA ZERAR");

foreach (Jogo jogo in porZerar)
{
    Console.WriteLine($"- {jogo.Titulo}");
}

Console.WriteLine();
Console.WriteLine($"Horas jogadas: {biblioteca.Sum(jogo => jogo.Horas)}");

Console.WriteLine();
Console.WriteLine("HORAS POR GÊNERO");

foreach (var monte in biblioteca.GroupBy(jogo => jogo.Genero))
{
    Console.WriteLine($"{monte.Key,-15}{monte.Sum(jogo => jogo.Horas)} h");
}

var podio = biblioteca
    .OrderByDescending(jogo => jogo.Horas)
    .Select(jogo => new { jogo.Titulo, jogo.Horas })
    .Take(3)
    .ToList();

Console.WriteLine();
Console.WriteLine("OS TRÊS MAIS JOGADOS");

foreach (var linha in podio)
{
    Console.WriteLine($"{linha.Titulo}: {linha.Horas} h");
}
'''
_proj6 = lambda prog: {'Program.cs': com_using(_P6, prog, 'Jogos'), 'Jogos/Jogo.cs': gaveta(_P6, 'Jogos', JOGO)}
AT06, AT06_SOL = _proj6(_COMECO6), _proj6(_COMECO6 + _SOL6)

# ---------------------------------------------------------------- onde cada projeto fica
_nome = lambda projeto, de, para=None: renomeie(projeto, de, para or de + '_solucao')
_P4S = 'AT04_MontesEMural_solucao'
PROGRAMAS = {
    ALUNO / _P1: AT01,
    ALUNO / _PQ: EXEMPLO_LIMITE,
    ALUNO / _P3: AT03,
    ALUNO / _PS: EXEMPLO_SUMULA,
    ALUNO / _P6: AT06,
    GAB / f'{_P3}_solucao': _nome(AT03_SOL, _P3),
    GAB / _P4S: _nome(AT04_SOL, _P3, _P4S),
    GAB / f'{_P6}_solucao': _nome(AT06_SOL, _P6),
    GAB / 'Turno_X' / SOLUCAO: OFICINA_10['X'],
    GAB / 'Turno_Y' / SOLUCAO: OFICINA_10['Y'],
    GAB / 'Cartao_Extra' / SOLUCAO: com_atencao('X'),
    DOC / 'PontoDePartida_Aula9' / SOLUCAO: c9.OFICINA_9['X'],
}
_fim3 = lambda extra: _proj3(_COMECO3 + extra)
VARIANTES = {
    'AT03_passo1': AT03_P1, 'AT03_passo2': AT03_P2, 'AT03_passo4': AT03_P3, 'AT03_passo5': AT03_P4,
    'AT03_passo3_sem_tolist': mude(AT03_P1, 'Program.cs', ('.Gols > 3).ToList();', '.Gols > 3);')),
    'AT03_passo3_sem_pergunta': mude(AT03_P1, 'Program.cs', ('jogador.Gols > 3', 'jogador.Gols')),
    'AT04_ParteA1': AT04_A, 'AT04_ParteA3': AT04_A2, 'AT04_ParteB': AT04_B,
    'AT04_mural_pede_time': mude(AT04_B, 'Program.cs', ('{linha.Nome}: {linha.Gols}', '{linha.Nome}: {linha.Gols}, {linha.Time}')),
    'AT04_conta_sem_nome': mude(AT04_SOL, 'Program.cs', ('Saldo = jogador.Gols', 'jogador.Gols')),
    'AT04_gol_de_fora': {**EXEMPLO_SUMULA, 'Program.cs': EXEMPLO_SUMULA['Program.cs'] + 'Partida.Gol gol = new Partida.Gol("Bia", 12);\n'},
    'AT05_ParteA_X': A['X'], 'AT05_ParteA_Y': A['Y'], 'AT05_Cartao1_X': B1['X'], 'AT05_Cartao2_X': B12['X'], 'AT05_ParteB_X': B['X'], 'AT05_ParteB_Y': B['Y'],
    'AT05_Cartao4_monte_sem_nome': com_cartoes('X', 1, 2, 3, _MONTE_SEM_NOME), 'AT05_Cartao4_monte_sem_nome_Y': com_cartoes('Y', 1, 2, 3, _MONTE_SEM_NOME), 'AT05_Cartao4_X': C4['X'],
    'AT05_T1_ordem_iniciada': caso_da_oficina('ordem109.Iniciar(carla.Nome);'), 'AT05_T1_Y': caso_da_oficina('ordem109.Iniciar(carla.Nome);', OFICINA_10['Y']),
    'AT05_T2_tudo_concluido': caso_da_oficina('ordens.Clear();'),
    'AT05_ParteD_exemplo': com_cartoes('X', 1, 2, 3, 4, 5, CARTAO_D),
    'AT05_mural_sem_nome': mude(OFICINA_10['X'], 'Program.cs', ('Minutos = ordem.CalcularMinutos()', 'ordem.CalcularMinutos()')),
    'AT05_extra_Y': com_atencao('Y'),
    # os erros que mais aparecem
    'ERRO_01_sem_seta': mude(AT03_P1, 'Program.cs', ('jogador => jogador.Gols > 3', 'Gols > 3')),
    'ERRO_02_ponto_e_virgula_no_meio': mude(AT03_P4, 'Program.cs', ('.Where(jogador => jogador.Gols > 3)\n', '.Where(jogador => jogador.Gols > 3);\n')),
    'ERRO_03_um_igual': mude(AT03_P3, 'Program.cs', ('jogador.Gols == 0', 'jogador.Gols = 0')),
    'ERRO_04_lista_num_int': mude(AT03_P3, 'Program.cs', ('int semGol = campeonato.Count(', 'int semGol = campeonato.Where(')),
    'ERRO_05_monte_ponto_time': mude(AT04_A, 'Program.cs', ('{monte.Key,-10}', '{monte.Time,-10}')),
    'ERRO_06_count_sem_parenteses': mude(C4['X'], 'Program.cs', ('{monte.Count()} ordens', '{monte.Count} ordens')),
    'ERRO_07_list_de_var': mude(AT04_B, 'Program.cs', ('var mural = campeonato', 'List<var> mural = campeonato')),
    'ERRO_08_muda_o_mural': mude(AT04_B, 'Program.cs', ('foreach (var linha in mural)\n{\n', 'foreach (var linha in mural)\n{\n    linha.Gols = 10;\n')),
    'ERRO_09_sum_da_comparacao': mude(AT03_P3, 'Program.cs', ('.Sum(jogador => jogador.Gols)', '.Sum(jogador => jogador.Gols > 0)')),
    'ERRO_10_sem_parenteses_no_tolist': mude(AT03_P1, 'Program.cs', ('.ToList();', '.ToList;')),
    'ERRO_11_outro_nome_na_seta': mude(AT03_P1, 'Program.cs', ('jogador => jogador.Gols', 'j => jogador.Gols')),
    'ERRO_12_first_em_lista_vazia': _fim3('\nJogador goleador = campeonato.Where(jogador => jogador.Gols > 50).First();\n\nConsole.WriteLine(goleador.Nome);\n'),
    # para o docente: o que perguntam
    'EXTRA_letra_curta': mude(AT03_P1, 'Program.cs', ('jogador => jogador.Gols', 'j => j.Gols')),
    'EXTRA_outras_perguntas': _fim3('''
Console.WriteLine($"Alguém fez mais de 6 gols? {campeonato.Any(jogador => jogador.Gols > 6)}");
Console.WriteLine($"Todos fizeram falta? {campeonato.All(jogador => jogador.Faltas > 0)}");
Console.WriteLine($"Mais gols: {campeonato.Max(jogador => jogador.Gols)}");
Console.WriteLine($"Média de faltas: {campeonato.Average(jogador => jogador.Faltas)}");

List<Jogador> artilheiros = campeonato.Where(jogador => jogador.Gols > 3).OrderByDescending(jogador => jogador.Gols).ToList();

Console.WriteLine($"Quem fez mais gols: {artilheiros.First().Nome}");

foreach (Jogador jogador in artilheiros.Take(3).ToList())
{
    Console.WriteLine($"- {jogador.Nome}");
}
'''),
    'EXTRA_sem_tolist_a_lista_anda': _fim3('''
IEnumerable<Jogador> pergunta = campeonato.Where(jogador => jogador.Gols > 3);
List<Jogador> foto = campeonato.Where(jogador => jogador.Gols > 3).ToList();
campeonato.Add(new Jogador("Ravi", "Verde", 9, 0));

Console.WriteLine($"Sem ToList: {pergunta.Count()}");
Console.WriteLine($"Com ToList: {foto.Count}");
'''),
    'EXTRA_placar_em_ordem': _proj3(_ate + '''
var placar = campeonato
    .GroupBy(jogador => jogador.Time)
    .Select(monte => new { Time = monte.Key, Gols = monte.Sum(jogador => jogador.Gols) })
    .OrderByDescending(linha => linha.Gols)
    .ToList();

Console.WriteLine();
Console.WriteLine("PLACAR");

foreach (var linha in placar)
{
    Console.WriteLine($"{linha.Time}: {linha.Gols}");
}
'''),
    'EXTRA_empate': _fim3('''
List<Jogador> ordem = campeonato.OrderByDescending(jogador => jogador.Gols).ThenBy(jogador => jogador.Faltas).ToList();

foreach (Jogador jogador in ordem)
{
    Console.WriteLine($"{jogador.Nome,-8}{jogador.Gols} gols, {jogador.Faltas} faltas");
}
'''),
    'EXTRA_aninhada_publica': {**mude(EXEMPLO_SUMULA, 'Jogos/Partida.cs', ('private class Gol', 'public class Gol')),
                               'Program.cs': EXEMPLO_SUMULA['Program.cs'] + 'Partida.Gol gol = new Partida.Gol("Bia", 12);\nConsole.WriteLine($"{gol.Jogador}, {gol.Minuto} min");\n'},
    'EXTRA_mostra_o_anonimo': _proj3(_COMECO3 + '\nvar primeiro = new { Nome = "Bia", Gols = 7 };\n\nConsole.WriteLine(primeiro);\n'),
}

# ---------------------------------------------------------------- o roteiro do Git: hoje quem começa é a Pessoa 2
MSG_1, MSG_2, MSG_3, MSG_4 = 'Contagem e soma sem foreach', 'Perguntas 1 a 3 do supervisor', 'Perguntas 4 e 5 do supervisor', 'A pergunta da outra dupla'


def roteiro_git():
    """O repositório da dupla, com a oficina da Aula 9. O Beto (Pessoa 2) faz as Partes A e C; a Ana (Pessoa 1), as Partes B e D."""
    raiz = BUILD / 'BE'
    ana, remoto = raiz / 'ana' / SOLUCAO, raiz / 'remoto' / 'cadastro-da-oficina.git'
    autora = lambda c: {**c, 'Program.cs': c['Program.cs'].replace('empresa fictícia)\n', 'empresa fictícia)\n// Dupla: Ana Souza e Beto Lima\n', 1)}

    def grave(pasta, codigo):
        for arq, texto in autora(codigo).items():
            (pasta / arq).parent.mkdir(exist_ok=True)
            (pasta / arq).write_text(texto, encoding='utf-8-sig')

    base.escrever(ana, autora(c9.OFICINA_9['X']))
    r = cg9.RoteiroFixo('AT05', ana)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    c9.diagrama_da_oficina(ana / 'Diagramas')
    r.git('add', '.')
    r.git('commit', '-m', c9.MSG_4)
    r.git('branch', '-M', 'main')
    r.git('remote', 'add', 'origin', '../../remoto/cadastro-da-oficina.git')
    r.git('push', '-u', 'origin', 'main')
    (raiz / 'beto').mkdir()
    b = cg9.RoteiroFixo('AT05 Beto', raiz / 'beto')
    b.git('clone', '../remoto/cadastro-da-oficina.git')
    b.pasta = raiz / 'beto' / 'cadastro-da-oficina'
    b.git('config', 'user.name', 'Beto Lima')
    b.git('config', 'user.email', 'beto.lima@example.com')
    # a aula começa aqui
    r.git('pull')
    b.git('pull')
    for quem, outro, codigo, msg in ((b, r, A['X'], MSG_1), (r, b, B['X'], MSG_2), (b, r, OFICINA_10['X'], MSG_3), (r, b, VARIANTES['AT05_ParteD_exemplo'], MSG_4)):
        grave(quem.pasta, codigo)
        for args in (('status', '--short'), ('add', '.'), ('commit', '-m', msg), ('push',)):
            quem.git(*args)
        outro.git('pull')
    b.git('log', '--oneline')
    b.git('shortlog', '-sn', 'HEAD')
    marca = lambda quem, passos: [{**p, 'quem': quem} for p in passos]
    return marca('Ana', r.passos) + marca('Beto', b.passos)


_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # os programas curtos do Material Teórico são testados a partir do próprio texto
    for _n, _cod in re.findall(r'<!-- programa: (\w+) -->\s*```csharp\n(.*?)```', _MT.read_text(encoding='utf-8'), re.S):
        VARIANTES['MT_' + _n] = _cod

if __name__ == '__main__':
    base.gerar(AULA, PROGRAMAS)
    (ALUNO / 'AT05_BlocoParaCopiar.txt').write_text(BLOCOS, encoding='utf-8-sig')
    for p in PROGRAMAS:    # o diagrama da oficina não muda hoje: é a versão 4, da Aula 9
        if p.name == SOLUCAO:
            c9.diagrama_da_oficina(p / 'Diagramas')
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        nomes = {(p.name if p.name != SOLUCAO else p.parent.name): c for p, c in PROGRAMAS.items()}
        base.testar(BUILD, {**nomes, **VARIANTES}, roteiro_git, sys.argv[2:])
