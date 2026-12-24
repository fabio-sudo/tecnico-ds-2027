// Campeonato da escola: quatro fases, uma para cada situação de aprendizagem. Times e jogos fictícios.

const int PontosDaVitoria = 3;
const int PontosDoEmpate = 1;
const int JogosPorTime = 3;

string[] times = { "Corujas", "Falcões", "Lobos", "Tubarões" };
string[] linhas = File.ReadAllLines("jogos.csv");   // a linha 0 é o cabeçalho

Console.WriteLine("CAMPEONATO DA ESCOLA");
ConferirFases();
MostrarTabela();
MostrarLider();

// ---------- As suas fases ----------

// FASE 1 (SA1, contas): pontos feitos ÷ pontos possíveis × 100. Cada jogo vale PontosDaVitoria.
// Exemplo: 4 pontos em 3 jogos. Possíveis: 9. Aproveitamento: 44,4.
double Aproveitamento(int pontos, int jogos)
{
    int possiveis = jogos * PontosDaVitoria;
    return pontos * 100.0 / possiveis;
}

// FASE 2 (SA2, decisão): quantos pontos o time ganha num jogo? Vitória, empate ou derrota.
int PontosDoJogo(int golsFeitos, int golsSofridos)
{
    if (golsFeitos > golsSofridos)
    {
        return PontosDaVitoria;
    }

    if (golsFeitos == golsSofridos)
    {
        return PontosDoEmpate;
    }

    return 0;
}

// FASE 3 (SA3, laço e arquivo): some os pontos do time em todos os jogos.
// campos[0] e campos[1]: o mandante e os gols dele. campos[2] e campos[3]: o visitante e os gols dele.
int PontosDoTime(string time)
{
    int pontos = 0;   // acumulador

    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');
        int golsMandante = Convert.ToInt32(campos[1]);
        int golsVisitante = Convert.ToInt32(campos[3]);

        if (campos[0] == time)
        {
            pontos = pontos + PontosDoJogo(golsMandante, golsVisitante);
        }

        if (campos[2] == time)
        {
            pontos = pontos + PontosDoJogo(golsVisitante, golsMandante);
        }
    }

    return pontos;
}

// FASE 4 (SA4, branch): quem está na frente?
void MostrarLider()
{
    string lider = times[0];
    int maior = PontosDoTime(times[0]);

    for (int i = 1; i < times.Length; i++)
    {
        int pontos = PontosDoTime(times[i]);

        if (pontos > maior)
        {
            maior = pontos;
            lider = times[i];
        }
    }

    Console.WriteLine($"Líder: {lider}, com {maior} pontos");
}

// ---------- Daqui para baixo já vem pronto ----------

void ConferirFases()
{
    double teste = Aproveitamento(4, 3);
    MostrarFase("1 - aproveitamento", Aproveitamento(9, 3) == 100 && teste > 44.4 && teste < 44.5);
    MostrarFase("2 - pontos de um jogo", PontosDoJogo(2, 1) == 3 && PontosDoJogo(0, 0) == 1 && PontosDoJogo(1, 4) == 0);
    MostrarFase("3 - pontos do time", PontosDoTime("Falcões") == 7 && PontosDoTime("Corujas") == 1);
}

void MostrarFase(string nome, bool certa)
{
    string resultado = "ainda não";

    if (certa)
    {
        resultado = "confere";
    }

    Console.WriteLine($"Fase {nome}: {resultado}");
}

void MostrarTabela()
{
    Console.WriteLine("Time        Pontos  Aproveitamento");

    for (int i = 0; i < times.Length; i++)
    {
        int pontos = PontosDoTime(times[i]);
        double aproveitamento = Aproveitamento(pontos, JogosPorTime);
        Console.WriteLine($"{times[i],-10}  {pontos,6}  {aproveitamento,12:F1} %");
    }
}
