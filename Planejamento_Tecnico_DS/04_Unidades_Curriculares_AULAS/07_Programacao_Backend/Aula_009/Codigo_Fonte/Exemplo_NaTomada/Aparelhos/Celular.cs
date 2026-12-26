namespace Exemplo_NaTomada.Aparelhos
{
    public class Celular : IRecarregavel
    {
        public string Nome { get; private set; }
        public int Bateria { get; private set; }   // de 0 a 100

        public Celular(string nome, int bateria)
        {
            Nome = nome;
            Bateria = bateria;
        }

        public int CalcularMinutos()
        {
            return 100 - Bateria;   // 1 minuto para cada 1%
        }
    }
}
