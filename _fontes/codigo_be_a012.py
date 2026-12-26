# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 12 de Programação Back-End (entrega da SA2, apresentação e recuperação do semestre) e testa tudo.

Sequência: quantos arquivos mudam? (AT01, com a demonstração do ninja); a prova prática em dupla, com o equipamento surpresa (AT02: ponte
rolante no cartão X, serra de fita no Y); dois minutos de oficina (AT03); o roteiro de recuperação (AT04); a vitrine do projeto (AT05); o
painel que outro programa vai ler (AT06). A recuperação da SA2 tem outro tema: o clube do bairro, em quatro partes com código.

Regra única da aula: um tipo novo entra com uma classe nova e poucas linhas no Program.cs. Nenhuma classe que já existia é aberta.

Uso: python codigo_be_a012.py testar NOME...     refaz só os programas indicados
     python codigo_be_a012.py testar             compila e executa tudo em build/be_a012 e refaz o roteiro do Git
     python codigo_be_a012.py                    só gera os arquivos
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import codigo_a009 as cg9
import codigo_be_a005 as c5
import codigo_be_a009 as c9
import codigo_be_a011 as c11
import codigo_be_base as base
from codigo_be_a001 import UC
from codigo_be_a004 import SOLUCAO, com_using, gaveta, mude, renomeie

AULA = UC / 'Aula_012'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
AVAL = AULA / 'Avaliacao'
GAB = DOC / 'Gabaritos' / 'Codigo'
RECUP = AVAL / 'Recuperacao_SA2'
BUILD = c5.BUILD.parent / 'be_a012'
_ARQ = BUILD / 'execucoes.json'
JSON = c11.JSON
troca = c11.base_troca

# ---------------------------------------------------------------- demonstração da E2 — chega o ninja
_PD, _PN = 'Demonstracao_TodosAtacam', 'Exemplo_ChegouONinja'
NINJA = '''class Ninja : Personagem
{
    public int Bombas { get; private set; }   // de fumaça

    public Ninja(string nome) : base(nome)
    {
        Bombas = 3;
    }

    public override string Atacar()
    {
        Bombas = Bombas - 1;
        return "some na fumaça e volta, 35 de dano";
    }
}
'''
_DEMO = {**c9.AT03_SOL, 'Program.cs': c9.AT03_SOL['Program.cs'].replace('// AT03 - Todos atacam, cada um do seu jeito\n', '// O time da Aula 9: todos atacam, cada um do seu jeito\n')}
_de = next(m for m in re.findall(r'using (\w+)\.Personagens;', _DEMO['Program.cs']))
DEMO = renomeie(_DEMO, _de, _PD)
DEMO_NINJA = {**mude(DEMO, 'Program.cs', ('Curandeiro lia = new Curandeiro("Lia");\n', 'Curandeiro lia = new Curandeiro("Lia");\nNinja kai = new Ninja("Kai");\n'),
                     ('grupo.Add(lia);\n', 'grupo.Add(lia);\ngrupo.Add(kai);\n')), 'Personagens/Ninja.cs': gaveta(_PD, 'Personagens', NINJA)}

# ---------------------------------------------------------------- AT02 — o equipamento surpresa
_CLASSE = '''class {classe} : Equipamento
{{
    const int {maxima} = {faixa};   // em {un}: o que {sensor} consegue medir

    public int {limite} {{ get; private set; }}   // em {un}
    public int {ultima} {{ get; private set; }}   // em {un}

    public {classe}(string nome, int limite, int ano) : base(nome, ano)
    {{
        if (limite < 1 || limite > {maxima})
        {{
            throw new ArgumentException($"Limite inválido na {{nome}}: {{limite}} {un}. Use de 1 a {{{maxima}}}.");
        }}

        {limite} = limite;
    }}

    public void {metodo}(int {par})
    {{
        if ({par} < 0 || {par} > {maxima})
        {{
            throw new ArgumentException($"{medida} inválida na {{Nome}}: {{{par}}} {un}. Use de 0 a {{{maxima}}}.");
        }}

        {ultima} = {par};
    }}

    public override string Inspecionar()
    {{
        string medidas = $"{{{ultima}}} {un} (até {{{limite}}})";

        if ({ultima} > {limite})
        {{
            return $"ACIMA DO LIMITE: {{medidas}}";
        }}
        else
        {{
            return $"Dentro do limite: {{medidas}}";
        }}
    }}
}}
'''
SURPRESA = {
    'X': dict(classe='PonteRolante', prefixo='PONTE', var='ponte', maxima='CargaMaxima', faixa=10000, un='kg', sensor='a balança', limite='LimiteDeCarga', ultima='UltimaCarga',
              metodo='RegistrarCarga', par='carga', medida='Carga', maquinas=(('01', 5000, 2018, 5000), ('02', 3200, 2022, 3500)),
              tecnico='Davi Reis', servicos=(('Trocar o cabo de aço', 90), ('Testar o freio', 30))),
    'Y': dict(classe='SerraDeFita', prefixo='SERRA', var='serra', maxima='VelocidadeMaxima', faixa=120, un='m/min', sensor='o medidor', limite='LimiteDeVelocidade', ultima='UltimaVelocidade',
              metodo='RegistrarVelocidade', par='velocidade', medida='Velocidade', maquinas=(('01', 90, 2020, 90), ('02', 60, 2023, 75)),
              tecnico='Carla Dias', servicos=(('Trocar a lâmina', 40), ('Alinhar as guias', 50))),
}
CLASSE = {t: _CLASSE.format(**s) for t, s in SURPRESA.items()}


def objetos(t):
    """As linhas novas do Program.cs, depois do último torno."""
    s = SURPRESA[t]
    v = lambda n: f'{s["var"]}{n}'
    return ('\n// o equipamento surpresa\n' + ''.join(f'{s["classe"]} {v(n)} = new {s["classe"]}("{s["prefixo"]}-{n}", {lim}, {ano});\n' for n, lim, ano, _ in s['maquinas'])
            + ''.join(f'{v(n)}.{s["metodo"]}({med});\n' for n, _, _, med in s['maquinas']) + ''.join(f'equipamentos.Add({v(n)});\n' for n, *_ in s['maquinas']))


_ULTIMO_TORNO, _LINHA_11 = 'equipamentos.Add(torno02);\n', '// Aula 11: as ordens ficam guardadas no arquivo ordens.json.\n'
_LINHA_12 = '// Aula 12: versão entregue da SA2.\n'


