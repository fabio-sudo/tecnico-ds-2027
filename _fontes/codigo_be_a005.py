# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 5 de Programação Back-End (diagrama de classes no draw.io) e testa tudo.

Sequência: o festival no código e na página (AT01); o gol e quem marcou, em papel (AT02); o quadro de missões da Aula 4, agora no
draw.io (AT03); a fase e o chefe, com um diagrama errado para conferir (AT04); a oficina (AT05); a reserva da quadra, do diagrama
para o código (AT06). O diagrama nasce do código: ler() devolve o que cada classe e cada lista têm, e drawio_be_a005.py desenha.

Regras únicas da aula: a caixa tem nome, dados e o que sabe fazer; + para o que é public, - para o que não é; nome: tipo; método
sempre com parênteses e, se responde, o tipo da resposta depois; a seta sai de quem guarda e aponta para quem é guardado.

Uso: python codigo_be_a005.py                    gera os arquivos
     python codigo_be_a005.py testar NOME...     refaz só os programas indicados
     python codigo_be_a005.py testar             compila e executa tudo em build/be_a005 e refaz o roteiro do Git
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import codigo_a009 as c9
import codigo_be_base as base
from codigo_a008 import troca
from codigo_be_a001 import MSG_1 as MSG_A1, MSG_2 as MSG_A2, OFICINA, OFICINA_ANTIGA, UC
from codigo_be_a002 import MSG_1 as MSG_B1, MSG_2 as MSG_B2, OFICINA_2, PARTE_B as PARTE_B2
from codigo_be_a003 import MSG_1 as MSG_C1, MSG_2 as MSG_C2, OFICINA_3, PARTE_B as PARTE_B3
from codigo_be_a004 import (MSG_1 as MSG_D1, MSG_2 as MSG_D2, MSG_3 as MSG_D3, OFICINA_4, PARTE_B as PARTE_B4, PARTE_C as PARTE_C4, SOLUCAO, _AUTORA,
                            com_using, gaveta, lista, mude, quadro_em_gavetas, show)

AULA = UC / 'Aula_005'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'be_a005'


# ---------------------------------------------------------------- do código para o diagrama
def ler(projeto):
    """As caixas do diagrama, na ordem dos arquivos: {nome: {'tipo': 'classe' ou 'lista', 'dados': [...], 'metodos': [...]}}."""
    caixas = {}
    pares = lambda t: ', '.join(f'{p.split()[1]}: {p.split()[0]}' for p in t.split(', ') if p)
    for texto in (projeto if isinstance(projeto, dict) else {'': projeto}).values():
        for _, tipo, nome, corpo in re.findall(r'^( *)(?:public )?(class|enum) (\w+)\s*\n *\{\n(.*?)^\1\}$', texto, re.S | re.M):
            if tipo == 'enum':
                caixas[nome] = {'tipo': 'lista', 'dados': re.findall(r'\w+', corpo), 'metodos': []}
                continue
            dados = [f'- {n}: {t} = {v}' for t, n, v in re.findall(r'^ +const (\w+) (\w+) = (.+);', corpo, re.M)]
            dados += [f'+ {n}: {t}' for t, n in re.findall(r'^ +public (\w+) (\w+) \{ get; private set; \}', corpo, re.M)]
            met = [f'+ {nome}({pares(a)})' for a in re.findall(rf'^ +public {nome}\((.*?)\)', corpo, re.M)]
            met += [f'+ {n}({pares(a)})' + ('' if t == 'void' else f': {t}') for t, n, a in re.findall(r'^ +public (\w+) (\w+)\((.*?)\)', corpo, re.M)]
            caixas[nome] = {'tipo': 'classe', 'dados': dados, 'metodos': met}
    return caixas


def seta(projeto):
    """Quem guarda e quem é guardado: a classe que tem um dado do tipo de outra classe."""
    c = ler(projeto)
    classes = [n for n in c if c[n]['tipo'] == 'classe']
    return [(n, d.split(': ')[1]) for n in classes for d in c[n]['dados'] if d.split(': ')[1] in classes]


# ---------------------------------------------------------------- AT01 — o festival: no código ou na página?
AT01 = show('AT01_Festival', '// AT01 - O festival (o mesmo projeto da Aula 4)\n\n')

