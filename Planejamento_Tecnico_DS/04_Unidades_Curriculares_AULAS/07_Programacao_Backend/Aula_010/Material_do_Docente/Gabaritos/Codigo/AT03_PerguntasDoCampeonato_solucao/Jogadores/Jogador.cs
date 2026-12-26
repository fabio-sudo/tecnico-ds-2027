namespace AT03_PerguntasDoCampeonato_solucao.Jogadores
{
    public class Jogador
    {
        public string Nome { get; private set; }
        public string Time { get; private set; }
        public int Gols { get; private set; }
        public int Faltas { get; private set; }

        public Jogador(string nome, string time, int gols, int faltas)
        {
            Nome = nome;
            Time = time;
            Gols = gols;
            Faltas = faltas;
        }
    }
}
