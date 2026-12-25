<#
  Conferir_SA1.ps1 - conferidor opcional da entrega da SA1 de Programação Back-End (só para o docente).
  Executa o programa do aluno, aplica os 14 casos da tabela de testes nas classes dele, compara o código com o diagrama
  e mostra o que olhar no código e no histórico do Git.
  Trabalha numa cópia temporária: não muda nada no projeto do aluno.

  Uso, no Terminal:
    powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA1.ps1 -Pasta "C:\...\BE\SA1_CadastroDaOficina"
#>
param([Parameter(Mandatory = $true)][string]$Pasta)

# O conferidor: abre o programa compilado do aluno e experimenta as classes.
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
Type? maquina = tipos.FirstOrDefault(t => t.Name == "Maquina");
Type? ordem = tipos.FirstOrDefault(t => t.Name == "OrdemDeServico");
int certos = 0, feitos = 0;

Console.WriteLine("T|Tabela de testes, nas classes do aluno (CR02):");
if (maquina == null) Console.WriteLine("A|  Não há uma classe com o nome Maquina: os casos 1 a 14 não foram aplicados.");
else
{
    Caso(1, "Limite gravado de fora: não compila", () => Fechado(maquina, "LimiteDeTemperatura"));
    Caso(2, "Status gravado de fora: não compila", () => Fechado(maquina, "Status"));
    Caso(3, "Limite -300: recusa", () => Recusa(() => NovaMaquina(-300, 2015)));
    Caso(4, "Limite 2012, trocado com o ano: recusa", () => Recusa(() => NovaMaquina(2012, 70)));
    Caso(5, "Leitura 900: recusa e guarda a anterior", () => RecusaLeitura(900));
    Caso(6, "Leitura -1: recusa e guarda a anterior", () => RecusaLeitura(-1));
    Caso(7, "Leitura 0: aceita", () => AceitaLeitura(0));
    Caso(8, "Leitura 150: aceita", () => AceitaLeitura(150));
    Caso(9, "Leitura 151: recusa e guarda a anterior", () => RecusaLeitura(151));
    if (ordem == null) Console.WriteLine("A|  Não há uma classe com o nome OrdemDeServico: os casos 10 a 14 não foram aplicados.");
    else
    {
        Caso(10, "Status da ordem gravado de fora: não compila", () => Fechado(ordem, "Status"));
        Caso(11, "Concluir uma ordem Aberta: recusa", () => Recusa(() => Chama(NovaOrdem(), "Concluir")));
        Caso(12, "Iniciar sem técnico: recusa", () => Recusa(() => Chama(NovaOrdem(), "Iniciar", "")));
        Caso(13, "Iniciar uma ordem Concluída: recusa", () =>
        {
            object o = NovaOrdem();
            Chama(o, "Iniciar", "Carla Dias");
            Chama(o, "Concluir");
            return Recusa(() => Chama(o, "Iniciar", "Davi Reis"));
        });
        Caso(14, "Iniciar uma ordem Aberta, com técnico: aceita", () =>
        {
            object o = NovaOrdem();
            string antes = Valor(o, "Status");
            Chama(o, "Iniciar", "Carla Dias");
            return Valor(o, "Status") != antes && Valor(o, "Tecnico") == "Carla Dias";
        });
    }
    Console.WriteLine($"I|Casos certos: {certos} de {feitos}");
}

