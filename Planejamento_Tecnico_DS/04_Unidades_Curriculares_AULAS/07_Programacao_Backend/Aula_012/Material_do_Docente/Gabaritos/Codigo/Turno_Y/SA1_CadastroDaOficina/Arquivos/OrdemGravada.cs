using SA1_CadastroDaOficina.Ordens;

namespace SA1_CadastroDaOficina.Arquivos
{
    public class OrdemGravada   // a ficha que vai para o arquivo: só dados
    {
        public int Numero { get; private set; }
        public string Equipamento { get; private set; }   // só o nome da máquina
        public string Tecnico { get; private set; }
        public StatusDaOrdem Status { get; private set; }
        public List<Servico> Servicos { get; private set; }

        public OrdemGravada(int numero, string equipamento, string tecnico, StatusDaOrdem status, List<Servico> servicos)
        {
            Numero = numero;
            Equipamento = equipamento;
            Tecnico = tecnico;
            Status = status;
            Servicos = servicos;
        }
    }
}
