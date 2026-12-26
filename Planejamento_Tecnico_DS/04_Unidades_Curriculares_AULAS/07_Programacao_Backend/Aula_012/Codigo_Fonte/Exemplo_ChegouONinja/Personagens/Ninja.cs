namespace Exemplo_ChegouONinja.Personagens
{
    public class Ninja : Personagem
    {
        public int Bombas { get; private set; }   // de fumaça

        public Ninja(string nome) : base(nome)
        {
            Bombas = 3;
        }

        public override string Atacar()
        {
            Bombas = Bombas - 1;
            return "some na fumaça e volta, 35 de dano";
        }
    }
}
