# -*- coding: utf-8 -*-
"""Servidor, cartões e testes da Aula 18 de Programação Back-End (entrega da SA3: parecer sobre o framework e prova prática de HTTP).

Sequência: fato, fonte, por isso (AT01, papel); o parecer (AT02); o painel (AT03); a prova prática de HTTP, com a API da sala de esportes
(AT04); a recuperação (AT05); por dentro do servidor da prova (AT06); o parecer com começos de frase (AT07).

A API da prova anota cada pedido num comprovante, com o nome e o cartão da pessoa. Ela não diz o que fez: explicar é trabalho de quem faz a
prova. Escola, pessoas e materiais são fictícios.

Uso: python codigo_be_a018.py            compila, liga e testa tudo; guarda as respostas em build/be_a018/execucoes.json
     python codigo_be_a018.py gerar      só grava os arquivos nas pastas da aula
"""
import json
import re
import shutil
import subprocess
import sys
import time
from http.client import HTTPConnection
from urllib.parse import quote, urlencode

import codigo_a005 as c5
import codigo_be_a013 as c13
import codigo_be_a014 as c14
import codigo_be_base as base
from codigo_be_a001 import UC

AULA = UC / 'Aula_018'
ALUNO = AULA / 'Codigo_Fonte'
AVAL = AULA / 'Avaliacao'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a018'
API, PORTA, L = 'AT04_SalaDeEsportes', 5080, '/api/materiais'

# ---------------------------------------------------------------- os dados e os cartões da prova
CAMPOS = ('id', 'nome', 'esporte', 'armario', 'quantidade')
MATERIAIS = [(1, 'Bola de futsal', 'Futsal', 1, 6), (2, 'Colete azul', 'Futsal', 1, 12), (3, 'Bola de basquete', 'Basquete', 2, 5),
             (4, 'Tabuleiro de xadrez', 'Xadrez', 4, 8), (5, 'Bola de handebol', 'Handebol', 2, 4), (6, 'Cone de treino', 'Futsal', 3, 20),
             (7, 'Relógio de xadrez', 'Xadrez', 4, 3), (8, 'Rede do gol', 'Handebol', 3, 2), (9, 'Placar de mesa', 'Basquete', 3, 1)]
DADOS = json.dumps([dict(zip(CAMPOS, m)) for m in MATERIAIS], ensure_ascii=False, indent=2) + '\n'
# cartão: o filtro; o material novo; (ficha, quantidade nova, a notícia); (ficha que sai, a notícia); a ficha que não existe
CARTOES = {
    'A': dict(filtro='Futsal', novo=('Colete verde', 'Futsal', 1, 10), muda=(3, 4, 'Uma bola de basquete furou.'), sai=(7, 'O relógio de xadrez foi doado.'), falta=40),
    'B': dict(filtro='Xadrez', novo=('Bola mirim', 'Handebol', 2, 5), muda=(6, 18, 'Dois cones de treino sumiram.'), sai=(9, 'O placar de mesa quebrou.'), falta=50),
    'C': dict(filtro='Handebol', novo=('Livro de xadrez', 'Xadrez', 4, 6), muda=(2, 11, 'Um colete azul rasgou.'), sai=(4, 'Os tabuleiros foram para outra escola.'), falta=60),
    'D': dict(filtro='Basquete', novo=('Apito', 'Futsal', 3, 4), muda=(4, 9, 'Chegou mais um tabuleiro de xadrez.'), sai=(8, 'As redes do gol rasgaram.'), falta=70),
    'E': dict(filtro='Futsal', novo=('Bolsa de bolas', 'Basquete', 2, 3), muda=(5, 3, 'Uma bola de handebol se perdeu.'), sai=(6, 'Os cones foram doados.'), falta=80),
    'F': dict(filtro='Xadrez', novo=('Joelheira', 'Handebol', 3, 8), muda=(1, 7, 'Chegou mais uma bola de futsal.'), sai=(3, 'As bolas de basquete foram para outra escola.'), falta=90),
}


def pedidos_do_cartao(k):
    """As cinco respostas certas: (método, endereço, corpo, código)."""
    c = CARTOES[k]
    return [('GET', f'{L}?esporte={c["filtro"]}', None, 200), ('POST', L, dict(zip(CAMPOS[1:], c['novo'])), 201), ('PATCH', f'{L}/{c["muda"][0]}', {'quantidade': c['muda'][1]}, 200),
            ('DELETE', f'{L}/{c["sai"][0]}', None, 204), ('GET', f'{L}/{c["falta"]}', None, 404)]


