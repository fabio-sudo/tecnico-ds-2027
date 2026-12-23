// Demonstração do docente (E2): os dados saem do código e vão para o arquivo
// Ponto de partida: o elenco está escrito no programa. Elenco novo é programa novo.

string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 7, 3, 5, 9 };
int total = 0;

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{nomes[i]}, camisa {camisas[i]}: {gols[i]} gols");
    total = total + gols[i];
}

Console.WriteLine($"Total: {total} gols");
