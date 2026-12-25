using AT06_EstanteDeJogos.Jogos;

// AT06 - A estante de jogos: duas classes quase iguais

JogoDigital corrida = new JogoDigital("Corrida na Chuva", 40);
JogoFisico castelo = new JogoFisico("Castelo de Papel");

corrida.Jogar(3);
corrida.Jogar(2);
castelo.Jogar(4);
castelo.Emprestar("Rafa");

Console.WriteLine($"{corrida.Titulo}: {corrida.HorasJogadas} h, ocupa {corrida.TamanhoEmGb} GB");
Console.WriteLine($"{castelo.Titulo}: {castelo.HorasJogadas} h, está com {castelo.EmprestadoPara}");
