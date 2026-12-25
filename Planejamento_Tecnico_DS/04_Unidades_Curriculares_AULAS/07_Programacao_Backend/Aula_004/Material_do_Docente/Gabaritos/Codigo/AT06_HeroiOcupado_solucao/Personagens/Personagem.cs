namespace AT06_HeroiOcupado_solucao.Personagens
{
    public class Personagem
    {
        public string Nome { get; private set; }
        public int Nivel { get; private set; }
        public StatusDoHeroi Status { get; private set; }

        public Personagem(string nome, int nivel)
        {
            Nome = nome;
            Nivel = nivel;
            Status = StatusDoHeroi.Livre;
        }

        public void SairEmMissao()
        {
            if (Status != StatusDoHeroi.Livre)
            {
                throw new InvalidOperationException($"{Nome} já está numa missão. Espere terminar.");
            }

            Status = StatusDoHeroi.EmMissao;
        }

        public void Voltar()
        {
            Status = StatusDoHeroi.Livre;
        }
    }
}
