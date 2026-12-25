using AT06_ReservaDaQuadra_solucao.Quadras;
using AT06_ReservaDaQuadra_solucao.Reservas;

// AT06 - A reserva da quadra: o programa está pronto; faltam as classes do diagrama

Quadra coberta = new Quadra("Quadra coberta", "futsal");
Quadra areia = new Quadra("Quadra de areia", "vôlei");

Reserva treino = new Reserva(18, coberta);
Reserva jogo = new Reserva(20, areia);

treino.Cancelar();

Console.WriteLine(treino.Apresentar());
Console.WriteLine(jogo.Apresentar());