// ---- o que o código tem, escrito como no diagrama
Console.WriteLine("T|Diagrama comparado com o código (CR03):");
var caixas = tipos.Where(t => t.IsEnum || t.IsClass).OrderBy(t => t.IsEnum).ThenBy(t => t.Name).Select(t => (t.Name, Linhas: t.IsEnum ? Enum.GetNames(t).ToList() : Linhas(t), t.IsEnum)).ToList();
foreach (var c in caixas)
{
    Console.WriteLine(c.IsEnum ? $"I|  {c.Name} (lista): {string.Join(", ", c.Linhas)}" : $"I|  {c.Name}: {c.Linhas.Count(l => !l.Contains('('))} dados e {c.Linhas.Count(l => l.Contains('('))} métodos");
}
string[] desenhos = Directory.Exists(args[1]) ? Directory.GetFiles(args[1], "*.drawio", SearchOption.AllDirectories) : [];
if (desenhos.Length == 0) Console.WriteLine("A|  Não há arquivo .drawio no projeto: confira o diagrama com a lista D1 a D6.");
else
{
    string arquivo = desenhos.OrderByDescending(File.GetLastWriteTime).First();
    Console.WriteLine($"I|  Arquivo: {Path.GetFileName(arquivo)}");
    var desenho = Textos(arquivo);
    var esperado = caixas.SelectMany(c => c.Linhas.Append(c.Name)).Select(Simples).ToHashSet();
    var faltam = caixas.SelectMany(c => c.Linhas.Append(c.Name).Where(l => !desenho.Any(d => Simples(d) == Simples(l))).Select(l => $"{c.Name} -> {l}")).ToList();
    var sobram = desenho.Where(d => Regex.IsMatch(d, @"^[+\-#~]") && !esperado.Contains(Simples(d))).ToList();
    foreach (string f in faltam) Console.WriteLine($"A|  No código, e não achei no diagrama: {f}");
    foreach (string s in sobram) Console.WriteLine($"A|  No diagrama, e não achei no código: {s}");
    if (faltam.Count + sobram.Count == 0) Console.WriteLine("C|  Todas as linhas do código estão no diagrama, e nenhuma sobra.");
    string png = Path.ChangeExtension(arquivo, ".png");
    if (!File.Exists(png)) Console.WriteLine("A|  Não achei a imagem .png com o mesmo nome.");
    else if (File.GetLastWriteTime(png) < File.GetLastWriteTime(arquivo).AddMinutes(-1)) Console.WriteLine("A|  A imagem .png é mais antiga que o .drawio: foi exportada de novo?");
}

void Caso(int numero, string texto, Func<bool> teste)
{
    string obs = "";
    bool ok = false;
    try { ok = teste(); }
    catch (Exception e) { obs = " (" + (e.InnerException ?? e).Message.Split('\n')[0].Trim() + ")"; }
    feitos++;
    if (ok) certos++;
    Console.WriteLine($"{(ok ? "C" : "E")}|{numero,4}  {texto,-48}{(ok ? "certo" : "confira  <--" + obs)}");
}

// Monta um objeto com o construtor do aluno: cada valor entra pelo tipo e, se há dois inteiros, pela ordem limite e ano.
object NovaMaquina(int limite = 80, int ano = 2015) => Novo(maquina!, new Queue<int>(new[] { limite, ano }), null);
object NovaOrdem() => Novo(ordem!, new Queue<int>(new[] { 900, 1 }), NovaMaquina());
object Novo(Type tipo, Queue<int> inteiros, object? daMaquina)
{
    ConstructorInfo c = tipo.GetConstructors().OrderByDescending(x => x.GetParameters().Length).First();
    object?[] valores = c.GetParameters().Select(p => p.ParameterType == typeof(int) ? inteiros.Dequeue()
        : p.ParameterType == typeof(string) ? "PRENSA-90" : p.ParameterType == maquina ? daMaquina : Activator.CreateInstance(p.ParameterType)).ToArray();
    return c.Invoke(valores);
}
object? Chama(object o, string metodo, params object[] valores) =>
    (o.GetType().GetMethod(metodo) ?? throw new MissingMethodException($"não achei o método {metodo}")).Invoke(o, valores);
