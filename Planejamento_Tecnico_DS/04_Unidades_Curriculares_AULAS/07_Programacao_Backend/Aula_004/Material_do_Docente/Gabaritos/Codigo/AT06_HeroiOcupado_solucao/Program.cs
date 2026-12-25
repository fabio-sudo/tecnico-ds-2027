using AT06_HeroiOcupado_solucao.Missoes;
using AT06_HeroiOcupado_solucao.Personagens;

// AT06 - O herói ocupado (complementar)

Personagem lia = new Personagem("Lia", 5);

Missao gato = new Missao("Resgatar o gato", lia);
Missao dragao = new Missao("Acordar o dragão", lia);

gato.Iniciar();
gato.Concluir();
dragao.Iniciar();

Console.WriteLine($"{gato.Nome}: {gato.DescreverStatus()}");
Console.WriteLine($"{dragao.Nome}: {dragao.DescreverStatus()}");
