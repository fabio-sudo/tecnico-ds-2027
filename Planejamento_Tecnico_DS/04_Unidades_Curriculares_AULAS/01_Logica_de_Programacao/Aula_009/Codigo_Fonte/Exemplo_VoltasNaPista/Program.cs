// Exemplo resolvido: as voltas do treino na pista (laço while)
// O treino continua enquanto a resposta for 1.

int resposta = 1;

while (resposta == 1)
{
    Console.WriteLine("Mais uma volta na pista!");
    Console.Write("Continua o treino? (1 = sim, 0 = não): ");
    resposta = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("Treino encerrado. Hora de alongar.");
