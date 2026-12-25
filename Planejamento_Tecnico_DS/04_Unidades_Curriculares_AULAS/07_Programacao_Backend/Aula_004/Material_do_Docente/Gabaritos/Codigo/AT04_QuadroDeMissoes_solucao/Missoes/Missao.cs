using AT04_QuadroDeMissoes_solucao.Personagens;

namespace AT04_QuadroDeMissoes_solucao.Missoes
{
    public class Missao
    {
        public string Nome { get; private set; }
        public Personagem Heroi { get; private set; }
        public StatusDaMissao Status { get; private set; }

        public Missao(string nome, Personagem heroi)
        {
            Nome = nome;
            Heroi = heroi;
            Status = StatusDaMissao.Disponivel;
        }

        public void Iniciar()
        {
            if (Status != StatusDaMissao.Disponivel)
            {
                throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para iniciar uma missão Disponível.");
            }

            Status = StatusDaMissao.EmAndamento;
        }

        public void Concluir()
        {
            if (Status != StatusDaMissao.EmAndamento)
            {
                throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para concluir uma missão Em andamento.");
            }

            Status = StatusDaMissao.Concluida;
        }

        public string DescreverStatus()
        {
            if (Status == StatusDaMissao.Disponivel)
            {
                return "Disponível";
            }
            else if (Status == StatusDaMissao.EmAndamento)
            {
                return "Em andamento";
            }
            else
            {
                return "Concluída";
            }
        }
    }
}
