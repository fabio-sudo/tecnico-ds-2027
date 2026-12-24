# -*- coding: utf-8 -*-
"""Gera os programas e os arquivos da Aula 20 de LOG (parecer técnico, recuperação e fechamento da UC) e testa tudo.

São quatro conjuntos: o resto do parecer do trio (partes 4 a 6, a capa e o acordo de trabalho), o desafio complementar "Campeonato da
escola", com uma fase para cada situação de aprendizagem, a recuperação da SA4 (o conflito do estoque da cantina, num arquivo que o
Git clona, e a nota do lanche para revisar) e os gabaritos.

Uso: python codigo_a020.py            gera os arquivos
     python codigo_a020.py testar     compila e executa tudo em build/a020 e repete o caminho do trio com três computadores
"""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a014 as c14
import codigo_a015 as c15
import codigo_a018 as c18
import codigo_a019 as c19
from codigo_a008 import troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_020'
ALUNO, DOC, AVA = AULA / 'Codigo_Fonte', AULA / 'Material_do_Docente', AULA / 'Avaliacao'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a020'

# ---------------------------------------------------------------- AT06 — o campeonato da escola: quatro fases, uma para cada SA
JOGOS = 'jogos.csv'
CSV = """mandante;gols;visitante;gols
Falcões;2;Tubarões;1
Lobos;0;Corujas;0
Falcões;1;Lobos;1
Tubarões;3;Corujas;2
Corujas;1;Falcões;2
Tubarões;0;Lobos;1
"""
PONTOS = {'Corujas': 1, 'Falcões': 7, 'Lobos': 5, 'Tubarões': 3}
_F1 = """double Aproveitamento(int pontos, int jogos)
{
    return 0;
}
"""
_F2 = """int PontosDoJogo(int golsFeitos, int golsSofridos)
{
    return 0;
}
"""
_F3 = """int PontosDoTime(string time)
{
    return 0;
}
"""
CAMPEONATO = f"""// Campeonato da escola: quatro fases, uma para cada situação de aprendizagem. Times e jogos fictícios.

const int PontosDaVitoria = 3;
const int PontosDoEmpate = 1;
const int JogosPorTime = 3;

string[] times = {{ "Corujas", "Falcões", "Lobos", "Tubarões" }};
string[] linhas = File.ReadAllLines("{JOGOS}");   // a linha 0 é o cabeçalho

Console.WriteLine("CAMPEONATO DA ESCOLA");
ConferirFases();
MostrarTabela();

// ---------- As suas fases ----------

// FASE 1 (SA1, contas): pontos feitos ÷ pontos possíveis × 100. Cada jogo vale PontosDaVitoria.
// Exemplo: 4 pontos em 3 jogos. Possíveis: 9. Aproveitamento: 44,4.
{_F1}
// FASE 2 (SA2, decisão): quantos pontos o time ganha num jogo? Vitória, empate ou derrota.
{_F2}
// FASE 3 (SA3, laço e arquivo): some os pontos do time em todos os jogos.
// campos[0] e campos[1]: o mandante e os gols dele. campos[2] e campos[3]: o visitante e os gols dele.
{_F3}
// ---------- Daqui para baixo já vem pronto ----------

void ConferirFases()
{{
    double teste = Aproveitamento(4, 3);
    MostrarFase("1 - aproveitamento", Aproveitamento(9, 3) == 100 && teste > 44.4 && teste < 44.5);
    MostrarFase("2 - pontos de um jogo", PontosDoJogo(2, 1) == 3 && PontosDoJogo(0, 0) == 1 && PontosDoJogo(1, 4) == 0);
    MostrarFase("3 - pontos do time", PontosDoTime("Falcões") == 7 && PontosDoTime("Corujas") == 1);
}}

void MostrarFase(string nome, bool certa)
{{
    string resultado = "ainda não";

    if (certa)
    {{
        resultado = "confere";
    }}

    Console.WriteLine($"Fase {{nome}}: {{resultado}}");
}}

void MostrarTabela()
{{
    Console.WriteLine("Time        Pontos  Aproveitamento");

    for (int i = 0; i < times.Length; i++)
    {{
        int pontos = PontosDoTime(times[i]);
        double aproveitamento = Aproveitamento(pontos, JogosPorTime);
        Console.WriteLine($"{{times[i],-10}}  {{pontos,6}}  {{aproveitamento,12:F1}} %");
    }}
}}
"""
F1 = _F1.replace('    return 0;', """    int possiveis = jogos * PontosDaVitoria;
    return pontos * 100.0 / possiveis;""")
F2 = _F2.replace('    return 0;', """    if (golsFeitos > golsSofridos)
    {
        return PontosDaVitoria;
    }

    if (golsFeitos == golsSofridos)
    {
        return PontosDoEmpate;
    }

    return 0;""")
