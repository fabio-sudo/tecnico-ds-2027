// Exemplo resolvido: o jogador é expulso? (futsal, regra simplificada para o exemplo)
// Regra: é expulso quem recebeu 2 cartões amarelos OU 1 cartão vermelho.
// || (OU): o resultado é verdadeiro quando PELO MENOS UMA das condições é verdadeira.

Console.Write("Cartões amarelos: ");
int amarelos = Convert.ToInt32(Console.ReadLine());
Console.Write("Cartões vermelhos: ");
int vermelhos = Convert.ToInt32(Console.ReadLine());

if (amarelos >= 2 || vermelhos >= 1)
{
    Console.WriteLine("EXPULSO: o jogador sai da quadra.");
}
else
{
    Console.WriteLine("O jogador continua em quadra.");
}
