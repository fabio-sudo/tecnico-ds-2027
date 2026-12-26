namespace AT06_PainelDaOficina.Ordens
{
    public class ServicoLido
    {
        public string Descricao { get; private set; }
        public int Minutos { get; private set; }

        public ServicoLido(string descricao, int minutos)
        {
            Descricao = descricao;
            Minutos = minutos;
        }
    }
}
