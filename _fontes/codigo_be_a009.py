# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 9 de Programação Back-End (polimorfismo e interface; Etapa 3 da SA2) e testa tudo.

Sequência: a fila de if, em que a arqueira faz magia (AT01); o treino do time, exemplo resolvido; todos atacam, com método abstrato e
override (AT03); a sala do barril, com a interface (AT04, no mesmo projeto); na tomada, exemplo de interface; a inspeção da oficina,
em dupla (AT05); a playlist misturada, para trocar a fila de if sozinho (AT06); o projeto da BE-NP1b.

Regras únicas da aula: quem pede não pergunta o tipo; a base promete com "abstract", a derivada responde com "override"; família usa
classe base, habilidade usa interface. "virtual" aparece uma vez, como resposta padrão. LINQ fica para a Aula 10.

Uso: python codigo_be_a009.py                    gera os arquivos
     python codigo_be_a009.py testar NOME...     refaz só os programas indicados
     python codigo_be_a009.py testar             compila e executa tudo em build/be_a009 e refaz o roteiro do Git
"""
import re
import shutil
import subprocess
import sys

import codigo_a009 as c9
import codigo_be_a005 as c5
import codigo_be_a007 as c7
import codigo_be_a008 as c8
import codigo_be_base as base
from codigo_be_a001 import UC
from codigo_be_a004 import SOLUCAO, com_using, gaveta, mude, renomeie

AULA = UC / 'Aula_009'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a009'


# ---------------------------------------------------------------- do código para o diagrama, agora com a interface e o método abstrato
def _simples(projeto):
    """O projeto sem o que é novo de hoje: o contrato na linha da classe, e as palavras abstract e override dos métodos."""
    t = {a: re.sub(r'\b(class \w+ : \w+), I[A-Z]\w+', r'\1', x) for a, x in projeto.items()}
    t = {a: re.sub(r'\b(class \w+) : I[A-Z]\w+', r'\1', x) for a, x in t.items()}
    return {a: re.sub(r'(public )(?:abstract|override|virtual) (string|int|void)', r'\1\2', x) for a, x in t.items() if 'interface' not in x}


def ler(projeto):
    """Como codigo_be_a008.ler, e mais: 'abstratos' (as linhas dos métodos sem corpo), 'assina' (a interface, ou None) e as interfaces."""
    cx = c8.ler(_simples(projeto))
    junto = '\n'.join(projeto.values())
    for n, v in cx.items():
        corpo = re.search(rf'class {n}\b(.*?)^    \}}$', junto, re.S | re.M)
        m = re.search(rf'class {n} : (?:\w+, )?(I[A-Z]\w+)', junto)
        abst = re.findall(r'public abstract \w+ (\w+)\(', corpo[1]) if corpo else []
        v |= {'assina': m[1] if m else None, 'abstratos': [k for k, t in enumerate(v['metodos']) if re.match(r'\+ (\w+)', t)[1] in abst]}
    for nome, corpo in re.findall(r'public interface (\w+)\s*\{\n(.*?)^    \}', junto, re.S | re.M):
        pares = lambda t: ', '.join(f'{p.split()[1]}: {p.split()[0]}' for p in t.split(', ') if p)
        cx[nome] = {'tipo': 'interface', 'base': None, 'abstrata': False, 'assina': None, 'abstratos': [],
                    'dados': [f'+ {n}: {t}' for t, n in re.findall(r'^ +(\w+) (\w+) \{ get; \}', corpo, re.M)],
                    'metodos': [f'+ {n}({pares(a)})' + ('' if t == 'void' else f': {t}') for t, n, a in re.findall(r'^ +(\w+) (\w+)\((.*?)\);', corpo, re.M)]}
    return cx


def ligacoes(projeto):
    """As da Aula 8 e mais (classe, interface, 'contrato')."""
    return c8.ligacoes(_simples(projeto)) + [(n, v['assina'], 'contrato') for n, v in ler(projeto).items() if v['assina']]


# ---------------------------------------------------------------- AT01 — a fila de if
_P1 = 'AT01_AFilaDeIf'
PERSONAGEM_1 = '''class Personagem
{
    public string Nome { get; private set; }
    public string Tipo { get; private set; }   // "guerreiro", "mago" ou "arqueiro"

    public Personagem(string nome, string tipo)
    {
        Nome = nome;
        Tipo = tipo;
    }

    public string Atacar()
    {
        if (Tipo == "guerreiro")
        {
            return "golpe de espada";
        }
        else if (Tipo == "mago")
        {
            return "bola de fogo";
        }
        else
        {
            return "flecha certeira";
        }
    }

    public string Defender()
    {
        if (Tipo == "guerreiro")
        {
            return "levanta o escudo";
        }
        else
        {
            return "cria uma barreira de magia";
        }
    }
}
'''
AT01 = {'Program.cs': com_using(_P1, '''// AT01 - A fila de if

List<Personagem> grupo = new List<Personagem>();
grupo.Add(new Personagem("Bruna", "guerreiro"));
grupo.Add(new Personagem("Milo", "mago"));
grupo.Add(new Personagem("Nina", "arqueiro"));

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"{personagem.Nome} ataca: {personagem.Atacar()}");
    Console.WriteLine($"{personagem.Nome} se defende: {personagem.Defender()}");
}
''', 'Personagens'), 'Personagens/Personagem.cs': gaveta(_P1, 'Personagens', PERSONAGEM_1)}

# ---------------------------------------------------------------- exemplo resolvido — o treino do time
_PT = 'Exemplo_TreinoDoTime'
JOGADOR = '''abstract class Jogador
{
    public string Nome { get; private set; }

    public Jogador(string nome)
    {
        Nome = nome;
    }

    public abstract string Treinar();   // todo jogador treina; cada um sabe como
}
'''
GOLEIRO = '''class Goleiro : Jogador
{
    public Goleiro(string nome) : base(nome)
    {
    }

    public override string Treinar()
    {
        return "defende 20 pênaltis";
    }
}
'''
ZAGUEIRO = '''class Zagueiro : Jogador
{
    public Zagueiro(string nome) : base(nome)
    {
    }

    public override string Treinar()
    {
        return "cabeceia 25 bolas para longe";
    }
}
'''
ATACANTE = '''class Atacante : Jogador
{
    public int Chutes { get; private set; }   // quantos chutes por treino

    public Atacante(string nome, int chutes) : base(nome)
    {
        Chutes = chutes;
    }

    public override string Treinar()
    {
        return $"chuta {Chutes} vezes a gol";
    }
}
'''
EXEMPLO_TREINO = {'Program.cs': com_using(_PT, '''// Exemplo: um pedido só, "treinem!", e cada um treina do seu jeito

List<Jogador> time = new List<Jogador>();
time.Add(new Goleiro("Caio"));
time.Add(new Zagueiro("Duda"));
time.Add(new Atacante("Bia", 40));
time.Add(new Atacante("Rafa", 25));

Console.WriteLine("TREINEM!");

foreach (Jogador jogador in time)
{
    Console.WriteLine($"- {jogador.Nome} {jogador.Treinar()}");
}
''', 'Jogadores'), **{f'Jogadores/{n}.cs': gaveta(_PT, 'Jogadores', t) for n, t in (('Jogador', JOGADOR), ('Goleiro', GOLEIRO), ('Zagueiro', ZAGUEIRO), ('Atacante', ATACANTE))}}

# ---------------------------------------------------------------- AT03 — todos atacam, cada um do seu jeito
_P3 = 'AT03_TodosAtacam'
_ATACAR = '''
    public override string Atacar()
    {{
{corpo}
    }}
}}
'''
_com = lambda texto, corpo: texto[:texto.rindex('}\n')] + _ATACAR.format(corpo='\n'.join('        ' + l if l else l for l in corpo.split('\n')))
GUERREIRO = _com(c8.GUERREIRO, 'return "golpe de espada, 30 de dano";')
MAGO = _com(c8.MAGO, 'LancarMagia();\nreturn "bola de fogo, 45 de dano";')
ARQUEIRO = _com(c8.ARQUEIRO, 'Atirar();\nreturn "flecha certeira, 20 de dano";')
CURANDEIRO = '''class Curandeiro : Personagem
{
    public Curandeiro(string nome) : base(nome)
    {
    }

    public override string Atacar()
    {
        return "não ataca: cura o grupo, 25 de vida";
    }
}
'''
PERSONAGEM = c8.ABSTRATA[:c8.ABSTRATA.rindex('}\n')] + '''
    public abstract string Atacar();
}
'''
_PROG3 = '''// AT03 - Todos atacam, cada um do seu jeito

Guerreiro bruna = new Guerreiro("Bruna");
Mago milo = new Mago("Milo");
Arqueiro nina = new Arqueiro("Nina");

List<Personagem> grupo = new List<Personagem>();
grupo.Add(bruna);
grupo.Add(milo);
grupo.Add(nina);

Console.WriteLine("O GRUPO ATACA");

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"- {personagem.Nome}");
}
'''
_LINHA = ('Console.WriteLine($"- {personagem.Nome}");', 'Console.WriteLine($"- {personagem.Nome}: {personagem.Atacar()}");')
_pers = lambda **c: {f'Personagens/{n}.cs': gaveta(_P3, 'Personagens', t) for n, t in c.items()}
_PE, _G, _MG, _AR = (f'Personagens/{n}.cs' for n in ('Personagem', 'Guerreiro', 'Mago', 'Arqueiro'))
AT03 = {'Program.cs': com_using(_P3, _PROG3, 'Personagens'), **_pers(Personagem=c8.ABSTRATA, Guerreiro=c8.GUERREIRO, Mago=c8.MAGO, Arqueiro=c8.ARQUEIRO)}
AT03_P1 = mude(AT03, 'Program.cs', _LINHA)
AT03_P2 = {**AT03_P1, **_pers(Personagem=PERSONAGEM)}
AT03_P3 = {**AT03_P2, **_pers(Guerreiro=GUERREIRO)}
AT03_P5 = {**AT03_P3, **_pers(Mago=MAGO, Arqueiro=ARQUEIRO)}
AT03_SOL = {**mude(AT03_P5, 'Program.cs', ('Arqueiro nina = new Arqueiro("Nina");\n', 'Arqueiro nina = new Arqueiro("Nina");\nCurandeiro lia = new Curandeiro("Lia");\n'),
                   ('grupo.Add(nina);\n', 'grupo.Add(nina);\ngrupo.Add(lia);\n')), **_pers(Curandeiro=CURANDEIRO)}
# a resposta padrão, na conversa do docente
_VIRTUAL = '''
        public virtual string Defender()
        {
            return "se protege com os braços";
        }
    }
}
'''
_ESCUDO = '''
        public override string Defender()
        {
            UsarEscudo();
            return "levanta o escudo";
        }
    }
}
'''
_no_fim = lambda projeto, arq, corpo: {**projeto, arq: projeto[arq][:projeto[arq].rindex('    }\n}\n')] + corpo}
AT03_DEFESA = mude(_no_fim(_no_fim(AT03_SOL, _PE, _VIRTUAL), _G, _ESCUDO), 'Program.cs', (_LINHA[1], _LINHA[1].replace('Atacar', 'Defender')), ('O GRUPO ATACA', 'O GRUPO SE DEFENDE'))

# ---------------------------------------------------------------- AT04 — a sala do barril (no projeto da AT03)
CONTRATO_4 = '''interface IAtingivel
{
    string Nome { get; }
    void ReceberDano(int pontos);
}
'''
_COISA = '''class {classe} : IAtingivel
{{
    public string Nome {{ get; private set; }}
    public string Estado {{ get; private set; }}

    public {classe}(string nome)
    {{
        Nome = nome;
        Estado = "{antes}";
    }}

    public void ReceberDano(int pontos)
    {{
        Estado = "{depois}";
    }}
}}
'''
BARRIL = _COISA.format(classe='Barril', antes='inteiro', depois='em pedaços')
PORTA = _COISA.format(classe='Porta', antes='trancada', depois='arrombada')
_SALA = '''
Barril barril = new Barril("Barril de óleo");
{porta}
List<IAtingivel> sala = new List<IAtingivel>();
sala.Add(bruna);
sala.Add(milo);
sala.Add(barril);
{add}
Console.WriteLine();
Console.WriteLine("A BOLA DE FOGO EXPLODE NA SALA");

foreach (IAtingivel alvo in sala)
{{
    alvo.ReceberDano(45);
    Console.WriteLine($"- {{alvo.Nome}} levou 45 de dano");
}}

Console.WriteLine($"{{bruna.Nome}}: {{bruna.Vida}} de vida");
Console.WriteLine($"{{barril.Nome}}: {{barril.Estado}}");
{fim}'''
_cen = lambda **c: {f'Cenario/{n}.cs': gaveta(_P3, 'Cenario', t) for n, t in c.items()}
_ASSINA = ('public abstract class Personagem', 'public abstract class Personagem : IAtingivel')
_ass = lambda p: {**p, _PE: f'using {_P3}.Cenario;\n\n' + p[_PE].replace(*_ASSINA)}
_prog4 = lambda p, **k: {**p, 'Program.cs': p['Program.cs'].replace(f'using {_P3}.Personagens;', f'using {_P3}.Cenario;\nusing {_P3}.Personagens;') + _SALA.format(**{'porta': '', 'add': '', 'fim': '', **k})}
AT04_P3 = {**_ass(AT03_SOL), **_cen(IAtingivel=CONTRATO_4)}                       # o personagem assina: nada muda na tela
AT04_VAZIO = {**AT04_P3, **_cen(Barril='class Barril : IAtingivel\n{\n}\n')}       # o contrato vira lista de tarefas
AT04_P5 = _prog4({**AT04_P3, **_cen(Barril=BARRIL)})
AT04_SOL = _prog4({**AT04_P3, **_cen(Barril=BARRIL, Porta=PORTA)}, porta='Porta porta = new Porta("Porta do castelo");\n', add='sala.Add(porta);\n',
                  fim='Console.WriteLine($"{porta.Nome}: {porta.Estado}");\n')
BARRIL_FAMILIA = 'class Barril : Personagem\n{\n    public Barril(string nome) : base(nome)\n    {\n    }\n}\n'

# ---------------------------------------------------------------- exemplo resolvido — na tomada
_PN = 'Exemplo_NaTomada'
CONTRATO_N = '''interface IRecarregavel
{
    string Nome { get; }
    int CalcularMinutos();   // quanto falta para a carga completa
}
'''
_CARGA = '''class {classe} : IRecarregavel
{{
    public string Nome {{ get; private set; }}
    public int Bateria {{ get; private set; }}   // de 0 a 100

    public {classe}(string nome, int bateria)
    {{
        Nome = nome;
        Bateria = bateria;
    }}

    public int CalcularMinutos()
    {{
        return {conta};   // {nota}
    }}
}}
'''
CELULAR = _CARGA.format(classe='Celular', conta='100 - Bateria', nota='1 minuto para cada 1%')
PATINETE = _CARGA.format(classe='Patinete', conta='(100 - Bateria) * 4', nota='4 minutos para cada 1%')
CONTROLE = '''class Controle : IRecarregavel
{
    public string Nome { get; private set; }

    public Controle(string nome)
    {
        Nome = nome;
    }

    public int CalcularMinutos()
    {
        return 90;   // este não mostra a bateria: fica sempre 90 minutos
    }
}
'''
EXEMPLO_TOMADA = {'Program.cs': com_using(_PN, '''// Exemplo: o que está na tomada não é da mesma família, mas tudo recarrega

List<IRecarregavel> naTomada = new List<IRecarregavel>();
naTomada.Add(new Celular("Celular da Bia", 55));
naTomada.Add(new Patinete("Patinete do Téo", 50));
naTomada.Add(new Controle("Controle do videogame"));

Console.WriteLine("NA TOMADA");

foreach (IRecarregavel aparelho in naTomada)
{
    Console.WriteLine($"- {aparelho.Nome}: faltam {aparelho.CalcularMinutos()} min");
}
''', 'Aparelhos'), **{f'Aparelhos/{n}.cs': gaveta(_PN, 'Aparelhos', t) for n, t in (('IRecarregavel', CONTRATO_N), ('Celular', CELULAR), ('Patinete', PATINETE), ('Controle', CONTROLE))}}

# ---------------------------------------------------------------- AT05 — a inspeção da oficina
_CAB9 = c8._CAB8 + '// Aula 9: o mesmo pedido, "faça a sua inspeção", e cada um responde do seu jeito.\n'
_EQ, _PR, _TO, _QU, _IN = 'Maquinas/Equipamento.cs', 'Maquinas/Prensa.cs', 'Maquinas/Torno.cs', 'Inspecoes/QuadroDeFerramentas.cs', 'Inspecoes/IInspecionavel.cs'
_ABSTRATO = '\n        public abstract string Inspecionar();\n    }\n}\n'
_ANTES = '''        public string Inspecionar()
        {{
            if ({conta})
            {{
                return "ACIMA DO LIMITE";
            }}
            else
            {{
                return "Dentro do limite";
            }}
        }}
'''
_DEPOIS = '''        public override string Inspecionar()
        {{
            string {nome} = $"{texto}";

            if ({conta})
            {{
                return $"ACIMA DO LIMITE: {{{nome}}}";
            }}
            else
            {{
                return $"Dentro do limite: {{{nome}}}";
            }}
        }}
'''
_CONTA = {_PR: 'UltimaLeitura > LimiteDeTemperatura', _TO: 'UltimaRotacao > LimiteDeRotacao'}
_MEDIDA = {_PR: '{UltimaLeitura} °C (até {LimiteDeTemperatura})', _TO: '{UltimaRotacao} rpm (até {LimiteDeRotacao})'}
_CONTA_2 = {_PR: ' || UltimaVibracao > LimiteDeVibracao', _TO: ' || Desgaste > DesgasteMaximo'}
_MEDIDA_2 = {_PR: ', {UltimaVibracao} mm/s (até {LimiteDeVibracao})', _TO: ', ferramenta {Desgaste}% gasta (até {DesgasteMaximo})'}
_TABELA = '''Console.WriteLine();
Console.WriteLine("INSPEÇÃO DO DIA");

foreach (Equipamento equipamento in equipamentos)
{
    Console.WriteLine($"{equipamento.Nome,-12}{equipamento.Inspecionar()}");
}

'''


def passo_1(t):
    """Só o Renomear: CalcularSituacao vira Inspecionar na Prensa e na Torno. A tela não muda."""
    return {a: x.replace('CalcularSituacao', 'Inspecionar') for a, x in c8.OFICINA_8[t].items()}


def passo_2(t, override=True):
    """A base promete; sem override, o programa não compila."""
    p = passo_1(t)
    p[_EQ] = p[_EQ][:p[_EQ].rindex('    }\n}\n')] + _ABSTRATO
    return {**p, **{a: p[a].replace('public string Inspecionar', 'public override string Inspecionar') for a in (_PR, _TO)}} if override else p


def passo_3(t):
    """O relatório entra no programa, antes das duas tabelas."""
    p = passo_2(t)
    return mude(p, 'Program.cs', ('Console.WriteLine();\nConsole.WriteLine("PRENSAS");', _TABELA + 'Console.WriteLine();\nConsole.WriteLine("PRENSAS");'), (c8._CAB8, _CAB9))


def passo_4(t):
    """Cada um conta a sua medida."""
    p = passo_3(t)
    for a in (_PR, _TO):
        p = mude(p, a, (_ANTES.format(conta=_CONTA[a]).replace('public string', 'public override string'), _DEPOIS.format(nome='medida', texto=_MEDIDA[a], conta=_CONTA[a])))
    return p


def parte_a(t):
    """Sem as duas tabelas e com uma lista só."""
    p = passo_4(t)
    g = p['Program.cs']
    i, j = g.index('Console.WriteLine();\nConsole.WriteLine("PRENSAS");'), g.index('Tecnico carla')
    g = g[:i] + g[j:]
    i, j = g.index('List<Equipamento> equipamentos'), g.index('int emManutencao')
    g = g[:i] + g[j:]
    g = g.replace('List<Prensa> prensas = new List<Prensa>();', 'List<Equipamento> equipamentos = new List<Equipamento>();   // cabe prensa e cabe torno')
    g = g.replace('prensas.Add', 'equipamentos.Add').replace('List<Torno> tornos = new List<Torno>();\n', '').replace('tornos.Add', 'equipamentos.Add')
    return {**p, 'Program.cs': g}


CONTRATO = '''interface IInspecionavel
{
    string Nome { get; }
    string Inspecionar();
}
'''
QUADRO = '''class QuadroDeFerramentas : IInspecionavel
{
    public string Nome { get; private set; }
    public int Ganchos { get; private set; }      // um para cada ferramenta
    public int Penduradas { get; private set; }   // as que estavam no lugar

    public QuadroDeFerramentas(string nome, int ganchos)
    {
        if (ganchos < 1)
        {
            throw new ArgumentException($"Quadro inválido, {nome}: {ganchos} ganchos. Use 1 ou mais.");
        }

        Nome = nome;
        Ganchos = ganchos;
    }

    public void RegistrarContagem(int penduradas)
    {
        if (penduradas < 0 || penduradas > Ganchos)
        {
            throw new ArgumentException($"Contagem inválida no {Nome}: {penduradas} ferramentas. Use de 0 a {Ganchos}.");
        }

        Penduradas = penduradas;
    }

    public string Inspecionar()
    {
        if (Penduradas < Ganchos)
        {
            return $"INCOMPLETO: {Penduradas} de {Ganchos} ferramentas";
        }
        else
        {
            return $"Completo: {Penduradas} de {Ganchos} ferramentas";
        }
    }
}
'''
_LISTA_B = '''QuadroDeFerramentas quadro01 = new QuadroDeFerramentas("QUADRO-01", 24);
quadro01.RegistrarContagem(22);

List<IInspecionavel> inspecoes = new List<IInspecionavel>();   // cabe quem sabe se inspecionar

foreach (Equipamento equipamento in equipamentos)
{
    inspecoes.Add(equipamento);
}

inspecoes.Add(quadro01);

'''
_TABELA_B = _TABELA.replace('Equipamento equipamento in equipamentos', 'IInspecionavel item in inspecoes').replace('equipamento.', 'item.')


def assinada(t):
    """Parte B, até a assinatura: Equipamento cumpre o contrato sem mudar mais nada."""
    p = parte_a(t)
    p = {**p, _EQ: f'using {SOLUCAO}.Inspecoes;\n\n' + p[_EQ].replace('public abstract class Equipamento', 'public abstract class Equipamento : IInspecionavel')}
    return {**p, _IN: gaveta(SOLUCAO, 'Inspecoes', CONTRATO)}


def parte_b(t):
    """O quadro de ferramentas entra no relatório: não é equipamento, mas sabe se inspecionar."""
    p = {**assinada(t), _QU: gaveta(SOLUCAO, 'Inspecoes', QUADRO)}
    return mude(p, 'Program.cs', (_TABELA, _LISTA_B + _TABELA_B), (f'using {SOLUCAO}.Equipes;\n', f'using {SOLUCAO}.Equipes;\nusing {SOLUCAO}.Inspecoes;\n'))


B1_DADOS = '''const int VibracaoMaxima = 50;    // em mm/s: o que o sensor consegue medir
const int LimiteDeVibracao = 7;   // em mm/s: igual para todas as prensas
public int UltimaVibracao { get; private set; }   // em mm/s
'''
B1_METODO = '''public void RegistrarVibracao(int vibracao)
{
    if (vibracao < 0 || vibracao > VibracaoMaxima)
    {
        throw new ArgumentException($"Vibração inválida na {Nome}: {vibracao} mm/s. Use de 0 a {VibracaoMaxima}.");
    }

    UltimaVibracao = vibracao;
}
'''
B2_DADOS = '''const int DesgasteMaximo = 80;   // em %: passou disso, a ferramenta de corte é trocada
public int Desgaste { get; private set; }   // em %: 0 é ferramenta nova
'''
B2_METODO = '''public void RegistrarDesgaste(int desgaste)
{
    if (desgaste < 0 || desgaste > 100)
    {
        throw new ArgumentException($"Desgaste inválido no {Nome}: {desgaste}%. Use de 0 a 100.");
    }

    Desgaste = desgaste;
}
'''
BLOCO_3 = '''// a segunda medida do dia
prensa02.RegistrarVibracao(4);
prensa05.RegistrarVibracao(2);
prensa08.RegistrarVibracao(6);
prensa11.RegistrarVibracao(9);
prensa12.RegistrarVibracao(3);
torno01.RegistrarDesgaste(35);
torno02.RegistrarDesgaste(60);
'''
_recua = lambda t: '\n'.join('        ' + l if l else l for l in t.rstrip('\n').split('\n')) + '\n'


def parte_c(t):
    """A segunda medida: vibração na prensa, desgaste da ferramenta no torno. Fora das duas classes, só entram os registros."""
    p = parte_b(t)
    for a, dados, metodo in ((_PR, B1_DADOS, B1_METODO), (_TO, B2_DADOS, B2_METODO)):
        cab = next(l for l in p[a].split('\n') if l.lstrip().startswith('const int')) + '\n'
        p = mude(p, a, (cab, cab + _recua(dados)), ('        public override string Inspecionar', _recua(metodo) + '\n        public override string Inspecionar'),
                 (_DEPOIS.format(nome='medida', texto=_MEDIDA[a], conta=_CONTA[a]).replace('public override string Inspecionar', '§', 1).split('§')[1],
                  _DEPOIS.format(nome='medidas', texto=_MEDIDA[a] + _MEDIDA_2[a], conta=_CONTA[a] + _CONTA_2[a]).replace('public override string Inspecionar', '§', 1).split('§')[1]))
    return mude(p, 'Program.cs', ('equipamentos.Add(torno01);', BLOCO_3 + '\nequipamentos.Add(torno01);'))


P1, A2, A3, A4, A, ASS, B, OFICINA_9 = ({t: f(t) for t in 'XY'} for f in (passo_1, passo_2, passo_3, passo_4, parte_a, assinada, parte_b, parte_c))
BLOCOS = f'''AULA 9 - BLOCOS PARA COPIAR (AT05, Parte C)
Copie só o bloco que o passo pede. Não copie os títulos.

========== BLOCO 1 - na classe Prensa, logo abaixo da constante ==========

{B1_DADOS.strip()}

========== BLOCO 1 - na classe Prensa, antes do Inspecionar ==========

{B1_METODO.strip()}

========== BLOCO 2 - na classe Torno, logo abaixo da constante ==========

{B2_DADOS.strip()}

========== BLOCO 2 - na classe Torno, antes do Inspecionar ==========

{B2_METODO.strip()}

========== BLOCO 3 - no Program.cs, antes de equipamentos.Add(torno01) ==========

{BLOCO_3.strip()}
'''


def caso_da_oficina(linha, projeto=None):
    """Os testes da dupla: a linha entra logo depois de inspecoes.Add(quadro01)."""
    return mude(projeto or B['X'], 'Program.cs', ('inspecoes.Add(quadro01);\n', 'inspecoes.Add(quadro01);\n' + linha + '\n'))


# ---------------------------------------------------------------- AT06 — a playlist misturada
_P6 = 'AT06_PlaylistMisturada'
FAIXA_1 = '''class Faixa
{
    public string Titulo { get; private set; }
    public string Tipo { get; private set; }   // "música", "podcast" ou "áudio"

    public Faixa(string titulo, string tipo)
    {
        Titulo = titulo;
        Tipo = tipo;
    }

    public string Tocar()
    {
        if (Tipo == "música")
        {
            return "toca do começo ao fim";
        }
        else if (Tipo == "podcast")
        {
            return "continua de onde parou";
        }
        else
        {
            return "toca acelerado";
        }
    }
}
'''
FAIXA = '''abstract class Faixa
{
    public string Titulo { get; private set; }

    public Faixa(string titulo)
    {
        Titulo = titulo;
    }

    public abstract string Tocar();
}
'''
_FAIXA_DE = '''class {n} : Faixa
{{
    public {n}(string titulo) : base(titulo)
    {{
    }}

    public override string Tocar()
    {{
        return "{r}";
    }}
}}
'''
_TOCAM = (('Musica', 'toca do começo ao fim'), ('Podcast', 'continua de onde parou'), ('Audio', 'toca acelerado'))
_PROG6 = '''// AT06 - A playlist misturada

List<Faixa> playlist = new List<Faixa>();
playlist.Add(new Faixa("Chuva no telhado", "música"));
playlist.Add(new Faixa("Histórias do vestiário", "podcast"));
playlist.Add(new Faixa("Recado da Nina", "áudio"));

foreach (Faixa faixa in playlist)
{
    Console.WriteLine($"{faixa.Titulo}: {faixa.Tocar()}");
}
'''
AT06 = {'Program.cs': com_using(_P6, _PROG6, 'Faixas'), 'Faixas/Faixa.cs': gaveta(_P6, 'Faixas', FAIXA_1)}
AT06_SOL = {'Program.cs': com_using(_P6, re.sub(r'new Faixa\("(.*?)", "(.*?)"\)', lambda m: f'new {dict(música="Musica", podcast="Podcast", áudio="Audio")[m[2]]}("{m[1]}")', _PROG6), 'Faixas'),
            'Faixas/Faixa.cs': gaveta(_P6, 'Faixas', FAIXA), **{f'Faixas/{n}.cs': gaveta(_P6, 'Faixas', _FAIXA_DE.format(n=n, r=r)) for n, r in _TOCAM}}
_BAIXAR = '''
        public {palavra} string Baixar()
        {{
            return "{r}";
        }}
    }}
}}
'''
AT06_EXTRA = mude(_no_fim(_no_fim(AT06_SOL, 'Faixas/Faixa.cs', _BAIXAR.format(palavra='virtual', r='baixada')), 'Faixas/Audio.cs', _BAIXAR.format(palavra='override', r='não dá para baixar')),
                  'Program.cs', ('{faixa.Tocar()}', '{faixa.Tocar()}, {faixa.Baixar()}'))

# ---------------------------------------------------------------- BE-NP1b — personagens: cada um do seu jeito
_PNP = 'NP1b_CadaUmDoSeuJeito'
PERSONAGEM_N = '''abstract class Personagem
{
    public string Nome { get; private set; }
    public int Energia { get; private set; }   // de 0 a 100

    public Personagem(string nome)
    {
        Nome = nome;
        Energia = 100;
    }

    public void GastarEnergia(int pontos)
    {
        Energia = Energia - pontos;

        if (Energia < 0)
        {
            Energia = 0;
        }
    }

    public abstract string Agir();   // cada um do seu jeito
}
'''
SKATISTA = '''class Skatista : Personagem
{
    public string Manobra { get; private set; }

    public Skatista(string nome, string manobra) : base(nome)
    {
        Manobra = manobra;
    }

    public override string Agir()
    {
        GastarEnergia(20);
        return $"acerta o {Manobra} na terceira tentativa";
    }
}
'''
_PROG_N = '''// BE-NP1b - Personagens: cada um do seu jeito
// O Skatista é o modelo. Troque o elenco pelos seus três personagens.

List<Personagem> elenco = new List<Personagem>();
{elenco}
Console.WriteLine("HORA DE AGIR");

foreach (Personagem personagem in elenco)
{{
    Console.WriteLine($"- {{personagem.Nome}} {{personagem.Agir()}}");
}}

Console.WriteLine();
Console.WriteLine("ENERGIA QUE SOBROU");

foreach (Personagem personagem in elenco)
{{
    Console.WriteLine($"- {{personagem.Nome}}: {{personagem.Energia}}");
}}
'''
_np = lambda elenco, **c: {'Program.cs': com_using(_PNP, _PROG_N.format(elenco=elenco), 'Personagens'), **{f'Personagens/{n}.cs': gaveta(_PNP, 'Personagens', t) for n, t in c.items()}}
NP1B = _np('elenco.Add(new Skatista("Téo", "ollie"));\n', Personagem=PERSONAGEM_N, Skatista=SKATISTA)
BATERISTA = '''class Baterista : Personagem
{
    public int Baquetas { get; private set; }

    public Baterista(string nome) : base(nome)
    {
        Baquetas = 4;
    }

    public override string Agir()
    {
        GastarEnergia(40);
        Baquetas = Baquetas - 1;
        return $"faz o solo e quebra uma baqueta: sobram {Baquetas}";
    }
}
'''
VOCALISTA = '''class Vocalista : Personagem
{
    public string Musica { get; private set; }

    public Vocalista(string nome, string musica) : base(nome)
    {
        if (musica == "")
        {
            throw new ArgumentException($"Falta a música de {nome}.");
        }

        Musica = musica;
    }

    public override string Agir()
    {
        GastarEnergia(30);
        return $"canta {Musica} e chama a plateia";
    }
}
'''
ROADIE = '''class Roadie : Personagem
{
    public int Cabos { get; private set; }

    public Roadie(string nome, int cabos) : base(nome)
    {
        Cabos = cabos;
    }

    public override string Agir()
    {
        GastarEnergia(10);
        return $"confere os {Cabos} cabos do palco";
    }
}
'''
NP1B_EX = _np('elenco.Add(new Baterista("Gil"));\nelenco.Add(new Vocalista("Mel", "Chuva no telhado"));\nelenco.Add(new Roadie("Zeca", 12));\n',
              Personagem=PERSONAGEM_N, Baterista=BATERISTA, Vocalista=VOCALISTA, Roadie=ROADIE)

# ---------------------------------------------------------------- onde cada projeto fica
_nome = lambda projeto, de, para=None: renomeie(projeto, de, para or de + '_solucao')
_P4S = 'AT04_SalaDoBarril_solucao'
PROGRAMAS = {
    ALUNO / _P1: AT01,
    ALUNO / _PT: EXEMPLO_TREINO,
    ALUNO / _P3: AT03,
    ALUNO / _PN: EXEMPLO_TOMADA,
    ALUNO / _P6: AT06,
    ALUNO / _PNP: NP1B,
    GAB / f'{_P3}_solucao': _nome(AT03_SOL, _P3),
    GAB / _P4S: _nome(AT04_SOL, _P3, _P4S),
    GAB / f'{_P6}_solucao': _nome(AT06_SOL, _P6),
    GAB / f'{_PNP}_exemplo': _nome(NP1B_EX, _PNP, f'{_PNP}_exemplo'),
    GAB / 'Turno_X' / SOLUCAO: OFICINA_9['X'],
    GAB / 'Turno_Y' / SOLUCAO: OFICINA_9['Y'],
    DOC / 'PontoDePartida_Aula8' / SOLUCAO: c8.OFICINA_8['X'],
}
_OV = ('public override string', 'public string')
VARIANTES = {
    'AT03_passo1_sem_promessa': AT03_P1, 'AT03_passo2_tres_devem': AT03_P2, 'AT03_passo3_dois_devem': AT03_P3, 'AT03_passo5': AT03_P5,
    'AT03_passo7_sem_override': mude(AT03_SOL, _G, _OV),
    'AT03_com_defesa': AT03_DEFESA,
    'AT04_barril_da_familia': {**AT03_SOL, 'Personagens/Barril.cs': gaveta(_P3, 'Personagens', BARRIL_FAMILIA)},
    'AT04_passo3_assinado': AT04_P3, 'AT04_passo4_contrato_vazio': AT04_VAZIO, 'AT04_passo5': AT04_P5,
    'AT05_ParteA1_X': P1['X'], 'AT05_ParteA1_Y': P1['Y'], 'AT05_ParteA2_sem_override': passo_2('X', False), 'AT05_ParteA2_X': A2['X'],
    'AT05_ParteA3_X': A3['X'], 'AT05_ParteA4_X': A4['X'], 'AT05_ParteA_X': A['X'], 'AT05_ParteA_Y': A['Y'],
    'AT05_ParteB_assinada_X': ASS['X'], 'AT05_ParteB_X': B['X'], 'AT05_ParteB_Y': B['Y'],
    'AT05_T1_contagem_impossivel': caso_da_oficina('quadro01.RegistrarContagem(30);'),
    'AT05_T2_quadro_na_familia': caso_da_oficina('equipamentos.Add(quadro01);'),
    'AT05_T3_quadro_em_manutencao': caso_da_oficina('quadro01.EnviarParaManutencao();'),
    'AT05_T4_desgaste_alto': caso_da_oficina('torno01.RegistrarDesgaste(90);', OFICINA_9['X']),
    'AT06_quer_mais_um': AT06_EXTRA,
    # os erros que mais aparecem
    'ERRO_01_abstrato_com_corpo': mude(AT03_SOL, _PE, ('public abstract string Atacar();', 'public abstract string Atacar()\n        {\n            return "";\n        }')),
    'ERRO_02_classe_sem_abstract': mude(AT03_SOL, _PE, ('public abstract class', 'public class')),
    'ERRO_03_nome_digitado_errado': mude(AT03_SOL, _G, ('string Atacar()', 'string Atakar()')),
    'ERRO_04_override_no_contrato': mude(AT04_SOL, 'Cenario/Barril.cs', ('public void ReceberDano', 'public override void ReceberDano')),
    'ERRO_05_contrato_sem_public': mude(AT04_SOL, 'Cenario/Barril.cs', ('public void ReceberDano', 'void ReceberDano')),
    'ERRO_06_nao_assinou': mude(B['X'], _QU, (' : IInspecionavel', '')),
    'ERRO_07_new_da_interface': mude(AT04_SOL, 'Program.cs', ('sala.Add(bruna);', 'IAtingivel alguem = new IAtingivel();\nsala.Add(bruna);')),
    'ERRO_08_sem_using': mude(B['X'], _EQ, (f'using {SOLUCAO}.Inspecoes;\n\n', '')),
    'ERRO_09_private_set_no_contrato': mude(AT04_SOL, 'Cenario/IAtingivel.cs', ('{ get; }', '{ get; private set; }')),
    'ERRO_10_contrato_com_corpo_vazio': mude(AT04_SOL, 'Cenario/IAtingivel.cs', ('void ReceberDano(int pontos);', 'void ReceberDano(int pontos)\n        {\n        }')),
    'ERRO_11_vida_do_alvo': mude(AT04_SOL, 'Program.cs', ('{alvo.Nome} levou', '{alvo.Nome}, {alvo.Vida}, levou')),
    'ERRO_12_contrato_antes_da_base': mude(AT04_SOL, _G, ('class Guerreiro : Personagem', 'class Guerreiro : IAtingivel, Personagem'), ('namespace', f'using {_P3}.Cenario;\n\nnamespace')),
    'ERRO_13_sem_ponto_e_virgula': mude(AT03_SOL, _PE, ('public abstract string Atacar();', 'public abstract string Atacar()')),
    'ERRO_14_barril_sem_contrato': mude(AT04_SOL, 'Cenario/Barril.cs', (' : IAtingivel', '')),
    'ERRO_15_resposta_de_outro_tipo': mude(AT03_SOL, _G, ('public override string Atacar', 'public override void Atacar'), ('return "golpe de espada, 30 de dano";', 'Console.WriteLine("golpe de espada, 30 de dano");')),
    'ERRO_16_using_no_quadro': mude(B['X'], 'Program.cs', (f'using {SOLUCAO}.Inspecoes;\n', '')),
    # para o docente: o que perguntam
    'EXTRA_dois_contratos': mude({**AT04_SOL, **_cen(IEmpurravel='interface IEmpurravel\n{\n    string Empurrar();\n}\n')}, 'Cenario/Barril.cs', ('class Barril : IAtingivel', 'class Barril : IAtingivel, IEmpurravel'),
                                ('        public void ReceberDano', '        public string Empurrar()\n        {\n            return "rola para o lado";\n        }\n\n        public void ReceberDano')),
    'EXTRA_base_e_contrato': mude(AT04_SOL, _G, ('class Guerreiro : Personagem', 'class Guerreiro : Personagem, IAtingivel'), ('namespace', f'using {_P3}.Cenario;\n\nnamespace')),
    'EXTRA_base_ponto': mude(AT03_DEFESA, _G, ('return "levanta o escudo";', 'return base.Defender() + " e levanta o escudo";')),
    'EXTRA_curandeiro_sem_construtor': mude(AT03_SOL, 'Personagens/Curandeiro.cs', ('        public Curandeiro(string nome) : base(nome)\n        {\n        }\n\n', '')),
    'EXTRA_is_prensa': mude(OFICINA_9['X'], 'Program.cs', ('    Console.WriteLine($"{item.Nome,-12}{item.Inspecionar()}");\n', '    if (item is Prensa)\n    {\n        Console.WriteLine($"{item.Nome,-12}{item.Inspecionar()}");\n    }\n')),
    'EXTRA_virtual_sem_override': mude(AT03_DEFESA, _G, ('public override string Defender', 'public string Defender')),
}
VARIANTES['EXTRA_dois_contratos']['Program.cs'] += 'Console.WriteLine($"{barril.Nome} {barril.Empurrar()}");\n'

# ---------------------------------------------------------------- o roteiro do Git: hoje quem começa é a Pessoa 1
MSG_1, MSG_2, MSG_3, MSG_4 = 'Cada equipamento faz a sua inspeção', 'O quadro de ferramentas entra na inspeção', 'A inspeção confere duas medidas', 'Diagrama de classes, versão 4'


def diagrama_da_oficina(destino):
    """A versão 4 do diagrama (feita por drawio_be_a009.py), na pasta Diagramas do projeto."""
    destino.mkdir(parents=True, exist_ok=True)
    for ext in ('drawio', 'png'):
        origem = DOC / 'Gabaritos' / 'drawio' / f'AT05_Oficina_v4_solucao.{ext}'
        if origem.exists():
            shutil.copyfile(origem, destino / f'Diagrama_de_Classes.{ext}')


def roteiro_git():
    """Parte do repositório da dupla, com a oficina da Aula 8. A Ana faz as Partes A e D; o Beto, as Partes B e C."""
    raiz = BUILD / 'BE'
    ana, remoto = raiz / 'ana' / SOLUCAO, raiz / 'remoto' / 'cadastro-da-oficina.git'
    autora = lambda c: {**c, 'Program.cs': c['Program.cs'].replace('empresa fictícia)\n', 'empresa fictícia)\n// Dupla: Ana Souza e Beto Lima\n', 1)}

    def grave(pasta, codigo):
        for arq, texto in autora(codigo).items():
            (pasta / arq).parent.mkdir(exist_ok=True)
            (pasta / arq).write_text(texto, encoding='utf-8-sig')

    base.escrever(ana, autora(c8.OFICINA_8['X']))
    r = c9.RoteiroFixo('AT05', ana)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    c8.diagrama_da_oficina(ana / 'Diagramas')
    r.git('add', '.')
    r.git('commit', '-m', c8.MSG_3)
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
    grave(ana, A['X'])                                    # Parte A, com a Ana no teclado
    for args in (('status', '--short'), ('add', '.'), ('commit', '-m', MSG_1), ('push',)):
        r.git(*args)
    b.git('pull')
    for codigo, msg in ((B['X'], MSG_2), (OFICINA_9['X'], MSG_3)):   # Partes B e C, com o Beto
        grave(b.pasta, codigo)
        for args in (('status', '--short'), ('add', '.'), ('commit', '-m', msg), ('push',)):
            b.git(*args)
    r.git('pull')
    diagrama_da_oficina(ana / 'Diagramas')                # Parte D, com a Ana de novo
    for args in (('status', '--short'), ('add', '.'), ('commit', '-m', MSG_4), ('push',)):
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
if 'MT_galpao' in VARIANTES:    # as respostas da seção 19 que dependem do compilador
    _GAL = VARIANTES['MT_galpao']

    def _galpao(*trocas):
        c = _GAL
        for de, para in trocas:
            assert c.count(de) == 1, de
            c = c.replace(de, para)
        return c

    PAPAGAIO = 'class Papagaio : Animal\n{\n    public Papagaio(string nome) : base(nome)\n    {\n    }\n\n    public override string Falar()\n    {\n        return "loro quer biscoito";\n    }\n}\n'
    VARIANTES.update({
        'MT_gato_calado': _galpao(('    public override string Falar()\n    {\n        return "miau";\n    }\n', '')),
        'MT_mia_no_banho': _galpao(('banho.Add(fusca);\n', 'banho.Add(fusca);\nbanho.Add(mia);\n')),
        'MT_banho_que_fala': _galpao(('{item.Lavar()}', '{item.Falar()}')),
        'MT_papagaio': _galpao(('animais.Add(mia);\n', 'animais.Add(mia);\nanimais.Add(new Papagaio("Zuca"));\n')).rstrip() + '\n\n' + PAPAGAIO,
    })

if __name__ == '__main__':
    base.gerar(AULA, PROGRAMAS)
    (ALUNO / 'AT05_BlocosParaCopiar.txt').write_text(BLOCOS, encoding='utf-8-sig')
    for t in 'XY':
        diagrama_da_oficina(GAB / f'Turno_{t}' / SOLUCAO / 'Diagramas')
    c8.diagrama_da_oficina(DOC / 'PontoDePartida_Aula8' / SOLUCAO / 'Diagramas')
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        nomes = {(p.name if p.name != SOLUCAO else p.parent.name): c for p, c in PROGRAMAS.items()}
        base.testar(BUILD, {**nomes, **VARIANTES}, roteiro_git, sys.argv[2:])
