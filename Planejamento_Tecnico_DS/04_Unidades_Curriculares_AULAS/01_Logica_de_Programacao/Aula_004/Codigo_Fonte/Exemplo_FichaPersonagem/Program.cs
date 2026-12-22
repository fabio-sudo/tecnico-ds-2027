// Exemplo resolvido: a ficha do personagem no jogo
// Uma variável guarda um valor com um nome. O tipo diz que valor ela pode guardar.
const int VidasIniciais = 3;      // constante: não muda durante o programa

string personagem = "Raio";       // string: texto
int vidas = VidasIniciais;        // int: número inteiro
int moedas = 0;
double tempo = 0.0;               // double: número com casas decimais

Console.WriteLine($"Personagem: {personagem}");
Console.WriteLine($"Começo da fase: {vidas} vidas e {moedas} moedas");

// A atribuição (=) guarda um novo valor na variável
moedas = moedas + 10;             // pegou 10 moedas
vidas = vidas - 1;                // bateu no obstáculo
tempo = 42.5;                     // segundos desde o começo da fase

Console.WriteLine($"Depois do obstáculo: {vidas} vidas e {moedas} moedas");
Console.WriteLine($"Tempo: {tempo} segundos");
