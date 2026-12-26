using AT03_JogoSalvo.Saves;

// AT03 - O jogo que lembra

string caminho = "../../../saves.json";   // na pasta do projeto

List<JogoSalvo> saves = new List<JogoSalvo>();
saves.Add(new JogoSalvo("Bia", 3, false));
saves.Add(new JogoSalvo("Rafa", 10, true));
saves.Add(new JogoSalvo("Nina", 1, false));

Console.WriteLine("JOGOS SALVOS");

foreach (JogoSalvo save in saves)
{
    save.PassarDeFase();   // todo mundo jogou hoje
    Console.WriteLine($"{save.Jogador,-8}fase {save.Fase}, zerado: {save.Zerado}");
}
