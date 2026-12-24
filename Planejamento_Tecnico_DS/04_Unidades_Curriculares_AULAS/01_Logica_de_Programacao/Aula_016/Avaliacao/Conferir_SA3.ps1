<#
  Conferir_SA3.ps1 - conferidor opcional da entrega da SA3 (só para o docente).
  Aplica a bateria B1 a B10 no Monitor de Turno do aluno e mostra o código a olhar, o README e o histórico do Git.
  Trabalha numa cópia temporária do projeto: não muda nada no repositório do aluno.

  Uso, no Terminal:
    powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA3.ps1 -Pasta "C:\...\LOG\SA3_MonitorDeTurno"
#>
param(
    [Parameter(Mandatory = $true)][string]$Pasta,
    [string]$Projeto = 'SA3_MonitorDeTurno'
)
# O turno da conferência: dois defeitos (linhas 3 e 13) e uma leitura exatamente no limite de 70 graus.
$turno = @'
maquina;hora;temperatura;vibracao
P-03;1;70.0;3.1
P-07;1;ERRO;5.2
P-09;1;65.0;4.8
P-03;2;61.0;3.0
P-07;2;71.5;5.6
P-09;2;66.5;5.0
P-03;3;63.0;3.2
P-07;3;73.0;5.9
P-09;3;69.5;5.1
P-03;4;62.0;3.0
P-07;4;74.5;5.5
P-09;4;;4.7
'@

function Start-Monitor([string]$Exe, [string[]]$Digitar) {
    # Executa o programa, digita as respostas e devolve a tela e o erro.
    $info = New-Object Diagnostics.ProcessStartInfo $Exe
    $info.WorkingDirectory = Split-Path $Exe
    $info.UseShellExecute = $false
    $info.CreateNoWindow = $true
    $info.RedirectStandardInput = $true
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $info.StandardOutputEncoding = [Text.Encoding]::GetEncoding([Globalization.CultureInfo]::CurrentCulture.TextInfo.OEMCodePage)
    $p = [Diagnostics.Process]::Start($info)
    $bytes = [Text.Encoding]::ASCII.GetBytes(($Digitar -join "`r`n") + "`r`n")
    $p.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length)
    $p.StandardInput.BaseStream.Close()
    $tela = $p.StandardOutput.ReadToEndAsync()
    $erro = $p.StandardError.ReadToEndAsync()
    $motivo = ''
    if (-not $p.WaitForExit(10000)) { $p.Kill(); $motivo = 'não terminou em 10 segundos' }
    elseif ($p.ExitCode -ne 0) { $motivo = ($erro.Result -split "`r?`n")[0] }
    # A tela sem acentos e com um espaço só entre as palavras, para a comparação não depender do alinhamento.
    $texto = ($tela.Result.Normalize('FormD') -replace '\p{M}', '') -replace '[ \t]+', ' '
    return @{ Tela = $texto; Motivo = $motivo }
}

function Write-Caso([string]$Id, [string]$Criterio, [string]$Descricao, [bool]$Ok) {
    $marca = if ($Ok) { 'certo' } else { 'confira  <--' }
    $cor = if ($Ok) { 'Green' } else { 'Red' }
    Write-Host ('{0,-4} {1,-5} {2,-50} {3}' -f $Id, $Criterio, $Descricao, $marca) -ForegroundColor $cor
    if ($Ok) { $script:certos++ }
}

