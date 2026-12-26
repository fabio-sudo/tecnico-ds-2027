<#
  Conferir_SA2.ps1 - conferidor opcional da entrega da SA2 de Programação Back-End (só para o docente).
  Executa o programa da dupla quatro vezes (abrir, concluir a ordem 111, abrir de novo, arquivo com erro), testa a classe do equipamento
  surpresa, mostra que classes antigas mudaram, compara o código com o diagrama e aponta o que ler no código.
  Trabalha numa cópia temporária: não muda nada no projeto da dupla.

  Uso, no Terminal:
    powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA2.ps1 -Pasta "C:\...\BE\cadastro-da-oficina"
#>
param([Parameter(Mandatory = $true)][string]$Pasta, [int]$Ordem = 111)

# O conferidor: abre o programa compilado da dupla, experimenta a classe nova e lê o diagrama.
$fonte = @'
using System.IO.Compression;
using System.Net;
using System.Reflection;
using System.Text;
using System.Text.RegularExpressions;
using System.Xml.Linq;

Console.OutputEncoding = new UTF8Encoding(false);
const BindingFlags Todos = BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance | BindingFlags.Static | BindingFlags.DeclaredOnly;
Assembly projeto = Assembly.LoadFrom(args[0]);
Type[] tipos = projeto.GetTypes().Where(t => !t.Name.Contains('<') && t.Name != "Program" && t.Namespace?.StartsWith("Microsoft") != true && t.Namespace?.StartsWith("System") != true).ToArray();
string[] antigas = ["Prensa", "Torno"];
Type[] novas = tipos.Where(t => t.IsClass && !antigas.Contains(t.Name) && Bases(t).Any(b => b.Name == "Equipamento")).ToArray();
int certos = 0, feitos = 0;

Console.WriteLine("T|A classe do equipamento surpresa (CR01):");
if (novas.Length == 0) Console.WriteLine("A|  Não achei uma classe nova que herde de Equipamento.");
foreach (Type nova in novas)
{
    Console.WriteLine($"N|{nova.Name}");
    Console.WriteLine(nova.BaseType!.Name == "Equipamento" ? $"C|  {nova.Name} herda de Equipamento." : $"A|  {nova.Name} herda de {nova.BaseType.Name}, e não direto de Equipamento.");
    MethodInfo? registrar = nova.GetMethods(Todos).FirstOrDefault(m => m.IsPublic && m.GetParameters().Length == 1 && m.GetParameters()[0].ParameterType == typeof(int));
    FieldInfo? maxima = nova.GetFields(Todos).FirstOrDefault(f => f.IsLiteral && f.FieldType == typeof(int));
    int max = maxima == null ? 1000000 : (int)maxima.GetRawConstantValue()!;
    if (maxima == null) Console.WriteLine("A|  Não há uma constante com o máximo que o medidor consegue ler.");
    if (registrar == null) { Console.WriteLine("A|  Não achei o método que registra a medida (público, com um número inteiro)."); continue; }
    Caso("Limite 0: recusa", () => Recusa(() => Novo(nova, 0)));
    Caso($"Limite {(maxima == null ? max : max + 1)}: recusa", () => Recusa(() => Novo(nova, maxima == null ? max : max + 1)));
    Caso("Medida -1: recusa e guarda a anterior", () => RecusaMedida(-1));
    Caso($"Medida {(maxima == null ? max : max + 1)}: recusa e guarda a anterior", () => RecusaMedida(maxima == null ? max : max + 1));
    Caso("Medida igual ao limite: Dentro do limite", () => Tela(50).StartsWith("Dentro do limite"));
    Caso("Medida um acima do limite: ACIMA DO LIMITE", () => Tela(51).StartsWith("ACIMA DO LIMITE"));

    string Tela(int medida)
    {
        object o = Novo(nova, 50);
        registrar.Invoke(o, [medida]);
        return nova.GetMethod("Inspecionar")?.Invoke(o, null)?.ToString() ?? "";
    }
    bool RecusaMedida(int medida)
    {
        object o = Novo(nova, 50);
        registrar.Invoke(o, [40]);
        string antes = nova.GetMethod("Inspecionar")!.Invoke(o, null)!.ToString()!;
        return Recusa(() => registrar.Invoke(o, [medida])) && nova.GetMethod("Inspecionar")!.Invoke(o, null)!.ToString() == antes;
    }
}
if (feitos > 0) Console.WriteLine($"I|  Casos certos: {certos} de {feitos}");

