namespace Clube_ComIf_solucao.Espacos
{
    public class Piscina : Espaco
    {
        public int TemperaturaMinima { get; private set; }   // em °C
        public int Temperatura { get; private set; }         // em °C

        public Piscina(string nome, int minima) : base(nome)
        {
            TemperaturaMinima = minima;
        }

        public void RegistrarTemperatura(int temperatura)
        {
            Temperatura = temperatura;
        }

        public override string Conferir()
        {
            if (Temperatura < TemperaturaMinima)
            {
                return $"FRIA: {Temperatura} °C (mínimo {TemperaturaMinima})";
            }
            else
            {
                return $"Tudo certo: {Temperatura} °C (mínimo {TemperaturaMinima})";
            }
        }
    }
}
