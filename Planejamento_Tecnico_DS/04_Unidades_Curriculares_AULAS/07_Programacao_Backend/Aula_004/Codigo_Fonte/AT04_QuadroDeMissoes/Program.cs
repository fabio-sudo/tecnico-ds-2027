// AT04 - O quadro de missões

Personagem lia = new Personagem("Lia", 5);
Personagem theo = new Personagem("Theo", 12);
Personagem kai = new Personagem("Kai", 9);

Missao gato = new Missao("Resgatar o gato", lia);
Missao portao = new Missao("Abrir o portão", theo);
Missao mapa = new Missao("Achar o mapa", kai);

gato.Iniciar();
gato.Concluir();
portao.Concluir();
mapa.Iniciar();

Missao[] quadro = { gato, portao, mapa };

for (int i = 0; i < quadro.Length; i++)
{
    Console.WriteLine($"{quadro[i].Nome,-18}{quadro[i].Heroi.Nome,-7}{quadro[i].DescreverStatus()}");
}

enum StatusDaMissao
{
    Disponivel,
    EmAndamento,
    Concluida
}

class Personagem
{
    public string Nome { get; private set; }
    public int Nivel { get; private set; }

    public Personagem(string nome, int nivel)
    {
        Nome = nome;
        Nivel = nivel;
    }
}

class Missao
{
    public string Nome { get; private set; }
    public Personagem Heroi { get; private set; }
    public StatusDaMissao Status { get; private set; }

    public Missao(string nome, Personagem heroi)
    {
        Nome = nome;
        Heroi = heroi;
        Status = StatusDaMissao.Disponivel;
    }

    public void Iniciar()
    {
        if (Status != StatusDaMissao.Disponivel)
        {
            throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para iniciar uma missão Disponível.");
        }

        Status = StatusDaMissao.EmAndamento;
    }

    public void Concluir()
    {
        Status = StatusDaMissao.Concluida;
    }

    public string DescreverStatus()
    {
        if (Status == StatusDaMissao.Disponivel)
        {
            return "Disponível";
        }
        else if (Status == StatusDaMissao.EmAndamento)
        {
            return "Em andamento";
        }
        else
        {
            return "Concluída";
        }
    }
}