F3 = _F3.replace('    return 0;', """    int pontos = 0;   // acumulador

    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');
        int golsMandante = Convert.ToInt32(campos[1]);
        int golsVisitante = Convert.ToInt32(campos[3]);

        if (campos[0] == time)
        {
            pontos = pontos + PontosDoJogo(golsMandante, golsVisitante);
        }

        if (campos[2] == time)
        {
            pontos = pontos + PontosDoJogo(golsVisitante, golsMandante);
        }
    }

    return pontos;""")
F4 = """void MostrarLider()
{
    string lider = times[0];
    int maior = PontosDoTime(times[0]);

    for (int i = 1; i < times.Length; i++)
    {
        int pontos = PontosDoTime(times[i]);

        if (pontos > maior)
        {
            maior = pontos;
            lider = times[i];
        }
    }

    Console.WriteLine($"Líder: {lider}, com {maior} pontos");
}
"""
_CHAMA, _PRONTO = 'ConferirFases();\nMostrarTabela();\n', '// ---------- Daqui para baixo já vem pronto ----------\n'
ATE = {1: troca(CAMPEONATO, (_F1, F1)), 2: troca(CAMPEONATO, (_F1, F1), (_F2, F2)), 3: troca(CAMPEONATO, (_F1, F1), (_F2, F2), (_F3, F3))}
CAMPEAO = troca(ATE[3], (_CHAMA, _CHAMA + 'MostrarLider();\n'),
                (_PRONTO, '// FASE 4 (SA4, branch): quem está na frente?\n' + F4 + '\n' + _PRONTO))
MSG_FASE = {0: 'Campeonato: ponto de partida', 1: 'Calcula o aproveitamento', 2: 'Calcula os pontos de um jogo', 3: 'Soma os pontos do time', 4: 'Mostra o líder'}
# o que cada erro mais provável mostra na tela
ERROS_AT06 = {
    'Divisao_inteira': troca(ATE[3], ('pontos * 100.0 / possiveis', 'pontos / possiveis * 100')),
    'Empate_esquecido': troca(ATE[3], ("""    if (golsFeitos == golsSofridos)
    {
        return PontosDoEmpate;
    }

""", '')),
    'Maior_ou_igual': troca(ATE[3], ('if (golsFeitos > golsSofridos)', 'if (golsFeitos >= golsSofridos)')),
    'So_o_mandante': troca(ATE[3], ("""        if (campos[2] == time)
        {
            pontos = pontos + PontosDoJogo(golsVisitante, golsMandante);
        }
""", ''), ("""        }

    }""", """        }
    }""")),
    'Comeca_no_cabecalho': troca(ATE[3], ('for (int i = 1; i < linhas.Length; i++)', 'for (int i = 0; i < linhas.Length; i++)')),
    'Visitante_trocado': troca(ATE[3], ('PontosDoJogo(golsVisitante, golsMandante)', 'PontosDoJogo(golsMandante, golsVisitante)'))}

# ---------------------------------------------------------------- recuperação da SA4: o estoque da cantina (CR02)
_LIM = 'const int LimiteParaRepor = 10;   // copos\n'
_NORMAL = '    return "normal";\n'
ESTOQUE = f"""// Estoque da cantina do time: quando pedir mais copos de açaí. Dados fictícios.

{_LIM}
int[] copos = {{ 4, 10, 11, 20, 21 }};

for (int i = 0; i < copos.Length; i++)
{{
    Console.WriteLine($"{{copos[i]}} copos: {{Avisar(copos[i])}}");
}}

// ---------- Métodos ----------

string Avisar(int quantidade)
{{
    if (quantidade <= LimiteParaRepor)
    {{
        return "REPOR";
    }}

{_NORMAL}}}
"""
_LIM2 = 'const int LimiteParaPedir = 20;   // copos\n'
_PEDIR = """    if (quantidade <= LimiteParaPedir)
    {
        return "PEDIR";
    }

"""
_OK = '    return "OK";\n'
ESTOQUE_PEDIR = troca(ESTOQUE, (_LIM, _LIM + _LIM2), (_NORMAL, _PEDIR + _NORMAL))
ESTOQUE_OK = troca(ESTOQUE, (_NORMAL, _OK))
ESTOQUE_JUNTO = troca(ESTOQUE, (_LIM, _LIM + _LIM2), (_NORMAL, _PEDIR + _OK))
ESTOQUE_ERROS = {'Estoque_so_a_minha': troca(ESTOQUE, (_LIM, _LIM + _LIM2), (_NORMAL, _OK)), 'Estoque_so_a_dela': ESTOQUE_PEDIR,
                 'Estoque_pedir_primeiro': troca(ESTOQUE_JUNTO, (_PEDIR, ''), ('    if (quantidade <= LimiteParaRepor)\n', _PEDIR + '    if (quantidade <= LimiteParaRepor)\n'))}
