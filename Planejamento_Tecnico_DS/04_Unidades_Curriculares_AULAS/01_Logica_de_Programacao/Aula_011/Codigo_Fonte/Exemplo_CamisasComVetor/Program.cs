// Exemplo resolvido: as camisas do vestiário, com um vetor
// Um nome só para todos os armários. O número entre colchetes escolhe o armário.

int[] camisas = { 10, 7, 9, 23, 5 };

for (int i = 0; i < camisas.Length; i++)
{
    Console.WriteLine($"Armário {i}: camisa {camisas[i]}");
}
