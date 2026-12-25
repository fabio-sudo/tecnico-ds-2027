namespace SA1_CadastroDaOficina.Maquinas
{
    public class Prensa : Equipamento
    {
        const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir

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

        public string CalcularSituacao()
        {
            if (UltimaLeitura > LimiteDeTemperatura)
            {
                return "ACIMA DO LIMITE";
            }
            else
            {
                return "Dentro do limite";
            }
        }
    }
}
