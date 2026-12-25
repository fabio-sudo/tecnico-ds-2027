// AT04 - A batalha do castelo

Personagem lia = new Personagem("Lia", 5, 80);
Personagem theo = new Personagem("Theo", 12, 60);
Personagem kai = new Personagem("Kai", 9, 100);

lia.ReceberDano(30);
theo.ReceberDano(80);

Personagem[] grupo = { lia, theo, kai };

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine($"{grupo[i].Nome}: nível {grupo[i].Nivel}, vida {grupo[i].Vida}, {grupo[i].CalcularSituacao()}");
}

class Personagem
{
    public string Nome = "";
    public int Nivel;
    public int Vida;

    public Personagem(string nome, int nivel, int vida)
    {
        Nome = nome;
        Nivel = nivel;
        Vida = vida;
    }

    public void ReceberDano(int dano)
    {
        Vida = Vida - dano;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }

    public string CalcularSituacao()
    {
        if (Vida > 0)
        {
            return "em combate";
        }
        else
        {
            return "fora de combate";
        }
    }
}
