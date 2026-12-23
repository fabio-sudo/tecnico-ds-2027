// Exemplo resolvido: as notas dos juízes no skate
// Cada nota vai de 0 a 10. Fora disso, o programa pergunta de novo.

double soma = 0;

for (int juiz = 1; juiz <= 3; juiz++)
{
    double nota = -1;   // nota nova: ainda não foi dada

    while (nota < 0 || nota > 10)
    {
        Console.Write($"Nota do juiz {juiz}, de 0 a 10: ");
        nota = Convert.ToDouble(Console.ReadLine());
    }

    soma = soma + nota;
}

double media = soma / 3;
Console.WriteLine($"Média da manobra: {media:F1}");
