using System.Text.Json;
using AT03_DuasPortas.Campeonato;

namespace AT03_DuasPortas.Servidor
{
    // Lê o corpo do pedido, em JSON ou em XML, e transforma em ficha. A etiqueta Content-Type diz qual dos dois chegou.
    public class Corpo
    {
        public static async Task<List<FichaRecebida>> Ler(HttpRequest pedido)
        {
            string texto = await new StreamReader(pedido.Body).ReadToEndAsync();
            string tipo = (pedido.ContentType ?? "").Split(';')[0].Trim().ToLower();

            if (texto.Trim() == "")
            {
                throw new ErroDoPedido(400, "O pedido chegou sem corpo. No Insomnia: aba Body, JSON ou XML.");
            }

            if (tipo == "application/xml" || tipo == "text/xml") return Xml.LerFichas(texto);
            if (tipo == "application/json") return [LerJson(texto)];
            throw new ErroDoPedido(415, "Só leio JSON ou XML. Confira a etiqueta Content-Type do pedido.");
        }

        public static async Task<FichaRecebida> LerUma(HttpRequest pedido)
        {
            return (await Ler(pedido))[0];
        }

        static FichaRecebida LerJson(string texto)
        {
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
                throw new ErroDoPedido(400, $"O valor do campo {campo} não serve. Os gols são um número inteiro, sem aspas; os outros campos são textos, com aspas.");
            }
        }
    }
}
