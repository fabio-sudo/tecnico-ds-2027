namespace Exemplo_RedeSocial.Publicacoes
{
    public class Foto : Publicacao
    {
        public string Legenda { get; private set; }

        public Foto(string autor, string legenda) : base(autor)
        {
            Legenda = legenda;
        }
    }
}
