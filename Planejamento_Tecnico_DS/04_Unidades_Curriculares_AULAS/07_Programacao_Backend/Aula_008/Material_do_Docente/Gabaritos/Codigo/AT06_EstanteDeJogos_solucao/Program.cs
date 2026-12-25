using AT06_EstanteDeJogos_solucao.Jogos;

// AT06 - A estante de jogos: duas classes quase iguais

JogoDigital corrida = new JogoDigital("Corrida na Chuva", 40);
JogoFisico castelo = new JogoFisico("Castelo de Papel");

corrida.Jogar(3);
corrida.Jogar(2);
castelo.Jogar(4);
castelo.Emprestar("Rafa");

Console.WriteLine($"{corrida.Titulo}: {corrida.HorasJogadas} h, ocupa {corrida.TamanhoEmGb} GB");
Console.WriteLine($"{castelo.Titulo}: {castelo.HorasJogadas} h, está com {castelo.EmprestadoPara}");

List<Jogo> estante = new List<Jogo>();
estante.Add(corrida);
estante.Add(castelo);

int horas = 0;

foreach (Jogo jogo in estante)
{
    horas = horas + jogo.HorasJogadas;
}

Console.WriteLine($"Horas na estante: {horas}");
