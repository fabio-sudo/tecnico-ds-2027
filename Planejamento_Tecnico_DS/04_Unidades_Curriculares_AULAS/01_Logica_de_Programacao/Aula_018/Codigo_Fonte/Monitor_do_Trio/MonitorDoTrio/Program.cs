// Monitor do Trio - Metalúrgica Horizonte (empresa fictícia)
// Versão curta do Monitor de Turno: lê o arquivo do coletor e mostra as leituras das prensas.

using System.Globalization;

const double TemperaturaDeAlerta = 70;   // em °C

string[] linhas = File.ReadAllLines("leituras_turno.csv");   // a linha 0 é o cabeçalho

MostrarTitulo();
MostrarLeituras();
MostrarResumo();

// ---------- Métodos ----------

void MostrarTitulo()
{
    Console.WriteLine("==========================================");
    Console.WriteLine("  MONITOR DO TRIO - Linha de prensas");
    Console.WriteLine("==========================================");
}

void MostrarLeituras()
{
    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');   // maquina;hora;temperatura
        double temperatura = TemperaturaDaLinha(linhas[i]);
        string texto = $"{campos[0]}  hora {campos[1]}  {temperatura:F1} °C  {Classificar(temperatura)}";
        Console.WriteLine(texto);
    }
}

void MostrarResumo()
{
    int alertas = 0;   // contador

    for (int i = 1; i < linhas.Length; i++)
    {
        if (TemperaturaDaLinha(linhas[i]) >= TemperaturaDeAlerta)
        {
            alertas = alertas + 1;
        }
    }

    Console.WriteLine($"Alertas no turno: {alertas}");
}

string Classificar(double temperatura)
{
    if (temperatura >= TemperaturaDeAlerta)
    {
        return "ALERTA";
    }

    return "normal";
}

double TemperaturaDaLinha(string linha)
{
    string[] campos = linha.Split(';');
    return Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);
}