// ---- o que o código tem, escrito como no diagrama
Console.WriteLine("T|Diagrama comparado com o código (CR03):");
var caixas = tipos.Where(t => t.IsEnum || t.IsClass || t.IsInterface).Select(t => (t.Name, Linhas: t.IsEnum ? Enum.GetNames(t).ToList() : Linhas(t))).ToList();
string[] desenhos = Directory.Exists(args[1]) ? Directory.GetFiles(args[1], "*.drawio", SearchOption.AllDirectories) : [];
if (desenhos.Length == 0) Console.WriteLine("A|  Não há arquivo .drawio no projeto: confira o diagrama com a lista de verificação.");
else
{
    string arquivo = desenhos.OrderByDescending(File.GetLastWriteTime).First();
    Console.WriteLine($"I|  Arquivo: {Path.GetFileName(arquivo)}");
    var paginas = Paginas(arquivo);
    var celulas = paginas.SelectMany(p => p.Descendants("mxCell")).Where(c => c.Attribute("id") != null).ToList();
    var desenho = celulas.SelectMany(c => Textos((string?)c.Attribute("value") ?? "")).ToList();
    var esperado = caixas.SelectMany(c => c.Linhas.Append(c.Name)).Select(Simples).ToHashSet();
    var faltam = caixas.SelectMany(c => c.Linhas.Append(c.Name).Where(l => !desenho.Any(d => Simples(d) == Simples(l))).Select(l => $"{c.Name} -> {l}")).ToList();
    var sobram = desenho.Where(d => Regex.IsMatch(d, @"^[+\-#~]") && !esperado.Contains(Simples(d))).ToList();
    foreach (string f in faltam) Console.WriteLine($"A|  No código, e não achei no diagrama: {f}");
    foreach (string s in sobram) Console.WriteLine($"A|  No diagrama, e não achei no código: {s}");
    if (faltam.Count + sobram.Count == 0) Console.WriteLine("C|  Todas as linhas do código estão no diagrama, e nenhuma sobra.");

    var ligadas = celulas.Where(c => (string?)c.Attribute("edge") == "1").Select(Ligacao).ToList();
    var certas = LigacoesDoCodigo(args[1]);
    foreach (var c in certas.Where(c => !ligadas.Contains(c))) Console.WriteLine($"A|  Falta a ligação: {c.De} -> {c.Para} ({c.Tipo})");
    foreach (var l in ligadas.Where(l => l.De != "" && l.Para != "" && l.Tipo != "usa" && !certas.Contains(l))) Console.WriteLine($"A|  Ligação que não está no código: {l.De} -> {l.Para} ({l.Tipo})");
    int soltas = ligadas.Count(l => l.De == "" || l.Para == "");
    if (soltas > 0) Console.WriteLine($"A|  {soltas} linha(s) que não está(ão) presa(s) nas duas caixas.");
    if (certas.All(ligadas.Contains)) Console.WriteLine($"C|  As {certas.Count} ligações do código estão no diagrama.");
    string png = Path.ChangeExtension(arquivo, ".png");
    if (!File.Exists(png)) Console.WriteLine("A|  Não achei a imagem .png com o mesmo nome.");
    else if (File.GetLastWriteTime(png) < File.GetLastWriteTime(arquivo).AddMinutes(-1)) Console.WriteLine("A|  A imagem .png é mais antiga que o .drawio: foi exportada de novo?");

    (string De, string Para, string Tipo) Ligacao(XElement e)
    {
        string estilo = ";" + (string?)e.Attribute("style") + ";";
        string de = Caixa((string?)e.Attribute("source")), para = Caixa((string?)e.Attribute("target"));
        string ini = Regex.Match(estilo, @";startArrow=(\w+)").Groups[1].Value, fim = Regex.Match(estilo, @";endArrow=(\w+)").Groups[1].Value;
        if (fim.StartsWith("diamond") || ini == "block") (de, para, ini, fim) = (para, de, fim, ini);
        bool tracejada = estilo.Contains(";dashed=1");
        if (fim == "block") return (de, para, tracejada ? "contrato" : "herança");
        if (ini.StartsWith("diamond")) return (de, para, Regex.IsMatch(estilo, ";(start|end)Fill=0") && !Regex.IsMatch(estilo, ";startFill=1") ? "agregação" : "composição");
        return (de, para, tracejada ? "usa" : "associação");
    }
    // Uma linha presa num dado da caixa conta como presa na caixa.
    string Caixa(string? id)
    {
        for (XElement? c = celulas.FirstOrDefault(x => (string?)x.Attribute("id") == id); c != null; c = celulas.FirstOrDefault(x => (string?)x.Attribute("id") == (string?)c.Attribute("parent")))
        {
            string? nome = Textos((string?)c.Attribute("value") ?? "").FirstOrDefault(t => caixas.Any(k => k.Name == t));
            if (nome != null) return nome;
        }
        return "";
    }
}

