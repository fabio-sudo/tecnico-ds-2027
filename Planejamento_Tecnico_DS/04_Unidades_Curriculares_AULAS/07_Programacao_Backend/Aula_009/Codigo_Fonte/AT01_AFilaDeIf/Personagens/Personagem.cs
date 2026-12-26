namespace AT01_AFilaDeIf.Personagens
{
    public class Personagem
    {
        public string Nome { get; private set; }
        public string Tipo { get; private set; }   // "guerreiro", "mago" ou "arqueiro"

        public Personagem(string nome, string tipo)
        {
            Nome = nome;
            Tipo = tipo;
        }

        public string Atacar()
        {
            if (Tipo == "guerreiro")
            {
                return "golpe de espada";
            }
            else if (Tipo == "mago")
            {
                return "bola de fogo";
            }
            else
            {
                return "flecha certeira";
            }
        }

        public string Defender()
        {
            if (Tipo == "guerreiro")
            {
                return "levanta o escudo";
            }
            else
            {
                return "cria uma barreira de magia";
            }
        }
    }
}
