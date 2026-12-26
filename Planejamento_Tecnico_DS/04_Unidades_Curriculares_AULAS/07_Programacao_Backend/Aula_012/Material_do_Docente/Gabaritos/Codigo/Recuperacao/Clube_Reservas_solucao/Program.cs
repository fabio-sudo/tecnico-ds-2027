using System.Text.Json;
using Clube_Reservas_solucao.Arquivos;
using Clube_Reservas_solucao.Reservas;

// Recuperação da SA2, Parte 2 - As reservas do clube do bairro (fictício)

ArquivoDeReservas arquivo = new ArquivoDeReservas("../../../reservas.json");

List<Reserva> reservas = new List<Reserva>();

try
{
    reservas = arquivo.Carregar();
}
catch (JsonException erro)
{
    Console.WriteLine($"O reservas.json parou na linha {erro.LineNumber + 1}. Ficou uma cópia em reservas_com_erro.json.");
    arquivo.GuardarCopia();
}

Console.WriteLine("RESERVAS");

foreach (Reserva reserva in reservas)
{
    Console.WriteLine($"{reserva.Numero}  {reserva.Espaco,-12}{reserva.Pessoa,-6}paga: {reserva.Paga}");
}

arquivo.Gravar(reservas);
Console.WriteLine($"{reservas.Count} reservas gravadas.");
