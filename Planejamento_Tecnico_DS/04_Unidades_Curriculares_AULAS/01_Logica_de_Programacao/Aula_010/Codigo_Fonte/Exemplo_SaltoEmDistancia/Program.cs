// Exemplo resolvido: a melhor marca no salto em distância
// O atleta tem 3 tentativas. O programa guarda a maior distância.

double melhor = 0;   // o menor valor possível: qualquer salto ganha dele

for (int tentativa = 1; tentativa <= 3; tentativa++)
{
    Console.Write($"Distância da tentativa {tentativa}, em metros: ");
    double distancia = Convert.ToDouble(Console.ReadLine());

    if (distancia > melhor)
    {
        melhor = distancia;
    }
}

Console.WriteLine($"Melhor marca: {melhor:F2} m");
