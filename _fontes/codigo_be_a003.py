# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 3 de Programação Back-End (encapsulamento: o dado protegido) e testa tudo.

Sequência: o placar maluco (retomada); a ficha e o porteiro (dinâmica); a jogadora que tranca os dados e recusa a camisa 0; o
personagem que nasceu com nível 999 e ganhou vida com dano negativo; na oficina, a máquina que recusa o limite e a leitura fora da
faixa do sensor (0 a 150 °C, a faixa fictícia da Aula 7 de Lógica).

Regras únicas da aula: { get; private set; } quer dizer "todo mundo lê, só a ficha grava"; quem quer mudar um dado passa por um
método; o método e o construtor conferem antes de guardar; recusar é throw new ArgumentException com o motivo; o número da regra
tem nome (const) e fica dentro da classe. O try/catch só aparece na demonstração e na atividade complementar. Sem set com corpo,
sem this no código, sem enum e sem namespace (BE-A004).

Uso: python codigo_be_a003.py                    gera os arquivos
     python codigo_be_a003.py testar NOME...     refaz só os programas indicados
     python codigo_be_a003.py testar             compila e executa tudo em build/be_a003 e refaz o roteiro do Git
"""
import subprocess
import sys
from pathlib import Path

import codigo_a009 as c9
import codigo_be_base as base
from codigo_a008 import troca
from codigo_be_a001 import MSG_1 as MSG_A1, MSG_2 as MSG_A2, OFICINA, OFICINA_ANTIGA, UC
from codigo_be_a002 import MSG_1 as MSG_B1, MSG_2 as MSG_B2, OFICINA_2, PARTE_B as PARTE_B2

AULA = UC / 'Aula_003'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'be_a003'


def trancar(codigo, *nomes):
    """Troca o atributo público pela propriedade que todo mundo lê e só a classe grava. O = "" sai: o construtor preenche."""
    linhas = codigo.split('\n')
    for n in nomes:
        i = [k for k, l in enumerate(linhas) if l.startswith('    public ') and (l.split(';')[0].split(' = ')[0]).endswith(' ' + n)]
        assert len(i) == 1, (n, i)
        antes, _, depois = linhas[i[0]].partition(';')
        nota = depois.strip()
        linhas[i[0]] = antes.split(' = ')[0] + ' { get; private set; }' + ('   ' + nota if nota else '')
    return '\n'.join(linhas)


# ---------------------------------------------------------------- AT01 — o placar maluco (retomada)
JOGADOR = '''class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;

    public Jogador(string nome, int camisa, int gols)
    {
        Nome = nome;
        Camisa = camisa;
        Gols = gols;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public void TrocarCamisa(int nova)
    {
        Camisa = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
'''
_DUAS = 'Jogador ana = new Jogador("Ana", 10, 7);\nJogador bia = new Jogador("Bia", 4, 3);\n'
_DIZ = 'Console.WriteLine(ana.Apresentar());\nConsole.WriteLine(bia.Apresentar());\n'
AT01 = '// AT01 - O placar maluco\n\n' + _DUAS + '\nana.MarcarGol();\nbia.MarcarGol();\nana.Gols = -5;\nbia.TrocarCamisa(0);\n\n' + _DIZ + '\n' + JOGADOR

# ---------------------------------------------------------------- AT03 — a ficha que se protege
_CAB3 = '// AT03 - A ficha que se protege (prática guiada)\n\n'
AT03 = AT01.replace('// AT01 - O placar maluco\n\n', _CAB3)
P1 = troca(AT03, ('ana.Gols = -5;\n', 'ana.Gols = -5;\nana.Nome = "";\nbia.Gols = 900000;\n'))
TRANCADO = trancar(JOGADOR, 'Nome', 'Camisa', 'Gols')
P2_ERROS = troca(P1, (JOGADOR, TRANCADO))
P2 = troca(P2_ERROS, ('ana.Gols = -5;\nana.Nome = "";\nbia.Gols = 900000;\n', ''))
P2_UMA = troca(AT03, (JOGADOR, TRANCADO))
_RECUSA_99 = '        if (nova < 1 || nova > 99)\n        {\n            throw new ArgumentException("A camisa vai de 1 a 99.");\n        }\n\n'
P3 = troca(P2, ('        Camisa = nova;\n', _RECUSA_99 + '        Camisa = nova;\n'))
P3_CERTO = troca(P3, ('bia.TrocarCamisa(0);', 'bia.TrocarCamisa(7);'))
P4 = {n: troca(P3, ('bia.TrocarCamisa(0);', f'bia.TrocarCamisa({n});')) for n in (1, 99, 100)}
_CONST = '    const int CamisaMaxima = 99;\n\n'
_RECUSA = ('        if (nova < 1 || nova > CamisaMaxima)\n        {\n            throw new ArgumentException($"A camisa vai de 1 a {CamisaMaxima}.");\n'
           '        }\n\n')
P5 = troca(P3_CERTO, (_RECUSA_99, _RECUSA), ('class Jogador\n{\n', 'class Jogador\n{\n' + _CONST))
PROTEGIDO = P5[P5.index('class Jogador'):]

# ---------------------------------------------------------------- exemplos do Material Teórico
EX_TRANCADA = '// Exemplo resolvido: todo mundo lê, só a ficha grava\n\n' + _DUAS + '\nana.MarcarGol();\nbia.MarcarGol();\n\nConsole.WriteLine(ana.Gols);\n' + _DIZ + '\n' + TRANCADO
EX_PORTA = ('// Exemplo resolvido: a porta confere antes de guardar\n\n' + _DUAS + '\nbia.TrocarCamisa(7);\n\n' + _DIZ + '\n' + PROTEGIDO)
EX_BAU = '''// Exemplo resolvido: o baú que não conta o segredo

Bau bau = new Bau(472);

Console.WriteLine(bau.TentarAbrir(100));
Console.WriteLine(bau.TentarAbrir(472));

class Bau
{
    private int _segredo;

    public Bau(int numero)
    {
        _segredo = numero;
    }

    public string TentarAbrir(int numero)
    {
        if (numero == _segredo)
        {
            return "Abriu!";
        }
        else
        {
            return "Continua fechado.";
        }
    }
}
'''
JOGADOR_C = troca(PROTEGIDO, ('        Nome = nome;\n        Camisa = camisa;\n', '        Nome = nome;\n        TrocarCamisa(camisa);   // a mesma porta, a mesma regra\n'))
EX_TIME = '''// Exemplo resolvido: um time em que ninguém escreve um absurdo (modelo para o desafio)

Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);
Jogador caio = new Jogador("Caio", 8, 5);
Jogador duda = new Jogador("Duda", 11, 9);

ana.MarcarGol();
bia.TrocarCamisa(7);

Jogador[] time = { ana, bia, caio, duda };

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());
}

''' + JOGADOR_C

# ---------------------------------------------------------------- demonstração — recusar sem parar o programa
_CAB_D = '// Demonstração: quatro pedidos de camisa. O programa para no segundo, de propósito.\n\n'
DEMO = _CAB_D + '''Jogador bia = new Jogador("Bia", 4, 3);
int[] pedidos = { 7, 0, 99, 100 };

for (int i = 0; i < pedidos.Length; i++)
{
    bia.TrocarCamisa(pedidos[i]);
    Console.WriteLine($"Pedido {pedidos[i]}: aceito");
}

Console.WriteLine(bia.Apresentar());

''' + JOGADOR_C
DEMO_PRONTA = troca(DEMO, (' O programa para no segundo, de propósito.', ''),
                    ('    bia.TrocarCamisa(pedidos[i]);\n    Console.WriteLine($"Pedido {pedidos[i]}: aceito");\n',
                     '    try\n    {\n        bia.TrocarCamisa(pedidos[i]);\n        Console.WriteLine($"Pedido {pedidos[i]}: aceito");\n    }\n'
                     '    catch (ArgumentException recusa)\n    {\n        Console.WriteLine($"Pedido {pedidos[i]}: RECUSADO. {recusa.Message}");\n    }\n'))

# ---------------------------------------------------------------- AT04 — o personagem impossível
_CAB4 = '// AT04 - O personagem impossível\n\n'
AT04 = _CAB4 + '''Personagem lia = new Personagem("Lia", 5, 80);
Personagem theo = new Personagem("Theo", 12, 60);
Personagem kai = new Personagem("Kai", 999, 100);

lia.ReceberDano(-50);
theo.ReceberDano(80);

Personagem[] grupo = { lia, theo, kai };

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine(grupo[i].Apresentar());
}

class Personagem
{
    public string Nome { get; private set; }
    public int Nivel { get; private set; }
    public int Vida { get; private set; }

    public Personagem(string nome, int nivel, int vida)
    {
        Nome = nome;
        Nivel = nivel;
        Vida = vida;
    }

    public void ReceberDano(int dano)
    {
        Vida = Vida - dano;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }

    public string Apresentar()
    {
        return $"{Nome}: nível {Nivel}, vida {Vida}";
    }
}
'''
AT04_B = troca(AT04, ('class Personagem\n{\n', 'class Personagem\n{\n    const int NivelMaximo = 50;\n\n'),
               ('        Nome = nome;\n', '        if (nivel < 1 || nivel > NivelMaximo)\n        {\n            throw new ArgumentException($"Nível inválido: {nivel}. Use de 1 a {NivelMaximo}.");\n'
                '        }\n\n        Nome = nome;\n'))
AT04_B2 = troca(AT04_B, ('"Kai", 999, 100', '"Kai", 9, 100'))
AT04_C = troca(AT04_B2, ('        Vida = Vida - dano;\n', '        if (dano < 0)\n        {\n            throw new ArgumentException($"Dano inválido: {dano}. Use 0 ou mais.");\n        }\n\n'
                          '        Vida = Vida - dano;\n'))
AT04_PRONTA = troca(AT04_C, ('lia.ReceberDano(-50);', 'lia.ReceberDano(30);'))

# ---------------------------------------------------------------- AT05 — a máquina que se protege
_BASE5 = troca(OFICINA_2, ('// Aula 2: a máquina nasce preenchida e sabe fazer.\n', '// Aula 2: a máquina nasce preenchida e sabe fazer.\n// Aula 3: a máquina se protege: ninguém grava um dado sem sentido.\n'))
PARTE_B = trancar(_BASE5, 'Nome', 'LimiteDeTemperatura', 'Status', 'Ano', 'UltimaLeitura')
PARTE_B = troca(PARTE_B, ('    public int UltimaLeitura { get; private set; }   // em °C', '    public int UltimaLeitura { get; private set; }         // em °C'))
_RECUSA_L = ('        if (limite < 1 || limite > TemperaturaMaxima)\n        {\n            throw new ArgumentException($"Limite inválido na {nome}: {limite} °C. Use de 1 a {TemperaturaMaxima}.");\n'
             '        }\n\n')
_RECUSA_T = ('        if (temperatura < 0 || temperatura > TemperaturaMaxima)\n        {\n'
             '            throw new ArgumentException($"Leitura inválida na {Nome}: {temperatura} °C. Use de 0 a {TemperaturaMaxima}.");\n        }\n\n')
PARTE_C = troca(PARTE_B, ('class Maquina\n{\n', 'class Maquina\n{\n    const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir\n\n'),
                ('        Nome = nome;\n', _RECUSA_L + '        Nome = nome;\n'))
OFICINA_3 = troca(PARTE_C, ('        UltimaLeitura = temperatura;\n', _RECUSA_T + '        UltimaLeitura = temperatura;\n'))
MAQUINA_3 = OFICINA_3[OFICINA_3.index('class Maquina'):]
_FIM_NEW = 'Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);\n'


def tentar(codigo, linha):
    """Uma linha de teste, escrita logo depois das três fichas."""
    return troca(codigo, (_FIM_NEW, _FIM_NEW + linha + '\n'))


def limite_da_02(valor):
    return troca(OFICINA_3, ('"PRENSA-02", 80, 2015', f'"PRENSA-02", {valor}, 2015'))


def leitura_da_02(valor):
    return troca(OFICINA_3, ('prensa02.RegistrarLeitura(76);', f'prensa02.RegistrarLeitura({valor});'))


_AUTORA = lambda c: c.replace('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n', 1)

# ---------------------------------------------------------------- AT06 — o cofrinho que recusa
AT06 = '''// AT06 - O cofrinho que recusa (complementar)

Cofrinho viagem = new Cofrinho("Viagem");
int[] valores = { 10, 0, 15, -20, 5 };

for (int i = 0; i < valores.Length; i++)
{
    viagem.Guardar(valores[i]);
    Console.WriteLine($"Guardou {valores[i]}");
}

Console.WriteLine($"{viagem.Nome}: {viagem.Total} reais");

class Cofrinho
{
    public string Nome { get; private set; }
    public int Total { get; private set; }   // em reais

    public Cofrinho(string nome)
    {
        Nome = nome;
    }

    public void Guardar(int quanto)
    {
        if (quanto < 1)
        {
            throw new ArgumentException($"Valor inválido: {quanto}. Guarde 1 real ou mais.");
        }

        Total = Total + quanto;
    }
}
'''
AT06_PRONTA = troca(AT06, ('int[] valores = { 10, 0, 15, -20, 5 };\n', 'int[] valores = { 10, 0, 15, -20, 5 };\nint recusados = 0;   // contador\n'),
                    ('    viagem.Guardar(valores[i]);\n    Console.WriteLine($"Guardou {valores[i]}");\n',
                     '    try\n    {\n        viagem.Guardar(valores[i]);\n        Console.WriteLine($"Guardou {valores[i]}");\n    }\n    catch (ArgumentException recusa)\n    {\n'
                     '        Console.WriteLine($"RECUSADO. {recusa.Message}");\n        recusados = recusados + 1;\n    }\n'),
                    ('{viagem.Total} reais");\n', '{viagem.Total} reais");\nConsole.WriteLine($"Recusados: {recusados}");\n'))

# ---------------------------------------------------------------- BE-NP1a — minha ficha: o exemplo pronto, com o tema filmes
NP1A = '''// BE-NP1a - Exemplo com o tema filmes: duas classes protegidas

Filme viagem = new Filme("A viagem", 110);
Filme robo = new Filme("O robô da escola", 95);
Amigo caio = new Amigo("Caio");

viagem.Avaliar(9);
robo.Avaliar(7);

caio.Emprestar();
caio.Emprestar();
caio.Devolver();

Console.WriteLine(viagem.Apresentar());
Console.WriteLine(robo.Apresentar());
Console.WriteLine(caio.Apresentar());

class Filme
{
    const int NotaMaxima = 10;

    public string Titulo { get; private set; }
    public int Minutos { get; private set; }
    public int Nota { get; private set; }

    public Filme(string titulo, int minutos)
    {
        if (minutos < 1)
        {
            throw new ArgumentException($"Duração inválida: {minutos}. Use 1 minuto ou mais.");
        }

        Titulo = titulo;
        Minutos = minutos;
    }

    public void Avaliar(int nota)
    {
        if (nota < 0 || nota > NotaMaxima)
        {
            throw new ArgumentException($"Nota inválida: {nota}. Use de 0 a {NotaMaxima}.");
        }

        Nota = nota;
    }

    public string Apresentar()
    {
        return $"{Titulo} ({Minutos} min): nota {Nota}";
    }
}

class Amigo
{
    public string Nome { get; private set; }
    public int FilmesEmprestados { get; private set; }

    public Amigo(string nome)
    {
        Nome = nome;
    }

    public void Emprestar()
    {
        FilmesEmprestados = FilmesEmprestados + 1;
    }

    public void Devolver()
    {
        if (FilmesEmprestados == 0)
        {
            throw new InvalidOperationException($"{Nome} não está com nenhum filme.");
        }

        FilmesEmprestados = FilmesEmprestados - 1;
    }

    public string Apresentar()
    {
        return $"{Nome}: {FilmesEmprestados} filme(s) para devolver";
    }
}
'''.replace('InvalidOperationException', 'ArgumentException')   # uma exceção só nesta unidade, por enquanto

# ---------------------------------------------------------------- o que será gerado
PROGRAMAS = {
    ALUNO / 'AT01_PlacarMaluco': AT01,
    ALUNO / 'Exemplo_FichaTrancada': EX_TRANCADA,
    ALUNO / 'Exemplo_PortaQueConfere': EX_PORTA,
    ALUNO / 'Exemplo_BauComSegredo': EX_BAU,
    ALUNO / 'Exemplo_TimeProtegido': EX_TIME,
    ALUNO / 'AT03_FichaQueSeProtege': AT03,
    ALUNO / 'AT04_PersonagemImpossivel': AT04,
    ALUNO / 'AT06_CofrinhoQueRecusa': AT06,
    ALUNO / 'NP1a_Exemplo_Filmes': NP1A,
    DOC / 'Demonstracao_QuatroPedidos': DEMO,
    DOC / 'PontoDePartida_Aula2' / 'SA1_CadastroDaOficina': OFICINA_2,
    GAB / 'AT03_FichaQueSeProtege_solucao': P5,
    GAB / 'AT04_PersonagemImpossivel_solucao': AT04_PRONTA,
    GAB / 'AT06_CofrinhoQueRecusa_solucao': AT06_PRONTA,
    GAB / 'Demonstracao_QuatroPedidos_pronta': DEMO_PRONTA,
    GAB / 'SA1_CadastroDaOficina_aula03': OFICINA_3,
}
_L = '    public int Gols { get; private set; }\n'
TELA_VS = ('Jogador bia = new Jogador();\nbia.TrocarCamisa(0);\n\nclass Jogador\n{\n    public int Camisa { get; private set; }\n\n'
           '    public void TrocarCamisa(int nova)\n    {\n' + _RECUSA_99 + '        Camisa = nova;\n    }\n}\n')   # cabe inteiro na janela do Visual Studio
VARIANTES = {
    'Tela_PortaQueConfere': TELA_VS,
    # a história da abertura
    'Historia_dois_absurdos': troca(OFICINA_2, ('\n// as notícias do dia\n', '\nprensa02.LimiteDeTemperatura = -300;\nprensa02.Status = "Batata";\n\n// as notícias do dia\n')),
    # os passos da AT03 e as partes da AT04 e da AT05
    'AT03_passo1': P1, 'AT03_passo2_erros': P2_ERROS, 'AT03_passo2_uma_linha': P2_UMA, 'AT03_passo2': P2, 'AT03_passo3': P3, 'AT03_passo3_certo': P3_CERTO,
    **{f'AT03_passo4_{n}': c for n, c in P4.items()},
    'AT03_construtor_ainda_aceita': troca(P5, ('new Jogador("Bia", 4, 3)', 'new Jogador("Bia", 0, 3)'), ('bia.TrocarCamisa(7);\n', '')),
    'AT04_parteB_recusa': AT04_B, 'AT04_parteB': AT04_B2, 'AT04_parteC_recusa': AT04_C,
    'AT05_parteB': PARTE_B, 'AT05_parteC': PARTE_C,
    'AT05_caso1_limite_direto': tentar(PARTE_B, 'prensa02.LimiteDeTemperatura = -300;'),
    'AT05_caso2_status_batata': tentar(PARTE_B, 'prensa02.Status = "Batata";'),
    'AT05_caso3_limite_menos_300': limite_da_02(-300),
    'AT05_caso4_trocados': troca(OFICINA_3, ('"PRENSA-08", 70, 2012', '"PRENSA-08", 2012, 70')),
    'AT05_caso5_leitura_900': leitura_da_02(900),
    'AT05_caso6_leitura_menos_1': leitura_da_02(-1),
    'AT05_caso7_leitura_0': leitura_da_02(0),
    'AT05_caso8_leitura_150': leitura_da_02(150),
    'AT05_caso9_leitura_151': leitura_da_02(151),
    'AT05_limite_0': limite_da_02(0), 'AT05_limite_1': limite_da_02(1), 'AT05_limite_150': limite_da_02(150), 'AT05_limite_151': limite_da_02(151),
    'Exemplo_TimeProtegido_nasce_com_0': troca(EX_TIME, ('new Jogador("Bia", 4, 3)', 'new Jogador("Bia", 0, 3)')),
    'NP1a_nota_11': troca(NP1A, ('viagem.Avaliar(9);', 'viagem.Avaliar(11);')),
    'NP1a_devolver_a_mais': troca(NP1A, ('caio.Devolver();\n', 'caio.Devolver();\ncaio.Devolver();\ncaio.Devolver();\n')),
    # erros
    'ERRO_ponto_e_virgula_no_meio': troca(P2, (_L, '    public int Gols; { get; private set; }\n')),
    'ERRO_sem_ponto_e_virgula_dentro': troca(P2, (_L, '    public int Gols { get; private set }\n')),
    'ERRO_igual_vazio_sem_ponto_e_virgula': troca(P2, ('    public string Nome { get; private set; }', '    public string Nome { get; private set; } = ""')),
    'ERRO_igual_vazio_ficou_certo': troca(P2, ('    public string Nome { get; private set; }', '    public string Nome { get; private set; } = "";')),
    'ERRO_so_get': troca(P2, (_L, '    public int Gols { get; }\n')),
    'ERRO_set_aberto': troca(P2, (_L, '    public int Gols { get; set; }\n'), ('bia.TrocarCamisa(0);\n', 'ana.Gols = -5;\nbia.TrocarCamisa(0);\n')),
    'ERRO_private_no_dado': troca(P2, (_L, '    private int Gols { get; set; }\n'), (_DIZ, 'Console.WriteLine(ana.Gols);\n')),
    'ERRO_get_privado': troca(P2, (_L, '    public int Gols { private get; set; }\n'), (_DIZ, 'Console.WriteLine(ana.Gols);\n')),
    'ERRO_guardou_antes_de_conferir': troca(DEMO_PRONTA, (_RECUSA + '        Camisa = nova;\n', '        Camisa = nova;\n\n' + _RECUSA.rstrip('\n') + '\n')),
    'ERRO_e_no_lugar_do_ou': troca(P3, ('nova < 1 || nova > 99', 'nova < 1 && nova > 99')),
    'ERRO_fronteira_maior_ou_igual': troca(P4[99], ('nova > 99', 'nova >= 99')),
    'ERRO_condicao_invertida': troca(P3_CERTO, ('nova < 1 || nova > 99', 'nova > 1 || nova < 99')),
    'ERRO_throw_sem_new': troca(P3, ('throw new ArgumentException', 'throw ArgumentException')),
    'ERRO_sem_throw': troca(P3, ('throw new ArgumentException', 'new ArgumentException')),
    'ERRO_sem_a_mensagem': troca(P3, ('ArgumentException("A camisa vai de 1 a 99.")', 'ArgumentException()')),
    'ERRO_escreveu_na_tela_no_lugar_do_throw': troca(P3, ('throw new ArgumentException("A camisa vai de 1 a 99.");', 'Console.WriteLine("A camisa vai de 1 a 99.");')),
    'ERRO_const_dentro_do_metodo_errado': troca(P5, (_CONST, ''), ('    public void MarcarGol()\n    {\n', '    public void MarcarGol()\n    {\n        const int CamisaMaxima = 99;\n')),
    'ERRO_const_sem_valor': troca(P5, ('const int CamisaMaxima = 99;', 'const int CamisaMaxima;')),
    'ERRO_mudar_a_const': troca(P5, ('        Camisa = nova;\n', '        CamisaMaxima = 100;\n        Camisa = nova;\n')),
    'ERRO_confere_o_campo_e_nao_o_que_chegou': troca(PARTE_C, ('limite < 1 || limite > TemperaturaMaxima', 'LimiteDeTemperatura < 1 || LimiteDeTemperatura > TemperaturaMaxima')),
    'ERRO_regra_depois_no_construtor': troca(PARTE_C, (_RECUSA_L, ''), ('        Status = "Operando";\n    }\n\n    public void Reg', '        Status = "Operando";\n    }\n\n' + _RECUSA_L + '    public void Reg')),
    'ERRO_leitura_confere_com_o_limite': troca(OFICINA_3, ('temperatura < 0 || temperatura > TemperaturaMaxima', 'temperatura < 0 || temperatura > LimiteDeTemperatura')),
    'ERRO_segredo_do_bau': troca(EX_BAU, ('Console.WriteLine(bau.TentarAbrir(100));', 'Console.WriteLine(bau._segredo);')),
    'ERRO_catch_vazio': troca(DEMO_PRONTA, ('        Console.WriteLine($"Pedido {pedidos[i]}: RECUSADO. {recusa.Message}");\n', '')),
}
_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # o programa das perguntas finais do Material Teórico, lido do próprio texto
    VARIANTES['MT18_verificacao'] = _MT.read_text(encoding='utf-8').split('\n## 18.')[1].split('```csharp\n')[1].split('```')[0]
    _E = VARIANTES['MT18_verificacao']
    _F = 'Console.WriteLine(social.Apresentar());\n'
    for _n, _l in (('direto', 'social.Pessoas = 0;'), ('entrar_4', 'social.Entrar(4);'), ('entrar_3', 'social.Entrar(3);'), ('sair_20', 'social.Sair(20);')):
        VARIANTES[f'MT18_{_n}'] = troca(_E, (_F, _F + _l + '\n' + _F))
    VARIANTES['MT18_andar_0'] = troca(_E, ('new Elevador(10)', 'new Elevador(0)'))
    _R = ('        if (quantas > Pessoas)\n        {\n            throw new ArgumentException($"Não há {quantas} pessoas para sair. Há {Pessoas}.");\n        }\n\n'
          '        Pessoas = Pessoas - quantas;\n')
    VARIANTES['MT18_sair_20_corrigido'] = troca(VARIANTES['MT18_sair_20'], ('        Pessoas = Pessoas - quantas;\n', _R))
MSG_1 = 'Maquina: só a própria classe grava os dados'
MSG_2 = 'Maquina recusa limite e leitura fora da faixa do sensor'
SOLUCAO = 'SA1_CadastroDaOficina'


def roteiro_git():
    """O repositório da SA1: os commits das Aulas 1 e 2 e os dois de hoje."""
    proj = BUILD / 'BE' / SOLUCAO
    base.escrever(proj, OFICINA_ANTIGA)
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj, como a primeira execução
    r = c9.RoteiroFixo('AT05', proj)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    for codigo, msg in ((None, MSG_A1), (OFICINA, MSG_A2), (PARTE_B2, MSG_B1), (OFICINA_2, MSG_B2), (PARTE_B, MSG_1), (OFICINA_3, MSG_2)):
        if codigo:
            (proj / 'Program.cs').write_text(_AUTORA(codigo), encoding='utf-8-sig')
        r.git('status')
        r.git('add', '.')
        r.git('commit', '-m', msg)
    r.git('log', '--oneline')
    r.git('status')
    # o envio: aqui o destino é um repositório vazio neste computador; na aula, é o do GitHub (Guia do Git, seções 21 e 22)
    remoto = BUILD / 'BE' / 'remoto' / 'cadastro-da-oficina.git'
    subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(remoto)], check=True, capture_output=True)
    r.git('branch', '-M', 'main')
    r.git('remote', 'add', 'origin', '../remoto/cadastro-da-oficina.git')
    r.git('push', '-u', 'origin', 'main')
    r.git('status')
    return r.passos


if __name__ == '__main__':
    base.gerar(AULA, PROGRAMAS)
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        base.testar(BUILD, {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}, roteiro_git, sys.argv[2:])
