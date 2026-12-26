namespace AT05_OficinaNaWeb.Ordens
{
    public class Ordem
    {
        public int Numero { get; set; }
        public string Equipamento { get; set; } = "";
        public string Tecnico { get; set; } = "";
        public string Status { get; set; } = "";
        public List<Servico> Servicos { get; set; } = new List<Servico>();

        public int CalcularMinutos()
        {
            return Servicos.Sum(servico => servico.Minutos);
        }

        public string DescreverStatus()
        {
            return Status == "EmAndamento" ? "Em andamento" : Status == "Concluida" ? "Concluída" : Status;
        }
    }
}
