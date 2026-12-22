# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 3 de LOG: exemplo resolvido, arquivos iniciais das atividades, soluções e a
demonstração do docente. Recorte aprovado pelo docente em 18/12/2026: o programa só mostra mensagens
(Console.WriteLine); ler dados e variáveis ficam para a Aula 4. Projetos console .NET 10 (LTS).
Uso: python codigo_a003.py   (só gera os arquivos; a compilação é conferida com testar_codigo_a003.ps1)
"""
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_003'
ALUNO = AULA / 'Codigo_Fonte'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'Codigo'
DOC = AULA / 'Material_do_Docente'

CSPROJ = """<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

</Project>
"""

PROGRAMAS = {
    # Material do aluno
    ALUNO / 'Exemplo_TelaInicialJogo': """// Exemplo resolvido: a tela inicial de um jogo
// Cada Console.WriteLine mostra uma linha na tela, na ordem em que aparece no código.
Console.WriteLine("==============================");
Console.WriteLine("      CORRIDA NA PISTA 3");
Console.WriteLine("==============================");
Console.WriteLine("1 - Jogar");
Console.WriteLine("2 - Opções");
Console.WriteLine("3 - Sair");
Console.WriteLine();
Console.WriteLine("Escolha uma opção para começar.");
""",
    ALUNO / 'Exemplo_FichaTreino': """// Exemplo resolvido: a ficha do treino de futsal
// Console.WriteLine() sem texto deixa uma linha em branco.
Console.WriteLine("TREINO DE FUTSAL - QUARTA-FEIRA");
Console.WriteLine();
Console.WriteLine("1. Aquecimento: 10 minutos");
Console.WriteLine("2. Passes em dupla: 15 minutos");
Console.WriteLine("3. Chutes ao gol: 15 minutos");
Console.WriteLine("4. Jogo-treino: 20 minutos");
Console.WriteLine();
Console.WriteLine("Leve água e chegue 10 minutos antes!");
""",
    ALUNO / 'AT04_CacaAosErros': """// AT04 - Caça aos erros: este programa tem 3 erros de compilação.
// Use a Lista de Erros do Visual Studio para encontrar e corrigir cada um.
Console.WriteLine("=== Metalúrgica Horizonte ===")
Console.WriteLine("Linha de estampagem");
Console.Writeline("Bom trabalho, equipe do turno A!");
Console.WriteLine("Lembre: segurança em primeiro lugar.";
""",
    ALUNO / 'AT07_BoasVindas_Lacunas': """// AT07 - Apoio: complete cada ____ e execute no botão verde ▶ (ou F5).
// Dica: compare com a tela esperada do caderno de atividades.
Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA ____");
Console.____("  Fechamento do turno - Linha de estampagem");
Console.WriteLine("==============================================")____
Console.WriteLine("Bem-vindo(a) ao fechamento do turno.");
""",
    # Soluções (docente)
    GAB / 'AT03_Placar': """// Solução da AT03: placar do jogo
Console.WriteLine("=== Final de jogo ===");
Console.WriteLine("Time Azul 2 x 1 Time Verde");
Console.WriteLine("Melhor jogador: camisa 10");
Console.WriteLine("Próximo jogo: sábado, às 10h");
""",
    GAB / 'AT04_CacaAosErros_corrigido': """// Solução da AT04: os 3 erros corrigidos
Console.WriteLine("=== Metalúrgica Horizonte ===");
Console.WriteLine("Linha de estampagem");
Console.WriteLine("Bom trabalho, equipe do turno A!");
Console.WriteLine("Lembre: segurança em primeiro lugar.");
""",
    GAB / 'AT05_BoasVindasTurno': """// Fechamento do turno - versão 1 da tela (Aula 3)
// Metalúrgica Horizonte (empresa fictícia)
Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Fechamento do turno - Linha de estampagem");
Console.WriteLine("==============================================");
Console.WriteLine("Bem-vindo(a) ao fechamento do turno.");
Console.WriteLine("Este programa vai calcular:");
Console.WriteLine("  - as peças boas");
Console.WriteLine("  - o percentual de refugo");
Console.WriteLine();
Console.WriteLine("Em breve: digite os números da ficha do turno.");

// Plano para a Aula 4 (pseudocódigo da Aula 2):
// leia pecas_produzidas
// leia pecas_refugadas
// pecas_boas <- pecas_produzidas - pecas_refugadas
// percentual_refugo <- pecas_refugadas / pecas_produzidas * 100
// escreva pecas_boas
// escreva percentual_refugo
""",
    GAB / 'AT07_BoasVindas_completo': """// Solução da AT07
Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Fechamento do turno - Linha de estampagem");
Console.WriteLine("==============================================");
Console.WriteLine("Bem-vindo(a) ao fechamento do turno.");
""",
    # Demonstração do docente (plano B da E3). Mesmo texto da tela vs_07 do Guia do Visual Studio.
    DOC / 'Demonstracao_BoasVindas': """// Meu primeiro programa em C#
Console.WriteLine("Olá, turma de Desenvolvimento de Sistemas!");
Console.WriteLine("Este é o nosso primeiro programa em C#.");
""",
}


def main():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))


if __name__ == '__main__':
    main()