List<(string De, string Para, string Tipo)> LigacoesDoCodigo(string raiz)
{
    string codigo = string.Join("\n", Directory.GetFiles(raiz, "*.cs", SearchOption.AllDirectories).Where(a => !Regex.IsMatch(a.Substring(raiz.Length), @"^\\(bin|obj)\\")).Select(a => File.ReadAllText(a)));
    var lista = new List<(string, string, string)>();
    foreach (Type t in tipos.Where(t => t.IsClass))
    {
        string corpo = Regex.Match(codigo, $@"class {t.Name}\b.*?(?=\r?\n    \}}|\z)", RegexOptions.Singleline).Value;
        if (tipos.Contains(t.BaseType)) lista.Add((t.Name, t.BaseType!.Name, "herança"));
        foreach (Type i in t.GetInterfaces().Where(i => tipos.Contains(i) && t.BaseType?.GetInterfaces().Contains(i) != true)) lista.Add((t.Name, i.Name, "contrato"));
        foreach (PropertyInfo p in t.GetProperties(Todos))
        {
            Type? item = p.PropertyType.IsGenericType ? p.PropertyType.GetGenericArguments()[0] : null;
            if (item != null && tipos.Contains(item)) lista.Add((t.Name, item.Name, Regex.IsMatch(corpo, $@"new {item.Name}\(") ? "composição" : "agregação"));
            else if (p.PropertyType.IsClass && tipos.Contains(p.PropertyType)) lista.Add((t.Name, p.PropertyType.Name, "associação"));
        }
    }
    return lista;
}
void Caso(string texto, Func<bool> teste)
{
    string obs = "";
    bool ok = false;
    try { ok = teste(); }
    catch (Exception e) { obs = " (" + (e.InnerException ?? e).Message.Split('\n')[0].Trim() + ")"; }
    feitos++;
    if (ok) certos++;
    Console.WriteLine($"{(ok ? "C" : "E")}|  {texto,-48}{(ok ? "certo" : "confira  <--" + obs)}");
}
IEnumerable<Type> Bases(Type t) { for (Type? b = t.BaseType; b != null; b = b.BaseType) yield return b; }
// Monta um objeto com o construtor da dupla: o ano é reconhecido pelo nome; o outro inteiro é o limite.
object Novo(Type tipo, int limite)
{
    ConstructorInfo c = tipo.GetConstructors().OrderByDescending(x => x.GetParameters().Length).First();
    return c.Invoke(c.GetParameters().Select(p => p.ParameterType == typeof(int) ? (p.Name!.Contains("ano", StringComparison.OrdinalIgnoreCase) ? 2020 : limite)
        : p.ParameterType == typeof(string) ? (object)"TESTE-01" : Activator.CreateInstance(p.ParameterType)!).ToArray());
}
bool Recusa(Action acao)
{
    try { acao(); return false; }
    catch (TargetInvocationException) { return true; }
}
string Tipo(Type t) => t == typeof(int) ? "int" : t == typeof(string) ? "string" : t == typeof(bool) ? "bool" : t == typeof(double) ? "double" : t == typeof(void) ? "" : t.IsArray ? Tipo(t.GetElementType()!) + "[]"
    : t.IsGenericType ? $"{t.Name.Split('`')[0]}<{string.Join(", ", t.GetGenericArguments().Select(Tipo))}>" : t.Name;
