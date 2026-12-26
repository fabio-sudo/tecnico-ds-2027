namespace AT04_SaveEstragado_solucao.Saves
{
    public class JogoSalvo
    {
        public string Jogador { get; private set; }
        public int Fase { get; private set; }
        public bool Zerado { get; private set; }   // chegou ao fim?
        public int Moedas { get; private set; }

        public JogoSalvo(string jogador, int fase, bool zerado, int moedas)
        {
            Jogador = jogador;
            Fase = fase;
            Zerado = zerado;
            Moedas = moedas;
        }

        public void PassarDeFase()
        {
            if (Zerado == false)
            {
                Fase = Fase + 1;
            }
        }

        public void GanharMoedas(int moedas)
        {
            Moedas = Moedas + moedas;
        }
    }
}