# ---------------------------------------------------------------- AT02 — o gol e quem marcou
JOGADOR = '''class Jogador
{
    public string Nome { get; private set; }
    public int Gols { get; private set; }

    public Jogador(string nome)
    {
        Nome = nome;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public string Apresentar()
    {
        return $"{Nome}: {Gols} gol(s)";
    }
}
'''
GOL = '''class Gol
{
    const int MinutoMaximo = 120;

    public int Minuto { get; private set; }
    public Jogador Autor { get; private set; }

    public Gol(int minuto, Jogador autor)
    {
        if (minuto < 1 || minuto > MinutoMaximo)
        {
            throw new ArgumentException($"Minuto inválido: {minuto}. Use de 1 a {MinutoMaximo}.");
        }

        Minuto = minuto;
        Autor = autor;
    }

    public string Narrar()
    {
        return $"{Minuto} min: gol! Quem marcou: {Autor.Nome}.";
    }
}
'''
EX_GOL = '''// Exemplo: o gol guarda quem marcou (o código das cartas da AT02)

Jogador ana = new Jogador("Ana");
Jogador bia = new Jogador("Bia");

Gol primeiro = new Gol(12, ana);
ana.MarcarGol();
Gol segundo = new Gol(77, ana);
ana.MarcarGol();

Console.WriteLine(primeiro.Narrar());
Console.WriteLine(segundo.Narrar());
Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());

''' + JOGADOR + '\n' + GOL

# ---------------------------------------------------------------- AT03 — o quadro de missões, da Aula 4
AT03 = quadro_em_gavetas('AT03_QuadroDeMissoes')
AT03 = mude(AT03, 'Program.cs', ('// AT04 - O quadro de missões', '// AT03 - O quadro de missões (como ficou no fim da Aula 4)'))

# ---------------------------------------------------------------- AT04 — a fase e o chefe
_P4 = 'AT04_FaseDoChefe'
CHEFE = '''class Chefe
{
    const int VidaMaxima = 100;

    public string Nome { get; private set; }
    public int Vida { get; private set; }

    public Chefe(string nome)
    {
        Nome = nome;
        Vida = VidaMaxima;
    }

    public void LevarGolpe(int dano)
    {
        if (dano < 1 || dano > VidaMaxima)
        {
            throw new ArgumentException($"Dano inválido: {dano}. Use de 1 a {VidaMaxima}.");
        }

        Vida = Vida - dano;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }
}
'''
STATUS_FASE = lista('StatusDaFase', 'Bloqueada', 'Aberta', 'Vencida')
FASE = '''class Fase
{
    public string Nome { get; private set; }
    public Chefe Chefe { get; private set; }
    public StatusDaFase Status { get; private set; }

    public Fase(string nome, Chefe chefe)
    {
        Nome = nome;
        Chefe = chefe;
        Status = StatusDaFase.Bloqueada;
    }

    public void Abrir()
    {
        if (Status != StatusDaFase.Bloqueada)
        {
            throw new InvalidOperationException($"{Nome} está {Status}. Só dá para abrir uma fase Bloqueada.");
        }

        Status = StatusDaFase.Aberta;
    }

    public void Vencer()
    {
        if (Status != StatusDaFase.Aberta || Chefe.Vida > 0)
        {
            throw new InvalidOperationException($"Para vencer {Nome}, a fase precisa estar Aberta e {Chefe.Nome}, sem vida.");
        }

        Status = StatusDaFase.Vencida;
    }

    public string Apresentar()
    {
        return $"{Nome} - {Chefe.Nome}, vida {Chefe.Vida}: {Status}";
    }
}
'''
_PROG4 = '''// AT04 - A fase e o chefe

Chefe robo = new Chefe("Robô Gigante");
Chefe polvo = new Chefe("Polvo de Lava");

Fase fabrica = new Fase("Fábrica", robo);
Fase vulcao = new Fase("Vulcão", polvo);

fabrica.Abrir();
robo.LevarGolpe(70);
robo.LevarGolpe(45);
fabrica.Vencer();
vulcao.Abrir();

Console.WriteLine(fabrica.Apresentar());
Console.WriteLine(vulcao.Apresentar());
'''
AT04 = {'Program.cs': com_using(_P4, _PROG4, 'Chefes', 'Fases'), 'Chefes/Chefe.cs': gaveta(_P4, 'Chefes', CHEFE),
        'Fases/StatusDaFase.cs': gaveta(_P4, 'Fases', STATUS_FASE), 'Fases/Fase.cs': gaveta(_P4, 'Fases', FASE, 'Chefes')}

