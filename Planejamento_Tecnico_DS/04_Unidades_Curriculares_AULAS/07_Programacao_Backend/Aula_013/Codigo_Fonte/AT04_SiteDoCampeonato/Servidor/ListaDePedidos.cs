namespace AT04_SiteDoCampeonato.Servidor
{
    // Mostra na tela preta cada pedido que chega e a resposta que sai.
    public class ListaDePedidos
    {
        int Quantos = 0;

        public ListaDePedidos(string titulo, string endereco)
        {
            Console.WriteLine(titulo);
            Console.WriteLine($"Endereço: {endereco}");
            Console.WriteLine("Para desligar, feche esta janela.");
            Console.WriteLine();
            Console.WriteLine("    Hora      Pedido                        Resposta");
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

            resposta.Headers.CacheControl = "no-store";   // o navegador pede tudo de novo a cada F5
            await proximo(conversa);

            lock (this)
            {
                Quantos = Quantos + 1;
                string texto = $"{pedido.Method} {pedido.Path}";
                Console.WriteLine($"{Quantos,3} {DateTime.Now:HH:mm:ss}  {texto,-30}{resposta.StatusCode}");
            }
        }
    }
}
