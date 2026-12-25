// AT04 - Os personagens do jogo (prática guiada)
// Alguém organizou só os níveis, do maior para o menor.

string[] nomes = { "Lia", "Theo", "Kai" };
int[] niveis = { 12, 9, 5 };
int[] vidas = { 80, 60, 100 };

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{nomes[i]}: nível {niveis[i]}, vida {vidas[i]}");
}
