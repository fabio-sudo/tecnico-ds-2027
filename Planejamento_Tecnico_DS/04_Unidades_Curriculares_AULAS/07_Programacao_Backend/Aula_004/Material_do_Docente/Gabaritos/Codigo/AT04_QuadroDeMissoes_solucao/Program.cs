using AT04_QuadroDeMissoes_solucao.Missoes;
using AT04_QuadroDeMissoes_solucao.Personagens;

// AT04 - O quadro de missões

Personagem lia = new Personagem("Lia", 5);
Personagem theo = new Personagem("Theo", 12);
Personagem kai = new Personagem("Kai", 9);

Missao gato = new Missao("Resgatar o gato", lia);
Missao portao = new Missao("Abrir o portão", theo);
Missao mapa = new Missao("Achar o mapa", kai);

gato.Iniciar();
gato.Concluir();
mapa.Iniciar();

Missao[] quadro = { gato, portao, mapa };

for (int i = 0; i < quadro.Length; i++)
{
    Console.WriteLine($"{quadro[i].Nome,-18}{quadro[i].Heroi.Nome,-7}{quadro[i].DescreverStatus()}");
}
