namespace AT06_PlaylistMisturada_solucao.Faixas
{
    public abstract class Faixa
    {
        public string Titulo { get; private set; }

        public Faixa(string titulo)
        {
            Titulo = titulo;
        }

        public abstract string Tocar();
    }
}
