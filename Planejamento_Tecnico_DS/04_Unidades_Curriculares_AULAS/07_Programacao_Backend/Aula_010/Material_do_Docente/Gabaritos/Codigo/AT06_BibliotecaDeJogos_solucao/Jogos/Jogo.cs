namespace AT06_BibliotecaDeJogos_solucao.Jogos
{
    public class Jogo
    {
        public string Titulo { get; private set; }
        public string Genero { get; private set; }
        public int Horas { get; private set; }     // horas jogadas
        public bool Zerado { get; private set; }   // chegou ao fim?

        public Jogo(string titulo, string genero, int horas, bool zerado)
        {
            Titulo = titulo;
            Genero = genero;
            Horas = horas;
            Zerado = zerado;
        }
    }
}
