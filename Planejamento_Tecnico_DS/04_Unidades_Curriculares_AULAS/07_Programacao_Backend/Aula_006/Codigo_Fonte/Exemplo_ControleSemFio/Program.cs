using Exemplo_ControleSemFio.Controles;
using Exemplo_ControleSemFio.Jogadores;

// Exemplo: o controle sem fio, com uma classe para cada assunto

Controle azul = new Controle(100);
Controle preto = new Controle(20);

Jogador lia = new Jogador("Lia", azul);
Jogador caio = new Jogador("Caio", preto);

lia.Controle.Jogar();
lia.Controle.Jogar();
caio.Controle.Jogar();

Jogador[] jogadores = { lia, caio };

for (int i = 0; i < jogadores.Length; i++)
{
    Console.WriteLine($"{jogadores[i].Nome}: controle com {jogadores[i].Controle.Bateria}% de bateria");
}
