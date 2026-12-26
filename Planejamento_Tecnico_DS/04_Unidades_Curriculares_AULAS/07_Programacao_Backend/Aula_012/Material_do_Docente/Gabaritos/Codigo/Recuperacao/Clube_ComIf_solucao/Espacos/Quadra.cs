namespace Clube_ComIf_solucao.Espacos
{
    public class Quadra : Espaco
    {
        public int LimiteDePessoas { get; private set; }
        public int Pessoas { get; private set; }

        public Quadra(string nome, int limite) : base(nome)
        {
            LimiteDePessoas = limite;
        }

        public void RegistrarPessoas(int pessoas)
        {
            Pessoas = pessoas;
        }

        public override string Conferir()
        {
            if (Pessoas > LimiteDePessoas)
            {
                return $"LOTADA: {Pessoas} pessoas (até {LimiteDePessoas})";
            }
            else
            {
                return $"Tudo certo: {Pessoas} pessoas (até {LimiteDePessoas})";
            }
        }
    }
}
