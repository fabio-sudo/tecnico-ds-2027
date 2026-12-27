namespace AT03_PortalDoCampeonato.Paginas
{
    public class PaginaDosArquivos
    {
        public static string Montar()
        {
            return """
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>Campeonato do Bairro</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                  <h1>Arquivos</h1>
                  <ul class="menu">
                    <li><a href="/arquivos/regulamento.txt">regulamento.txt</a></li>
                    <li><a href="/arquivos/regulamento.pdf">regulamento.pdf</a></li>
                    <li><a href="/arquivos/escudo.png">escudo.png</a></li>
                    <li><a href="/arquivos/gol.mp4">gol.mp4</a></li>
                    <li><a href="/arquivos/tabela.xlsx">tabela.xlsx</a></li>
                    <li><a href="/arquivos/escudo-trocado.png">escudo-trocado.png</a></li>
                  </ul>
                </body>
                </html>
                """;
        }
    }
}
