// AT03 - O narrador da partida (prática guiada)
// O narrador digita cada lance: 1 = gol do nosso time; 2 = gol do adversário; 0 = fim da partida.
// Do jeito que está, o programa narra um lance só e termina.

int lance = -1;   // ainda não houve nenhum lance

Console.Write("Lance (1 = nosso gol, 2 = gol deles, 0 = fim): ");
lance = Convert.ToInt32(Console.ReadLine());

if (lance == 1)
{
    Console.WriteLine("GOOOL do nosso time!");
}
else if (lance == 2)
{
    Console.WriteLine("Gol do adversário.");
}

Console.WriteLine("Fim da partida.");
