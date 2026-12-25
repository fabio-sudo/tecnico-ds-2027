using SA1_CadastroDaOficina.Maquinas;
using SA1_CadastroDaOficina.Ordens;

// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)
// Aula 1: cada máquina é um objeto. Os limites vieram das placas.
// Aula 2: a máquina nasce preenchida e sabe fazer.
// Aula 3: a máquina se protege: ninguém grava um dado sem sentido.
// Aula 4: o status é uma lista fechada, e a oficina ganhou as ordens de serviço.
// Aula 6: versão entregue da SA1.

Maquina prensa02 = new Maquina("PRENSA-02", 80, 2015);
Maquina prensa05 = new Maquina("PRENSA-05", 95, 2019);
Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);
Maquina prensa12 = new Maquina("PRENSA-12", 75, 2023);
prensa05.EnviarParaManutencao();

prensa02.RegistrarLeitura(76);
prensa05.RegistrarLeitura(31);
prensa08.RegistrarLeitura(90);

// as notícias do dia
prensa08.EnviarParaManutencao();
prensa05.VoltarAOperar();

// o turno da prova
prensa12.RegistrarLeitura(75);
prensa05.EnviarParaManutencao();

Maquina[] maquinas = { prensa02, prensa05, prensa08, prensa12 };
int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite    Ano   Leitura   Situação           Status");

for (int i = 0; i < maquinas.Length; i++)
{
    Console.WriteLine($"{maquinas[i].Nome,-10}{maquinas[i].LimiteDeTemperatura,6} °C{maquinas[i].Ano,7}{maquinas[i].UltimaLeitura,7} °C   {maquinas[i].CalcularSituacao(),-16}   {maquinas[i].DescreverStatus()}");

    if (maquinas[i].Status == StatusDaMaquina.EmManutencao)
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

OrdemDeServico ordem101 = new OrdemDeServico(101, prensa02, "Trocar o sensor de temperatura");
OrdemDeServico ordem102 = new OrdemDeServico(102, prensa05, "Trocar a correia do motor");
OrdemDeServico ordem103 = new OrdemDeServico(103, prensa08, "Lubrificar as guias");
OrdemDeServico ordem104 = new OrdemDeServico(104, prensa12, "Trocar a mangueira de óleo");

ordem101.Iniciar("Carla Dias");
ordem101.Concluir();
ordem102.Iniciar("Davi Reis");
ordem104.Iniciar("Davi Reis");
ordem103.Iniciar("Carla Dias");

OrdemDeServico[] ordens = { ordem101, ordem102, ordem103, ordem104 };

Console.WriteLine();
Console.WriteLine("ORDENS DE SERVIÇO");
Console.WriteLine("Ordem  Máquina     Serviço                          Status         Técnico");

for (int i = 0; i < ordens.Length; i++)
{
    Console.Write($"{ordens[i].Numero,-7}{ordens[i].Maquina.Nome,-12}{ordens[i].Servico,-33}");
    Console.WriteLine($"{ordens[i].DescreverStatus(),-15}{ordens[i].Tecnico}");
}
