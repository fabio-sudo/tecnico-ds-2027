namespace AT06_PlaylistMisturada_solucao.Faixas
{
    public class Musica : Faixa
    {
        public Musica(string titulo) : base(titulo)
        {
        }

        public override string Tocar()
        {
            return "toca do começo ao fim";
        }
    }
}
