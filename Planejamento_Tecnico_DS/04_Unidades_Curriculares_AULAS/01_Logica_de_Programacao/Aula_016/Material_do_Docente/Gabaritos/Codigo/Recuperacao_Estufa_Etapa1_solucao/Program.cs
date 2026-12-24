// Recuperação da SA3 - Monitor da Estufa (Metalúrgica Horizonte, empresa fictícia)
// Etapa 1: lê as temperaturas de uma zona e mostra o resumo

const int TemperaturaMinima = 60;     // abaixo disso, a tinta não seca: é alerta de estufa fria
const int TemperaturaDoSensor = 120;  // o limite do sensor, em °C
const int MaximoDeLeituras = 6;

int quantidade = LerQuantidade();
double[] temperaturas = new double[quantidade];

for (int i = 0; i < temperaturas.Length; i++)
{
    temperaturas[i] = LerTemperatura(i + 1);
}

double soma = 0;                       // acumulador
double maxima = 0;                     // qualquer leitura ganha
double minima = TemperaturaDoSensor;   // qualquer leitura ganha
int frias = 0;                         // contador

for (int i = 0; i < temperaturas.Length; i++)
{
    soma = soma + temperaturas[i];

    if (temperaturas[i] > maxima)
    {
        maxima = temperaturas[i];
    }

    if (temperaturas[i] < minima)
    {
        minima = temperaturas[i];
    }

    if (temperaturas[i] < TemperaturaMinima)
    {
        frias = frias + 1;
    }
}

Console.WriteLine("RESUMO DA ESTUFA");
Console.WriteLine($"Média: {soma / quantidade:F1} °C");
Console.WriteLine($"Máxima: {maxima:F1} °C");
Console.WriteLine($"Mínima: {minima:F1} °C");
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
