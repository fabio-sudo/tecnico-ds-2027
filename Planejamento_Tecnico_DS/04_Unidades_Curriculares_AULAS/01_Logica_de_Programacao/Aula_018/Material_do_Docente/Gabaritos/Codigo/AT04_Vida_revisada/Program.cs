// Barra de vida: avisa quando o personagem está fraco.
const int VidaMaxima = 120;
const int PorcentagemDeAviso = 30;

int vida = 30;
int porcentagem = vida * 100 / VidaMaxima;
Console.WriteLine($"Vida: {porcentagem}%");

if (porcentagem < PorcentagemDeAviso)
{
    Console.WriteLine("Procure um kit médico!");
}
