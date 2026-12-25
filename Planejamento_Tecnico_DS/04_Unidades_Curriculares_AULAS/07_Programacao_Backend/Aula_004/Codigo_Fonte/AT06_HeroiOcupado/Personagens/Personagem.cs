namespace AT06_HeroiOcupado.Personagens
{
    public class Personagem
    {
        public string Nome { get; private set; }
        public int Nivel { get; private set; }

        public Personagem(string nome, int nivel)
        {
            Nome = nome;
            Nivel = nivel;
        }
    }
}
