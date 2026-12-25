using AT01_AFilaDeIf.Personagens;

// AT01 - A fila de if

List<Personagem> grupo = new List<Personagem>();
grupo.Add(new Personagem("Bruna", "guerreiro"));
grupo.Add(new Personagem("Milo", "mago"));
grupo.Add(new Personagem("Nina", "arqueiro"));

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"{personagem.Nome} ataca: {personagem.Atacar()}");
    Console.WriteLine($"{personagem.Nome} se defende: {personagem.Defender()}");
}
