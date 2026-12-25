// Gera a apresentação da Aula 8 de BE (BE-A008): 07_Programacao_Backend/Aula_008/Apresentacao.pptx
// Uso: node slides_be_a008.js
// Empresa, pessoas e dados fictícios. As telas do Visual Studio e do draw.io são reais (25/12/2026) e as do console e do Git são das execuções (codigo_be_a008.py).
// As respostas das atividades e o código da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_008');
const EXECUCOES = path.join(__dirname, 'build', 'be_a008', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a008_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 8: herança e classe abstrata', assunto: 'Programação Back-End — BE-A008',
  rodape: 'BE · Aula 8 — Herança e classe abstrata · Empresa, pessoas e dados são fictícios',
  tipos: ['List', 'Personagem', 'Guerreiro', 'Mago', 'Arqueiro', 'Atleta', 'Corredor', 'Nadador', 'Publicacao', 'Foto', 'Video', 'Equipamento', 'Prensa', 'Torno', 'OrdemDeServico'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, ler, trecho, AI, FOLHA, TELA } = b;
const GAB = (...p) => ler(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', ...p));
const FONTE = (...p) => ler(path.join(AULA, 'Codigo_Fonte', ...p));
const recuo = (l) => { const n = Math.min(...l.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return l.map((x) => x.slice(n)); };
const classe = (l) => recuo(l.slice(l.findIndex((x) => /^ {4}public (abstract )?class/.test(x)), l.findLastIndex((x) => x === '}')));
const rotulo = (s, t, x, y, w, cor) => txt(s, t, { x, y, w, h: 0.42, fontSize: 19, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 7)
  const MV = 'O mago com vida negativa';
  pres.addSection({ title: MV });
  s = novo('ESCURO', MV);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 8', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Herança', { placeholder: 'title' });
  s.addText('Guerreiro e mago são personagens. Prensa e torno são equipamentos. O que é igual precisa ser escrito duas vezes?', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Uma oficina, muitos equipamentos', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaSitemap', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 24 min · slides 1 a 7. Boas-vindas. Segunda aula da SA2: os tornos chegaram. A frase para repetir o dia todo: "todo ___ é um ___?".');

  s = novo('CONTEUDO', MV);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'O guerreiro e o mago', 'Papel e Visual Studio'],
    ['2', 'É um ou tem?', 'Placas, em grupos de quatro'],
    ['3', 'Os personagens do jogo', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'Os jogos escolares', 'Visual Studio e draw.io'],
    ['5', 'A oficina recebe os tornos', 'Em dupla: o projeto da oficina e o GitHub'],
    ['', 'Fechamento', 'O semáforo da aula e da dupla']], 0.6, 1.4, 12.1, [0.8, 6.0, 5.3], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, com a capa. E1 24 + E2 26 + E3 44 + E4 30 + E5 85 + E6 16 = 225 min letivos. O intervalo de 15 min fica fora da soma. As duplas são as de ontem.');

  s = novo('CONTEUDO', MV);
  s.addText('Ontem, no semáforo', { placeholder: 'title' });
  linhas(s, 1.5, 1.2, 1.42, [['A lista', 'Qual linha põe mais uma máquina na lista?', C.accent1], ['As três peças', 'O que não pode faltar na classe que guarda vários?', C.accent2], ['O todo e a parte', 'Sem time, e os jogadores? Sem partida, e os gols?', C.accent3]], { tam: 24, tamT: 25, wT: 3.5 });
  destaqueFinal(s, 'Convite, envio ou diagrama de ontem ainda aberto? Levante a mão.', 5.95, 0.9, 27);
  s.addNotes('4 min. Faça só a pergunta da frase que teve mais vermelhos na Aula 7. RESPOSTAS (não projetar): maquinas.Add(...); o dado, a lista vazia no construtor e o método com o Add; os jogadores continuam (agregação) e os gols somem junto (composição). Anote no quadro as duplas com pendência: elas resolvem na preparação da AT05. O diagrama versão 2 não é necessário para hoje.');

  aberturaAtividade(MV, { n: 1, titulo: 'O guerreiro e o mago', formato: 'AT01 · individual · 16 min', icone: 'FaCode',
    ensinado: ['Ler duas classes', 'Achar o que está escrito duas vezes', 'Descobrir por que isso dá problema'], ferramenta: ['Papel, por 8 minutos', 'Depois, Visual Studio', 'Projeto AT01_GuerreiroEMago'],
    esperado: ['Circular o que se repete', 'Prever a vida antes de executar', 'Achar o defeito'], conduzir: 'não vale nota. Passe pelas mesas sem corrigir. Se alguém quiser consertar o programa, peça para esperar.',
    notas: 'AT01, 16 min: papel 8, tela 4, conversa 4. Diagnóstica (MSEP p. 125).' });

  s = novo('ATIVIDADE', MV);
  s.addText('Leia sem executar', { placeholder: 'title' });
  codigo(s, trecho(FONTE('AT01_GuerreiroEMago', 'Program.cs'), 'Guerreiro bruna', 'Console.WriteLine($"{milo.Nome}'), 0.6, 1.4, 12.1, 3.45, 16, 'middle');
  tresAoLado(s, 5.05, 1.0, [['Questões 1 e 2', 'o que se repete?', 'FaSearch', C.accent1], ['Questão 3', 'quanto de vida?', 'FaHeart', C.accent4], ['Questão 5', 'e com dez tipos?', 'FaUsers', C.accent2]], 19);
  destaqueFinal(s, 'Oito minutos, no papel. As duas classes estão no caderno.', 6.3, 0.62, 24);
  s.addNotes('8 min, em silêncio. O slide tem só o programa, para não entregar a diferença entre as duas classes. As duas começam com 100 de vida. RESPOSTAS (não projetar): 1) Nome, Vida, as linhas do construtor e o ReceberDano; 2) escudo é só do guerreiro, mana é só do mago; 3) Bruna 0, Milo -30; 5) dez arquivos. Passe pelas mesas sem corrigir.');

  s = novo('ATIVIDADE', MV);
  s.addText('Agora na tela', { placeholder: 'title' });
  passos(s, ['Abra o projeto AT01_GuerreiroEMago e execute', 'Compare com a sua previsão. Corrija com outra cor', 'O que está estranho? Em qual das duas classes?', 'Se a regra mudar de novo, quantos arquivos alguém abre?'], 0.6, 1.45, 12.1, 0.84, 1.0, 24);
  destaqueFinal(s, 'Não conserte ainda. Daqui a pouco ele se conserta de outro jeito.', 5.65, 1.1, 28);
  s.addNotes('4 min de tela e 4 de conversa. A tela real: "Bruna: 0 de vida, 2 escudo(s)" e "Milo: -30 de vida, 60 de mana". RESPOSTAS (não projetar): vida negativa, na classe Mago: falta o if. Conte as mãos e use a tabela dos Critérios, seção 3. Alguém vai querer copiar o if: "e quando chegarem o arqueiro, o curandeiro e o ladrão?".');

  s = novo('CONTEUDO', MV);
  s.addText('A mesma regra, em dois lugares', { placeholder: 'title' });
  await imagem(s, AI('duas_classes.png'), 0.6, 1.3, 12.1, 3.75, 'As classes Guerreiro e Mago lado a lado, com Nome, Vida e ReceberDano marcados nas duas', { moldura: false });
  destaqueFinal(s, 'Alguém consertou uma cópia e esqueceu a outra.', 5.2, 0.8, 30);
  destaqueFinal(s, 'E se o que é igual fosse escrito uma vez só?', 6.15, 0.75, 27);
  s.addNotes('2 min. Só agora mostre o que se repete marcado. Não responda à última pergunta: ela é o assunto do dia. Guarde a resposta de quem disse "um arquivo só" na pergunta 5.');

  // ===== E2 (8 a 13)
  const EU = 'É um ou tem?';
  pres.addSection({ title: EU });
  aberturaAtividade(EU, { n: 2, titulo: 'É um ou tem?', formato: 'AT02 · grupos de quatro, com placas · 18 min', icone: 'FaUsers',
    ensinado: ['A frase que decide', 'Quando uma classe é um tipo de outra', 'Quando uma classe só tem a outra'], ferramenta: ['Três placas por grupo', 'Caderno, AT02', 'Sem computador'],
    esperado: ['Decidir falando com o grupo', 'Levantar a placa no “já”', 'Explicar com a frase'], conduzir: 'chame primeiro o grupo que levantou uma placa diferente. Teste a frase em voz alta.',
    notas: 'E2 · 26 min · slides 8 a 13. AT02, 18 min: grupos 2, frases 12, fechamento 4. Dinâmica de grupo (MSEP p. 121).' });

  s = novo('ATIVIDADE', EU);
  s.addText('Três placas, vinte segundos', { placeholder: 'title' });
  emLinha(s, 1.4, 2.85, [['É UM', 'todo goleiro é um jogador', 'FaSitemap', C.accent2], ['TEM', 'o time tem jogadores', 'FaBoxOpen', C.accent1], ['NENHUM', 'as duas frases estão erradas', 'FaTimes', C.accent4]], { tam: 22, tamT: 30 });
  passos(s, ['Eu leio a frase com uma lacuna. Vocês decidem falando', 'No “já”, uma pessoa levanta a placa. Cada vez, uma pessoa diferente', 'Quem eu chamar diz o motivo. Cada um marca na folha'], 0.6, 4.5, 12.1, 0.68, 0.8, 22);
  s.addNotes('Parte dos 2 min. Leia a frase com um "humm" no lugar da lacuna. Conte 20 segundos e diga "já!". São cerca de 70 segundos por frase, com a explicação.');

  s = novo('ATIVIDADE', EU);
  s.addText('As dez frases', { placeholder: 'title' });
  tabela(s, [['', 'Frase', '', 'Frase'],
    ['1', 'A guitarra ___ instrumento.', '6', 'A playlist ___ músicas.'],
    ['2', 'A banda ___ músicos.', '7', 'O mago ___ personagem.'],
    ['3', 'A moto ___ veículo.', '8', 'O mago ___ guerreiro.'],
    ['4', 'A moto ___ motor.', '9', 'A ordem de serviço ___ serviços.'],
    ['5', 'Todo animal ___ gato.', '10', 'O torno ___ equipamento.']], 0.6, 1.4, 12.1, [0.7, 5.2, 0.8, 5.4], { tam: 23, rowH: 0.7, negritoCol0: true });
  destaqueFinal(s, 'Na dúvida, ponha “todo” na frente e leia de novo.', 5.85, 0.95, 30);
  s.addNotes('12 min, uma por vez. RESPOSTAS (não projetar): É UM: 1, 3, 7 e 10. TEM: 2, 4, 6 e 9. NENHUM: 5 (está ao contrário: todo gato é um animal) e 8 (os dois são personagens; um não é o outro). PERGUNTAS QUE AJUDAM: 4: "você estaciona um motor?"; 5: "e o cachorro?"; 8: "quem é o quê dos dois?"; 9: "que losango a gente pôs ontem?". Fechamento, 4 min: cada um escreve a frase própria; ouça três.');

  s = novo('CONTEUDO', EU);
  s.addText('A frase tem um lado certo', { placeholder: 'title' });
  await imagem(s, AI('teste_da_frase.png'), 0.6, 1.3, 12.1, 3.75, 'Todo goleiro é um jogador: pode herdar. Todo jogador é um goleiro: ao contrário não vale. Todo time é um jogador: não, o time tem jogadores', { moldura: false });
  destaqueFinal(s, 'Parecido não basta: mago e guerreiro lutam, e um não é o outro.', 5.3, 0.8, 27);
  destaqueFinal(s, 'Então, onde mora o que os dois têm em comum?', 6.25, 0.68, 26);
  s.addNotes('2 min. O terceiro exemplo liga com ontem: o time TEM jogadores, é uma lista. A última pergunta abre o próximo slide.');

  s = novo('CONTEUDO', EU);
  s.addText('O que é igual mora na classe base', { placeholder: 'title' });
  await imagem(s, AI('o_comum_sobe.png'), 0.6, 1.25, 8.6, 4.55, 'Personagem, a classe base, com Nome, Vida e ReceberDano; embaixo, Guerreiro, Mago e Arqueiro, só com o que é de cada um', { moldura: false });
  tresCartoes(s, 9.45, 3.25, 1.35, 1.5, 1.35, [['Classe base', 'guarda o que é comum', 'FaHome', C.accent2], ['Classe derivada', 'só o que é dela', 'FaUser', C.accent1], ['Herança', 'aproveitar a base', 'FaSitemap', C.accent3]], 18);
  destaqueFinal(s, 'A derivada aproveita tudo o que está na base.', 6.05, 0.8, 28);
  s.addNotes('3 min. Agora os nomes: classe base, classe derivada, herança. Quem conhece "classe mãe" e "classe filha" pode usar: é a mesma coisa. O Arqueiro ainda não existe no projeto: a turma vai escrever.');

  s = novo('CONTEUDO', EU);
  s.addText('A classe derivada tem duas peças', { placeholder: 'title' });
  codigo(s, classe(GAB('AT03_OsPersonagens_solucao', 'Personagens', 'Guerreiro.cs')).slice(0, 8).concat(['}']), 0.6, 1.4, 7.9, 3.7, 19, 'middle');
  tresCartoes(s, 8.75, 3.95, 1.4, 1.9, 1.7, [['1. Dois-pontos', 'Leia: Guerreiro “é um” Personagem', 'FaSitemap', C.accent1], ['2. base(nome)', 'Leia: passe o nome para a base', 'FaArrowUp', C.accent2]], 20);
  destaqueFinal(s, 'Nome, Vida e ReceberDano não aparecem. E são dele também.', 5.4, 1.1, 29);
  s.addNotes('3 min. Escreva 1 e 2 no canto do quadro e deixe até o fim da aula: a turma usa as duas peças em cinco classes hoje (Guerreiro, Mago, Arqueiro, Corredor, Nadador), e depois na Prensa e no Torno.');

  // ===== E3 (14 a 21)
  const PJ = 'Os personagens do jogo';
  pres.addSection({ title: PJ });
  aberturaAtividade(PJ, { n: 3, titulo: 'Os personagens do jogo', formato: 'AT03 · individual, junto com o docente · 38 min', icone: 'FaCode',
    ensinado: ['Levar o que é comum para a base', 'As duas peças da classe derivada', 'A palavra abstract'], ferramenta: ['Visual Studio', 'Projeto AT03_OsPersonagens', 'Recortar: Ctrl + X'],
    esperado: ['Ler o erro e dizer o que ele pede', 'Prever a vida do Milo', 'Escrever o Arqueiro sem ajuda'], conduzir: 'recortar, e não copiar. Conte quantos escrevem o Arqueiro sozinhos.',
    notas: 'E3 · 44 min · slides 14 a 21. AT03, 38 min: base 8, duas peças 12, arqueiro 8, abstract 5, lista 5. Mais 6 min de conversa nos slides 17 e 18.' });

  s = novo('ATIVIDADE', PJ);
  s.addText('Passo 1: a classe base', { placeholder: 'title' });
  const PERS = classe(GAB('AT03_OsPersonagens_solucao', 'Personagens', 'Personagem.cs')).map((l) => l.replace('abstract ', ''));
  const RD = PERS.findIndex((l) => l.includes('void ReceberDano'));
  codigo(s, PERS.slice(0, RD + 2).concat(['        // a conta que estava na Guerreiro', '    }', '}']), 0.6, 1.3, 7.2, 5.45, 17, 'middle');
  tresCartoes(s, 8.1, 4.6, 1.3, 1.85, 1.6, [['Crie', 'a classe Personagem', 'FaPlus', C.accent1], ['Recorte', 'da Guerreiro o que é comum, e cole aqui', 'FaCut', C.accent2], ['Escreva', 'o construtor', 'FaPencilAlt', C.accent3]], 20);
  s.addNotes('8 min. Escreva junto. A palavra do passo é RECORTAR (Ctrl + X). Quem copia deixa duas cópias, e o problema volta. Avise: até ligar as duas classes, o projeto não compila. Nada na base é novo: é uma classe como as outras.');

  s = novo('ATIVIDADE', PJ);
  s.addText('Passo 2: só a primeira peça', { placeholder: 'title' });
  await imagem(s, AI('vs_sem_base.png'), 0.6, 1.3, 12.1, 4.55, 'O Visual Studio com a classe Guerreiro : Personagem e o erro CS7036 na Lista de Erros');
  destaqueFinal(s, 'Leia o erro 3. O que está faltando? Quem precisa disso?', 6.05, 0.8, 28);
  s.addNotes('5 min. O erro é planejado. Apagam do construtor as linhas do nome e da vida, põem ": Personagem" e executam. Cada um lê a mensagem e escreve com as próprias palavras. RESPOSTA (não projetar): falta o nome; quem precisa é o Personagem, para nascer. Captura real de 25/12/2026.');

  s = novo('ATIVIDADE', PJ);
  s.addText('Passo 3: a segunda peça', { placeholder: 'title' });
  await imagem(s, AI('nasce_em_duas_etapas.png'), 0.6, 1.3, 12.1, 4.55, 'O objeto nasce em duas etapas: primeiro a base preenche Nome e Vida; depois o Guerreiro preenche Escudos', { moldura: false });
  destaqueFinal(s, 'Dois construtores trabalham. O objeto é um só.', 6.05, 0.8, 29);
  s.addNotes('3 min para o passo, mais 3 de conversa. Primeiro escrevem ": base(nome)" e executam: a linha da Bruna é a mesma de antes. Depois, o desenho. Por isso o construtor do Guerreiro não tem mais Nome = nome: quem cuida do nome é a base.');

  s = novo('ATIVIDADE', PJ);
  s.addText('Passo 4: o mago, com você', { placeholder: 'title' });
  tresAoLado(s, 1.45, 1.6, [['As duas peças', 'iguais às do guerreiro', 'FaSitemap', C.accent1], ['Apague', 'do Mago o que já está na base', 'FaEraser', C.accent4], ['Escreva', 'com quanto de vida o Milo fica', 'FaPencilAlt', C.accent2]], 20);
  destaqueFinal(s, 'Agora execute. O Milo ficou com quanto? Por quê?', 3.4, 1.3, 33);
  codigo(s, ['warning CS0108: "Mago.Vida" oculta o membro herdado "Personagem.Vida".'], 0.6, 5.0, 12.1, 0.8, 18, 'middle');
  destaqueFinal(s, 'Apareceu este aviso? Sobrou uma cópia no Mago.', 6.05, 0.75, 27);
  s.addNotes('4 min, mais 3 de conversa. RESPOSTA (não projetar antes): 0 de vida. Ninguém consertou: a regra certa veio da base. É o momento da aula: espere a turma perceber. SE CONTINUA -30: a pessoa pôs as duas peças e não apagou a cópia antiga; compila, com três avisos CS0108. No passo 7, o mesmo Milo aparece com 100 na lista do grupo: ele ficou com duas vidas. Projete a tela, se a pessoa quiser.');

  s = novo('ATIVIDADE', PJ);
  s.addText('Passo 5: o arqueiro, sozinho', { placeholder: 'title' });
  passos(s, ['Arqueiro é um personagem', 'Só dela: Flechas, que começa em 10', 'Atirar() gasta uma flecha', 'No programa: Nina atira uma vez e recebe 45 de dano'], 0.6, 1.4, 6.6, 0.88, 1.05, 21.5);
  consoleTela(s, TELA('AT03_OsPersonagens_solucao').slice(0, 3), 7.5, 1.4, 5.2, 2.2, 18.5);
  destaqueFinal2(s, 'Nem uma linha de ReceberDano.', 7.5, 3.95, 5.2, 1.5, 27);
  destaqueFinal(s, 'Quantas vezes você escreveu a regra do dano para a Nina?', 5.95, 0.9, 28);
  s.addNotes('8 min. NÃO AJUDE NOS PRIMEIROS 4 MINUTOS. Conte quantos conseguem: é a melhor pista para o desafio. Se menos da metade conseguir, faça a classe Torno no projetor, até o construtor. RESPOSTA (não projetar): nenhuma vez. Solução em Gabaritos/Codigo/AT03_OsPersonagens_solucao.');

  s = novo('ATIVIDADE', PJ);
  s.addText('Passo 6: ninguém é só “personagem”', { placeholder: 'title' });
  await imagem(s, AI('vs_abstrata.png'), 0.6, 1.3, 12.1, 3.15, 'O Visual Studio com new Personagem sublinhado e o erro CS0144 na Lista de Erros');
  codigo(s, ['public abstract class Personagem'], 0.6, 4.7, 6.0, 0.95, 19, 'middle');
  destaqueFinal2(s, 'abstract: serve só de base.', 6.9, 4.7, 5.8, 0.95, 25);
  destaqueFinal(s, 'Dá para escolher um que seja só isto? Não? Então é abstract.', 5.95, 0.9, 28);
  s.addNotes('5 min. Primeiro deixe funcionar sem o abstract: "Alguém: 100 de vida". "Que personagem é esse?" Depois, a palavra. O erro agora é o que a gente quer: o compilador recusa a ideia errada. Peça para apagar a linha do alguem. Captura real de 25/12/2026.');

  s = novo('ATIVIDADE', PJ);
  s.addText('Passos 7 e 8: uma lista que cabe todos', { placeholder: 'title' });
  codigo(s, trecho(GAB('AT03_OsPersonagens_solucao', 'Program.cs'), 'List<Personagem> grupo', 'grupo.Add(nina)').concat(['', 'foreach (Personagem personagem in grupo)', '{', '    Console.WriteLine($"- {personagem.Nome}: {personagem.Vida} de vida");', '}']), 0.6, 1.35, 12.1, 3.35, 18, 'middle');
  consoleTela(s, TELA('AT03_OsPersonagens_solucao').slice(3), 0.6, 4.95, 5.2, 1.9, 19);
  destaqueFinal2(s, 'Digite personagem. e olhe a lista. O Mana aparece? Por quê?', 6.1, 4.95, 6.6, 1.9, 26);
  s.addNotes('5 min. Três tipos numa lista só: todo guerreiro é um personagem. RESPOSTA (não projetar): o Mana não aparece, porque nem todo personagem tem mana. A lista só enxerga o que é comum. Na oficina, a mesma coisa: a lista de Equipamento não sabe a temperatura.');

  s = novo('ESCURO', PJ);
  secao(s, 'Intervalo', 'Quinze minutos. Salve o seu projeto antes de sair.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Enquanto isso: abra o AT04_JogosEscolares, o Exemplo_RedeSocial e o arquivo AT04_JogosEscolares.drawio no computador do projetor.');

  // ===== E4 (23 a 29)
  const TR = 'O triângulo';
  pres.addSection({ title: TR });
  s = novo('CONTEUDO', TR);
  s.addText('No diagrama, um triângulo vazio', { placeholder: 'title' });
  await imagem(s, AI('diagrama_personagens.png'), 0.6, 1.3, 8.2, 4.6, 'Personagem, com abstract entre chaves embaixo do nome; Guerreiro, Mago e Arqueiro ligados a ela por um triângulo vazio');
  tresCartoes(s, 9.05, 3.65, 1.3, 1.55, 1.38, [['O triângulo', 'encosta na base', 'FaCaretUp', C.accent2], ['{abstract}', 'embaixo do nome', 'FaTag', C.accent1], ['Sem número', '“o que é?”, e não “quantos?”', 'FaBan', C.accent4]], 18.5);
  destaqueFinal(s, 'Leia de baixo para cima: o Guerreiro é um Personagem.', 6.1, 0.75, 28);
  s.addNotes('E4 · 30 min · slides 23 a 29. 2 min. Na caixa da derivada, só o que é dela: o triângulo já conta o resto. Compare com o código da AT03: três classes com ": Personagem", três linhas chegando ao mesmo triângulo.');

  aberturaAtividade(TR, { n: 4, titulo: 'Os jogos escolares', formato: 'AT04 · individual, junto com o docente · 25 min', icone: 'FaCode',
    ensinado: ['Escrever a classe a partir do diagrama', 'Passar um valor para a base e guardar o outro', 'Prender o triângulo no draw.io'], ferramenta: ['Visual Studio, projeto AT04_JogosEscolares', 'draw.io, arquivo AT04_JogosEscolares'],
    esperado: ['A classe Nadador sem ajuda', 'O triângulo encostado na base', 'Ler as ligações em voz alta'], conduzir: 'o projeto começa com 11 erros, de propósito. Todos somem quando as duas classes ficam prontas.',
    notas: 'AT04, 25 min: Parte A 14 (código), Parte B 11 (diagrama).' });

  s = novo('ATIVIDADE', TR);
  s.addText('Parte A: do diagrama para o código', { placeholder: 'title' });
  await imagem(s, FOLHA('at04_inicio.png'), 0.6, 1.3, 6.6, 4.6, 'O arquivo de início: Delegacao, Atleta, Corredor e Nadador, sem ligação, e três ligações soltas embaixo');
  consoleTela(s, TELA('AT04_JogosEscolares_solucao'), 7.45, 1.3, 5.25, 2.65, 18.5);
  passos(s, ['Corredor: com o docente', 'Nadador: com você'], 7.45, 4.2, 5.25, 0.75, 0.9, 21);
  destaqueFinal(s, 'O construtor recebe dois valores e passa um. Qual?', 6.1, 0.75, 28);
  s.addNotes('14 min. Faça a Corredor perguntando: "de onde vem o nome? para onde ele vai?". RESPOSTAS (não projetar): passa o nome para a base e guarda os metros (ou o estilo). O Program.cs não muda. GanharMedalha está escrito só na Atleta, e as duas usam. ERRO comum: escrever o dado Nome de novo na Corredor (aviso CS0108).');

  s = novo('ATIVIDADE', TR);
  s.addText('Parte B: primeiro o triângulo, na base', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_02_prender_na_base.png'), 0.6, 1.3, 5.95, 4.1, 'No draw.io, a ponta do triângulo sendo solta em cima do nome Atleta');
  await imagem(s, FOLHA('tela_03_prender_na_filha.png'), 6.75, 1.3, 5.95, 4.1, 'No draw.io, a outra ponta sendo solta em cima do nome Corredor');
  tresAoLado(s, 5.55, 1.28, [['Clique na linha', 'aparecem as bolinhas azuis', 'FaMousePointer', C.accent1], ['O triângulo', 'solte no nome Atleta', 'FaCaretUp', C.accent2], ['A outra ponta', 'solte no nome Corredor', 'FaLink', C.accent3]], 18);
  s.addNotes('11 min com o próximo slide. Prenda o primeiro no projetor, devagar, dizendo cada gesto. Só solte quando a borda da caixa ficar azul. ERRO comum: começar pela outra ponta e prender ao contrário. Ctrl + Z desfaz. Capturas reais de 25/12/2026. Passo a passo: Material Teórico, seção 11.');

  s = novo('ATIVIDADE', TR);
  s.addText('As outras duas são com você', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_04_primeira_heranca.png'), 0.6, 1.3, 6.4, 4.65, 'O primeiro triângulo preso entre Corredor e Atleta; falta o do Nadador e o losango vazio');
  passos(s, ['Prenda o Nadador no Atleta', 'O losango vazio, de ontem: de quem para quem?', 'Arraste a caixa Atleta: as linhas vão junto?', 'Salve em BE\\Aula08'], 7.3, 1.3, 5.4, 1.0, 1.21, 20);
  destaqueFinal(s, 'Leia para o colega: “o corredor é um atleta”. E a do losango?', 6.15, 0.72, 25);
  s.addNotes('RESPOSTAS (não projetar): o losango vai da Delegacao para o Atleta, com o vazio na Delegacao: "a delegação tem vários atletas". O triângulo não tem número porque responde "o que é?", e não "quantos?". Solução em Gabaritos/drawio.');

  s = novo('CONTEUDO', TR);
  s.addText('Uma rede social: foto e vídeo', { placeholder: 'title' });
  await imagem(s, AI('diagrama_rede.png'), 0.6, 1.3, 4.3, 3.6, 'Publicacao, abstrata, com Foto e Video ligadas pelo triângulo');
  codigo(s, classe(FONTE('Exemplo_RedeSocial', 'Publicacoes', 'Video.cs')).slice(4, 13).map((l) => l.slice(4).replace('throw new ArgumentException($"Duração inválida: {segundos} s. Use 1 ou mais.");', 'throw new ArgumentException(...);')), 5.1, 1.3, 7.6, 3.6, 15.5, 'middle');
  tresAoLado(s, 5.15, 0.95, [['O autor', 'vai para a base', 'FaArrowUp', C.accent2], ['A duração', 'é só do vídeo', 'FaClock', C.accent1], ['Curtir', 'escrito uma vez', 'FaThumbsUp', C.accent3]], 19);
  destaqueFinal(s, 'Quem confere a duração? Por que não é a base?', 6.3, 0.62, 25);
  s.addNotes('Demonstração, 3 min com o próximo slide. Execute o Exemplo_RedeSocial e abra Publicacoes/Video.cs. A turma aponta as duas peças. RESPOSTA (não projetar): quem confere é o Video, porque uma foto não tem duração. A mensagem completa da recusa está no projeto.');

  s = novo('CONTEUDO', TR);
  s.addText('Os quatro sinais que ligam as classes', { placeholder: 'title' });
  await imagem(s, AI('quatro_sinais.png'), 0.6, 1.3, 12.1, 4.65, 'Herança, triângulo vazio: é um. Associação, seta simples: guarda um. Agregação, losango vazio: guarda vários que já existiam. Composição, losango cheio: guarda vários e cria cada um', { moldura: false });
  destaqueFinal(s, 'Um deles diz o que a classe é. Os outros três dizem o que ela tem.', 6.1, 0.75, 26);
  s.addNotes('Parte dos 3 min. A turma lê em voz alta, uma linha por vez: "é um", "guarda um", "guarda vários que já existiam", "guarda vários e cria cada um". Com a herança, os três tipos do critério BE-SA2-CR03 já apareceram.');

  // ===== E5 (30 a 45)
  const OF = 'A oficina recebe os tornos';
  pres.addSection({ title: OF });
  s = novo('ESCURO', OF);
  secao(s, 'Os tornos chegaram', 'Prensa se confere pela temperatura. Torno, pela rotação. A classe Maquina só sabe falar de temperatura.', 'FaCogs', 'E5 · 85 min · slides 30 a 45. 2 min com o próximo slide. Situação-problema (MSEP p. 116), empresa fictícia. "Quem copiaria a classe Maquina e trocaria temperatura por rotação? O que aconteceu com o mago?"');

  s = novo('CONTEUDO', OF);
  s.addText('A segunda de seis aulas', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa2.png'), 0.6, 1.25, 12.1, 4.8, 'As seis aulas da SA2, com a de hoje em destaque: separar o que é comum em Equipamento', { moldura: false });
  destaqueFinal(s, 'Hoje: um tipo novo entra, e o que já funcionava não muda.', 6.15, 0.72, 27);
  s.addNotes('Parte dos 2 min. Leia só os títulos. Na Aula 12, a dupla recebe um equipamento surpresa: o trabalho de hoje é o que vai deixar aquele dia fácil. Não prometa datas (PEN-01).');

  s = novo('CONTEUDO', OF);
  s.addText('Do treino para a oficina', { placeholder: 'title' });
  tabela(s, [['', 'No jogo', 'Na oficina'],
    ['A base', 'Personagem', 'Equipamento'],
    ['As derivadas', 'Guerreiro e Mago', 'Prensa e Torno'],
    ['Quem guarda', 'a lista do grupo', 'a ordem e a lista geral'],
    ['O que é comum', 'nome, vida e receber dano', '?']], 0.6, 1.45, 12.1, [3.1, 4.6, 4.4], { tam: 24, rowH: 0.78, negritoCol0: true, destaque: [4] });
  destaqueFinal(s, 'Não responda agora: é a primeira tarefa da Parte A.', 5.75, 1.0, 30);
  s.addNotes('2 min. Peça para a turma completar a coluna da oficina antes de você ler. A última linha fica em aberto. RESPOSTA (não projetar): nome, ano, status, enviar para manutenção, voltar a operar e descrever o status. Peça para deixar a AT03 e a AT04 abertas ao lado.');

  s = novo('CONTEUDO', OF);
  s.addText('Mudar sem quebrar', { placeholder: 'title' });
  emLinha(s, 1.45, 2.9, [['Um passo', 'Mude uma coisa só', 'FaShoePrints', C.accent1], ['Execute', 'A cada passo, e não no fim', 'FaPlay', C.accent3], ['Confira', 'A tela precisa ser a mesma', 'FaEye', C.accent2]], { tam: 22, tamT: 27 });
  tabela(s, [['Para', 'Use'], ['trocar um nome em todos os arquivos', 'Ctrl + R, Ctrl + R'], ['levar um pedaço para outra classe', 'Ctrl + X e Ctrl + V']], 0.6, 4.55, 12.1, [7.2, 4.9], { tam: 22, rowH: 0.52 });
  destaqueFinal(s, 'Isso tem nome: refatorar.', 6.3, 0.6, 25);
  s.addNotes('3 min. Mostre o Renomear no seu projeto da AT03, com um nome qualquer, e desfaça. Clicar no nome, Ctrl + R duas vezes, digitar, Enter. Se o atalho não funcionar: botão direito, Renomear (Guia do Visual Studio, seção 21). O nome da classe leva junto o nome do arquivo; se não levar, botão direito no arquivo, Renomear.');

  s = novo('CONTEUDO', OF);
  s.addText('Hoje os papéis invertem', { placeholder: 'title' });
  tabela(s, [['', 'Digita', 'Enquanto isso, a outra pessoa'],
    ['Pessoa 2', 'Parte A: a máquina vira prensa\nParte B: a ordem aceita qualquer um', 'lê o caderno, confere e pergunta'],
    ['Pessoa 1', 'Parte C: os tornos\nParte D: o diagrama', 'lê o caderno, confere e pergunta']], 0.6, 1.45, 12.1, [2.0, 5.6, 4.5], { tam: 23, rowH: 1.05, negritoCol0: true });
  tresAoLado(s, 5.0, 1.0, [['Comece', 'com git pull', 'FaDownload', C.accent1], ['Termine', 'com git push', 'FaUpload', C.accent3], ['Avise', '“enviei”', 'FaComment', C.accent2]], 21);
  destaqueFinal(s, 'O que você disse ontem que ia mudar? Hoje é o dia.', 6.25, 0.65, 25);
  s.addNotes('2 min. Devolva a folha do fechamento da Aula 7: cada pessoa lê o que escreveu em "na próxima aula, eu vou mudar". BE-CS03 (PC p. 49). Quem digitou ontem lê e pergunta hoje.');

  aberturaAtividade(OF, { n: 5, titulo: 'A oficina recebe os tornos', formato: 'AT05 · em dupla · 76 min', icone: 'FaUserFriends',
    ensinado: ['Separar o que é comum num programa pronto', 'Incluir um tipo novo sem mexer no resto', 'Atualizar o diagrama'], ferramenta: ['Visual Studio e draw.io', 'Terminal e GitHub', 'AT05_BlocosParaCopiar.txt'],
    esperado: ['Decidir no papel antes de recortar', 'A mesma tela no fim da Parte A', 'Os testes, de T1 a T4'], conduzir: 'comece a conferir aos 45 minutos. Pergunte sempre a quem não digitou aquela parte.',
    notas: 'AT05, 76 min: preparação 6, Parte A 22, Parte B 10, Parte C 22, Parte D 16. Quem não tiver criado a Equipamento aos 18 min recebe a AT07. Enquanto circula, anote fatos na ficha da dupla (Critérios, seção 6), sem nível.' });

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A: primeiro, no papel', { placeholder: 'title' });
  tabela(s, [['O que a Maquina tem hoje', 'Todo equipamento', 'Só a prensa'],
    ['Nome', '', ''], ['Ano', '', ''], ['Status', '', ''], ['TemperaturaMaxima e LimiteDeTemperatura', '', ''], ['UltimaLeitura e RegistrarLeitura', '', ''], ['CalcularSituacao', '', ''], ['EnviarParaManutencao e VoltarAOperar', '', ''], ['DescreverStatus', '', '']], 0.6, 1.3, 12.1, [6.7, 2.9, 2.5], { tam: 19, rowH: 0.5, monoCol: 0 });
  destaqueFinal(s, 'A pergunta de cada linha: um torno também tem isto?', 6.1, 0.75, 28);
  s.addNotes('Parte A, 22 min com o próximo slide. Digita a Pessoa 2, mas a tabela é das duas. RESPOSTAS (não projetar): todo equipamento: Nome, Ano, Status, EnviarParaManutencao, VoltarAOperar, DescreverStatus. Só a prensa: os dois da temperatura, os dois da leitura e o CalcularSituacao. A linha que divide a turma é o CalcularSituacao: todo equipamento tem uma situação, mas a conta de cada um é diferente. "Guardem essa ideia: ela é a aula que vem".');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A: a máquina vira prensa', { placeholder: 'title' });
  passos(s, ['Renomeiem a classe Maquina para Prensa. Executem: a mesma tela?', 'Criem a classe Equipamento, na pasta Maquinas', 'Recortem da Prensa o que é de todos e colem. Escrevam o construtor', 'Na Prensa, as duas peças. O construtor recebe três e passa dois', 'Executem: a tela precisa ser igual à do começo', 'Que palavra falta na classe Equipamento?'], 0.6, 1.35, 12.1, 0.68, 0.79, 21.5);
  destaqueFinal(s, 'Entre o passo 3 e o 4, o projeto não compila. É assim mesmo.', 6.2, 0.68, 25);
  s.addNotes('É a AT03 de novo. RESPOSTAS (não projetar): a base recebe nome e ano; a palavra é abstract. ERROS: CS0108, sobrou uma cópia (leia o nome no aviso); CS7036, faltou o base; CS0272, ficou Nome = nome na Prensa. O recorte some se copiarem outra coisa no meio: Ctrl + Z salva. Solução em Gabaritos/Codigo/Turno_X e Turno_Y.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B: a ordem aceita qualquer um', { placeholder: 'title' });
  tabela(s, [['Na OrdemDeServico', 'Hoje', 'Depois'],
    ['O tipo, em dois lugares', 'Prensa', '?'],
    ['O nome do dado', 'Maquina', 'Equipamento'],
    ['O nome nos parênteses', 'maquina', 'equipamento']], 0.6, 1.4, 12.1, [5.1, 3.5, 3.5], { tam: 23, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'Por que não pode continuar Prensa?', 4.4, 0.85, 30);
  terminal(s, ['PS ...> git commit -m "Prensa herda de Equipamento, e a ordem aceita qualquer equipamento"'], 0.6, 5.5, 12.1, 0.7, 15);
  destaqueFinal(s, 'Pessoa 2: git push. Depois, avise: “enviei”.', 6.4, 0.55, 23);
  s.addNotes('10 min. Digita a Pessoa 2. RESPOSTAS (não projetar): o tipo passa a ser Equipamento, no dado e no construtor; se continuasse Prensa, a ordem do torno não compilaria (CS1503). Os nomes trocam com Ctrl + R, Ctrl + R. No título da tabela, "Máquina" vira "Equipamento". Antes do commit: git add . O git status mostra R (renamed) na Maquina.cs.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C: a classe Torno', { placeholder: 'title' });
  tabela(s, [['', 'O que é', 'Recusa'],
    ['RotacaoMaxima', 'constante, 3000 rpm', ''],
    ['LimiteDeRotacao e UltimaRotacao', 'números inteiros', ''],
    ['O construtor', 'recebe nome, limite e ano', 'limite fora de 1 a 3000'],
    ['RegistrarRotacao', 'guarda a última rotação', 'fora de 0 a 3000'],
    ['CalcularSituacao', 'compara a rotação com o limite', '']], 0.6, 1.35, 12.1, [4.6, 4.2, 3.3], { tam: 20, rowH: 0.62, negritoCol0: true });
  terminal(s, ['PS cadastro-da-oficina> git pull'], 0.6, 5.35, 5.9, 0.7, 18);
  destaqueFinal2(s, 'Pessoa 1: primeiro, isto.', 6.8, 5.3, 5.9, 0.8, 24);
  destaqueFinal(s, 'Abram a Prensa ao lado: o desenho é o mesmo.', 6.3, 0.62, 25);
  s.addNotes('Parte C, 22 min com os três próximos slides. Digita a Pessoa 1, no computador dela. rpm quer dizer voltas por minuto; os valores são fictícios. RESPOSTA (não projetar): class Torno : Equipamento e : base(nome, ano). AJUDA: "o construtor recebe três coisas. Qual das três é só do torno?".');

  const TX = TELA('Turno_X');
  s = novo('ATIVIDADE', OF);
  s.addText('Parte C: os tornos no programa', { placeholder: 'title' });
  tabela(s, [['', 'Limite', 'Ano', 'Rotação'], ['TORNO-01', '2000 rpm', '2025', '1800 rpm'], ['TORNO-02', '1500 rpm', '2026', '1650 rpm']], 0.6, 1.35, 6.2, [1.9, 1.6, 1.1, 1.6], { tam: 19, rowH: 0.55, negritoCol0: true });
  passos(s, ['A lista maquinas vira prensas', 'Criem os tornos e a lista tornos', 'Colem o Bloco 1 e o Bloco 2', 'Ordem 105, para o TORNO-02'], 0.6, 3.3, 6.2, 0.6, 0.71, 19.5);
  consoleTela(s, trecho(TX, 'CADASTRO DA OFICINA', 'Em manutenção'), 7.1, 1.35, 5.6, 3.68, 17);
  destaqueFinal2(s, 'Embaixo: as prensas e os tornos', 7.1, 5.2, 5.6, 0.92, 23);
  destaqueFinal(s, 'Vocês mexeram na classe OrdemDeServico?', 6.3, 0.62, 26);
  s.addNotes('A tela é a de cima do cartão X; no Y mudam a ordem das prensas e quem está em manutenção. A ordem 105: "Trocar a ferramenta de corte", 25 min. RESPOSTA (não projetar): não mexeram. É o ponto alto: a ordem aceitou um tipo que nem existia quando foi escrita. O Bloco 1 e o Bloco 2 entram no lugar de tudo, do int emManutencao até a linha do Em manutenção.');

  s = novo('CONTEUDO', OF);
  s.addText('A lista geral enxerga só o que é comum', { placeholder: 'title' });
  await imagem(s, AI('lista_cabe_todos.png'), 0.6, 1.3, 12.1, 4.55, 'A lista equipamentos com duas prensas e dois tornos: Nome, Ano e Status marcados em todos; Temperatura e Rotação apagadas', { moldura: false });
  destaqueFinal(s, 'Por isso a tela tem três tabelas: a geral, a das prensas e a dos tornos.', 6.05, 0.8, 25);
  s.addNotes('Mostre a quem perguntar por que o Bloco 1 não tem a temperatura. Quem tentar equipamento.CalcularSituacao() recebe CS1061: Equipamento não sabe calcular a situação. É a pergunta da Aula 9.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C: quatro testes', { placeholder: 'title' });
  tabela(s, [['', 'A linha', 'O que vocês esperam?'],
    ['T1', 'new Equipamento("EQUIPAMENTO-00", 2020)', ''],
    ['T2', 'torno01.RegistrarRotacao(5000);', ''],
    ['T3', 'torno01.RegistrarLeitura(70);', ''],
    ['T4', 'torno01.EnviarParaManutencao();', '']], 0.6, 1.4, 12.1, [0.9, 7.2, 4.0], { tam: 20, rowH: 0.72, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Um teste que não compila também é resposta.', 5.25, 0.85, 29);
  destaqueFinal(s, 'Antes da linha List<Equipamento> equipamentos. Uma por vez. Depois, apaguem.', 6.3, 0.62, 21);
  s.addNotes('RESPOSTAS (não projetar): T1 não compila (CS0144, a classe é abstract). T2 recusa: "Rotação inválida no TORNO-01: 5000 rpm. Use de 0 a 3000." T3 não compila (CS1061, o torno não tem leitura de temperatura). T4 funciona: o TORNO-01 aparece em manutenção, e o total vai a 3; o método veio da Equipamento. Fim: commit "Os tornos entram no cadastro" e git push.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D: o diagrama, versão 3', { placeholder: 'title' });
  await imagem(s, FOLHA('at05_inicio.png'), 0.6, 1.3, 5.6, 4.7, 'O arquivo de início da oficina: a caixa Maquina aparece duas vezes, em cima e embaixo; uma caixa vazia e dois triângulos soltos');
  passos(s, ['A Maquina aparece duas vezes. A de cima vira Equipamento; a de baixo, Prensa', 'Apaguem de cada uma o que não é dela', 'Preencham a Torno', 'Duas linhas da OrdemDeServico mudam', 'Prendam os dois triângulos'], 6.5, 1.3, 6.2, 0.86, 0.96, 18.5);
  destaqueFinal(s, 'Para apagar uma linha da caixa: clique nela e tecle Delete.', 6.2, 0.68, 25);
  s.addNotes('16 min. Digita a Pessoa 1; a Pessoa 2 lê o código em voz alta. RESPOSTAS (não projetar): Equipamento fica com Nome, Status, Ano, o construtor (nome, ano) e três métodos; Prensa, com os três dados da temperatura, o construtor e dois métodos. Os triângulos encostam na Equipamento. Salvem por cima do Diagrama_de_Classes.drawio, exportem o PNG. Commit: "Diagrama de classes, versão 3". Quem não terminar traz na Aula 9.');

  s = novo('ATIVIDADE', OF);
  s.addText('Confiram antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['', 'A gente conferiu'],
    ['V1', 'Prensa e Torno herdam de Equipamento, e a Maquina não existe mais'],
    ['V2', 'T1: o new Equipamento não compila'],
    ['V3', 'Nome, Ano e Status escritos num lugar só, sem aviso CS0108'],
    ['V4', 'Sete equipamentos, cinco prensas e dois tornos na tela'],
    ['V5', 'T2: a rotação 5000 é recusada'],
    ['V6', 'A 105 é do TORNO-02, e a ordem não fala em Prensa nem em Torno'],
    ['V7', 'Os dois triângulos encostam na Equipamento, com {abstract}'],
    ['V8', 'Três commits de hoje, e as duas pessoas digitaram']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 21, rowH: 0.57, negritoCol0: true });
  txt(s, 'Quem não digitou explica.', { x: 0.6, y: 6.55, w: 12.1, h: 0.42, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Comece aos 45 min, pela dupla mais adiantada; cerca de 4 min por dupla. Faça a pergunta a quem não digitou aquela parte. Lista formativa, sem nota: "sim" ou "ainda não" (critério dicotômico, MSEP p. 129-133). Casos de dúvida nos Critérios, seção 5.');

  s = novo('ATIVIDADE', OF);
  s.addText('Terminou ou travou?', { placeholder: 'title' });
  consoleTela(s, TELA('AT06_EstanteDeJogos'), 0.6, 1.4, 12.1, 1.35, 22);
  tresCartoes(s, 0.6, 5.95, 3.05, 1.9, 1.75, [['Terminou: AT06', 'a estante de jogos. Achem o que se repete e criem a base, sem mudar a tela', 'FaGamepad', C.accent3]], 20);
  tresCartoes(s, 6.75, 5.95, 3.05, 1.9, 1.75, [['Travou: AT07', 'o mesmo desafio, com o código para completar', 'FaLifeRing', C.accent2]], 20);
  destaqueFinal(s, 'Quer mais um? Um jogo por assinatura. Quantas linhas antigas mudam?', 5.2, 1.0, 26);
  s.addNotes('AT06, 15 min, individual, para quem tem a AT05 conferida e enviada. RESPOSTAS (não projetar): Titulo, HorasJogadas e Jogar sobem para uma classe Jogo, abstract; com o jogo por assinatura, nenhuma linha das classes antigas muda. A AT07 é indicada pelo docente e substitui o enunciado da AT05; a tela e a conferência são as mesmas.');

  // ===== E6 (46 a 49)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.4, 0.92, 1.07, [['A frase', '“Todo ___ é um ___.” Se for verdade, pode herdar', C.accent1], ['Classe base', 'O que é igual mora nela, uma vez só', C.accent2], ['As duas peças', 'Dois-pontos na classe; base(...) no construtor', C.accent3], ['abstract', 'Serve só de base. Ninguém faz new', C.accent4], ['O triângulo', 'Encosta na base. Sem número', C.accent1]], { tam: 23, tamT: 24, wT: 3.2 });
  s.addNotes('E6 · 16 min · slides 46 a 49. 4 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com: "o torno entrou. Quanto da OrdemDeServico mudou?". Nada.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula e da dupla', { placeholder: 'title' });
  tabela(s, [['A aula: verde, amarelo ou vermelho', 'A dupla: sempre, às vezes ou ainda não'],
    ['1. Sei testar com a frase “todo ___ é um ___”', '4. Digitei a minha parte e expliquei o que fazia'],
    ['2. Sei escrever uma classe derivada, com as duas peças', '5. Li e perguntei, sem tomar o teclado'],
    ['3. Sei explicar para que serve o abstract', '6. Quando a gente discordou, os dois falaram antes de decidir']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 22, rowH: 0.98 });
  destaqueFinal(s, 'E o que você disse que ia mudar: mudou?', 5.75, 1.0, 29);
  s.addNotes('6 min, individual, em silêncio. As frases da dupla são as mesmas de ontem. Recolha as folhas viradas para baixo. Autoavaliação (MSEP p. 129), sem nota. Depois da aula, compare a folha de ontem com a de hoje da mesma pessoa.');

  s = novo('ESCURO', FE);
  secao(s, 'Façam a sua inspeção', 'Aula 9: o supervisor faz o mesmo pedido a todos os equipamentos, e cada um responde do seu jeito.', 'FaClipboardList', '3 min. Mostre o problema: o CalcularSituacao está na Prensa e na Torno, e a lista geral não consegue pedir (CS1061). "Como pedir a mesma coisa a objetos diferentes?" É o polimorfismo e a interface, assunto da Aula 9. Lembre quem ficou com o diagrama para terminar.');

  s = novo('CONTEUDO', FE);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.1, [['Projeto', 'git status diz nothing to commit?', 'FaCheckDouble', C.accent3], ['GitHub', 'saia da conta no navegador e no Windows', 'FaSignOutAlt', C.accent4], ['Papel', 'a folha do semáforo entregue', 'FaFileAlt', C.accent1]], 20);
  destaqueFinal(s, 'As duas pessoas saem, cada uma da sua conta.', 4.1, 1.2, 33);
  destaqueFinal(s, 'Diagrama por terminar? Combinem quem traz na Aula 9.', 5.6, 1.0, 28);
  s.addNotes('3 min. Guia do Git, seção 27: sair no site e tirar a conta guardada no Windows. Confira computador por computador. Depois da aula: registro da dupla (Critérios, seção 9).');

  await b.salvar();
}
// Uma faixa de destaque com largura própria.
function destaqueFinal2(s, texto, x, y, w, h, tam) {
  const azul = s._slideLayout._name === 'ATIVIDADE';
  b.cartao(s, x, y, w, h, azul ? {} : { fill: C.background2, sombra: false });
  txt(s, texto, { x: x + 0.25, y, w: w - 0.5, h, fontSize: tam, bold: true, color: C.text2, valign: 'middle' });
}

montar().catch((e) => { console.error(e); process.exit(1); });