# ---------------------------------------------------------------- o servidor, em C#
PROGRAM = '''using PROJETO.Materiais;
using PROJETO.Paginas;
using PROJETO.Prova;
using PROJETO.Servidor;

// A sala de esportes da escola. Na prova é só ligar e conversar com ela, pelo Postman, pelo Insomnia ou pelo Pedidos.http.
// Comece no navegador, em http://localhost:5080, com o seu nome e a letra do seu cartão.

const string Endereco = "http://localhost:5080";

var builder = WebApplication.CreateBuilder(args);
builder.Logging.ClearProviders();
builder.WebHost.UseUrls(Endereco);
builder.Services.ConfigureHttpJsonOptions(Json.Configurar);
var app = builder.Build();

// Os materiais ficam na memória: ao ligar de novo, tudo volta ao começo.
Cadastro cadastro = new Cadastro(Path.Combine(app.Environment.ContentRootPath, "materiais.json"));
Comprovante comprovante = new Comprovante(app.Environment.ContentRootPath, Endereco);

app.Use(comprovante.Anotar);                 // cada pedido à API vai para o comprovante
app.UseStatusCodePages(Avisos.Escrever);     // 404 e 405 com uma explicação
app.Use(Avisos.TratarErros);                 // 400, 404 e 415 que o nosso código lança
app.UseStaticFiles();                        // o estilo das páginas

// As páginas, para o navegador
app.MapGet("/", () => Pagina(PaginaDaSala.Montar(comprovante, cadastro.Listar(null, null))));
app.MapGet("/comprovante", () => Pagina(PaginaDoComprovante.Montar(comprovante)));
app.MapPost("/comecar", async (HttpRequest pedido) =>
{
    IFormCollection dados = await pedido.ReadFormAsync();
    comprovante.Comecar(dados["nome"].ToString(), dados["cartao"].ToString());
    return Results.Redirect("/");
});

// A API: a lista, uma ficha, criar, trocar tudo, trocar um pedaço e apagar
app.MapGet("/api/materiais", (string? esporte, string? armario) => cadastro.Listar(esporte, armario));
app.MapGet("/api/materiais/{id:int}", (int id) => cadastro.Buscar(id));
app.MapPost("/api/materiais", async (HttpRequest pedido) =>
{
    Material novo = cadastro.Criar(await Corpo.Ler(pedido));
    return Results.Created($"/api/materiais/{novo.Id}", novo);
});
app.MapPut("/api/materiais/{id:int}", async (HttpRequest pedido, int id) => cadastro.TrocarTudo(id, await Corpo.Ler(pedido)));
app.MapPatch("/api/materiais/{id:int}", async (HttpRequest pedido, int id) => cadastro.TrocarParte(id, await Corpo.Ler(pedido)));
app.MapDelete("/api/materiais/{id:int}", (int id) =>
{
    cadastro.Apagar(id);
    return Results.NoContent();
});

try
{
    app.Run();
}
catch (IOException)
{
    Console.WriteLine("Já existe um servidor ligado neste endereço, talvez o de outra aula. Feche a outra janela e execute de novo.");
}

IResult Pagina(string html)
{
    return Results.Content(html, "text/html; charset=utf-8");
}
'''
MATERIAL = '''namespace PROJETO.Materiais
{
    public class Material
    {
        public int Id { get; set; }
        public string Nome { get; set; } = "";
        public string Esporte { get; set; } = "";
        public int Armario { get; set; }
        public int Quantidade { get; set; }
    }
}
'''
FICHA = '''namespace PROJETO.Materiais
{
    // O que chega no corpo do pedido. O "?" quer dizer: pode não ter vindo.
    // Não existe Id aqui: quem escolhe o número da ficha é o servidor.
    public class FichaRecebida
    {
        public string? Nome { get; set; }
        public string? Esporte { get; set; }
        public int? Armario { get; set; }
        public int? Quantidade { get; set; }

        public bool Vazia => Nome == null && Esporte == null && Armario == null && Quantidade == null;
    }
}
'''
CADASTRO = '''using System.Text.Json;
using PROJETO.Servidor;

namespace PROJETO.Materiais
{
    public class Cadastro
    {
        List<Material> Fichas;
        int Proximo;

        public Cadastro(string caminho)
        {
            string texto = File.ReadAllText(caminho);
            Fichas = JsonSerializer.Deserialize<List<Material>>(texto, JsonSerializerOptions.Web) ?? new List<Material>();
            Proximo = Fichas.Count == 0 ? 1 : Fichas.Max(ficha => ficha.Id) + 1;
        }

        public List<Material> Listar(string? esporte, string? armario)
        {
            return Fichas.Where(ficha => Combina(ficha.Esporte, esporte) && Combina(ficha.Armario.ToString(), armario)).ToList();
        }

        public Material Buscar(int id)
        {
            return Fichas.FirstOrDefault(ficha => ficha.Id == id) ?? throw new ErroDoPedido(404, $"Não temos a ficha {id}.");
        }

        public Material Criar(FichaRecebida ficha)
        {
            Conferir(ficha, true);
            Material novo = new Material { Id = Proximo };
            Preencher(novo, ficha);
            Fichas.Add(novo);
            Proximo = Proximo + 1;   // um número apagado não volta a ser usado
            return novo;
        }

        public Material TrocarTudo(int id, FichaRecebida ficha)
        {
            Material material = Buscar(id);
            Conferir(ficha, true);
            Preencher(material, ficha);
            return material;
        }

        public Material TrocarParte(int id, FichaRecebida ficha)
        {
            Material material = Buscar(id);
            Conferir(ficha, false);
            material.Nome = ficha.Nome ?? material.Nome;
            material.Esporte = ficha.Esporte ?? material.Esporte;
            material.Armario = ficha.Armario ?? material.Armario;
            material.Quantidade = ficha.Quantidade ?? material.Quantidade;
            return material;
        }

        public void Apagar(int id)
        {
            Fichas.Remove(Buscar(id));
        }

        // a ficha inteira: o que não veio fica vazio, ou zero
        static void Preencher(Material material, FichaRecebida ficha)
        {
            material.Nome = ficha.Nome ?? "";
            material.Esporte = ficha.Esporte ?? "";
            material.Armario = ficha.Armario ?? 0;
            material.Quantidade = ficha.Quantidade ?? 0;
        }

        static void Conferir(FichaRecebida ficha, bool inteira)
        {
            if (!inteira && ficha.Vazia)
            {
                throw new ErroDoPedido(400, "O corpo não tem nenhum campo da ficha: nome, esporte, armario ou quantidade.");
            }

            if (inteira && ficha.Nome == null || ficha.Nome != null && ficha.Nome.Trim() == "")
            {
                throw new ErroDoPedido(400, "Falta o nome. Sem nome, não há ficha.");
            }

            if (ficha.Quantidade < 0)
            {
                throw new ErroDoPedido(400, "A quantidade não pode ser menor que zero.");
            }
        }

        static bool Combina(string valor, string? filtro)
        {
            return string.IsNullOrWhiteSpace(filtro) || valor.Equals(filtro.Trim(), StringComparison.CurrentCultureIgnoreCase);
        }
    }
}
'''
ANOTACAO = '''namespace PROJETO.Prova
{
    // Um pedido que chegou à API, como vai para o comprovante.
    public class Anotacao
    {
        public string Hora { get; private set; }
        public string Metodo { get; private set; }
        public string Endereco { get; private set; }
        public string Corpo { get; private set; }
        public int Codigo { get; private set; }

        public Anotacao(string metodo, string endereco, string corpo, int codigo)
        {
            Hora = DateTime.Now.ToString("HH:mm:ss");
            Metodo = metodo;
            Endereco = endereco;
            Corpo = corpo;
            Codigo = codigo;
        }
    }
}
'''
COMPROVANTE = '''namespace PROJETO.Prova
{
    // Anota os pedidos feitos à API. Com o nome preenchido, guarda tudo num arquivo de texto, na pasta do projeto.
    public class Comprovante
    {
        string Pasta;

        public string Nome { get; private set; } = "";
        public string Cartao { get; private set; } = "";
        public List<Anotacao> Anotacoes { get; private set; } = new List<Anotacao>();
        public string Arquivo => $"Comprovante_{Cartao}_{string.Concat(Nome.Select(letra => char.IsLetterOrDigit(letra) ? letra : '_'))}.txt";

        public Comprovante(string pasta, string endereco)
        {
            Pasta = pasta;
            Console.WriteLine("SALA DE ESPORTES");
            Console.WriteLine($"Comece no navegador: {endereco}");
            Console.WriteLine($"A API: {endereco}/api/materiais");
            Console.WriteLine("Para desligar, feche esta janela. Ao ligar de novo, os materiais voltam ao começo.");
            Console.WriteLine();
            Console.WriteLine("    Hora      Código  Pedido");
        }

        public void Comecar(string nome, string cartao)
        {
            lock (this)
            {
                Nome = nome.Trim() == "" ? "Sem nome" : nome.Trim();
                Cartao = cartao;
                Guardar($"PROVA DE HTTP: A SALA DE ESPORTES\\nNome: {Nome}\\nCartão: {Cartao}\\nLigou em {DateTime.Now:dd/MM/yyyy HH:mm}");
                Anotacoes.ForEach(anotacao => Guardar(EmTexto(anotacao)));   // o que foi pedido antes de escrever o nome
            }
        }

        public async Task Anotar(HttpContext conversa, RequestDelegate proximo)
        {
            HttpRequest pedido = conversa.Request;
            conversa.Response.Headers.CacheControl = "no-store";

            if (!pedido.Path.StartsWithSegments("/api"))
            {
                await proximo(conversa);
                return;
            }

            pedido.EnableBuffering();   // o corpo é lido duas vezes: aqui e pela API
            string corpo = await new StreamReader(pedido.Body).ReadToEndAsync();
            pedido.Body.Position = 0;
            await proximo(conversa);

            lock (this)
            {
                string endereco = pedido.Path + Uri.UnescapeDataString((pedido.QueryString.Value ?? "").Replace('+', ' '));
                string numaLinha = string.Join(" ", corpo.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries));
                Anotacao anotacao = new Anotacao(pedido.Method, endereco, numaLinha, conversa.Response.StatusCode);
                Anotacoes.Add(anotacao);
                Console.WriteLine($"{Anotacoes.Count,3} {anotacao.Hora}  {anotacao.Codigo,-8}{anotacao.Metodo} {endereco}");
                if (Nome != "") Guardar(EmTexto(anotacao));
            }
        }

        static string EmTexto(Anotacao anotacao)
        {
            string corpo = anotacao.Corpo == "" ? "" : $"\\n               corpo: {anotacao.Corpo}";
            return $"{anotacao.Hora}  {anotacao.Codigo}  {anotacao.Metodo} {anotacao.Endereco}{corpo}";
        }

        void Guardar(string texto)
        {
            File.AppendAllText(Path.Combine(Pasta, Arquivo), texto + "\\n");
        }
    }
}
'''
SALA = '''using PROJETO.Materiais;
using PROJETO.Prova;

namespace PROJETO.Paginas
{
    public class PaginaDaSala
    {
        public static string Montar(Comprovante comprovante, List<Material> materiais)
        {
            if (comprovante.Nome == "")
            {
                return Texto.Pagina("Sala de esportes", """
                    <h1>Sala de esportes</h1>
                    <form method="post" action="/comecar">
                      <label>O seu nome <input name="nome" required maxlength="60" autocomplete="off" autofocus></label>
                      <label>O seu cartão <select name="cartao" required><option value="">escolha</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option></select></label>
                      <button>Começar</button>
                    </form>
                    <p class="rodape">O nome vai para o comprovante da prova, num arquivo deste computador.</p>
                    """);
            }

            string linhas = "";

            foreach (Material material in materiais)
            {
                linhas = linhas + $"<tr><td>{material.Id}</td><td>{Texto.Limpar(material.Nome)}</td><td>{Mostrar(material.Esporte)}</td>"
                    + $"<td>{material.Armario}</td><td class=\\"numero\\">{material.Quantidade}</td></tr>\\n";
            }

            return Texto.Pagina("Sala de esportes", $"""
                <h1>Sala de esportes</h1>
                <p class="quem">{Texto.Limpar(comprovante.Nome)} · Cartão {Texto.Limpar(comprovante.Cartao)} · <a href="/comprovante" target="_blank">ver o meu comprovante</a></p>
                <table>
                <tr><th>Ficha</th><th>Nome</th><th>Esporte</th><th>Armário</th><th>Quantidade</th></tr>
                {linhas}</table>
                <p class="rodape">{materiais.Count} fichas. Mudou alguma coisa pela API? Aperte F5.</p>
                """);
        }

        static string Mostrar(string texto)
        {
            return texto == "" ? "(vazio)" : Texto.Limpar(texto);
        }
    }
}
'''
FOLHA = '''using PROJETO.Prova;

namespace PROJETO.Paginas
{
    public class PaginaDoComprovante
    {
        public static string Montar(Comprovante comprovante)
        {
            string linhas = "";

            foreach (Anotacao anotacao in comprovante.Anotacoes)
            {
                linhas = linhas + $"<tr><td>{anotacao.Hora}</td><td><b>{anotacao.Metodo}</b> {Texto.Limpar(anotacao.Endereco)}<br><small>{Texto.Limpar(anotacao.Corpo)}</small></td>"
                    + $"<td class=\\"numero\\">{anotacao.Codigo}</td></tr>\\n";
            }

            string dono = comprovante.Nome == "" ? "Falta o seu nome: volte para a página inicial." : $"{comprovante.Nome} · Cartão {comprovante.Cartao}";
            string arquivo = comprovante.Nome == "" ? "" : $"O arquivo está na pasta do projeto: {comprovante.Arquivo}";

            return Texto.Pagina("Comprovante", $"""
                <h1>Comprovante da prova de HTTP</h1>
                <p class="quem">{Texto.Limpar(dono)}</p>
                <table>
                <tr><th>Hora</th><th>O pedido e o corpo</th><th>Código</th></tr>
                {linhas}</table>
                <p class="rodape">Pedidos desde que o servidor foi ligado: {comprovante.Anotacoes.Count}. {Texto.Limpar(arquivo)}</p>
                """);
        }
    }
}
'''
TEXTO = '''using System.Text.Encodings.Web;
using System.Text.Unicode;

namespace PROJETO.Paginas
{
    public class Texto
    {
        static HtmlEncoder Codificador = HtmlEncoder.Create(UnicodeRanges.All);

        // Um nome com < ou & não pode virar pedaço da página. Os acentos ficam como estão.
        public static string Limpar(string texto)
        {
            return Codificador.Encode(texto);
        }

        // O começo e o fim são iguais nas duas páginas.
        public static string Pagina(string titulo, string miolo)
        {
            return $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>{titulo}</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                {miolo}
                </body>
                </html>
                """;
        }
    }
}
'''
ESTILO = '''body { font-family: Calibri, Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1F2933; }
h1 { background: #0B4F9E; color: white; padding: 12px 20px; border-radius: 10px; }
table { border-collapse: collapse; width: 100%; font-size: 20px; }
th, td { border-bottom: 1px solid #D5DBE1; padding: 8px 12px; text-align: left; }
.numero { font-weight: bold; font-size: 22px; }
.quem { font-size: 22px; font-weight: bold; }
.rodape { color: #56606B; }
small { font-family: Consolas, monospace; font-size: 15px; color: #56606B; }
form { display: grid; gap: 18px; max-width: 460px; font-size: 22px; }
label { display: grid; gap: 6px; }
input, select, button { font: inherit; padding: 8px 12px; border: 2px solid #56606B; border-radius: 8px; }
button { background: #0B4F9E; color: white; border-color: #0B4F9E; cursor: pointer; }
'''


