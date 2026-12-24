// AT02 - As oito caixas, com nomes que dizem o que cada método faz

Console.WriteLine($"A: {CalcularDobro(4)} | {CalcularDobro(10)} | {CalcularDobro(0)} | {CalcularDobro(25)}");
Console.WriteLine($"B: {EscolherMaior(3, 8)} | {EscolherMaior(9, 2)} | {EscolherMaior(5, 5)} | {EscolherMaior(0, 7)}");
Console.WriteLine($"C: {CalcularPontos(1, 0)} | {CalcularPontos(0, 1)} | {CalcularPontos(5, 2)} | {CalcularPontos(4, 4)}");
Console.WriteLine($"D: {ContarAlertas(75, 60, 90)} | {ContarAlertas(10, 20, 30)} | {ContarAlertas(70, 69, 71)} | {ContarAlertas(100, 100, 100)}");
Console.WriteLine($"E: {CalcularPerimetro(1, 1)} | {CalcularPerimetro(28, 15)} | {CalcularPerimetro(10, 0)} | {CalcularPerimetro(0, 3)}");
Console.WriteLine($"F: {CalcularSaldo(5, 2)} | {CalcularSaldo(2, 5)} | {CalcularSaldo(4, 4)} | {CalcularSaldo(10, 1)}");
Console.WriteLine($"G: {CalcularNivel(300)} | {CalcularNivel(350)} | {CalcularNivel(99)} | {CalcularNivel(1000)}");
Console.WriteLine($"H: {MontarSaudacao("Bia")} | {MontarSaudacao("Leo")} | {MontarSaudacao("")} | {MontarSaudacao("mundo")}");

int CalcularDobro(int numero)
{
    return numero * 2;
}

int EscolherMaior(int primeiro, int segundo)
{
    int maior = primeiro;

    if (segundo > primeiro)
    {
        maior = segundo;
    }

    return maior;
}

int CalcularPontos(int vitorias, int empates)
{
    return vitorias * 3 + empates;
}

int ContarAlertas(int leitura1, int leitura2, int leitura3)
{
    int alertas = 0;

    if (leitura1 >= 70) { alertas = alertas + 1; }
    if (leitura2 >= 70) { alertas = alertas + 1; }
    if (leitura3 >= 70) { alertas = alertas + 1; }

    return alertas;
}

int CalcularPerimetro(int comprimento, int largura)
{
    return 2 * (comprimento + largura);
}

int CalcularSaldo(int golsFeitos, int golsSofridos)
{
    return golsFeitos - golsSofridos;
}

int CalcularNivel(int pontos)
{
    return pontos / 100;
}

string MontarSaudacao(string nome)
{
    return $"Olá, {nome}!";
}
