// AT04 - A batalha do castelo

Personagem lia = new Personagem();
lia.Nome = "Lia";
lia.Nivel = 5;
lia.Vida = 80;

Personagem theo = new Personagem();
theo.Nome = "Theo";
theo.Nivel = 12;
theo.Vida = 60;

Personagem kai = new Personagem();
kai.Nome = "Kai";
kai.Nivel = 9;

Personagem[] grupo = { lia, theo, kai };

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine($"{grupo[i].Nome}: nível {grupo[i].Nivel}, vida {grupo[i].Vida}");
}

class Personagem
{
    public string Nome = "";
    public int Nivel;
    public int Vida;
}
