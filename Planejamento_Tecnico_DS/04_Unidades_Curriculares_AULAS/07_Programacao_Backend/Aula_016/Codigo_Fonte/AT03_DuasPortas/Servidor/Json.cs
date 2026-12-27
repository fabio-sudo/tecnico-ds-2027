using System.Text.Encodings.Web;
using Microsoft.AspNetCore.Http.Json;

namespace AT03_DuasPortas.Servidor
{
    // O JSON sai com uma linha para cada campo. Os acentos e os sinais < > & saem como são, para dar para ler.
    public class Json
    {
        public static void Configurar(JsonOptions opcoes)
        {
            opcoes.SerializerOptions.WriteIndented = true;
            opcoes.SerializerOptions.Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping;
        }
    }
}
