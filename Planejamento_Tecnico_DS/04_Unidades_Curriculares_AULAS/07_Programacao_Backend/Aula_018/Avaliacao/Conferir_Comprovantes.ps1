# Lê os comprovantes da prova de HTTP e mostra, para cada pessoa, quais das cinco missões do cartão chegaram certas à API.
# Uso: .\Conferir_Comprovantes.ps1 -Pasta "C:\pasta\com\os\comprovantes"
# Ele não decide o critério: a explicação está na folha. Não envia nada e não muda nenhum arquivo.
param([Parameter(Mandatory = $true)][string]$Pasta)

$cartoes = @{
    'A' = @{ filtro = 'Futsal'; novo = @{ nome = 'Colete verde'; esporte = 'Futsal'; armario = 1; quantidade = 10 }; muda = 3; quantidade = 4; inteira = @{ nome = 'Bola de basquete'; esporte = 'Basquete'; armario = 2; quantidade = 4 }; sai = 7; falta = 40 }
    'B' = @{ filtro = 'Xadrez'; novo = @{ nome = 'Bola mirim'; esporte = 'Handebol'; armario = 2; quantidade = 5 }; muda = 6; quantidade = 18; inteira = @{ nome = 'Cone de treino'; esporte = 'Futsal'; armario = 3; quantidade = 18 }; sai = 9; falta = 50 }
    'C' = @{ filtro = 'Handebol'; novo = @{ nome = 'Livro de xadrez'; esporte = 'Xadrez'; armario = 4; quantidade = 6 }; muda = 2; quantidade = 11; inteira = @{ nome = 'Colete azul'; esporte = 'Futsal'; armario = 1; quantidade = 11 }; sai = 4; falta = 60 }
    'D' = @{ filtro = 'Basquete'; novo = @{ nome = 'Apito'; esporte = 'Futsal'; armario = 3; quantidade = 4 }; muda = 4; quantidade = 9; inteira = @{ nome = 'Tabuleiro de xadrez'; esporte = 'Xadrez'; armario = 4; quantidade = 9 }; sai = 8; falta = 70 }
    'E' = @{ filtro = 'Futsal'; novo = @{ nome = 'Bolsa de bolas'; esporte = 'Basquete'; armario = 2; quantidade = 3 }; muda = 5; quantidade = 3; inteira = @{ nome = 'Bola de handebol'; esporte = 'Handebol'; armario = 2; quantidade = 3 }; sai = 6; falta = 80 }
    'F' = @{ filtro = 'Xadrez'; novo = @{ nome = 'Joelheira'; esporte = 'Handebol'; armario = 3; quantidade = 8 }; muda = 1; quantidade = 7; inteira = @{ nome = 'Bola de futsal'; esporte = 'Futsal'; armario = 1; quantidade = 7 }; sai = 3; falta = 90 }
}

function Test-Corpo($texto, $esperado) {
    try { $ficha = $texto | ConvertFrom-Json } catch { return $false }
    foreach ($campo in $esperado.Keys) { if ("$($ficha.$campo)".Trim() -ne "$($esperado[$campo])") { return $false } }
    return $true
}

$resultado = foreach ($arquivo in Get-ChildItem -LiteralPath $Pasta -Filter 'Comprovante_*.txt' -Recurse | Sort-Object Name) {
    $linhas = [IO.File]::ReadAllLines($arquivo.FullName)
    $nome = (($linhas | Where-Object { $_ -like 'Nome: *' } | Select-Object -Last 1) -replace '^Nome: ', '')
    $letra = (($linhas | Where-Object { $_ -like 'Cartão: *' } | Select-Object -Last 1) -replace '^Cartão: ', '')
    $c = $cartoes[$letra]
    if (-not $c) { Write-Warning "$($arquivo.Name): cartão desconhecido"; continue }

    $feito = @(' - ', ' - ', ' - ', ' - ', ' - ')
    $pedidos = 0
    for ($i = 0; $i -lt $linhas.Count; $i++) {
        if ($linhas[$i] -notmatch '^\d\d:\d\d:\d\d  (\d{3})  (\w+) (\S+)') { continue }
        $pedidos++
        $codigo = $Matches[1]; $metodo = $Matches[2]; $endereco = $Matches[3]
        $corpo = ''
        if ($i + 1 -lt $linhas.Count -and $linhas[$i + 1] -match '^\s+corpo: (.*)$') { $corpo = $Matches[1] }
        $base = '/api/materiais'
        if ($codigo -eq '200' -and $metodo -eq 'GET' -and $endereco -eq "$base`?esporte=$($c.filtro)") { $feito[0] = ' OK' }
        if ($codigo -eq '201' -and $metodo -eq 'POST' -and (Test-Corpo $corpo $c.novo)) { $feito[1] = ' OK' }
        if ($codigo -eq '200' -and $endereco -eq "$base/$($c.muda)" -and (($metodo -eq 'PATCH' -and (Test-Corpo $corpo @{ quantidade = $c.quantidade })) -or ($metodo -eq 'PUT' -and (Test-Corpo $corpo $c.inteira)))) { $feito[2] = ' OK' }
        if ($codigo -eq '204' -and $metodo -eq 'DELETE' -and $endereco -eq "$base/$($c.sai)") { $feito[3] = ' OK' }
        if ($codigo -eq '404' -and $metodo -eq 'GET' -and $endereco -eq "$base/$($c.falta)") { $feito[4] = ' OK' }
    }
    [pscustomobject]@{ Nome = $nome; Cartao = $letra; M1 = $feito[0]; M2 = $feito[1]; M3 = $feito[2]; M4 = $feito[3]; M5 = $feito[4]; Pedidos = $pedidos }
}

if (-not $resultado) { Write-Host "Nenhum comprovante em $Pasta"; return }
$resultado | Format-Table -AutoSize | Out-String -Width 160 | Write-Host
Write-Host 'M1 filtrar, M2 criar, M3 trocar um pedaço, M4 apagar, M5 a ficha que não existe. O traço quer dizer: ainda não chegou certo.'