def troque(texto, *pares):
    for a, b in pares:
        assert texto.count(a) >= 1, a
        texto = texto.replace(a, b)
    return texto


CORPO = troque(c14.CORPO, ('PROJETO.Jogadores', 'PROJETO.Materiais'), ('No Postman: Body, raw e JSON.', 'Escolha o tipo JSON e escreva a ficha.'), ('No Postman: Body, raw e, na lista ao lado, JSON.', 'Confira o tipo do corpo: tem de ser JSON.'),
               ('Os gols são um número inteiro, sem aspas; os outros campos são textos, com aspas.', 'O armario e a quantidade são números inteiros, sem aspas; o nome e o esporte são textos, com aspas.'))
ARQUIVOS = {'Program.cs': PROGRAM, 'Materiais/Material.cs': MATERIAL, 'Materiais/FichaRecebida.cs': FICHA, 'Materiais/Cadastro.cs': CADASTRO, 'Prova/Anotacao.cs': ANOTACAO, 'Prova/Comprovante.cs': COMPROVANTE,
            'Paginas/PaginaDaSala.cs': SALA, 'Paginas/PaginaDoComprovante.cs': FOLHA, 'Paginas/Texto.cs': TEXTO, 'Servidor/Corpo.cs': CORPO, 'Servidor/ErroDoPedido.cs': c14.ERRO, 'Servidor/Avisos.cs': c14.AVISOS,
            'Servidor/Json.cs': c14.JSON, 'materiais.json': DADOS, 'wwwroot/estilo.css': ESTILO}