ESTOQUE_README = """# Estoque da cantina do time

Mostra se já é hora de pedir mais copos de açaí. Time e dados fictícios.

| Palavra | Quando aparece |
|---|---|
| REPOR | até 10 copos |
| PEDIR | de 11 a 20 copos |
| OK | mais de 20 copos |
"""
RAMO_OK, MSG_PEDIR, MSG_OK, MSG_ESTOQUE = 'aviso-ok', 'Avisa a hora de pedir', 'Mostra OK no lugar de normal', 'Junta a main: PEDIR e OK'
PACOTE = 'estoque_da_cantina.bundle'

# ---------------------------------------------------------------- recuperação da SA4: a nota do lanche, para revisar (CR04)
NOTA = """// A conta do açaí depois do treino.
int a = 3;
int b = 1;

double x = a * 8.40;
if (x >= 20)
{
    x = x * 0.9;
}
Console.WriteLine($"Nina: R$ {x:F2}");

double y = b * 8.40;
if (y >= 20)
{
    y = y * 0.9;
}
Console.WriteLine($"Leo: R$ {y:F2}");
"""
NOTA_LIMPA = """// A conta do açaí depois do treino.
const double PrecoDoAcai = 8.40;
const double ValorParaDesconto = 20;
const double ParteAPagar = 0.9;   // 10 % de desconto

int coposDaNina = 3;
int coposDoLeo = 1;

Console.WriteLine($"Nina: R$ {TotalComDesconto(coposDaNina):F2}");
Console.WriteLine($"Leo: R$ {TotalComDesconto(coposDoLeo):F2}");

double TotalComDesconto(int copos)
{
    double total = copos * PrecoDoAcai;

    if (total >= ValorParaDesconto)
    {
        total = total * ParteAPagar;
    }

    return total;
}
"""

PROGRAMAS = {ALUNO / 'AT06_Campeonato': (CAMPEONATO, {JOGOS: CSV}), GAB / 'AT06_Campeonato_solucao': (CAMPEAO, {JOGOS: CSV}),
             GAB / 'Recuperacao_Estoque_resolvido': (ESTOQUE_JUNTO, {}), GAB / 'Recuperacao_NotaDoLanche_limpa': (NOTA_LIMPA, {})}
VARIANTES = {**{f'AT06_fase_{n}': (c, {JOGOS: CSV}) for n, c in ATE.items()}, **{f'AT06_{n}': (c, {JOGOS: CSV}) for n, c in ERROS_AT06.items()},
             'Estoque': (ESTOQUE, {}), 'Estoque_ok': (ESTOQUE_OK, {}), **{n: (c, {}) for n, c in ESTOQUE_ERROS.items()}, 'Nota': (NOTA, {})}

# ---------------------------------------------------------------- o parecer: as partes de hoje, com as frases começadas
PARECER = {
    'README.md': """# Parecer técnico: a semana perdida

(Pessoa 3. Esta é a capa. O site mostra este texto quando alguém abre a pasta.)

- **Para:** a direção da Metalúrgica Horizonte (empresa fictícia)
- **De:** ...
- **Data:** ...

## Em uma frase

Recomendamos ..., porque ...

## As partes

1. [O que aconteceu](1_o_que_aconteceu.md)
2. [O que a empresa mudou](2_o_que_a_empresa_mudou.md)
3. [O que nós vivemos](3_o_que_nos_vivemos.md)
4. [Os três serviços](4_comparacao.md)
5. [A nossa recomendação](5_recomendacao.md)
6. [Fontes](6_fontes.md)
""",
    '4_comparacao.md': """# 4. Os três serviços

(Pessoa 1. Passe a parte 4 do Quadro para a tabela. O número entre colchetes é o da fonte, na parte 6.)

| Critério | GitHub | Bitbucket | Azure Repos |
|---|---|---|---|
| Pessoas no plano gratuito, com repositório privado | ... [1] | ... [2] | ... [3] |
| Como é a revisão | ... | ... | ... |
| Com que ferramentas combina | ... | ... | ... |
| O que o nosso cenário pede: ... | ... | ... | ... |

## O que os três têm em comum

...

## A diferença que mais importa para a empresa

...
""",
    '5_recomendacao.md': """# 5. A nossa recomendação

(Pessoa 2. De 6 a 10 linhas. Use a parte 5 do Quadro.)

## O que a empresa precisa

A empresa ...

## O que recomendamos

Recomendamos o ...

1. Porque, segundo a fonte [...], ...
2. Porque ...

## O que a empresa perde com esta escolha

...

## O que nos faria mudar de ideia

Se ..., a resposta muda, porque ...
""",
    '6_fontes.md': """# 6. Fontes

(Pessoa 3. Uma linha para cada página. Abra cada endereço hoje e confira se o dado continua igual.)

| Nº | Serviço | Título da página | Endereço | Acesso em |
|---|---|---|---|---|
| 1 | GitHub | ... | ... | ... |
| 2 | Bitbucket | ... | ... | ... |
| 3 | Azure Repos | ... | ... | ... |

## O que conferimos hoje

...
"""}
LEIA = """O RESTO DO PARECER TÉCNICO

Cada pessoa continua na MESMA branch da Aula 19 e copia só os arquivos dela para a pasta parecer do repositório.

  Pessoa 1, branch parecer-1: 4_comparacao.md           (use o Quadro de análise da Aula 17, parte 4)
  Pessoa 2, branch parecer-2: 5_recomendacao.md         (use o Quadro, parte 5)
  Pessoa 3, branch parecer-3: 6_fontes.md e README.md   (use o Quadro, parte 6, e o navegador)

Troque as reticências e apague as linhas entre parênteses.

O acordo_de_trabalho.md fica para a Atividade 5. Ele vai para a pasta principal do repositório, e não para a pasta parecer.
"""
ACORDO = """# Acordo de trabalho da equipe

(Escrevam juntos. Cada combinado diz quem faz, o que faz e até quando.)

1. Antes de mudar o programa: ...
2. Quando alguém pede revisão: ...
3. No comentário da revisão: ...
4. Quando der conflito: ...
5. Numa urgência: ...

Vamos reler este acordo em: ...

Para assinar, cada pessoa comenta no pull request: "Li e concordo."
"""

