// Exemplo resolvido: as cestas com o total de cada jogadora e o de cada jogo
// linha: jogadora (3); coluna: jogo (4)

string[] nomes = { "Ana", "Bia", "Lia" };
int[,] cestas =
{
    { 4, 9, 2, 7 },
    { 6, 3, 8, 5 },
    { 1, 10, 0, 12 }
};
int jogadoras = 3;
int jogos = 4;

// total da linha: a jogadora fica no laço de fora
for (int jogadora = 0; jogadora < jogadoras; jogadora++)
{
    int total = 0;   // começa de novo a cada jogadora

    for (int jogo = 0; jogo < jogos; jogo++)
    {
        total = total + cestas[jogadora, jogo];
    }

    Console.WriteLine($"{nomes[jogadora]}: {total} cestas");
}

// total da coluna: o jogo passa para o laço de fora
for (int jogo = 0; jogo < jogos; jogo++)
{
    int total = 0;   // começa de novo a cada jogo

    for (int jogadora = 0; jogadora < jogadoras; jogadora++)
    {
        total = total + cestas[jogadora, jogo];
    }

    Console.WriteLine($"Jogo {jogo + 1}: {total} cestas");
}