def parte_a(t, classe=None, linhas=None):
    s = SURPRESA[t]
    p = mude(c11.OFICINA_11[t], 'Program.cs', (_ULTIMO_TORNO, _ULTIMO_TORNO + (objetos(t) if linhas is None else linhas)))
    return {**p, f'Maquinas/{s["classe"]}.cs': gaveta(SOLUCAO, 'Maquinas', classe or CLASSE[t])}


A = {t: parte_a(t) for t in 'XY'}
OFICINA_12 = {t: mude(A[t], 'Program.cs', (_LINHA_11, _LINHA_11 + _LINHA_12)) for t in 'XY'}


# ---------------------------------------------------------------- os arquivos de ordens
def _conclua(texto, numero):
    i = texto.index(f'"Numero": {numero}')
    j = texto.index('"Status": "', i) + len('"Status": "')
    return texto[:j] + 'Concluida' + texto[texto.index('"', j):]


def ordem_111(t):
    """A ordem nova, como a dupla escreve no arquivo."""
    s = SURPRESA[t]
    servicos = ',\n'.join(f'      {{\n        "Descricao": "{d}",\n        "Minutos": {m}\n      }}' for d, m in s['servicos'])
    return (f'  {{\n    "Numero": 111,\n    "Equipamento": "{s["prefixo"]}-02",\n    "Tecnico": "{s["tecnico"]}",\n    "Status": "EmAndamento",\n'
            f'    "Servicos": [\n{servicos}\n    ]\n  }}')


_lida = lambda t: (UC / 'Aula_011/Material_do_Docente/Gabaritos/Codigo' / f'Turno_{t}' / SOLUCAO / 'ordens.json').read_text(encoding='utf-8').replace('\r\n', '\n')
ORDENS_11 = {t: _conclua(_lida(t), 108) for t in 'XY'}          # como a oficina ficou depois da Aula 11: a 108 concluída
assert all(x.endswith('  }\n]') for x in ORDENS_11.values())
ORDENS_12 = {t: ORDENS_11[t][:-2] + ',\n' + ordem_111(t) + '\n]' for t in 'XY'}
ORDENS_ERRO = {t: ORDENS_12[t].replace('"Numero": 111,', '"Numero": 111') for t in 'XY'}

# ---------------------------------------------------------------- AT06 — o painel que outro programa vai ler
_P6 = 'AT06_PainelDaOficina'
_ORDEM_LIDA = '''class OrdemLida   // combina com o ordens.json da oficina
{
    public int Numero { get; private set; }
    public string Equipamento { get; private set; }
    public string Tecnico { get; private set; }
    public string Status { get; private set; }
    public List<ServicoLido> Servicos { get; private set; }

    public OrdemLida(int numero, string equipamento, string tecnico, string status, List<ServicoLido> servicos)
    {
        Numero = numero;
        Equipamento = equipamento;
        Tecnico = tecnico;
        Status = status;
        Servicos = servicos;
    }

    public int CalcularMinutos()
    {
        return Servicos.Sum(servico => servico.Minutos);
    }
}
'''
_SERVICO_LIDO = '''class ServicoLido
{
    public string Descricao { get; private set; }
    public int Minutos { get; private set; }

    public ServicoLido(string descricao, int minutos)
    {
        Descricao = descricao;
        Minutos = minutos;
    }
}
'''
_COMECO6 = '''// AT06 - O painel da oficina (complementar)
// O ordens.json foi gravado pelo sistema da oficina. Este é outro programa.

string lido = File.ReadAllText("../../../ordens.json");
List<OrdemLida> ordens = JsonSerializer.Deserialize<List<OrdemLida>>(lido)
    ?? new List<OrdemLida>();

Console.WriteLine($"Ordens no arquivo: {ordens.Count}");
'''
_SOL6 = '''
List<OrdemLida> pendentes = ordens.Where(ordem => ordem.Status != "Concluida").ToList();

var painel = new
{
    Ordens = ordens.Count,
    Pendentes = pendentes.Count,
    MinutosQueFaltam = pendentes.Sum(ordem => ordem.CalcularMinutos()),
    PorTecnico = pendentes
        .Where(ordem => ordem.Tecnico != "")
        .GroupBy(ordem => ordem.Tecnico)
        .Select(monte => new { Tecnico = monte.Key, Ordens = monte.Count() })
        .ToList()
};

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;

string texto = JsonSerializer.Serialize(painel, formato);
File.WriteAllText("../../../painel.json", texto);
Console.WriteLine(texto);
'''
_dados6 = {'Ordens/OrdemLida.cs': gaveta(_P6, 'Ordens', _ORDEM_LIDA), 'Ordens/ServicoLido.cs': gaveta(_P6, 'Ordens', _SERVICO_LIDO), 'ordens.json': ORDENS_12['X'] + '\n'}
AT06 = {'Program.cs': JSON + com_using(_P6, _COMECO6, 'Ordens'), **_dados6}
AT06_SOL = {'Program.cs': JSON + com_using(_P6, _COMECO6 + _SOL6, 'Ordens'), **_dados6}

