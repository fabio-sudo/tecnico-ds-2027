# Prepara a demonstração da Aula 17: "a nuvem avisa".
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
