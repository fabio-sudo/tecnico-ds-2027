namespace AT03_PortalDoCampeonato.Servidor
{
    // Mostra na tela preta cada pedido que chega, o que o servidor fez e o código da resposta.
    public class ListaDePedidos
    {
        int Quantos = 0;

        public ListaDePedidos(string titulo, string endereco)
        {
            Console.WriteLine(titulo);
            Console.WriteLine($"Endereço: {endereco}");
            Console.WriteLine("Para desligar, feche esta janela. Ao ligar de novo, as fichas voltam ao começo.");
            Console.WriteLine();
            Console.WriteLine("    Hora      Pedido                              Código  O que o servidor fez");
        }

        public void Explicar(HttpContext conversa, string oQueFez)
        {
            conversa.Items["fez"] = oQueFez;
        }

        public async Task Anotar(HttpContext conversa, RequestDelegate proximo)
        {
            HttpRequest pedido = conversa.Request;
            HttpResponse resposta = conversa.Response;

            // O navegador faz alguns pedidos por conta própria. Eles ficam fora da lista.
            if (pedido.Path == "/favicon.ico" || pedido.Path.StartsWithSegments("/.well-known") || pedido.Headers.ContainsKey("Sec-Purpose"))
            {
                resposta.StatusCode = 204;
                return;
            }

            resposta.Headers.CacheControl = "no-store";
            await proximo(conversa);

            // O estilo e os escudos da página não aparecem. A conversa ao vivo foi anotada quando começou.
            if (pedido.Path != "/estilo.css" && !pedido.Path.StartsWithSegments("/escudos") && !conversa.WebSockets.IsWebSocketRequest)
            {
                Escrever(conversa, resposta.StatusCode, conversa.Items["fez"]?.ToString() ?? "nada mudou");
            }
        }

        public void Escrever(HttpContext conversa, int codigo, string oQueFez)
        {
            lock (this)
            {
                Quantos = Quantos + 1;
                HttpRequest pedido = conversa.Request;
                string texto = $"{pedido.Method} {pedido.Path}{Uri.UnescapeDataString(pedido.QueryString.Value ?? "")}";
                Console.WriteLine($"{Quantos,3} {DateTime.Now:HH:mm:ss}  {texto,-36}{codigo,-8}{oQueFez}");
            }
        }
    }
}
