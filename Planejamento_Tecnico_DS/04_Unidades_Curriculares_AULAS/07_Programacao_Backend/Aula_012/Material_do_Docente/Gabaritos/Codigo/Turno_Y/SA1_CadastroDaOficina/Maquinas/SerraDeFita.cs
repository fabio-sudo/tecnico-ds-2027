namespace SA1_CadastroDaOficina.Maquinas
{
    public class SerraDeFita : Equipamento
    {
        const int VelocidadeMaxima = 120;   // em m/min: o que o medidor consegue medir

        public int LimiteDeVelocidade { get; private set; }   // em m/min
        public int UltimaVelocidade { get; private set; }   // em m/min

        public SerraDeFita(string nome, int limite, int ano) : base(nome, ano)
        {
            if (limite < 1 || limite > VelocidadeMaxima)
            {
                throw new ArgumentException($"Limite inválido na {nome}: {limite} m/min. Use de 1 a {VelocidadeMaxima}.");
            }

            LimiteDeVelocidade = limite;
        }

        public void RegistrarVelocidade(int velocidade)
        {
            if (velocidade < 0 || velocidade > VelocidadeMaxima)
            {
                throw new ArgumentException($"Velocidade inválida na {Nome}: {velocidade} m/min. Use de 0 a {VelocidadeMaxima}.");
            }

            UltimaVelocidade = velocidade;
        }

        public override string Inspecionar()
        {
            string medidas = $"{UltimaVelocidade} m/min (até {LimiteDeVelocidade})";

            if (UltimaVelocidade > LimiteDeVelocidade)
            {
                return $"ACIMA DO LIMITE: {medidas}";
            }
            else
            {
                return $"Dentro do limite: {medidas}";
            }
        }
    }
}