# ---------------------------------------------------------------- recuperação da SA2 — o clube do bairro (fictício)
# Parte 1 (CR01): a fila de if vira herança, interface e polimorfismo
_C1 = 'Clube_ComIf'
_ESPACO_IF = '''class Espaco
{
    public string Nome { get; private set; }
    public string Tipo { get; private set; }   // "quadra" ou "piscina"
    public int Limite { get; private set; }    // na quadra, pessoas; na piscina, a temperatura mínima
    public int Medida { get; private set; }

    public Espaco(string nome, string tipo, int limite)
    {
        Nome = nome;
        Tipo = tipo;
        Limite = limite;
    }

    public void Registrar(int medida)
    {
        Medida = medida;
    }

    public string Conferir()
    {
        if (Tipo == "quadra")
        {
            if (Medida > Limite)
            {
                return $"LOTADA: {Medida} pessoas (até {Limite})";
            }
            else
            {
                return $"Tudo certo: {Medida} pessoas (até {Limite})";
            }
        }
        else
        {
            if (Medida < Limite)
            {
                return $"FRIA: {Medida} °C (mínimo {Limite})";
            }
            else
            {
                return $"Tudo certo: {Medida} °C (mínimo {Limite})";
            }
        }
    }
}
'''
_LISTA_IF = '''// Recuperação da SA2, Parte 1 - O clube do bairro (fictício)

Espaco quadra01 = new Espaco("QUADRA-01", "quadra", 12);
Espaco quadra02 = new Espaco("QUADRA-02", "quadra", 12);
Espaco piscina01 = new Espaco("PISCINA-01", "piscina", 26);
Espaco piscina02 = new Espaco("PISCINA-02", "piscina", 26);

quadra01.Registrar(10);
quadra02.Registrar(15);
piscina01.Registrar(27);
piscina02.Registrar(24);

List<Espaco> espacos = new List<Espaco>();
espacos.Add(quadra01);
espacos.Add(quadra02);
espacos.Add(piscina01);
espacos.Add(piscina02);

Console.WriteLine("CONFERÊNCIA DO DIA");

foreach (Espaco espaco in espacos)
{
    Console.WriteLine($"{espaco.Nome,-12}{espaco.Conferir()}");
}
'''
CLUBE_1 = {'Program.cs': com_using(_C1, _LISTA_IF, 'Espacos'), 'Espacos/Espaco.cs': gaveta(_C1, 'Espacos', _ESPACO_IF)}
_ESPACO = '''abstract class Espaco : IConferivel
{
    public string Nome { get; private set; }

    public Espaco(string nome)
    {
        Nome = nome;
    }

    public abstract string Conferir();
}
'''
_ICONFERIVEL = '''interface IConferivel
{
    string Nome { get; }
    string Conferir();
}
'''
_DE_PESSOAS = '''class {classe} : Espaco
{{
    public int LimiteDePessoas {{ get; private set; }}
    public int Pessoas {{ get; private set; }}

    public {classe}(string nome, int limite) : base(nome)
    {{
        LimiteDePessoas = limite;
    }}

    public void RegistrarPessoas(int pessoas)
    {{
        Pessoas = pessoas;
    }}

    public override string Conferir()
    {{
        if (Pessoas > LimiteDePessoas)
        {{
            return $"LOTADA: {{Pessoas}} pessoas (até {{LimiteDePessoas}})";
        }}
        else
        {{
            return $"Tudo certo: {{Pessoas}} pessoas (até {{LimiteDePessoas}})";
        }}
    }}
}}
'''
_PISCINA = '''class Piscina : Espaco
{
    public int TemperaturaMinima { get; private set; }   // em °C
    public int Temperatura { get; private set; }         // em °C

    public Piscina(string nome, int minima) : base(nome)
    {
        TemperaturaMinima = minima;
    }

    public void RegistrarTemperatura(int temperatura)
    {
        Temperatura = temperatura;
    }

    public override string Conferir()
    {
        if (Temperatura < TemperaturaMinima)
        {
            return $"FRIA: {Temperatura} °C (mínimo {TemperaturaMinima})";
        }
        else
        {
            return $"Tudo certo: {Temperatura} °C (mínimo {TemperaturaMinima})";
        }
    }
}
'''
_PISTA = '''class Pista : Espaco
{
    public int Rampas { get; private set; }
    public int RampasSoltas { get; private set; }

    public Pista(string nome, int rampas) : base(nome)
    {
        Rampas = rampas;
    }

    public void RegistrarRampasSoltas(int soltas)
    {
        RampasSoltas = soltas;
    }

    public override string Conferir()
    {
        if (RampasSoltas > 0)
        {
            return $"INTERDITADA: {RampasSoltas} de {Rampas} rampas soltas";
        }
        else
        {
            return $"Tudo certo: {Rampas} rampas firmes";
        }
    }
}
'''
_PLACAR = '''class Placar : IConferivel
{
    public string Nome { get; private set; }
    public int Lampadas { get; private set; }
    public int Acesas { get; private set; }

    public Placar(string nome, int lampadas)
    {
        Nome = nome;
        Lampadas = lampadas;
    }

    public void RegistrarAcesas(int acesas)
    {
        Acesas = acesas;
    }

    public string Conferir()
    {
        if (Acesas < Lampadas)
        {
            return $"COM DEFEITO: {Acesas} de {Lampadas} lâmpadas acesas";
        }
        else
        {
            return $"Tudo certo: {Lampadas} lâmpadas acesas";
        }
    }
}
'''
_LISTA_1 = _LISTA_IF
for _a, _b in (('Espaco quadra01 = new Espaco("QUADRA-01", "quadra", 12)', 'Quadra quadra01 = new Quadra("QUADRA-01", 12)'), ('Espaco quadra02 = new Espaco("QUADRA-02", "quadra", 12)', 'Quadra quadra02 = new Quadra("QUADRA-02", 12)'),
               ('Espaco piscina01 = new Espaco("PISCINA-01", "piscina", 26)', 'Piscina piscina01 = new Piscina("PISCINA-01", 26)'), ('Espaco piscina02 = new Espaco("PISCINA-02", "piscina", 26)', 'Piscina piscina02 = new Piscina("PISCINA-02", 26)'),
               ('quadra01.Registrar(', 'quadra01.RegistrarPessoas('), ('quadra02.Registrar(', 'quadra02.RegistrarPessoas('), ('piscina01.Registrar(', 'piscina01.RegistrarTemperatura('), ('piscina02.Registrar(', 'piscina02.RegistrarTemperatura(')):
    _LISTA_1 = troca(_LISTA_1, (_a, _b))
_QUADRA = _DE_PESSOAS.format(classe='Quadra')
CLUBE_1_P4 = {'Program.cs': com_using(_C1, _LISTA_1, 'Espacos'), 'Espacos/Espaco.cs': gaveta(_C1, 'Espacos', _ESPACO.replace(' : IConferivel', '')),
              'Espacos/Quadra.cs': gaveta(_C1, 'Espacos', _QUADRA), 'Espacos/Piscina.cs': gaveta(_C1, 'Espacos', _PISCINA)}
_COM_PISTA = troca(_LISTA_1, ('piscina02.RegistrarTemperatura(24);\n', 'piscina02.RegistrarTemperatura(24);\n\nPista pista01 = new Pista("PISTA-01", 5);\npista01.RegistrarRampasSoltas(1);\n'),
                   ('espacos.Add(piscina02);\n', 'espacos.Add(piscina02);\nespacos.Add(pista01);\n'))