# ---------------------------------------------------------------- um parecer completo, para o docente (carta 1 da Aula 17: a equipe vai crescer)
EXEMPLO = {
    'README.md': """# Parecer técnico: a semana perdida

- **Para:** a direção da Metalúrgica Horizonte (empresa fictícia)
- **De:** Ana Souza, Bruno Lima e Carla Dias (nomes fictícios)
- **Data:** a da aula

## Em uma frase

Recomendamos o GitHub, porque sete pessoas trabalham num repositório privado sem pagar, e um acordo escrito sobre a revisão, porque o plano gratuito não a obriga.

## As partes

1. [O que aconteceu](1_o_que_aconteceu.md)
2. [O que a empresa mudou](2_o_que_a_empresa_mudou.md)
3. [O que nós vivemos](3_o_que_nos_vivemos.md)
4. [Os três serviços](4_comparacao.md)
5. [A nossa recomendação](5_recomendacao.md)
6. [Fontes](6_fontes.md)
""",
    '1_o_que_aconteceu.md': """# 1. O que aconteceu

## Os fatos

Na segunda-feira, a equipe corrigiu a leitura do arquivo. Na quarta, incluiu a prensa P-09. Na quinta, o limite do alerta passou de 80 para 70 °C. Na sexta, uma cópia da semana anterior foi colocada por cima do programa da linha. As três correções sumiram.

## As causas

- Causa técnica: não havia um lugar único para a versão que vale, nem histórico das mudanças.
- Causa de combinação entre as pessoas: ninguém avisava antes de mudar o programa da linha.

## O prejuízo

De sábado a quarta, o painel quase não avisou. Na quarta, a prensa P-07 parou por aquecimento, e a linha ficou seis horas parada.
""",
    '2_o_que_a_empresa_mudou.md': """# 2. O que a empresa mudou

## As três medidas

1. O código foi para um repositório privado, na nuvem.
2. Cada mudança passou a ser feita numa branch, com pull request.
3. Outra pessoa revisa antes de a mudança entrar.

## O resultado

Em três meses, nenhuma correção se perdeu. A revisão achou um limite de 700 no lugar de 70. No começo, a aprovação demorava dois dias.

## A nossa opinião

Concordamos com a revisão, porque ela pegou um erro antes de ele chegar à linha.
Mudaríamos o começo, porque o acordo da equipe só veio no terceiro mês.
""",
    '3_o_que_nos_vivemos.md': """# 3. O que nós vivemos

## O que fizemos

Em duas aulas, abrimos 6 pull requests e juntamos os 6. Todos foram revisados por um colega.

## O conflito

Duas pessoas mudaram o método Classificar no mesmo dia. O GitHub não deixou juntar.
Resolvemos assim: lemos os dois lados, escrevemos uma versão com as duas mudanças e conferimos cinco casos de teste.

## O que aprendemos para a equipe

- Mudanças pequenas são mais fáceis de juntar.
- Compilar não basta: é preciso testar depois de juntar.
""",
    '4_comparacao.md': """# 4. Os três serviços

| Critério | GitHub | Bitbucket | Azure Repos |
|---|---|---|---|
| Pessoas no plano gratuito, com repositório privado | Sem limite de colaboradores [1] | Até 5 [2] | As 5 primeiras [3] |
| Como é a revisão | Pull request: discute, examina e aprova [4] | Pull request: comenta e aprova [5] | Pull request: comenta e vota [6] |
| Com que ferramentas combina | Tarefas e testes no próprio site [7] | Jira, da mesma empresa [8] | Azure Boards e Pipelines [9] |
| O que o nosso cenário pede: 7 pessoas sem pagar | Sim [1] | Não: paga a partir da sexta [2] | Não: paga a partir da sexta [3] |

## O que os três têm em comum

Os três guardam repositórios Git, têm repositório privado no plano gratuito e trabalham com pull request.

## A diferença que mais importa para a empresa

O número de pessoas. A equipe vai ter sete, e só um dos três aceita sete sem pagar.
""",
    '5_recomendacao.md': """# 5. A nossa recomendação

## O que a empresa precisa

A empresa vai passar de três para sete pessoas, quer o código privado e não pode gastar no primeiro ano.

## O que recomendamos

Recomendamos o GitHub.

1. Porque, segundo a fonte [1], o plano gratuito não limita o número de colaboradores em repositórios privados.
2. Porque nós já fizemos nele o caminho completo: branch, revisão, conflito e junção.

## O que a empresa perde com esta escolha

No plano gratuito, o site não obriga a revisão num repositório privado [1]. A regra precisa estar escrita no acordo da equipe.

## O que nos faria mudar de ideia

Se a equipe ficasse com até cinco pessoas e usasse o Jira, a resposta mudaria, porque o Bitbucket é da mesma empresa do Jira [8].
"""}
_URL = {1: ('GitHub', 'Planos do GitHub', 'https://docs.github.com/pt/get-started/learning-about-github/githubs-plans'),
        2: ('Bitbucket', 'Precificação do Bitbucket', 'https://www.atlassian.com/br/software/bitbucket/pricing'),
        3: ('Azure Repos', 'Perguntas frequentes sobre cobrança', 'https://learn.microsoft.com/pt-br/azure/devops/organizations/billing/billing-faq?view=azure-devops'),
        4: ('GitHub', 'Solicitações de pull', 'https://docs.github.com/pt/pull-requests/reference/pull-requests'),
        5: ('Bitbucket', 'Use pull requests for code review', 'https://support.atlassian.com/bitbucket-cloud/docs/use-pull-requests-for-code-review/'),
        6: ('Azure Repos', 'Sobre solicitações de pull e permissões', 'https://learn.microsoft.com/pt-br/azure/devops/repos/git/about-pull-requests?view=azure-devops'),
        7: ('GitHub', 'O que é o GitHub?', 'https://docs.github.com/pt/get-started/start-your-journey/what-is-github'),
        8: ('Bitbucket', 'Página inicial do Bitbucket', 'https://www.atlassian.com/br/software/bitbucket'),
        9: ('Azure Repos', 'O que é o Azure DevOps?', 'https://learn.microsoft.com/pt-br/azure/devops/user-guide/what-is-azure-devops?view=azure-devops')}
