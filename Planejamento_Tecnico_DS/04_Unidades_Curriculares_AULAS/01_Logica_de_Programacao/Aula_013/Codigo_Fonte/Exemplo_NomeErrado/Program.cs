// Exemplo: o nome do arquivo escrito errado
// Este programa para no meio, de propósito: o arquivo se chama elenco.csv, e não elenco.cvs.

string[] linhas = File.ReadAllLines("elenco.cvs");

Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");
