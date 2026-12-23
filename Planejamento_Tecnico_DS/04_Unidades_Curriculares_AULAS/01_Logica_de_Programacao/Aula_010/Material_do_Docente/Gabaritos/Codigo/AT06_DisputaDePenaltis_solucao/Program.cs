// AT06 - A disputa de pênaltis (complementar)
// 5 cobranças. Só valem as respostas 1 (gol) e 0 (perdeu).

int gols = 0;   // contador

for (int cobranca = 1; cobranca <= 5; cobranca++)
{
    int resposta = -1;   // cobrança nova: ainda não foi batida

    while (resposta != 0 && resposta != 1)
    {
        Console.Write($"Cobrança {cobranca} (1 = gol, 0 = perdeu): ");
        resposta = Convert.ToInt32(Console.ReadLine());
    }

    if (resposta == 1)
    {
        gols = gols + 1;
    }
}

double aproveitamento = gols * 100.0 / 5;
Console.WriteLine($"Gols: {gols} de 5");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
