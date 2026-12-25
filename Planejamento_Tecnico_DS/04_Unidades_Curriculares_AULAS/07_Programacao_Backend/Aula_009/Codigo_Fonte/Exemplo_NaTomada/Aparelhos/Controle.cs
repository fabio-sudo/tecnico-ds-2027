namespace Exemplo_NaTomada.Aparelhos
{
    public class Controle : IRecarregavel
    {
        public string Nome { get; private set; }

        public Controle(string nome)
        {
            Nome = nome;
        }

        public int CalcularMinutos()
        {
            return 90;   // este não mostra a bateria: fica sempre 90 minutos
        }
    }
}
