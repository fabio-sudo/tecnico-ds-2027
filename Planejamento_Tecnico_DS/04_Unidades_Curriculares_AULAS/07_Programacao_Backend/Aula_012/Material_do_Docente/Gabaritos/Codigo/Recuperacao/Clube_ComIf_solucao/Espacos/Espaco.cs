using Clube_ComIf_solucao.Conferencias;

namespace Clube_ComIf_solucao.Espacos
{
    public abstract class Espaco : IConferivel
    {
        public string Nome { get; private set; }

        public Espaco(string nome)
        {
            Nome = nome;
        }

        public abstract string Conferir();
    }
}