CABECA = '''# Prova prática de HTTP: a sala de esportes
# Use este arquivo se você preferir o Visual Studio ao Postman ou ao Insomnia.
# Cada pedido começa numa linha com ###. Para enviar, clique em "Enviar solicitação", em cima do pedido.
# Tem corpo? Uma linha com Content-Type: application/json, uma linha em branco e o JSON.

@api = http://localhost:5080/api/materiais

### O exemplo: mostre a ficha 1
GET {{api}}/1

'''
PEDIDOS = CABECA + '\n\n\n'.join(f'### Missão {i}' for i in range(1, 6)) + '\n'


def http_do_cartao(k):
    """O gabarito de um cartão, no mesmo formato do arquivo do aluno."""
    t = CABECA.replace('# Use este', f'# Cartão {k}: exemplo de resolução (material do docente)\n# Use este')
    for i, (m, e, corpo, _) in enumerate(pedidos_do_cartao(k), 1):
        t += f'### Missão {i}\n{m} {e.replace(L, "{{api}}")}\n' + ('' if corpo is None else 'Content-Type: application/json\n\n' + json.dumps(corpo, ensure_ascii=False, indent=2) + '\n') + '\n'
    return t.rstrip('\n') + '\n'


# AT06: a rota nova, escrita depois da linha que mostra uma ficha
ANCORA = 'app.MapGet("/api/materiais/{id:int}", (int id) => cadastro.Buscar(id));\n'
AT06 = {'Program.cs': troque(PROGRAM, (ANCORA, ANCORA + 'app.MapGet("/api/total", () => cadastro.Listar(null, null).Sum(material => material.Quantidade));\n'))}
# recuperação do BE-SA3-CR02, com o tema da Aula 17 (Critérios, seção 5)
LOJA = '''using Humanizer;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<string> jogos = new List<string> { "Pista Zero", "Gol de Rua", "Caverna de Cristal" };

app.MapGet("/", () => "Bem-vindo à loja.");
app.MapGet("/jogos", () => jogos);
app.MapGet("/estoque", () => $"Restam {4.ToWords()} cópias.");

app.Run();
'''

