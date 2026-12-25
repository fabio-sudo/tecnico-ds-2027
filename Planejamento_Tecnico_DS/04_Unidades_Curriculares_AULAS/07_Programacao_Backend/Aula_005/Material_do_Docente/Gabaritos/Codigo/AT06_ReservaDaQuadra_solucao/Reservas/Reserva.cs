using AT06_ReservaDaQuadra_solucao.Quadras;

namespace AT06_ReservaDaQuadra_solucao.Reservas
{
    public class Reserva
    {
        const int UltimaHora = 22;

        public int Hora { get; private set; }
        public Quadra Quadra { get; private set; }
        public StatusDaReserva Status { get; private set; }

        public Reserva(int hora, Quadra quadra)
        {
            if (hora < 0 || hora > UltimaHora)
            {
                throw new ArgumentException($"Hora inválida: {hora}. Use de 0 a {UltimaHora}.");
            }

            Hora = hora;
            Quadra = quadra;
            Status = StatusDaReserva.Marcada;
        }

        public void Cancelar()
        {
            if (Status != StatusDaReserva.Marcada)
            {
                throw new InvalidOperationException($"A reserva das {Hora}h está {Status}. Só dá para cancelar uma reserva Marcada.");
            }

            Status = StatusDaReserva.Cancelada;
        }

        public string Apresentar()
        {
            return $"{Hora}h - {Quadra.Nome} ({Quadra.Esporte}): {Status}";
        }
    }
}
