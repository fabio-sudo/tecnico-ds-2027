namespace AT03_TimeDaEscola_solucao.Times
{
    public class Jogador
    {
        public string Nome { get; private set; }
        public string Posicao { get; private set; }
        public bool Machucado { get; private set; }

        public Jogador(string nome, string posicao)
        {
            Nome = nome;
            Posicao = posicao;
        }

        public void Machucar()
        {
            Machucado = true;
        }

        public string Apresentar()
        {
            if (Machucado)
            {
                return $"{Nome} ({Posicao}) - fora, com lesão";
            }
            else
            {
                return $"{Nome} ({Posicao})";
            }
        }
    }
}
