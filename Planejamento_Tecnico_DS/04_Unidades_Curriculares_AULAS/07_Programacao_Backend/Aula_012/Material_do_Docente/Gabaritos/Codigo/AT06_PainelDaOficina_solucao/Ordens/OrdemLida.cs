namespace AT06_PainelDaOficina_solucao.Ordens
{
    public class OrdemLida   // combina com o ordens.json da oficina
    {
        public int Numero { get; private set; }
        public string Equipamento { get; private set; }
        public string Tecnico { get; private set; }
        public string Status { get; private set; }
        public List<ServicoLido> Servicos { get; private set; }

        public OrdemLida(int numero, string equipamento, string tecnico, string status, List<ServicoLido> servicos)
        {
            Numero = numero;
            Equipamento = equipamento;
            Tecnico = tecnico;
            Status = status;
            Servicos = servicos;
        }

        public int CalcularMinutos()
        {
            return Servicos.Sum(servico => servico.Minutos);
        }
    }
}
