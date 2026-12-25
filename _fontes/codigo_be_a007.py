# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 7 de Programação Back-End (listas, agregação e composição; abertura da SA2) e testa tudo.

Sequência: a mochila do personagem, que não cabe no vetor (AT01); o grupo da turma, exemplo com as duas ligações numa classe só; o time
e o elenco (AT03, agregação); a partida e os gols (AT04, composição); a oficina em dupla (AT05): a lista das máquinas, a ordem com
serviços e a equipe com técnicos; as séries para assistir, do diagrama para o código (AT06).

Regras únicas da aula: quem guarda vários usa List<T>; a lista nasce vazia no construtor; o Add fica dentro de um método da classe.
Agregação: o objeto chega pronto pelos parênteses. Composição: o new da parte fica dentro da classe do todo.

Uso: python codigo_be_a007.py                    gera os arquivos
     python codigo_be_a007.py testar NOME...     refaz só os programas indicados
     python codigo_be_a007.py testar             compila e executa tudo em build/be_a007 e refaz o roteiro do Git
"""
import re
import shutil
import subprocess
import sys

import codigo_a009 as c9
import codigo_be_a005 as c5
import codigo_be_a006 as c6
import codigo_be_base as base
from codigo_be_a001 import UC
from codigo_be_a004 import SOLUCAO, com_using, gaveta, mude, renomeie

AULA = UC / 'Aula_007'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a007'


# ---------------------------------------------------------------- do código para o diagrama, agora com List<T>
def ler(projeto):
    """Como codigo_be_a005.ler, e lê também os dados do tipo List<...>."""
    marca = {a: re.sub(r'List<(\w+)>', r'List_de_\1', t) for a, t in projeto.items()}
    volta = lambda t: re.sub(r'List_de_(\w+)', r'List<\1>', t)
    return {n: {**v, 'dados': [volta(d) for d in v['dados']], 'metodos': [volta(m) for m in v['metodos']]} for n, v in c5.ler(marca).items()}


def ligacoes(projeto):
    """(quem guarda, quem é guardado, tipo): 'seta' para um só; na lista, 'composicao' se a classe faz o new, 'agregacao' se recebe pronto."""
    cx, texto = ler(projeto), '\n'.join(projeto.values())
    classes = [n for n in cx if cx[n]['tipo'] == 'classe']
    res = []
    for n in classes:
        corpo = re.search(rf'class {n}\b.*?^    \}}$', texto, re.S | re.M)[0]
        for d in cx[n]['dados']:
            tipo = d.split(': ')[1]
            if tipo in classes:
                res.append((n, tipo, 'seta'))
            elif (m := re.fullmatch(r'List<(\w+)>', tipo)) and m[1] in classes:
                res.append((n, m[1], 'composicao' if f'new {m[1]}(' in corpo else 'agregacao'))
    return res


# ---------------------------------------------------------------- AT01 — a mochila cheia
_MOCHILA = '''// a mochila tem lugar para 3 itens
string[] mochila = new string[3];
mochila[0] = "Poção";
mochila[1] = "Escudo";
mochila[2] = "Mapa";
'''
_MOSTRA = '''
Console.WriteLine("MOCHILA");

for (int i = 0; i < mochila.Length; i++)
{
    Console.WriteLine($"- {mochila[i]}");
}

Console.WriteLine($"Itens: {mochila.Length}");
'''
AT01 = '// AT01 - A mochila do personagem\n\n' + _MOCHILA + _MOSTRA
AT01_CHAVE = AT01.replace('"Mapa";\n', '"Mapa";\nmochila[3] = "Chave";   // achou uma chave\n')
AT01_SOL = '''// AT01 - A mochila do personagem, agora numa lista

List<string> mochila = new List<string>();   // nasce vazia
mochila.Add("Poção");
mochila.Add("Escudo");
mochila.Add("Mapa");
mochila.Add("Chave");   // achou uma chave

Console.WriteLine("MOCHILA");

foreach (string item in mochila)
{
    Console.WriteLine($"- {item}");
}

Console.WriteLine($"Itens: {mochila.Count}");
'''

# ---------------------------------------------------------------- AT03 — o time e o elenco (agregação)
JOGADOR = '''class Jogador
{
    public string Nome { get; private set; }
    public string Posicao { get; private set; }
    public bool Machucado { get; private set; }

    public Jogador(string nome, string posicao)
    {
        Nome = nome;
        Posicao = posicao;
    }

    public void Machucar()
    {
        Machucado = true;
    }

    public string Apresentar()
    {
        if (Machucado)
        {
            return $"{Nome} ({Posicao}) - fora, com lesão";
        }
        else
        {
            return $"{Nome} ({Posicao})";
        }
    }
}
'''
TIME_INICIO = '''class Time
{
    public string Nome { get; private set; }
    // passo 1: a lista do elenco

    public Time(string nome)
    {
        Nome = nome;
        // passo 2: a lista nasce vazia
    }

    // passo 3: o método Convocar
}
'''
TIME = '''class Time
{
    public string Nome { get; private set; }
    public List<Jogador> Elenco { get; private set; }

    public Time(string nome)
    {
        Nome = nome;
        Elenco = new List<Jogador>();   // nasce vazia
    }

    public void Convocar(Jogador jogador)
    {
        Elenco.Add(jogador);   // o jogador já existia
    }
}
'''
_PROG3 = '''// {cab}

// os jogadores existem antes dos times
Jogador bia = new Jogador("Bia", "atacante");
Jogador caio = new Jogador("Caio", "goleiro");
Jogador lia = new Jogador("Lia", "meia");
Jogador nina = new Jogador("Nina", "zagueira");

Time escola = new Time("Escola");
{p4}
Time selecao = new Time("Seleção da cidade");
{p5}{p7}
List<Time> times = new List<Time>();
times.Add(escola);
times.Add(selecao);

foreach (Time time in times)
{{
{p6}}}
'''
_P3 = 'AT03_TimeDaEscola'
_CAB3 = 'AT03 - O time da escola e a seleção (agregação)'
_prog3 = lambda projeto, **p: com_using(projeto, _PROG3.format(cab=_CAB3, **p), 'Times')
_ELENCO = '''    Console.WriteLine($"{time.Nome}: {time.Elenco.Count} no elenco");

    foreach (Jogador jogador in time.Elenco)
    {
        Console.WriteLine($"- {jogador.Apresentar()}");
    }
'''
AT03 = {'Program.cs': _prog3(_P3, p4='// passo 4: convoque a Bia, o Caio e a Lia\n', p5='// passo 5: convoque a Bia e a Nina\n', p7='\n// passo 7: a Bia se machuca aqui\n',
                             p6='    Console.WriteLine(time.Nome);\n    // passo 6: mostre quantos são e quem são\n'),
        'Times/Jogador.cs': gaveta(_P3, 'Times', JOGADOR), 'Times/Time.cs': gaveta(_P3, 'Times', TIME_INICIO)}
_CONV = 'escola.Convocar(bia);\nescola.Convocar(caio);\nescola.Convocar(lia);\n'
_CONVS = 'selecao.Convocar(bia);\nselecao.Convocar(nina);\n'
AT03_PASSO6 = {**AT03, 'Program.cs': _prog3(_P3, p4=_CONV, p5=_CONVS, p7='\n// passo 7: a Bia se machuca aqui\n', p6=_ELENCO), 'Times/Time.cs': gaveta(_P3, 'Times', TIME)}
AT03_SOL = {**AT03_PASSO6, 'Program.cs': _prog3(_P3, p4=_CONV, p5=_CONVS, p7='\nbia.Machucar();\n', p6=_ELENCO)}
AT03_SEM_ESCOLA = mude(AT03_SOL, 'Program.cs', ('times.Add(escola);\n', ''))

# ---------------------------------------------------------------- AT04 — a partida e os gols (composição)
GOL = '''class Gol
{
    public int Minuto { get; private set; }
    public Jogador Autor { get; private set; }

    public Gol(int minuto, Jogador autor)
    {
        if (minuto < 1 || minuto > 120)
        {
            throw new ArgumentException($"Minuto inválido: {minuto}. Use de 1 a 120.");
        }

        Minuto = minuto;
        Autor = autor;
    }
}
'''
PARTIDA_INICIO = '''class Partida
{
    public string Nome { get; private set; }
    // passo 1: a lista dos gols

    public Partida(string nome)
    {
        Nome = nome;
        // passo 2: a lista nasce vazia
    }

    // passo 3: o método RegistrarGol
}
'''
PARTIDA = '''class Partida
{
    public string Nome { get; private set; }
    public List<Gol> Gols { get; private set; }

    public Partida(string nome)
    {
        Nome = nome;
        Gols = new List<Gol>();   // nasce vazia
    }

    public void RegistrarGol(int minuto, Jogador autor)
    {
        Gols.Add(new Gol(minuto, autor));   // o gol nasce aqui dentro
    }
}
'''
_PROG4 = '''// AT04 - A partida e os gols (composição)

Jogador bia = new Jogador("Bia", "atacante");
Jogador caio = new Jogador("Caio", "goleiro");
Jogador lia = new Jogador("Lia", "meia");

Time escola = new Time("Escola");
escola.Convocar(bia);
escola.Convocar(caio);
escola.Convocar(lia);

Partida decisao = new Partida("Escola x Bairro");
{p4}
Console.WriteLine($"{{escola.Nome}}: {{escola.Elenco.Count}} no elenco");
Console.WriteLine(decisao.Nome);
{p5}'''
_P4 = 'AT04_Campeonato'
_prog4 = lambda **p: com_using(_P4, _PROG4.format(**p), 'Partidas', 'Times')
_BASE4 = {'Partidas/Gol.cs': gaveta(_P4, 'Partidas', GOL, 'Times'), 'Times/Jogador.cs': gaveta(_P4, 'Times', JOGADOR), 'Times/Time.cs': gaveta(_P4, 'Times', TIME)}
AT04 = {'Program.cs': _prog4(p4='// passo 4: registre os gols: 12 min, Bia; 35 min, Lia; 41 min, Bia\n', p5='// passo 5: mostre os gols e o total\n'),
        **_BASE4, 'Partidas/Partida.cs': gaveta(_P4, 'Partidas', PARTIDA_INICIO, 'Times')}
_GOLS = 'decisao.RegistrarGol(12, bia);\ndecisao.RegistrarGol(35, lia);\ndecisao.RegistrarGol(41, bia);\n'
_MOSTRA4 = '''
foreach (Gol gol in decisao.Gols)
{
    Console.WriteLine($"- {gol.Minuto} min: {gol.Autor.Nome}");
}

Console.WriteLine($"Gols: {decisao.Gols.Count}");
'''
AT04_SOL = {'Program.cs': _prog4(p4=_GOLS, p5=_MOSTRA4), **_BASE4, 'Partidas/Partida.cs': gaveta(_P4, 'Partidas', PARTIDA, 'Times')}
_ULTIMO = 'decisao.RegistrarGol(41, bia);\n'
caso4 = lambda linha: mude(AT04_SOL, 'Program.cs', (_ULTIMO, _ULTIMO + linha + '\n'))

# ---------------------------------------------------------------- Exemplo resolvido — o grupo da turma (as duas ligações)
_PE = 'Exemplo_GrupoDaTurma'
PESSOA = '''class Pessoa
{
    public string Nome { get; private set; }

    public Pessoa(string nome)
    {
        Nome = nome;
    }
}
'''
MENSAGEM = '''class Mensagem
{
    public Pessoa Autor { get; private set; }
    public string Texto { get; private set; }

    public Mensagem(Pessoa autor, string texto)
    {
        Autor = autor;
        Texto = texto;
    }
}
'''
GRUPO = '''class Grupo
{
    public string Nome { get; private set; }
    public List<Pessoa> Pessoas { get; private set; }
    public List<Mensagem> Mensagens { get; private set; }

    public Grupo(string nome)
    {
        Nome = nome;
        Pessoas = new List<Pessoa>();
        Mensagens = new List<Mensagem>();
    }

    public void Entrar(Pessoa pessoa)
    {
        Pessoas.Add(pessoa);   // agregação: a pessoa chega pronta
    }

    public void Enviar(Pessoa autor, string texto)
    {
        Mensagens.Add(new Mensagem(autor, texto));   // composição: a mensagem nasce aqui
    }
}
'''
EXEMPLO = {'Program.cs': com_using(_PE, '''// Exemplo: o grupo da turma tem pessoas (agregação) e mensagens (composição)

Pessoa duda = new Pessoa("Duda");
Pessoa rafa = new Pessoa("Rafa");

Grupo turma = new Grupo("Turma de DS");
turma.Entrar(duda);
turma.Entrar(rafa);
turma.Enviar(duda, "Alguém fez o diagrama?");
turma.Enviar(rafa, "Fiz, mando já.");

Grupo futebol = new Grupo("Futebol de sábado");
futebol.Entrar(rafa);

List<Grupo> grupos = new List<Grupo>();
grupos.Add(turma);
grupos.Add(futebol);

foreach (Grupo grupo in grupos)
{
    Console.WriteLine($"{grupo.Nome}: {grupo.Pessoas.Count} pessoa(s), {grupo.Mensagens.Count} mensagem(ns)");

    foreach (Mensagem mensagem in grupo.Mensagens)
    {
        Console.WriteLine($"- {mensagem.Autor.Nome}: {mensagem.Texto}");
    }
}
''', 'Conversas'), 'Conversas/Pessoa.cs': gaveta(_PE, 'Conversas', PESSOA), 'Conversas/Mensagem.cs': gaveta(_PE, 'Conversas', MENSAGEM),
           'Conversas/Grupo.cs': gaveta(_PE, 'Conversas', GRUPO)}

# ---------------------------------------------------------------- AT05 — a oficina, em dupla
_CAB7 = c6._CAB6 + '// Aula 7: SA2, em dupla. As listas crescem; a ordem tem serviços, e a equipe tem técnicos.\n'
_COLEGA = {'X': 'Y', 'Y': 'X'}
_LACO_M_ANTIGO = c6.PROVA['X']['Program.cs'][c6.PROVA['X']['Program.cs'].index('for (int i = 0; i < maquinas.Length'):c6.PROVA['X']['Program.cs'].index('Console.WriteLine($"Em manutenção')]
BLOCO_1 = '''foreach (Maquina maquina in maquinas)
{
    Console.WriteLine($"{maquina.Nome,-10}{maquina.LimiteDeTemperatura,6} °C{maquina.Ano,7}{maquina.UltimaLeitura,7} °C   {maquina.CalcularSituacao(),-16}   {maquina.DescreverStatus()}");

    if (maquina.Status == StatusDaMaquina.EmManutencao)
    {
        emManutencao = emManutencao + 1;
    }
}

'''
BLOCO_2 = '''Console.WriteLine();
Console.WriteLine("ORDENS DE SERVIÇO");
Console.WriteLine("Ordem  Máquina     Status         Técnico       Tempo");

foreach (OrdemDeServico ordem in ordens)
{
    Console.WriteLine($"{ordem.Numero,-7}{ordem.Maquina.Nome,-12}{ordem.DescreverStatus(),-15}{ordem.Tecnico,-14}{ordem.CalcularMinutos()} min");

    foreach (Servico servico in ordem.Servicos)
    {
        Console.WriteLine($"       - {servico.Descricao} ({servico.Minutos} min)");
    }
}
'''
BLOCO_3 = '''
Console.WriteLine();
Console.WriteLine("EQUIPES");

foreach (Equipe equipe in equipes)
{
    Console.WriteLine($"{equipe.Nome}: {equipe.Tecnicos.Count} técnico(s)");

    foreach (Tecnico tecnico in equipe.Tecnicos)
    {
        Console.WriteLine($"- {tecnico.Nome}, {tecnico.Telefone}");
    }
}
'''


def _adds(lista, *itens):
    return ''.join(f'{lista}.Add({i});\n' for i in itens)


def parte_a(t):
    """O vetor das máquinas vira lista, e a máquina do colega entra no cadastro."""
    d, o = c6.TURNOS[t], c6.TURNOS[_COLEGA[t]]
    nome, limite, ano = o['placa']
    placa = f'Maquina {d["nova"]} = new Maquina("{d["placa"][0]}", {d["placa"][1]}, {d["placa"][2]});\n'
    leitura = f'{d["nova"]}.RegistrarLeitura({d["leitura"]});\n'
    return mude(c6.PROVA[t], 'Program.cs', (c6._CAB6, _CAB7), (placa, placa + f'Maquina {o["nova"]} = new Maquina("{nome}", {limite}, {ano});   // a máquina do colega\n'),
                (leitura, leitura + f'{o["nova"]}.RegistrarLeitura({o["leitura"]});\n'),
                (c6._VET_M.replace(' }', f', {d["nova"]} }}') + '\n', 'List<Maquina> maquinas = new List<Maquina>();\n' + _adds('maquinas', 'prensa02', 'prensa05', 'prensa08', d['nova'], o['nova']) + '\n'),
                (_LACO_M_ANTIGO, BLOCO_1))


SERVICO = '''class Servico
{
    public string Descricao { get; private set; }
    public int Minutos { get; private set; }   // tempo previsto

    public Servico(string descricao, int minutos)
    {
        if (minutos < 1)
        {
            throw new ArgumentException($"Tempo inválido no serviço {descricao}: {minutos} min. Use 1 ou mais.");
        }

        Descricao = descricao;
        Minutos = minutos;
    }
}
'''
_ADICIONAR = '''
        public void AdicionarServico(string descricao, int minutos)
        {
            if (Status == StatusDaOrdem.Concluida)
            {
                throw new InvalidOperationException($"A ordem {Numero} está Concluída. Não dá para adicionar um serviço.");
            }

            Servicos.Add(new Servico(descricao, minutos));   // o serviço nasce aqui dentro
        }

        public int CalcularMinutos()
        {
            int total = 0;   // acumulador

            foreach (Servico servico in Servicos)
            {
                total = total + servico.Minutos;
            }

            return total;
        }
'''
_O = 'Ordens/OrdemDeServico.cs'
_TEC_VAZIO = '            Tecnico = "";   // ninguém pegou ainda\n        }\n'
_ORDENS_NOVAS = {'101': '"Trocar o sensor de temperatura", 40', '102': '"Trocar a correia do motor", 60', '103': '"Lubrificar as guias", 20'}
_EXTRA = {'101': '"Testar a leitura do sensor", 15'}
_MIN104 = {'X': 90, 'Y': 45}


def parte_b(t):
    """A composição: a ordem cria e guarda os seus serviços."""
    p = parte_a(t)
    prog, serv104 = p['Program.cs'], c6.TURNOS[t]['servico']
    i, j = prog.index('OrdemDeServico ordem101'), prog.index('ordem101.Iniciar(')
    novas = ''
    for n, (maq, s) in {'101': ('prensa02', _ORDENS_NOVAS['101']), '102': ('prensa05', _ORDENS_NOVAS['102']), '103': ('prensa08', _ORDENS_NOVAS['103']),
                        '104': (c6.TURNOS[t]['nova'], f'"{serv104}", {_MIN104[t]}')}.items():
        novas += f'OrdemDeServico ordem{n} = new OrdemDeServico({n}, {maq});\nordem{n}.AdicionarServico({s});\n'
        novas += f'ordem{n}.AdicionarServico({_EXTRA[n]});\n' if n in _EXTRA else ''
        novas += '\n'
    k = prog.index('OrdemDeServico[] ordens')
    prog = prog[:i] + novas + prog[j:k] + 'List<OrdemDeServico> ordens = new List<OrdemDeServico>();\n' + _adds('ordens', 'ordem101', 'ordem102', 'ordem103', 'ordem104') + '\n' + BLOCO_2
    p = mude(p, _O, ('        public string Servico { get; private set; }\n', '        public List<Servico> Servicos { get; private set; }\n'),
             ('Maquina maquina, string servico)', 'Maquina maquina)'), ('            Servico = servico;\n', '            Servicos = new List<Servico>();   // nasce vazia\n'),
             (_TEC_VAZIO, _TEC_VAZIO + _ADICIONAR))
    return {**p, 'Program.cs': prog, 'Ordens/Servico.cs': gaveta(SOLUCAO, 'Ordens', SERVICO)}


TECNICO = '''class Tecnico
{
    public string Nome { get; private set; }
    public string Telefone { get; private set; }

    public Tecnico(string nome, string telefone)
    {
        Nome = nome;
        Telefone = telefone;
    }
}
'''
EQUIPE = '''class Equipe
{
    public string Nome { get; private set; }
    public List<Tecnico> Tecnicos { get; private set; }

    public Equipe(string nome)
    {
        Nome = nome;
        Tecnicos = new List<Tecnico>();   // nasce vazia
    }

    public void Incluir(Tecnico tecnico)
    {
        Tecnicos.Add(tecnico);   // o técnico já existia
    }
}
'''
_EQUIPES = '''Tecnico carla = new Tecnico("Carla Dias", "ramal 31");
Tecnico davi = new Tecnico("Davi Reis", "ramal 32");

Equipe manha = new Equipe("Manutenção da manhã");
manha.Incluir(carla);
manha.Incluir(davi);

Equipe plantao = new Equipe("Plantão de sábado");
plantao.Incluir(carla);

List<Equipe> equipes = new List<Equipe>();
equipes.Add(manha);
equipes.Add(plantao);

'''


def parte_c(t):
    """A agregação: a equipe guarda técnicos que já existiam."""
    p = parte_b(t)
    prog = p['Program.cs'].replace('Iniciar("Carla Dias")', 'Iniciar(carla.Nome)').replace('Iniciar("Davi Reis")', 'Iniciar(davi.Nome)')
    prog = prog.replace('OrdemDeServico ordem101', _EQUIPES + 'OrdemDeServico ordem101', 1).replace(f'using {SOLUCAO}.Maquinas;', f'using {SOLUCAO}.Equipes;\nusing {SOLUCAO}.Maquinas;', 1)
    return {**p, 'Program.cs': prog + BLOCO_3, 'Equipes/Tecnico.cs': gaveta(SOLUCAO, 'Equipes', TECNICO), 'Equipes/Equipe.cs': gaveta(SOLUCAO, 'Equipes', EQUIPE)}


A, B, OFICINA_7 = ({t: f(t) for t in 'XY'} for f in (parte_a, parte_b, parte_c))
BLOCOS = f'''AULA 7 - BLOCOS PARA COPIAR (AT05)
Copie só o bloco que o passo pede e cole no Program.cs. Não copie os títulos.

========== BLOCO 1 - o laço das máquinas (Parte A) ==========

{BLOCO_1.strip()}

========== BLOCO 2 - o relatório das ordens (Parte B) ==========

{BLOCO_2.strip()}

========== BLOCO 3 - o relatório das equipes (Parte C) ==========

{BLOCO_3.strip()}
'''


def caso_da_oficina(linha, t='X'):
    """Os testes da dupla: a linha entra antes da lista das ordens."""
    return mude(OFICINA_7[t], 'Program.cs', ('List<OrdemDeServico> ordens', linha + '\nList<OrdemDeServico> ordens'))


# ---------------------------------------------------------------- AT06 — as séries para assistir (do diagrama para o código)
_P6 = 'AT06_SeriesParaAssistir'
EPISODIO = '''class Episodio
{
    public string Titulo { get; private set; }
    public int Minutos { get; private set; }

    public Episodio(string titulo, int minutos)
    {
        Titulo = titulo;
        Minutos = minutos;
    }
}
'''
SERIE = '''class Serie
{
    public string Titulo { get; private set; }
    public List<Episodio> Episodios { get; private set; }

    public Serie(string titulo)
    {
        Titulo = titulo;
        Episodios = new List<Episodio>();
    }

    public void LancarEpisodio(string titulo, int minutos)
    {
        Episodios.Add(new Episodio(titulo, minutos));
    }

    public int CalcularMinutos()
    {
        int total = 0;

        foreach (Episodio episodio in Episodios)
        {
            total = total + episodio.Minutos;
        }

        return total;
    }
}
'''
LISTA_ASSISTIR = '''class ListaParaAssistir
{
    public string Nome { get; private set; }
    public List<Serie> Series { get; private set; }

    public ListaParaAssistir(string nome)
    {
        Nome = nome;
        Series = new List<Serie>();
    }

    public void Guardar(Serie serie)
    {
        Series.Add(serie);
    }
}
'''
_PROG6 = '''// AT06 - As séries para assistir: do diagrama para o código

Serie abacate = new Serie("Planeta Abacate");
abacate.LancarEpisodio("A semente", 42);
abacate.LancarEpisodio("Sem casca", 45);

Serie serra = new Serie("Resgate na Serra");
serra.LancarEpisodio("O primeiro chamado", 38);

ListaParaAssistir sexta = new ListaParaAssistir("Sexta à noite");
sexta.Guardar(abacate);
sexta.Guardar(serra);

ListaParaAssistir familia = new ListaParaAssistir("Com a família");
familia.Guardar(serra);

List<ListaParaAssistir> listas = new List<ListaParaAssistir>();
listas.Add(sexta);
listas.Add(familia);

foreach (ListaParaAssistir lista in listas)
{
    Console.WriteLine(lista.Nome);

    foreach (Serie serie in lista.Series)
    {
        Console.WriteLine($"- {serie.Titulo}: {serie.Episodios.Count} episódio(s), {serie.CalcularMinutos()} min");
    }
}
'''
AT06 = {'Program.cs': com_using(_P6, _PROG6, 'Listas', 'Series'), 'Series/Episodio.cs': gaveta(_P6, 'Series', EPISODIO),
        'Series/Serie.cs': gaveta(_P6, 'Series', 'class Serie\n{\n    // escreva a classe a partir do diagrama\n}\n'),
        'Listas/ListaParaAssistir.cs': gaveta(_P6, 'Listas', 'class ListaParaAssistir\n{\n    // escreva a classe a partir do diagrama\n}\n', 'Series')}
AT06_SOL = {**AT06, 'Series/Serie.cs': gaveta(_P6, 'Series', SERIE), 'Listas/ListaParaAssistir.cs': gaveta(_P6, 'Listas', LISTA_ASSISTIR, 'Series')}

# ---------------------------------------------------------------- onde cada projeto fica
_nome = lambda projeto, de: renomeie(projeto, de, de + '_solucao')
PROGRAMAS = {
    ALUNO / 'AT01_MochilaCheia': AT01,
    ALUNO / 'Exemplo_GrupoDaTurma': EXEMPLO,
    ALUNO / 'AT03_TimeDaEscola': AT03,
    ALUNO / 'AT04_Campeonato': AT04,
    ALUNO / 'AT06_SeriesParaAssistir': AT06,
    GAB / 'AT01_MochilaCheia_solucao': AT01_SOL,
    GAB / 'AT03_TimeDaEscola_solucao': _nome(AT03_SOL, _P3),
    GAB / 'AT04_Campeonato_solucao': _nome(AT04_SOL, _P4),
    GAB / 'AT06_SeriesParaAssistir_solucao': _nome(AT06_SOL, _P6),
    GAB / 'Turno_X' / SOLUCAO: OFICINA_7['X'],
    GAB / 'Turno_Y' / SOLUCAO: OFICINA_7['Y'],
    DOC / 'PontoDePartida_Aula6' / SOLUCAO: c6.PROVA['X'],
}
_T3, _T4, _M = 'Times/Time.cs', 'Partidas/Partida.cs', 'Maquinas/Maquina.cs'
_SEM_NEW3 = ('            Elenco = new List<Jogador>();   // nasce vazia\n', '')
VARIANTES = {
    'AT01_chave': AT01_CHAVE,
    'AT03_passo6': AT03_PASSO6,
    'AT03_sem_a_escola': AT03_SEM_ESCOLA,
    'AT04_minuto_200': caso4('decisao.RegistrarGol(200, bia);'),
    'AT05_ParteA_X': A['X'], 'AT05_ParteA_Y': A['Y'], 'AT05_ParteB_X': B['X'], 'AT05_ParteB_Y': B['Y'],
    'AT05_T1_ordem_concluida': caso_da_oficina('ordem101.AdicionarServico("Limpar o painel", 10);'),
    'AT05_T2_tempo_zero': caso_da_oficina('ordem103.AdicionarServico("Limpar o painel", 0);'),
    'AT05_T3_ordem_iniciada': caso_da_oficina('ordem104.AdicionarServico("Limpar o painel", 10);'),
    'AT05_T4_telefone_por_fora': caso_da_oficina('carla.Telefone = "ramal 40";'),
    # os erros que mais aparecem
    'ERRO_01_length': mude(A['X'], 'Program.cs', (BLOCO_1, _LACO_M_ANTIGO)),
    'ERRO_02_chaves_do_vetor': AT01_SOL.replace('new List<string>();   // nasce vazia', '{ "Poção", "Escudo" };'),
    'ERRO_03_sem_new': mude(AT03_SOL, _T3, _SEM_NEW3),
    'ERRO_04_new_no_metodo': mude(AT03_SOL, _T3, _SEM_NEW3, ('            Elenco.Add(jogador);', '            Elenco = new List<Jogador>();\n            Elenco.Add(jogador);')),
    'ERRO_05_add_do_texto': mude(AT03_SOL, 'Program.cs', ('escola.Convocar(caio);', 'escola.Convocar("Caio");')),
    'ERRO_06_construtor_antigo': {**B['X'], 'Program.cs': A['X']['Program.cs']},
    'ERRO_07_sem_using': mude(OFICINA_7['X'], 'Program.cs', (f'using {SOLUCAO}.Equipes;\n', '')),
    'ERRO_08_porta_dos_fundos': caso_da_oficina('ordem101.Servicos.Add(new Servico("Pintar a grade", 30));'),
    'ERRO_09_count_com_parenteses': AT01_SOL.replace('{mochila.Count}', '{mochila.Count()}'),
    'ERRO_10_foreach_no_lugar_errado': mude(AT03_SOL, 'Program.cs', ('foreach (Jogador jogador in time.Elenco)', 'foreach (Jogador jogador in time)')),
    'ERRO_11_lista_por_fora': mude(AT03_SOL, 'Program.cs', ('bia.Machucar();\n', 'escola.Elenco = new List<Jogador>();\n')),
    'ERRO_12_mesmo_jogador_duas_vezes': mude(AT03_SOL, 'Program.cs', ('escola.Convocar(lia);\n', 'escola.Convocar(lia);\nescola.Convocar(lia);\n')),
    # para o docente: o que perguntam
    'EXTRA_posicao_na_lista': AT01_SOL + 'Console.WriteLine(mochila[1]);\n',
    'EXTRA_remove': AT01_SOL.replace('// achou uma chave\n', '// achou uma chave\nmochila.Remove("Poção");   // usou a poção\n'),
    'EXTRA_posicao_que_nao_existe': AT01_SOL + 'Console.WriteLine(mochila[4]);\n',
    'EXTRA_gol_solto': caso4('Gol solto = new Gol(50, bia);'),
}

# ---------------------------------------------------------------- o roteiro do Git, com as duas pessoas da dupla
MSG_1, MSG_2, MSG_3 = 'A ordem tem vários serviços, com o tempo de cada um', 'A equipe guarda os seus técnicos', 'Diagrama de classes, versão 2'


def diagrama_da_oficina(destino):
    """A versão 2 do diagrama (feita por drawio_be_a007.py), na pasta Diagramas do projeto."""
    destino.mkdir(parents=True, exist_ok=True)
    for ext in ('drawio', 'png'):
        origem = DOC / 'Gabaritos' / 'drawio' / f'AT05_Oficina_v2_solucao.{ext}'
        if origem.exists():
            shutil.copyfile(origem, destino / f'Diagrama_de_Classes.{ext}')


def roteiro_git():
    """A Ana tem o repositório da SA1. O Beto clona, e cada pessoa grava a sua parte."""
    raiz = BUILD / 'BE'
    ana, remoto = raiz / 'ana' / SOLUCAO, raiz / 'remoto' / 'cadastro-da-oficina.git'
    autora = lambda c: {**c, 'Program.cs': c['Program.cs'].replace('empresa fictícia)\n', 'empresa fictícia)\n// Dupla: Ana Souza e Beto Lima\n', 1)}

    def grave(pasta, codigo):
        for arq, texto in autora(codigo).items():
            (pasta / arq).parent.mkdir(exist_ok=True)
            (pasta / arq).write_text(texto, encoding='utf-8-sig')

    base.escrever(ana, c6.PROVA['X'])
    r = c9.RoteiroFixo('AT05', ana)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    c5.diagramas_da_oficina(ana / 'Diagramas')
    r.git('add', '.')
    r.git('commit', '-m', c6.MSG_2)
    r.git('branch', '-M', 'main')
    r.git('remote', 'add', 'origin', '../../remoto/cadastro-da-oficina.git')
    r.git('push', '-u', 'origin', 'main')
    (raiz / 'beto').mkdir()
    b = c9.RoteiroFixo('AT05 Beto', raiz / 'beto')
    b.git('clone', '../remoto/cadastro-da-oficina.git')
    b.pasta = raiz / 'beto' / 'cadastro-da-oficina'
    b.git('config', 'user.name', 'Beto Lima')
    b.git('config', 'user.email', 'beto.lima@example.com')
    grave(ana, B['X'])                                   # Partes A e B, com a Ana no teclado
    for args in (('status',), ('add', '.'), ('commit', '-m', MSG_1), ('push',)):
        r.git(*args)
    b.git('pull')
    grave(b.pasta, OFICINA_7['X'])                       # Parte C, com o Beto no teclado
    for args in (('status',), ('add', '.'), ('commit', '-m', MSG_2), ('push',)):
        b.git(*args)
    diagrama_da_oficina(b.pasta / 'Diagramas')           # Parte D, ainda com o Beto
    b.git('status', '--short')
    for args in (('add', '.'), ('commit', '-m', MSG_3), ('push',)):
        b.git(*args)
    b.git('log', '--oneline')
    b.git('shortlog', '-sn', 'HEAD')
    # o que acontece se a pessoa esquece o pull: o envio é recusado
    r.git('commit', '--allow-empty', '-m', 'Teste sem o pull')
    r.git('push', checar=False)
    r.git('reset', '--hard', 'HEAD~1')                   # só no teste: volta ao ponto certo
    r.git('pull')
    marca = lambda quem, passos: [{**p, 'quem': quem} for p in passos]
    return marca('Ana', r.passos) + marca('Beto', b.passos)


_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # os programas curtos do Material Teórico são testados a partir do próprio texto
    for _n, _cod in re.findall(r'<!-- programa: (\w+) -->\s*```csharp\n(.*?)```', _MT.read_text(encoding='utf-8'), re.S):
        VARIANTES['MT_' + _n] = _cod

if __name__ == '__main__':
    base.gerar(AULA, PROGRAMAS)
    (ALUNO / 'AT05_BlocosParaCopiar.txt').write_text(BLOCOS, encoding='utf-8-sig')
    for t in 'XY':
        diagrama_da_oficina(GAB / f'Turno_{t}' / SOLUCAO / 'Diagramas')
    c5.diagramas_da_oficina(DOC / 'PontoDePartida_Aula6' / SOLUCAO / 'Diagramas')
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        nomes = {(p.name if p.name != SOLUCAO else p.parent.name): c for p, c in PROGRAMAS.items()}
        base.testar(BUILD, {**nomes, **VARIANTES}, roteiro_git, sys.argv[2:])