List<string> Linhas(Type t)
{
    string Recebe(MethodBase m) => string.Join(", ", m.GetParameters().Select(p => $"{p.Name}: {Tipo(p.ParameterType)}"));
    var l = t.GetFields(Todos).Where(f => !f.Name.Contains('<')).Select(f => $"{(f.IsPublic ? "+" : "-")} {f.Name}: {Tipo(f.FieldType)}{(f.IsLiteral ? " = " + f.GetRawConstantValue() : "")}").ToList();
    l.AddRange(t.GetProperties(Todos).Select(p => $"{(p.GetMethod?.IsPublic == true ? "+" : "-")} {p.Name}: {Tipo(p.PropertyType)}"));
    l.AddRange(t.GetConstructors(Todos).Where(c => !c.IsStatic).Select(c => $"{(c.IsPublic ? "+" : "-")} {t.Name}({Recebe(c)})"));
    l.AddRange(t.GetMethods(Todos).Where(m => !m.IsSpecialName && !m.Name.Contains('<')).Select(m => $"{(m.IsPublic ? "+" : "-")} {m.Name}({Recebe(m)}){(m.ReturnType == typeof(void) ? "" : ": " + Tipo(m.ReturnType))}"));
    return l;
}
// Sem espaços, sem ": void" e sem o valor do const: as duas formas valem no diagrama.
string Simples(string l) => Regex.Replace(Regex.Replace(l, @"\s+", ""), @"(:void|(?<=^-.*:\w+)=.*)$", "");
List<string> Textos(string v)
{
    string semHtml = Regex.Replace(Regex.Replace(v, @"<br\s*/?>|</(div|p|tr|li)>", "\n"), @"</?[a-z][^<>]*>", "");
    return WebUtility.HtmlDecode(semHtml).Split('\n').Select(x => x.Replace('\u00a0', ' ').Trim()).Where(x => x != "").ToList();
}
List<XElement> Paginas(string arquivo)
{
    var paginas = new List<XElement>();
    foreach (XElement d in XDocument.Load(arquivo).Descendants("diagram"))
    {
        XElement pagina = d;
        if (!d.HasElements && d.Value.Trim() != "")   // o draw.io também grava a página comprimida
        {
            using var z = new DeflateStream(new MemoryStream(Convert.FromBase64String(d.Value.Trim())), CompressionMode.Decompress);
            pagina = XElement.Parse(Uri.UnescapeDataString(new StreamReader(z).ReadToEnd()));
        }
        paginas.Add(pagina);
    }
    return paginas;
}
'@

