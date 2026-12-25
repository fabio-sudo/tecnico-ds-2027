using Exemplo_ShowOrganizado.Bandas;

namespace Exemplo_ShowOrganizado.Shows
{
    public class Show
    {
        public string Horario { get; private set; }
        public Banda Banda { get; private set; }
        public StatusDoShow Status { get; private set; }

        public Show(string horario, Banda banda)
        {
            Horario = horario;
            Banda = banda;
            Status = StatusDoShow.Marcado;
        }

        public void Comecar()
        {
            if (Status != StatusDoShow.Marcado)
            {
                throw new InvalidOperationException($"O show das {Horario} está {DescreverStatus()}. Só um show Marcado pode começar.");
            }

            Status = StatusDoShow.NoPalco;
        }

        public void Encerrar()
        {
            if (Status != StatusDoShow.NoPalco)
            {
                throw new InvalidOperationException($"O show das {Horario} está {DescreverStatus()}. Só um show No palco pode ser encerrado.");
            }

            Status = StatusDoShow.Encerrado;
        }

        public string DescreverStatus()
        {
            if (Status == StatusDoShow.Marcado)
            {
                return "Marcado";
            }
            else if (Status == StatusDoShow.NoPalco)
            {
                return "No palco";
            }
            else
            {
                return "Encerrado";
            }
        }

        public string Apresentar()
        {
            return $"{Horario} - {Banda.Nome} ({Banda.Estilo}): {DescreverStatus()}";
        }
    }
}
