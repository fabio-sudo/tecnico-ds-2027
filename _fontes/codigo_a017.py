# -*- coding: utf-8 -*-
"""Gera os programas e os arquivos da Aula 17 de LOG (estudo de caso: a semana perdida) e testa tudo.

O caso: três correções feitas na semana (última leitura, prensa nova e limite do alerta) somem na sexta-feira, quando uma
cópia antiga, com o título novo, é copiada por cima. O aluno executa as duas versões e corrige a que está na linha.

A demonstração do docente usa uma pasta do computador no lugar do GitHub, como nas Aulas 15 e 16.

Uso: python codigo_a017.py            gera os arquivos
     python codigo_a017.py testar     compila e executa tudo em build/a017, compara as versões com o Git e refaz a demonstração
"""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a010 as c10
import codigo_a014 as c14
import codigo_a015 as c15
from codigo_a008 import troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_017'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a017'

# ---------------------------------------------------------------- AT01 — o arquivo do time
JOGO = """JOGO DE SÁBADO
Horário: 9h
Local: quadra do bairro
Goleira: Duda
Lanche: a combinar
"""
MUDANCAS = {1: ('Horário: 9h', 'Horário: 10h'), 2: ('Local: quadra do bairro', 'Local: ginásio municipal'), 3: ('Goleira: Duda', 'Goleira: Nina')}
TAREFA = """PESSOA {n}

O que mudou: {porque}

No arquivo jogo_de_sabado.txt, troque a linha
    {de}
por
    {para}

Não mexa nas outras linhas.
"""
PORQUES = {1: 'a quadra só abre às 10h.', 2: 'a quadra do bairro está em obras.', 3: 'a Duda machucou o pé, e a Nina vai no gol.'}

# ---------------------------------------------------------------- AT03 — o painel de alertas, em duas versões
ARQ = 'maiores_do_dia.csv'
LEITURAS = [('sábado', 64.0, 72.5, 66.0), ('domingo', 65.5, 74.0, 71.0), ('segunda', 63.0, 76.5, 73.5), ('terça', 70.0, 78.0, 75.0), ('quarta', 66.5, 81.5, 82.0)]
CSV = 'dia;maquina;temperatura\n' + ''.join(f'{d};{m};{t:.1f}\n' for d, *ts in LEITURAS for m, t in zip(('P-03', 'P-07', 'P-09'), ts))

QUINTA = """// Painel de Alertas - Metalúrgica Horizonte (empresa fictícia)
// Mostra as leituras que pedem atenção da manutenção.

using System.Globalization;

const int TemperaturaDeAlerta = 70;   // em °C

string[] linhas = File.ReadAllLines("maiores_do_dia.csv");
int alertas = 0;   // contador

Console.WriteLine("PAINEL DE ALERTAS - Prensas");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');   // dia;maquina;temperatura
    string maquina = campos[1];
    double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);

    if (maquina == "P-03" || maquina == "P-07" || maquina == "P-09")
    {
        if (temperatura >= TemperaturaDeAlerta)
        {
            Console.WriteLine($"{campos[0]}: {maquina} com {temperatura:F1} °C");
            alertas = alertas + 1;
        }
    }
}

Console.WriteLine($"Alertas: {alertas}");
"""
TITULO = ('PAINEL DE ALERTAS - Prensas', 'PAINEL DE ALERTAS - Linha de estampagem')
LIMITE = ('TemperaturaDeAlerta = 70;', 'TemperaturaDeAlerta = 80;')
PRENSA = ('maquina == "P-07" || maquina == "P-09")', 'maquina == "P-07")')
ULTIMA = ('i < linhas.Length; i++)', 'i < linhas.Length - 1; i++)')
NA_LINHA = troca(QUINTA, TITULO, LIMITE, PRENSA, ULTIMA)
CORRIGIDO = troca(QUINTA, TITULO)


def que_avisa(codigo):
    """AT06: o painel diz qual limite está usando e quantas leituras conferiu."""
    return troca(codigo, ('int alertas = 0;   // contador\n', 'int alertas = 0;   // contador\nint conferidas = 0;   // contador: leituras das prensas do painel\n'),
                 ('    {\n        if (temperatura >=', '    {\n        conferidas = conferidas + 1;\n\n        if (temperatura >='),
                 ('Console.WriteLine($"Alertas: {alertas}");\n', 'Console.WriteLine($"Alertas: {alertas}");\nConsole.WriteLine($"Limite do alerta: {TemperaturaDeAlerta} °C. Leituras conferidas: {conferidas} de {linhas.Length - 1}.");\n'))

