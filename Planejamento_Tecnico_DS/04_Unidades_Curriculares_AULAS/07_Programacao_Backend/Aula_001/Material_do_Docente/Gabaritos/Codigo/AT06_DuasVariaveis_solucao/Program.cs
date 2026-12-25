// AT06 - Duas variáveis, uma ficha só (complementar)

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Gols = 7;

Jogador reserva = new Jogador();   // agora são duas fichas
reserva.Nome = "Eva";
reserva.Gols = 0;

Console.WriteLine($"{ana.Nome}: {ana.Gols} gols");
Console.WriteLine($"{reserva.Nome}: {reserva.Gols} gols");

class Jogador
{
    public string Nome = "";
    public int Gols;
}
