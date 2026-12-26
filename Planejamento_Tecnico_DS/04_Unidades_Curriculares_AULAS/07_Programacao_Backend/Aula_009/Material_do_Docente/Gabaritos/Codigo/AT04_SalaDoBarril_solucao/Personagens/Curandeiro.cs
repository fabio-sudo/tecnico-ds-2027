namespace AT04_SalaDoBarril_solucao.Personagens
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
