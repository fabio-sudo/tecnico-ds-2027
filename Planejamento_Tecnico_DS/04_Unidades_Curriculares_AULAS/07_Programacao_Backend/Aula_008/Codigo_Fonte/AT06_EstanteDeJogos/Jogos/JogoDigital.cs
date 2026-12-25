namespace AT06_EstanteDeJogos.Jogos
{
    public class JogoDigital
    {
        public string Titulo { get; private set; }
        public int HorasJogadas { get; private set; }
        public int TamanhoEmGb { get; private set; }

        public JogoDigital(string titulo, int tamanho)
        {
            Titulo = titulo;
            TamanhoEmGb = tamanho;
        }

        public void Jogar(int horas)
        {
            HorasJogadas = HorasJogadas + horas;
        }
    }
}