ACESSO = '24/12/2026'
EXEMPLO['6_fontes.md'] = ('# 6. Fontes\n\n| Nº | Serviço | Título da página | Endereço | Acesso em |\n|---|---|---|---|---|\n'
                          + ''.join(f'| {n} | {s} | {t} | <{u}> | {ACESSO} |\n' for n, (s, t, u) in _URL.items())
                          + '\n## O que conferimos hoje\n\nAbrimos as páginas 1, 2 e 3. Os números continuam os mesmos do Quadro da Aula 17.\n')
EXEMPLO_ACORDO = """# Acordo de trabalho da equipe

1. Antes de mudar o programa: quem vai mudar atualiza a main e avisa no grupo em que método vai mexer.
2. Quando alguém pede revisão: outra pessoa responde até o fim do dia seguinte.
3. No comentário da revisão: quem revisa diz o que viu, por que e uma sugestão. Fala do código, e não da pessoa.
4. Quando der conflito: as duas pessoas que mudaram a linha resolvem juntas, no mesmo dia, e executam os casos de teste.
5. Numa urgência: quem está no turno muda, testa e avisa. A revisão é feita no dia seguinte.

Vamos reler este acordo em: três meses.

Para assinar, cada pessoa comenta no pull request: "Li e concordo."
"""
DE_QUEM = {1: ('4_comparacao.md',), 2: ('5_recomendacao.md',), 3: ('6_fontes.md', 'README.md')}
MSG_PARECER = {1: 'Parecer: compara os três serviços', 2: 'Parecer: recomenda um serviço', 3: 'Parecer: fontes e capa'}


