// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)
// Aula 1: cada máquina é um objeto. Os limites vieram das placas.
// Aula 2: a máquina nasce preenchida e sabe fazer.
// Aula 3: a máquina se protege: ninguém grava um dado sem sentido.

Maquina prensa02 = new Maquina("PRENSA-02", 80, 2015);
Maquina prensa05 = new Maquina("PRENSA-05", 95, 2019);
Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);
prensa05.EnviarParaManutencao();

prensa02.RegistrarLeitura(76);
prensa05.RegistrarLeitura(31);
prensa08.RegistrarLeitura(90);

// as notícias do dia
prensa08.EnviarParaManutencao();
prensa05.VoltarAOperar();

Maquina[] maquinas = { prensa02, prensa05, prensa08 };
int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite    Ano   Leitura   Situação           Status");

for (int i = 0; i < maquinas.Length; i++)
{
    Console.WriteLine($"{maquinas[i].Nome,-10}{maquinas[i].LimiteDeTemperatura,6} °C{maquinas[i].Ano,7}{maquinas[i].UltimaLeitura,7} °C   {maquinas[i].CalcularSituacao(),-16}   {maquinas[i].Status}");

    if (maquinas[i].Status == "Em manutenção")
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

class Maquina
{
    const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir

    public string Nome { get; private set; }
    public int LimiteDeTemperatura { get; private set; }   // em °C
    public string Status { get; private set; }
    public int Ano { get; private set; }
    public int UltimaLeitura { get; private set; }         // em °C

    public Maquina(string nome, int limite, int ano)
    {
        if (limite < 1 || limite > TemperaturaMaxima)
        {
            throw new ArgumentException($"Limite inválido na {nome}: {limite} °C. Use de 1 a {TemperaturaMaxima}.");
        }

        Nome = nome;
        LimiteDeTemperatura = limite;
        Ano = ano;
        Status = "Operando";
    }

    public void RegistrarLeitura(int temperatura)
    {
        if (temperatura < 0 || temperatura > TemperaturaMaxima)
        {
            throw new ArgumentException($"Leitura inválida na {Nome}: {temperatura} °C. Use de 0 a {TemperaturaMaxima}.");
        }

        UltimaLeitura = temperatura;
    }

    public string CalcularSituacao()
    {
        if (UltimaLeitura > LimiteDeTemperatura)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "Dentro do limite";
        }
    }

    public void EnviarParaManutencao()
    {
        Status = "Em manutenção";
    }

    public void VoltarAOperar()
    {
        Status = "Operando";
    }
}
