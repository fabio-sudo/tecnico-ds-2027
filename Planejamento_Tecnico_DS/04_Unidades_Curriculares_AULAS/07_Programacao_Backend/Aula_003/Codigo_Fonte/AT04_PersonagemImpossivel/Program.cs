// AT04 - O personagem impossível

Personagem lia = new Personagem("Lia", 5, 80);
Personagem theo = new Personagem("Theo", 12, 60);
Personagem kai = new Personagem("Kai", 999, 100);

lia.ReceberDano(-50);
theo.ReceberDano(80);

Personagem[] grupo = { lia, theo, kai };

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine(grupo[i].Apresentar());
}

class Personagem
{
    public string Nome { get; private set; }
    public int Nivel { get; private set; }
    public int Vida { get; private set; }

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

    public string Apresentar()
    {
        return $"{Nome}: nível {Nivel}, vida {Vida}";
    }
}