PropertyInfo Dado(Type t, string nome) => t.GetProperty(nome) ?? throw new MissingMemberException($"não achei o dado {nome}");
string Valor(object o, string dado) => Dado(o.GetType(), dado).GetValue(o)?.ToString() ?? "";
bool Fechado(Type t, string dado) => Dado(t, dado).SetMethod?.IsPublic != true;
bool Recusa(Action acao)
{
    try { acao(); return false; }
    catch (TargetInvocationException) { return true; }
}
bool RecusaLeitura(int t)
{
    object m = NovaMaquina();
    Chama(m, "RegistrarLeitura", 60);
    return Recusa(() => Chama(m, "RegistrarLeitura", t)) && Valor(m, "UltimaLeitura") == "60";
}
bool AceitaLeitura(int t)
{
    object m = NovaMaquina();
    Chama(m, "RegistrarLeitura", t);
    return Valor(m, "UltimaLeitura") == t.ToString();
}
string Tipo(Type t) => t == typeof(int) ? "int" : t == typeof(string) ? "string" : t == typeof(bool) ? "bool" : t == typeof(double) ? "double" : t == typeof(void) ? "" : t.IsArray ? Tipo(t.GetElementType()!) + "[]" : t.Name;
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
List<string> Textos(string arquivo)
{
    var linhas = new List<string>();
    foreach (XElement d in XDocument.Load(arquivo).Descendants("diagram"))
    {
        XElement pagina = d;
        if (!d.HasElements && d.Value.Trim() != "")   // o draw.io também grava a página comprimida
        {
            using var z = new DeflateStream(new MemoryStream(Convert.FromBase64String(d.Value.Trim())), CompressionMode.Decompress);
            pagina = XElement.Parse(Uri.UnescapeDataString(new StreamReader(z).ReadToEnd()));
        }
        foreach (string v in pagina.Descendants().Select(c => (string?)c.Attribute("value") ?? "").Where(v => v != ""))
        {
            string semHtml = Regex.Replace(Regex.Replace(v, @"<br\s*/?>|</(div|p|tr|li)>", "\n"), "<[^>]+>", "");
            linhas.AddRange(WebUtility.HtmlDecode(semHtml).Split('\n').Select(x => x.Replace('\u00a0', ' ').Trim()).Where(x => x != ""));
        }
    }
    return linhas;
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

$Pasta = $Pasta.TrimEnd('\', '"')
$csproj = Get-ChildItem -LiteralPath $Pasta -Filter *.csproj -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $csproj) {
    Write-Host "Não encontrei um projeto (.csproj) em: $Pasta" -ForegroundColor Red
    exit 2
}
$temp = Join-Path ([IO.Path]::GetTempPath()) ('SA1_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$saidaAntes = [Console]::OutputEncoding
try {
    [Console]::OutputEncoding = New-Object Text.UTF8Encoding $false
    # A cópia: só o código e o arquivo do projeto, sem bin e obj.
    $raiz = $csproj.Directory.FullName
    $fontes = @(Get-ChildItem -LiteralPath $raiz -Recurse -Filter *.cs | Where-Object { $_.FullName.Substring($raiz.Length) -notmatch '^\\(bin|obj|\.vs)\\' })
    foreach ($f in $fontes + $csproj) {
        $destino = Join-Path "$temp\aluno" $f.FullName.Substring($raiz.Length + 1)
        New-Item -ItemType Directory -Path (Split-Path $destino) -Force | Out-Null
        Copy-Item -LiteralPath $f.FullName -Destination $destino
    }
    New-Item -ItemType Directory -Path "$temp\conferidor" | Out-Null
    [IO.File]::WriteAllText("$temp\conferidor\Program.cs", $fonte)
    [IO.File]::WriteAllText("$temp\conferidor\Conferidor.csproj", '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net10.0</TargetFramework><ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable></PropertyGroup></Project>')

    $saida = dotnet build "$temp\aluno\$($csproj.Name)" -o "$temp\pronto" --nologo -v q
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'O projeto NÃO compila:' -ForegroundColor Red
        $saida | Where-Object { $_ -match ': error ' } | ForEach-Object { ($_ -replace [regex]::Escape("$temp\aluno\"), '') -replace '\s*\[.*\]\s*$', '' } | Select-Object -Unique -First 5 | ForEach-Object { Write-Host "  $($_.Trim())" }
        exit 1
    }
    $saida = dotnet build "$temp\conferidor\Conferidor.csproj" -o "$temp\conferidor\pronto" --nologo -v q
    if ($LASTEXITCODE -ne 0) { Write-Host 'O conferidor não compilou neste computador. Confira à mão.' -ForegroundColor Red; $saida | Select-Object -First 3; exit 3 }

    Write-Host "Projeto: $($csproj.BaseName)"
    Write-Host ''
    Write-Host 'Tela do programa:' -ForegroundColor Cyan
    $exe = Get-ChildItem "$temp\pronto" -Filter "$($csproj.BaseName).exe" | Select-Object -First 1
    [Console]::OutputEncoding = New-Object Text.UTF8Encoding $false   # o dotnet build pode mudar a codificação do Terminal
    $tela = & $exe.FullName 2>$null
    $codigo = $LASTEXITCODE
    $tela | ForEach-Object { Write-Host "  $_" }
    if ($codigo -ne 0) { Write-Host '  O programa parou antes do fim. Sobrou uma linha de teste?' -ForegroundColor Yellow }

    & "$temp\conferidor\pronto\Conferidor.exe" (Join-Path "$temp\pronto" "$($csproj.BaseName).dll") $raiz | ForEach-Object { Write-Linha $_ }

    Write-Linha 'T|Para ler o código (CR01 e CR04):'
    $achou = $false
    foreach ($f in $fontes) {
        $nome = $f.FullName.Substring($raiz.Length + 1)
        $linhas = @(Get-Content -LiteralPath $f.FullName -Encoding UTF8)
        $inicio = $null
        $metodo = ''
        for ($i = 0; $i -lt $linhas.Count; $i++) {
            $l = ($linhas[$i] -replace '"[^"]*"', '""') -replace '//.*$', ''
            $aviso = ''
            if ($l -match '\b(string|int|double)\[\]\s+\w+') { $aviso = 'vetor de texto ou de número: sobrou do programa antigo?' }
            elseif ($l -match '\b150\b' -and $l -notmatch '\bconst\b' -and $l -notmatch '\bnew\s+Maquina\b|RegistrarLeitura') { $aviso = 'o 150 fora de uma constante' }
            elseif ($l -match '\b(int|string|bool|double|Maquina|OrdemDeServico)\s+(\w{1,2})\s*(=|;|\{)' -and $Matches[2] -ne 'i') { $aviso = "nome curto: $($Matches[2])" }
            if ($aviso) { Write-Linha "A|  $nome, linha $($i + 1): $aviso"; $achou = $true }
            if ($l -match '^\s*public\s+(?!class|enum)[\w\[\]]*\s*(\w+)\s*\([^)]*\)\s*$') { $inicio = $i; $metodo = $Matches[1]; $recuo = $l.Length - $l.TrimStart().Length }
            elseif ($null -ne $inicio -and $l -match '^\s*\}\s*$' -and ($l.Length - $l.TrimStart().Length) -eq $recuo) {
                if ($i - $inicio + 1 -gt 20) { Write-Linha "A|  ${nome}: o método $metodo tem $($i - $inicio + 1) linhas"; $achou = $true }
                $inicio = $null
            }
        }
    }
    if (-not $achou) { Write-Linha 'I|  Nenhum vetor antigo, número solto, nome curto ou método com mais de 20 linhas.' }
    Write-Linha "I|  Arquivos: $(($fontes | ForEach-Object { $_.FullName.Substring($raiz.Length + 1) }) -join ', ')"

    Write-Linha 'T|Repositório:'
    $temGit = Get-Command git -ErrorAction SilentlyContinue
    if ($temGit -and (Test-Path -LiteralPath (Join-Path $raiz '.git'))) {
        git -C $raiz log --oneline -20 | ForEach-Object { Write-Host "  $_" }
        git -C $raiz status -sb | ForEach-Object { Write-Host "  $_" }
    }
    else { Write-Linha 'A|  Não há repositório na pasta do projeto.' }
}
finally {
    [Console]::OutputEncoding = $saidaAntes
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Recurse -Force }
}
