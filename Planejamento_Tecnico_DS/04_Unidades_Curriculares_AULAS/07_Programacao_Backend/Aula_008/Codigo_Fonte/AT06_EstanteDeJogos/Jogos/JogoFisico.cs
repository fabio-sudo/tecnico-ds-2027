namespace AT06_EstanteDeJogos.Jogos
{
    public class JogoFisico
    {
        public string Titulo { get; private set; }
        public int HorasJogadas { get; private set; }
        public string EmprestadoPara { get; private set; }

        public JogoFisico(string titulo)
        {
            Titulo = titulo;
            EmprestadoPara = "ninguém";
        }

        public void Jogar(int horas)
        {
            HorasJogadas = HorasJogadas + horas;
        }

        public void Emprestar(string amigo)
        {
            EmprestadoPara = amigo;
        }
    }
}
