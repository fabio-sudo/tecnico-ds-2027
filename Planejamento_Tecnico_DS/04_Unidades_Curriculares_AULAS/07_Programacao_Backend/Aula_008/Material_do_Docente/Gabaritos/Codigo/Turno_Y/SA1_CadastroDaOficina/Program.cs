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
// Aula 8: prensa e torno são equipamentos. O que é comum mora em Equipamento.

Prensa prensa02 = new Prensa("PRENSA-02", 80, 2015);
Prensa prensa05 = new Prensa("PRENSA-05", 95, 2019);
Prensa prensa08 = new Prensa("PRENSA-08", 70, 2012);
Prensa prensa12 = new Prensa("PRENSA-12", 75, 2023);
Prensa prensa11 = new Prensa("PRENSA-11", 85, 2021);   // a máquina do colega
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

List<Prensa> prensas = new List<Prensa>();
prensas.Add(prensa02);
prensas.Add(prensa05);
prensas.Add(prensa08);
prensas.Add(prensa12);
prensas.Add(prensa11);

Torno torno01 = new Torno("TORNO-01", 2000, 2025);
Torno torno02 = new Torno("TORNO-02", 1500, 2026);
torno01.RegistrarRotacao(1800);
torno02.RegistrarRotacao(1650);

List<Torno> tornos = new List<Torno>();
tornos.Add(torno01);
tornos.Add(torno02);

List<Equipamento> equipamentos = new List<Equipamento>();   // cabe prensa e cabe torno

foreach (Prensa prensa in prensas)
{
    equipamentos.Add(prensa);
}

foreach (Torno torno in tornos)
{
    equipamentos.Add(torno);
}

int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Equipamento    Ano   Status");

foreach (Equipamento equipamento in equipamentos)
{
    Console.WriteLine($"{equipamento.Nome,-12}{equipamento.Ano,6}   {equipamento.DescreverStatus()}");

    if (equipamento.Status == StatusDaMaquina.EmManutencao)
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

Console.WriteLine();
Console.WriteLine("PRENSAS");
Console.WriteLine("Nome          Limite    Leitura   Situação");

foreach (Prensa prensa in prensas)
{
    Console.WriteLine($"{prensa.Nome,-10}{prensa.LimiteDeTemperatura,7} °C{prensa.UltimaLeitura,8} °C   {prensa.CalcularSituacao()}");
}

Console.WriteLine();
Console.WriteLine("TORNOS");
Console.WriteLine("Nome          Limite    Rotação   Situação");

foreach (Torno torno in tornos)
{
    Console.WriteLine($"{torno.Nome,-10}{torno.LimiteDeRotacao,6} rpm{torno.UltimaRotacao,7} rpm   {torno.CalcularSituacao()}");
}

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

OrdemDeServico ordem105 = new OrdemDeServico(105, torno02);
ordem105.AdicionarServico("Trocar a ferramenta de corte", 25);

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
ordens.Add(ordem105);

Console.WriteLine();
Console.WriteLine("ORDENS DE SERVIÇO");
Console.WriteLine("Ordem  Equipamento Status         Técnico       Tempo");

foreach (OrdemDeServico ordem in ordens)
{
    Console.WriteLine($"{ordem.Numero,-7}{ordem.Equipamento.Nome,-12}{ordem.DescreverStatus(),-15}{ordem.Tecnico,-14}{ordem.CalcularMinutos()} min");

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