# ---------------------------------------------------------------- AT06 — do diagrama para o código: a reserva da quadra
_P6 = 'AT06_ReservaDaQuadra'
QUADRA = '''class Quadra
{
    public string Nome { get; private set; }
    public string Esporte { get; private set; }

    public Quadra(string nome, string esporte)
    {
        Nome = nome;
        Esporte = esporte;
    }
}
'''
STATUS_RESERVA = lista('StatusDaReserva', 'Marcada', 'Cancelada')
RESERVA = '''class Reserva
{
    const int UltimaHora = 22;

    public int Hora { get; private set; }
    public Quadra Quadra { get; private set; }
    public StatusDaReserva Status { get; private set; }

    public Reserva(int hora, Quadra quadra)
    {
        if (hora < 0 || hora > UltimaHora)
        {
            throw new ArgumentException($"Hora inválida: {hora}. Use de 0 a {UltimaHora}.");
        }

        Hora = hora;
        Quadra = quadra;
        Status = StatusDaReserva.Marcada;
    }

    public void Cancelar()
    {
        if (Status != StatusDaReserva.Marcada)
        {
            throw new InvalidOperationException($"A reserva das {Hora}h está {Status}. Só dá para cancelar uma reserva Marcada.");
        }

        Status = StatusDaReserva.Cancelada;
    }

    public string Apresentar()
    {
        return $"{Hora}h - {Quadra.Nome} ({Quadra.Esporte}): {Status}";
    }
}
'''
_PROG6 = '''// AT06 - A reserva da quadra: o programa está pronto; faltam as classes do diagrama

Quadra coberta = new Quadra("Quadra coberta", "futsal");
Quadra areia = new Quadra("Quadra de areia", "vôlei");

Reserva treino = new Reserva(18, coberta);
Reserva jogo = new Reserva(20, areia);

treino.Cancelar();

Console.WriteLine(treino.Apresentar());
Console.WriteLine(jogo.Apresentar());
'''
AT06_INICIO = {'Program.cs': com_using(_P6, _PROG6, 'Quadras', 'Reservas')}
AT06 = {**AT06_INICIO, 'Quadras/Quadra.cs': gaveta(_P6, 'Quadras', QUADRA), 'Reservas/StatusDaReserva.cs': gaveta(_P6, 'Reservas', STATUS_RESERVA),
        'Reservas/Reserva.cs': gaveta(_P6, 'Reservas', RESERVA, 'Quadras')}


def renomeado(projeto, de, para):
    return {a: c.replace(de + '.', para + '.') for a, c in projeto.items()}


# ---------------------------------------------------------------- perguntas finais do Material Teórico: a biblioteca
BIBLIOTECA = '''// O código do diagrama das perguntas finais (não vai para o aluno)

Livro mapa = new Livro("O mapa perdido", 180);
Emprestimo semana = new Emprestimo(mapa, "Caio");

Console.WriteLine(semana.Apresentar());
semana.Devolver();
Console.WriteLine(semana.Apresentar());

class Livro
{
    public string Titulo { get; private set; }
    public int Paginas { get; private set; }

    public Livro(string titulo, int paginas)
    {
        Titulo = titulo;
        Paginas = paginas;
    }
}

''' + lista('StatusDoEmprestimo', 'ComOLeitor', 'Devolvido') + '''
class Emprestimo
{
    const int DiasDePrazo = 7;

    public Livro Livro { get; private set; }
    public string Leitor { get; private set; }
    public StatusDoEmprestimo Status { get; private set; }

    public Emprestimo(Livro livro, string leitor)
    {
        Livro = livro;
        Leitor = leitor;
        Status = StatusDoEmprestimo.ComOLeitor;
    }

    public void Devolver()
    {
        Status = StatusDoEmprestimo.Devolvido;
    }

    public string Apresentar()
    {
        return $"{Livro.Titulo}, com {Leitor}, prazo de {DiasDePrazo} dias: {Status}";
    }
}
'''

