namespace Demonstracao_TodosAtacam.Personagens
{
    public abstract class Personagem
    {
        public string Nome { get; private set; }
        public int Vida { get; private set; }

        public Personagem(string nome)
        {
            Nome = nome;
            Vida = 100;
        }

        public void ReceberDano(int pontos)
        {
            Vida = Vida - pontos;

            if (Vida < 0)
            {
                Vida = 0;
            }
        }

        public abstract string Atacar();
    }
}