CLUBE_1_P5 = {**CLUBE_1_P4, 'Program.cs': com_using(_C1, _COM_PISTA, 'Espacos'), 'Espacos/Pista.cs': gaveta(_C1, 'Espacos', _PISTA)}
_FIM_1 = troca(_COM_PISTA, ('Console.WriteLine("CONFERÊNCIA DO DIA");\n', '''Placar placar01 = new Placar("PLACAR-01", 120);
placar01.RegistrarAcesas(118);

List<IConferivel> conferencia = new List<IConferivel>();   // cabe quem sabe se conferir

foreach (Espaco espaco in espacos)
{
    conferencia.Add(espaco);
}

conferencia.Add(placar01);

Console.WriteLine("CONFERÊNCIA DO DIA");
'''), ('foreach (Espaco espaco in espacos)\n{\n    Console.WriteLine($"{espaco.Nome,-12}{espaco.Conferir()}");', 'foreach (IConferivel item in conferencia)\n{\n    Console.WriteLine($"{item.Nome,-12}{item.Conferir()}");'))
CLUBE_1_SOL = {'Program.cs': com_using(_C1, _FIM_1, 'Conferencias', 'Espacos'), 'Espacos/Espaco.cs': f'using {_C1}.Conferencias;\n\n' + gaveta(_C1, 'Espacos', _ESPACO),
               'Espacos/Quadra.cs': gaveta(_C1, 'Espacos', _QUADRA), 'Espacos/Piscina.cs': gaveta(_C1, 'Espacos', _PISCINA), 'Espacos/Pista.cs': gaveta(_C1, 'Espacos', _PISTA),
               'Conferencias/IConferivel.cs': gaveta(_C1, 'Conferencias', _ICONFERIVEL), 'Conferencias/Placar.cs': gaveta(_C1, 'Conferencias', _PLACAR)}

# Parte 2 (CR02): as reservas que não se perdem
_C2 = 'Clube_Reservas'
_RESERVA = '''class Reserva
{
    public int Numero { get; private set; }
    public string Espaco { get; private set; }
    public string Pessoa { get; private set; }
    public bool Paga { get; private set; }

    public Reserva(int numero, string espaco, string pessoa)
    {
        Numero = numero;
        Espaco = espaco;
        Pessoa = pessoa;
    }

    public void Pagar()
    {
        Paga = true;
    }
}
'''
_RESERVA_CERTA = troca(_RESERVA, ('string pessoa)', 'string pessoa, bool paga)'), ('        Pessoa = pessoa;\n', '        Pessoa = pessoa;\n        Paga = paga;\n'))
_ARQ_RESERVAS = '''class ArquivoDeReservas
{
    public string Caminho { get; private set; }
    private JsonSerializerOptions formato = new JsonSerializerOptions();

    public ArquivoDeReservas(string caminho)
    {
        Caminho = caminho;
        formato.WriteIndented = true;   // um dado por linha
    }

    public void Gravar(List<Reserva> reservas)
    {
        // passo 1: transforme a lista em texto e grave no Caminho
    }

    public List<Reserva> Carregar()
    {
        // passo 2: leia o texto do Caminho e transforme em lista
        return new List<Reserva>();
    }

    public void GuardarCopia()   // já está pronto
    {
        File.Copy(Caminho, Caminho.Replace(".json", "_com_erro.json"), true);
    }
}
'''
_ARQ_RESERVAS_1 = troca(_ARQ_RESERVAS, ('        // passo 1: transforme a lista em texto e grave no Caminho\n', '        string texto = JsonSerializer.Serialize(reservas, formato);\n        File.WriteAllText(Caminho, texto);\n'))
_ARQ_RESERVAS_2 = troca(_ARQ_RESERVAS_1, ('''        // passo 2: leia o texto do Caminho e transforme em lista
        return new List<Reserva>();
''', '''        string texto = File.ReadAllText(Caminho);

        return JsonSerializer.Deserialize<List<Reserva>>(texto, formato)
            ?? new List<Reserva>();
'''))
_ABRE2 = '''// Recuperação da SA2, Parte 2 - As reservas do clube do bairro (fictício)

ArquivoDeReservas arquivo = new ArquivoDeReservas("../../../reservas.json");

'''
_CRIA2 = '''List<Reserva> reservas = new List<Reserva>();
reservas.Add(new Reserva(1, "QUADRA-01", "Rita"));
reservas.Add(new Reserva(2, "PISCINA-01", "Caio"));
reservas.Add(new Reserva(3, "QUADRA-02", "Lina"));

reservas.First(reserva => reserva.Numero == 2).Pagar();
'''
_MOSTRA2 = '''
Console.WriteLine("RESERVAS");

foreach (Reserva reserva in reservas)
{
    Console.WriteLine($"{reserva.Numero}  {reserva.Espaco,-12}{reserva.Pessoa,-6}paga: {reserva.Paga}");
}
'''
_GRAVA2 = '''
arquivo.Gravar(reservas);
Console.WriteLine($"{reservas.Count} reservas gravadas.");
'''
_CARREGA2 = 'List<Reserva> reservas = arquivo.Carregar();\n'
_TENTA2 = '''List<Reserva> reservas = new List<Reserva>();

try
{
    reservas = arquivo.Carregar();
}
catch (JsonException erro)
{
    Console.WriteLine($"O reservas.json parou na linha {erro.LineNumber + 1}. Ficou uma cópia em reservas_com_erro.json.");
    arquivo.GuardarCopia();
}
'''
_proj2 = lambda meio, arq, classe=_RESERVA, usa='': {'Program.cs': usa + com_using(_C2, _ABRE2 + meio + _MOSTRA2 + _GRAVA2, 'Arquivos', 'Reservas'),
                                                     'Reservas/Reserva.cs': gaveta(_C2, 'Reservas', classe),
                                                     'Arquivos/ArquivoDeReservas.cs': f'using System.Text.Json;\nusing {_C2}.Reservas;\n\n' + gaveta(_C2, 'Arquivos', arq)}
CLUBE_2 = _proj2(_CRIA2, _ARQ_RESERVAS)
CLUBE_2_P1 = _proj2(_CRIA2, _ARQ_RESERVAS_1)
CLUBE_2_P2 = _proj2(_CARREGA2, _ARQ_RESERVAS_2)
CLUBE_2_P3 = _proj2(_CARREGA2, _ARQ_RESERVAS_2, _RESERVA_CERTA)
CLUBE_2_SOL = _proj2(_TENTA2, _ARQ_RESERVAS_2, _RESERVA_CERTA, JSON)
RESERVAS = '[\n' + ',\n'.join(f'  {{\n    "Numero": {n},\n    "Espaco": "{e}",\n    "Pessoa": "{p}",\n    "Paga": {g}\n  }}'
                              for n, e, p, g in ((1, 'QUADRA-01', 'Rita', 'false'), (2, 'PISCINA-01', 'Caio', 'true'), (3, 'QUADRA-02', 'Lina', 'false'))) + '\n]'