PROGRAMAS = {ALUNO / 'AT03_Painel_DeQuinta': (QUINTA, {ARQ: CSV}), ALUNO / 'AT03_Painel_NaLinha': (NA_LINHA, {ARQ: CSV}),
             GAB / 'AT03_Painel_Corrigido': (CORRIGIDO, {ARQ: CSV}), GAB / 'AT06_Painel_QueAvisa': (que_avisa(CORRIGIDO), {ARQ: CSV})}


def _volta(*pares):
    """A versão da linha com só estas correções feitas."""
    return troca(NA_LINHA, *[(b, a) for a, b in pares])


VARIANTES = {n: (c, {ARQ: CSV}) for n, c in {
    'So_Limite': _volta(LIMITE), 'So_Prensa': _volta(PRENSA), 'So_Ultima': _volta(ULTIMA),
    'Limite_e_Prensa': _volta(LIMITE, PRENSA), 'Limite_e_Ultima': _volta(LIMITE, ULTIMA), 'Prensa_e_Ultima': _volta(PRENSA, ULTIMA),
    'AT06_na_versao_da_linha': que_avisa(NA_LINHA),
    'Erro_MaiorSemIgual': troca(CORRIGIDO, ('temperatura >= Temp', 'temperatura > Temp')),
    'Erro_MenorOuIgual': troca(CORRIGIDO, ('i < linhas.Length; i++)', 'i <= linhas.Length; i++)')),
    'Erro_E_no_lugar_do_Ou': troca(CORRIGIDO, ('maquina == "P-03" || maquina == "P-07" || maquina == "P-09"', 'maquina == "P-03" && maquina == "P-07" && maquina == "P-09"')),
    'Erro_ComecaNoZero': troca(CORRIGIDO, ('int i = 1;', 'int i = 0;')),
    'Erro_SemArquivo': CORRIGIDO}.items()}
CASOS = {'Erro_SemArquivo': [([], {ARQ: None})]}
CONTAS = {'AT03_Painel_NaLinha': 1, 'AT03_Painel_DeQuinta': 10, 'AT03_Painel_Corrigido': 10, 'So_Limite': 6, 'So_Prensa': 1, 'So_Ultima': 1,
          'Limite_e_Prensa': 9, 'Limite_e_Ultima': 6, 'Prensa_e_Ultima': 2, 'Erro_MaiorSemIgual': 9, 'Erro_E_no_lugar_do_Ou': 0}

# ---------------------------------------------------------------- a demonstração do docente
PREPARAR = r'''# Prepara a demonstração da Aula 17: "a nuvem avisa".
# Cria uma pasta com a "nuvem" (um repositório vazio) e duas cópias do arquivo do time, uma para cada computador.
# Uso, no Terminal, dentro desta pasta:
#   powershell -ExecutionPolicy Bypass -File Preparar_Demonstracao.ps1
# Para refazer, apague antes a pasta que ele criou.

param([string]$Pasta = "C:\LOG\Demonstracao17")

if (Test-Path $Pasta) {
    Write-Host "A pasta $Pasta já existe. Apague a pasta, ou escolha outra com -Pasta, e execute de novo."
    exit 1
}

$modelo = Join-Path $PSScriptRoot "..\..\Codigo_Fonte\AT01_ArquivoDoTime\oficial\jogo_de_sabado.txt"

if (-not (Test-Path $modelo)) {
    Write-Host "Não encontrei o arquivo jogo_de_sabado.txt. Execute este script na pasta em que ele veio."
    exit 1
}

New-Item -ItemType Directory -Path $Pasta | Out-Null
$nuvem = Join-Path $Pasta "nuvem.git"
git init --quiet --bare -b main $nuvem

foreach ($numero in 1, 2) {
    $copia = Join-Path $Pasta "computador_$numero"

    if ($numero -eq 1) {
        git init --quiet -b main $copia
        git -C $copia remote add origin $nuvem
    } else {
        git clone --quiet $nuvem $copia
    }

    git -C $copia config user.name "Pessoa $numero"
    git -C $copia config user.email "pessoa$numero@example.com"
    git -C $copia config core.autocrlf true

    if ($numero -eq 1) {
        Copy-Item $modelo $copia
        git -C $copia add .
        git -C $copia commit --quiet -m "Jogo de sábado"
        git -C $copia push --quiet -u origin main
    }
}

Write-Host "Pronto. Abra um Terminal em $Pasta\computador_1 e outro em $Pasta\computador_2."
'''


def soltos():
    d = {ALUNO / 'AT01_ArquivoDoTime' / 'oficial' / 'jogo_de_sabado.txt': JOGO}
    for n, (de, para) in MUDANCAS.items():
        d[ALUNO / 'AT01_ArquivoDoTime' / f'pessoa_{n}' / 'tarefa.txt'] = TAREFA.format(n=n, de=de, para=para, porque=PORQUES[n])
    return d