CONFERIR = r'''# Lê os comprovantes da prova de HTTP e mostra, para cada pessoa, quais das cinco missões do cartão chegaram certas à API.
# Uso: .\Conferir_Comprovantes.ps1 -Pasta "C:\pasta\com\os\comprovantes"
# Ele não decide o critério: a explicação está na folha. Não envia nada e não muda nenhum arquivo.
param([Parameter(Mandatory = $true)][string]$Pasta)

$cartoes = @{
CARTOES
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
'''


def conferidor():
    ps = lambda d: '@{ ' + '; '.join(f"{k} = " + (f"'{v}'" if isinstance(v, str) else str(v)) for k, v in d.items()) + ' }'
    linhas = []
    for k, c in CARTOES.items():
        inteira = dict(zip(CAMPOS[1:], next(m for m in MATERIAIS if m[0] == c['muda'][0])[1:])) | {'quantidade': c['muda'][1]}
        linhas.append(f"    '{k}' = @{{ filtro = '{c['filtro']}'; novo = {ps(dict(zip(CAMPOS[1:], c['novo'])))}; muda = {c['muda'][0]}; quantidade = {c['muda'][1]}; inteira = {ps(inteira)}; sai = {c['sai'][0]}; falta = {c['falta']} }}")
    return CONFERIR.replace('CARTOES', '\n'.join(linhas))


