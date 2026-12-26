namespace Clube_ParaDesenhar.Espacos
{
    public abstract class Espaco
    {
        public string Nome { get; private set; }
        public List<Horario> Horarios { get; private set; }

        public Espaco(string nome)
        {
            Nome = nome;
            Horarios = new List<Horario>();   // nasce vazia
        }

        public void AbrirHorario(string hora)
        {
            Horarios.Add(new Horario(hora));   // o horário nasce aqui dentro
        }

        public abstract string Conferir();
    }
}
