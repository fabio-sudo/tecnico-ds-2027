namespace Exemplo_RedeSocial.Publicacoes
{
    public abstract class Publicacao
    {
        public string Autor { get; private set; }
        public int Curtidas { get; private set; }

        public Publicacao(string autor)
        {
            Autor = autor;
        }

        public void Curtir()
        {
            Curtidas = Curtidas + 1;
        }
    }
}
