using AT04_JogosEscolares_solucao.Atletas;
using AT04_JogosEscolares_solucao.Delegacoes;

// AT04 - Os jogos escolares: do diagrama para o código

Corredor bia = new Corredor("Bia", 100);
Nadador teo = new Nadador("Téo", "costas");

bia.GanharMedalha();
bia.GanharMedalha();
teo.GanharMedalha();

Console.WriteLine($"{bia.Nome} corre {bia.Metros} m");
Console.WriteLine($"{teo.Nome} nada {teo.Estilo}");

Delegacao escola = new Delegacao("Escola Aurora");
escola.Inscrever(bia);
escola.Inscrever(teo);

Console.WriteLine(escola.Escola);

foreach (Atleta atleta in escola.Atletas)
{
    Console.WriteLine($"- {atleta.Nome}: {atleta.Medalhas} medalha(s)");
}

Console.WriteLine($"Medalhas: {escola.ContarMedalhas()}");
