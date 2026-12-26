using System.Text.Json;
using Clube_Reservas.Reservas;

namespace Clube_Reservas.Arquivos
{
    public class ArquivoDeReservas
    {
        public string Caminho { get; private set; }
        private JsonSerializerOptions formato = new JsonSerializerOptions();

        public ArquivoDeReservas(string caminho)
        {
            Caminho = caminho;
            formato.WriteIndented = true;   // um dado por linha
        }

        public void Gravar(List<Reserva> reservas)
        {
            // passo 1: transforme a lista em texto e grave no Caminho
        }

        public List<Reserva> Carregar()
        {
            // passo 2: leia o texto do Caminho e transforme em lista
            return new List<Reserva>();
        }

        public void GuardarCopia()   // já está pronto
        {
            File.Copy(Caminho, Caminho.Replace(".json", "_com_erro.json"), true);
        }
    }
}