def gerar():
    for pasta, (codigo, arquivos) in PROGRAMAS.items():
        c14.c13.escrever(pasta, codigo, arquivos, False)
        print('projeto:', pasta.relative_to(AULA))
    for f, texto in soltos().items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding='utf-8')
        print('arquivo:', f.relative_to(AULA))
    f = DOC / 'Demonstracao_A_Nuvem_Avisa' / 'Preparar_Demonstracao.ps1'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(PREPARAR, encoding='utf-8-sig')


# ---------------------------------------------------------------- testes do Git
def comparar():
    """O git diff entre dois arquivos que não estão em nenhum repositório, como na AT03."""
    base = BUILD / 'programas'
    r = c15.RoteiroNuvem('AT03', base)
    r.git('diff', '--no-index', r'AT03_Painel_NaLinha\Program.cs', r'AT03_Painel_DeQuinta\Program.cs', checar=False)
    r.git('diff', '--no-index', r'AT03_Painel_DeQuinta\Program.cs', r'AT03_Painel_DeQuinta\Program.cs', checar=False)
    r.git('diff', '--no-index', r'AT03_Painel_NaLinha\Programa.cs', r'AT03_Painel_DeQuinta\Program.cs', checar=False)
    # Exemplo do material teórico: duas versões de uma lista, com uma linha diferente.
    exemplo = 'CHURRASCO DO TIME\nQuando: domingo, 12h\n{}\nQuem leva o gelo: Leo\n'
    for nome, linha in (('lista_antes.txt', 'Refrigerante: 4 garrafas'), ('lista_depois.txt', 'Refrigerante: 6 garrafas')):
        (base / nome).write_text(exemplo.format(linha), encoding='utf-8', newline='\r\n')
    r.git('diff', '--no-index', 'lista_antes.txt', 'lista_depois.txt', checar=False)
    return r.passos


def demonstracao():
    """O script do docente e os dois envios: o primeiro entra, o segundo é recusado."""
    pasta = BUILD / 'Demonstracao17'
    ps1 = DOC / 'Demonstracao_A_Nuvem_Avisa' / 'Preparar_Demonstracao.ps1'
    cmd = ['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(ps1), '-Pasta', str(pasta)]
    um = subprocess.run(cmd, capture_output=True, env=c5.ambiente_git())
    dois = subprocess.run(cmd, capture_output=True, env=c5.ambiente_git())
    limpa = lambda b: b.decode('utf-8', 'replace').replace(str(pasta), r'C:\LOG\Demonstracao17').strip()
    saida = {'script': [um.returncode, limpa(um.stdout), limpa(um.stderr)], 'script_de_novo': [dois.returncode, limpa(dois.stdout), limpa(dois.stderr)]}
    for n, msg in ((1, 'Horário: 10h'), (2, 'Local: ginásio municipal')):
        comp = pasta / f'computador_{n}'
        r = c15.RoteiroNuvem(f'computador_{n}', comp)
        r.trocas = tuple((str(x), r'C:\LOG\Demonstracao17\nuvem.git') for x in (pasta / 'nuvem.git', (pasta / 'nuvem.git').as_posix()))
        f = comp / 'jogo_de_sabado.txt'
        f.write_text(troca(f.read_text(encoding='utf-8'), MUDANCAS[n]), encoding='utf-8')
        r.git('add', '.')
        r.git('commit', '-m', msg)
        r.git('push', checar=False)
        r.git('log', '--oneline')
        saida[f'computador_{n}'] = r.passos
    return saida


def testar():
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    t0 = time.time()
    c14.BUILD, c14.CASOS = BUILD, CASOS
    if BUILD.exists():
        c5._apagar(BUILD)
    BUILD.mkdir(parents=True)
    dados = {'git_versao': c5.git(BUILD, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
             'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    with ThreadPoolExecutor(8) as ex:
        for n, r in ex.map(c14.um_programa, codigos.items()):
            dados['programas'][n] = r
            print(c14.resumo(n, r)[:400])
            if n in CONTAS:
                assert r['execucoes'][0]['tela'].rstrip().endswith(f'Alertas: {CONTAS[n]}'), n
    dados['comparar'], dados['demonstracao'] = comparar(), demonstracao()
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({k: v for k, v in dados['demonstracao'].items() if 'script' in k}, ensure_ascii=False, indent=1))
    for p in dados['comparar'] + dados['demonstracao']['computador_1'] + dados['demonstracao']['computador_2']:
        print('>', p['comando'], f'[{p["codigo_saida"]}]\n' + p['saida'])
    print(f'{len(codigos)} programas; {time.time() - t0:.0f} s')


if __name__ == '__main__':
    gerar()
    if sys.argv[1:] == ['testar']:
        testar()
