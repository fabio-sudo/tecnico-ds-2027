using Clube_Reservas.Arquivos;
using Clube_Reservas.Reservas;

// Recuperação da SA2, Parte 2 - As reservas do clube do bairro (fictício)

ArquivoDeReservas arquivo = new ArquivoDeReservas("../../../reservas.json");

List<Reserva> reservas = new List<Reserva>();
reservas.Add(new Reserva(1, "QUADRA-01", "Rita"));
reservas.Add(new Reserva(2, "PISCINA-01", "Caio"));
reservas.Add(new Reserva(3, "QUADRA-02", "Lina"));

reservas.First(reserva => reserva.Numero == 2).Pagar();

Console.WriteLine("RESERVAS");

foreach (Reserva reserva in reservas)
{
    Console.WriteLine($"{reserva.Numero}  {reserva.Espaco,-12}{reserva.Pessoa,-6}paga: {reserva.Paga}");
}

arquivo.Gravar(reservas);
Console.WriteLine($"{reservas.Count} reservas gravadas.");
