using SA1_CadastroDaOficina.Inspecoes;

namespace SA1_CadastroDaOficina.Maquinas
{
    public abstract class Equipamento : IInspecionavel
    {
        public string Nome { get; private set; }
        public StatusDaMaquina Status { get; private set; }
        public int Ano { get; private set; }

        public Equipamento(string nome, int ano)
        {
            Nome = nome;
            Ano = ano;
            Status = StatusDaMaquina.Operando;
        }

        public void EnviarParaManutencao()
        {
            Status = StatusDaMaquina.EmManutencao;
        }

        public void VoltarAOperar()
        {
            Status = StatusDaMaquina.Operando;
        }

        public string DescreverStatus()
        {
            if (Status == StatusDaMaquina.EmManutencao)
            {
                return "Em manutenção";
            }
            else
            {
                return "Operando";
            }
        }

        public abstract string Inspecionar();
        public abstract bool PrecisaDeAtencao();
    }
}
