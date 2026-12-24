// Monitor do Trio - Metalúrgica Horizonte (empresa fictícia)
// Versão curta do Monitor de Turno: lê o arquivo do coletor e mostra as leituras das prensas.

using System.Globalization;

const double TemperaturaDeAlerta = 70;   // em °C
const double LimiteDeObservacao = 66;   // 4 °C antes do alerta
const int LeiturasDoTurno = 12;   // 3 prensas, 4 horas

string[] linhas = File.ReadAllLines("leituras_turno.csv");   // a linha 0 é o cabeçalho

MostrarTitulo();
MostrarLeituras();
MostrarResumo();
MostrarMaior();
MostrarObservacoes();

// ---------- Métodos ----------

void MostrarTitulo()
{
    Console.WriteLine("==========================================");
    Console.WriteLine("  MONITOR DO TRIO - Linha de prensas");
    int recebidas = linhas.Length - 1;   // sem a linha do cabeçalho
    Console.WriteLine($"  Leituras recebidas: {recebidas} de {LeiturasDoTurno}");
    Console.WriteLine("==========================================");
}

void MostrarLeituras()
{
    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');   // maquina;hora;temperatura
        double temperatura = TemperaturaDaLinha(linhas[i]);
        string texto = $"{campos[0]}  hora {campos[1]}  {temperatura:F1} °C  {Classificar(temperatura)}";

        if (temperatura < TemperaturaDeAlerta)
        {
            double margem = TemperaturaDeAlerta - temperatura;
            texto = texto + $" (faltam {margem:F1} °C)";
        }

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

void MostrarMaior()
{
    double maior = 0;   // começa abaixo de qualquer leitura das prensas
    string prensa = "";

    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');
        double temperatura = TemperaturaDaLinha(linhas[i]);

        if (temperatura > maior)
        {
            maior = temperatura;
            prensa = campos[0];
        }
    }

    Console.WriteLine($"Maior do turno: {maior:F1} °C, na {prensa}");
}

string Classificar(double temperatura)
{
    if (temperatura >= TemperaturaDeAlerta)
    {
        return "ALERTA";
    }

    if (temperatura >= LimiteDeObservacao)
    {
        return "OBSERVAR";
    }

    return "OK";
}

double TemperaturaDaLinha(string linha)
{
    string[] campos = linha.Split(';');
    return Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);
}

void MostrarObservacoes()
{
    int observar = 0;   // contador

    for (int i = 1; i < linhas.Length; i++)
    {
        double temperatura = TemperaturaDaLinha(linhas[i]);

        if (temperatura >= LimiteDeObservacao && temperatura < TemperaturaDeAlerta)
        {
            observar = observar + 1;
        }
    }

    Console.WriteLine($"Leituras para observar: {observar}");
}