def soltos():
    d = {ALUNO / 'parecer' / f: t for f, t in PARECER.items()}
    d.update({ALUNO / 'parecer' / 'leia_primeiro.txt': LEIA, ALUNO / 'acordo_de_trabalho.md': ACORDO})
    d.update({DOC / 'Gabaritos' / 'Parecer_Exemplo' / f: t for f, t in EXEMPLO.items()})
    d[DOC / 'Gabaritos' / 'Parecer_Exemplo' / 'acordo_de_trabalho.md'] = EXEMPLO_ACORDO
    return d


def pacote(destino):
    """O repositório do estoque, com as duas branches, num arquivo só. O aluno abre com git clone, sem internet e sem script."""
    p = BUILD.parent / 'a020_pacote' / 'estoque-da-cantina'
    c5._apagar(p)
    (p / 'Estoque').mkdir(parents=True)
    grava = lambda c: (p / 'Estoque' / 'Program.cs').write_text(c, encoding='utf-8-sig', newline='\r\n')
    ana, bruno = ('Ana Souza', 'ana.souza@example.com'), ('Bruno Lima', 'bruno.lima@example.com')
    c14.c13.escrever(p / 'Estoque', ESTOQUE, {}, False)
    grava(ESTOQUE)
    (p / 'README.md').write_text(ESTOQUE_README, encoding='utf-8')
    c5.gitignore_dotnet(p)
    c5.git(p, 'init', '-q', '-b', 'main')

    def commit(quem, data, msg):
        c5.git(p, 'add', '.', env=c5.ambiente_git(quem, data))
        c5.git(p, 'commit', '-q', '-m', msg, env=c5.ambiente_git(quem, data))
    commit(ana, '2027-06-14T08:00:00-03:00', 'Estoque da cantina')
    c5.git(p, 'switch', '-q', '-c', RAMO_OK)
    grava(ESTOQUE_OK)
    commit(bruno, '2027-06-14T09:00:00-03:00', MSG_OK)
    c5.git(p, 'switch', '-q', 'main')
    grava(ESTOQUE_PEDIR)
    commit(ana, '2027-06-14T10:00:00-03:00', MSG_PEDIR)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.unlink(missing_ok=True)
    c5.git(p, 'bundle', 'create', str(destino), 'HEAD', 'main', RAMO_OK)


def gerar():
    for pasta, (codigo, arquivos) in PROGRAMAS.items():
        c14.c13.escrever(pasta, codigo, arquivos, False)
        print('projeto:', pasta.relative_to(AULA))
    for f, texto in soltos().items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding='utf-8')
        print('arquivo:', f.relative_to(AULA))
    pacote(AVA / 'Recuperacao_SA4' / PACOTE)
    print('pacote:', PACOTE, (AVA / 'Recuperacao_SA4' / PACOTE).stat().st_size, 'bytes')


# ---------------------------------------------------------------- testes do Git
def trio():
    """AT02, AT03 e AT05 com três computadores: começa onde a Aula 19 terminou, com as três branches do parecer na nuvem."""
    c19.BUILD = BUILD / 'aula19'
    c19.tres_computadores()
    base = c19.BUILD / 'tres'
    s, url = base / 'site', ((str(base / 'nuvem.git'), f'https://github.com/{c15.USUARIO}/{c19.REPO}.git'), ((base / 'nuvem.git').as_posix(), f'https://github.com/{c15.USUARIO}/{c19.REPO}.git'))
    c5.git(s, 'reset', '-q', '--hard', 'origin/main')     # o teste da Aula 19 junta o rascunho só nesta cópia; aqui ela volta ao que está na nuvem
    r = {n: c18.roteiro(f'p{n}', base / f'p{n}', *url) for n in (1, 2, 3)}
    juntar = lambda ramo, n: (c5.git(s, 'fetch', '-q'), c5.git(s, '-c', 'user.name=Site', '-c', 'user.email=site@example.com', 'merge', '--no-ff', '-m', f'Merge pull request #{n} from {c15.USUARIO}/{ramo}', f'origin/{ramo}'), c5.git(s, 'push', '-q'))
    rascunho = dict(zip((1, 2, 3), c19.PARECER))
    for n in r:
        r[n].git('switch', 'main')
        r[n].git('pull')
        r[n].git('switch', f'parecer-{n}')
        pasta = base / f'p{n}' / 'parecer'
        for f in (rascunho[n], *DE_QUEM[n]):
            (pasta / f).write_text(EXEMPLO[f], encoding='utf-8')
        r[n].git('status')
        r[n].git('add', '.')
        r[n].git('commit', '-m', MSG_PARECER[n])
        r[n].git('push')
    # AT03, Parte C: a correção depois da revisão, na mesma branch
    f = base / 'p2' / 'parecer' / '5_recomendacao.md'
    f.write_text(f.read_text(encoding='utf-8').replace('Recomendamos o GitHub.', 'Recomendamos o **GitHub**.'), encoding='utf-8')
    r[2].git('add', '.')
    r[2].git('commit', '-m', 'Revisão: destaca o serviço recomendado')
    r[2].git('push')
    for n in r:                                         # arquivos diferentes: em qualquer ordem, sem conflito
        juntar(f'parecer-{n}', 6 + n)
    for n in r:
        r[n].git('switch', 'main')
        r[n].git('pull')
        r[n].git('branch', '-d', f'parecer-{n}')
        assert sorted(x.name for x in (base / f'p{n}' / 'parecer').iterdir()) == sorted(EXEMPLO)
    # AT05: o acordo, digitado por uma pessoa e assinado no pull request
    r[2].git('switch', '-c', 'acordo')
    (base / 'p2' / 'acordo_de_trabalho.md').write_text(EXEMPLO_ACORDO, encoding='utf-8')
    r[2].git('add', '.')
    r[2].git('commit', '-m', 'Acordo de trabalho da equipe')
    r[2].git('push', '-u', 'origin', 'acordo')
    juntar('acordo', 10)
    for n in r:
        r[n].git('switch', 'main')
        r[n].git('pull')
        assert (base / f'p{n}' / 'acordo_de_trabalho.md').exists()
    r[1].git('log', '--oneline', '--graph', '-12')
    return {f'pessoa_{n}': r[n].passos for n in r}


