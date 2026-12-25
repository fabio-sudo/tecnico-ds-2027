using AT04_FaseDoChefe.Chefes;

namespace AT04_FaseDoChefe.Fases
{
    public class Fase
    {
        public string Nome { get; private set; }
        public Chefe Chefe { get; private set; }
        public StatusDaFase Status { get; private set; }

        public Fase(string nome, Chefe chefe)
        {
            Nome = nome;
            Chefe = chefe;
            Status = StatusDaFase.Bloqueada;
        }

        public void Abrir()
        {
            if (Status != StatusDaFase.Bloqueada)
            {
                throw new InvalidOperationException($"{Nome} está {Status}. Só dá para abrir uma fase Bloqueada.");
            }

            Status = StatusDaFase.Aberta;
        }

        public void Vencer()
        {
            if (Status != StatusDaFase.Aberta || Chefe.Vida > 0)
            {
                throw new InvalidOperationException($"Para vencer {Nome}, a fase precisa estar Aberta e {Chefe.Nome}, sem vida.");
            }

            Status = StatusDaFase.Vencida;
        }

        public string Apresentar()
        {
            return $"{Nome} - {Chefe.Nome}, vida {Chefe.Vida}: {Status}";
        }
    }
}