# Parte 3 (CR03): o código para desenhar, com herança, composição e agregação
_C3 = 'Clube_ParaDesenhar'
_ESPACO_3 = '''abstract class Espaco
{
    public string Nome { get; private set; }
    public List<Horario> Horarios { get; private set; }

    public Espaco(string nome)
    {
        Nome = nome;
        Horarios = new List<Horario>();   // nasce vazia
    }

    public void AbrirHorario(string hora)
    {
        Horarios.Add(new Horario(hora));   // o horário nasce aqui dentro
    }

    public abstract string Conferir();
}
'''
_HORARIO = '''class Horario
{
    public string Hora { get; private set; }
    public bool Livre { get; private set; }

    public Horario(string hora)
    {
        Hora = hora;
        Livre = true;
    }
}
'''
_JOGADOR = '''class Jogador
{
    public string Nome { get; private set; }
    public int Camisa { get; private set; }

    public Jogador(string nome, int camisa)
    {
        Nome = nome;
        Camisa = camisa;
    }
}
'''
_TIME = '''class Time
{
    public string Nome { get; private set; }
    public List<Jogador> Jogadores { get; private set; }

    public Time(string nome)
    {
        Nome = nome;
        Jogadores = new List<Jogador>();   // nasce vazia
    }

    public void Incluir(Jogador jogador)
    {
        Jogadores.Add(jogador);   // o jogador já existia
    }
}
'''
CLUBE_3 = {'Program.cs': com_using(_C3, '''// Recuperação da SA2, Parte 3 - O clube para desenhar

Quadra quadra01 = new Quadra("QUADRA-01", 12);
quadra01.AbrirHorario("18:00");
quadra01.AbrirHorario("19:00");
quadra01.RegistrarPessoas(10);

Piscina piscina01 = new Piscina("PISCINA-01", 26);
piscina01.AbrirHorario("07:00");
piscina01.RegistrarTemperatura(27);

List<Espaco> espacos = new List<Espaco>();
espacos.Add(quadra01);
espacos.Add(piscina01);

foreach (Espaco espaco in espacos)
{
    Console.WriteLine($"{espaco.Nome}: {espaco.Horarios.Count} horário(s). {espaco.Conferir()}");
}

Jogador rita = new Jogador("Rita", 7);
Jogador caio = new Jogador("Caio", 10);

Time azul = new Time("Time Azul");
azul.Incluir(rita);
azul.Incluir(caio);

Console.WriteLine($"{azul.Nome}: {azul.Jogadores.Count} jogadores");
''', 'Espacos', 'Times'), **{f'Espacos/{n}.cs': gaveta(_C3, 'Espacos', t) for n, t in (('Espaco', _ESPACO_3), ('Horario', _HORARIO), ('Quadra', _QUADRA), ('Piscina', _PISCINA))},
           **{f'Times/{n}.cs': gaveta(_C3, 'Times', t) for n, t in (('Jogador', _JOGADOR), ('Time', _TIME))}}

# Parte 4 (CR04): um código que funciona e ninguém quer ler
_C4 = 'Clube_CodigoSujo'
_INSCRICAO = '''class Inscricao
{
    public string Pessoa { get; private set; }
    public string Modalidade { get; private set; }

    public Inscricao(string pessoa, string modalidade)
    {
        Pessoa = pessoa;
        Modalidade = modalidade;
    }
}
'''
_GENTE = (('Rita', 'futsal'), ('Caio', 'natação'), ('Lina', 'skate'), ('Teo', 'futsal'), ('Nara', 'natação'), ('Davi', 'skate'))
_sujo = lambda x, y, mod, preco: f'''
int {x} = 0;
int {y} = 0;
foreach (Inscricao i in l)
{{
    if (i.Modalidade == "{mod}")
    {{
        {x} = {x} + 1;
        {y} = {y} + {preco};
    }}
}}
Console.WriteLine($"{mod}: {{{x}}} inscrições, {{{y}}} reais");
'''
_adds = lambda v: ''.join(f'{v}.Add(new Inscricao("{p}", "{m}"));\n' for p, m in _GENTE)
CLUBE_4 = {'Program.cs': com_using(_C4, '// Recuperação da SA2, Parte 4 - As inscrições do clube\n\nList<Inscricao> l = new List<Inscricao>();\n' + _adds('l') + '\nConsole.WriteLine("INSCRIÇÕES DO MÊS");\n'
                                   + _sujo('x', 'y', 'futsal', 70) + _sujo('x2', 'y2', 'natação', 90) + _sujo('x3', 'y3', 'skate', 50) + '\nConsole.WriteLine($"Total: {y + y2 + y3} reais");\n', 'Inscricoes'),
           'Inscricoes/Inscricao.cs': gaveta(_C4, 'Inscricoes', _INSCRICAO)}
_MODALIDADE = '''class Modalidade
{
    public string Nome { get; private set; }
    public int Mensalidade { get; private set; }   // em reais

    public Modalidade(string nome, int mensalidade)
    {
        Nome = nome;
        Mensalidade = mensalidade;
    }
}
'''
CLUBE_4_SOL = {**CLUBE_4, 'Program.cs': com_using(_C4, '// Recuperação da SA2, Parte 4 - As inscrições do clube\n\nList<Inscricao> inscricoes = new List<Inscricao>();\n' + _adds('inscricoes') + '''
List<Modalidade> modalidades = new List<Modalidade>();
modalidades.Add(new Modalidade("futsal", 70));
modalidades.Add(new Modalidade("natação", 90));
modalidades.Add(new Modalidade("skate", 50));

Console.WriteLine("INSCRIÇÕES DO MÊS");
int total = 0;

foreach (Modalidade modalidade in modalidades)
{
    int inscritos = inscricoes.Count(inscricao => inscricao.Modalidade == modalidade.Nome);
    int valor = inscritos * modalidade.Mensalidade;
    total = total + valor;
    Console.WriteLine($"{modalidade.Nome}: {inscritos} inscrições, {valor} reais");
}

Console.WriteLine($"Total: {total} reais");
''', 'Inscricoes'), 'Inscricoes/Modalidade.cs': gaveta(_C4, 'Inscricoes', _MODALIDADE)}

