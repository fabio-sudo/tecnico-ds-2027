namespace AT06_EstanteDeJogos_solucao.Jogos
{
    public abstract class Jogo
    {
        public string Titulo { get; private set; }
        public int HorasJogadas { get; private set; }

        public Jogo(string titulo)
        {
            Titulo = titulo;
        }

        public void Jogar(int horas)
        {
            HorasJogadas = HorasJogadas + horas;
        }
    }
}
