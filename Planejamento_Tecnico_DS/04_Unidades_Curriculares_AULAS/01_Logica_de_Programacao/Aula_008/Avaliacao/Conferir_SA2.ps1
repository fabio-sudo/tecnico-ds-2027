<#
  Conferir_SA2.ps1 - conferidor opcional da prova da SA2 (só para o docente).
  Aplica os 12 casos da bateria no projeto do aluno e mostra o resultado e o histórico do Git.
  Trabalha numa cópia temporária do projeto: não muda nada no repositório do aluno.

  Uso, no Terminal:
    powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA2.ps1 -Pasta "C:\...\LOG\Aula04\SA1_FechamentoTurno"
#>
param(
    [Parameter(Mandatory = $true)][string]$Pasta,
    [string]$Projeto = 'SA2_AlertaP07'
)
$casos = @(
    @('B1', '25,0', '2,0', 'NORMAL'),     @('B2', '69,8', '6,8', 'NORMAL'),     @('B3', '70,0', '2,0', 'ATENCAO'),
    @('B4', '40,0', '7,0', 'ATENCAO'),    @('B5', '84,9', '10,9', 'ATENCAO'),   @('B6', '85,0', '3,0', 'CRITICO'),
    @('B7', '45,0', '11,0', 'CRITICO'),   @('B8', '-0,5', '4,0', 'INVALIDA'),   @('B9', '151,0', '4,0', 'INVALIDA'),
    @('B10', '60,0', '-1,0', 'INVALIDA'), @('B11', '40,0', '50,5', 'INVALIDA'), @('B12', '0,0', '50,0', 'CRITICO')
)

function Get-Faixa([string]$linha) {
    # Lê a última linha da tela, sem depender de maiúsculas nem de acentos.
    $t = ($linha.ToUpper().Normalize('FormD') -replace '\p{M}', '')
    if ($t -match 'INVALID') { return 'INVALIDA' }
    if ($t -match 'NAO\s+CRITIC') { return 'NAO CRITICO' }
    if ($t -match 'CRITIC') { return 'CRITICO' }
    if ($t -match 'ATENCAO') { return 'ATENCAO' }
    if ($t -match 'NORMAL') { return 'NORMAL' }
    return '?'
}

$origem = Join-Path $Pasta $Projeto
if (-not (Test-Path (Join-Path $origem 'Program.cs'))) {
    Write-Host "Não encontrei $Projeto\Program.cs em: $Pasta" -ForegroundColor Red
    exit 2
}
$temp = Join-Path ([IO.Path]::GetTempPath()) ('SA2_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Path $temp | Out-Null
$saidaAntes = [Console]::OutputEncoding
$entradaAntes = [Console]::InputEncoding
try {
    Get-ChildItem $origem -File | Where-Object { $_.Extension -in '.cs', '.csproj' } | Copy-Item -Destination $temp
    $saida = dotnet build $temp -o (Join-Path $temp 'pronto') --nologo -v q
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'O projeto NÃO compila:' -ForegroundColor Red
        $saida | Where-Object { $_ -match 'error' } | Select-Object -Unique -First 5 | ForEach-Object { Write-Host "  $_" }
        exit 1
    }
    # Depois do build, que pode mudar a codificação do Terminal: UTF-8 sem marca inicial (BOM).
    # Com a marca, o programa do aluno receberia um caractere invisível antes do primeiro número e pararia com erro.
    [Console]::InputEncoding = New-Object Text.UTF8Encoding $false
    [Console]::OutputEncoding = New-Object Text.UTF8Encoding $false
    $exe = Get-ChildItem (Join-Path $temp 'pronto') -Filter *.exe | Select-Object -First 1
    $certos = 0
    $motivo = ''
    Write-Host ('{0,-5}{1,8}{2,8}   {3,-10}{4,-13}' -f 'Caso', 'Temp.', 'Vibr.', 'Certo', 'Apareceu')
    foreach ($c in $casos) {
        $info = New-Object Diagnostics.ProcessStartInfo $exe.FullName
        $info.UseShellExecute = $false
        $info.CreateNoWindow = $true
        $info.RedirectStandardInput = $true
        $info.RedirectStandardOutput = $true
        $info.RedirectStandardError = $true
        $info.StandardOutputEncoding = [Text.Encoding]::GetEncoding([Globalization.CultureInfo]::CurrentCulture.TextInfo.OEMCodePage)
        $p = [Diagnostics.Process]::Start($info)
        $bytes = [Text.Encoding]::ASCII.GetBytes("$($c[1])`r`n$($c[2])`r`n")
        $p.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length)
        $p.StandardInput.BaseStream.Close()
        $lendo = $p.StandardOutput.ReadToEndAsync()
        $erros = $p.StandardError.ReadToEndAsync()
        if (-not $p.WaitForExit(10000)) { $p.Kill(); $obtido = 'NAO TERMINOU' }
        elseif ($p.ExitCode -ne 0) { $obtido = 'PAROU COM ERRO'; $motivo = ($erros.Result -split "`r?`n")[0] }
        else { $obtido = Get-Faixa (($lendo.Result -split "`r?`n" | Where-Object { $_.Trim() }) | Select-Object -Last 1) }
        $ok = $obtido -eq $c[3]
        if ($ok) { $certos++ }
        $cor = if ($ok) { 'Green' } else { 'Red' }
        $marca = if ($ok) { '' } else { '<-- confira' }
        Write-Host ('{0,-5}{1,8}{2,8}   {3,-10}{4,-15}{5}' -f $c[0], $c[1], $c[2], $c[3], $obtido, $marca) -ForegroundColor $cor
    }
    Write-Host "Casos certos: $certos de $($casos.Count)"
    if ($motivo) { Write-Host "O programa parou com erro: $motivo" -ForegroundColor Yellow }
    if (Test-Path (Join-Path $Pasta '.git')) {
        Write-Host ''
        Write-Host 'Histórico do Git:'
        git -C $Pasta log --oneline | ForEach-Object { Write-Host "  $_" }
        $pendente = git -C $Pasta status --short
        if ($pendente) {
            Write-Host 'Há mudanças sem commit:' -ForegroundColor Yellow
            $pendente | ForEach-Object { Write-Host "  $_" }
        }
        else { Write-Host 'Tudo gravado (working tree clean).' }
    }
}
finally {
    Remove-Item -LiteralPath $temp -Recurse -Force
    [Console]::InputEncoding = $entradaAntes
    [Console]::OutputEncoding = $saidaAntes
}
