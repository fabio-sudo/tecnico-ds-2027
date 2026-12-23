// AT06 - A parada nos boxes diz o que fazer (complementar)
// Regra do jogo de corrida (fictícia), do mais grave para o mais leve:
//   desgaste ou combustível fora de 0 a 100   = leitura inválida
//   desgaste >= 90 ou combustível <= 5        = BOX AGORA
//   desgaste >= 70 ou combustível <= 20       = PREPARE A PARADA
//   nos outros casos                          = SIGA NA PISTA

Console.Write("Desgaste dos pneus (%): ");
int desgaste = Convert.ToInt32(Console.ReadLine());
Console.Write("Combustível no tanque (%): ");
int combustivel = Convert.ToInt32(Console.ReadLine());

if (desgaste < 0 || desgaste > 100 || combustivel < 0 || combustivel > 100)
{
    Console.WriteLine("Leitura inválida: confira o painel.");
}
else if (desgaste >= 90 && combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: trocar os pneus e abastecer");
}
else if (desgaste >= 90)
{
    Console.WriteLine("BOX AGORA: trocar os pneus");
}
else if (combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: abastecer");
}
else if (desgaste >= 70 || combustivel <= 20)
{
    Console.WriteLine("PREPARE A PARADA");
}
else
{
    Console.WriteLine("SIGA NA PISTA");
}