# ---------------------------------------------------------------- onde cada projeto fica
_sol = lambda p, de: renomeie(p, de, de + '_solucao')
PROGRAMAS = {
    ALUNO / _PN: renomeie(DEMO_NINJA, _PD, _PN),
    ALUNO / _P6: AT06,
    DOC / 'Demonstracao' / _PD: DEMO,
    DOC / 'PontoDePartida_Aula11' / SOLUCAO: {**c11.OFICINA_11['X'], 'ordens.json': ORDENS_11['X']},
    GAB / 'Turno_X' / SOLUCAO: {**OFICINA_12['X'], 'ordens.json': ORDENS_12['X']},
    GAB / 'Turno_Y' / SOLUCAO: {**OFICINA_12['Y'], 'ordens.json': ORDENS_12['Y']},
    GAB / f'{_P6}_solucao': _sol(AT06_SOL, _P6),
    GAB / 'Recuperacao' / f'{_C1}_solucao': _sol(CLUBE_1_SOL, _C1),
    GAB / 'Recuperacao' / f'{_C2}_solucao': {**_sol(CLUBE_2_SOL, _C2), 'reservas.json': RESERVAS},
    GAB / 'Recuperacao' / f'{_C4}_solucao': _sol(CLUBE_4_SOL, _C4),
    RECUP / _C1: CLUBE_1,
    RECUP / _C2: CLUBE_2,
    RECUP / _C3: CLUBE_3,
    RECUP / _C4: CLUBE_4,
}

# ---------------------------------------------------------------- versões com erro, para o gabarito, o guia e o conferidor
_X = SURPRESA['X']
_PR = 'Maquinas/PonteRolante.cs'
_cx = lambda *p: troca(CLASSE['X'], *p)
_metodo = CLASSE['X'][CLASSE['X'].index('\n    public override string Inspecionar()'):CLASSE['X'].rindex('}')]
_vira = lambda t, a, b: {**OFICINA_12['X'], 'Program.cs': troca(OFICINA_12['X']['Program.cs'], (a, b))}
_com_teste = lambda t, linha: mude(OFICINA_12[t], 'Program.cs', ('\nConsole.WriteLine("CADASTRO DA OFICINA");', '\n' + linha + '\n\nConsole.WriteLine("CADASTRO DA OFICINA");'))
_INSPECAO = '    Console.WriteLine($"{item.Nome,-12}{item.Inspecionar()}");\n'
ERROS = {
    'erro_sem_inspecionar': parte_a('X', _cx((_metodo, ''))),
    'erro_sem_base': parte_a('X', _cx((' : base(nome, ano)', ''))),
    'erro_sem_override': parte_a('X', _cx(('public override string', 'public string'))),
    'erro_herda_da_prensa': parte_a('X', _cx((' : Equipamento', ' : Prensa'), ('base(nome, ano)', 'base(nome, limite, ano)'))),
    'erro_maior_ou_igual': parte_a('X', _cx(('UltimaCarga > LimiteDeCarga', 'UltimaCarga >= LimiteDeCarga'))),
    'erro_sem_recusa': parte_a('X', _cx((CLASSE['X'][CLASSE['X'].index('        if (limite < 1'):CLASSE['X'].index('        LimiteDeCarga = limite;')], ''))),
    'erro_esqueceu_o_add': parte_a('X', linhas=objetos('X').replace('equipamentos.Add(ponte02);\n', '')),
    'erro_if_por_tipo': {**OFICINA_12['X'], _PR: gaveta(SOLUCAO, 'Maquinas', _cx(('            return $"ACIMA DO LIMITE: {medidas}";', '            return medidas;'), ('            return $"Dentro do limite: {medidas}";', '            return medidas;'))),
                         'Program.cs': troca(OFICINA_12['X']['Program.cs'], (_INSPECAO, '    if (item.Nome == "PONTE-01")\n    {\n        Console.WriteLine($"{item.Nome,-12}Dentro do limite: {item.Inspecionar()}");\n    }\n'
                                                                             '    else if (item.Nome == "PONTE-02")\n    {\n        Console.WriteLine($"{item.Nome,-12}ACIMA DO LIMITE: {item.Inspecionar()}");\n    }\n'
                                                                             '    else\n    {\n    ' + _INSPECAO + '    }\n'))},
    'erro_mudou_o_equipamento': mude(OFICINA_12['X'], 'Maquinas/Equipamento.cs', ('        public int Ano { get; private set; }\n', '        public int Ano { get; private set; }\n        public int LimiteDeCarga { get; protected set; }\n'))
                                | {_PR: gaveta(SOLUCAO, 'Maquinas', _cx(('    public int LimiteDeCarga { get; private set; }   // em kg\n', '')))},
    'erro_sem_try': mude(OFICINA_12['X'], 'Program.cs', (c11._TENTA5, c11._CARREGA5)),
    'erro_catch_vazio': mude(OFICINA_12['X'], 'Program.cs', (c11._TENTA5, c11._TENTA5[:c11._TENTA5.index('    Console.WriteLine($"O ordens.json')] + '}\n')),
    'erro_sem_formato_na_gravacao': mude(OFICINA_12['X'], c11._AQ, ('(fichas, formato)', '(fichas)')),
}
VARIANTES = {
    'Ninja_Demonstracao': DEMO_NINJA,
    'AT01_AFilaDeIf': c9.AT01 if hasattr(c9, 'AT01') else {},
    'Clube_1_passo4': CLUBE_1_P4, 'Clube_1_passo5': CLUBE_1_P5, 'Clube_2_passo1': CLUBE_2_P1, 'Clube_2_passo2': CLUBE_2_P2, 'Clube_2_passo3': CLUBE_2_P3,
    'T1_X': _com_teste('X', 'PonteRolante teste = new PonteRolante("PONTE-09", 0, 2026);'), 'T1_Y': _com_teste('Y', 'SerraDeFita teste = new SerraDeFita("SERRA-09", 121, 2026);'),
    'T1_X_medida': _com_teste('X', 'ponte01.RegistrarCarga(10001);'), 'T1_Y_medida': _com_teste('Y', 'serra01.RegistrarVelocidade(-1);'),
    'ordem_antes_do_equipamento': c11.OFICINA_11['X'],
    **ERROS,
}