$cores = @{ T = 'Cyan'; C = 'Green'; E = 'Red'; A = 'Yellow'; I = 'Gray' }
function Write-Linha([string]$Linha) {
    if ($Linha -match '^([TCEAI])\|(.*)$') {
        if ($Matches[1] -eq 'T') { Write-Host '' }
        Write-Host $Matches[2] -ForegroundColor $cores[$Matches[1]]
    }
    elseif ($Linha.Trim()) { Write-Host $Linha }
}
function Write-Caso([bool]$Ok, [string]$Texto) { if ($Ok) { Write-Linha ('C|  {0,-60}certo' -f $Texto) } else { Write-Linha ('E|  {0,-60}confira  <--' -f $Texto) } }
function Invoke-Programa([string]$Exe, [string]$Digita) {
    Push-Location (Split-Path $Exe)
    try { $tela = @($Digita, '0', '0' | & $Exe 2>$null); [pscustomobject]@{ Tela = $tela; Codigo = $LASTEXITCODE } } finally { Pop-Location }
}
function Get-Texto([string]$Arquivo) { [IO.File]::ReadAllText($Arquivo) }
function Get-Igual([string]$Texto) { try { $Texto | ConvertFrom-Json | ConvertTo-Json -Depth 6 -Compress } catch { '' } }
function Get-Ordem([string]$Texto, [int]$Numero) { try { @($Texto | ConvertFrom-Json | ForEach-Object { $_ }) | Where-Object { $_.Numero -eq $Numero } | Select-Object -First 1 } catch { $null } }

