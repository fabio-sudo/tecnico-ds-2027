// Treino: as estrelas da fase (corrigido)
// Regra do jogo (fictícia): 900 pontos ou mais = 3 estrelas; 600 ou mais = 2; 300 ou mais = 1; menos de 300 = nenhuma.
// Correção: a condição mais difícil de alcançar (900) vem primeiro.

Console.Write("Pontos da fase: ");
int pontos = Convert.ToInt32(Console.ReadLine());
int estrelas = 0;

if (pontos >= 900)
{
    estrelas = 3;
}
else if (pontos >= 600)
{
    estrelas = 2;
}
else if (pontos >= 300)
{
    estrelas = 1;
}

Console.WriteLine($"Estrelas: {estrelas}");
