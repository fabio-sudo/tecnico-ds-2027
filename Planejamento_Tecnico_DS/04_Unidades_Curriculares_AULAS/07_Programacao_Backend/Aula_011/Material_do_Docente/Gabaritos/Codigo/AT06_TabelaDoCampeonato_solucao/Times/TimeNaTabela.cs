namespace AT06_TabelaDoCampeonato_solucao.Times
{
    public class TimeNaTabela
    {
        public string Nome { get; private set; }
        public int Pontos { get; private set; }
        public int Vitorias { get; private set; }
        public int Saldo { get; private set; }

        public TimeNaTabela(string nome, int pontos, int vitorias, int saldo)
        {
            Nome = nome;
            Pontos = pontos;
            Vitorias = vitorias;
            Saldo = saldo;
        }
    }
}