def escrever(pasta, mudancas=None, pedidos=PEDIDOS):
    for arq, texto in {**ARQUIVOS, 'Pedidos.http': pedidos, **(mudancas or {})}.items():
        (pasta / arq).parent.mkdir(parents=True, exist_ok=True)
        (pasta / arq).write_text(texto.replace('PROJETO', API), encoding='utf-8-sig' if arq.endswith('.cs') else 'utf-8')
    (pasta / f'{API}.csproj').write_text(c13.CSPROJ, encoding='utf-8')
    (pasta / 'Properties').mkdir(exist_ok=True)
    (pasta / 'Properties' / 'launchSettings.json').write_text(c13.ajustes(PORTA), encoding='utf-8')


# ---------------------------------------------------------------- testes
class Ligada(c14.Ligada):
    """O servidor já compilado, ligado de verdade, com a tela guardada."""
    def __init__(self, pasta=None):
        self.pasta, self.linhas = pasta or BUILD / 'programas' / API, []

    def __enter__(self):
        c14.API, antes = API, c14.API
        try:
            return super().__enter__()
        finally:
            c14.API = antes

    def pedir(self, metodo, caminho, corpo=None, tipo='application/json'):
        return super().pedir(metodo, quote(caminho, safe='/?=&'), corpo, tipo)

    def comecar(self, nome, cartao):
        h = HTTPConnection('localhost', PORTA, timeout=10)
        h.request('POST', '/comecar', body=urlencode({'nome': nome, 'cartao': cartao}), headers={'Content-Type': 'application/x-www-form-urlencoded'})
        r = h.getresponse()
        r.read()
        assert r.status == 302 and r.getheader('Location') == '/', r.status

    def fazer(self, k, quais=(1, 2, 3, 4, 5)):
        """Faz as missões do cartão, como a pessoa que acertou tudo."""
        res = []
        for i, (m, e, corpo, cod) in enumerate(pedidos_do_cartao(k), 1):
            if i in quais:
                r = self.pedir(m, e, corpo)
                assert r[0] == cod, (k, i, r[0], r[2])
                res.append(r)
        return res


def compilar(pasta):
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=pasta, capture_output=True, text=True, encoding='utf-8', errors='replace')
    avisos = sorted({li.strip()[-220:] for li in b.stdout.splitlines() if ': warning ' in li or ': error ' in li})
    assert b.returncode == 0 and not avisos, avisos
    return {'build_ok': True, 'avisos_erros': [], 'execucoes': []}


