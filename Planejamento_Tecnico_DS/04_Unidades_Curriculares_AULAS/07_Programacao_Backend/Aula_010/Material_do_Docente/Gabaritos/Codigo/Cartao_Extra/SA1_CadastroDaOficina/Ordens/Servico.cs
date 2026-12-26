namespace SA1_CadastroDaOficina.Ordens
{
    public class Servico
    {
        public string Descricao { get; private set; }
        public int Minutos { get; private set; }   // tempo previsto

        public Servico(string descricao, int minutos)
        {
            if (minutos < 1)
            {
                throw new ArgumentException($"Tempo inválido no serviço {descricao}: {minutos} min. Use 1 ou mais.");
            }

            Descricao = descricao;
            Minutos = minutos;
        }
    }
}
