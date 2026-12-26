using Clube_ComIf_solucao.Conferencias;
using Clube_ComIf_solucao.Espacos;

// Recuperação da SA2, Parte 1 - O clube do bairro (fictício)

Quadra quadra01 = new Quadra("QUADRA-01", 12);
Quadra quadra02 = new Quadra("QUADRA-02", 12);
Piscina piscina01 = new Piscina("PISCINA-01", 26);
Piscina piscina02 = new Piscina("PISCINA-02", 26);

quadra01.RegistrarPessoas(10);
quadra02.RegistrarPessoas(15);
piscina01.RegistrarTemperatura(27);
piscina02.RegistrarTemperatura(24);

Pista pista01 = new Pista("PISTA-01", 5);
pista01.RegistrarRampasSoltas(1);

List<Espaco> espacos = new List<Espaco>();
espacos.Add(quadra01);
espacos.Add(quadra02);
espacos.Add(piscina01);
espacos.Add(piscina02);
espacos.Add(pista01);

Placar placar01 = new Placar("PLACAR-01", 120);
placar01.RegistrarAcesas(118);

List<IConferivel> conferencia = new List<IConferivel>();   // cabe quem sabe se conferir

foreach (Espaco espaco in espacos)
{
    conferencia.Add(espaco);
}

conferencia.Add(placar01);

Console.WriteLine("CONFERÊNCIA DO DIA");

foreach (IConferivel item in conferencia)
{
    Console.WriteLine($"{item.Nome,-12}{item.Conferir()}");
}
