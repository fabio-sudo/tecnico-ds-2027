// Demonstração do docente (E2): a barra de energia completa
// Ponto de partida: a barra da Aula 6 (PERIGO ou OK). A terceira situação, FIM DE JOGO, é escrita ao vivo.

Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
