using System.Text.Json;

namespace AT04_SiteDoCampeonato.Jogos
{
    public class ArquivoDeJogos
    {
        public string Caminho { get; private set; }

        public ArquivoDeJogos(string caminho)
        {
            Caminho = caminho;
        }

        public List<Jogo> Carregar()
        {
            string texto = File.ReadAllText(Caminho);
            return JsonSerializer.Deserialize<List<Jogo>>(texto) ?? new List<Jogo>();
        }
    }
}
