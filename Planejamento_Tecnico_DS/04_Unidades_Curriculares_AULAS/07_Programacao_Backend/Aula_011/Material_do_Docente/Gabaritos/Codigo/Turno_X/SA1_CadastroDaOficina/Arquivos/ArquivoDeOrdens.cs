using System.Text.Encodings.Web;
using System.Text.Json;
using System.Text.Json.Serialization;
using System.Text.Unicode;
using SA1_CadastroDaOficina.Maquinas;
using SA1_CadastroDaOficina.Ordens;

namespace SA1_CadastroDaOficina.Arquivos
{
    public class ArquivoDeOrdens
    {
        public string Caminho { get; private set; }
        private JsonSerializerOptions formato = new JsonSerializerOptions();

        public ArquivoDeOrdens(string caminho)
        {
            Caminho = caminho;
            formato.WriteIndented = true;                                    // um dado por linha
            formato.Encoder = JavaScriptEncoder.Create(UnicodeRanges.All);   // "óleo", com acento
            formato.Converters.Add(new JsonStringEnumConverter());           // "Concluida", e não 2
        }

        public void Gravar(List<OrdemDeServico> ordens)
        {
            List<OrdemGravada> fichas = ordens.Select(ordem => FazerFicha(ordem)).ToList();
            string texto = JsonSerializer.Serialize(fichas, formato);
            File.WriteAllText(Caminho, texto);
        }

        public List<OrdemDeServico> Carregar(List<Equipamento> equipamentos)
        {
            string texto = File.ReadAllText(Caminho);
            List<OrdemGravada> fichas = JsonSerializer.Deserialize<List<OrdemGravada>>(texto, formato)
                ?? new List<OrdemGravada>();

            return fichas.Select(ficha => RefazerOrdem(ficha, equipamentos)).ToList();
        }

        public void GuardarCopia()
        {
            File.Copy(Caminho, Caminho.Replace(".json", "_com_erro.json"), true);   // true: troca a cópia antiga
        }

        // ---------- daqui para baixo está pronto: a ordem vira ficha, e a ficha vira ordem ----------

        private OrdemGravada FazerFicha(OrdemDeServico ordem)
        {
            return new OrdemGravada(ordem.Numero, ordem.Equipamento.Nome, ordem.Tecnico, ordem.Status, ordem.Servicos);
        }

        private OrdemDeServico RefazerOrdem(OrdemGravada ficha, List<Equipamento> equipamentos)
        {
            Equipamento maquina = equipamentos.First(equipamento => equipamento.Nome == ficha.Equipamento);
            OrdemDeServico ordem = new OrdemDeServico(ficha.Numero, maquina);

            foreach (Servico servico in ficha.Servicos)
            {
                ordem.AdicionarServico(servico.Descricao, servico.Minutos);
            }

            if (ficha.Status != StatusDaOrdem.Aberta)
            {
                ordem.Iniciar(ficha.Tecnico);
            }

            if (ficha.Status == StatusDaOrdem.Concluida)
            {
                ordem.Concluir();
            }

            return ordem;
        }
    }
}
