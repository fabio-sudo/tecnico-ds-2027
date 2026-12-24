// Painel de Alertas - Metalúrgica Horizonte (empresa fictícia)
// Mostra as leituras que pedem atenção da manutenção.

using System.Globalization;

const int TemperaturaDeAlerta = 70;   // em °C

string[] linhas = File.ReadAllLines("maiores_do_dia.csv");
int alertas = 0;   // contador

Console.WriteLine("PAINEL DE ALERTAS - Linha de estampagem");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');   // dia;maquina;temperatura
    string maquina = campos[1];
    double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);

    if (maquina == "P-03" || maquina == "P-07" || maquina == "P-09")
    {
        if (temperatura >= TemperaturaDeAlerta)
        {
            Console.WriteLine($"{campos[0]}: {maquina} com {temperatura:F1} °C");
            alertas = alertas + 1;
        }
    }
}

Console.WriteLine($"Alertas: {alertas}");
