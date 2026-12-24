// AT03 - O placar da final (prática guiada)

string[] n = { "Bia", "Leo", "Nina" };
int[,] p =
{
    { 300, 450, 200 },
    { 250, 500, 400 },
    { 500, 200, 400 }
};

Console.WriteLine("PLACAR DA FINAL");

int a = p[0, 0] + p[0, 1] + p[0, 2];
if (a >= 1000)
{
    Console.WriteLine($"{n[0]}: {a} pontos - passou");
}
else
{
    Console.WriteLine($"{n[0]}: {a} pontos - fora");
}

int b = p[1, 0] + p[1, 1] + p[1, 2];
if (b >= 1000)
{
    Console.WriteLine($"{n[1]}: {b} pontos - passou");
}
else
{
    Console.WriteLine($"{n[1]}: {b} pontos - fora");
}

int c = p[2, 0] + p[2, 1] + p[2, 2];
if (c >= 1000)
{
    Console.WriteLine($"{n[2]}: {c} pontos - passou");
}
else
{
    Console.WriteLine($"{n[2]}: {c} pontos - fora");
}
