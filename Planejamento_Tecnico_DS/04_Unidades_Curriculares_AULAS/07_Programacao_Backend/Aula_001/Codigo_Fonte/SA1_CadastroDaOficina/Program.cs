// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)
// O programa antigo: um vetor para cada coluna da planilha.

string[] nomes = { "PRENSA-02", "PRENSA-05", "PRENSA-08" };
int[] limites = { 70, 80, 95 };   // em °C, copiados da planilha
string[] status = { "Operando", "Em manutenção", "Operando" };

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite   Status");

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{nomes[i],-10}{limites[i],6} °C   {status[i]}");
}
