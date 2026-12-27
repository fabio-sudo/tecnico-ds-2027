using System.Text.Encodings.Web;
using System.Text.Unicode;
using Microsoft.AspNetCore.Http.Json;

namespace AT03_PortalDoCampeonato.Servidor
{
    // O JSON sai com uma linha para cada campo e com os acentos como são.
    public class Json
    {
        public static void Configurar(JsonOptions opcoes)
        {
            opcoes.SerializerOptions.WriteIndented = true;
            opcoes.SerializerOptions.Encoder = JavaScriptEncoder.Create(UnicodeRanges.All);
        }
    }
}
