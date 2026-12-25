namespace SA1_CadastroDaOficina_aula04.Maquinas
{
    public class Maquina
    {
        const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir

        public string Nome { get; private set; }
        public int LimiteDeTemperatura { get; private set; }   // em °C
        public StatusDaMaquina Status { get; private set; }
        public int Ano { get; private set; }
        public int UltimaLeitura { get; private set; }         // em °C

        public Maquina(string nome, int limite, int ano)
        {
            if (limite < 1 || limite > TemperaturaMaxima)
            {
                throw new ArgumentException($"Limite inválido na {nome}: {limite} °C. Use de 1 a {TemperaturaMaxima}.");
            }

            Nome = nome;
            LimiteDeTemperatura = limite;
            Ano = ano;
            Status = StatusDaMaquina.Operando;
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

        public void EnviarParaManutencao()
        {
            Status = StatusDaMaquina.EmManutencao;
        }

        public void VoltarAOperar()
        {
            Status = StatusDaMaquina.Operando;
        }

        public string DescreverStatus()
        {
            if (Status == StatusDaMaquina.EmManutencao)
            {
                return "Em manutenção";
            }
            else
            {
                return "Operando";
            }
        }
    }
}
