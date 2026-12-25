using Exemplo_ControleSemFio.Controles;

namespace Exemplo_ControleSemFio.Jogadores
{
    public class Jogador
    {
        public string Nome { get; private set; }
        public Controle Controle { get; private set; }

        public Jogador(string nome, Controle controle)
        {
            Nome = nome;
            Controle = controle;
        }
    }
}
