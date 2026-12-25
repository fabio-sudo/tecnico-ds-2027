# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 8 de Programação Back-End (herança e classe abstrata; Etapa 2 da SA2) e testa tudo.

Sequência: o guerreiro e o mago, duas classes quase iguais (AT01 e AT03); os jogos escolares, do diagrama para o código (AT04); a rede
social, exemplo resolvido; a oficina em dupla (AT05): Maquina vira Prensa, o que é comum sobe para Equipamento e os tornos chegam;
a estante de jogos, para separar sozinho (AT06).

Regras únicas da aula: a filha se liga à base com ":", passa os dados com ": base(...)" e só escreve o que é dela. A base é "abstract".
Ficam para a Aula 9: virtual, override, método abstrato e interface.

Uso: python codigo_be_a008.py                    gera os arquivos
     python codigo_be_a008.py testar NOME...     refaz só os programas indicados
     python codigo_be_a008.py testar             compila e executa tudo em build/be_a008 e refaz o roteiro do Git
"""
import re
import shutil
import subprocess
import sys

import codigo_a009 as c9
import codigo_be_a005 as c5
import codigo_be_a006 as c6
import codigo_be_a007 as c7
import codigo_be_base as base
from codigo_be_a001 import UC
from codigo_be_a004 import SOLUCAO, com_using, gaveta, mude, renomeie

AULA = UC / 'Aula_008'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a008'


# ---------------------------------------------------------------- do código para o diagrama, agora com a herança
def ler(projeto):
    """Como codigo_be_a007.ler, com 'base' (o nome da classe base, ou None) e 'abstrata' em cada classe."""
    simples = {a: re.sub(r'(public )(?:abstract )?(class \w+) : \w+', r'\1\2', t).replace('public abstract class', 'public class') for a, t in projeto.items()}
    bases = {n: b for t in projeto.values() for n, b in re.findall(r'class (\w+) : (\w+)', t)}
    abst = {n for t in projeto.values() for n in re.findall(r'abstract class (\w+)', t)}
    return {n: {**v, 'base': bases.get(n), 'abstrata': n in abst} for n, v in c7.ler(simples).items()}


def ligacoes(projeto):
    """(quem guarda, quem é guardado, tipo), como na Aula 7, e mais (derivada, base, 'heranca')."""
    simples = {a: re.sub(r'(class \w+) : \w+', r'\1', t).replace('abstract class', 'class') for a, t in projeto.items()}
    return c7.ligacoes(simples) + [(n, v['base'], 'heranca') for n, v in ler(projeto).items() if v['base']]


# ---------------------------------------------------------------- AT01 e AT03 — o guerreiro e o mago
GUERREIRO_1 = '''class Guerreiro
{
    public string Nome { get; private set; }
    public int Vida { get; private set; }
    public int Escudos { get; private set; }

    public Guerreiro(string nome)
    {
        Nome = nome;
        Vida = 100;
        Escudos = 3;
    }

    public void ReceberDano(int pontos)
    {
        Vida = Vida - pontos;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }

    public void UsarEscudo()
    {
        Escudos = Escudos - 1;
    }
}
'''
MAGO_1 = '''class Mago
{
    public string Nome { get; private set; }
    public int Vida { get; private set; }
    public int Mana { get; private set; }

    public Mago(string nome)
    {
        Nome = nome;
        Vida = 100;
        Mana = 80;
    }

    public void ReceberDano(int pontos)
    {
        Vida = Vida - pontos;
    }

    public void LancarMagia()
    {
        Mana = Mana - 20;
    }
}
'''
PERSONAGEM = '''class Personagem
{
    public string Nome { get; private set; }
    public int Vida { get; private set; }

    public Personagem(string nome)
    {
        Nome = nome;
        Vida = 100;
    }

    public void ReceberDano(int pontos)
    {
        Vida = Vida - pontos;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }
}
'''
GUERREIRO = '''class Guerreiro : Personagem
{
    public int Escudos { get; private set; }

    public Guerreiro(string nome) : base(nome)
    {
        Escudos = 3;
    }

    public void UsarEscudo()
    {
        Escudos = Escudos - 1;
    }
}
'''
MAGO = '''class Mago : Personagem
{
    public int Mana { get; private set; }

    public Mago(string nome) : base(nome)
    {
        Mana = 80;
    }

    public void LancarMagia()
    {
        Mana = Mana - 20;
    }
}
'''
ARQUEIRO = '''class Arqueiro : Personagem
{
    public int Flechas { get; private set; }

    public Arqueiro(string nome) : base(nome)
    {
        Flechas = 10;
    }

    public void Atirar()
    {
        Flechas = Flechas - 1;
    }
}
'''
_P1, _P3 = 'AT01_GuerreiroEMago', 'AT03_OsPersonagens'
_LUTA = '''Guerreiro bruna = new Guerreiro("Bruna");
Mago milo = new Mago("Milo");
{arq}
bruna.UsarEscudo();
bruna.ReceberDano(130);
milo.LancarMagia();
milo.ReceberDano(130);
{tiro}
Console.WriteLine($"{{bruna.Nome}}: {{bruna.Vida}} de vida, {{bruna.Escudos}} escudo(s)");
Console.WriteLine($"{{milo.Nome}}: {{milo.Vida}} de vida, {{milo.Mana}} de mana");
{fim}'''
_luta = lambda proj, titulo, arq='', tiro='', fim='': com_using(proj, titulo + _LUTA.format(arq=arq, tiro=tiro, fim=fim), 'Personagens')
_T1, _T3 = '// AT01 - O guerreiro e o mago\n\n', '// AT03 - Os personagens do jogo\n\n'
_pers = lambda proj, **c: {f'Personagens/{n}.cs': gaveta(proj, 'Personagens', t) for n, t in c.items()}
AT01 = {'Program.cs': _luta(_P1, _T1), **_pers(_P1, Guerreiro=GUERREIRO_1, Mago=MAGO_1)}
AT03 = {'Program.cs': _luta(_P3, _T3), **_pers(_P3, Guerreiro=GUERREIRO_1, Mago=MAGO_1)}
# passo a passo da AT03
_ARQ = 'Arqueiro nina = new Arqueiro("Nina");\n'
_TIRO = 'nina.Atirar();\nnina.ReceberDano(45);\n'
_NINA = 'Console.WriteLine($"{nina.Nome}: {nina.Vida} de vida, {nina.Flechas} flecha(s)");\n'
_GRUPO = '''
List<Personagem> grupo = new List<Personagem>();
grupo.Add(bruna);
grupo.Add(milo);
grupo.Add(nina);

Console.WriteLine("O GRUPO");

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"- {personagem.Nome}: {personagem.Vida} de vida");
}
'''
ABSTRATA = 'abstract ' + PERSONAGEM
AT03_P3 = {'Program.cs': _luta(_P3, _T3), **_pers(_P3, Personagem=PERSONAGEM, Guerreiro=GUERREIRO, Mago=MAGO_1)}
AT03_P4 = {'Program.cs': _luta(_P3, _T3), **_pers(_P3, Personagem=PERSONAGEM, Guerreiro=GUERREIRO, Mago=MAGO)}
AT03_P5 = {'Program.cs': _luta(_P3, _T3, _ARQ, _TIRO, _NINA), **_pers(_P3, Personagem=PERSONAGEM, Guerreiro=GUERREIRO, Mago=MAGO, Arqueiro=ARQUEIRO)}
_ALGUEM = 'Personagem alguem = new Personagem("Alguém");\nConsole.WriteLine($"{alguem.Nome}: {alguem.Vida} de vida");\n'
AT03_SOL = {'Program.cs': _luta(_P3, _T3, _ARQ, _TIRO, _NINA + _GRUPO), **_pers(_P3, Personagem=ABSTRATA, Guerreiro=GUERREIRO, Mago=MAGO, Arqueiro=ARQUEIRO)}

# ---------------------------------------------------------------- AT04 — os jogos escolares (do diagrama para o código)
_P4 = 'AT04_JogosEscolares'
ATLETA = '''abstract class Atleta
{
    public string Nome { get; private set; }
    public int Medalhas { get; private set; }

    public Atleta(string nome)
    {
        Nome = nome;
    }

    public void GanharMedalha()
    {
        Medalhas = Medalhas + 1;
    }
}
'''
CORREDOR = '''class Corredor : Atleta
{
    public int Metros { get; private set; }

    public Corredor(string nome, int metros) : base(nome)
    {
        Metros = metros;
    }
}
'''
NADADOR = '''class Nadador : Atleta
{
    public string Estilo { get; private set; }

    public Nadador(string nome, string estilo) : base(nome)
    {
        Estilo = estilo;
    }
}
'''
DELEGACAO = '''class Delegacao
{
    public string Escola { get; private set; }
    public List<Atleta> Atletas { get; private set; }

    public Delegacao(string escola)
    {
        Escola = escola;
        Atletas = new List<Atleta>();
    }

    public void Inscrever(Atleta atleta)
    {
        Atletas.Add(atleta);
    }

    public int ContarMedalhas()
    {
        int total = 0;

        foreach (Atleta atleta in Atletas)
        {
            total = total + atleta.Medalhas;
        }

        return total;
    }
}
'''
_PROG4 = '''// AT04 - Os jogos escolares: do diagrama para o código

Corredor bia = new Corredor("Bia", 100);
Nadador teo = new Nadador("Téo", "costas");

bia.GanharMedalha();
bia.GanharMedalha();
teo.GanharMedalha();

Console.WriteLine($"{bia.Nome} corre {bia.Metros} m");
Console.WriteLine($"{teo.Nome} nada {teo.Estilo}");

Delegacao escola = new Delegacao("Escola Aurora");
escola.Inscrever(bia);
escola.Inscrever(teo);

Console.WriteLine(escola.Escola);

foreach (Atleta atleta in escola.Atletas)
{
    Console.WriteLine($"- {atleta.Nome}: {atleta.Medalhas} medalha(s)");
}

Console.WriteLine($"Medalhas: {escola.ContarMedalhas()}");
'''
_VAZIA4 = 'class {n}\n{{\n    // escreva a classe a partir do diagrama\n}}\n'
_BASE4 = {'Program.cs': com_using(_P4, _PROG4, 'Atletas', 'Delegacoes'), 'Atletas/Atleta.cs': gaveta(_P4, 'Atletas', ATLETA),
          'Delegacoes/Delegacao.cs': gaveta(_P4, 'Delegacoes', DELEGACAO, 'Atletas')}
AT04 = {**_BASE4, **{f'Atletas/{n}.cs': gaveta(_P4, 'Atletas', _VAZIA4.format(n=n)) for n in ('Corredor', 'Nadador')}}
AT04_SOL = {**_BASE4, 'Atletas/Corredor.cs': gaveta(_P4, 'Atletas', CORREDOR), 'Atletas/Nadador.cs': gaveta(_P4, 'Atletas', NADADOR)}

# ---------------------------------------------------------------- Exemplo resolvido — a rede social
_PE = 'Exemplo_RedeSocial'
PUBLICACAO = '''abstract class Publicacao
{
    public string Autor { get; private set; }
    public int Curtidas { get; private set; }

    public Publicacao(string autor)
    {
        Autor = autor;
    }

    public void Curtir()
    {
        Curtidas = Curtidas + 1;
    }
}
'''
FOTO = '''class Foto : Publicacao
{
    public string Legenda { get; private set; }

    public Foto(string autor, string legenda) : base(autor)
    {
        Legenda = legenda;
    }
}
'''
VIDEO = '''class Video : Publicacao
{
    public int Segundos { get; private set; }

    public Video(string autor, int segundos) : base(autor)
    {
        if (segundos < 1)
        {
            throw new ArgumentException($"Duração inválida: {segundos} s. Use 1 ou mais.");
        }

        Segundos = segundos;
    }
}
'''
EXEMPLO = {'Program.cs': com_using(_PE, '''// Exemplo: a foto e o vídeo são publicações

Foto quadra = new Foto("Duda", "Treino de sábado");
Video gol = new Video("Rafa", 12);

quadra.Curtir();
quadra.Curtir();
gol.Curtir();

Console.WriteLine($"{quadra.Autor}: foto \\"{quadra.Legenda}\\"");
Console.WriteLine($"{gol.Autor}: vídeo de {gol.Segundos} s");

List<Publicacao> mural = new List<Publicacao>();
mural.Add(quadra);
mural.Add(gol);

Console.WriteLine("MURAL");

foreach (Publicacao publicacao in mural)
{
    Console.WriteLine($"- {publicacao.Autor}: {publicacao.Curtidas} curtida(s)");
}
''', 'Publicacoes'), 'Publicacoes/Publicacao.cs': gaveta(_PE, 'Publicacoes', PUBLICACAO), 'Publicacoes/Foto.cs': gaveta(_PE, 'Publicacoes', FOTO),
           'Publicacoes/Video.cs': gaveta(_PE, 'Publicacoes', VIDEO)}

# ---------------------------------------------------------------- AT05 — a oficina recebe os tornos
_CAB8 = c7._CAB7 + '// Aula 8: prensa e torno são equipamentos. O que é comum mora em Equipamento.\n'
EQUIPAMENTO = '''abstract class Equipamento
{
    public string Nome { get; private set; }
    public StatusDaMaquina Status { get; private set; }
    public int Ano { get; private set; }

    public Equipamento(string nome, int ano)
    {
        Nome = nome;
        Ano = ano;
        Status = StatusDaMaquina.Operando;
    }

    public void EnviarParaManutencao()
    {
        Status = StatusDaMaquina.EmManutencao;
    }

    public void VoltarAOperar()
    {
        Status = StatusDaMaquina.Operando;
    }

    public string DescreverStatus()
    {
        if (Status == StatusDaMaquina.EmManutencao)
        {
            return "Em manutenção";
        }
        else
        {
            return "Operando";
        }
    }
}
'''
PRENSA = '''class Prensa : Equipamento
{
    const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir

    public int LimiteDeTemperatura { get; private set; }   // em °C
    public int UltimaLeitura { get; private set; }         // em °C

    public Prensa(string nome, int limite, int ano) : base(nome, ano)
    {
        if (limite < 1 || limite > TemperaturaMaxima)
        {
            throw new ArgumentException($"Limite inválido na {nome}: {limite} °C. Use de 1 a {TemperaturaMaxima}.");
        }

        LimiteDeTemperatura = limite;
    }

    public void RegistrarLeitura(int temperatura)
    {
        if (temperatura < 0 || temperatura > TemperaturaMaxima)
        {
            throw new ArgumentException($"Leitura inválida na {Nome}: {temperatura} °C. Use de 0 a {TemperaturaMaxima}.");
        }

        UltimaLeitura = temperatura;
    }

    public string CalcularSituacao()
    {
        if (UltimaLeitura > LimiteDeTemperatura)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "Dentro do limite";
        }
    }
}
'''
TORNO = '''class Torno : Equipamento
{
    const int RotacaoMaxima = 3000;   // em rpm: o que o contador consegue medir

    public int LimiteDeRotacao { get; private set; }   // em rpm
    public int UltimaRotacao { get; private set; }     // em rpm

    public Torno(string nome, int limite, int ano) : base(nome, ano)
    {
        if (limite < 1 || limite > RotacaoMaxima)
        {
            throw new ArgumentException($"Limite inválido no {nome}: {limite} rpm. Use de 1 a {RotacaoMaxima}.");
        }

        LimiteDeRotacao = limite;
    }

    public void RegistrarRotacao(int rotacao)
    {
        if (rotacao < 0 || rotacao > RotacaoMaxima)
        {
            throw new ArgumentException($"Rotação inválida no {Nome}: {rotacao} rpm. Use de 0 a {RotacaoMaxima}.");
        }

        UltimaRotacao = rotacao;
    }

    public string CalcularSituacao()
    {
        if (UltimaRotacao > LimiteDeRotacao)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "Dentro do limite";
        }
    }
}
'''
_M = 'Maquinas/Maquina.cs'
_O = 'Ordens/OrdemDeServico.cs'
_TIPO = lambda t: re.sub(r'\bMaquina (?=\w+ = |maquina\b|Maquina\b)|(?<=new )Maquina(?=\()|(?<=List<)Maquina(?=>)', lambda m: m[0].replace('Maquina', 'Prensa', 1), t)


def passo_1(t):
    """Só o Renomear (Ctrl+R, Ctrl+R) de Maquina para Prensa: muda o tipo em todo o projeto; a propriedade Maquina da ordem continua."""
    p = dict(c7.OFICINA_7[t])
    prensa = p.pop(_M).replace('public class Maquina', 'public class Prensa').replace('public Maquina(', 'public Prensa(')
    return {**p, 'Program.cs': _TIPO(p['Program.cs']), 'Maquinas/Prensa.cs': prensa, _O: _TIPO(p[_O])}


def parte_a(t):
    """O que é comum sobe para Equipamento, e Prensa herda."""
    p = passo_1(t)
    return {**mude(p, 'Program.cs', (c7._CAB7, _CAB8)), 'Maquinas/Equipamento.cs': gaveta(SOLUCAO, 'Maquinas', EQUIPAMENTO), 'Maquinas/Prensa.cs': gaveta(SOLUCAO, 'Maquinas', PRENSA)}


def parte_b(t):
    """A ordem guarda um equipamento, seja ele qual for."""
    p = mude(parte_a(t), _O, ('public Prensa Maquina {', 'public Equipamento Equipamento {'), ('Prensa maquina)', 'Equipamento equipamento)'), ('Maquina = maquina;', 'Equipamento = equipamento;'))
    return mude(p, 'Program.cs', ('ordem.Maquina.Nome', 'ordem.Equipamento.Nome'), ('Ordem  Máquina     Status', 'Ordem  Equipamento Status'))


_TORNOS = '''Torno torno01 = new Torno("TORNO-01", 2000, 2025);
Torno torno02 = new Torno("TORNO-02", 1500, 2026);
torno01.RegistrarRotacao(1800);
torno02.RegistrarRotacao(1650);

List<Torno> tornos = new List<Torno>();
tornos.Add(torno01);
tornos.Add(torno02);

'''
BLOCO_1 = '''List<Equipamento> equipamentos = new List<Equipamento>();   // cabe prensa e cabe torno

foreach (Prensa prensa in prensas)
{
    equipamentos.Add(prensa);
}

foreach (Torno torno in tornos)
{
    equipamentos.Add(torno);
}

int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Equipamento    Ano   Status");

foreach (Equipamento equipamento in equipamentos)
{
    Console.WriteLine($"{equipamento.Nome,-12}{equipamento.Ano,6}   {equipamento.DescreverStatus()}");

    if (equipamento.Status == StatusDaMaquina.EmManutencao)
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

'''
BLOCO_2 = '''Console.WriteLine();
Console.WriteLine("PRENSAS");
Console.WriteLine("Nome          Limite    Leitura   Situação");

foreach (Prensa prensa in prensas)
{
    Console.WriteLine($"{prensa.Nome,-10}{prensa.LimiteDeTemperatura,7} °C{prensa.UltimaLeitura,8} °C   {prensa.CalcularSituacao()}");
}

Console.WriteLine();
Console.WriteLine("TORNOS");
Console.WriteLine("Nome          Limite    Rotação   Situação");

foreach (Torno torno in tornos)
{
    Console.WriteLine($"{torno.Nome,-10}{torno.LimiteDeRotacao,6} rpm{torno.UltimaRotacao,7} rpm   {torno.CalcularSituacao()}");
}

'''
_ORDEM_105 = '''OrdemDeServico ordem105 = new OrdemDeServico(105, torno02);
ordem105.AdicionarServico("Trocar a ferramenta de corte", 25);

'''


def parte_c(t):
    """Os tornos chegam: a classe Torno, a lista que cabe todos e a ordem 105."""
    p = parte_b(t)
    prog = re.sub(r'\bmaquinas\b', 'prensas', p['Program.cs']).replace('foreach (Prensa maquina in', 'foreach (Prensa prensa in')
    i, j = prog.index('int emManutencao'), prog.index('Tecnico carla')
    k = prog.index('ordem101.Iniciar(')
    prog = prog[:i] + _TORNOS + BLOCO_1 + BLOCO_2 + prog[j:k] + _ORDEM_105 + prog[k:].replace('ordens.Add(ordem104);\n', 'ordens.Add(ordem104);\nordens.Add(ordem105);\n')
    return {**p, 'Program.cs': prog, 'Maquinas/Torno.cs': gaveta(SOLUCAO, 'Maquinas', TORNO)}


P1, A, B, OFICINA_8 = ({t: f(t) for t in 'XY'} for f in (passo_1, parte_a, parte_b, parte_c))
BLOCOS = f'''AULA 8 - BLOCOS PARA COPIAR (AT05, Parte C)
Copie só o bloco que o passo pede e cole no Program.cs. Não copie os títulos.

========== BLOCO 1 - todos os equipamentos numa lista só ==========

{BLOCO_1.strip()}

========== BLOCO 2 - as prensas e os tornos, cada um com o que é seu ==========

{BLOCO_2.strip()}
'''


def caso_da_oficina(linha, t='X'):
    """Os testes da dupla: a linha entra logo antes da lista dos equipamentos (Bloco 1)."""
    return mude(OFICINA_8[t], 'Program.cs', ('List<Equipamento> equipamentos', linha + '\nList<Equipamento> equipamentos'))


# ---------------------------------------------------------------- AT06 — a estante de jogos (separar o comum sozinho)
_P6 = 'AT06_EstanteDeJogos'
DIGITAL_1 = '''class JogoDigital
{
    public string Titulo { get; private set; }
    public int HorasJogadas { get; private set; }
    public int TamanhoEmGb { get; private set; }

    public JogoDigital(string titulo, int tamanho)
    {
        Titulo = titulo;
        TamanhoEmGb = tamanho;
    }

    public void Jogar(int horas)
    {
        HorasJogadas = HorasJogadas + horas;
    }
}
'''
FISICO_1 = '''class JogoFisico
{
    public string Titulo { get; private set; }
    public int HorasJogadas { get; private set; }
    public string EmprestadoPara { get; private set; }

    public JogoFisico(string titulo)
    {
        Titulo = titulo;
        EmprestadoPara = "ninguém";
    }

    public void Jogar(int horas)
    {
        HorasJogadas = HorasJogadas + horas;
    }

    public void Emprestar(string amigo)
    {
        EmprestadoPara = amigo;
    }
}
'''
JOGO = '''abstract class Jogo
{
    public string Titulo { get; private set; }
    public int HorasJogadas { get; private set; }

    public Jogo(string titulo)
    {
        Titulo = titulo;
    }

    public void Jogar(int horas)
    {
        HorasJogadas = HorasJogadas + horas;
    }
}
'''
DIGITAL = '''class JogoDigital : Jogo
{
    public int TamanhoEmGb { get; private set; }

    public JogoDigital(string titulo, int tamanho) : base(titulo)
    {
        TamanhoEmGb = tamanho;
    }
}
'''
FISICO = '''class JogoFisico : Jogo
{
    public string EmprestadoPara { get; private set; }

    public JogoFisico(string titulo) : base(titulo)
    {
        EmprestadoPara = "ninguém";
    }

    public void Emprestar(string amigo)
    {
        EmprestadoPara = amigo;
    }
}
'''
_PROG6 = '''// AT06 - A estante de jogos: duas classes quase iguais

JogoDigital corrida = new JogoDigital("Corrida na Chuva", 40);
JogoFisico castelo = new JogoFisico("Castelo de Papel");

corrida.Jogar(3);
corrida.Jogar(2);
castelo.Jogar(4);
castelo.Emprestar("Rafa");

Console.WriteLine($"{corrida.Titulo}: {corrida.HorasJogadas} h, ocupa {corrida.TamanhoEmGb} GB");
Console.WriteLine($"{castelo.Titulo}: {castelo.HorasJogadas} h, está com {castelo.EmprestadoPara}");
'''
_ESTANTE = '''
List<Jogo> estante = new List<Jogo>();
estante.Add(corrida);
estante.Add(castelo);

int horas = 0;

foreach (Jogo jogo in estante)
{
    horas = horas + jogo.HorasJogadas;
}

Console.WriteLine($"Horas na estante: {horas}");
'''
_jogos = lambda extra='', **c: {'Program.cs': com_using(_P6, _PROG6 + extra, 'Jogos'), **{f'Jogos/{n}.cs': gaveta(_P6, 'Jogos', t) for n, t in c.items()}}
AT06 = _jogos(JogoDigital=DIGITAL_1, JogoFisico=FISICO_1)
AT06_SOL = _jogos(_ESTANTE, Jogo=JOGO, JogoDigital=DIGITAL, JogoFisico=FISICO)

# ---------------------------------------------------------------- onde cada projeto fica
_nome = lambda projeto, de: renomeie(projeto, de, de + '_solucao')
PROGRAMAS = {
    ALUNO / _P1: AT01,
    ALUNO / _PE: EXEMPLO,
    ALUNO / _P3: AT03,
    ALUNO / _P4: AT04,
    ALUNO / _P6: AT06,
    GAB / f'{_P3}_solucao': _nome(AT03_SOL, _P3),
    GAB / f'{_P4}_solucao': _nome(AT04_SOL, _P4),
    GAB / f'{_P6}_solucao': _nome(AT06_SOL, _P6),
    GAB / 'Turno_X' / SOLUCAO: OFICINA_8['X'],
    GAB / 'Turno_Y' / SOLUCAO: OFICINA_8['Y'],
    DOC / 'PontoDePartida_Aula7' / SOLUCAO: c7.OFICINA_7['X'],
}
_PE_, _G, _MG = 'Personagens/Personagem.cs', 'Personagens/Guerreiro.cs', 'Personagens/Mago.cs'
_EQ, _PR, _TO = 'Maquinas/Equipamento.cs', 'Maquinas/Prensa.cs', 'Maquinas/Torno.cs'
_SEM_BASE = (' : base(nome)', '')
VARIANTES = {
    'AT03_passo2_sem_base': mude(AT03_P3, _G, _SEM_BASE),
    'AT03_passo3': AT03_P3, 'AT03_passo4': AT03_P4, 'AT03_passo5': AT03_P5,
    'AT03_passo6_antes': {**AT03_P5, 'Program.cs': AT03_P5['Program.cs'] + _ALGUEM},
    'AT03_passo6_abstrata': {**AT03_SOL, 'Program.cs': AT03_P5['Program.cs'] + _ALGUEM},
    'AT05_ParteA1_X': P1['X'], 'AT05_ParteA1_Y': P1['Y'], 'AT05_ParteA_X': A['X'], 'AT05_ParteA_Y': A['Y'], 'AT05_ParteB_X': B['X'], 'AT05_ParteB_Y': B['Y'],
    'AT05_T1_equipamento_generico': caso_da_oficina('Equipamento generico = new Equipamento("EQUIPAMENTO-00", 2020);'),
    'AT05_T2_rotacao_impossivel': caso_da_oficina('torno01.RegistrarRotacao(5000);'),
    'AT05_T3_temperatura_no_torno': caso_da_oficina('torno01.RegistrarLeitura(70);'),
    'AT05_T4_torno_em_manutencao': caso_da_oficina('torno01.EnviarParaManutencao();'),
    # os erros que mais aparecem
    'ERRO_01_sem_base_na_oficina': mude(OFICINA_8['X'], _TO, (' : base(nome, ano)', '')),
    'ERRO_02_nome_na_filha': mude(AT03_P4, _G, ('        Escudos = 3;', '        Nome = nome;\n            Escudos = 3;')),
    'ERRO_03_dado_repetido': mude(OFICINA_8['X'], _PR, ('        public int LimiteDeTemperatura', '        public string Nome { get; private set; }\n        public int LimiteDeTemperatura')),
    'ERRO_04_sem_dois_pontos': mude(OFICINA_8['X'], _TO, ('class Torno : Equipamento', 'class Torno')),
    'ERRO_05_ordem_so_de_prensa': {**OFICINA_8['X'], _O: A['X'][_O], 'Program.cs': OFICINA_8['X']['Program.cs'].replace('ordem.Equipamento.Nome', 'ordem.Maquina.Nome')},
    'ERRO_06_situacao_na_lista_geral': mude(OFICINA_8['X'], 'Program.cs', ('{equipamento.DescreverStatus()}', '{equipamento.CalcularSituacao()}')),
    'ERRO_07_base_trocada': mude(OFICINA_8['X'], _TO, ('base(nome, ano)', 'base(ano, nome)')),
    'ERRO_08_abstract_na_filha': mude(OFICINA_8['X'], _TO, ('public class Torno', 'public abstract class Torno')),
    'ERRO_09_base_sem_construtor': mude(AT03_P4, _PE_, ('        public Personagem(string nome)\n        {\n            Nome = nome;\n            Vida = 100;\n        }\n\n', '')),
    'ERRO_10_vida_na_filha': mude(AT03_P4, _MG, ('            Mana = Mana - 20;', '            Mana = Mana - 20;\n            Vida = Vida + 10;')),
    'ERRO_11_metodo_repetido': mude(AT03_P4, _MG, ('        public void LancarMagia()', '        public void ReceberDano(int pontos)\n        {\n        }\n\n        public void LancarMagia()')),
    'ERRO_12_corte_sem_colar': mude(A['X'], _EQ, (re.search(r'        public string DescreverStatus\(\).*?\n        \}\n', A['X'][_EQ], re.S)[0], '')),
    'ERRO_13_mago_sem_apagar': {**AT03_SOL, _MG: mude(AT03, _MG, ('class Mago', 'class Mago : Personagem'), ('Mago(string nome)', 'Mago(string nome) : base(nome)'))[_MG]},
    'ERRO_14_so_o_metodo_ficou': mude(AT03_P4, _MG, ('        public void LancarMagia()', '        public void ReceberDano(int pontos)\n        {\n            Vida = Vida - pontos;\n        }\n\n        public void LancarMagia()')),
    # para o docente: o que perguntam
    'EXTRA_torno_de_prensa': mude(OFICINA_8['X'], _TO, ('class Torno : Equipamento', 'class Torno : Prensa'), (': base(nome, ano)', ': base(nome, 100, ano)')),
    'EXTRA_duas_bases': mude(AT03_SOL, _MG, ('class Mago : Personagem', 'class Mago : Personagem, Guerreiro')),
    'EXTRA_protected': mude(mude(AT03_P4, _PE_, ('public int Vida { get; private set; }', 'public int Vida { get; protected set; }')), _MG,
                            ('            Mana = Mana - 20;', '            Mana = Mana - 20;\n            Vida = Vida + 10;')),
    'EXTRA_neta': {**AT03_SOL, 'Personagens/Cavaleiro.cs': gaveta(_P3, 'Personagens', '''class Cavaleiro : Guerreiro
{
    public string Cavalo { get; private set; }

    public Cavaleiro(string nome, string cavalo) : base(nome)
    {
        Cavalo = cavalo;
    }
}
'''), 'Program.cs': AT03_SOL['Program.cs'] + '\nCavaleiro ivo = new Cavaleiro("Ivo", "Trovão");\nivo.UsarEscudo();\nConsole.WriteLine($"{ivo.Nome} monta {ivo.Cavalo}: {ivo.Vida} de vida, {ivo.Escudos} escudo(s)");\n'},
    'EXTRA_ultimo_caso_da_base': mude(AT03_P4, 'Program.cs', ('Mago milo = new Mago("Milo");', 'Personagem milo = new Mago("Milo");')),
}

# ---------------------------------------------------------------- o roteiro do Git: hoje quem começa é a Pessoa 2
MSG_1, MSG_2, MSG_3 = 'Prensa herda de Equipamento, e a ordem aceita qualquer equipamento', 'Os tornos entram no cadastro', 'Diagrama de classes, versão 3'


def diagrama_da_oficina(destino):
    """A versão 3 do diagrama (feita por drawio_be_a008.py), na pasta Diagramas do projeto."""
    destino.mkdir(parents=True, exist_ok=True)
    for ext in ('drawio', 'png'):
        origem = DOC / 'Gabaritos' / 'drawio' / f'AT05_Oficina_v3_solucao.{ext}'
        if origem.exists():
            shutil.copyfile(origem, destino / f'Diagrama_de_Classes.{ext}')


def roteiro_git():
    """Parte do repositório da dupla, com a oficina da Aula 7. O Beto faz as Partes A e B; a Ana, as Partes C e D."""
    raiz = BUILD / 'BE'
    ana, remoto = raiz / 'ana' / SOLUCAO, raiz / 'remoto' / 'cadastro-da-oficina.git'
    autora = lambda c: {**c, 'Program.cs': c['Program.cs'].replace('empresa fictícia)\n', 'empresa fictícia)\n// Dupla: Ana Souza e Beto Lima\n', 1)}

    def grave(pasta, codigo):
        for arq, texto in autora(codigo).items():
            (pasta / arq).parent.mkdir(exist_ok=True)
            (pasta / arq).write_text(texto, encoding='utf-8-sig')

    base.escrever(ana, autora(c7.OFICINA_7['X']))
    r = c9.RoteiroFixo('AT05', ana)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    c7.diagrama_da_oficina(ana / 'Diagramas')
    r.git('add', '.')
    r.git('commit', '-m', c7.MSG_3)
    r.git('branch', '-M', 'main')
    r.git('remote', 'add', 'origin', '../../remoto/cadastro-da-oficina.git')
    r.git('push', '-u', 'origin', 'main')
    (raiz / 'beto').mkdir()
    b = c9.RoteiroFixo('AT05 Beto', raiz / 'beto')
    b.git('clone', '../remoto/cadastro-da-oficina.git')
    b.pasta = raiz / 'beto' / 'cadastro-da-oficina'
    b.git('config', 'user.name', 'Beto Lima')
    b.git('config', 'user.email', 'beto.lima@example.com')
    # a aula começa aqui
    r.git('pull')
    b.git('pull')
    # Partes A e B, com o Beto no teclado: o Renomear também muda o nome do arquivo
    (b.pasta / _M).unlink()
    grave(b.pasta, B['X'])
    for args in (('status',), ('add', '.'), ('status', '--short'), ('commit', '-m', MSG_1), ('push',)):
        b.git(*args)
    r.git('pull')
    grave(ana, OFICINA_8['X'])                            # Parte C, com a Ana no teclado
    for args in (('status', '--short'), ('add', '.'), ('commit', '-m', MSG_2), ('push',)):
        r.git(*args)
    diagrama_da_oficina(ana / 'Diagramas')                # Parte D, ainda com a Ana
    for args in (('status', '--short'), ('add', '.'), ('commit', '-m', MSG_3), ('push',)):
        r.git(*args)
    b.git('pull')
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
    (ALUNO / 'AT05_BlocosParaCopiar.txt').write_text(BLOCOS, encoding='utf-8-sig')
    for t in 'XY':
        diagrama_da_oficina(GAB / f'Turno_{t}' / SOLUCAO / 'Diagramas')
    c7.diagrama_da_oficina(DOC / 'PontoDePartida_Aula7' / SOLUCAO / 'Diagramas')
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        nomes = {(p.name if p.name != SOLUCAO else p.parent.name): c for p, c in PROGRAMAS.items()}
        base.testar(BUILD, {**nomes, **VARIANTES}, roteiro_git, sys.argv[2:])
