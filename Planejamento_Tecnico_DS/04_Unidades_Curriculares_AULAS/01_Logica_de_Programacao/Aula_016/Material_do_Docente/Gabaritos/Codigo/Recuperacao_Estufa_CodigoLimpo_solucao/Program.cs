// Monitor da Estufa

const int TemperaturaMinima = 60;     // abaixo disso, a tinta não seca
const int TemperaturaDoSensor = 120;
const int MaximoDeLeituras = 6;

int quantidade = LerQuantidade();
double soma = 0;   // acumulador
int frias = 0;     // contador

for (int leitura = 1; leitura <= quantidade; leitura++)
{
    double temperatura = LerTemperatura(leitura);
    soma = soma + temperatura;

    if (temperatura < TemperaturaMinima)
    {
        frias = frias + 1;
    }
}

double media = soma / quantidade;

Console.WriteLine("RESUMO DA ESTUFA");
Console.WriteLine($"Média: {media:F1} °C");

if (media < TemperaturaMinima)
{
    Console.WriteLine("A estufa está fria.");
}

Console.WriteLine($"Leituras frias: {frias}");

int LerQuantidade()
{
    int lidas = 0;   // ainda não foi digitada

    while (lidas < 1 || lidas > MaximoDeLeituras)
    {
        Console.Write($"Quantas leituras, de 1 a {MaximoDeLeituras}? ");

        if (!int.TryParse(Console.ReadLine(), out lidas))
        {
            lidas = 0;   // letra não é quantidade
        }
    }

    return lidas;
}

double LerTemperatura(int numero)
{
    double temperatura = -1;   // ainda não foi feita

    while (temperatura < 0 || temperatura > TemperaturaDoSensor)
    {
        Console.Write($"Temperatura {numero}, de 0 a {TemperaturaDoSensor} °C: ");

        if (!double.TryParse(Console.ReadLine(), out temperatura))
        {
            temperatura = -1;   // letra não é temperatura
        }
    }

    return temperatura;
}
