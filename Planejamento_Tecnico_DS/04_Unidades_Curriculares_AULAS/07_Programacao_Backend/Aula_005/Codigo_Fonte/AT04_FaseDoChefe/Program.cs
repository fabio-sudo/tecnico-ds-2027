using AT04_FaseDoChefe.Chefes;
using AT04_FaseDoChefe.Fases;

// AT04 - A fase e o chefe

Chefe robo = new Chefe("Robô Gigante");
Chefe polvo = new Chefe("Polvo de Lava");

Fase fabrica = new Fase("Fábrica", robo);
Fase vulcao = new Fase("Vulcão", polvo);

fabrica.Abrir();
robo.LevarGolpe(70);
robo.LevarGolpe(45);
fabrica.Vencer();
vulcao.Abrir();

Console.WriteLine(fabrica.Apresentar());
Console.WriteLine(vulcao.Apresentar());
