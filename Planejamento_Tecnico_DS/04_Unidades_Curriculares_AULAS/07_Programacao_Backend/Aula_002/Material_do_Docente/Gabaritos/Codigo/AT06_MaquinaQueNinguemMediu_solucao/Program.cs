// AT06 - A máquina que ninguém mediu (complementar)

Maquina prensa02 = new Maquina("PRENSA-02", 80);
Maquina prensa11 = new Maquina("PRENSA-11", 85);   // chegou hoje

prensa02.RegistrarLeitura(76);

Console.WriteLine($"{prensa02.Nome}: {prensa02.UltimaLeitura} °C, {prensa02.CalcularSituacao()}");
Console.WriteLine($"{prensa11.Nome}: {prensa11.UltimaLeitura} °C, {prensa11.CalcularSituacao()}");

class Maquina
{
    public string Nome = "";
    public int LimiteDeTemperatura;   // em °C
    public int UltimaLeitura;         // em °C
    public int QuantidadeDeLeituras;

    public Maquina(string nome, int limite)
    {
        Nome = nome;
        LimiteDeTemperatura = limite;
    }

    public void RegistrarLeitura(int temperatura)
    {
        UltimaLeitura = temperatura;
        QuantidadeDeLeituras = QuantidadeDeLeituras + 1;
    }

    public string CalcularSituacao()
    {
        if (QuantidadeDeLeituras == 0)
        {
            return "Sem leitura";
        }
        else if (UltimaLeitura > LimiteDeTemperatura)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "Dentro do limite";
        }
    }
}
