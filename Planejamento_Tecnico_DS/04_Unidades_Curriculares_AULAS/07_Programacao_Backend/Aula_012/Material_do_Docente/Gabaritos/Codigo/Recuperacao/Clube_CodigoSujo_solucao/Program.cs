using Clube_CodigoSujo_solucao.Inscricoes;

// Recuperação da SA2, Parte 4 - As inscrições do clube

List<Inscricao> inscricoes = new List<Inscricao>();
inscricoes.Add(new Inscricao("Rita", "futsal"));
inscricoes.Add(new Inscricao("Caio", "natação"));
inscricoes.Add(new Inscricao("Lina", "skate"));
inscricoes.Add(new Inscricao("Teo", "futsal"));
inscricoes.Add(new Inscricao("Nara", "natação"));
inscricoes.Add(new Inscricao("Davi", "skate"));

List<Modalidade> modalidades = new List<Modalidade>();
modalidades.Add(new Modalidade("futsal", 70));
modalidades.Add(new Modalidade("natação", 90));
modalidades.Add(new Modalidade("skate", 50));

Console.WriteLine("INSCRIÇÕES DO MÊS");
int total = 0;

foreach (Modalidade modalidade in modalidades)
{
    int inscritos = inscricoes.Count(inscricao => inscricao.Modalidade == modalidade.Nome);
    int valor = inscritos * modalidade.Mensalidade;
    total = total + valor;
    Console.WriteLine($"{modalidade.Nome}: {inscritos} inscrições, {valor} reais");
}

Console.WriteLine($"Total: {total} reais");
