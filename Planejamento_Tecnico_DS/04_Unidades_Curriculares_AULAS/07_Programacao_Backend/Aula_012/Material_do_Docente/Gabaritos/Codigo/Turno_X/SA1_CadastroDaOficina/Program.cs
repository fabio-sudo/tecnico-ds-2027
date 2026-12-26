using System.Text.Json;
using SA1_CadastroDaOficina.Arquivos;
using SA1_CadastroDaOficina.Equipes;
using SA1_CadastroDaOficina.Inspecoes;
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
// Aula 9: o mesmo pedido, "faça a sua inspeção", e cada um responde do seu jeito.
// Aula 10: a lista responde às perguntas do supervisor.
// Aula 11: as ordens ficam guardadas no arquivo ordens.json.
// Aula 12: versão entregue da SA2.

Prensa prensa02 = new Prensa("PRENSA-02", 80, 2015);
Prensa prensa05 = new Prensa("PRENSA-05", 95, 2019);
Prensa prensa08 = new Prensa("PRENSA-08", 70, 2012);
Prensa prensa11 = new Prensa("PRENSA-11", 85, 2021);
Prensa prensa12 = new Prensa("PRENSA-12", 75, 2023);   // a máquina do colega
prensa05.EnviarParaManutencao();

prensa02.RegistrarLeitura(76);
prensa05.RegistrarLeitura(31);
prensa08.RegistrarLeitura(90);

// as notícias do dia
prensa08.EnviarParaManutencao();
prensa05.VoltarAOperar();

// o turno da prova
prensa11.RegistrarLeitura(85);
prensa12.RegistrarLeitura(75);
prensa02.EnviarParaManutencao();

List<Equipamento> equipamentos = new List<Equipamento>();   // cabe prensa e cabe torno
equipamentos.Add(prensa02);
equipamentos.Add(prensa05);
equipamentos.Add(prensa08);
equipamentos.Add(prensa11);
equipamentos.Add(prensa12);

Torno torno01 = new Torno("TORNO-01", 2000, 2025);
Torno torno02 = new Torno("TORNO-02", 1500, 2026);
torno01.RegistrarRotacao(1800);
torno02.RegistrarRotacao(1650);

// a segunda medida do dia
prensa02.RegistrarVibracao(4);
prensa05.RegistrarVibracao(2);
prensa08.RegistrarVibracao(6);
prensa11.RegistrarVibracao(9);
prensa12.RegistrarVibracao(3);
torno01.RegistrarDesgaste(35);
torno02.RegistrarDesgaste(60);

equipamentos.Add(torno01);
equipamentos.Add(torno02);

// o equipamento surpresa
PonteRolante ponte01 = new PonteRolante("PONTE-01", 5000, 2018);
PonteRolante ponte02 = new PonteRolante("PONTE-02", 3200, 2022);
ponte01.RegistrarCarga(5000);
ponte02.RegistrarCarga(3500);
equipamentos.Add(ponte01);
equipamentos.Add(ponte02);

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Equipamento    Ano   Status");

foreach (Equipamento equipamento in equipamentos)
{
    Console.WriteLine($"{equipamento.Nome,-12}{equipamento.Ano,6}   {equipamento.DescreverStatus()}");
}

int emManutencao = equipamentos.Count(equipamento => equipamento.Status == StatusDaMaquina.EmManutencao);

Console.WriteLine($"Em manutenção: {emManutencao}");

QuadroDeFerramentas quadro01 = new QuadroDeFerramentas("QUADRO-01", 24);
quadro01.RegistrarContagem(22);

List<IInspecionavel> inspecoes = new List<IInspecionavel>();   // cabe quem sabe se inspecionar

foreach (Equipamento equipamento in equipamentos)
{
    inspecoes.Add(equipamento);
}

inspecoes.Add(quadro01);

Console.WriteLine();
Console.WriteLine("INSPEÇÃO DO DIA");

foreach (IInspecionavel item in inspecoes)
{
    Console.WriteLine($"{item.Nome,-12}{item.Inspecionar()}");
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

ArquivoDeOrdens arquivo = new ArquivoDeOrdens("../../../ordens.json");

List<OrdemDeServico> ordens = new List<OrdemDeServico>();

try
{
    ordens = arquivo.Carregar(equipamentos);
}
catch (JsonException erro)
{
    Console.WriteLine($"O ordens.json parou na linha {erro.LineNumber + 1}. Ficou uma cópia em ordens_com_erro.json.");
    arquivo.GuardarCopia();
}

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

Console.WriteLine();
Console.WriteLine("1. O QUE AINDA NÃO FOI CONCLUÍDO?");

List<OrdemDeServico> pendentes = ordens.Where(ordem => ordem.Status != StatusDaOrdem.Concluida).ToList();

foreach (OrdemDeServico ordem in pendentes)
{
    Console.WriteLine($"{ordem.Numero}  {ordem.Equipamento.Nome,-12}{ordem.DescreverStatus()}");
}

Console.WriteLine();
Console.WriteLine("2. QUAL É A MAIS DEMORADA?");

List<OrdemDeServico> fila = pendentes.OrderByDescending(ordem => ordem.CalcularMinutos()).ToList();

foreach (OrdemDeServico ordem in fila)
{
    Console.WriteLine($"{ordem.Numero}  {ordem.Equipamento.Nome,-12}{ordem.CalcularMinutos()} min");
}

int minutosQueFaltam = pendentes.Sum(ordem => ordem.CalcularMinutos());
int semTecnico = pendentes.Count(ordem => ordem.Tecnico == "");

Console.WriteLine();
Console.WriteLine("3. QUANTO TRABALHO FALTA?");
Console.WriteLine($"{minutosQueFaltam} min. Sem técnico: {semTecnico} ordens");

Console.WriteLine();
Console.WriteLine("4. QUANTO CADA TÉCNICO PEGOU?");

foreach (var monte in ordens.Where(ordem => ordem.Tecnico != "").GroupBy(ordem => ordem.Tecnico))
{
    Console.WriteLine($"{monte.Key,-14}{monte.Count()} ordens, {monte.Sum(ordem => ordem.CalcularMinutos())} min");
}

var mural = ordens
    .Where(ordem => ordem.Tecnico == "")
    .Select(ordem => new { ordem.Numero, Maquina = ordem.Equipamento.Nome, Minutos = ordem.CalcularMinutos() })
    .ToList();

Console.WriteLine();
Console.WriteLine("5. O MURAL DA OFICINA");

foreach (var linha in mural)
{
    Console.WriteLine($"{linha.Numero}  {linha.Maquina,-12}{linha.Minutos} min");
}

Console.WriteLine();
Console.Write("Antes de fechar: que ordem foi concluída? (0 para nenhuma) ");
int numero = Convert.ToInt32(Console.ReadLine());

if (numero > 0)
{
    try
    {
        ordens.First(ordem => ordem.Numero == numero).Concluir();
    }
    catch (InvalidOperationException recusa)
    {
        Console.WriteLine(recusa.Message);
    }
}

arquivo.Gravar(ordens);
Console.WriteLine();
Console.WriteLine($"{ordens.Count} ordens gravadas.");
