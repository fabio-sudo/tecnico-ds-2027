// SA3 - Monitor de Turno (Metalúrgica Horizonte, empresa fictícia)
// Etapa 3: lê o arquivo do coletor, avisa a linha com defeito e grava o relatório do turno.

using System.Globalization;

const int TemperaturaDeAlerta = 70;   // em °C

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Monitor de Turno - Linha de prensas");
Console.WriteLine("==============================================");

int opcao = -1;        // ainda não escolheu nenhuma opção
int quantidade = 0;    // quantas leituras há no turno
double[] temperaturas = new double[0];   // as leituras do turno: ainda não há nenhuma

// A tabela do turno: linha = prensa (3); coluna = hora (4)
string[] prensas = { "P-03", "P-07", "P-09" };
int maquinas = 3;
int horas = 4;
string arquivo = "leituras_turno.csv";   // gravado pelo coletor
string arquivoDoRelatorio = "relatorio_turno.txt";   // gravado por este programa

while (opcao != 0)
{
    Console.WriteLine();
    Console.WriteLine("1 - Registrar leituras");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("3 - Ver leituras do turno");
    Console.WriteLine("4 - Ver tabela das prensas");
    Console.WriteLine("0 - Sair");
    Console.Write("Opção: ");

    if (!int.TryParse(Console.ReadLine(), out opcao))
    {
        opcao = -1;   // letra não é opção
    }

    if (opcao == 1)
    {
        quantidade = 0;   // registro novo: ainda não foi digitada

        while (quantidade < 1 || quantidade > 8)
        {
            Console.Write("Quantas leituras, de 1 a 8? ");
            quantidade = Convert.ToInt32(Console.ReadLine());
        }

        temperaturas = new double[quantidade];

        for (int i = 0; i < temperaturas.Length; i++)
        {
            double temperatura = -1;   // leitura nova: ainda não foi feita

            while (temperatura < 0 || temperatura > 150)
            {
                Console.Write($"Temperatura {i + 1}, de 0 a 150 °C: ");
                temperatura = Convert.ToDouble(Console.ReadLine());
            }

            temperaturas[i] = temperatura;
        }

        Console.WriteLine("Leituras registradas.");
    }
    else if (opcao == 2)
    {
        if (quantidade <= 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            double soma = 0;          // acumulador
            double maxima = 0;        // o menor valor do sensor: qualquer leitura ganha
            double minima = 150;      // o maior valor do sensor: qualquer leitura ganha
            int leituraDaMaxima = 1;  // até aparecer outra, a maior é a primeira
            int alertas = 0;          // contador

            for (int i = 0; i < temperaturas.Length; i++)
            {
                soma = soma + temperaturas[i];

                if (temperaturas[i] > maxima)
                {
                    maxima = temperaturas[i];
                    leituraDaMaxima = i + 1;
                }

                if (temperaturas[i] < minima)
                {
                    minima = temperaturas[i];
                }

                if (temperaturas[i] >= TemperaturaDeAlerta)
                {
                    alertas = alertas + 1;
                }
            }

            double media = soma / quantidade;

            Console.WriteLine("RESUMO DO TURNO - Prensa P-07");
            Console.WriteLine($"Leituras: {quantidade}");
            Console.WriteLine($"Média: {media:F1} °C");
            Console.WriteLine($"Máxima: {maxima:F1} °C, na leitura {leituraDaMaxima}");
            Console.WriteLine($"Mínima: {minima:F1} °C");
            Console.WriteLine($"Alertas: {alertas}");
        }
    }
    else if (opcao == 3)
    {
        if (quantidade == 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            Console.WriteLine("LEITURAS DO TURNO - Prensa P-07");

            for (int i = 0; i < temperaturas.Length; i++)
            {
                if (temperaturas[i] >= TemperaturaDeAlerta)
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C - ALERTA");
                }
                else
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C");
                }
            }
        }
    }
    else if (opcao == 4)
    {
        if (File.Exists(arquivo))
        {
            double[,] tabela = new double[maquinas, horas];   // vazia: os valores vêm do arquivo
            int ignoradas = 0;   // contador: linhas com defeito
            string[] linhas = File.ReadAllLines(arquivo);
            Console.WriteLine($"Arquivo {arquivo}: {linhas.Length - 1} leituras.");

            for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
            {
                string[] campos = linhas[i].Split(';');

                if (LinhaValida(campos))
                {
                    int hora = Convert.ToInt32(campos[1]);
                    double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);

                    for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?
                    {
                        if (prensas[maquina] == campos[0])
                        {
                            tabela[maquina, hora - 1] = temperatura;
                        }
                    }
                }
                else
                {
                    Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
                    ignoradas = ignoradas + 1;
                }
            }

            string[] relatorio = new string[maquinas + 4];   // título, cabeçalho, prensas, alertas e ignoradas
            relatorio[0] = "TABELA DO TURNO - temperatura em °C";
            relatorio[1] = "         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas";

            for (int maquina = 0; maquina < maquinas; maquina++)
            {
                string linha = $"{prensas[maquina]}   ";   // acumulador de texto

                for (int hora = 0; hora < horas; hora++)
                {
                    linha = linha + $"{tabela[maquina, hora],8:F1}";
                }

                double media = CalcularMedia(tabela, maquina);
                int alertas = ContarAlertas(tabela, maquina);
                relatorio[maquina + 2] = linha + $"{media,8:F1}{alertas,9}";
            }

            int totalDeAlertas = 0;
            string linhaDosAlertas = "Alertas";   // acumulador de texto

            for (int hora = 0; hora < horas; hora++)
            {
                int alertasDaHora = 0;   // contador: começa de novo a cada hora

                for (int maquina = 0; maquina < maquinas; maquina++)
                {
                    if (tabela[maquina, hora] >= TemperaturaDeAlerta)
                    {
                        alertasDaHora = alertasDaHora + 1;
                    }
                }

                linhaDosAlertas = linhaDosAlertas + $"{alertasDaHora,8}";
                totalDeAlertas = totalDeAlertas + alertasDaHora;
            }

            relatorio[maquinas + 2] = linhaDosAlertas + $"   Total: {totalDeAlertas}";
            relatorio[maquinas + 3] = $"Linhas ignoradas: {ignoradas}. O 0,0 quer dizer sem leitura.";

            MostrarLinhas(relatorio);
            File.WriteAllLines(arquivoDoRelatorio, relatorio);
            Console.WriteLine($"Relatório gravado em {arquivoDoRelatorio}.");
        }
        else
        {
            Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira se o coletor gravou o arquivo.");
        }
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Turno encerrado. Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida. Escolha 1, 2, 3, 4 ou 0.");
    }
}

// ---------- Métodos ----------

double CalcularMedia(double[,] tabela, int maquina)
{
    double soma = 0;   // acumulador
    int validas = 0;   // contador: só as leituras que chegaram

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[maquina, hora] > 0)   // 0 quer dizer sem leitura
        {
            soma = soma + tabela[maquina, hora];
            validas = validas + 1;
        }
    }

    return soma / validas;
}

int ContarAlertas(double[,] tabela, int maquina)
{
    int alertas = 0;   // contador

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[maquina, hora] >= TemperaturaDeAlerta)
        {
            alertas = alertas + 1;
        }
    }

    return alertas;
}

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}

bool LinhaValida(string[] campos)
{
    bool valida = false;

    if (campos.Length == 4)
    {
        bool horaEhNumero = int.TryParse(campos[1], out int hora);
        bool temperaturaEhNumero = double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura);
        valida = horaEhNumero && temperaturaEhNumero && hora >= 1 && hora <= horas;
    }

    return valida;
}