_T, _P = c11._T, c11._PERGUNTA
_com = lambda texto: {'antes': {'ordens.json': texto}}
_LE = {'le': ['ordens.json']}
_d = lambda caso, n, texto=None, **k: _T(caso, digita=f'{n}\n', pergunta=_P, **(_com(texto) if texto else {}), **k)
SESSOES = {
    **{f'Turno_{t}': [_d('Parte A, sem a 111', 0, ORDENS_11[t]), _d('com a 111', 0, ORDENS_12[t], **_LE), _d('concluir a 111', 111, **_LE), _d('abrir de novo', 0),
                      _d('arquivo com erro', 0, ORDENS_ERRO[t], le=['ordens.json', 'ordens_com_erro.json']),
                      _d('faltou a vírgula depois da 110', 0, ORDENS_12[t].replace('  },\n  {\n    "Numero": 111', '  }\n  {\n    "Numero": 111')),
                      _d('nome trocado na 111', 0, ORDENS_12[t].replace(f'{SURPRESA[t]["prefixo"]}-02', f'{SURPRESA[t]["prefixo"]} 02')),
                      _d('status com espaço', 0, ORDENS_12[t].replace('"Numero": 111', '"Numero": 9111').replace('"EmAndamento",\n    "Servicos": [\n      {\n        "Descricao": "' + SURPRESA[t]['servicos'][0][0],
                                                                                                                '"Em andamento",\n    "Servicos": [\n      {\n        "Descricao": "' + SURPRESA[t]['servicos'][0][0]))] for t in 'XY'},
    'ordem_antes_do_equipamento': [_d('com a 111', 0, ORDENS_12['X'])],
    **{n: [_d('com a 111', 0, ORDENS_12['X'], **_LE)] for n in ERROS},
    'erro_sem_try': [_d('com a 111', 0, ORDENS_12['X']), _d('arquivo com erro', 0, ORDENS_ERRO['X'])],
    'erro_catch_vazio': [_d('com a 111', 0, ORDENS_12['X']), _d('arquivo com erro', 0, ORDENS_ERRO['X'], **_LE)],
    'erro_sem_formato_na_gravacao': [_d('primeira', 0, ORDENS_12['X'], **_LE), _d('segunda', 0)],
    **{n: [_d('uma vez', 0, ORDENS_12[n[3]])] for n in ('T1_X', 'T1_Y', 'T1_X_medida', 'T1_Y_medida')},
    f'{_P6}_solucao': [_T('uma vez', le=['painel.json'])],
    'Clube_2_passo1': [_T('uma vez', antes={'reservas.json': None}, le=['reservas.json'])],
    'Clube_2_passo2': [_T('primeira', antes={'reservas.json': RESERVAS}, le=['reservas.json']), _T('segunda')],
    'Clube_2_passo3': [_T('primeira', antes={'reservas.json': RESERVAS}), _T('segunda', le=['reservas.json'])],
    f'{_C2}_solucao': [_T('R1 e R2', antes={'reservas.json': RESERVAS}), _T('R3', antes={'reservas.json': RESERVAS.replace('Lina', 'Nara')}),
                       _T('R4', antes={'reservas.json': RESERVAS.replace('"Numero": 2,', '"Numero": 2')}, le=['reservas.json', 'reservas_com_erro.json'])],
}

MSG_A, MSG_B, MSG_C = 'Equipamento surpresa na oficina', 'Ordem 111 no arquivo', 'Versão entregue da SA2'


def roteiro_git(feito):
    """A Pessoa 2 (Beto) faz as Partes A e C; a Pessoa 1 (Ana), a Parte B. O repositório já tem a oficina da Aula 11."""
    raiz = BUILD / 'BE'
    if raiz.exists():
        base.c5._apagar(raiz)
    ana, remoto = raiz / 'ana' / SOLUCAO, raiz / 'remoto' / 'cadastro-da-oficina.git'
    autora = lambda c: {**c, 'Program.cs': c['Program.cs'].replace('empresa fictícia)\n', 'empresa fictícia)\n// Dupla: Ana Souza e Beto Lima\n', 1)}

    def grave(pasta, codigo):
        for a, texto in codigo.items():
            (pasta / a).parent.mkdir(exist_ok=True)
            if not (pasta / a).exists() or (pasta / a).read_text(encoding='utf-8-sig') != texto:
                (pasta / a).write_text(texto, encoding='utf-8' if a.endswith('.json') else 'utf-8-sig')

    base.escrever(ana, {**autora(c11.OFICINA_11['X']), 'ordens.json': ORDENS_11['X']})
    r = cg9.RoteiroFixo('AT02', ana)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    c9.diagrama_da_oficina(ana / 'Diagramas')
    r.git('add', '.')
    r.git('commit', '-m', c11.MSG_4)
    r.git('branch', '-M', 'main')
    r.git('remote', 'add', 'origin', '../../remoto/cadastro-da-oficina.git')
    r.git('push', '-u', 'origin', 'main')
    (raiz / 'beto').mkdir()
    b = cg9.RoteiroFixo('AT02 Beto', raiz / 'beto')
    b.git('clone', '../remoto/cadastro-da-oficina.git')
    b.pasta = raiz / 'beto' / 'cadastro-da-oficina'
    b.git('config', 'user.name', 'Beto Lima')
    b.git('config', 'user.email', 'beto.lima@example.com')
    inicio = len(r.passos), len(b.passos)
    # a prova começa aqui
    grave(b.pasta, autora(A['X']))
    for args in (('status', '--short'), ('diff', '--stat'), ('add', '.'), ('commit', '-m', MSG_A), ('push',)):
        b.git(*args)
    r.git('pull')
    grave(r.pasta, {'ordens.json': ORDENS_12['X']})
    for args in (('status', '--short'), ('add', '.'), ('commit', '-m', MSG_B), ('push',)):
        r.git(*args)
    # T3 e T4 mexem no arquivo; o restore traz de volta o que foi gravado
    grave(r.pasta, {'ordens.json': '[]', 'ordens_com_erro.json': ORDENS_ERRO['X']})
    r.git('status', '--short')
    r.git('restore', 'ordens.json')
    (r.pasta / 'ordens_com_erro.json').unlink()
    r.git('status')
    b.git('pull')
    grave(b.pasta, autora(OFICINA_12['X']))
    diagrama(b.pasta / 'Diagramas', 'X')
    for args in (('status', '--short'), ('add', '.'), ('commit', '-m', MSG_C), ('push',)):
        b.git(*args)
    r.git('pull')
    r.git('log', '--oneline')
    r.git('shortlog', '-sn', 'HEAD')
    antes = r.passos[inicio[0] - 1]
    assert antes
    r.git('diff', '--stat', 'HEAD~3', '--', '*.cs')
    r.git('diff', '--name-status', 'HEAD~3', '--', '*.cs')
    marca = lambda quem, passos: [{**p, 'quem': quem} for p in passos]
    # a demonstração do docente: o ninja chega ao time
    d = cg9.RoteiroFixo('Demonstração', raiz / 'demonstracao')
    base.escrever(raiz / 'demonstracao', DEMO['Demonstracao_TodosAtacam'] if isinstance(DEMO, dict) and 'Demonstracao_TodosAtacam' in DEMO else DEMO)
    d.git('init')
    d.dotnet('new', 'gitignore')
    d.git('config', 'user.name', 'Docente')
    d.git('config', 'user.email', 'docente@example.com')
    d.git('add', '.')
    d.git('commit', '-m', "O time da Aula 9")
    grave(d.pasta, DEMO_NINJA)
    d.git('status', '--short')
    return marca('Ana', r.passos[inicio[0]:]) + marca('Beto', b.passos[inicio[1]:]) + marca('Docente', d.passos[-1:])


