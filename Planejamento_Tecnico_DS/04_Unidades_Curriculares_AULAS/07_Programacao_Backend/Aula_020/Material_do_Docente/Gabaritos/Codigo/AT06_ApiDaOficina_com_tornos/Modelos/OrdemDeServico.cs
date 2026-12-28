namespace ApiDaOficina.Modelos
{
    // Uma ordem de serviço da oficina. A interrogação quer dizer: pode vir vazio
    public class OrdemDeServico
    {
        public int Numero { get; private set; }
        public string Equipamento { get; private set; }
        public string Problema { get; private set; }
        public StatusDaOrdem Status { get; private set; }
        public string? Tecnico { get; private set; }
        public DateOnly? ConcluidaEm { get; private set; }

        public OrdemDeServico(int numero, string equipamento, string problema, StatusDaOrdem status, string? tecnico, DateOnly? concluidaEm)
        {
            Numero = numero;
            Equipamento = equipamento;
            Problema = problema;
            Status = status;
            Tecnico = tecnico;
            ConcluidaEm = concluidaEm;
        }
    }
}