$origem = Join-Path $Pasta $Projeto
if (-not (Test-Path (Join-Path $origem 'Program.cs'))) {
    Write-Host "Não encontrei $Projeto\Program.cs em: $Pasta" -ForegroundColor Red
    exit 2
}
$temp = Join-Path ([IO.Path]::GetTempPath()) ('SA3_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Path $temp | Out-Null
$saidaAntes = [Console]::OutputEncoding
$entradaAntes = [Console]::InputEncoding
try {
    Get-ChildItem $origem -File | Where-Object { $_.Extension -in '.cs', '.csproj', '.csv' } | Copy-Item -Destination $temp
    $pronto = Join-Path $temp 'pronto'
    $saida = dotnet build $temp -o $pronto --nologo -v q
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'O projeto NÃO compila:' -ForegroundColor Red
        $saida | Where-Object { $_ -match 'error' } | Select-Object -Unique -First 5 | ForEach-Object { Write-Host "  $_" }
        exit 1
    }
    # Depois do build, que pode mudar a codificação do Terminal: UTF-8 sem marca inicial (BOM).
    [Console]::InputEncoding = New-Object Text.UTF8Encoding $false
    [Console]::OutputEncoding = New-Object Text.UTF8Encoding $false
    $exe = (Get-ChildItem $pronto -Filter *.exe | Select-Object -First 1).FullName
    $csv = Join-Path $pronto 'leituras_turno.csv'
    $rel = Join-Path $pronto 'relatorio_turno.txt'
    $script:certos = 0
    $motivos = @()

    [IO.File]::WriteAllText($csv, ($turno.Trim() -replace "`r?`n", "`r`n") + "`r`n")
    Remove-Item -LiteralPath $rel -ErrorAction SilentlyContinue
    $a = Start-Monitor $exe @('4', '0')
    if ($a.Motivo) { $motivos += "B1 a B4: $($a.Motivo)" }
    $h = '( -?\d+,\d){4}'
    Write-Caso 'B1' 'CR02' 'Médias 64,0, 73,0 e 67,0' ($a.Tela -match "P-03$h 64,0 " -and $a.Tela -match "P-07$h 73,0 " -and $a.Tela -match "P-09$h 67,0 ")
    Write-Caso 'B2' 'CR02' 'Alertas 1, 3 e 0; por hora 1 1 1 1; total 4' ($a.Tela -match "P-03$h \d+,\d 1\b" -and $a.Tela -match "P-07$h \d+,\d 3\b" -and $a.Tela -match "P-09$h \d+,\d 0\b" -and $a.Tela -match 'Alertas 1 1 1 1 Total: 4\b')
    Write-Caso 'B3' 'CR03' 'Avisa as linhas 3 e 13 e conta 2 ignoradas' ($a.Tela -match 'Linha 3\b' -and $a.Tela -match 'Linha 13\b' -and $a.Tela -match 'ignoradas: 2\b')
    $gravado = ''
    if (Test-Path $rel) { $gravado = ([IO.File]::ReadAllText($rel).Normalize('FormD') -replace '\p{M}', '') -replace '[ \t]+', ' ' }
    $faltam = @($gravado -split "`r?`n" | Where-Object { $_.Trim() -and -not $a.Tela.Contains($_.Trim()) })
    Write-Caso 'B4' 'CR03' 'Grava o relatorio_turno.txt com as linhas da tela' ($gravado -match 'P-09' -and $faltam.Count -eq 0)

    Remove-Item -LiteralPath $csv
    $b = Start-Monitor $exe @('4', '0')
    if ($b.Motivo) { $motivos += "B5: $($b.Motivo)" }
    Write-Caso 'B5' 'CR03' 'Sem o arquivo: avisa e volta ao menu' (-not $b.Motivo -and $b.Tela -match 'nao encontrad|nao existe|nao achei')

    $c = Start-Monitor $exe @('a', '0')
    if ($c.Motivo) { $motivos += "B6: $($c.Motivo)" }
    Write-Caso 'B6' 'CR01' 'Letra no menu: avisa e pergunta de novo' (-not $c.Motivo -and $c.Tela -match 'invalid')

    $d = Start-Monitor $exe @('1', 'oito', '9', '4', '69,9', '70,0', 'quente', '151', '85,5', '60,6', '2', '3', '0')
    if ($d.Motivo) { $motivos += "B7 a B10: $($d.Motivo)" }
    Write-Caso 'B7' 'CR01' 'Letras, 9 leituras e 151 graus: pergunta de novo' (-not $d.Motivo -and $d.Tela -match 'Leituras: 4\b')
    Write-Caso 'B8' 'CR02' 'Média 71,5; máxima 85,5; mínima 60,6' ($d.Tela -match 'Media: 71,5' -and $d.Tela -match 'Maxima: 85,5' -and $d.Tela -match 'Minima: 60,6')
    Write-Caso 'B9' 'CR02' 'Alertas: 2 (o 70,0 conta)' ($d.Tela -match 'Alertas: 2\b')
    Write-Caso 'B10' 'CR02' 'Lista das leituras com 2 alertas' ([regex]::Matches($d.Tela, 'Leitura \d+: [^\r\n]*ALERTA').Count -eq 2)
    Write-Host "Casos certos: $($script:certos) de 10"
    $motivos | ForEach-Object { Write-Host "O programa parou. $_" -ForegroundColor Yellow }

    Write-Host ''
    Write-Host 'Para ler o código (CR04):'
    $codigo = Get-Content (Join-Path $origem 'Program.cs') -Encoding UTF8
    $soltos = for ($i = 0; $i -lt $codigo.Count; $i++) {
        $semTexto = ($codigo[$i] -replace '"[^"]*"', '') -replace '//.*$', ''
        if ($semTexto -match '\b(70|150)\b' -and $semTexto -notmatch '\bconst\b') { "  linha $($i + 1): $($codigo[$i].Trim())" }
    }
    if ($soltos) { Write-Host '70 ou 150 fora de uma constante:'; $soltos | ForEach-Object { Write-Host $_ } }
    else { Write-Host '  70 e 150: só em constantes.' }
    $metodos = $codigo | Where-Object { $_ -match '^\s*(static\s+)?(int|double|string|bool|void)(\[,?\])?\s+(\w+)\s*\([^;]*\)\s*\{?\s*$' } | ForEach-Object { $_.Trim() }
    Write-Host "  Métodos: $(@($metodos).Count)"
    $metodos | ForEach-Object { Write-Host "    $_" }

    Write-Host ''
    Write-Host 'Repositório (CR05):'
    if (Test-Path (Join-Path $Pasta 'README.md')) { Write-Host '  README.md: está na pasta de fora.' }
    else { Write-Host '  README.md: não está na pasta de fora.' -ForegroundColor Yellow }
    if (Test-Path (Join-Path $Pasta '.git')) {
        git -C $Pasta log --oneline | ForEach-Object { Write-Host "  $_" }
        git -C $Pasta status -sb | ForEach-Object { Write-Host "  $_" }
    }
    else { Write-Host '  Não há repositório nesta pasta.' -ForegroundColor Yellow }
}
finally {
    Remove-Item -LiteralPath $temp -Recurse -Force
    [Console]::InputEncoding = $entradaAntes
    [Console]::OutputEncoding = $saidaAntes
}
