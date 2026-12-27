using System.Text.Json;
using AT04_SalaDeEsportes.Materiais;

namespace AT04_SalaDeEsportes.Servidor
{
    // Lê o corpo do pedido e transforma o JSON num objeto. Se não der, explica o motivo.
    public class Corpo
    {
        public static async Task<FichaRecebida> Ler(HttpRequest pedido)
        {
            string texto = await new StreamReader(pedido.Body).ReadToEndAsync();

            if (texto.Trim() == "")
            {
                throw new ErroDoPedido(400, "O pedido chegou sem corpo. Escolha o tipo JSON e escreva a ficha.");
            }

            if (!pedido.HasJsonContentType())
            {
                throw new ErroDoPedido(415, "O corpo não chegou como JSON. Confira o tipo do corpo: tem de ser JSON.");
            }

            try
            {
                JsonDocument.Parse(texto).Dispose();
            }
            catch (JsonException erro)
            {
                throw new ErroDoPedido(400, $"O JSON do corpo tem um erro perto da linha {erro.LineNumber + 1}. Confira chaves, aspas e vírgulas.");
            }

            try
            {
                return JsonSerializer.Deserialize<FichaRecebida>(texto, JsonSerializerOptions.Web) ?? new FichaRecebida();
            }
            catch (JsonException erro)
            {
                string campo = (erro.Path ?? "$").Replace("$.", "").Replace("$", "corpo");
                throw new ErroDoPedido(400, $"O valor do campo {campo} não serve. O armario e a quantidade são números inteiros, sem aspas; o nome e o esporte são textos, com aspas.");
            }
        }
    }
}
