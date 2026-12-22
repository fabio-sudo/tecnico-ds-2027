// Treino: as estrelas da fase (este programa tem um defeito!)
// Regra do jogo (fictícia): 900 pontos ou mais = 3 estrelas; 600 ou mais = 2; 300 ou mais = 1; menos de 300 = nenhuma.
// Os jogadores reclamam: quem faz 950 pontos ganha só 1 estrela.

Console.Write("Pontos da fase: ");
int pontos = Convert.ToInt32(Console.ReadLine());
int estrelas = 0;

if (pontos >= 300)
{
    estrelas = 1;
}
else if (pontos >= 600)
{
    estrelas = 2;
}
else if (pontos >= 900)
{
    estrelas = 3;
}

Console.WriteLine($"Estrelas: {estrelas}");
