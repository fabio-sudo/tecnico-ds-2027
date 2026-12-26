namespace AT06_PlaylistMisturada_solucao.Faixas
{
    public class Audio : Faixa
    {
        public Audio(string titulo) : base(titulo)
        {
        }

        public override string Tocar()
        {
            return "toca acelerado";
        }
    }
}
