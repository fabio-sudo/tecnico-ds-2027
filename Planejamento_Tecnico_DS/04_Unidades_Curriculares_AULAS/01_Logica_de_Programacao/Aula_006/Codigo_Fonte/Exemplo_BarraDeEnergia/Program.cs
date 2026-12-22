// Exemplo resolvido: a barra de energia no jogo
// if simples: o programa só faz algo quando a condição é verdadeira.
// if/else (composto): o programa escolhe um entre dois caminhos.

Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

// 1) if simples: o aviso só aparece quando a energia está baixa
if (energia <= 25)
{
    Console.WriteLine("Aviso: procure um item de cura!");
}

// 2) if/else: a barra fica vermelha OU verde, nunca as duas
if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}

Console.WriteLine("Fim da verificação.");
