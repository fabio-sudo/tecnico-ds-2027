# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 2 de Programação Back-End (métodos e construtor: o objeto que sabe fazer) e testa tudo.

Sequência: um método de Lógica, longe da ficha (retomada); a ficha que responde (dinâmica); a jogadora que marca gol e se
apresenta; o personagem que nasceu sem vida e ganhou um construtor; na oficina, a máquina que registra a leitura, calcula a
situação e vai para a manutenção.

Regras únicas da aula: quem está antes do ponto trabalha; método que faz é void, método que responde tem return; o que a ficha
já sabe não entra pelos parênteses; o construtor tem o nome da classe e recebe o que a ficha precisa para nascer; o que dá para
calcular não se guarda. Atributos ainda públicos (a Aula 3 protege), sem propriedades, sem enum (BE-A004), sem this no código.
Nos métodos com if, cada caminho termina com o seu return, dentro de if/else.

Uso: python codigo_be_a002.py                    gera os arquivos
     python codigo_be_a002.py testar NOME...     refaz só os programas indicados
     python codigo_be_a002.py testar             compila e executa tudo em build/be_a002 e refaz o roteiro do Git
"""
import subprocess
import sys
from pathlib import Path

import codigo_a009 as c9
import codigo_be_base as base
from codigo_a008 import troca
from codigo_be_a001 import ELENCO, JOGADOR, MSG_1 as MSG_A1, MSG_2 as MSG_A2, OFICINA, OFICINA_ANTIGA, PLACAS, UC, ficha, jogador, mostra

AULA = UC / 'Aula_002'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'be_a002'

ANA, BIA, CAIO, DUDA = ELENCO
PERSONAGENS = [('Lia', 5, 80), ('Theo', 12, 60), ('Kai', 9, 100)]
LEITURAS = {'PRENSA-02': 76, 'PRENSA-05': 31, 'PRENSA-08': 90}


def em_classe(classe, *partes):
    """Coloca construtor e métodos dentro da classe, antes da chave do fim, com uma linha em branco entre eles."""
    corpo = classe.rstrip()
    assert corpo.endswith('\n}')
    return corpo[:-2] + ''.join('\n\n' + p.rstrip('\n') for p in partes) + '\n}\n'


# ---------------------------------------------------------------- AT01 — o método longe da ficha
_CHAMADAS = 'ana.Gols = SomarGol(ana.Gols);\nana.Gols = SomarGol(ana.Gols);\nbia.Gols = SomarGol(bia.Gols);\n'
AT01 = ('// AT01 - Um método de Lógica, longe da ficha\n\n' + jogador(ANA) + '\n' + jogador(BIA) + '\n' + _CHAMADAS + '\n' + mostra('ana') + mostra('bia') +
        '\nint SomarGol(int gols)\n{\n    return gols + 1;\n}\n\n' + JOGADOR)
AT01_ENGANO = troca(AT01, ('bia.Gols = SomarGol(bia.Gols);', 'bia.Gols = SomarGol(ana.Gols);'))
AT01_ESQUECEU_DE_GUARDAR = troca(AT01, ('bia.Gols = SomarGol(bia.Gols);', 'SomarGol(bia.Gols);'))

# ---------------------------------------------------------------- a ficha que sabe fazer
MARCAR = '    public void MarcarGol()\n    {\n        Gols = Gols + 1;\n    }\n'
APRESENTAR = '    public string Apresentar()\n    {\n        return $"{Camisa} - {Nome}: {Gols} gols";\n    }\n'
CAMISA = '    public void TrocarCamisa(int nova)\n    {\n        Camisa = nova;\n    }\n'
CONSTRUTOR = '    public Jogador(string nome, int camisa, int gols)\n    {\n        Nome = nome;\n        Camisa = camisa;\n        Gols = gols;\n    }\n'
_DUAS = jogador(ANA) + '\n' + jogador(BIA)
_DIZ = 'Console.WriteLine(ana.Apresentar());\nConsole.WriteLine(bia.Apresentar());\n'

EX_MARCAR = ('// Exemplo resolvido: o método dentro da classe\n\n' + _DUAS + '\nana.MarcarGol();\nana.MarcarGol();\nbia.MarcarGol();\n\n' + mostra('ana') + mostra('bia') +
             '\n' + em_classe(JOGADOR, MARCAR))
EX_TRES = ('// Exemplo resolvido: a ficha que faz e a ficha que responde\n\n' + _DUAS + '\nana.MarcarGol();\nbia.TrocarCamisa(7);\n\n' + _DIZ + '\n' +
           em_classe(JOGADOR, MARCAR, APRESENTAR, CAMISA))
EX_CONSTRUTOR = ('// Exemplo resolvido: a ficha que já nasce preenchida\n\nJogador ana = new Jogador("Ana", 10, 7);\nJogador bia = new Jogador("Bia", 4, 3);\n\n' + _DIZ + '\n' +
                 em_classe(JOGADOR, CONSTRUTOR, APRESENTAR))
EX_TIME = ('// Exemplo resolvido: um vetor de fichas prontas, que sabem fazer (modelo para o desafio)\n\nJogador ana = new Jogador("Ana", 10, 7);\n'
           'Jogador bia = new Jogador("Bia", 4, 3);\nJogador caio = new Jogador("Caio", 8, 5);\nJogador duda = new Jogador("Duda", 11, 9);\n\n'
           'ana.MarcarGol();\nana.MarcarGol();\n\nJogador[] time = { ana, bia, caio, duda };\nint total = 0;   // acumulador\n\n'
           'for (int i = 0; i < time.Length; i++)\n{\n    Console.WriteLine(time[i].Apresentar());\n    total = total + time[i].Gols;\n}\n\n'
           'Console.WriteLine($"Total: {total} gols");\n\n' + em_classe(JOGADOR, CONSTRUTOR, MARCAR, APRESENTAR))

# o que dá para calcular não se guarda
_USO_MOCHILA = '''Mochila minha = new Mochila(20);

minha.Colocar(12);
Console.WriteLine($"{minha.Peso} de {minha.PesoMaximo} kg: {minha.CalcularAviso()}");

minha.Colocar(15);
Console.WriteLine($"{minha.Peso} de {minha.PesoMaximo} kg: {minha.CalcularAviso()}");

'''
_MOCHILA = '''class Mochila
{
    public int PesoMaximo;   // em kg
    public int Peso;         // em kg

    public Mochila(int maximo)
    {
        PesoMaximo = maximo;
    }

    public void Colocar(int quilos)
    {
        Peso = Peso + quilos;
    }

    public string CalcularAviso()
    {
        if (Peso > PesoMaximo)
        {
            return "pesada demais";
        }
        else
        {
            return "tudo certo";
        }
    }
}
'''
MOCHILA = '// Exemplo resolvido: guardar ou calcular?\n\n' + _USO_MOCHILA + _MOCHILA
MOCHILA_GUARDADA = ('// Exemplo: o aviso foi guardado num atributo e ficou velho. O resultado sai errado, de propósito.\n\n' + _USO_MOCHILA.replace('CalcularAviso()', 'Aviso') +
                    troca(_MOCHILA, ('    public int Peso;         // em kg\n', '    public int Peso;         // em kg\n    public string Aviso = "tudo certo";\n'),
                          ('Peso = Peso + quilos;', 'Peso = Peso + quilos;   // e o aviso? Ninguém lembrou dele'), (_MOCHILA[_MOCHILA.index('\n    public string Calcular'):], '}\n')))

# ---------------------------------------------------------------- AT03 — a ficha que sabe fazer
_CAB3 = '// AT03 - A ficha que sabe fazer (prática guiada)\n\n'
_CAMPOS = '"{%s.Camisa} - {%s.Nome}: {%s.Gols} gols"'
AT03 = _CAB3 + _DUAS + '\nana.Gols = ana.Gols + 1;   // gol da Ana\n\n' + mostra('ana') + mostra('bia') + '\n' + JOGADOR
AT03_P1 = troca(AT03, ('ana.Gols = ana.Gols + 1;   // gol da Ana\n', 'ana.MarcarGol();\n'), (JOGADOR, em_classe(JOGADOR, MARCAR)))
AT03_P2 = troca(AT03_P1, ('ana.MarcarGol();\n', 'ana.MarcarGol();\nana.MarcarGol();\nbia.MarcarGol();\n'))
AT03_P3 = troca(AT03_P2, (mostra('ana') + mostra('bia'), _DIZ), (em_classe(JOGADOR, MARCAR), em_classe(JOGADOR, MARCAR, APRESENTAR)))
AT03_P4 = troca(AT03_P3, ('bia.MarcarGol();\n', 'bia.MarcarGol();\nbia.TrocarCamisa(7);\n'),
                (em_classe(JOGADOR, MARCAR, APRESENTAR), em_classe(JOGADOR, MARCAR, APRESENTAR, CAMISA)))
AT03_P5 = troca(AT03_P4, ('return $"{Camisa} - {Nome}: {Gols} gols";', 'return $"{Nome} (camisa {Camisa}): {Gols} gols";'))

# ---------------------------------------------------------------- demonstração — quem está trabalhando?
_CAB_D = '// Demonstração: quem estava trabalhando? O programa para no meio, de propósito.\n\n'
JOGADORA_B = '''class Jogadora
{
    public string Nome = "";
    public int Pontos;
    public int Jogos;

    public Jogadora(string nome, int pontos, int jogos)
    {
        Nome = nome;
        Pontos = pontos;
        Jogos = jogos;
    }

    public int CalcularMedia()
    {
        return Pontos / Jogos;
    }
}
'''
DEMO = _CAB_D + '''Jogadora ana = new Jogadora("Ana", 60, 3);
Jogadora bia = new Jogadora("Bia", 45, 3);
Jogadora eva = new Jogadora("Eva", 0, 0);   // chegou hoje

Jogadora[] time = { ana, bia, eva };

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine($"{time[i].Nome}: {time[i].CalcularMedia()} pontos por jogo");
}

''' + JOGADORA_B
DEMO_PRONTA = troca(DEMO, (' O programa para no meio, de propósito.', ''), ('        return Pontos / Jogos;\n', '        if (Jogos == 0)\n        {\n            return 0;\n        }\n'
                                                               '        else\n        {\n            return Pontos / Jogos;\n        }\n'))

# ---------------------------------------------------------------- AT04 — a batalha do castelo
PERSONAGEM = 'class Personagem\n{\n    public string Nome = "";\n    public int Nivel;\n    public int Vida;\n}\n'
CONS_P = '    public Personagem(string nome, int nivel, int vida)\n    {\n        Nome = nome;\n        Nivel = nivel;\n        Vida = vida;\n    }\n'
DANO = '    public void ReceberDano(int dano)\n    {\n        Vida = Vida - dano;\n\n        if (Vida < 0)\n        {\n            Vida = 0;\n        }\n    }\n'
SITUACAO_P = ('    public string CalcularSituacao()\n    {\n        if (Vida > 0)\n        {\n            return "em combate";\n        }\n        else\n        {\n'
              '            return "fora de combate";\n        }\n    }\n')
_LACO_P = '''
Personagem[] grupo = { lia, theo, kai };

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine($"{grupo[i].Nome}: nível {grupo[i].Nivel}, vida {grupo[i].Vida}");
}

'''
_CAB4 = '// AT04 - A batalha do castelo\n\n'
_FICHAS_P = '\n'.join(ficha('Personagem', n.lower(), [('Nome', n), ('Nivel', nv)] + ([('Vida', v)] if n != 'Kai' else [])) for n, nv, v in PERSONAGENS)
_NEW_P = ''.join(f'Personagem {n.lower()} = new Personagem("{n}", {nv}, {v});\n' for n, nv, v in PERSONAGENS)
AT04 = _CAB4 + _FICHAS_P + _LACO_P + PERSONAGEM
AT04_B = _CAB4 + _NEW_P + _LACO_P + em_classe(PERSONAGEM, CONS_P)
AT04_C = troca(_CAB4 + _NEW_P + '\nlia.ReceberDano(30);\ntheo.ReceberDano(80);\n' + _LACO_P + em_classe(PERSONAGEM, CONS_P, DANO, SITUACAO_P),
               (', vida {grupo[i].Vida}"', ', vida {grupo[i].Vida}, {grupo[i].CalcularSituacao()}"'))

# ---------------------------------------------------------------- AT05 — a máquina que sabe fazer
MAQ = OFICINA[OFICINA.index('class Maquina'):]
CONS_M = ('    public Maquina(string nome, int limite, int ano)\n    {\n        Nome = nome;\n        LimiteDeTemperatura = limite;\n        Ano = ano;\n'
          '        Status = "Operando";\n    }\n')
REGISTRAR = '    public void RegistrarLeitura(int temperatura)\n    {\n        UltimaLeitura = temperatura;\n    }\n'
SITUACAO_M = ('    public string CalcularSituacao()\n    {\n        if (UltimaLeitura > LimiteDeTemperatura)\n        {\n            return "ACIMA DO LIMITE";\n        }\n        else\n'
              '        {\n            return "Dentro do limite";\n        }\n    }\n')
ENVIAR = '    public void EnviarParaManutencao()\n    {\n        Status = "Em manutenção";\n    }\n'
VOLTAR = '    public void VoltarAOperar()\n    {\n        Status = "Operando";\n    }\n'
_CAB5 = ('// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)\n// Aula 1: cada máquina é um objeto. Os limites vieram das placas.\n'
         '// Aula 2: a máquina nasce preenchida e sabe fazer.\n\n')
_NEW_M = ''.join(f'Maquina {p[0].replace("PRENSA-", "prensa")} = new Maquina("{p[0]}", {p[1]}, {p[2]});\n' for p in PLACAS)
_RESTO_M = OFICINA[OFICINA.index('\nMaquina[] maquinas'):OFICINA.index('class Maquina')]
PARTE_B = _CAB5 + _NEW_M + 'prensa05.Status = "Em manutenção";\n' + _RESTO_M + em_classe(MAQ, CONS_M)
_LER = ''.join(f'{n.replace("PRENSA-", "prensa")}.RegistrarLeitura({t});\n' for n, t in LEITURAS.items())
MAQ_C = troca(MAQ, ('    public int Ano;\n', '    public int Ano;\n    public int UltimaLeitura;         // em °C\n'))
_TAB = (('Máquina      Limite    Ano   Status', 'Máquina      Limite    Ano   Leitura   Situação           Status'),
        ('{maquinas[i].Ano,7}   {maquinas[i].Status}', '{maquinas[i].Ano,7}{maquinas[i].UltimaLeitura,7} °C   {maquinas[i].CalcularSituacao(),-16}   {maquinas[i].Status}'))
_TESTE = ''.join(f'prensa02.RegistrarLeitura({t});\nConsole.WriteLine($"{t}: {{prensa02.CalcularSituacao()}}");\n' for t in (79, 80, 81))
TESTE_C = _CAB5 + _NEW_M + 'prensa05.Status = "Em manutenção";\n\n// teste da fronteira: apague depois\n' + _TESTE + '\n' + em_classe(MAQ_C, CONS_M, REGISTRAR, SITUACAO_M)
PARTE_C = troca(_CAB5 + _NEW_M + 'prensa05.Status = "Em manutenção";\n\n' + _LER + _RESTO_M + em_classe(MAQ_C, CONS_M, REGISTRAR, SITUACAO_M), *_TAB)
OFICINA_2 = troca(_CAB5 + _NEW_M + 'prensa05.EnviarParaManutencao();\n\n' + _LER + '\n// as notícias do dia\nprensa08.EnviarParaManutencao();\nprensa05.VoltarAOperar();\n' + _RESTO_M +
                  em_classe(MAQ_C, CONS_M, REGISTRAR, SITUACAO_M, ENVIAR, VOLTAR), *_TAB)
MAQUINA_2 = OFICINA_2[OFICINA_2.index('class Maquina'):]
_AUTORA = lambda c: c.replace('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n', 1)

# ---------------------------------------------------------------- AT06 — a máquina que ninguém mediu
_MAQ6 = em_classe('class Maquina\n{\n    public string Nome = "";\n    public int LimiteDeTemperatura;   // em °C\n    public int UltimaLeitura;         // em °C\n}\n',
                  '    public Maquina(string nome, int limite)\n    {\n        Nome = nome;\n        LimiteDeTemperatura = limite;\n    }\n', REGISTRAR, SITUACAO_M)
AT06 = ('// AT06 - A máquina que ninguém mediu (complementar)\n\nMaquina prensa02 = new Maquina("PRENSA-02", 80);\nMaquina prensa11 = new Maquina("PRENSA-11", 85);   // chegou hoje\n\n'
        'prensa02.RegistrarLeitura(76);\n\nConsole.WriteLine($"{prensa02.Nome}: {prensa02.UltimaLeitura} °C, {prensa02.CalcularSituacao()}");\n'
        'Console.WriteLine($"{prensa11.Nome}: {prensa11.UltimaLeitura} °C, {prensa11.CalcularSituacao()}");\n\n' + _MAQ6)
AT06_PRONTA = troca(AT06, ('    public int UltimaLeitura;         // em °C\n', '    public int UltimaLeitura;         // em °C\n    public int QuantidadeDeLeituras;\n'),
                    ('        UltimaLeitura = temperatura;\n', '        UltimaLeitura = temperatura;\n        QuantidadeDeLeituras = QuantidadeDeLeituras + 1;\n'),
                    ('        if (UltimaLeitura > LimiteDeTemperatura)\n', '        if (QuantidadeDeLeituras == 0)\n        {\n            return "Sem leitura";\n        }\n'
                     '        else if (UltimaLeitura > LimiteDeTemperatura)\n'))

# ---------------------------------------------------------------- o que será gerado
PROGRAMAS = {
    ALUNO / 'AT01_MetodoLongeDaFicha': AT01,
    ALUNO / 'Exemplo_MarcarGol': EX_MARCAR,
    ALUNO / 'Exemplo_FazOuResponde': EX_TRES,
    ALUNO / 'Exemplo_Construtor': EX_CONSTRUTOR,
    ALUNO / 'Exemplo_TimeQueSabeFazer': EX_TIME,
    ALUNO / 'Exemplo_GuardarOuCalcular': MOCHILA,
    ALUNO / 'AT03_FichaQueSabeFazer': AT03,
    ALUNO / 'AT04_BatalhaDoCastelo': AT04,
    ALUNO / 'AT06_MaquinaQueNinguemMediu': AT06,
    DOC / 'Demonstracao_QuemTrabalha': DEMO,
    DOC / 'PontoDePartida_Aula1' / 'SA1_CadastroDaOficina': OFICINA,
    GAB / 'Demonstracao_QuemTrabalha_pronta': DEMO_PRONTA,
    GAB / 'AT03_FichaQueSabeFazer_solucao': AT03_P5,
    GAB / 'AT04_BatalhaDoCastelo_solucao': AT04_C,
    GAB / 'AT06_MaquinaQueNinguemMediu_solucao': AT06_PRONTA,
    GAB / 'SA1_CadastroDaOficina_aula02': OFICINA_2,
}
EX_CONS = lambda *p: troca(EX_CONSTRUTOR, *p)
VARIANTES = {
    'Historia_status_sem_acento': troca(OFICINA, ('prensa05.Status = "Em manutenção";', 'prensa05.Status = "Em manutencao";')),
    'AT01_engano_na_terceira': AT01_ENGANO, 'AT01_esqueceu_de_guardar': AT01_ESQUECEU_DE_GUARDAR, 'Exemplo_AvisoGuardado': MOCHILA_GUARDADA,
    'AT03_passo1': AT03_P1, 'AT03_passo2': AT03_P2, 'AT03_passo3': AT03_P3, 'AT03_passo4': AT03_P4,
    'AT04_parteB': AT04_B, 'AT05_parteB': PARTE_B, 'AT05_teste_da_fronteira': TESTE_C, 'AT05_parteC': PARTE_C,
    'AT05_so_a_manutencao': troca(OFICINA_2, ('prensa05.VoltarAOperar();\n', '')),
    'ERRO_sem_parenteses': troca(AT03_P1, ('ana.MarcarGol();', 'ana.MarcarGol;')),
    'ERRO_sem_dizer_de_quem': troca(AT03_P1, ('ana.MarcarGol();', 'MarcarGol();')),
    'ERRO_no_modelo_e_nao_na_ficha': troca(AT03_P1, ('ana.MarcarGol();', 'Jogador.MarcarGol();')),
    'ERRO_metodo_sem_public': troca(AT03_P1, ('    public void MarcarGol()', '    void MarcarGol()')),
    'ERRO_metodo_fora_da_classe': troca(AT03, ('ana.Gols = ana.Gols + 1;   // gol da Ana\n', 'ana.MarcarGol();\n'), (JOGADOR, JOGADOR.rstrip() + '\n\n' + MARCAR)),
    'ERRO_metodo_dentro_do_metodo': troca(AT03_P3, (MARCAR + '\n' + APRESENTAR, MARCAR.rstrip()[:-1].rstrip() + '\n\n' + APRESENTAR + '    }\n')),
    'ERRO_void_com_resposta': troca(AT03_P3, ('public string Apresentar()', 'public void Apresentar()')),
    'ERRO_guardar_resposta_de_void': troca(AT03_P1, ('ana.MarcarGol();', 'int gols = ana.MarcarGol();')),
    'ERRO_sem_return': troca(AT03_P3, ('return $"{Camisa}', 'string linha = $"{Camisa}')),
    'ERRO_return_so_no_if': troca(AT04_C, ('        else\n        {\n            return "fora de combate";\n        }\n', '')),
    'ERRO_mostrar_o_metodo_sem_parenteses': troca(AT03_P3, ('Console.WriteLine(ana.Apresentar());', 'Console.WriteLine(ana.Apresentar);')),
    'ERRO_resposta_jogada_fora': troca(AT03_P3, (_DIZ, 'ana.Apresentar();\nbia.Apresentar();\n')),
    'ERRO_camisa_sem_o_numero': troca(AT03_P4, ('bia.TrocarCamisa(7);', 'bia.TrocarCamisa();')),
    'ERRO_camisa_com_aspas': troca(AT03_P4, ('bia.TrocarCamisa(7);', 'bia.TrocarCamisa("7");')),
    'ERRO_trocar_camisa_invertido': troca(AT03_P4, ('Camisa = nova;', 'nova = Camisa;')),
    'ERRO_construtor_falta_um_dado': EX_CONS(('new Jogador("Bia", 4, 3)', 'new Jogador("Bia", 4)')),
    'ERRO_new_vazio_depois_do_construtor': EX_CONS(('new Jogador("Bia", 4, 3)', 'new Jogador()')),
    'ERRO_construtor_sem_new': EX_CONS(('Jogador bia = new Jogador(', 'Jogador bia = Jogador(')),
    'ERRO_construtor_ordem_do_texto': EX_CONS(('new Jogador("Bia", 4, 3)', 'new Jogador(4, "Bia", 3)')),
    'ERRO_construtor_numeros_trocados': EX_CONS(('new Jogador("Bia", 4, 3)', 'new Jogador("Bia", 3, 4)')),
    'ERRO_construtor_com_void': EX_CONS(('    public Jogador(string', '    public void Jogador(string')),
    'ERRO_construtor_com_outro_nome': EX_CONS(('    public Jogador(string', '    public Jogadora(string')),
    'ERRO_construtor_sem_public': EX_CONS(('    public Jogador(string', '    Jogador(string')),
    'ERRO_construtor_invertido': EX_CONS(('Nome = nome;', 'nome = Nome;'), ('Camisa = camisa;', 'camisa = Camisa;'), ('Gols = gols;', 'gols = Gols;')),
    'ERRO_construtor_esqueceu_um_campo': EX_CONS(('        Gols = gols;\n', '')),
    'ERRO_construtor_maiusculas_iguais': EX_CONS(('Camisa = camisa;', 'Camisa = Camisa;')),
    'ERRO_construtor_minusculas_iguais': EX_CONS(('Camisa = camisa;', 'camisa = camisa;')),
    'ERRO_sem_a_barreira_do_zero': troca(AT04_C, ('\n        if (Vida < 0)\n        {\n            Vida = 0;\n        }\n', '')),
    'ERRO_fronteira_maior_ou_igual': troca(TESTE_C, ('UltimaLeitura > LimiteDeTemperatura', 'UltimaLeitura >= LimiteDeTemperatura')),
    'ERRO_limite_e_ano_trocados': troca(OFICINA_2, ('"PRENSA-08", 70, 2012', '"PRENSA-08", 2012, 70')),
    'ERRO_leitura_depois_da_tabela': troca(OFICINA_2, ('prensa08.RegistrarLeitura(90);\n', ''), ('Console.WriteLine($"Em manutenção: {emManutencao}");\n', 'Console.WriteLine($"Em manutenção: {emManutencao}");\nprensa08.RegistrarLeitura(90);\n')),
    'ERRO_construtor_sem_status': troca(OFICINA_2, ('        Ano = ano;\n        Status = "Operando";\n', '        Ano = ano;\n')),
    'ERRO_ficha_antiga_ainda_la': troca(PARTE_B, ('Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);\n', ficha('Maquina', 'prensa08', [('Nome', 'PRENSA-08'), ('LimiteDeTemperatura', 70), ('Ano', 2012)]))),
    'AULA3_valor_absurdo': troca(OFICINA_2, ('\n// as notícias do dia\n', '\nprensa02.LimiteDeTemperatura = -300;\nprensa02.Status = "Batata";\n\n// as notícias do dia\n')),
}
_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # o programa das perguntas finais do Material Teórico, lido do próprio texto
    VARIANTES['MT18_verificacao'] = _MT.read_text(encoding='utf-8').split('\n## 18.')[1].split('```csharp\n')[1].split('```')[0]
MSG_1 = 'Construtor da classe Maquina: nenhuma ficha nasce em branco'
MSG_2 = 'Maquina registra leitura, calcula a situação e muda o status'
SOLUCAO = 'SA1_CadastroDaOficina'


def roteiro_git():
    """O repositório da SA1: os dois commits da Aula 1 e os dois de hoje."""
    proj = BUILD / 'BE' / SOLUCAO
    base.escrever(proj, OFICINA_ANTIGA)
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj, como a primeira execução
    r = c9.RoteiroFixo('AT05', proj)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    for codigo, msg in ((None, MSG_A1), (OFICINA, MSG_A2), (PARTE_B, MSG_1), (OFICINA_2, MSG_2)):
        if codigo:
            (proj / 'Program.cs').write_text(_AUTORA(codigo), encoding='utf-8-sig')
        r.git('status')
        r.git('add', '.')
        r.git('commit', '-m', msg)
    r.git('log', '--oneline')
    r.git('status')
    return r.passos


if __name__ == '__main__':
    base.gerar(AULA, PROGRAMAS)
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        base.testar(BUILD, {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}, roteiro_git, sys.argv[2:])