# ---------------------------------------------------------------- o que será gerado
SA1 = OFICINA_4    # hoje o código não muda: o diagrama mostra o que ele já tem
PROGRAMAS = {
    ALUNO / 'AT01_Festival': AT01,
    ALUNO / 'AT03_QuadroDeMissoes': AT03,
    ALUNO / 'AT04_FaseDoChefe': AT04,
    ALUNO / 'AT06_ReservaDaQuadra': AT06_INICIO,
    ALUNO / 'Exemplo_GolEJogador': EX_GOL,
    DOC / 'PontoDePartida_Aula4' / SOLUCAO: OFICINA_4,
    GAB / 'AT06_ReservaDaQuadra_solucao': renomeado(AT06, _P6, _P6 + '_solucao'),
}
_FIM4 = 'vulcao.Abrir();\n'
_G4 = 'Chefes/Chefe.cs'
VARIANTES = {
    'AT06_pronta': renomeado(AT06, _P6, 'AT06_pronta'),
    'MT_biblioteca': BIBLIOTECA,
    # o que os diagramas não contam, e o código mostra
    'AT02_minuto_invalido': troca(EX_GOL, ('new Gol(77, ana)', 'new Gol(200, ana)')),
    'AT02_private_de_fora': troca(EX_GOL, ('Console.WriteLine(primeiro.Narrar());', 'Console.WriteLine(primeiro.MinutoMaximo);')),
    'AT04_vencer_antes': mude(AT04, 'Program.cs', (_FIM4, _FIM4 + 'vulcao.Vencer();\n')),
    # erros comuns da AT06: do diagrama para o código
    'ERRO_tipo_no_lugar_do_nome': mude(AT06, 'Quadras/Quadra.cs', ('public string Nome {', 'public Nome string {')),
    'ERRO_sinal_no_codigo': mude(AT06, 'Quadras/Quadra.cs', ('public string Nome {', '+ string Nome {')),
    'ERRO_dois_pontos_no_codigo': mude(AT06, 'Quadras/Quadra.cs', ('public string Nome {', 'public Nome: string {')),
    'ERRO_faltou_o_metodo': mude(AT06, 'Reservas/Reserva.cs', (RESERVA[RESERVA.index('    public string Apresentar()'):RESERVA.rindex('}')].replace('\n    ', '\n        ').replace('    public string A', '        public string A', 1), '')),
    'ERRO_nome_diferente': mude(AT06, 'Reservas/Reserva.cs', ('public void Cancelar()', 'public void CancelarReserva()')),
    'ERRO_faltou_o_using': mude(AT06, 'Reservas/Reserva.cs', ('using AT06_ReservaDaQuadra.Quadras;\n\n', '')),
}
MSG = 'Diagrama de classes da oficina, versão 1'


def diagramas_da_oficina(destino):
    """A pasta Diagramas do projeto, com o arquivo do draw.io e a imagem (feitos por drawio_be_a005.py e capturas_be_a005.py)."""
    origem = DOC / 'Gabaritos' / 'drawio'
    destino.mkdir(parents=True, exist_ok=True)
    for ext in ('drawio', 'png'):
        shutil.copyfile(origem / f'AT05_Oficina_solucao.{ext}', destino / f'Diagrama_de_Classes.{ext}')


def roteiro_git():
    """O repositório da SA1: os commits das Aulas 1 a 4, já enviados, e o de hoje, com a pasta Diagramas."""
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
                        (PARTE_B4, MSG_D1), (PARTE_C4, MSG_D2), (OFICINA_4, MSG_D3)):
        if codigo:
            for arq, texto in _AUTORA(codigo if isinstance(codigo, dict) else {'Program.cs': codigo}).items():
                (proj / arq).parent.mkdir(exist_ok=True)
                (proj / arq).write_text(texto, encoding='utf-8-sig')
        r.git('add', '.')
        r.git('commit', '-m', msg)
    r.git('branch', '-M', 'main')
    r.git('remote', 'add', 'origin', '../remoto/cadastro-da-oficina.git')
    r.git('push', '-u', 'origin', 'main')
    diagramas_da_oficina(proj / 'Diagramas')
    r.git('status')
    r.git('add', '.')
    r.git('status')
    r.git('commit', '-m', MSG)
    r.git('push')
    r.git('status')
    r.git('log', '--oneline')
    return r.passos


if __name__ == '__main__':
    base.gerar(AULA, PROGRAMAS)
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        base.testar(BUILD, {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}, roteiro_git, sys.argv[2:])
