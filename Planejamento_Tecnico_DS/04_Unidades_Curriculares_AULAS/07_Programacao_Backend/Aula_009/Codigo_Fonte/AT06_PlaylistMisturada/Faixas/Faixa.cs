namespace AT06_PlaylistMisturada.Faixas
{
    public class Faixa
    {
        public string Titulo { get; private set; }
        public string Tipo { get; private set; }   // "música", "podcast" ou "áudio"

        public Faixa(string titulo, string tipo)
        {
            Titulo = titulo;
            Tipo = tipo;
        }

        public string Tocar()
        {
            if (Tipo == "música")
            {
                return "toca do começo ao fim";
            }
            else if (Tipo == "podcast")
            {
                return "continua de onde parou";
            }
            else
            {
                return "toca acelerado";
            }
        }
    }
}
