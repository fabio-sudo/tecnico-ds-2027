namespace AT06_EstanteDeJogos_solucao.Jogos
{
    public class JogoFisico : Jogo
    {
        public string EmprestadoPara { get; private set; }

        public JogoFisico(string titulo) : base(titulo)
        {
            EmprestadoPara = "ninguém";
        }

        public void Emprestar(string amigo)
        {
            EmprestadoPara = amigo;
        }
    }
}
