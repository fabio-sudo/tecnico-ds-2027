// Exemplo resolvido: um método que só aceita um nível de 1 a 10

const int NivelMaximo = 10;

int nivel = LerNivel("Nível do jogo, de 1 a 10: ");
Console.WriteLine($"Começando no nível {nivel}.");

int LerNivel(string pergunta)
{
    int nivelLido = 0;   // ainda não foi digitado: 0 não vale

    while (nivelLido < 1 || nivelLido > NivelMaximo)
    {
        Console.Write(pergunta);

        if (!int.TryParse(Console.ReadLine(), out nivelLido))
        {
            nivelLido = 0;   // letra não é nível: pergunta de novo
        }
    }

    return nivelLido;
}
