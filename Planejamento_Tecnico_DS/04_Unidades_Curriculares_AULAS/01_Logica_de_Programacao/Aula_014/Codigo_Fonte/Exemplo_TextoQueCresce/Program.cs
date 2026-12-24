// Exemplo resolvido: um texto que cresce dentro do laço

int[] pontos = { 25, 23, 27 };
string linha = "Time Azul:";   // acumulador de texto

for (int i = 0; i < pontos.Length; i++)
{
    linha = linha + $"{pontos[i],4}";
}

Console.WriteLine(linha);
