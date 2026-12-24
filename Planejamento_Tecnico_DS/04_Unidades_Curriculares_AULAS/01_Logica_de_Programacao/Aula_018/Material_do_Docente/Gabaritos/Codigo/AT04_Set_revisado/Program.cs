// Placar do set de vôlei: vence quem chega a 25 com 2 pontos de vantagem.
const int PontosDoSet = 25;
const int VantagemMinima = 2;

int pontosDoAzul = 25;
int pontosDoVerde = 22;
int vantagem = pontosDoAzul - pontosDoVerde;

if (pontosDoAzul >= PontosDoSet && vantagem >= VantagemMinima)
{
    Console.WriteLine("O Azul venceu o set!");
}
