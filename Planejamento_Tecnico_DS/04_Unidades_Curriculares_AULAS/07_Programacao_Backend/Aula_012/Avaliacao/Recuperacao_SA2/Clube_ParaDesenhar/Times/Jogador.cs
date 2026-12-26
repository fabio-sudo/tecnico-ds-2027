namespace Clube_ParaDesenhar.Times
{
    public class Jogador
    {
        public string Nome { get; private set; }
        public int Camisa { get; private set; }

        public Jogador(string nome, int camisa)
        {
            Nome = nome;
            Camisa = camisa;
        }
    }
}
