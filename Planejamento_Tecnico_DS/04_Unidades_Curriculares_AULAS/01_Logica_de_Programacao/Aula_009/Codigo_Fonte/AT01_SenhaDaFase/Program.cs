// AT01 - A senha da fase
// O jogo pergunta a senha enquanto ela for diferente de 2027.

int senha = 0;

while (senha != 2027)
{
    Console.Write("Digite a senha da fase: ");
    senha = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("Fase liberada!");