def casos_da_branch():
    """AT02: a branch que só está na nuvem, a que nunca existiu, o -c por engano e o grupo de quatro (a parte 4 da Aula 19 vira a 6)."""
    b = BUILD / 'casos'
    b.mkdir(parents=True)
    nuvem = b / 'nuvem.git'
    c5.git(b, 'init', '-q', '--bare', '-b', 'main', str(nuvem))
    url = ((str(nuvem), f'https://github.com/{c15.USUARIO}/{c19.REPO}.git'), (nuvem.as_posix(), f'https://github.com/{c15.USUARIO}/{c19.REPO}.git'))
    a = c18.roteiro('casos_a', b / 'a', *url)
    c5.git(b, 'clone', '-q', str(nuvem), 'a')
    c18.quem(a, 'Ana Souza', 'ana.souza@example.com')
    (b / 'a' / 'README.md').write_text('Monitor\n', encoding='utf-8')
    a.git('switch', '-c', 'main', checar=False)
    a.git('add', '.')
    a.git('commit', '-m', 'Partida')
    a.git('push', '-u', 'origin', 'main')
    for nome, f in (('parecer-1', '1_o_que_aconteceu.md'), ('parecer-4', '4_fontes.md')):
        a.git('switch', '-c', nome, 'main')
        (b / 'a' / 'parecer').mkdir(exist_ok=True)
        (b / 'a' / 'parecer' / f).write_text('texto\n', encoding='utf-8')
        a.git('add', '.')
        a.git('commit', '-m', 'Rascunho')
        a.git('push', '-u', 'origin', nome)
    c5.git(b, 'clone', '-q', str(nuvem), 'b')
    n = c18.roteiro('casos_b', b / 'b', *url)
    c18.quem(n, 'Bruno Lima', 'bruno.lima@example.com')
    n.git('switch', 'main')
    n.git('pull')
    n.git('switch', 'parecer-1')                       # só está na nuvem: o Git traz
    assert (b / 'b' / 'parecer' / '1_o_que_aconteceu.md').exists()
    n.git('switch', 'parecer-2', checar=False)         # nunca existiu
    n.git('switch', 'main')
    n.git('switch', '-c', 'parecer-2')
    (b / 'b' / 'x.md').write_text('x\n', encoding='utf-8')
    n.git('add', '.')
    n.git('commit', '-m', 'Parecer: recomenda um serviço')
    n.git('push', checar=False)
    n.git('push', '-u', 'origin', 'parecer-2')
    n.git('switch', 'parecer-4')
    n.git('mv', 'parecer/4_fontes.md', 'parecer/6_fontes.md')
    n.git('status')
    n.git('commit', '-m', 'Parecer: fontes')
    n.git('push')
    return n.passos


