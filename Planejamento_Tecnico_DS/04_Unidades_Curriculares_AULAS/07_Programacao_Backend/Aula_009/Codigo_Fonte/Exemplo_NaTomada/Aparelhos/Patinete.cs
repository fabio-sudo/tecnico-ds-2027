namespace Exemplo_NaTomada.Aparelhos
{
    public class Patinete : IRecarregavel
    {
        public string Nome { get; private set; }
        public int Bateria { get; private set; }   // de 0 a 100

        public Patinete(string nome, int bateria)
        {
            Nome = nome;
            Bateria = bateria;
        }

        public int CalcularMinutos()
        {
            return (100 - Bateria) * 4;   // 4 minutos para cada 1%
        }
    }
}
