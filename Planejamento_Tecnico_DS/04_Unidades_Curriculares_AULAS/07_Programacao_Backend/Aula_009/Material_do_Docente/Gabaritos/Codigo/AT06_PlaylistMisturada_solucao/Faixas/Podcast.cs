namespace AT06_PlaylistMisturada_solucao.Faixas
{
    public class Podcast : Faixa
    {
        public Podcast(string titulo) : base(titulo)
        {
        }

        public override string Tocar()
        {
            return "continua de onde parou";
        }
    }
}
