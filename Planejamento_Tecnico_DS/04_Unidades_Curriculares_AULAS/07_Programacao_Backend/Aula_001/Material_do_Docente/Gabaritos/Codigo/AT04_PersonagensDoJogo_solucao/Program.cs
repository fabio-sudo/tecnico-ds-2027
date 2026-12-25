// AT04 - Os personagens do jogo (prática guiada)
// Cada personagem é uma ficha.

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
kai.Vida = 100;

Personagem[] grupo = { lia, theo, kai };
int prontos = 0;   // contador

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine($"{grupo[i].Nome}: nível {grupo[i].Nivel}, vida {grupo[i].Vida}");

    if (grupo[i].Nivel >= 9)
    {
        prontos = prontos + 1;
    }
}

Console.WriteLine($"Prontos para a missão: {prontos}");

class Personagem
{
    public string Nome = "";
    public int Nivel;
    public int Vida;
}
