using SA1_CadastroDaOficina.Maquinas;

namespace SA1_CadastroDaOficina.Ordens
{
    public class OrdemDeServico
    {
        public int Numero { get; private set; }
        public Equipamento Equipamento { get; private set; }
        public List<Servico> Servicos { get; private set; }
        public StatusDaOrdem Status { get; private set; }
        public string Tecnico { get; private set; }

        public OrdemDeServico(int numero, Equipamento equipamento)
        {
            Numero = numero;
            Equipamento = equipamento;
            Servicos = new List<Servico>();   // nasce vazia
            Status = StatusDaOrdem.Aberta;
            Tecnico = "";   // ninguém pegou ainda
        }

        public void AdicionarServico(string descricao, int minutos)
        {
            if (Status == StatusDaOrdem.Concluida)
            {
                throw new InvalidOperationException($"A ordem {Numero} está Concluída. Não dá para adicionar um serviço.");
            }

            Servicos.Add(new Servico(descricao, minutos));   // o serviço nasce aqui dentro
        }

        public int CalcularMinutos()
        {
            int total = 0;   // acumulador

            foreach (Servico servico in Servicos)
            {
                total = total + servico.Minutos;
            }

            return total;
        }

        public void Iniciar(string tecnico)
        {
            if (Status != StatusDaOrdem.Aberta)
            {
                throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Aberta pode ser iniciada.");
            }

            if (tecnico == "")
            {
                throw new ArgumentException($"Falta o técnico da ordem {Numero}. Diga quem vai fazer o serviço.");
            }

            Tecnico = tecnico;
            Status = StatusDaOrdem.EmAndamento;
        }

        public void Concluir()
        {
            if (Status != StatusDaOrdem.EmAndamento)
            {
                throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Em andamento pode ser concluída.");
            }

            Status = StatusDaOrdem.Concluida;
        }

        public string DescreverStatus()
        {
            if (Status == StatusDaOrdem.Aberta)
            {
                return "Aberta";
            }
            else if (Status == StatusDaOrdem.EmAndamento)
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
