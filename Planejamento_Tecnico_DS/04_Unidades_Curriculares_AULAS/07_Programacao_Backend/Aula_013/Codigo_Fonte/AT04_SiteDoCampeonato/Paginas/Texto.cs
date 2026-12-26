using System.Text.Encodings.Web;
using System.Text.Unicode;

namespace AT04_SiteDoCampeonato.Paginas
{
    // Um nome com < ou & não pode virar pedaço da página. Os acentos ficam como estão.
    public class Texto
    {
        static HtmlEncoder Codificador = HtmlEncoder.Create(UnicodeRanges.All);

        public static string Limpar(string texto)
        {
            return Codificador.Encode(texto);
        }
    }
}
