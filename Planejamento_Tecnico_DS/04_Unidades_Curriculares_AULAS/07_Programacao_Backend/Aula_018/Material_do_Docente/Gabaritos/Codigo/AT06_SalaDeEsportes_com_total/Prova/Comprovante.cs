namespace AT04_SalaDeEsportes.Prova
{
    // Anota os pedidos feitos à API. Com o nome preenchido, guarda tudo num arquivo de texto, na pasta do projeto.
    public class Comprovante
    {
        string Pasta;

        public string Nome { get; private set; } = "";
        public string Cartao { get; private set; } = "";
        public List<Anotacao> Anotacoes { get; private set; } = new List<Anotacao>();
        public string Arquivo => $"Comprovante_{Cartao}_{string.Concat(Nome.Select(letra => char.IsLetterOrDigit(letra) ? letra : '_'))}.txt";

        public Comprovante(string pasta, string endereco)
        {
            Pasta = pasta;
            Console.WriteLine("SALA DE ESPORTES");
            Console.WriteLine($"Comece no navegador: {endereco}");
            Console.WriteLine($"A API: {endereco}/api/materiais");
            Console.WriteLine("Para desligar, feche esta janela. Ao ligar de novo, os materiais voltam ao começo.");
            Console.WriteLine();
            Console.WriteLine("    Hora      Código  Pedido");
        }

        public void Comecar(string nome, string cartao)
        {
            lock (this)
            {
                Nome = nome.Trim() == "" ? "Sem nome" : nome.Trim();
                Cartao = cartao;
                Guardar($"PROVA DE HTTP: A SALA DE ESPORTES\nNome: {Nome}\nCartão: {Cartao}\nLigou em {DateTime.Now:dd/MM/yyyy HH:mm}");
                Anotacoes.ForEach(anotacao => Guardar(EmTexto(anotacao)));   // o que foi pedido antes de escrever o nome
            }
        }

        public async Task Anotar(HttpContext conversa, RequestDelegate proximo)
        {
            HttpRequest pedido = conversa.Request;
            conversa.Response.Headers.CacheControl = "no-store";

            if (!pedido.Path.StartsWithSegments("/api"))
            {
                await proximo(conversa);
                return;
            }

            pedido.EnableBuffering();   // o corpo é lido duas vezes: aqui e pela API
            string corpo = await new StreamReader(pedido.Body).ReadToEndAsync();
            pedido.Body.Position = 0;
            await proximo(conversa);

            lock (this)
            {
                string endereco = pedido.Path + Uri.UnescapeDataString((pedido.QueryString.Value ?? "").Replace('+', ' '));
                string numaLinha = string.Join(" ", corpo.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries));
                Anotacao anotacao = new Anotacao(pedido.Method, endereco, numaLinha, conversa.Response.StatusCode);
                Anotacoes.Add(anotacao);
                Console.WriteLine($"{Anotacoes.Count,3} {anotacao.Hora}  {anotacao.Codigo,-8}{anotacao.Metodo} {endereco}");
                if (Nome != "") Guardar(EmTexto(anotacao));
            }
        }

        static string EmTexto(Anotacao anotacao)
        {
            string corpo = anotacao.Corpo == "" ? "" : $"\n               corpo: {anotacao.Corpo}";
            return $"{anotacao.Hora}  {anotacao.Codigo}  {anotacao.Metodo} {anotacao.Endereco}{corpo}";
        }

        void Guardar(string texto)
        {
            File.AppendAllText(Path.Combine(Pasta, Arquivo), texto + "\n");
        }
    }
}
