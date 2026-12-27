using System.Text.Encodings.Web;
using System.Text.Unicode;

namespace AT04_SalaDeEsportes.Paginas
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
