namespace NP1b_CadaUmDoSeuJeito_exemplo.Personagens
{
    public class Vocalista : Personagem
    {
        public string Musica { get; private set; }

        public Vocalista(string nome, string musica) : base(nome)
        {
            if (musica == "")
            {
                throw new ArgumentException($"Falta a música de {nome}.");
            }

            Musica = musica;
        }

        public override string Agir()
        {
            GastarEnergia(30);
            return $"canta {Musica} e chama a plateia";
        }
    }
}
