// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)
// Aula 1: cada máquina é um objeto. Os limites vieram das placas.

Maquina prensa02 = new Maquina();
prensa02.Nome = "PRENSA-02";
prensa02.LimiteDeTemperatura = 80;
prensa02.Status = "Operando";
prensa02.Ano = 2015;

Maquina prensa05 = new Maquina();
prensa05.Nome = "PRENSA-05";
prensa05.LimiteDeTemperatura = 95;
prensa05.Status = "Em manutenção";
prensa05.Ano = 2019;

Maquina prensa08 = new Maquina();
prensa08.Nome = "PRENSA-08";
prensa08.LimiteDeTemperatura = 70;
prensa08.Status = "Operando";
prensa08.Ano = 2012;

Maquina[] maquinas = { prensa02, prensa05, prensa08 };
int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite    Ano   Status");

for (int i = 0; i < maquinas.Length; i++)
{
    Console.WriteLine($"{maquinas[i].Nome,-10}{maquinas[i].LimiteDeTemperatura,6} °C{maquinas[i].Ano,7}   {maquinas[i].Status}");

    if (maquinas[i].Status == "Em manutenção")
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

class Maquina
{
    public string Nome = "";
    public int LimiteDeTemperatura;   // em °C
    public string Status = "";
    public int Ano;
}
