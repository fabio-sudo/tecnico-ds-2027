using SA1_CadastroDaOficina.Equipes;
using SA1_CadastroDaOficina.Maquinas;
using SA1_CadastroDaOficina.Ordens;

// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)
// Aula 1: cada máquina é um objeto. Os limites vieram das placas.
// Aula 2: a máquina nasce preenchida e sabe fazer.
// Aula 3: a máquina se protege: ninguém grava um dado sem sentido.
// Aula 4: o status é uma lista fechada, e a oficina ganhou as ordens de serviço.
// Aula 6: versão entregue da SA1.
// Aula 7: SA2, em dupla. As listas crescem; a ordem tem serviços, e a equipe tem técnicos.

Maquina prensa02 = new Maquina("PRENSA-02", 80, 2015);
Maquina prensa05 = new Maquina("PRENSA-05", 95, 2019);
Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);
Maquina prensa12 = new Maquina("PRENSA-12", 75, 2023);
Maquina prensa11 = new Maquina("PRENSA-11", 85, 2021);   // a máquina do colega
prensa05.EnviarParaManutencao();

prensa02.RegistrarLeitura(76);
prensa05.RegistrarLeitura(31);
prensa08.RegistrarLeitura(90);

// as notícias do dia
prensa08.EnviarParaManutencao();
prensa05.VoltarAOperar();

// o turno da prova
prensa12.RegistrarLeitura(75);
prensa11.RegistrarLeitura(85);
prensa05.EnviarParaManutencao();

List<Maquina> maquinas = new List<Maquina>();
maquinas.Add(prensa02);
maquinas.Add(prensa05);
maquinas.Add(prensa08);
maquinas.Add(prensa12);
maquinas.Add(prensa11);

int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite    Ano   Leitura   Situação           Status");

foreach (Maquina maquina in maquinas)
{
    Console.WriteLine($"{maquina.Nome,-10}{maquina.LimiteDeTemperatura,6} °C{maquina.Ano,7}{maquina.UltimaLeitura,7} °C   {maquina.CalcularSituacao(),-16}   {maquina.DescreverStatus()}");

    if (maquina.Status == StatusDaMaquina.EmManutencao)
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

Tecnico carla = new Tecnico("Carla Dias", "ramal 31");
Tecnico davi = new Tecnico("Davi Reis", "ramal 32");

Equipe manha = new Equipe("Manutenção da manhã");
manha.Incluir(carla);
manha.Incluir(davi);

Equipe plantao = new Equipe("Plantão de sábado");
plantao.Incluir(carla);

List<Equipe> equipes = new List<Equipe>();
equipes.Add(manha);
equipes.Add(plantao);

OrdemDeServico ordem101 = new OrdemDeServico(101, prensa02);
ordem101.AdicionarServico("Trocar o sensor de temperatura", 40);
ordem101.AdicionarServico("Testar a leitura do sensor", 15);

OrdemDeServico ordem102 = new OrdemDeServico(102, prensa05);
ordem102.AdicionarServico("Trocar a correia do motor", 60);

OrdemDeServico ordem103 = new OrdemDeServico(103, prensa08);
ordem103.AdicionarServico("Lubrificar as guias", 20);

OrdemDeServico ordem104 = new OrdemDeServico(104, prensa12);
ordem104.AdicionarServico("Trocar a mangueira de óleo", 45);

ordem101.Iniciar(carla.Nome);
ordem101.Concluir();
ordem102.Iniciar(davi.Nome);
ordem104.Iniciar(davi.Nome);
ordem103.Iniciar(carla.Nome);

List<OrdemDeServico> ordens = new List<OrdemDeServico>();
ordens.Add(ordem101);
ordens.Add(ordem102);
ordens.Add(ordem103);
ordens.Add(ordem104);

Console.WriteLine();
Console.WriteLine("ORDENS DE SERVIÇO");
Console.WriteLine("Ordem  Máquina     Status         Técnico       Tempo");

foreach (OrdemDeServico ordem in ordens)
{
    Console.WriteLine($"{ordem.Numero,-7}{ordem.Maquina.Nome,-12}{ordem.DescreverStatus(),-15}{ordem.Tecnico,-14}{ordem.CalcularMinutos()} min");

    foreach (Servico servico in ordem.Servicos)
    {
        Console.WriteLine($"       - {servico.Descricao} ({servico.Minutos} min)");
    }
}

Console.WriteLine();
Console.WriteLine("EQUIPES");

foreach (Equipe equipe in equipes)
{
    Console.WriteLine($"{equipe.Nome}: {equipe.Tecnicos.Count} técnico(s)");

    foreach (Tecnico tecnico in equipe.Tecnicos)
    {
        Console.WriteLine($"- {tecnico.Nome}, {tecnico.Telefone}");
    }
}
