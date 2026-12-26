namespace Exemplo_LeiturasDaPrensa.Sensores
{
    public class Leitura
    {
        public string Hora { get; private set; }
        public int Temperatura { get; private set; }   // em °C

        public Leitura(string hora, int temperatura)
        {
            Hora = hora;
            Temperatura = temperatura;
        }
    }
}
