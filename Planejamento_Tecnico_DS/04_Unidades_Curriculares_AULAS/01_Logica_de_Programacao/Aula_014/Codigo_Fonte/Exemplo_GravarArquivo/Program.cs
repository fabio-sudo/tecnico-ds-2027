// Exemplo resolvido: gravar as linhas de um vetor num arquivo de texto

string[] sumula = new string[4];
sumula[0] = "SÚMULA DO JOGO DE VÔLEI";
sumula[1] = "Time Azul: 2 sets";
sumula[2] = "Time Verde: 1 set";
sumula[3] = "Público: 120 pessoas";

File.WriteAllLines("sumula.txt", sumula);
Console.WriteLine("Súmula gravada em sumula.txt.");
