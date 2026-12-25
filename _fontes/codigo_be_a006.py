# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 6 de Programação Back-End (entrega da SA1) e testa tudo.

Sequência: o controle sem fio, em quatro cartas com a mesma tela e quatro níveis de código limpo (AT01); o mesmo tema organizado e com um
caso que falha, para o docente mostrar a conferência (E3); a oficina com a máquina e a ordem da prova, turnos X e Y (AT05); a música
pulada, um pedido de mudança que passa pelo código e pelo diagrama (AT06); a loja de jogos, da recuperação paralela.

Uso: python codigo_be_a006.py                    gera os arquivos
     python codigo_be_a006.py testar NOME...     refaz só os programas indicados
     python codigo_be_a006.py testar             compila e executa tudo em build/be_a006, refaz o roteiro do Git e testa o conferidor
"""
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import codigo_a009 as c9
import codigo_be_a005 as c5
import codigo_be_base as base
from codigo_a008 import troca
from codigo_be_a001 import MSG_1 as MSG_A1, MSG_2 as MSG_A2, OFICINA, OFICINA_ANTIGA, UC
from codigo_be_a002 import MSG_1 as MSG_B1, MSG_2 as MSG_B2, OFICINA_2, PARTE_B as PARTE_B2
from codigo_be_a003 import MSG_1 as MSG_C1, MSG_2 as MSG_C2, OFICINA_3, PARTE_B as PARTE_B3
from codigo_be_a004 import (MSG_1 as MSG_D1, MSG_2 as MSG_D2, MSG_3 as MSG_D3, OFICINA_4, PARTE_B as PARTE_B4, PARTE_C as PARTE_C4, SOLUCAO, _AUTORA,
                            com_using, gaveta, lista, mude, renomeie)

AULA = UC / 'Aula_006'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
AVAL = AULA / 'Avaliacao'
BUILD = c5.BUILD.parent / 'be_a006'

# ---------------------------------------------------------------- AT01 — quatro cartas, a mesma tela
_JOGADOR = '''
class Jogador
{
    public string Nome { get; private set; }
    public Controle Controle { get; private set; }

    public Jogador(string nome, Controle controle)
    {
        Nome = nome;
        Controle = controle;
    }
}
'''
CARTA_B = '''Controle azul = new Controle(100);
Jogador lia = new Jogador("Lia", azul);

lia.Controle.Jogar();
lia.Controle.Jogar();
Console.WriteLine($"{lia.Nome}: bateria em {lia.Controle.Bateria}%");

class Controle
{
    const int GastoPorPartida = 15;   // em %

    public int Bateria { get; private set; }   // em %

    public Controle(int bateria)
    {
        Bateria = bateria;
    }

    public void Jogar()
    {
        if (Bateria < GastoPorPartida)
        {
            throw new InvalidOperationException($"Só {Bateria}% de bateria.");
        }

        Bateria = Bateria - GastoPorPartida;
    }
}
''' + _JOGADOR
CARTA_D = troca(CARTA_B, ('Controle azul = ', 'Controle c1 = '), ('"Lia", azul', '"Lia", c1'), ('    const int GastoPorPartida = 15;   // em %\n\n', ''),
                ('Bateria < GastoPorPartida', 'Bateria < 15'), ('Bateria - GastoPorPartida', 'Bateria - 15'))
CARTA_A = '''Jogador lia = new Jogador("Lia", 100);

lia.Jogar();
lia.Jogar();
Console.WriteLine($"{lia.Nome}: bateria em {lia.Bateria}%");

class Jogador
{
    const int GastoPorPartida = 15;   // em %

    public string Nome { get; private set; }
    public int Bateria { get; private set; }   // em %

    public Jogador(string nome, int bateria)
    {
        Nome = nome;
        Bateria = bateria;
    }

    public void Jogar()
    {
        if (Bateria < GastoPorPartida)
        {
            throw new InvalidOperationException($"Só {Bateria}% de bateria.");
        }

        Bateria = Bateria - GastoPorPartida;
    }
}
'''
CARTA_C = '''Coisa a = new Coisa();
a.N = "Lia";
a.B = 100;
a.Fazer();

class Coisa
{
    public string N { get; set; }
    public int B { get; set; }

    public void Fazer()
    {
        if (B < 15)
        {
            throw new InvalidOperationException("Erro");
        }

        B = B - 15;

        if (B < 15)
        {
            throw new InvalidOperationException("Erro");
        }

        B = B - 15;
        Console.WriteLine($"{N}: bateria em {B}%");
    }
}
'''
CARTAS = {'A': (CARTA_A, 2), 'B': (CARTA_B, 4), 'C': (CARTA_C, 1), 'D': (CARTA_D, 3)}

# ---------------------------------------------------------------- E3 — o controle organizado e a demonstração do docente
CONTROLE = '''class Controle
{
    const int BateriaCheia = 100;     // em %
    const int GastoPorPartida = 15;   // em %

    public int Bateria { get; private set; }   // em %

    public Controle(int bateria)
    {
        if (bateria < 0 || bateria > BateriaCheia)
        {
            throw new ArgumentException($"Bateria inválida: {bateria}%. Use de 0 a {BateriaCheia}.");
        }

        Bateria = bateria;
    }

    public void Jogar()
    {
        if (Bateria < GastoPorPartida)
        {
            throw new InvalidOperationException($"Só {Bateria}% de bateria. Uma partida gasta {GastoPorPartida}%.");
        }

        Bateria = Bateria - GastoPorPartida;
    }

    public void Carregar()
    {
        Bateria = BateriaCheia;
    }
}
'''
_PROG_CONTROLE = '''
Controle azul = new Controle(100);
Controle preto = new Controle(20);

Jogador lia = new Jogador("Lia", azul);
Jogador caio = new Jogador("Caio", preto);

lia.Controle.Jogar();
lia.Controle.Jogar();
caio.Controle.Jogar();

Jogador[] jogadores = { lia, caio };

for (int i = 0; i < jogadores.Length; i++)
{
    Console.WriteLine($"{jogadores[i].Nome}: controle com {jogadores[i].Controle.Bateria}% de bateria");
}
'''
_P3, _DEMO = 'Exemplo_ControleSemFio', 'Demonstracao_Controle'


def controle(projeto, comentario):
    return {'Program.cs': com_using(projeto, comentario + _PROG_CONTROLE, 'Controles', 'Jogadores'),
            'Controles/Controle.cs': gaveta(projeto, 'Controles', CONTROLE),
            'Jogadores/Jogador.cs': gaveta(projeto, 'Jogadores', _JOGADOR.lstrip('\n'), 'Controles')}


EXEMPLO = controle(_P3, '// Exemplo: o controle sem fio, com uma classe para cada assunto\n')
_GUARDA = CONTROLE[CONTROLE.index('        if (bateria < 0'):CONTROLE.index('        Bateria = bateria;')]
_dentro = lambda t: ''.join(('    ' + l) if l.strip() else l for l in t.splitlines(True))
DEMO = mude(controle(_DEMO, '// Demonstração da conferência: um caso falha, e o diagrama está atrasado\n'), 'Controles/Controle.cs', (_dentro(_GUARDA), ''))


def caso_controle(linha, projeto=EXEMPLO):
    return mude(projeto, 'Program.cs', ('caio.Controle.Jogar();\n', 'caio.Controle.Jogar();\n' + linha + '\n'))


NINA = mude(EXEMPLO, 'Program.cs', ('Jogador caio = new Jogador("Caio", preto);\n', 'Jogador caio = new Jogador("Caio", preto);\nJogador nina = new Jogador("Nina", verde);\n'),
            ('Controle preto = new Controle(20);\n', 'Controle preto = new Controle(20);\nControle verde = new Controle(60);\n'),
            ('caio.Controle.Jogar();\n', 'caio.Controle.Jogar();\nnina.Controle.Jogar();\n'), ('{ lia, caio }', '{ lia, caio, nina }'))
CASOS_CONTROLE = {'C1': 'azul.Bateria = 100;', 'C2': 'Controle teste = new Controle(120);', 'C3': 'azul.Carregar();', 'C4': 'caio.Controle.Jogar();'}

# ---------------------------------------------------------------- AT05 — a prova: a máquina e a ordem novas, turnos X e Y
_CAB = '// Aula 4: o status é uma lista fechada, e a oficina ganhou as ordens de serviço.\n'
_CAB6 = _CAB + '// Aula 6: versão entregue da SA1.\n'
_VOLTOU, _VET_M, _VET_O = 'prensa05.VoltarAOperar();\n', 'Maquina[] maquinas = { prensa02, prensa05, prensa08 };', 'OrdemDeServico[] ordens = { ordem101, ordem102, ordem103 };'
_ORDEM103 = 'OrdemDeServico ordem103 = new OrdemDeServico(103, prensa08, "Lubrificar as guias");\n'
_DAVI = 'ordem102.Iniciar("Davi Reis");\n'
TURNOS = {
    'X': {'nova': 'prensa11', 'placa': ('PRENSA-11', 85, 2021), 'leitura': 85, 'servico': 'Instalar a grade de proteção',
          'maquinas': 'prensa02.EnviarParaManutencao();\n', 'ordens': 'ordem104.Iniciar("Carla Dias");\nordem102.Concluir();\n',
          'casos': ('Maquina teste = new Maquina("PRENSA-15", 151, 2022);', 'prensa11.RegistrarLeitura(150);', 'prensa11.RegistrarLeitura(-5);',
                    'ordem103.Concluir();', 'ordem104.Iniciar("Davi Reis");', 'prensa11.LimiteDeTemperatura = 200;')},
    'Y': {'nova': 'prensa12', 'placa': ('PRENSA-12', 75, 2023), 'leitura': 75, 'servico': 'Trocar a mangueira de óleo',
          'maquinas': 'prensa05.EnviarParaManutencao();\n', 'ordens': 'ordem104.Iniciar("Davi Reis");\nordem103.Iniciar("Carla Dias");\n',
          'casos': ('Maquina teste = new Maquina("PRENSA-15", 0, 2022);', 'prensa12.RegistrarLeitura(0);', 'prensa12.RegistrarLeitura(151);',
                    'ordem101.Concluir();', 'ordem104.Iniciar("Carla Dias");', 'ordem104.Tecnico = "Carla Dias";')},
}


def turno(t, projeto=OFICINA_4):
    """O programa do aluno depois da Parte A da prova. As classes não mudam: só o Program.cs."""
    d = TURNOS[t]
    nome, limite, ano = d['placa']
    v = d['nova']
    return mude(projeto, 'Program.cs', (_CAB, _CAB6),
                ('Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);\n', f'Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);\nMaquina {v} = new Maquina("{nome}", {limite}, {ano});\n'),
                (_VOLTOU, _VOLTOU + f'\n// o turno da prova\n{v}.RegistrarLeitura({d["leitura"]});\n{d["maquinas"]}'),
                (_VET_M, _VET_M.replace(' }', f', {v} }}')),
                (_ORDEM103, _ORDEM103 + f'OrdemDeServico ordem104 = new OrdemDeServico(104, {v}, "{d["servico"]}");\n'),
                (_DAVI, _DAVI + d['ordens']), (_VET_O, _VET_O.replace(' }', ', ordem104 }')))


PROVA = {t: turno(t) for t in TURNOS}


def caso_da_prova(t, i, erro=lambda p: p):
    """O caso P(i+1): a linha entra antes do vetor das máquinas ou do vetor das ordens, como o cartão diz."""
    linha = TURNOS[t]['casos'][i]
    antes = 'OrdemDeServico[] ordens' if 'ordem1' in linha else 'Maquina[] maquinas'
    return mude(erro(PROVA[t]), 'Program.cs', (antes, linha + '\n' + antes))


# AT03: os 14 casos da SA1, no projeto como chega da Aula 5
CASOS_SA1 = ['prensa02.LimiteDeTemperatura = -300;', 'prensa02.Status = "Batata";', 'Maquina teste = new Maquina("PRENSA-02", -300, 2015);', 'Maquina teste = new Maquina("PRENSA-08", 2012, 70);',
             'prensa02.RegistrarLeitura(900);', 'prensa02.RegistrarLeitura(-1);', 'prensa02.RegistrarLeitura(0);', 'prensa02.RegistrarLeitura(150);', 'prensa02.RegistrarLeitura(151);',
             'ordem103.Status = StatusDaOrdem.Concluida;', 'ordem103.Concluir();', 'ordem103.Iniciar("");', 'ordem101.Iniciar("Davi Reis");', 'ordem103.Iniciar("Carla Dias");']


def caso_da_sa1(i):
    antes = 'OrdemDeServico[] ordens' if i >= 9 else 'Maquina[] maquinas'
    return mude(OFICINA_4, 'Program.cs', (antes, CASOS_SA1[i] + '\n' + antes))


# o que cada erro típico faz no turno e no conferidor
_M, _O = 'Maquinas/Maquina.cs', 'Ordens/OrdemDeServico.cs'


def sem_recusa(projeto, arq, comeco):
    """Tira um if de recusa inteiro, do 'if' até a chave que fecha e a linha vazia."""
    t = projeto[arq]
    i = t.index('            if (' + comeco)
    j = t.index('            }\n', i) + len('            }\n')
    return {**projeto, arq: t[:i] + t[j:].lstrip('\n')}


ERROS = {
    'E01_limite_conta_como_acima': lambda p: mude(p, _M, ('UltimaLeitura > LimiteDeTemperatura', 'UltimaLeitura >= LimiteDeTemperatura')),
    'E02_limite_sem_recusa': lambda p: sem_recusa(p, _M, 'limite < 1'),
    'E03_leitura_sem_recusa': lambda p: sem_recusa(p, _M, 'temperatura < 0'),
    'E04_leitura_recusa_o_150': lambda p: mude(p, _M, ('temperatura > TemperaturaMaxima', 'temperatura >= TemperaturaMaxima')),
    'E05_limite_com_set_aberto': lambda p: mude(p, _M, ('public int LimiteDeTemperatura { get; private set; }', 'public int LimiteDeTemperatura { get; set; }')),
    'E06_ordem_sem_tecnico': lambda p: sem_recusa(p, _O, 'tecnico == ""'),
    'E07_conclui_sem_iniciar': lambda p: sem_recusa(p, _O, 'Status != StatusDaOrdem.EmAndamento'),
    'E08_inicia_duas_vezes': lambda p: sem_recusa(p, _O, 'Status != StatusDaOrdem.Aberta'),
    'E09_status_da_ordem_aberto': lambda p: mude(p, _O, ('public StatusDaOrdem Status { get; private set; }', 'public StatusDaOrdem Status { get; set; }')),
}
# o teste da prova que percebe cada erro
PERCEBE = {'E02_limite_sem_recusa': 1, 'E03_leitura_sem_recusa': 3, 'E04_leitura_recusa_o_150': 2, 'E05_limite_com_set_aberto': 6, 'E07_conclui_sem_iniciar': 4, 'E08_inicia_duas_vezes': 5}
_TIRA_ORDENS = lambda prog: prog.replace(f'using {SOLUCAO}.Ordens;\n', '').split('OrdemDeServico ordem101')[0].rstrip() + '\n'
SO_MAQUINA = {'Program.cs': _TIRA_ORDENS(OFICINA_4['Program.cs']), **{a: t for a, t in OFICINA_4.items() if a.startswith('Maquinas')}}

# ---------------------------------------------------------------- AT06 — a música pulada
_P6 = 'AT06_Playlist'
STATUS_MUSICA = lista('StatusDaMusica', 'NaFila', 'Tocando', 'Tocada')
ARTISTA = '''class Artista
{
    public string Nome { get; private set; }

    public Artista(string nome)
    {
        Nome = nome;
    }
}
'''
MUSICA = '''class Musica
{
    public string Titulo { get; private set; }
    public Artista Artista { get; private set; }
    public StatusDaMusica Status { get; private set; }

    public Musica(string titulo, Artista artista)
    {
        Titulo = titulo;
        Artista = artista;
        Status = StatusDaMusica.NaFila;
    }

    public void Tocar()
    {
        if (Status != StatusDaMusica.NaFila)
        {
            throw new InvalidOperationException($"A música {Titulo} está {Status}. Só dá para tocar uma música NaFila.");
        }

        Status = StatusDaMusica.Tocando;
    }

    public void Terminar()
    {
        if (Status != StatusDaMusica.Tocando)
        {
            throw new InvalidOperationException($"A música {Titulo} está {Status}. Só dá para terminar uma música Tocando.");
        }

        Status = StatusDaMusica.Tocada;
    }

    public string Apresentar()
    {
        return $"{Titulo} ({Artista.Nome}): {Status}";
    }
}
'''
_PROG6 = '''// AT06 - A playlist do treino: falta poder pular uma música

Artista mare = new Artista("Banda Maré Alta");
Artista nina = new Artista("Nina Prado");

Musica aquecimento = new Musica("Primeira Volta", mare);
Musica corrida = new Musica("Quilômetro Cinco", nina);
Musica final = new Musica("Última Subida", mare);

aquecimento.Tocar();
aquecimento.Terminar();
final.Tocar();

Musica[] playlist = { aquecimento, corrida, final };

for (int i = 0; i < playlist.Length; i++)
{
    Console.WriteLine(playlist[i].Apresentar());
}
'''
AT06_INICIO = {'Program.cs': com_using(_P6, _PROG6, 'Artistas', 'Musicas'), 'Artistas/Artista.cs': gaveta(_P6, 'Artistas', ARTISTA),
               'Musicas/StatusDaMusica.cs': gaveta(_P6, 'Musicas', STATUS_MUSICA), 'Musicas/Musica.cs': gaveta(_P6, 'Musicas', MUSICA, 'Artistas')}
_PULAR = '''
    public void Pular()
    {
        if (Status != StatusDaMusica.NaFila)
        {
            throw new InvalidOperationException($"A música {Titulo} está {Status}. Só dá para pular uma música NaFila.");
        }

        Status = StatusDaMusica.Pulada;
    }
'''
AT06 = {**AT06_INICIO, 'Program.cs': troca(AT06_INICIO['Program.cs'], ('falta poder pular', 'agora dá para pular'), ('final.Tocar();\n', 'final.Tocar();\ncorrida.Pular();\n')),
        'Musicas/StatusDaMusica.cs': gaveta(_P6, 'Musicas', lista('StatusDaMusica', 'NaFila', 'Tocando', 'Tocada', 'Pulada')),
        'Musicas/Musica.cs': gaveta(_P6, 'Musicas', troca(MUSICA, ('\n    public string Apresentar()', _PULAR + '\n    public string Apresentar()')), 'Artistas')}

# ---------------------------------------------------------------- recuperação paralela — a loja de jogos
_TABELAS = '''
Console.WriteLine("LOJA DE JOGOS");
Console.WriteLine("Jogo               Preço   Caixas");

for (int i = 0; i < jogos.Length; i++)
{
    Console.WriteLine($"{jogos[i].Titulo,-16}R$ {jogos[i].Preco,4}{jogos[i].Caixas,9}");
}

Console.WriteLine();
Console.WriteLine("PEDIDOS");
Console.WriteLine("Pedido  Cliente  Jogo            Status");

for (int i = 0; i < pedidos.Length; i++)
{
    Console.WriteLine($"{pedidos[i].Numero,-8}{pedidos[i].Cliente,-9}{pedidos[i].Jogo.Titulo,-16}{pedidos[i].Status}");
}
'''
LOJA_VETORES = '''// Recuperação da SA1 - A loja de jogos em vetores paralelos (ponto de partida da Parte 1)

string[] titulos = { "Corrida na Lua", "Vila dos Robôs", "Copa do Quintal" };
int[] precos = { 120, 90, 150 };          // em reais
int[] caixas = { 3, 0, 2 };               // quantas caixas há na loja

int[] numeros = { 1, 2 };
string[] clientes = { "Rita", "Ivo" };
int[] jogoDoPedido = { 0, 2 };            // a posição do jogo nos vetores de cima
string[] statusDoPedido = { "Entregue", "Aberto" };

Console.WriteLine("LOJA DE JOGOS");
Console.WriteLine("Jogo               Preço   Caixas");

for (int i = 0; i < titulos.Length; i++)
{
    Console.WriteLine($"{titulos[i],-16}R$ {precos[i],4}{caixas[i],9}");
}

Console.WriteLine();
Console.WriteLine("PEDIDOS");
Console.WriteLine("Pedido  Cliente  Jogo            Status");

for (int i = 0; i < numeros.Length; i++)
{
    Console.WriteLine($"{numeros[i],-8}{clientes[i],-9}{titulos[jogoDoPedido[i]],-16}{statusDoPedido[i]}");
}
'''
_PROG_LOJA = '''Jogo corrida = new Jogo("Corrida na Lua", 120, 4);
Jogo vila = new Jogo("Vila dos Robôs", 90, 0);
Jogo copa = new Jogo("Copa do Quintal", 150, 2);

Pedido pedido1 = new Pedido(1, "Rita", corrida);
Pedido pedido2 = new Pedido(2, "Ivo", copa);

corrida.Vender();
pedido1.Entregar();

Jogo[] jogos = { corrida, vila, copa };
Pedido[] pedidos = { pedido1, pedido2 };
''' + _TABELAS
LOJA_1 = '// Recuperação da SA1 - Parte 1: a loja de jogos com objetos\n\n' + _PROG_LOJA + '''
class Jogo
{
    public string Titulo { get; set; }
    public int Preco { get; set; }     // em reais
    public int Caixas { get; set; }

    public Jogo(string titulo, int preco, int caixas)
    {
        Titulo = titulo;
        Preco = preco;
        Caixas = caixas;
    }

    public void Vender()
    {
        Caixas = Caixas - 1;
    }
}

class Pedido
{
    public int Numero { get; set; }
    public string Cliente { get; set; }
    public Jogo Jogo { get; set; }
    public string Status { get; set; }

    public Pedido(int numero, string cliente, Jogo jogo)
    {
        Numero = numero;
        Cliente = cliente;
        Jogo = jogo;
        Status = "Aberto";
    }

    public void Entregar()
    {
        Status = "Entregue";
    }

    public void Cancelar()
    {
        Status = "Cancelado";
    }
}
'''
LOJA_2 = '// Recuperação da SA1 - Parte 2: a loja de jogos protegida\n\n' + _PROG_LOJA + '''
class Jogo
{
    const int PrecoMaximo = 500;   // em reais

    public string Titulo { get; private set; }
    public int Preco { get; private set; }     // em reais
    public int Caixas { get; private set; }

    public Jogo(string titulo, int preco, int caixas)
    {
        if (preco < 1 || preco > PrecoMaximo)
        {
            throw new ArgumentException($"Preço inválido em {titulo}: R$ {preco}. Use de 1 a {PrecoMaximo}.");
        }

        Titulo = titulo;
        Preco = preco;
        Caixas = caixas;
    }

    public void Vender()
    {
        if (Caixas == 0)
        {
            throw new InvalidOperationException($"Não há caixa de {Titulo} para vender.");
        }

        Caixas = Caixas - 1;
    }
}

''' + lista('StatusDoPedido', 'Aberto', 'Entregue', 'Cancelado') + '''
class Pedido
{
    public int Numero { get; private set; }
    public string Cliente { get; private set; }
    public Jogo Jogo { get; private set; }
    public StatusDoPedido Status { get; private set; }

    public Pedido(int numero, string cliente, Jogo jogo)
    {
        Numero = numero;
        Cliente = cliente;
        Jogo = jogo;
        Status = StatusDoPedido.Aberto;
    }

    public void Entregar()
    {
        if (Status != StatusDoPedido.Aberto)
        {
            throw new InvalidOperationException($"O pedido {Numero} está {Status}. Só dá para entregar um pedido Aberto.");
        }

        Status = StatusDoPedido.Entregue;
    }

    public void Cancelar()
    {
        if (Status != StatusDoPedido.Aberto)
        {
            throw new InvalidOperationException($"O pedido {Numero} está {Status}. Só dá para cancelar um pedido Aberto.");
        }

        Status = StatusDoPedido.Cancelado;
    }
}
'''
LOJA_SUJA = '''// Recuperação da SA1 - Parte 4: este programa funciona, mas só quem escreveu entende

C a = new C("Corrida na Lua", 120, 4, 1, "Rita");
C b = new C("Vila dos Robôs", 90, 0, 0, "");
C d = new C("Copa do Quintal", 150, 2, 2, "Ivo");
a.F();

C[] x = { a, b, d };

Console.WriteLine("LOJA DE JOGOS");
Console.WriteLine("Jogo               Preço   Caixas");
for (int i = 0; i < x.Length; i++)
{
    Console.WriteLine($"{x[i].T,-16}R$ {x[i].P,4}{x[i].Q,9}");
}

Console.WriteLine();
Console.WriteLine("PEDIDOS");
Console.WriteLine("Pedido  Cliente  Jogo            Status");
for (int i = 0; i < x.Length; i++)
{
    if (x[i].N > 0)
    {
        Console.WriteLine($"{x[i].N,-8}{x[i].L,-9}{x[i].T,-16}{x[i].S}");
    }
}

class C
{
    public string T { get; private set; }
    public int P { get; private set; }
    public int Q { get; private set; }
    public int N { get; private set; }
    public string L { get; private set; }
    public string S { get; private set; }

    public C(string t, int p, int q, int n, string l)
    {
        if (p < 1 || p > 500)
        {
            throw new ArgumentException("Erro");
        }

        T = t;
        P = p;
        Q = q;
        N = n;
        L = l;
        S = "Aberto";
    }

    public void F()
    {
        if (Q == 0 || S != "Aberto")
        {
            throw new InvalidOperationException("Erro");
        }

        Q = Q - 1;
        S = "Entregue";
    }
}
'''
CASOS_LOJA = {'R1': 'corrida.Preco = 1;', 'R2': 'Jogo teste = new Jogo("Jogo de teste", 0, 1);', 'R3': 'Jogo teste = new Jogo("Jogo de teste", 500, 1);',
              'R4': 'Jogo teste = new Jogo("Jogo de teste", 501, 1);', 'R5': 'vila.Vender();', 'R6': 'pedido1.Entregar();', 'R7': 'pedido1.Cancelar();', 'R8': 'pedido2.Cancelar();'}


def caso_loja(linha, loja=LOJA_2):
    return troca(loja, ('pedido1.Entregar();\n\n', 'pedido1.Entregar();\n' + linha + '\n\n'))


# ---------------------------------------------------------------- o que será gerado
REC = AVAL / 'Recuperacao_SA1'
PROGRAMAS = {
    ALUNO / _P3: EXEMPLO,
    ALUNO / _P6: AT06_INICIO,
    DOC / 'Demonstracao' / _DEMO: DEMO,
    DOC / 'PontoDePartida_Aula5' / SOLUCAO: OFICINA_4,
    GAB / 'Turno_X' / SOLUCAO: PROVA['X'],
    GAB / 'Turno_Y' / SOLUCAO: PROVA['Y'],
    GAB / 'AT06_Playlist_solucao': renomeie(AT06, _P6, _P6 + '_solucao'),
    REC / 'Loja_Vetores': LOJA_VETORES,
    REC / 'Loja_PartidaDaParte2': LOJA_1.replace('Parte 1: a loja de jogos com objetos', 'a loja de jogos sem proteção (ponto de partida da Parte 2)'),
    REC / 'Loja_ParaDesenhar': LOJA_2.replace('Parte 2: a loja de jogos protegida', 'a loja de jogos (o código para desenhar na Parte 3)'),
    REC / 'Loja_CodigoSujo': LOJA_SUJA,
    GAB / 'Recuperacao' / 'Loja_Parte1_solucao': LOJA_1,
    GAB / 'Recuperacao' / 'Loja_Parte2_solucao': LOJA_2,
}
VARIANTES = {
    **{f'AT01_Carta_{n}': c for n, (c, _) in CARTAS.items()},
    'AT01_A_dois_no_mesmo_controle': troca(CARTA_A, ('lia.Jogar();\nlia.Jogar();\n', 'Jogador caio = new Jogador("Caio", 100);\nlia.Jogar();\ncaio.Jogar();\nConsole.WriteLine($"{caio.Nome}: bateria em {caio.Bateria}%");\n')),
    'AT01_B_dois_no_mesmo_controle': troca(CARTA_B, ('lia.Controle.Jogar();\nlia.Controle.Jogar();\n', 'Jogador caio = new Jogador("Caio", azul);\nlia.Controle.Jogar();\ncaio.Controle.Jogar();\nConsole.WriteLine($"{caio.Nome}: bateria em {caio.Controle.Bateria}%");\n')),
    **{f'Controle_{n}': caso_controle(l) for n, l in CASOS_CONTROLE.items()},
    'Controle_com_a_Nina': NINA,
    **{f'Demo_{n}': caso_controle(l, DEMO) for n, l in CASOS_CONTROLE.items() if n == 'C2'},
    **{f'Prova_{t}_P{i + 1}': caso_da_prova(t, i) for t in TURNOS for i in range(6)},
    **{f'Prova_{t}_{n[:3]}': f(PROVA[t]) for n, f in ERROS.items() for t in TURNOS if n.startswith('E01')},
    **{f'SA1_caso_{i + 1:02}': caso_da_sa1(i) for i in range(14)},
    **{f'Prova_{t}_P{k}_{n[:3]}': caso_da_prova(t, k - 1, ERROS[n]) for n, k in PERCEBE.items() for t in TURNOS},
    'Prova_X_esqueceu_o_vetor': mude(PROVA['X'], 'Program.cs', (', prensa11 }', ' }')),
    'Prova_X_ordem_antes_da_maquina': mude(OFICINA_4, 'Program.cs', ('Maquina prensa08 = ', 'OrdemDeServico ordem104 = new OrdemDeServico(104, prensa11, "Instalar a grade de proteção");\nMaquina prensa08 = ')),
    'Prova_X_esqueceu_de_registrar': mude(PROVA['X'], 'Program.cs', ('prensa11.RegistrarLeitura(85);\n', '')),
    'Prova_X_maquina_como_texto': mude(PROVA['X'], 'Program.cs', ('(104, prensa11, ', '(104, "PRENSA-11", ')),
    'Prova_X_esqueceu_de_iniciar': mude(PROVA['X'], 'Program.cs', ('ordem104.Iniciar("Carla Dias");\n', '')),
    'AT06_testar_tocada': mude(AT06, 'Program.cs', ('corrida.Pular();\n', 'corrida.Pular();\naquecimento.Pular();\n')),
    'AT06_testar_tocando': mude(AT06, 'Program.cs', ('corrida.Pular();\n', 'corrida.Pular();\nfinal.Pular();\n')),
    'AT06_sem_o_valor_na_lista': {**AT06, 'Musicas/StatusDaMusica.cs': AT06_INICIO['Musicas/StatusDaMusica.cs']},
    **{f'Loja_{n}': caso_loja(l) for n, l in CASOS_LOJA.items()},
    'Loja_R5_sem_protecao': caso_loja('vila.Vender();', LOJA_1),
}
MSG_E1 = c5.MSG
MSG_1 = 'Ajuste: o contador ganhou um nome que explica'
MSG_2 = 'Versão entregue da SA1'
_DESLIZE = lambda p: {**p, 'Program.cs': p['Program.cs'].replace('emManutencao', 'c')}   # o deslize que a Ana arruma na AT02


def roteiro_git():
    """O repositório da SA1: os commits das Aulas 1 a 5, já enviados, o ajuste da AT02 e a versão entregue."""
    proj = BUILD / 'BE' / SOLUCAO
    base.escrever(proj, OFICINA_ANTIGA)
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)
    r = c9.RoteiroFixo('AT05', proj)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    remoto = BUILD / 'BE' / 'remoto' / 'cadastro-da-oficina.git'
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)

    def grave(codigo):
        for arq, texto in _AUTORA(codigo if isinstance(codigo, dict) else {'Program.cs': codigo}).items():
            (proj / arq).parent.mkdir(exist_ok=True)
            (proj / arq).write_text(texto, encoding='utf-8-sig')

    for codigo, msg in ((None, MSG_A1), (OFICINA, MSG_A2), (PARTE_B2, MSG_B1), (OFICINA_2, MSG_B2), (PARTE_B3, MSG_C1), (OFICINA_3, MSG_C2),
                        (PARTE_B4, MSG_D1), (PARTE_C4, MSG_D2), (_DESLIZE(OFICINA_4), MSG_D3)):
        if codigo:
            grave(codigo)
        r.git('add', '.')
        r.git('commit', '-m', msg)
    r.git('branch', '-M', 'main')
    r.git('remote', 'add', 'origin', '../remoto/cadastro-da-oficina.git')
    c5.diagramas_da_oficina(proj / 'Diagramas')
    r.git('add', '.')
    r.git('commit', '-m', MSG_E1)
    r.git('push', '-u', 'origin', 'main')
    grave(OFICINA_4)
    r.git('add', '.')
    r.git('commit', '-m', MSG_1)
    r.git('push')
    grave(PROVA['X'])
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_2)
    r.git('push')
    r.git('status')
    r.git('log', '--oneline')
    return r.passos


# ---------------------------------------------------------------- o conferidor do docente, no projeto certo e nas versões com erro
def conferidor():
    raiz = BUILD / 'conferidor'
    if raiz.exists():
        shutil.rmtree(raiz)
    casos = {'certo_X': PROVA['X'], 'certo_Y': PROVA['Y'], **{n: f(PROVA['X']) for n, f in ERROS.items()}, 'E10_so_a_maquina': SO_MAQUINA,
             'E11_ainda_em_vetores': OFICINA_ANTIGA, 'E12_diagrama_atrasado': PROVA['X'], 'E13_nao_compila': mude(PROVA['X'], _M, ('Nome = nome;', 'Nome = nome'))}

    def um(par):
        nome, codigo = par
        p = raiz / nome / SOLUCAO
        base.escrever(p, codigo)
        if nome != 'E11_ainda_em_vetores':
            c5.diagramas_da_oficina(p / 'Diagramas')
        if nome == 'E12_diagrama_atrasado':
            d = p / 'Diagramas' / 'Diagrama_de_Classes.drawio'
            t = d.read_text(encoding='utf-8')
            d.write_text(t.replace('+ Concluir()', '+ Fechar()').replace('- TemperaturaMaxima', '+ TemperaturaMaxima'), encoding='utf-8')
        if nome == 'E10_so_a_maquina':
            (p / 'Diagramas' / 'Diagrama_de_Classes.png').unlink()
        s = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(AVAL / 'Conferir_SA1.ps1'), '-Pasta', str(p)], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
        return nome, s.stdout.decode('utf-8').replace('\r\n', '\n') + s.stderr.decode('cp850', 'replace')

    with ThreadPoolExecutor(5) as ex:
        res = dict(ex.map(um, casos.items()))
    proj = BUILD / 'BE' / SOLUCAO     # o do roteiro do Git: tem repositório
    if proj.exists():
        res['com_repositorio'] = um_repositorio(proj)
    (BUILD / 'conferidor.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    return res


def um_repositorio(proj):
    antes = subprocess.run(['git', '-C', str(proj), 'status', '--porcelain'], capture_output=True, text=True).stdout
    s = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(AVAL / 'Conferir_SA1.ps1'), '-Pasta', str(proj)], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    depois = subprocess.run(['git', '-C', str(proj), 'status', '--porcelain'], capture_output=True, text=True).stdout
    assert antes == depois, 'o conferidor mudou o repositório'
    return s.stdout.decode('utf-8').replace('\r\n', '\n')


if __name__ == '__main__':
    if 'conferidor' in sys.argv:
        for n, t in conferidor().items():
            print(f'##### {n}\n{t}')
        sys.exit()
    base.gerar(AULA, PROGRAMAS)
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        nomes = {}
        for p, c in PROGRAMAS.items():
            nomes[p.name if p.name != SOLUCAO else f'{p.parent.name}'] = c
        base.testar(BUILD, {**nomes, **VARIANTES}, roteiro_git, sys.argv[2:])