def conferidor():
    """O Conferir_SA2.ps1 no projeto certo (com a prova em commits) e nas versões com erro (com a prova ainda sem commit)."""
    raiz, remoto = BUILD / 'conferidor', BUILD / 'BE' / 'remoto' / 'cadastro-da-oficina.git'
    if raiz.exists():
        base.c5._apagar(raiz)
    raiz.mkdir()
    (raiz / 'vazio.txt').write_text('', encoding='utf-8')
    sem_config = {**os.environ, 'GIT_CONFIG_GLOBAL': str(raiz / 'vazio.txt')}
    casos = {'certo_Y': OFICINA_12['Y'], **{n: c for n, c in ERROS.items()}, 'diagrama_da_aula_11': OFICINA_12['X'], 'diagrama_com_linhas_trocadas': OFICINA_12['X'], 'sem_a_111': OFICINA_12['X']}

    def um(par):
        nome, codigo = par
        p = raiz / nome / SOLUCAO
        t = 'Y' if nome == 'certo_Y' else 'X'
        subprocess.run(['git', 'clone', '-q', str(remoto), str(p)], check=True, capture_output=True, env=sem_config)
        subprocess.run(['git', '-C', str(p), 'reset', '-q', '--hard', 'HEAD~3'], check=True, capture_output=True, env=sem_config)
        for a, texto in {**codigo, 'ordens.json': ORDENS_11['X'] if nome == 'sem_a_111' else ORDENS_12[t]}.items():
            (p / a).write_text(texto, encoding='utf-8' if a.endswith('.json') else 'utf-8-sig')
        if nome != 'diagrama_da_aula_11':
            diagrama(p / 'Diagramas', t)
        if nome == 'diagrama_com_linhas_trocadas':
            d = p / 'Diagramas' / 'Diagrama_de_Classes.drawio'
            d.write_text(d.read_text(encoding='utf-8').replace('startFill=1', 'startFill=0').replace(' source="PonteRolante"', '').replace('+ RegistrarCarga(carga: int)', '+ Registrar(carga: int)'), encoding='utf-8')
        return nome, _confira(p)

    with ThreadPoolExecutor(4) as ex:
        res = dict(ex.map(um, casos.items()))
    proj = BUILD / 'BE' / 'ana' / SOLUCAO
    antes = subprocess.run(['git', '-C', str(proj), 'status', '--porcelain'], capture_output=True, text=True, env=sem_config).stdout
    res['com_repositorio'] = _confira(proj)
    assert antes == subprocess.run(['git', '-C', str(proj), 'status', '--porcelain'], capture_output=True, text=True, env=sem_config).stdout, 'o conferidor mudou o repositório'
    (BUILD / 'conferidor.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    return res


def _confira(p):
    s = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(AVAL / 'Conferir_SA2.ps1'), '-Pasta', str(p)], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    return s.stdout.decode('utf-8').replace('\r\n', '\n') + s.stderr.decode('cp850', 'replace')


def diagrama(pasta, t):
    """O diagrama versão 5, com o equipamento do turno (drawio_be_a012). A imagem vem do gabarito, se já foi feita."""
    import drawio_be_a012 as dr
    dr.grave_oficina(pasta, t)


_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # os programas curtos do Material Teórico são testados a partir do próprio texto
    for _n, _cod in re.findall(r'<!-- programa: (\w+) -->\s*```csharp\n(.*?)```', _MT.read_text(encoding='utf-8'), re.S):
        VARIANTES['MT_' + _n] = _cod

LEITOR = '''# Sistema da oficina

Cadastro de equipamentos e ordens de serviço da oficina de manutenção da Metalúrgica Horizonte (empresa **fictícia**).
Projeto da SA2 de Programação Back-End, do curso Técnico em Desenvolvimento de Sistemas.

## O que o programa faz

- Mostra os equipamentos da oficina e a inspeção do dia.
- ______________________________________________
- ______________________________________________

## Como executar

1. Instale o Visual Studio 2026 com o .NET 10.
2. Abra o arquivo `SA1_CadastroDaOficina.csproj`.
3. ______________________________________________

## A tela

```text
(cole aqui um pedaço da tela: o título e cinco ou seis linhas)
```

## O diagrama de classes

![Diagrama de classes da oficina](Diagramas/Diagrama_de_Classes.png)

## O que a gente aprendeu

- ______________________________________________
- ______________________________________________

## Quem fez

______________________ e ______________________
'''


def gerar():
    base.gerar(AULA, PROGRAMAS)
    pasta = ALUNO / 'AT05_Modelo_README'
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / 'README.md').write_text(LEITOR, encoding='utf-8')
    c9.diagrama_da_oficina(DOC / 'PontoDePartida_Aula11' / SOLUCAO / 'Diagramas')
    for t in 'XY':
        diagrama(GAB / f'Turno_{t}' / SOLUCAO / 'Diagramas', t)


if __name__ == '__main__':
    if 'conferidor' in sys.argv:
        for _n, _t in conferidor().items():
            print(f'##### {_n}\n{_t}')
    elif len(sys.argv) > 1 and sys.argv[1] == 'testar':
        nomes = {(p.name if p.name != SOLUCAO else p.parent.name): c for p, c in PROGRAMAS.items()}
        base.testar(BUILD, {n: c for n, c in {**nomes, **VARIANTES}.items() if c}, None, [n for n in sys.argv[2:] if n != 'git'], SESSOES)
        dados = json.loads(_ARQ.read_text(encoding='utf-8'))
        dados['entregues'] = {'ordem_111_X': ordem_111('X'), 'ordem_111_Y': ordem_111('Y'), 'ordens_12_X': ORDENS_12['X'], 'ordens_12_Y': ORDENS_12['Y'], 'reservas': RESERVAS}
        if len(sys.argv) == 2 or 'git' in sys.argv:
            dados['roteiro'] = roteiro_git(dados['programas'])
            for p in dados['roteiro']:
                print('>', p['quem'], p['comando'], f'[{p["codigo_saida"]}]\n  ' + p['saida'].replace('\n', '\n  '))
        _ARQ.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    else:
        gerar()
