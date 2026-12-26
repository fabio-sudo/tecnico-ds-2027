using System.Text.Json;
using Clube_Reservas_solucao.Reservas;

namespace Clube_Reservas_solucao.Arquivos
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
            string texto = JsonSerializer.Serialize(reservas, formato);
            File.WriteAllText(Caminho, texto);
        }

        public List<Reserva> Carregar()
        {
            string texto = File.ReadAllText(Caminho);

            return JsonSerializer.Deserialize<List<Reserva>>(texto, formato)
                ?? new List<Reserva>();
        }

        public void GuardarCopia()   // já está pronto
        {
            File.Copy(Caminho, Caminho.Replace(".json", "_com_erro.json"), true);
        }
    }
}
