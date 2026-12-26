namespace AT04_SiteDoCampeonato.Paginas
{
    // As páginas de aviso, que o servidor também escreve.
    public class Aviso
    {
        public static IResult Montar(int codigo, string titulo, string texto)
        {
            string html = $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>{Texto.Limpar(titulo)}</title>
                  <link rel="icon" href="data:,">
                </head>
                <body style="font-family: Calibri, Arial, sans-serif; font-size: 20px; margin: 48px">
                  <h1>{Texto.Limpar(titulo)}</h1>
                  <p>{Texto.Limpar(texto)}</p>
                  <p>Quem escreveu esta página foi o servidor. Código da resposta: {codigo}</p>
                </body>
                </html>
                """;
            return Results.Content(html, "text/html; charset=utf-8", null, codigo);
        }
    }
}
