// A conta do açaí depois do treino.
const double PrecoDoAcai = 8.40;
const double ValorParaDesconto = 20;
const double ParteAPagar = 0.9;   // 10 % de desconto

int coposDaNina = 3;
int coposDoLeo = 1;

Console.WriteLine($"Nina: R$ {TotalComDesconto(coposDaNina):F2}");
Console.WriteLine($"Leo: R$ {TotalComDesconto(coposDoLeo):F2}");

double TotalComDesconto(int copos)
{
    double total = copos * PrecoDoAcai;

    if (total >= ValorParaDesconto)
    {
        total = total * ParteAPagar;
    }

    return total;
}
