// AT04 - O ranking da rodada
// Mostra as partidas, acha o recorde, diz em qual partida ele aconteceu e conta as partidas com 2000 pontos ou mais.

int[] pontos = { 1200, 900, 2500, 1800, 2100 };
int recorde = 0;          // qualquer pontuação ganha dele
int melhorPartida = 1;    // até aparecer outra, a melhor é a primeira
int partidasBoas = 0;     // contador: 2000 pontos ou mais

for (int i = 0; i < pontos.Length; i++)
{
    Console.WriteLine($"Partida {i + 1}: {pontos[i]}");

    if (pontos[i] > recorde)
    {
        recorde = pontos[i];
        melhorPartida = i + 1;
    }

    if (pontos[i] >= 2000)
    {
        partidasBoas = partidasBoas + 1;
    }
}

Console.WriteLine($"Recorde: {recorde}, na partida {melhorPartida}");
Console.WriteLine($"Partidas com 2000 pontos ou mais: {partidasBoas}");
