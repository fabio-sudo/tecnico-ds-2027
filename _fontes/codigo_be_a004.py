# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 4 de Programação Back-End (enumerações e organização em pacotes: a ordem de serviço) e testa tudo.

Sequência: a prensa que sumiu da conta (o status escrito sem o ç e o til); quem joga no gol (retomada); o quadro de missões, em papel;
o time com a posição numa lista fechada; o quadro de missões em código, com uma ficha dentro da outra, a recusa fora de hora e as
classes em pastas; na oficina, o status da máquina numa lista, as gavetas Maquinas e Ordens e a classe OrdemDeServico.

Regras únicas da aula: a lista fechada é um enum, com nome no singular e sem acento; quem mostra o texto bonito é o DescreverStatus;
cada classe e cada lista tem o próprio arquivo, com public na frente; o namespace é o que o Visual Studio escreve (projeto.pasta, com
chaves); valor que não serve é ArgumentException, pedido fora de hora é InvalidOperationException. Sem switch, sem List, sem this.

Uso: python codigo_be_a004.py                    gera os arquivos
     python codigo_be_a004.py testar NOME...     refaz só os programas indicados
     python codigo_be_a004.py testar             compila e executa tudo em build/be_a004 e refaz o roteiro do Git
"""
import subprocess
import sys
from pathlib import Path

import codigo_a009 as c9
import codigo_be_base as base
from codigo_a008 import troca
from codigo_be_a001 import MSG_1 as MSG_A1, MSG_2 as MSG_A2, OFICINA, OFICINA_ANTIGA, UC
from codigo_be_a002 import MSG_1 as MSG_B1, MSG_2 as MSG_B2, OFICINA_2, PARTE_B as PARTE_B2
from codigo_be_a003 import MSG_1 as MSG_C1, MSG_2 as MSG_C2, OFICINA_3, PARTE_B as PARTE_B3

AULA = UC / 'Aula_004'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'be_a004'


def lista(nome, *valores):
    """O enum, um valor por linha."""
    return f'enum {nome}\n{{\n' + ',\n'.join('    ' + v for v in valores) + '\n}\n'


def gaveta(projeto, pasta, corpo, *usa):
    """O arquivo como o Visual Studio cria (namespace projeto.pasta, com chaves, e public), com a classe ou a lista dentro."""
    dentro = '\n'.join(('    ' + l) if l else l for l in ('public ' + corpo).rstrip('\n').split('\n'))
    return ''.join(f'using {projeto}.{u};\n' for u in usa) + ('\n' if usa else '') + f'namespace {projeto}.{pasta}\n{{\n{dentro}\n}}\n'


def pedaco(codigo, comeco):
    """Uma classe ou um enum inteiro, tirado de um programa de um arquivo só."""
    i = codigo.index(comeco)
    return codigo[i:codigo.index('\n}\n', i) + 3]


def com_using(projeto, codigo, *pastas):
    """Os using na primeira linha do Program.cs, antes do comentário."""
    return ''.join(f'using {projeto}.{p};\n' for p in pastas) + '\n' + codigo


# ---------------------------------------------------------------- a história: o status escrito sem o ç e o til
HISTORIA = troca(OFICINA_3, ('    public void EnviarParaManutencao()\n    {\n        Status = "Em manutenção";', '    public void EnviarParaManutencao()\n    {\n        Status = "Em manutencao";'))

# ---------------------------------------------------------------- AT01 — quem joga no gol? (retomada)
JOGADOR = '''class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public string Posicao { get; private set; }

    public Jogador(string nome, int camisa, string posicao)
    {
        if (camisa < 1 || camisa > CamisaMaxima)
        {
            throw new ArgumentException($"Camisa inválida: {camisa}. Use de 1 a {CamisaMaxima}.");
        }

        Nome = nome;
        Camisa = camisa;
        Posicao = posicao;
    }

    public void MudarPosicao(string nova)
    {
        Posicao = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Posicao}";
    }
}
'''
_TIME = '''Jogador ana = new Jogador("Ana", 1, "Gol");
Jogador bia = new Jogador("Bia", 4, "Defesa");
Jogador caio = new Jogador("Caio", 12, "gol");
Jogador duda = new Jogador("Duda", 11, "Ataque");
'''
AT01 = '// AT01 - Quem joga no gol?\n\n' + _TIME + '''
Jogador[] time = { ana, bia, caio, duda };
int noGol = 0;   // contador

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());

    if (time[i].Posicao == "Gol")
    {
        noGol = noGol + 1;
    }
}

Console.WriteLine($"No gol: {noGol}");

''' + JOGADOR

# ---------------------------------------------------------------- AT03 — a lista fechada
AT03 = AT01.replace('// AT01 - Quem joga no gol?\n', '// AT03 - A lista fechada (prática guiada)\n')
P1 = troca(AT03, ('"Duda", 11, "Ataque");\n', '"Duda", 11, "Ataque");\nbia.MudarPosicao("Batata");\n'))
POSICAO = lista('PosicaoEmCampo', 'Gol', 'Defesa', 'Meio', 'Ataque')
JOGADOR_E = troca(JOGADOR, ('public string Posicao', 'public PosicaoEmCampo Posicao'), ('string posicao', 'PosicaoEmCampo posicao'), ('string nova', 'PosicaoEmCampo nova'))
P2 = troca(P1, (JOGADOR, POSICAO + '\n' + JOGADOR_E))                              # os erros aparecem todos aqui
_CERTO = (('"Ana", 1, "Gol"', '"Ana", 1, PosicaoEmCampo.Gol'), ('"Bia", 4, "Defesa"', '"Bia", 4, PosicaoEmCampo.Defesa'),
          ('"Caio", 12, "gol"', '"Caio", 12, PosicaoEmCampo.Gol'), ('"Duda", 11, "Ataque"', '"Duda", 11, PosicaoEmCampo.Ataque'),
          ('time[i].Posicao == "Gol"', 'time[i].Posicao == PosicaoEmCampo.Gol'))
P3 = troca(P2, *_CERTO, ('bia.MudarPosicao("Batata");', 'bia.MudarPosicao(PosicaoEmCampo.Meio);'))
P4 = troca(P3, ('PosicaoEmCampo.Meio);', 'PosicaoEmCampo.Batata);'))
P5 = troca(P3, ('    Ataque\n}', '    Ataque,\n    Lateral\n}'), ('PosicaoEmCampo.Meio);', 'PosicaoEmCampo.Lateral);'))

# ---------------------------------------------------------------- AT04 — o quadro de missões
PERSONAGEM = '''class Personagem
{
    public string Nome { get; private set; }
    public int Nivel { get; private set; }

    public Personagem(string nome, int nivel)
    {
        Nome = nome;
        Nivel = nivel;
    }
}
'''
STATUS_MISSAO = lista('StatusDaMissao', 'Disponivel', 'EmAndamento', 'Concluida')
MISSAO = '''class Missao
{
    public string Nome { get; private set; }
    public Personagem Heroi { get; private set; }
    public StatusDaMissao Status { get; private set; }

    public Missao(string nome, Personagem heroi)
    {
        Nome = nome;
        Heroi = heroi;
        Status = StatusDaMissao.Disponivel;
    }

    public void Iniciar()
    {
        if (Status != StatusDaMissao.Disponivel)
        {
            throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para iniciar uma missão Disponível.");
        }

        Status = StatusDaMissao.EmAndamento;
    }

    public void Concluir()
    {
        Status = StatusDaMissao.Concluida;
    }

    public string DescreverStatus()
    {
        if (Status == StatusDaMissao.Disponivel)
        {
            return "Disponível";
        }
        else if (Status == StatusDaMissao.EmAndamento)
        {
            return "Em andamento";
        }
        else
        {
            return "Concluída";
        }
    }
}
'''
_PROG4 = '''Personagem lia = new Personagem("Lia", 5);
Personagem theo = new Personagem("Theo", 12);
Personagem kai = new Personagem("Kai", 9);

Missao gato = new Missao("Resgatar o gato", lia);
Missao portao = new Missao("Abrir o portão", theo);
Missao mapa = new Missao("Achar o mapa", kai);

gato.Iniciar();
gato.Concluir();
portao.Concluir();
mapa.Iniciar();

Missao[] quadro = { gato, portao, mapa };

for (int i = 0; i < quadro.Length; i++)
{
    Console.WriteLine($"{quadro[i].Nome,-18}{quadro[i].Heroi.Nome,-7}{quadro[i].DescreverStatus()}");
}
'''
AT04 = '// AT04 - O quadro de missões\n\n' + _PROG4 + '\n' + STATUS_MISSAO + '\n' + PERSONAGEM + '\n' + MISSAO
_RECUSA_M = ('        if (Status != StatusDaMissao.EmAndamento)\n        {\n'
             '            throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para concluir uma missão Em andamento.");\n        }\n\n')
MISSAO_B = troca(MISSAO, ('        Status = StatusDaMissao.Concluida;\n', _RECUSA_M + '        Status = StatusDaMissao.Concluida;\n'))
AT04_B_RECUSA = troca(AT04, (MISSAO, MISSAO_B))
AT04_B = troca(AT04_B_RECUSA, ('portao.Concluir();\n', ''))


def quadro_em_gavetas(projeto):
    """A Parte C: o Program.cs só com o programa, e cada classe na sua gaveta."""
    prog = AT04_B[:AT04_B.index('\nenum StatusDaMissao')]
    return {'Program.cs': com_using(projeto, prog, 'Missoes', 'Personagens'),
            'Personagens/Personagem.cs': gaveta(projeto, 'Personagens', PERSONAGEM),
            'Missoes/StatusDaMissao.cs': gaveta(projeto, 'Missoes', STATUS_MISSAO),
            'Missoes/Missao.cs': gaveta(projeto, 'Missoes', MISSAO_B, 'Personagens')}


AT04_PRONTA = quadro_em_gavetas('AT04_QuadroDeMissoes')

# ---------------------------------------------------------------- exemplos do Material Teórico
EX_ACAI = '''// Exemplo resolvido: o copo de açaí tem três tamanhos, e só três

Copo rita = new Copo("Rita", TamanhoDoCopo.Medio);
Copo ivo = new Copo("Ivo", TamanhoDoCopo.Grande);

Console.WriteLine(rita.Tamanho);
Console.WriteLine(rita.Apresentar());
Console.WriteLine(ivo.Apresentar());

''' + lista('TamanhoDoCopo', 'Pequeno', 'Medio', 'Grande') + '''
class Copo
{
    public string Cliente { get; private set; }
    public TamanhoDoCopo Tamanho { get; private set; }

    public Copo(string cliente, TamanhoDoCopo tamanho)
    {
        Cliente = cliente;
        Tamanho = tamanho;
    }

    public int CalcularMl()
    {
        if (Tamanho == TamanhoDoCopo.Pequeno)
        {
            return 300;
        }
        else if (Tamanho == TamanhoDoCopo.Medio)
        {
            return 500;
        }
        else
        {
            return 700;
        }
    }

    public string Apresentar()
    {
        return $"{Cliente}: açaí de {CalcularMl()} ml";
    }
}
'''
BANDA = '''class Banda
{
    public string Nome { get; private set; }
    public string Estilo { get; private set; }

    public Banda(string nome, string estilo)
    {
        Nome = nome;
        Estilo = estilo;
    }
}
'''
STATUS_SHOW = lista('StatusDoShow', 'Marcado', 'NoPalco', 'Encerrado')
SHOW = '''class Show
{
    public string Horario { get; private set; }
    public Banda Banda { get; private set; }
    public StatusDoShow Status { get; private set; }

    public Show(string horario, Banda banda)
    {
        Horario = horario;
        Banda = banda;
        Status = StatusDoShow.Marcado;
    }

    public void Comecar()
    {
        if (Status != StatusDoShow.Marcado)
        {
            throw new InvalidOperationException($"O show das {Horario} está {DescreverStatus()}. Só um show Marcado pode começar.");
        }

        Status = StatusDoShow.NoPalco;
    }

    public void Encerrar()
    {
        if (Status != StatusDoShow.NoPalco)
        {
            throw new InvalidOperationException($"O show das {Horario} está {DescreverStatus()}. Só um show No palco pode ser encerrado.");
        }

        Status = StatusDoShow.Encerrado;
    }

    public string DescreverStatus()
    {
        if (Status == StatusDoShow.Marcado)
        {
            return "Marcado";
        }
        else if (Status == StatusDoShow.NoPalco)
        {
            return "No palco";
        }
        else
        {
            return "Encerrado";
        }
    }

    public string Apresentar()
    {
        return $"{Horario} - {Banda.Nome} ({Banda.Estilo}): {DescreverStatus()}";
    }
}
'''
_PROG_SHOW = '''Banda parafusos = new Banda("Os Parafusos", "rock");
Banda notaSete = new Banda("Nota Sete", "samba");

Show abertura = new Show("19h", notaSete);
Show principal = new Show("21h", parafusos);
Show despedida = new Show("23h", notaSete);

abertura.Comecar();
abertura.Encerrar();
principal.Comecar();

Console.WriteLine(abertura.Apresentar());
Console.WriteLine(principal.Apresentar());
Console.WriteLine(despedida.Apresentar());
'''


def show(projeto, comentario):
    return {'Program.cs': com_using(projeto, comentario + _PROG_SHOW, 'Bandas', 'Shows'), 'Bandas/Banda.cs': gaveta(projeto, 'Bandas', BANDA),
            'Shows/StatusDoShow.cs': gaveta(projeto, 'Shows', STATUS_SHOW), 'Shows/Show.cs': gaveta(projeto, 'Shows', SHOW, 'Bandas')}


EX_SHOW = show('Exemplo_ShowOrganizado', '// Exemplo resolvido: cada classe na sua gaveta (modelo para o desafio)\n\n')
DEMO = '// Demonstração: o festival inteiro num arquivo só\n\n' + _PROG_SHOW + '\n' + BANDA + '\n' + STATUS_SHOW + '\n' + SHOW

# ---------------------------------------------------------------- AT05 — a ordem de serviço
SOLUCAO = 'SA1_CadastroDaOficina'
_BASE5 = troca(OFICINA_3, ('// Aula 3: a máquina se protege: ninguém grava um dado sem sentido.\n',
                           '// Aula 3: a máquina se protege: ninguém grava um dado sem sentido.\n// Aula 4: o status é uma lista fechada, e a oficina ganhou as ordens de serviço.\n'))
STATUS_MAQUINA = lista('StatusDaMaquina', 'Operando', 'EmManutencao')
_DESCREVER = '''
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
_fim = _BASE5.index('class Maquina')
MAQUINA_4 = troca(_BASE5[_fim:], ('public string Status', 'public StatusDaMaquina Status'), ('        Status = "Em manutenção";', '        Status = StatusDaMaquina.EmManutencao;'))
MAQUINA_4 = MAQUINA_4.replace('        Status = "Operando";', '        Status = StatusDaMaquina.Operando;')
assert '"Operando"' not in MAQUINA_4 and MAQUINA_4.endswith('    }\n}\n')
MAQUINA_4 = MAQUINA_4[:-2] + _DESCREVER
PROG_B = troca(_BASE5[:_fim], ('   {maquinas[i].Status}");', '   {maquinas[i].DescreverStatus()}");'),
               ('maquinas[i].Status == "Em manutenção"', 'maquinas[i].Status == StatusDaMaquina.EmManutencao'))
PARTE_B = PROG_B + STATUS_MAQUINA + '\n' + MAQUINA_4
_so_prog = PROG_B.rstrip('\n') + '\n'
PARTE_C = {'Program.cs': com_using(SOLUCAO, _so_prog, 'Maquinas'), 'Maquinas/StatusDaMaquina.cs': gaveta(SOLUCAO, 'Maquinas', STATUS_MAQUINA),
           'Maquinas/Maquina.cs': gaveta(SOLUCAO, 'Maquinas', MAQUINA_4)}
STATUS_ORDEM = lista('StatusDaOrdem', 'Aberta', 'EmAndamento', 'Concluida')
ORDEM = '''class OrdemDeServico
{
    public int Numero { get; private set; }
    public Maquina Maquina { get; private set; }
    public string Servico { get; private set; }
    public StatusDaOrdem Status { get; private set; }
    public string Tecnico { get; private set; }

    public OrdemDeServico(int numero, Maquina maquina, string servico)
    {
        Numero = numero;
        Maquina = maquina;
        Servico = servico;
        Status = StatusDaOrdem.Aberta;
        Tecnico = "";   // ninguém pegou ainda
    }

    public void Iniciar(string tecnico)
    {
        if (Status != StatusDaOrdem.Aberta)
        {
            throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Aberta pode ser iniciada.");
        }

        if (tecnico == "")
        {
            throw new ArgumentException($"Falta o técnico da ordem {Numero}. Diga quem vai fazer o serviço.");
        }

        Tecnico = tecnico;
        Status = StatusDaOrdem.EmAndamento;
    }

    public void Concluir()
    {
        if (Status != StatusDaOrdem.EmAndamento)
        {
            throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Em andamento pode ser concluída.");
        }

        Status = StatusDaOrdem.Concluida;
    }

    public string DescreverStatus()
    {
        if (Status == StatusDaOrdem.Aberta)
        {
            return "Aberta";
        }
        else if (Status == StatusDaOrdem.EmAndamento)
        {
            return "Em andamento";
        }
        else
        {
            return "Concluída";
        }
    }
}
'''
PROG_ORDENS = '''OrdemDeServico ordem101 = new OrdemDeServico(101, prensa02, "Trocar o sensor de temperatura");
OrdemDeServico ordem102 = new OrdemDeServico(102, prensa05, "Trocar a correia do motor");
OrdemDeServico ordem103 = new OrdemDeServico(103, prensa08, "Lubrificar as guias");

ordem101.Iniciar("Carla Dias");
ordem101.Concluir();
ordem102.Iniciar("Davi Reis");

OrdemDeServico[] ordens = { ordem101, ordem102, ordem103 };

Console.WriteLine();
Console.WriteLine("ORDENS DE SERVIÇO");
Console.WriteLine("Ordem  Máquina     Serviço                          Status         Técnico");

for (int i = 0; i < ordens.Length; i++)
{
    Console.Write($"{ordens[i].Numero,-7}{ordens[i].Maquina.Nome,-12}{ordens[i].Servico,-33}");
    Console.WriteLine($"{ordens[i].DescreverStatus(),-15}{ordens[i].Tecnico}");
}
'''
OFICINA_4 = {'Program.cs': com_using(SOLUCAO, _so_prog + '\n' + PROG_ORDENS, 'Maquinas', 'Ordens'),
             'Maquinas/StatusDaMaquina.cs': PARTE_C['Maquinas/StatusDaMaquina.cs'], 'Maquinas/Maquina.cs': PARTE_C['Maquinas/Maquina.cs'],
             'Ordens/StatusDaOrdem.cs': gaveta(SOLUCAO, 'Ordens', STATUS_ORDEM), 'Ordens/OrdemDeServico.cs': gaveta(SOLUCAO, 'Ordens', ORDEM, 'Maquinas')}


def mude(projeto, arq, *pares):
    """O projeto de vários arquivos com uma troca num deles."""
    return {**projeto, arq: troca(projeto[arq], *pares)}


def renomeie(projeto, de, para):
    """O mesmo projeto com outro nome: muda o começo dos namespaces e dos using."""
    return {a: c.replace(de + '.', para + '.') for a, c in projeto.items()}


_INICIOU_102 = 'ordem102.Iniciar("Davi Reis");\n'


def caso(linha):
    """Uma linha de teste, escrita logo depois das ordens que já andaram."""
    return mude(OFICINA_4, 'Program.cs', (_INICIOU_102, _INICIOU_102 + linha + '\n'))


_AUTORA = lambda c: {'Program.cs': c['Program.cs'].replace('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n', 1), **{a: x for a, x in c.items() if a != 'Program.cs'}}

# ---------------------------------------------------------------- AT06 — o herói ocupado
_P6 = 'AT06_HeroiOcupado'
_PROG6 = '''// AT06 - O herói ocupado (complementar)

Personagem lia = new Personagem("Lia", 5);

Missao gato = new Missao("Resgatar o gato", lia);
Missao dragao = new Missao("Acordar o dragão", lia);

gato.Iniciar();
dragao.Iniciar();

Console.WriteLine($"{gato.Nome}: {gato.DescreverStatus()}");
Console.WriteLine($"{dragao.Nome}: {dragao.DescreverStatus()}");
'''
AT06 = {'Program.cs': com_using(_P6, _PROG6, 'Missoes', 'Personagens'), 'Personagens/Personagem.cs': gaveta(_P6, 'Personagens', PERSONAGEM),
        'Missoes/StatusDaMissao.cs': gaveta(_P6, 'Missoes', STATUS_MISSAO), 'Missoes/Missao.cs': gaveta(_P6, 'Missoes', MISSAO_B, 'Personagens')}
PERSONAGEM_6 = troca(PERSONAGEM, ('    public int Nivel { get; private set; }\n', '    public int Nivel { get; private set; }\n    public StatusDoHeroi Status { get; private set; }\n'),
                     ('        Nivel = nivel;\n    }\n', '''        Nivel = nivel;
        Status = StatusDoHeroi.Livre;
    }

    public void SairEmMissao()
    {
        if (Status != StatusDoHeroi.Livre)
        {
            throw new InvalidOperationException($"{Nome} já está numa missão. Espere terminar.");
        }

        Status = StatusDoHeroi.EmMissao;
    }

    public void Voltar()
    {
        Status = StatusDoHeroi.Livre;
    }
'''))
MISSAO_6 = troca(MISSAO_B, ('        Status = StatusDaMissao.EmAndamento;\n', '        Heroi.SairEmMissao();\n        Status = StatusDaMissao.EmAndamento;\n'),
                 ('        Status = StatusDaMissao.Concluida;\n', '        Heroi.Voltar();\n        Status = StatusDaMissao.Concluida;\n'))
AT06_RECUSA = {**AT06, 'Personagens/StatusDoHeroi.cs': gaveta(_P6, 'Personagens', lista('StatusDoHeroi', 'Livre', 'EmMissao')),
               'Personagens/Personagem.cs': gaveta(_P6, 'Personagens', PERSONAGEM_6), 'Missoes/Missao.cs': gaveta(_P6, 'Missoes', MISSAO_6, 'Personagens')}
AT06_PRONTA = mude(AT06_RECUSA, 'Program.cs', ('gato.Iniciar();\n', 'gato.Iniciar();\ngato.Concluir();\n'))

# ---------------------------------------------------------------- o que será gerado
_NOME = lambda projeto, novo: renomeie(projeto, novo.replace('_solucao', '').replace('_aula04', ''), novo)
PROGRAMAS = {
    ALUNO / 'AT01_QuemJogaNoGol': AT01,
    ALUNO / 'Exemplo_CopoDeAcai': EX_ACAI,
    ALUNO / 'Exemplo_ShowOrganizado': EX_SHOW,
    ALUNO / 'AT03_ListaFechada': AT03,
    ALUNO / 'AT04_QuadroDeMissoes': AT04,
    ALUNO / 'AT06_HeroiOcupado': AT06,
    DOC / 'Demonstracao_ShowNumArquivoSo': DEMO,
    DOC / 'PontoDePartida_Aula3' / SOLUCAO: OFICINA_3,
    GAB / 'AT03_ListaFechada_solucao': P5,
    GAB / 'AT04_QuadroDeMissoes_solucao': _NOME(AT04_PRONTA, 'AT04_QuadroDeMissoes_solucao'),
    GAB / 'AT06_HeroiOcupado_solucao': _NOME(AT06_PRONTA, 'AT06_HeroiOcupado_solucao'),
    GAB / 'SA1_CadastroDaOficina_aula04': _NOME(OFICINA_4, 'SA1_CadastroDaOficina_aula04'),
}
_C = '    Gol,\n    Defesa,\n'
_USING_4 = 'using AT04_QuadroDeMissoes.Missoes;\nusing AT04_QuadroDeMissoes.Personagens;\n'
_G = 'Maquinas/Maquina.cs'
_O = 'Ordens/OrdemDeServico.cs'
VARIANTES = {
    'Historia_a_prensa_sumiu': HISTORIA,
    # o gabarito da retomada
    'AT01_camisa_0': troca(AT01, ('"Duda", 11, "Ataque");\n', '"Duda", 11, "Ataque");\nJogador eva = new Jogador("Eva", 0, "Meio");\n')),
    'AT01_posicao_batata': troca(AT01, ('"Duda", 11, "Ataque"', '"Duda", 11, "Batata"')),
    'AT01_grava_direto': troca(AT01, ('"Duda", 11, "Ataque");\n', '"Duda", 11, "Ataque");\ncaio.Posicao = "Gol";\n')),
    # os passos da AT03
    'AT03_passo1': P1, 'AT03_passo2_erros': P2, 'AT03_passo3': P3, 'AT03_passo4_batata': P4, 'AT03_passo5_lateral': P5,
    # as partes da AT04
    'AT04_parteB_recusa': AT04_B_RECUSA, 'AT04_parteB': AT04_B, 'AT04_parteC': AT04_PRONTA,
    'AT04_primeira_gaveta': {'Program.cs': com_using('AT04_QuadroDeMissoes', troca(AT04_B, ('\n' + PERSONAGEM, '')), 'Personagens'),
                             'Personagens/Personagem.cs': AT04_PRONTA['Personagens/Personagem.cs']},
    'AT04_primeira_gaveta_sem_using': {'Program.cs': troca(AT04_B, ('\n' + PERSONAGEM, '')), 'Personagens/Personagem.cs': AT04_PRONTA['Personagens/Personagem.cs']},
    'AT04_iniciar_duas_vezes': troca(AT04_B, ('gato.Concluir();\n', 'gato.Concluir();\ngato.Iniciar();\n')),
    # as partes da AT05
    'AT05_parteB': PARTE_B, 'AT05_parteC': PARTE_C, 'AT05_parteD': OFICINA_4,
    'AT05_status_sem_descrever': troca(PARTE_B, ('   {maquinas[i].DescreverStatus()}");', '   {maquinas[i].Status}");')),
    'AT05_texto_no_status': troca(PARTE_B, ('        Status = StatusDaMaquina.EmManutencao;', '        Status = "Em manutencao";')),
    'AT05_fora_da_lista': troca(PARTE_B, ('        Status = StatusDaMaquina.EmManutencao;', '        Status = StatusDaMaquina.Batata;')),
    'AT05_caso10_grava_direto': caso('ordem103.Status = StatusDaOrdem.Concluida;'),
    'AT05_caso11_concluir_aberta': caso('ordem103.Concluir();'),
    'AT05_caso12_sem_tecnico': caso('ordem103.Iniciar("");'),
    'AT05_caso13_iniciar_concluida': caso('ordem101.Iniciar("Davi Reis");'),
    'AT05_caso14_iniciar_aberta': caso('ordem103.Iniciar("Carla Dias");'),
    'AT05_iniciar_a_que_ja_comecou': caso('ordem102.Iniciar("Carla Dias");'),
    'AT05_a_mesma_ficha': caso('prensa08.RegistrarLeitura(60);\nConsole.WriteLine(ordem103.Maquina.UltimaLeitura);'),
    'AT06_recusa': AT06_RECUSA,
    'AT06_status_antes': mude(AT06_RECUSA, 'Missoes/Missao.cs', ('            Heroi.SairEmMissao();\n            Status = StatusDaMissao.EmAndamento;\n',
                                                                    '            Status = StatusDaMissao.EmAndamento;\n            Heroi.SairEmMissao();\n')),
    'Exemplo_Acai_na_ordem_da_lista': troca(EX_ACAI, ('        Tamanho = tamanho;\n', '')),   # quem não preenche fica com o primeiro da lista
    'Exemplo_Acai_numero_da_lista': troca(EX_ACAI, ('Console.WriteLine(rita.Tamanho);', 'Console.WriteLine((int)rita.Tamanho);')),
    'Exemplo_Show_mesma_banda': mude(EX_SHOW, 'Program.cs', ('Console.WriteLine(despedida.Apresentar());\n', 'Console.WriteLine(despedida.Apresentar());\nConsole.WriteLine(abertura.Banda == despedida.Banda);\n')),
    # erros da lista
    'ERRO_sem_o_nome_da_lista': troca(P3, ('PosicaoEmCampo.Meio);', 'Meio);')),
    'ERRO_entre_aspas': troca(P3, ('PosicaoEmCampo.Meio);', '"Meio");')),
    'ERRO_minuscula': troca(P3, ('PosicaoEmCampo.Meio);', 'PosicaoEmCampo.meio);')),
    'ERRO_ponto_e_virgula_na_lista': troca(P3, (_C, '    Gol;\n    Defesa;\n')),
    'ERRO_sem_virgula': troca(P3, (_C, '    Gol\n    Defesa,\n')),
    'ERRO_aspas_na_lista': troca(P3, (_C, '    "Gol",\n    Defesa,\n')),
    'ERRO_espaco_no_nome': troca(AT04_B, ('    EmAndamento,\n', '    Em andamento,\n')),
    'ERRO_lista_com_ponto_e_virgula_no_fim': troca(P3, ('    Ataque\n}\n', '    Ataque\n};\n')),
    'ERRO_virgula_no_ultimo': troca(P3, ('    Ataque\n}\n', '    Ataque,\n}\n')),
    'ERRO_lista_no_comeco': troca(P3, ('\n' + POSICAO, ''), ('// AT03 - A lista fechada (prática guiada)\n\n', '// AT03 - A lista fechada (prática guiada)\n\n' + POSICAO + '\n')),
    'ERRO_compara_com_texto': troca(P3, ('time[i].Posicao == PosicaoEmCampo.Gol', 'time[i].Posicao == "Gol"')),
    'ERRO_so_a_propriedade': troca(P1, (JOGADOR, POSICAO + '\n' + troca(JOGADOR, ('public string Posicao', 'public PosicaoEmCampo Posicao')))),
    # erros da recusa fora de hora
    'ERRO_igual_no_lugar_do_diferente': troca(AT04_B, ('Status != StatusDaMissao.EmAndamento', 'Status == StatusDaMissao.EmAndamento')),
    'ERRO_um_igual_so': troca(AT04_B, ('if (Status == StatusDaMissao.Disponivel)', 'if (Status = StatusDaMissao.Disponivel)')),
    'ERRO_guardou_antes': troca(AT04_B, (_RECUSA_M + '        Status = StatusDaMissao.Concluida;\n', '        Status = StatusDaMissao.Concluida;\n\n' + _RECUSA_M.rstrip('\n') + '\n')),
    'ERRO_nome_no_lugar_da_ficha': troca(AT04_B, ('new Missao("Abrir o portão", theo)', 'new Missao("Abrir o portão", "Theo")')),
    'ERRO_mostrou_a_ficha': troca(AT04_B, ('{quadro[i].Heroi.Nome,-7}', '{quadro[i].Heroi,-12}')),
    # erros das gavetas
    'ERRO_falta_o_using': mude(AT04_PRONTA, 'Program.cs', (_USING_4, 'using AT04_QuadroDeMissoes.Missoes;\n')),
    'ERRO_falta_o_using_na_classe': mude(AT04_PRONTA, 'Missoes/Missao.cs', ('using AT04_QuadroDeMissoes.Personagens;\n\n', '')),
    'ERRO_using_no_meio': mude(AT04_PRONTA, 'Program.cs', (_USING_4 + '\n', ''), ('Missao gato', _USING_4 + 'Missao gato')),
    'ERRO_using_com_nome_errado': mude(AT04_PRONTA, 'Program.cs', ('QuadroDeMissoes.Missoes;', 'QuadroDeMissoes.Missao;')),
    'ERRO_classe_copiada': mude(AT04_PRONTA, 'Program.cs', ('{quadro[i].DescreverStatus()}");\n}\n', '{quadro[i].DescreverStatus()}");\n}\n\n' + PERSONAGEM)),
    'ERRO_classe_dentro_da_classe': {**AT04_PRONTA, 'Personagens/Personagem.cs': gaveta('AT04_QuadroDeMissoes', 'Personagens',
                                                                                      'class Personagem\n{\n' + '\n'.join(('    ' + l) if l else l for l in PERSONAGEM.rstrip('\n').split('\n')) + '\n}\n')},
    'ERRO_sem_public_na_maquina': mude(OFICINA_4, _G, ('public class Maquina', 'class Maquina')),
    'ERRO_sem_public_na_lista': mude(OFICINA_4, 'Ordens/StatusDaOrdem.cs', ('public enum', 'enum')),
    'ERRO_class_no_lugar_de_enum': mude(OFICINA_4, 'Ordens/StatusDaOrdem.cs', ('public enum', 'public class')),
    'ERRO_nome_da_maquina_na_ordem': mude(OFICINA_4, 'Program.cs', ('(103, prensa08,', '(103, "PRENSA-08",')),
    'ERRO_tecnico_sem_valor': mude(OFICINA_4, _O, ('            Tecnico = "";   // ninguém pegou ainda\n', '')),
    'ERRO_ordem_sem_conferir_a_hora': mude(caso('ordem103.Concluir();'), _O, ('            if (Status != StatusDaOrdem.EmAndamento)\n            {\n                throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Em andamento pode ser concluída.");\n            }\n\n', '')),
}
_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # o programa das perguntas finais do Material Teórico, lido do próprio texto
    _E = _MT.read_text(encoding='utf-8').split('\n## 18.')[1].split('```csharp\n')[1].split('```')[0]
    VARIANTES['MT18_verificacao'] = _E
    _F = 'Console.WriteLine(sala.Apresentar());\n'
    for _n, _l in (('abrir', 'sala.Abrir();'), ('trancar_de_novo', 'sala.Trancar();'), ('direto', 'sala.Status = StatusDaPorta.Aberta;'), ('fechar_a_trancada', 'sala.Fechar();')):
        VARIANTES[f'MT18_{_n}'] = troca(_E, (_F, _F + _l + '\n' + _F))
    VARIANTES['MT18_sem_fechar'] = troca(_E, ('sala.Fechar();\n', ''))
    _D = ('    public void Destrancar()\n    {\n        if (Status != StatusDaPorta.Trancada)\n        {\n'
          '            throw new InvalidOperationException($"{Lugar} está {Status}. Só dá para destrancar uma porta Trancada.");\n        }\n\n        Status = StatusDaPorta.Fechada;\n    }\n\n')
    VARIANTES['MT18_destrancar'] = troca(_E, ('    public string Apresentar()', _D + '    public string Apresentar()'), (_F, _F + 'sala.Destrancar();\nsala.Abrir();\n' + _F))
MSG_1 = 'Maquina: o status agora é uma lista fechada'
MSG_2 = 'Maquina e StatusDaMaquina em arquivos próprios, na pasta Maquinas'
MSG_3 = 'OrdemDeServico com status em lista fechada e técnico obrigatório'


def roteiro_git():
    """O repositório da SA1: os commits das Aulas 1 a 3, já enviados, e os três de hoje."""
    proj = BUILD / 'BE' / SOLUCAO
    base.escrever(proj, OFICINA_ANTIGA)
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj, como a primeira execução
    r = c9.RoteiroFixo('AT05', proj)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    remoto = BUILD / 'BE' / 'remoto' / 'cadastro-da-oficina.git'
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    for codigo, msg in ((None, MSG_A1), (OFICINA, MSG_A2), (PARTE_B2, MSG_B1), (OFICINA_2, MSG_B2), (PARTE_B3, MSG_C1), (OFICINA_3, MSG_C2),
                        (PARTE_B, MSG_1), (PARTE_C, MSG_2), (OFICINA_4, MSG_3)):
        if codigo:
            for arq, texto in _AUTORA(codigo if isinstance(codigo, dict) else {'Program.cs': codigo}).items():
                (proj / arq).parent.mkdir(exist_ok=True)
                (proj / arq).write_text(texto, encoding='utf-8-sig')
        r.git('status')
        r.git('add', '.')
        r.git('commit', '-m', msg)
        if msg == MSG_C2:    # o envio da Aula 3: aqui o destino é um repositório vazio neste computador
            r.git('branch', '-M', 'main')
            r.git('remote', 'add', 'origin', '../remoto/cadastro-da-oficina.git')
            r.git('push', '-u', 'origin', 'main')
    r.git('log', '--oneline')
    r.git('status')
    r.git('push')
    r.git('status')
    return r.passos


if __name__ == '__main__':
    base.gerar(AULA, PROGRAMAS)
    (ALUNO / 'AT05_BlocoDasOrdens.txt').write_text(PROG_ORDENS, encoding='utf-8-sig')    # para o aluno copiar e colar
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        base.testar(BUILD, {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}, roteiro_git, sys.argv[2:])
