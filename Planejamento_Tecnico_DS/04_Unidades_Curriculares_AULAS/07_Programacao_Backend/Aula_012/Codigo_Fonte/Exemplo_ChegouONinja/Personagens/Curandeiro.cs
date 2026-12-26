namespace Exemplo_ChegouONinja.Personagens
{
    public class Curandeiro : Personagem
    {
        public Curandeiro(string nome) : base(nome)
        {
        }

        public override string Atacar()
        {
            return "não ataca: cura o grupo, 25 de vida";
        }
    }
}
