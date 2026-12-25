namespace Exemplo_GrupoDaTurma.Conversas
{
    public class Mensagem
    {
        public Pessoa Autor { get; private set; }
        public string Texto { get; private set; }

        public Mensagem(Pessoa autor, string texto)
        {
            Autor = autor;
            Texto = texto;
        }
    }
}
