namespace Demonstracao_Controle.Controles
{
    public class Controle
    {
        const int BateriaCheia = 100;     // em %
        const int GastoPorPartida = 15;   // em %

        public int Bateria { get; private set; }   // em %

        public Controle(int bateria)
        {
            Bateria = bateria;
        }

        public void Jogar()
        {
            if (Bateria < GastoPorPartida)
            {
                throw new InvalidOperationException($"Só {Bateria}% de bateria. Uma partida gasta {GastoPorPartida}%.");
            }

            Bateria = Bateria - GastoPorPartida;
        }

        public void Carregar()
        {
            Bateria = BateriaCheia;
        }
    }
}
