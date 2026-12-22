"""Erros comuns da Aula 6: compila cada variante com erro e mostra as mensagens reais.

Usado no Material Teórico (seção 13), no Guia do docente (E3) e no Gabarito (seção 8).
Uso: python erros_a006.py   (grava em build/a006_erros, fora da pasta da aula)
"""
import re
import shutil
import subprocess
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "build" / "a006_erros"
CSPROJ = ('<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType>'
          '<TargetFramework>net10.0</TargetFramework><ImplicitUsings>enable</ImplicitUsings>'
          '<Nullable>enable</Nullable></PropertyGroup></Project>')

VARIANTES = {
    "igual_no_if": ("int energia = Convert.ToInt32(Console.ReadLine());\n"
                    "if (energia = 25)\n{\n    Console.WriteLine(\"PERIGO\");\n}\n", None),
    "ponto_e_virgula_if_simples": ("int energia = Convert.ToInt32(Console.ReadLine());\n"
                                   "if (energia <= 25);\n{\n    Console.WriteLine(\"Aviso: procure um item de cura!\");\n}\n",
                                   "80"),
    "ponto_e_virgula_if_else": ("int moedas = Convert.ToInt32(Console.ReadLine());\n"
                                "int energia = Convert.ToInt32(Console.ReadLine());\n"
                                "if (moedas >= 100 && energia > 0);\n{\n    Console.WriteLine(\"PASSOU DE FASE!\");\n}\n"
                                "else\n{\n    Console.WriteLine(\"Ainda não: tente de novo.\");\n}\n", None),
    "chave_faltando": ("int gols = Convert.ToInt32(Console.ReadLine());\n"
                       "int assistencias = Convert.ToInt32(Console.ReadLine());\n"
                       "if (gols >= 3 || assistencias >= 2)\n{\n"
                       "    Console.WriteLine(\"Bônus do artilheiro: +10 pontos no ranking!\");\n"
                       "else\n{\n    Console.WriteLine(\"Sem bônus nesta partida.\");\n}\n\n"
                       "Console.WriteLine(\"Fim da partida.\");\n", None),
}


def main():
    if PASTA.exists():
        shutil.rmtree(PASTA)
    for nome, (codigo, entrada) in VARIANTES.items():
        d = PASTA / nome
        d.mkdir(parents=True)
        (d / f"{nome}.csproj").write_text(CSPROJ, encoding="utf-8")
        (d / "Program.cs").write_text(codigo, encoding="utf-8")
        r = subprocess.run(["dotnet", "build", "-nologo", "-v", "q", "-clp:NoSummary"],
                           cwd=d, capture_output=True, text=True, encoding="utf-8", errors="replace")
        msgs = sorted(set(re.findall(r"Program\.cs\(\d+,\d+\): (?:error|warning) CS\d+: [^\[]*", r.stdout)))
        print(f"== {nome} (compilou: {'sim' if r.returncode == 0 else 'não'})")
        for m in msgs:
            print("  ", m.strip())
        if r.returncode == 0 and entrada is not None:
            e = subprocess.run(["dotnet", "run", "--no-build"], cwd=d, input=entrada + "\n",
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            print(f"   execução com {entrada}: {e.stdout.strip()!r}")
    vazio = PASTA / "pasta_sem_solucao"
    vazio.mkdir()
    r = subprocess.run(["dotnet", "sln", "add", "../chave_faltando"], cwd=vazio,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("== dotnet sln add fora da pasta da solução")
    print("  ", (r.stdout + r.stderr).strip().splitlines()[0].replace(str(PASTA), "<pasta>"))


if __name__ == "__main__":
    main()