$Pasta = $Pasta.TrimEnd('\', '"')
$csproj = Get-ChildItem -LiteralPath $Pasta -Filter *.csproj -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $csproj) {
    Write-Host "Não encontrei um projeto (.csproj) em: $Pasta" -ForegroundColor Red
    exit 2
}
$temp = Join-Path ([IO.Path]::GetTempPath()) ('SA2_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$saidaAntes = [Console]::OutputEncoding
try {
    [Console]::OutputEncoding = New-Object Text.UTF8Encoding $false
    # A cópia: o código, o arquivo do projeto e o ordens.json, sem bin e obj.
    $raiz = $csproj.Directory.FullName
    $fontes = @(Get-ChildItem -LiteralPath $raiz -Recurse -Filter *.cs | Where-Object { $_.FullName.Substring($raiz.Length) -notmatch '^\\(bin|obj|\.vs)\\' })
    foreach ($f in $fontes + $csproj + @(Get-ChildItem -LiteralPath $raiz -Filter ordens.json)) {
        $destino = Join-Path "$temp\aluno" $f.FullName.Substring($raiz.Length + 1)
        New-Item -ItemType Directory -Path (Split-Path $destino) -Force | Out-Null
        Copy-Item -LiteralPath $f.FullName -Destination $destino
    }
    New-Item -ItemType Directory -Path "$temp\conferidor" | Out-Null
    [IO.File]::WriteAllText("$temp\conferidor\Program.cs", $fonte)
    [IO.File]::WriteAllText("$temp\conferidor\Conferidor.csproj", '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net10.0</TargetFramework><ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable></PropertyGroup></Project>')

    $saida = dotnet build "$temp\aluno\$($csproj.Name)" --nologo -v q
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'O projeto NÃO compila:' -ForegroundColor Red
        $saida | Where-Object { $_ -match ': error ' } | ForEach-Object { ($_ -replace [regex]::Escape("$temp\aluno\"), '') -replace '\s*\[.*\]\s*$', '' } | Select-Object -Unique -First 5 | ForEach-Object { Write-Host "  $($_.Trim())" }
        exit 1
    }
    $saida = dotnet build "$temp\conferidor\Conferidor.csproj" -o "$temp\conferidor\pronto" --nologo -v q
    if ($LASTEXITCODE -ne 0) { Write-Host 'O conferidor não compilou neste computador. Confira à mão.' -ForegroundColor Red; $saida | Select-Object -First 3; exit 3 }
    [Console]::OutputEncoding = New-Object Text.UTF8Encoding $false   # o dotnet build pode mudar a codificação do Terminal

    Write-Host "Projeto: $($csproj.BaseName)"
    $exe = (Get-ChildItem "$temp\aluno\bin" -Recurse -Filter "$($csproj.BaseName).exe" | Select-Object -First 1).FullName
    $daClasse = @(& "$temp\conferidor\pronto\Conferidor.exe" ([IO.Path]::ChangeExtension($exe, '.dll')) $raiz)
    $novas = @($daClasse | Where-Object { $_ -like 'N|*' } | ForEach-Object { $_.Substring(2) })
    $json = "$temp\aluno\ordens.json"
    $temJson = Test-Path -LiteralPath $json
    $antes = if ($temJson) { Get-Texto $json } else { '' }
    $da111 = Get-Ordem $antes $Ordem

    # ---- o programa, quatro vezes
    Write-Linha 'T|A tela (linhas do equipamento novo e da ordem nova):'
    $um = Invoke-Programa $exe '0'
    $procura = "^\s*$Ordem\b|ordens gravadas|parou na linha"
    if ($da111) { $procura += '|' + [regex]::Escape(($da111.Equipamento -replace '\d+$', '')) }
    $mostra = @($um.Tela | Where-Object { $_ -match $procura })
    $mostra | ForEach-Object { Write-Host "  $_" }
    if ($um.Codigo -ne 0) { Write-Linha 'E|  O programa parou antes do fim. Execute no Visual Studio para ler a mensagem.' }

    Write-Linha 'T|O arquivo (CR02):'
    if (-not $temJson) { Write-Linha 'E|  Não achei o ordens.json na pasta do projeto.' }
    elseif (-not $da111) { Write-Linha "E|  Não achei a ordem $Ordem no ordens.json, ou o arquivo está com erro." }
    else {
        Write-Linha "I|  Ordem ${Ordem}: $($da111.Equipamento), $($da111.Tecnico), $($da111.Status), $(($da111.Servicos | ForEach-Object { "$($_.Descricao) ($($_.Minutos) min)" }) -join ' + ')"
        Write-Caso ($um.Codigo -eq 0 -and (Get-Igual $antes) -ne '' -and (Get-Igual $antes) -ceq (Get-Igual (Get-Texto $json))) 'Abrir e fechar: todas as ordens voltam iguais'
        if ($da111.Status -ne 'Concluida') {
            Invoke-Programa $exe "$Ordem" | Out-Null
            $ficou = (Get-Ordem (Get-Texto $json) $Ordem).Status -eq 'Concluida'
            $deNovo = Invoke-Programa $exe '0'
            Write-Caso ($ficou -and @($deNovo.Tela | Where-Object { $_ -match "^\s*$Ordem\b.*Conclu" }).Count -gt 0) "Concluir a $Ordem, fechar e abrir: continua concluída"
        }
        else { Write-Linha "I|  A $Ordem já está concluída no arquivo: o teste de concluir não foi feito." }
        [IO.File]::WriteAllText($json, ($antes -replace "(`"Numero`": $Ordem)\s*,", '$1'))
        $antesDoErro = @(Get-ChildItem "$temp\aluno" -Filter *.json).Count
        $comErro = Invoke-Programa $exe '0'
        Write-Caso ($comErro.Codigo -eq 0) 'Arquivo sem uma vírgula: o programa não para'
        Write-Caso (@($comErro.Tela | Where-Object { $_ -match 'linha \d+|arquivo|json' }).Count -gt 0) 'Arquivo sem uma vírgula: há um aviso na tela'
        Write-Caso (@(Get-ChildItem "$temp\aluno" -Filter *.json).Count -gt $antesDoErro) 'Arquivo sem uma vírgula: ficou uma cópia'
    }

    # ---- o que mudou desde a Aula 11
    $temGit = (Get-Command git -ErrorAction SilentlyContinue) -and (Test-Path -LiteralPath (Join-Path $raiz '.git'))
    Write-Linha 'T|O que mudou para o equipamento entrar (CR01):'
    if ($temGit -and $novas.Count) {
        $arqNova = $fontes | Where-Object { $_.BaseName -eq $novas[0] } | Select-Object -First 1
        $rel = if ($arqNova) { $arqNova.FullName.Substring($raiz.Length + 1) -replace '\\', '/' } else { '' }
        $entrou = if ($rel) { git -C $raiz log --diff-filter=A --format=%h -- $rel | Select-Object -Last 1 }
        $base = if ($entrou) { "$entrou~1" } else { 'HEAD' }
        $mudou = @(git -C $raiz -c core.quotepath=false diff --name-status $base -- '*.cs') + @(git -C $raiz -c core.quotepath=false ls-files --others --exclude-standard -- '*.cs' | ForEach-Object { "A`t$_" })
        foreach ($m in $mudou) {
            $partes = $m -split "`t"
            if ($partes[0] -like 'A*') { Write-Linha "C|  arquivo novo: $($partes[-1])" }
            elseif ($partes[-1] -eq 'Program.cs') { Write-Linha 'C|  mudou: Program.cs' }
            else { Write-Linha "A|  mudou uma classe que já existia: $($partes[-1])" }
        }
    }
    elseif (-not $temGit) { Write-Linha 'A|  Não há repositório na pasta do projeto: compare com o projeto da Aula 11.' }
    else { Write-Linha 'A|  Sem a classe nova, não há o que comparar.' }

    $daClasse | Where-Object { $_ -notlike 'N|*' } | ForEach-Object { Write-Linha $_ }

    Write-Linha 'T|Para ler o código (CR04):'
    $achou = $false
    $maquinas = (@('Prensa', 'Torno') + $novas) -join '|'
    foreach ($f in $fontes) {
        $nome = $f.FullName.Substring($raiz.Length + 1)
        $linhas = @(Get-Content -LiteralPath $f.FullName -Encoding UTF8)
        $inicio = $null
        $metodo = ''
        for ($i = 0; $i -lt $linhas.Count; $i++) {
            $l = ($linhas[$i] -replace '"[^"]*"', '""') -replace '//.*$', ''
            $aviso = ''
            if ($l -match "\b(is|as)\s+($maquinas)\b|GetType\(\)|typeof\(|\bif\b.*\b(Nome|Tipo)\s*==\s*`"`"") { $aviso = 'pergunta o tipo ou o nome: era para o objeto responder?' }
            elseif ($l -match '^\s*catch\b' -and (($linhas[($i + 1)..($i + 3)] -join ' ') -match '^\s*\{\s*\}')) { $aviso = 'catch vazio: o erro some sem aviso' }
            elseif ($l -match '\b(int|string|bool|double|var|[A-Z]\w*(<\w+>)?)\s+([a-z]\w?)\s*(=[^=>]|;|\{)' -and $Matches[3] -notin 'i') { $aviso = "nome curto: $($Matches[3])" }
            if ($aviso) { Write-Linha "A|  $nome, linha $($i + 1): $aviso"; $achou = $true }
            if ($l -match '^\s*(public|private)\s+(?!class|enum|abstract class|interface)[\w\[\]<> ]*?\s*(\w+)\s*\([^)]*\)[^;]*$') { $inicio = $i; $metodo = $Matches[2]; $recuo = $l.Length - $l.TrimStart().Length }
            elseif ($null -ne $inicio -and $l -match '^\s*\}\s*$' -and ($l.Length - $l.TrimStart().Length) -eq $recuo) {
                if ($i - $inicio + 1 -gt 25) { Write-Linha "A|  ${nome}: o método $metodo tem $($i - $inicio + 1) linhas"; $achou = $true }
                $inicio = $null
            }
        }
    }
    if (-not $achou) { Write-Linha 'I|  Nenhum if por tipo, catch vazio, nome curto ou método com mais de 25 linhas.' }

    Write-Linha 'T|Repositório:'
    if ($temGit) {
        git -C $raiz log --oneline -12 | ForEach-Object { Write-Host "  $_" }
        Write-Host '  Commits por pessoa:'
        git -C $raiz shortlog -sn HEAD | ForEach-Object { Write-Host "  $_" }
        git -C $raiz status -sb | ForEach-Object { Write-Host "  $_" }
    }
    else { Write-Linha 'A|  Não há repositório na pasta do projeto.' }
}
finally {
    [Console]::OutputEncoding = $saidaAntes
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Recurse -Force }
}
