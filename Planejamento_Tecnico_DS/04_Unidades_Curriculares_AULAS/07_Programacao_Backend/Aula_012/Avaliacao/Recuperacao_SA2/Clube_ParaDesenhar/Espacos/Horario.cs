namespace Clube_ParaDesenhar.Espacos
{
    public class Horario
    {
        public string Hora { get; private set; }
        public bool Livre { get; private set; }

        public Horario(string hora)
        {
            Hora = hora;
            Livre = true;
        }
    }
}
