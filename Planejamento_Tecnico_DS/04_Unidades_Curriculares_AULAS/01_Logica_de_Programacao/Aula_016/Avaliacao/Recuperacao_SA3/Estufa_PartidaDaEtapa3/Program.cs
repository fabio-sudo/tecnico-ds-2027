// Recuperação da SA3 - Monitor da Estufa (Metalúrgica Horizonte, empresa fictícia)
// Etapa 2: a tabela das zonas, com médias e leituras frias

const int TemperaturaMinima = 60;   // abaixo disso, a tinta não seca: é alerta de estufa fria

string[] zonas = { "Z1", "Z2" };
int quantasZonas = 2;
int horas = 5;
double[,] tabela = { { 58.0, 60.0, 64.5, 66.0, 65.0 }, { 55.5, 59.5, 62.0, 63.0, 61.0 } };

string[] relatorio = new string[quantasZonas + 3];   // título, cabeçalho, zonas e frias
relatorio[0] = "TABELA DA ESTUFA - temperatura em °C";
relatorio[1] = "         Hora 1  Hora 2  Hora 3  Hora 4  Hora 5   Média  Frias";

for (int zona = 0; zona < quantasZonas; zona++)
{
    string linha = $"{zonas[zona]}     ";   // acumulador de texto

    for (int hora = 0; hora < horas; hora++)
    {
        linha = linha + $"{tabela[zona, hora],8:F1}";
    }

    double media = CalcularMedia(tabela, zona);
    int frias = ContarFrias(tabela, zona);
    relatorio[zona + 2] = linha + $"{media,8:F1}{frias,7}";
}

int totalDeFrias = 0;
string linhaDasFrias = "Frias  ";   // acumulador de texto

for (int hora = 0; hora < horas; hora++)
{
    int friasDaHora = 0;   // contador: começa de novo a cada hora

    for (int zona = 0; zona < quantasZonas; zona++)
    {
        if (tabela[zona, hora] > 0 && tabela[zona, hora] < TemperaturaMinima)
        {
            friasDaHora = friasDaHora + 1;
        }
    }

    linhaDasFrias = linhaDasFrias + $"{friasDaHora,8}";
    totalDeFrias = totalDeFrias + friasDaHora;
}

relatorio[quantasZonas + 2] = linhaDasFrias + $"   Total: {totalDeFrias}";

MostrarLinhas(relatorio);

// ---------- Métodos ----------

double CalcularMedia(double[,] tabela, int zona)
{
    double soma = 0;   // acumulador
    int validas = 0;   // contador: só as leituras que chegaram

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[zona, hora] > 0)   // 0 quer dizer sem leitura
        {
            soma = soma + tabela[zona, hora];
            validas = validas + 1;
        }
    }

    return soma / validas;
}

int ContarFrias(double[,] tabela, int zona)
{
    int frias = 0;   // contador

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[zona, hora] > 0 && tabela[zona, hora] < TemperaturaMinima)
        {
            frias = frias + 1;
        }
    }

    return frias;
}

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
