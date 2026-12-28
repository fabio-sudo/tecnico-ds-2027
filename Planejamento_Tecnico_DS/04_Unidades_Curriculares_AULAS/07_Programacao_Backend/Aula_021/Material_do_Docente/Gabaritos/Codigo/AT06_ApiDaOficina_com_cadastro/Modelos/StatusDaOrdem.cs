using System.Text.Json.Serialization;

namespace ApiDaOficina.Modelos
{
    // As três palavras do nosso combinado. Com a linha de baixo, o JSON mostra "Aberta" no lugar do número 0.
    [JsonConverter(typeof(JsonStringEnumConverter))]
    public enum StatusDaOrdem
    {
        Aberta,
        EmAndamento,
        Concluida
    }
}