def recuperacao():
    """CR02: clonar o pacote, encontrar o conflito, resolver e gravar. Tudo no computador do aluno, sem internet."""
    p = BUILD / 'LOG' / 'Aula20'
    p.mkdir(parents=True)
    (p / PACOTE).write_bytes((AVA / 'Recuperacao_SA4' / PACOTE).read_bytes())
    r0 = c18.roteiro('rec0', p, (str(p) + '\\', ''), (p.as_posix() + '/', ''))
    r0.git('clone', PACOTE)
    d = p / 'estoque_da_cantina'
    r = c18.roteiro('rec', d, (str(p) + '\\', ''), (p.as_posix() + '/', ''))
    c18.quem(r, 'Ana Souza', 'ana.souza@example.com')
    r.git('switch', RAMO_OK)
    r.git('merge', 'main', checar=False)
    assert r.passos[-1]['codigo_saida'] == 1
    prog = d / 'Estoque' / 'Program.cs'
    c19._ver(r, prog)
    marcas = prog.read_text(encoding='utf-8-sig')
    prog.write_text(ESTOQUE_JUNTO, encoding='utf-8-sig', newline='\r\n')
    r.git('add', '.')
    r.git('commit', '-m', MSG_ESTOQUE)
    r.git('log', '--oneline', '--graph')
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=d / 'Estoque', capture_output=True, text=True, encoding='utf-8', errors='replace')
    assert b.returncode == 0 and 'warning' not in b.stdout, b.stdout
    assert not r.git('status', '--short').stdout
    return {'passos': r0.passos + r.passos, 'com_marcas': marcas}


def campeonato():
    """AT06: um commit por fase e a quarta fase numa branch."""
    p = BUILD / 'LOG' / 'campeonato' / 'AT06_Campeonato'
    c14.c13.escrever(p, CAMPEONATO, {JOGOS: CSV}, False)
    r = c18.roteiro('at06', p)
    r.git('init')
    r.git('branch', '-M', 'main')
    c5.gitignore_dotnet(p)
    c18.quem(r, 'Ana Souza', 'ana.souza@example.com')
    r.git('add', '.')
    r.git('commit', '-m', MSG_FASE[0])
    for n in (1, 2, 3):
        (p / 'Program.cs').write_text(ATE[n], encoding='utf-8-sig')
        r.git('add', '.')
        r.git('commit', '-m', MSG_FASE[n])
    r.git('switch', '-c', 'mostra-lider')
    (p / 'Program.cs').write_text(CAMPEAO, encoding='utf-8-sig')
    r.git('add', '.')
    r.git('commit', '-m', MSG_FASE[4])
    r.git('switch', 'main')
    r.git('merge', 'mostra-lider')
    r.git('log', '--oneline')
    return r.passos


def testar():
    t0 = time.time()
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    c14.BUILD, c14.CASOS = BUILD, {}
    if BUILD.exists():
        c5._apagar(BUILD)
    BUILD.mkdir(parents=True)
    dados = {'git_versao': c5.git(BUILD, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
             'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    com_aviso = {'Estoque_so_a_minha', 'AT06_Campeonato', 'AT06_fase_1', 'AT06_Empate_esquecido'}   # no ponto de partida, as constantes ainda não são usadas
    with ThreadPoolExecutor(6) as ex:
        provas = {f.__name__: ex.submit(f) for f in (trio, casos_da_branch, recuperacao, campeonato)}
        for n, r in ex.map(c14.um_programa, codigos.items()):
            dados['programas'][n] = r
            e = r['execucoes'][0]
            print(f'--- {n} {r["avisos_erros"]} saída {e["codigo_saida"]}\n{e["tela"]}' + (f'\n{e["erro"]} linha {e["linha_do_erro"]}' if e['erro'] else ''))
            assert r['build_ok'] and bool(r['avisos_erros']) == (n in com_aviso), (n, r['avisos_erros'])
        dados.update({k: f.result() for k, f in provas.items()})
    tela = lambda n: dados['programas'][n]['execucoes'][0]['tela']
    fim = tela('AT06_Campeonato_solucao')
    assert fim.count('confere') == 3 and 'Líder: Falcões, com 7 pontos' in fim and all(f'{t:<10}  {v:>6}' in fim for t, v in PONTOS.items())
    assert [tela(f'AT06_fase_{n}').count('confere') for n in (1, 2, 3)] == [1, 2, 3] and tela('AT06_Campeonato').count('ainda não') == 3
    assert all(tela('AT06_' + n).count('confere') < 3 for n in ERROS_AT06)
    assert [l.split(': ')[1] for l in tela('Recuperacao_Estoque_resolvido').splitlines()] == ['REPOR', 'REPOR', 'PEDIR', 'PEDIR', 'OK']
    assert tela('Nota') == tela('Recuperacao_NotaDoLanche_limpa')
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    for k in ('trio', 'casos_da_branch', 'recuperacao', 'campeonato'):
        for parte, passos in (dados[k].items() if isinstance(dados[k], dict) else ((k, dados[k]),)):
            if isinstance(passos, list):
                print(f'##### {k} {parte}')
                for p in passos:
                    print('>', p['comando'], f'[{p["codigo_saida"]}]\n' + p['saida'])
    print(f'{len(codigos)} programas; {time.time() - t0:.0f} s')


if __name__ == '__main__':
    gerar()
    if sys.argv[1:] == ['testar']:
        testar()
