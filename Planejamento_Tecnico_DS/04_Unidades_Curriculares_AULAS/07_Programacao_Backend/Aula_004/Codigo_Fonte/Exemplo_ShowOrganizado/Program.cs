using Exemplo_ShowOrganizado.Bandas;
using Exemplo_ShowOrganizado.Shows;

// Exemplo resolvido: cada classe na sua gaveta (modelo para o desafio)

Banda parafusos = new Banda("Os Parafusos", "rock");
Banda notaSete = new Banda("Nota Sete", "samba");

Show abertura = new Show("19h", notaSete);
Show principal = new Show("21h", parafusos);
Show despedida = new Show("23h", notaSete);

abertura.Comecar();
abertura.Encerrar();
principal.Comecar();

Console.WriteLine(abertura.Apresentar());
Console.WriteLine(principal.Apresentar());
Console.WriteLine(despedida.Apresentar());
