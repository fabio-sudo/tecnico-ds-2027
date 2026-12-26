using System.Text.Json;

namespace AT05_OficinaNaWeb.Ordens
{
    public class ArquivoDeOrdens
    {
        public string Caminho { get; private set; }

        public ArquivoDeOrdens(string caminho)
        {
            Caminho = caminho;
        }

        public List<Ordem> Carregar()
        {
            string texto = File.ReadAllText(Caminho);
            return JsonSerializer.Deserialize<List<Ordem>>(texto) ?? new List<Ordem>();
        }
    }
}