def testar():
    t0 = time.time()
    if BUILD.exists():
        c5._apagar(BUILD)
    dados = {'data': time.strftime('%d/%m/%Y'), 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(), 'programas': {}, 'cartoes': {}}
    pasta, at06 = BUILD / 'programas' / API, BUILD / 'programas' / 'at06' / API
    escrever(pasta)
    escrever(at06, AT06)
    dados['programas'][API], dados['programas']['at06'] = compilar(pasta), compilar(at06)

    def guarde(caso, tela, prog=API):
        dados['programas'][prog]['execucoes'].append({'caso': caso, 'codigo_saida': 0, 'tela': tela, 'erro': [], 'linha_do_erro': ''})
        return tela
    ids = {'Futsal': [1, 2, 6], 'Xadrez': [4, 7], 'Handebol': [5, 8], 'Basquete': [3, 9]}

    with Ligada() as s:                                     # antes do nome, o exemplo e os erros que a turma vai cometer
        assert 'O seu nome' in s.pedir('GET', '/')[2] and 'Falta o seu nome' in s.pedir('GET', '/comprovante')[2]
        cod, cab, texto, r = s.pedir('GET', f'{L}/1')
        assert cod == 200 and tuple(r.values()) == MATERIAIS[0] and cab['Content-Type'].startswith('application/json')
        guarde('o exemplo: a ficha 1', texto)
        assert [tuple(m.values()) for m in s.pedir('GET', L)[3]] == MATERIAIS
        assert [m['id'] for m in s.pedir('GET', f'{L}?armario=3')[3]] == [6, 8, 9] and len(s.pedir('GET', f'{L}?esport=Futsal')[3]) == 9
        for caso, args, esperado in (('filtro no caminho', ('GET', f'{L}/Futsal'), 404), ('endereço no singular', ('GET', '/api/material'), 404), ('texto no lugar de JSON', ('POST', L, '{"nome": "Apito"}', 'text/plain'), 415),
                                     ('sem corpo', ('POST', L), 400), ('sem nome', ('POST', L, {'esporte': 'Futsal'}), 400), ('quantidade com letra', ('PATCH', f'{L}/1', {'quantidade': 'sete'}), 400),
                                     ('falta vírgula', ('POST', L, '{\n  "nome": "Apito"\n  "esporte": "Futsal"\n}'), 400), ('campo com acento', ('PATCH', f'{L}/1', {'quantidades': 7}), 400),
                                     ('criar numa ficha', ('POST', f'{L}/1', {'nome': 'x'}), 405), ('apagar a lista toda', ('DELETE', L), 405), ('quantidade negativa', ('PATCH', f'{L}/1', {'quantidade': -1}), 400)):
            cod, _, texto, r = s.pedir(*args)
            assert cod == esperado and r['erro'], (caso, cod, texto)
            guarde(f'erro: {caso} ({cod})', texto)
        assert [tuple(m.values()) for m in s.pedir('GET', L)[3]] == MATERIAIS                     # nenhum erro mudou nada
        outra = subprocess.run([str(pasta / 'bin' / 'Debug' / 'net10.0' / f'{API}.exe')], cwd=pasta, capture_output=True, timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        dupla = outra.stdout.decode(f'cp{base.ctypes.windll.kernel32.GetOEMCP()}').replace('\r\n', '\n')
        assert 'Já existe um servidor ligado' in dupla
        guarde('ligada duas vezes', dupla)
        assert not list(pasta.glob('Comprovante_*'))                                              # sem nome, nenhum arquivo

    turma = {'A': 'Nina Souza', 'B': 'Rui Prado', 'C': 'Teca Lima', 'D': 'Vivi Alves', 'E': 'Davi Reis', 'F': 'Iara Melo'}
    for k, c in CARTOES.items():                            # os seis cartões, do começo ao fim
        with Ligada() as s:
            if k == 'B':                                    # esqueceu de escrever o nome antes: o pedido não se perde
                s.pedir('GET', f'{L}/1')
            s.comecar(turma[k], k)
            if k != 'B':
                s.pedir('GET', f'{L}/1')
            r = s.fazer(k)
            assert [m['id'] for m in r[0][3]] == ids[c['filtro']] and r[1][3] == {'id': 10, **dict(zip(CAMPOS[1:], c['novo']))} and r[1][1]['Location'] == f'{L}/10'
            assert r[2][3] == {**dict(zip(CAMPOS, MATERIAIS[c['muda'][0] - 1])), 'quantidade': c['muda'][1]} and r[3][2] == '' and r[4][3]['erro'] == f'Não temos a ficha {c["falta"]}.'
            fim = [m['id'] for m in s.pedir('GET', L)[3]]
            assert fim == [i for i in range(1, 11) if i != c['sai'][0]]
            dados['cartoes'][k] = {'respostas': [{'pedido': f'{m} {e}', 'corpo': b, 'codigo': x[0], 'volta': x[2]} for (m, e, b, _), x in zip(pedidos_do_cartao(k), r)], 'fim': fim}
            for i, x in enumerate(r, 1):
                guarde(f'cartão {k}, missão {i}', x[2])
            arquivo = pasta / f'Comprovante_{k}_{turma[k].replace(" ", "_")}.txt'
            texto = arquivo.read_text(encoding='utf-8')
            assert texto.startswith(f'PROVA DE HTTP: A SALA DE ESPORTES\nNome: {turma[k]}\nCartão: {k}\nLigou em ') and texto.count(f'GET {L}/1\n') == 1 and len(re.findall(r'(?m)^\d\d:', texto)) == 7
            if k == 'A':
                guarde('a janela do servidor', s.tela())
                guarde('o comprovante', texto)
                assert 'Nina Souza · Cartão A' in s.pedir('GET', '/')[2] and 'Colete verde' in s.pedir('GET', '/comprovante')[2]

    # quem fechou a janela no meio, quem errou e tentou de novo, quem usou PUT e quem não terminou
    with Ligada() as s:
        s.comecar('Bento Dias', 'A')
        s.fazer('A', (1, 2))
    with Ligada() as s:
        s.comecar('Bento Dias', 'A')
        s.fazer('A', (3, 4, 5))
    with Ligada() as s:
        s.comecar('Lia Rocha', 'B')
        assert len(s.pedir('GET', f'{L}?esport=Xadrez')[3]) == 9                                  # filtro com o nome errado: volta tudo
        assert s.pedir('POST', L, {'nome': 'Bola mirim'})[0] == 201                               # faltaram três campos
        assert s.pedir('PATCH', f'{L}/6', {'quantidade': 'dezoito'})[0] == 400
        assert s.pedir('PUT', f'{L}/6', {'nome': 'Cone de treino', 'esporte': 'Futsal', 'armario': 3, 'quantidade': 18})[0] == 200
        assert s.pedir('DELETE', f'{L}/50')[0] == 404 and s.pedir('DELETE', f'{L}/9')[0] == 204
        s.pedir('GET', f'{L}/50')
    with Ligada() as s:
        s.comecar('Caio Nunes', 'C')
        s.pedir('PUT', f'{L}/2', {'quantidade': 11})                                              # faltou o nome: 400
        s.pedir('PUT', f'{L}/2', {'nome': 'Colete azul', 'quantidade': 11})                       # 200, mas perdeu o esporte e o armário
        guarde('PUT pela metade', s.pedir('GET', f'{L}/2')[2])
    juntos = BUILD / 'comprovantes'
    juntos.mkdir()
    for a in pasta.glob('Comprovante_*.txt'):
        shutil.copy(a, juntos)
    script = BUILD / 'Conferir_Comprovantes.ps1'
    script.write_text(conferidor(), encoding='utf-8-sig')
    r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(script), '-Pasta', str(juntos)], capture_output=True)
    tela = r.stdout.decode(f'cp{base.ctypes.windll.kernel32.GetOEMCP()}', 'replace').replace('\r\n', '\n')
    assert r.returncode == 0, r.stderr
    guarde('o conferidor', tela.strip('\n'))
    marcas = {m[1].strip(): m[2].split() for m in re.finditer(r'(?m)^(\w+ \w+)\s+[A-F]\s+((?:(?:OK|-)\s+){5})\d+', tela)}
    assert all(marcas[n] == ['OK'] * 5 for n in [*turma.values(), 'Bento Dias']) and marcas['Lia Rocha'] == ['-', '-', 'OK', 'OK', 'OK'] and marcas['Caio Nunes'] == ['-'] * 5, tela

    # o arquivo .http: o do aluno só tem o exemplo; o do gabarito passa inteiro
    assert [p[1:3] for p in c14.ler_http(PEDIDOS) if p[1]] == [('GET', f'http://localhost:{PORTA}{L}/1')]
    with Ligada() as s:
        assert [s.pedir(m, e.replace(f'http://localhost:{PORTA}', ''), b, t or 'application/json')[0] for _, m, e, t, b in c14.ler_http(http_do_cartao('A'))] == [200, 200, 201, 200, 204, 404]

    with Ligada(at06) as s:                                 # AT06: a rota nova
        cod, cab, texto, _ = s.pedir('GET', '/api/total')
        assert (cod, texto) == (200, '61') and sum(m[4] for m in MATERIAIS) == 61
        guarde('AT06 o total', texto, 'at06')
        s.pedir('DELETE', f'{L}/6')
        assert s.pedir('GET', '/api/total')[2] == '41'

    for a in pasta.glob('Comprovante_*.txt'):
        a.unlink()
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    for p in dados['programas'].values():
        for e in p['execucoes']:
            if not e['caso'].startswith('cartão') or e['caso'].startswith('cartão A'):
                print(f"\n=== {e['caso']}\n{e['tela']}")
    print(f'\ntotal {time.time() - t0:.0f} s')


def gerar():
    for destino in (ALUNO / API, GAB / 'AT06_SalaDeEsportes_com_total'):
        if destino.exists():
            c5._apagar(destino)
    escrever(ALUNO / API)
    GAB.mkdir(parents=True, exist_ok=True)
    escrever(GAB / 'AT06_SalaDeEsportes_com_total', AT06)
    for k in CARTOES:
        (GAB / f'Pedidos_Cartao_{k}.http').write_text(http_do_cartao(k), encoding='utf-8')
    AVAL.mkdir(parents=True, exist_ok=True)
    (AVAL / 'Conferir_Comprovantes.ps1').write_text(conferidor(), encoding='utf-8-sig')
    print('gerado em', AULA.name)


if __name__ == '__main__':
    gerar() if 'gerar' in sys.argv else testar()
