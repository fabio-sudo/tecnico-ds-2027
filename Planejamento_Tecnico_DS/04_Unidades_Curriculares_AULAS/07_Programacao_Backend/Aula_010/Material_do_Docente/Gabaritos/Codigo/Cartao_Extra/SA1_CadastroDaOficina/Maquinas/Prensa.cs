namespace SA1_CadastroDaOficina.Maquinas
{
    public class Prensa : Equipamento
    {
        const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir
        const int VibracaoMaxima = 50;    // em mm/s: o que o sensor consegue medir
        const int LimiteDeVibracao = 7;   // em mm/s: igual para todas as prensas
        public int UltimaVibracao { get; private set; }   // em mm/s

        public int LimiteDeTemperatura { get; private set; }   // em °C
        public int UltimaLeitura { get; private set; }         // em °C

        public Prensa(string nome, int limite, int ano) : base(nome, ano)
        {
            if (limite < 1 || limite > TemperaturaMaxima)
            {
                throw new ArgumentException($"Limite inválido na {nome}: {limite} °C. Use de 1 a {TemperaturaMaxima}.");
            }

            LimiteDeTemperatura = limite;
        }

        public void RegistrarLeitura(int temperatura)
        {
            if (temperatura < 0 || temperatura > TemperaturaMaxima)
            {
                throw new ArgumentException($"Leitura inválida na {Nome}: {temperatura} °C. Use de 0 a {TemperaturaMaxima}.");
            }

            UltimaLeitura = temperatura;
        }

        public void RegistrarVibracao(int vibracao)
        {
            if (vibracao < 0 || vibracao > VibracaoMaxima)
            {
                throw new ArgumentException($"Vibração inválida na {Nome}: {vibracao} mm/s. Use de 0 a {VibracaoMaxima}.");
            }

            UltimaVibracao = vibracao;
        }

        public override bool PrecisaDeAtencao()
        {
            return UltimaLeitura > LimiteDeTemperatura || UltimaVibracao > LimiteDeVibracao;
        }

        public override string Inspecionar()
        {
            string medidas = $"{UltimaLeitura} °C (até {LimiteDeTemperatura}), {UltimaVibracao} mm/s (até {LimiteDeVibracao})";

            if (PrecisaDeAtencao())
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
