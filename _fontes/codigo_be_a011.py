# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 11 de Programação Back-End (JSON: gravar e carregar os objetos; Etapa 5 da SA2) e testa tudo.

Sequência: ler o projeto de outra pessoa, devolutiva da BE-NP1b (AT01); o fiscal de JSON, com seis arquivos (AT02); o jogo que lembra (AT03);
o save estragado (AT04, no mesmo projeto); a oficina não esquece, em dupla (AT05); a tabela que veio de outro programa (AT06).

Regra única da aula: volta do arquivo o que o construtor recebe. Por isso a ordem, que tem regras, vai para o arquivo como uma ficha
(OrdemGravada) e, na volta, é refeita pelos próprios métodos. O arquivo fica na pasta do projeto ("../../../"), três pastas acima de bin.

Uso: python codigo_be_a011.py testar NOME...     refaz só os programas indicados
     python codigo_be_a011.py testar             compila e executa tudo em build/be_a011, refaz o roteiro do Git e gera os arquivos
     python codigo_be_a011.py                    só gera os arquivos (depois de testar: usa o ordens.json que o programa gravou)
"""
import json
import re
import subprocess
import sys

import codigo_a009 as cg9
import codigo_be_a005 as c5
import codigo_be_a009 as c9
import codigo_be_a010 as c10
import codigo_be_base as base
from codigo_be_a001 import UC
from codigo_be_a004 import SOLUCAO, com_using, gaveta, mude, renomeie

AULA = UC / 'Aula_011'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a011'
_ARQ = BUILD / 'execucoes.json'
_ORDENS = BUILD.parent / 'be_a011_ordens.json'   # as dez ordens de cada turno, como a Parte A gravou no último teste


JSON = 'using System.Text.Json;\n'

# ---------------------------------------------------------------- AT01 — um projeto para quem está sem a BE-NP1b
_P1 = 'AT01_ProjetoParaLer'
CHEF = '''class Chef : Personagem
{
    public string Prato { get; private set; }

    public Chef(string nome, string prato) : base(nome)
    {
        Prato = prato;
    }

    public override string Agir()
    {
        GastarEnergia(30);
        return $"prepara {Prato} e prova o sal";
    }
}
'''
CONFEITEIRA = '''class Confeiteira : Personagem
{
    public int Camadas { get; private set; }

    public Confeiteira(string nome, int camadas) : base(nome)
    {
        Camadas = camadas;
    }

    public override string Agir()
    {
        GastarEnergia(Camadas * 5);
        return $"monta um bolo de {Camadas} camadas";
    }
}
'''
GARCOM = '''class Garcom : Personagem
{
    public int Mesas { get; private set; }

    public Garcom(string nome, int mesas) : base(nome)
    {
        Mesas = mesas;
    }

    public override string Agir()
    {
        GastarEnergia(40);
        Mesas = Mesas - 1;
        return $"atende uma mesa: faltam {Mesas}";
    }
}
'''
AT01 = {'Program.cs': com_using(_P1, c9._PROG_N.format(elenco='elenco.Add(new Chef("Ivo", "moqueca"));\nelenco.Add(new Confeiteira("Lina", 4));\nelenco.Add(new Garcom("Beto", 6));\n')
                                .replace('// BE-NP1b - Personagens: cada um do seu jeito\n// O Skatista é o modelo. Troque o elenco pelos seus três personagens.\n',
                                         '// AT01 - Um projeto para ler (tema: a cozinha)\n'), 'Personagens'),
        **{f'Personagens/{n}.cs': gaveta(_P1, 'Personagens', t) for n, t in (('Personagem', c9.PERSONAGEM_N), ('Chef', CHEF), ('Confeiteira', CONFEITEIRA), ('Garcom', GARCOM))}}

# ---------------------------------------------------------------- AT02 — o fiscal de JSON: seis saves, quatro com defeito
_P2 = 'AT02_FiscalDeJson'
SAVES = {
    'A': '{\n  "Jogador": "Bia",\n  "Fase": 3,\n  "Zerado": false\n}\n',
    'B': '{\n  "Jogador": "Rafa"\n  "Fase": 10,\n  "Zerado": true\n}\n',
    'C': '{\n  "Jogador": "Nina",\n  Fase: 1,\n  "Zerado": false\n}\n',
    'D': '[\n  { "Jogador": "Lia", "Fase": 6 },\n  { "Jogador": "Gil", "Fase": 4 }\n]\n',
    'E': '{\n  "Jogador": "Otto",\n  "Fase": 5,\n  "Zerado": false,\n}\n',
    'F': '{\n  "Jogador": "Mel",\n  "Nota": 7,5,\n  "Zerado": false\n}\n',
}
CERTOS = {'B': SAVES['B'].replace('"Rafa"\n', '"Rafa",\n'), 'C': SAVES['C'].replace('Fase:', '"Fase":'), 'E': SAVES['E'].replace('false,', 'false'), 'F': SAVES['F'].replace('7,5', '7.5')}
_FISCAL = JSON + '''
// AT02 - O fiscal de JSON
// Ele lê os seis arquivos da pasta saves e diz quem passa.

List<string> nomes = new List<string>() { "A", "B", "C", "D", "E", "F" };

foreach (string nome in nomes)
{
    string texto = File.ReadAllText($"../../../saves/{nome}.json");

    try
    {
        JsonDocument.Parse(texto);
        Console.WriteLine($"{nome}: passa");
    }
    catch (JsonException erro)
    {
        Console.WriteLine($"{nome}: parou na linha {erro.LineNumber + 1}");
    }
}
'''
AT02 = {'Program.cs': _FISCAL, **{f'saves/{n}.json': t for n, t in SAVES.items()}}

# o fechamento da aula (slide 48): seis textos curtos, polegar para cima ou para baixo
RAPIDAS = ('{ "Time": "Azul", "Gols": 3 }', '{ "Time": Azul, "Gols": 3 }', '[ 7, 8, 10 ]', "{ 'Time': 'Azul' }", '{ "Nota": 8,5 }', '{ "Zerado": False }')

# ---------------------------------------------------------------- AT03 — o jogo que lembra
_P3 = 'AT03_JogoSalvo'
JOGO_SALVO = '''class JogoSalvo
{
    public string Jogador { get; private set; }
    public int Fase { get; private set; }
    public bool Zerado { get; private set; }   // chegou ao fim?

    public JogoSalvo(string jogador, int fase, bool zerado)
    {
        Jogador = jogador;
        Fase = fase;
        Zerado = zerado;
    }

    public void PassarDeFase()
    {
        if (Zerado == false)
        {
            Fase = Fase + 1;
        }
    }
}
'''
_ABRE3 = '''// AT03 - O jogo que lembra

string caminho = "../../../saves.json";   // na pasta do projeto

'''
_CRIA3 = '''List<JogoSalvo> saves = new List<JogoSalvo>();
saves.Add(new JogoSalvo("Bia", 3, false));
saves.Add(new JogoSalvo("Rafa", 10, true));
saves.Add(new JogoSalvo("Nina", 1, false));
'''
_JOGA3 = '''
Console.WriteLine("JOGOS SALVOS");

foreach (JogoSalvo save in saves)
{
    save.PassarDeFase();   // todo mundo jogou hoje
    Console.WriteLine($"{save.Jogador,-8}fase {save.Fase}, zerado: {save.Zerado}");
}
'''
_GRAVA3 = '''
string texto = JsonSerializer.Serialize(saves);
File.WriteAllText(caminho, texto);
'''
_GRAVA3F = '''
JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;

string texto = JsonSerializer.Serialize(saves, formato);
File.WriteAllText(caminho, texto);
'''
_LE3 = '''string lido = File.ReadAllText(caminho);
List<JogoSalvo> saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido)
    ?? new List<JogoSalvo>();
'''
_proj3 = lambda prog, classe=JOGO_SALVO, usa=JSON: {'Program.cs': usa + com_using(_P3, prog, 'Saves'), 'Saves/JogoSalvo.cs': gaveta(_P3, 'Saves', classe)}
S3 = '[\n  {\n    "Jogador": "Bia",\n    "Fase": 4,\n    "Zerado": false\n  },\n  {\n    "Jogador": "Rafa",\n    "Fase": 10,\n    "Zerado": true\n  },\n  {\n    "Jogador": "Nina",\n    "Fase": 2,\n    "Zerado": false\n  }\n]'
S3_QUATRO = S3.replace('  }\n]', '  },\n  {\n    "Jogador": "Teo",\n    "Fase": 1,\n    "Zerado": false\n  }\n]')
S3_ERRO = S3.replace('"Rafa",', '"Rafa"')
AT03 = {**_proj3(_ABRE3 + _CRIA3 + _JOGA3, usa=''), 'exemplos/tres_jogos.json': S3 + '\n', 'exemplos/tres_jogos_sem_virgula.json': S3_ERRO + '\n'}
AT03_P2 = _proj3(_ABRE3 + _CRIA3 + _JOGA3 + _GRAVA3)
AT03_P3 = _proj3(_ABRE3 + _CRIA3 + _JOGA3 + _GRAVA3F)
AT03_SOL = _proj3(_ABRE3 + _LE3 + _JOGA3 + _GRAVA3F)
# ---------------------------------------------------------------- AT04 — o save estragado (continua o projeto da AT03)
_TENTA = '''List<JogoSalvo> saves = new List<JogoSalvo>();

try
{
    string lido = File.ReadAllText(caminho);
    saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido) ?? saves;
}
catch (JsonException erro)
{
    Console.WriteLine($"O arquivo parou na linha {erro.LineNumber + 1}.");
    File.Copy(caminho, "../../../saves_com_erro.json", true);   // guarda uma cópia
}
'''
_PRIMEIRA = '''catch (FileNotFoundException)
{
    Console.WriteLine("Primeira vez: ainda não há jogo salvo.");
}
'''
_SEM_COPIA = _TENTA.replace('    File.Copy(caminho, "../../../saves_com_erro.json", true);   // guarda uma cópia\n', '')
AT04_B0 = _proj3(_ABRE3 + _SEM_COPIA + _JOGA3 + _GRAVA3F)
AT04_B = _proj3(_ABRE3 + _TENTA + _JOGA3 + _GRAVA3F)
AT04_B2 = _proj3(   # quem terminar antes: um segundo catch, para o arquivo que não existe
    _ABRE3 + _TENTA + _PRIMEIRA + _JOGA3 + _GRAVA3F)
_GANHAR = '''
    public void GanharMoedas(int moedas)
    {
        Moedas = Moedas + moedas;
    }
}
'''
COM_MOEDAS = JOGO_SALVO.replace('// chegou ao fim?\n', '// chegou ao fim?\n    public int Moedas { get; private set; }\n')
COM_MOEDAS = COM_MOEDAS[:COM_MOEDAS.rindex('}\n')] + _GANHAR
COM_MOEDAS_CERTO = COM_MOEDAS.replace('int fase, bool zerado)', 'int fase, bool zerado, int moedas)').replace('        Zerado = zerado;\n', '        Zerado = zerado;\n        Moedas = moedas;\n')
_JOGA4 = _JOGA3.replace('// todo mundo jogou hoje\n', '// todo mundo jogou hoje\n    save.GanharMoedas(10);\n').replace('zerado: {save.Zerado}"', 'zerado: {save.Zerado}, {save.Moedas} moedas"')
AT04_C = _proj3(_ABRE3 + _TENTA + _JOGA4 + _GRAVA3F, COM_MOEDAS)
AT04_SOL = _proj3(_ABRE3 + _TENTA + _JOGA4 + _GRAVA3F, COM_MOEDAS_CERTO)

# ---------------------------------------------------------------- exemplo — as leituras que o sensor gravou
_PL = 'Exemplo_LeiturasDaPrensa'
LEITURA = '''class Leitura
{
    public string Hora { get; private set; }
    public int Temperatura { get; private set; }   // em °C

    public Leitura(string hora, int temperatura)
    {
        Hora = hora;
        Temperatura = temperatura;
    }
}
'''
LEITURAS = '[\n' + ',\n'.join(f'  {{ "Hora": "{h}", "Temperatura": {t} }}' for h, t in (('06:00', 58), ('07:00', 71), ('08:00', 76), ('09:00', 83), ('10:00', 79), ('11:00', 86))) + '\n]\n'
EXEMPLO = {'Program.cs': JSON + com_using(_PL, '''// Exemplo: as leituras que o sensor da PRENSA-02 gravou
// O programa do sensor é outro. O arquivo leituras.json é a conversa entre os dois.

string lido = File.ReadAllText("../../../leituras.json");
List<Leitura> leituras = JsonSerializer.Deserialize<List<Leitura>>(lido)
    ?? new List<Leitura>();

int limite = 80;   // da placa da PRENSA-02, em °C
List<Leitura> acima = leituras.Where(leitura => leitura.Temperatura > limite).ToList();

Console.WriteLine($"Leituras: {leituras.Count}");

foreach (Leitura leitura in acima)
{
    Console.WriteLine($"{leitura.Hora}  {leitura.Temperatura} °C, acima de {limite}");
}

// um resumo para outro programa ler: o tipo anônimo vai para o arquivo
var resumo = new { Maquina = "PRENSA-02", Leituras = leituras.Count, Acima = acima.Count };

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;
File.WriteAllText("../../../resumo.json", JsonSerializer.Serialize(resumo, formato));
''', 'Sensores'), 'Sensores/Leitura.cs': gaveta(_PL, 'Sensores', LEITURA), 'leituras.json': LEITURAS}

# ---------------------------------------------------------------- AT05 — a oficina não esquece (em dupla)
ORDEM_GRAVADA = '''class OrdemGravada   // a ficha que vai para o arquivo: só dados
{
    public int Numero { get; private set; }
    public string Equipamento { get; private set; }   // só o nome da máquina
    public string Tecnico { get; private set; }
    public StatusDaOrdem Status { get; private set; }
    public List<Servico> Servicos { get; private set; }

    public OrdemGravada(int numero, string equipamento, string tecnico, StatusDaOrdem status, List<Servico> servicos)
    {
        Numero = numero;
        Equipamento = equipamento;
        Tecnico = tecnico;
        Status = status;
        Servicos = servicos;
    }
}
'''
_GRAVAR_V = '''    public void Gravar(List<OrdemDeServico> ordens)
    {
        // Parte A: faça as fichas, transforme em texto e grave no Caminho
    }
'''
_GRAVAR = '''    public void Gravar(List<OrdemDeServico> ordens)
    {
        List<OrdemGravada> fichas = ordens.Select(ordem => FazerFicha(ordem)).ToList();
        string texto = JsonSerializer.Serialize(fichas, formato);
        File.WriteAllText(Caminho, texto);
    }
'''
_CARREGAR_V = '''    public List<OrdemDeServico> Carregar(List<Equipamento> equipamentos)
    {
        // Parte B: leia o texto do Caminho, transforme em fichas e refaça as ordens
        return new List<OrdemDeServico>();
    }
'''
_CARREGAR = '''    public List<OrdemDeServico> Carregar(List<Equipamento> equipamentos)
    {
        string texto = File.ReadAllText(Caminho);
        List<OrdemGravada> fichas = JsonSerializer.Deserialize<List<OrdemGravada>>(texto, formato)
            ?? new List<OrdemGravada>();

        return fichas.Select(ficha => RefazerOrdem(ficha, equipamentos)).ToList();
    }
'''
ARQUIVO = '''class ArquivoDeOrdens
{
    public string Caminho { get; private set; }
    private JsonSerializerOptions formato = new JsonSerializerOptions();

    public ArquivoDeOrdens(string caminho)
    {
        Caminho = caminho;
        formato.WriteIndented = true;                                    // um dado por linha
        formato.Encoder = JavaScriptEncoder.Create(UnicodeRanges.All);   // "óleo", com acento
        formato.Converters.Add(new JsonStringEnumConverter());           // "Concluida", e não 2
    }

''' + _GRAVAR_V + '\n' + _CARREGAR_V + '''
    public void GuardarCopia()
    {
        File.Copy(Caminho, Caminho.Replace(".json", "_com_erro.json"), true);   // true: troca a cópia antiga
    }

    // ---------- daqui para baixo está pronto: a ordem vira ficha, e a ficha vira ordem ----------

    private OrdemGravada FazerFicha(OrdemDeServico ordem)
    {
        return new OrdemGravada(ordem.Numero, ordem.Equipamento.Nome, ordem.Tecnico, ordem.Status, ordem.Servicos);
    }

    private OrdemDeServico RefazerOrdem(OrdemGravada ficha, List<Equipamento> equipamentos)
    {
        Equipamento maquina = equipamentos.First(equipamento => equipamento.Nome == ficha.Equipamento);
        OrdemDeServico ordem = new OrdemDeServico(ficha.Numero, maquina);

        foreach (Servico servico in ficha.Servicos)
        {
            ordem.AdicionarServico(servico.Descricao, servico.Minutos);
        }

        if (ficha.Status != StatusDaOrdem.Aberta)
        {
            ordem.Iniciar(ficha.Tecnico);
        }

        if (ficha.Status == StatusDaOrdem.Concluida)
        {
            ordem.Concluir();
        }

        return ordem;
    }
}
'''
_usos = lambda corpo, *usa: ''.join(f'using {u};\n' for u in usa) + '\n' + gaveta(SOLUCAO, 'Arquivos', corpo)
FICHA_CS = _usos(ORDEM_GRAVADA, f'{SOLUCAO}.Ordens')
ARQUIVO_CS = _usos(ARQUIVO, 'System.Text.Encodings.Web', 'System.Text.Json', 'System.Text.Json.Serialization', 'System.Text.Unicode', f'{SOLUCAO}.Maquinas', f'{SOLUCAO}.Ordens')
_recuo = lambda t: ''.join(('    ' + l) if l.strip() else l for l in t.splitlines(True))
ARQUIVO_A = ARQUIVO_CS.replace(_recuo(_GRAVAR_V), _recuo(_GRAVAR))
ARQUIVO_B = ARQUIVO_A.replace(_recuo(_CARREGAR_V), _recuo(_CARREGAR))
assert ARQUIVO_CS != ARQUIVO_A != ARQUIVO_B
_AQ, _OG = 'Arquivos/ArquivoDeOrdens.cs', 'Arquivos/OrdemGravada.cs'
_LINHA_10 = '// Aula 10: a lista responde às perguntas do supervisor.\n'
_CRIA = 'ArquivoDeOrdens arquivo = new ArquivoDeOrdens("../../../ordens.json");\n'
_GRAVA5 = '''
arquivo.Gravar(ordens);
Console.WriteLine();
Console.WriteLine($"{ordens.Count} ordens gravadas.");
'''
_CARREGA5 = 'List<OrdemDeServico> ordens = arquivo.Carregar(equipamentos);\n'
_PERGUNTA = 'Antes de fechar: que ordem foi concluída? (0 para nenhuma) '
_CONCLUI0 = f'''
Console.WriteLine();
Console.Write("{_PERGUNTA}");
int numero = Convert.ToInt32(Console.ReadLine());

if (numero > 0)
{{
    ordens.First(ordem => ordem.Numero == numero).Concluir();
}}
'''
_CONCLUI = _CONCLUI0.replace('''    ordens.First(ordem => ordem.Numero == numero).Concluir();
''', '''    try
    {
        ordens.First(ordem => ordem.Numero == numero).Concluir();
    }
    catch (InvalidOperationException recusa)
    {
        Console.WriteLine(recusa.Message);
    }
''')
_TENTA5 = '''List<OrdemDeServico> ordens = new List<OrdemDeServico>();

try
{
    ordens = arquivo.Carregar(equipamentos);
}
catch (JsonException erro)
{
    Console.WriteLine($"O ordens.json parou na linha {erro.LineNumber + 1}. Ficou uma cópia em ordens_com_erro.json.");
    arquivo.GuardarCopia();
}
'''
_TENTA5_SEM = _TENTA5.replace(' Ficou uma cópia em ordens_com_erro.json.', '').replace('    arquivo.GuardarCopia();\n', '')


def bloco_das_ordens(p):
    """As linhas que saem do Program.cs na Parte B: da ordem 101 até a última lista.Add."""
    t = p['Program.cs']
    i, fim = t.index('OrdemDeServico ordem101'), 'ordens.Add(ordem110);\n'
    return t[i:t.index(fim) + len(fim)]


def parte_a(t):
    p = mude(c10.OFICINA_10[t], 'Program.cs', (f'using {SOLUCAO}.Equipes;\n', f'using {SOLUCAO}.Arquivos;\nusing {SOLUCAO}.Equipes;\n'),
             (_LINHA_10, _LINHA_10 + '// Aula 11: as ordens ficam guardadas no arquivo ordens.json.\n'), ('OrdemDeServico ordem101 =', _CRIA + '\nOrdemDeServico ordem101 ='))
    return {**p, 'Program.cs': p['Program.cs'] + _GRAVA5, _OG: FICHA_CS, _AQ: ARQUIVO_A}


def parte_b(t):
    p = parte_a(t)
    return {**mude(p, 'Program.cs', (bloco_das_ordens(p), _CARREGA5)), _AQ: ARQUIVO_B}


A, B = ({t: f(t) for t in 'XY'} for f in (parte_a, parte_b))
C0 = {t: mude(B[t], 'Program.cs', (_GRAVA5, _CONCLUI0 + _GRAVA5)) for t in 'XY'}
C = {t: mude(B[t], 'Program.cs', (_GRAVA5, _CONCLUI + _GRAVA5)) for t in 'XY'}
D0 = {t: mude(C[t], 'Program.cs', (_CARREGA5, _TENTA5_SEM), (f'using {SOLUCAO}.Arquivos;\n', JSON + f'using {SOLUCAO}.Arquivos;\n')) for t in 'XY'}
OFICINA_11 = {t: mude(C[t], 'Program.cs', (_CARREGA5, _TENTA5), (f'using {SOLUCAO}.Arquivos;\n', JSON + f'using {SOLUCAO}.Arquivos;\n')) for t in 'XY'}
ORDENS = json.loads(_ORDENS.read_text(encoding='utf-8')) if _ORDENS.exists() else {'X': '[]', 'Y': '[]'}
ORDENS_ERRO = {t: ORDENS[t].replace('"Numero": 104,', '"Numero": 104') for t in 'XY'}

# ---------------------------------------------------------------- AT06 — a tabela que veio de outro programa (times inventados)
_P6 = 'AT06_TabelaDoCampeonato'
TIMES = (('Raio Azul', 21, 6, 9), ('Onda Verde', 24, 7, 12), ('Brasa', 13, 4, -2), ('Trovão', 18, 5, 4), ('Maré Alta', 9, 2, -7), ('Pedra Branca', 24, 7, 8))
TABELA = '[\n' + ',\n'.join(f'  {{ "Nome": "{n}", "Pontos": {p}, "Vitorias": {v}, "Saldo": {s} }}' for n, p, v, s in TIMES) + '\n]\n'
_COMECO6 = '''// AT06 - A tabela que veio de outro programa (complementar)
// Abra o campeonato.json. Que classe combina com ele?

string caminho = "../../../campeonato.json";

'''
TIME = '''class TimeNaTabela
{
    public string Nome { get; private set; }
    public int Pontos { get; private set; }
    public int Vitorias { get; private set; }
    public int Saldo { get; private set; }

    public TimeNaTabela(string nome, int pontos, int vitorias, int saldo)
    {
        Nome = nome;
        Pontos = pontos;
        Vitorias = vitorias;
        Saldo = saldo;
    }
}
'''
_SOL6 = '''string lido = File.ReadAllText(caminho);
List<TimeNaTabela> times = JsonSerializer.Deserialize<List<TimeNaTabela>>(lido)
    ?? new List<TimeNaTabela>();

List<TimeNaTabela> tabela = times
    .OrderByDescending(time => time.Pontos)
    .ThenByDescending(time => time.Saldo)
    .ToList();

Console.WriteLine("CLASSIFICAÇÃO");

foreach (TimeNaTabela time in tabela)
{
    Console.WriteLine($"{time.Nome,-14}{time.Pontos,3} pontos, saldo {time.Saldo}");
}

var lideres = tabela.Take(3).Select(time => new { time.Nome, time.Pontos }).ToList();

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;
File.WriteAllText("../../../lideres.json", JsonSerializer.Serialize(lideres, formato));
'''
AT06 = {'Program.cs': _COMECO6.rstrip('\n') + '\n', 'campeonato.json': TABELA}
AT06_SOL = {'Program.cs': JSON + com_using(_P6, _COMECO6 + _SOL6, 'Times'), 'Times/TimeNaTabela.cs': gaveta(_P6, 'Times', TIME), 'campeonato.json': TABELA}

# ---------------------------------------------------------------- onde cada projeto fica
_nome = lambda projeto, de, para=None: renomeie(projeto, de, para or de + '_solucao')
_P4S = 'AT04_SaveEstragado_solucao'
PROGRAMAS = {
    ALUNO / _P1: AT01,
    ALUNO / _P2: AT02,
    ALUNO / _P3: AT03,
    ALUNO / _PL: EXEMPLO,
    ALUNO / _P6: AT06,
    GAB / f'{_P2}_solucao': {**AT02, **{f'saves/{n}.json': t for n, t in CERTOS.items()}},
    GAB / f'{_P3}_solucao': {**_nome(AT03_SOL, _P3), 'saves.json': S3},
    GAB / _P4S: {**_nome(AT04_SOL, _P3, _P4S), 'saves.json': S3},
    GAB / f'{_P6}_solucao': _nome(AT06_SOL, _P6),
    GAB / 'Turno_X' / SOLUCAO: {**OFICINA_11['X'], 'ordens.json': ORDENS['X']},
    GAB / 'Turno_Y' / SOLUCAO: {**OFICINA_11['Y'], 'ordens.json': ORDENS['Y']},
    DOC / 'PontoDePartida_Aula10' / SOLUCAO: c10.OFICINA_10['X'],
}
_troca_classe = lambda *p: _proj3(_ABRE3 + _LE3 + _JOGA3 + _GRAVA3F, base_troca(JOGO_SALVO, *p))


def base_troca(t, *pares):
    for a, b in pares:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    return t


_ORD = lambda fim: {**mude(c10.OFICINA_10['X'], 'Program.cs', (f'using {SOLUCAO}.Equipes;\n', JSON + f'using {SOLUCAO}.Equipes;\n')),
                    'Program.cs': JSON + c10.OFICINA_10['X']['Program.cs'] + fim}
_sem = lambda p, arq, a, b: mude(p, arq, (a, b))
VARIANTES = {
    'AT03_passo2': AT03_P2, 'AT03_passo3': AT03_P3,
    'AT04_ParteB_sem_copia': AT04_B0, 'AT04_ParteB': AT04_B, 'AT04_ParteB2': AT04_B2, 'AT04_ParteC': AT04_C,
    'AT05_ParteA_X': A['X'], 'AT05_ParteA_Y': A['Y'], 'AT05_ParteB_X': B['X'], 'AT05_ParteB_Y': B['Y'],
    'AT05_ParteC_sem_try': C0['X'], 'AT05_ParteC_X': C['X'], 'AT05_ParteC_Y': C['Y'], 'AT05_ParteD_sem_copia': D0['X'],
    'AT05_so_copiou_a_pasta': {**c10.OFICINA_10['X'], _OG: FICHA_CS, _AQ: ARQUIVO_CS},
    # versões com erro ou com outra escolha, para o gabarito e o guia
    'erro_sem_using': _proj3(_ABRE3 + _CRIA3 + _JOGA3 + _GRAVA3, usa=''),
    'erro_sem_interrogacoes': _sem(AT03_SOL, 'Program.cs', '(lido)\n    ?? new List<JogoSalvo>();', '(lido);'),
    'erro_objeto_no_lugar_da_lista': {**_proj3('string caminho = "../../../saves.json";\nstring lido = File.ReadAllText(caminho);\nJogoSalvo? save = JsonSerializer.Deserialize<JogoSalvo>(lido);\nConsole.WriteLine(save);\n')},
    'erro_caminho_curto': _sem(AT03_SOL, 'Program.cs', '"../../../saves.json"', '"../../saves.json"'),
    'erro_nome_do_parametro': _troca_classe(('(string jogador,', '(string nome,'), ('Jogador = jogador;', 'Jogador = nome;')),
    'erro_gravou_a_lista_direto': _ORD('\nstring direto = JsonSerializer.Serialize(ordens);\nConsole.WriteLine();\nConsole.WriteLine(direto.Length);\n'
                                       'List<OrdemDeServico>? volta = JsonSerializer.Deserialize<List<OrdemDeServico>>(direto);\n'),
    'erro_sem_formato_na_leitura': _sem(B['X'], _AQ, '(texto, formato)', '(texto)'),
    'erro_sem_formato_na_gravacao': _sem(A['X'], _AQ, '(fichas, formato)', '(fichas)'),
    'erro_cria_arquivo_embaixo': _sem(_sem(B['X'], 'Program.cs', _CRIA + '\n', ''), 'Program.cs', _CARREGA5, _CARREGA5 + _CRIA),
    'erro_esqueceu_o_using_arquivos': _sem(A['X'], 'Program.cs', f'using {SOLUCAO}.Arquivos;\n', ''),
    'erro_sem_using_json_no_program': _sem(OFICINA_11['X'], 'Program.cs', JSON, ''),
    'erro_serializou_as_ordens': _sem(A['X'], _AQ, 'Serialize(fichas, formato)', 'Serialize(ordens, formato)'),
    'erro_saves_duas_vezes': _proj3(_ABRE3 + _CRIA3 + _LE3 + _JOGA3),
    'erro_saves_dentro_do_try': _proj3(_ABRE3 + _TENTA.replace('    saves = ', '    List<JogoSalvo> saves = ').replace('?? saves', '?? new List<JogoSalvo>()') + _JOGA3 + _GRAVA3F),
    'erro_new_antigo': _proj3(_ABRE3 + _CRIA3 + _JOGA4 + _GRAVA3F, COM_MOEDAS_CERTO),
    'passa_ou_nao_passa': JSON + '\nList<string> textos = new List<string>();\n' + ''.join(f'textos.Add({chr(34) * 3}{t}{chr(34) * 3});\n' for t in RAPIDAS) + '''
foreach (string texto in textos)
{
    try
    {
        JsonDocument.Parse(texto);
        Console.WriteLine($"passa      {texto}");
    }
    catch (JsonException)
    {
        Console.WriteLine($"não passa  {texto}");
    }
}
''',
}

_T = lambda caso, **k: {'caso': caso, **k}
_LE = {'le': ['ordens.json']}
_com = lambda t, erro=False: {'antes': {'ordens.json': (ORDENS_ERRO if erro else ORDENS)[t]}}
SESSOES = {
    'AT03_JogoSalvo': [_T('primeira'), _T('segunda')],
    'AT03_passo2': [_T('primeira', le=['saves.json']), _T('segunda')],
    'AT03_passo3': [_T('primeira', le=['saves.json'])],
    f'{_P3}_solucao': [_T('primeira'), _T('segunda'), _T('terceira', le=['saves.json']), _T('com o quarto jogador', antes={'saves.json': S3_QUATRO}, le=['saves.json']),
                       _T('vírgula apagada', antes={'saves.json': S3_ERRO}), _T('sem o arquivo', antes={'saves.json': None}),
                       _T('fase entre aspas', antes={'saves.json': S3.replace('"Fase": 4', '"Fase": "4"')}), _T('nome com minúscula', antes={'saves.json': S3.replace('"Fase": 4', '"fase": 4')}),
                       _T('vírgula sobrando', antes={'saves.json': S3.replace('"Zerado": true\n', '"Zerado": true,\n')}),
                       _T('fase 99', antes={'saves.json': S3.replace('"Fase": 4', '"Fase": 99')}), _T('arquivo vazio', antes={'saves.json': ''})],
    'AT04_ParteB_sem_copia': [_T('vírgula apagada', antes={'saves.json': S3_ERRO}, le=['saves.json'])],
    'AT04_ParteB': [_T('vírgula apagada', antes={'saves.json': S3_ERRO}, le=['saves.json', 'saves_com_erro.json']), _T('sem o arquivo', antes={'saves.json': None})],
    'AT04_ParteB2': [_T('sem o arquivo', antes={'saves.json': None}, le=['saves.json']), _T('com o arquivo', antes={'saves.json': S3})],
    'AT04_ParteC': [_T('primeira', antes={'saves.json': S3}, le=['saves.json']), _T('segunda'), _T('terceira')],
    _P4S: [_T('primeira', antes={'saves.json': S3}), _T('segunda'), _T('terceira', le=['saves.json'])],
    _PL: [_T('uma vez', le=['leituras.json', 'resumo.json'])],
    f'{_P6}_solucao': [_T('uma vez', le=['campeonato.json', 'lideres.json'])],
    **{f'AT05_ParteA_{t}': [_T('primeira', **_LE), _T('segunda', **_LE)] for t in 'XY'},
    **{f'AT05_ParteB_{t}': [_T('sem o arquivo', antes={'ordens.json': None}), _T('com o arquivo', **_com(t), **_LE)] for t in 'XY'},
    'AT05_ParteC_sem_try': [_T('recusada', digita='105\n', pergunta=_PERGUNTA, **_com('X'), **_LE)],
    **{f'AT05_ParteC_{t}': [_T('concluir a 108', digita='108\n', pergunta=_PERGUNTA, **_com(t), **_LE), _T('abrir de novo', digita='0\n', pergunta=_PERGUNTA),
                            _T('recusada', digita='105\n', pergunta=_PERGUNTA, **_LE), _T('não existe', digita='999\n', pergunta=_PERGUNTA), _T('só Enter', digita='\n', pergunta=_PERGUNTA)] for t in 'XY'},
    'AT05_ParteD_sem_copia': [_T('arquivo com erro', digita='0\n', pergunta=_PERGUNTA, **_com('X', True), **_LE)],
    **{f'Turno_{t}': [_T('arquivo com erro', digita='0\n', pergunta=_PERGUNTA, **_com(t, True), le=['ordens.json', 'ordens_com_erro.json']),
                      _T('corrigido', digita='0\n', pergunta=_PERGUNTA, **_com(t)),
                      _T('serviço com 0 minutos', digita='0\n', pergunta=_PERGUNTA, antes={'ordens.json': ORDENS[t].replace('"Minutos": 60', '"Minutos": 0')}),
                      _T('máquina que não existe', digita='0\n', pergunta=_PERGUNTA, antes={'ordens.json': ORDENS[t].replace('"Equipamento": "TORNO-01"', '"Equipamento": "TORNO-09"')}),
                      _T('concluir a 107', digita='107\n', pergunta=_PERGUNTA, **_com(t), **_LE)] for t in 'XY'},
    'erro_objeto_no_lugar_da_lista': [_T('uma vez', antes={'saves.json': S3})],
    'erro_sem_interrogacoes': [_T('uma vez', antes={'saves.json': S3})],
    'erro_caminho_curto': [_T('uma vez', antes={'saves.json': S3})],
    'erro_nome_do_parametro': [_T('uma vez', antes={'saves.json': S3})],
    'erro_sem_formato_na_leitura': [_T('uma vez', **_com('X'))],
    'erro_sem_formato_na_gravacao': [_T('uma vez', **_LE)],
    'erro_serializou_as_ordens': [_T('uma vez', **_LE)],
}
SESSOES['AT03_JogoSalvo_solucao'][0]['antes'] = {'saves.json': S3}

MSG_1, MSG_2, MSG_3, MSG_4 = 'Ordens gravadas em JSON', 'Ordens carregadas do arquivo', 'Conclusão da ordem antes de fechar', 'Arquivo com erro não derruba o programa'


def roteiro_git(feito):
    """O repositório da dupla, com a oficina da Aula 10. A Ana (Pessoa 1) faz as Partes A e C; o Beto (Pessoa 2), as Partes B e D."""
    raiz = BUILD / 'BE'
    if raiz.exists():
        base.c5._apagar(raiz)
    ana, remoto = raiz / 'ana' / SOLUCAO, raiz / 'remoto' / 'cadastro-da-oficina.git'
    arq = lambda prog, n: feito[prog]['execucoes'][n]['arquivos']['ordens.json']
    autora = lambda c: {**c, 'Program.cs': c['Program.cs'].replace('empresa fictícia)\n', 'empresa fictícia)\n// Dupla: Ana Souza e Beto Lima\n', 1)}

    def grave(pasta, codigo, ordens):
        for a, texto in {**autora(codigo), 'ordens.json': ordens}.items():
            (pasta / a).parent.mkdir(exist_ok=True)
            (pasta / a).write_text(texto, encoding='utf-8' if a.endswith('.json') else 'utf-8-sig')

    base.escrever(ana, autora(c10.OFICINA_10['X']))
    r = cg9.RoteiroFixo('AT05', ana)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    c9.diagrama_da_oficina(ana / 'Diagramas')
    r.git('add', '.')
    r.git('commit', '-m', c10.MSG_4)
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
    com_108, com_107 = arq('AT05_ParteC_X', 0), arq('Turno_X', 4)
    for quem, outro, codigo, dados, msg in ((r, b, A['X'], ORDENS['X'], MSG_1), (b, r, B['X'], ORDENS['X'], MSG_2), (r, b, C['X'], com_108, MSG_3)):
        grave(quem.pasta, codigo, dados)
        for args in (('status', '--short'), ('add', '.'), ('commit', '-m', msg), ('push',)):
            quem.git(*args)
        outro.git('pull')
    # a Parte D muda os dados; a Ana executou o programa de novo, sem gravar, e o pull é recusado
    grave(b.pasta, OFICINA_11['X'], com_107)
    for args in (('status', '--short'), ('add', '.'), ('commit', '-m', MSG_4), ('push',)):
        b.git(*args)
    (r.pasta / 'ordens.json').write_text(ORDENS['X'], encoding='utf-8')
    r.git('pull', checar=False)
    r.git('restore', 'ordens.json')
    r.git('pull')
    r.git('log', '--oneline')
    r.git('shortlog', '-sn', 'HEAD')
    marca = lambda quem, passos: [{**p, 'quem': quem} for p in passos]
    return marca('Ana', r.passos) + marca('Beto', b.passos)


_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # os programas curtos do Material Teórico são testados a partir do próprio texto
    for _n, _cod in re.findall(r'<!-- programa: (\w+) -->\s*```csharp\n(.*?)```', _MT.read_text(encoding='utf-8'), re.S):
        VARIANTES['MT_' + _n] = _cod


def gerar():
    base.gerar(AULA, PROGRAMAS)
    pasta = ALUNO / 'AT05_Arquivos' / 'Arquivos'
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / 'OrdemGravada.cs').write_text(FICHA_CS, encoding='utf-8-sig')
    (pasta / 'ArquivoDeOrdens.cs').write_text(ARQUIVO_CS, encoding='utf-8-sig')
    for p in PROGRAMAS:    # o diagrama da oficina é a versão 4, da Aula 9: as duas classes novas entram na Aula 12
        if p.name == SOLUCAO:
            c9.diagrama_da_oficina(p / 'Diagramas')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        nomes = {(p.name if p.name != SOLUCAO else p.parent.name): c for p, c in PROGRAMAS.items()}
        base.testar(BUILD, {**nomes, **VARIANTES}, None, sys.argv[2:], SESSOES)
        dados = json.loads(_ARQ.read_text(encoding='utf-8'))
        dados['entregues'] = {'tres_jogos': S3, 'tres_jogos_sem_virgula': S3_ERRO, **{f'saves/{n}': t for n, t in SAVES.items()}, **{f'certo/{n}': t for n, t in CERTOS.items()}}
        agora = {t: dados['programas'][f'AT05_ParteA_{t}']['execucoes'][0]['arquivos']['ordens.json'] for t in 'XY'}
        _ORDENS.write_text(json.dumps(agora, ensure_ascii=False), encoding='utf-8')
        if agora != ORDENS:
            print('\nATENÇÃO: o ordens.json mudou. Teste tudo de novo, para os outros programas usarem o arquivo novo.')
        elif len(sys.argv) == 2:
            dados['roteiro'] = roteiro_git(dados['programas'])
            for p in dados['roteiro']:
                print('>', p['quem'], p['comando'], f'[{p["codigo_saida"]}]\n  ' + p['saida'].replace('\n', '\n  '))
        _ARQ.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    else:
        gerar()
