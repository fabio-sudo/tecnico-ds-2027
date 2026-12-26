namespace AT03_JogoSalvo_solucao.Saves
{
    public class JogoSalvo
    {
        public string Jogador { get; private set; }
        public int Fase { get; private set; }
        public bool Zerado { get; private set; }   // chegou ao fim?

        public JogoSalvo(string jogador, int fase, bool zerado)
        {
            Jogador = jogador;
            Fase = fase;
            Zerado = zerado;
        }

        public void PassarDeFase()
        {
            if (Zerado == false)
            {
                Fase = Fase + 1;
            }
        }
    }
}
