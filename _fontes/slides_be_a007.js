// Gera a apresentação da Aula 7 de BE (BE-A007): 07_Programacao_Backend/Aula_007/Apresentacao.pptx
// Uso: node slides_be_a007.js
// Empresa, pessoas e dados fictícios. As telas do Visual Studio e do draw.io são reais (25/12/2026) e as do console e do Git são das execuções (codigo_be_a007.py).
// As respostas das atividades e o código da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_007');
const EXECUCOES = path.join(__dirname, 'build', 'be_a007', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a007_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 7: composição, agregação e listas', assunto: 'Programação Back-End — BE-A007',
  rodape: 'BE · Aula 7 — Composição, agregação e listas · Empresa, pessoas e dados são fictícios',
  tipos: ['List', 'Jogador', 'Time', 'Partida', 'Gol', 'Maquina', 'OrdemDeServico', 'Servico', 'Equipe', 'Tecnico', 'Grupo', 'Pessoa', 'Mensagem'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, ler, trecho, AI, FOLHA, TELA } = b;
const GAB = (...p) => ler(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', ...p));
const FONTE = (...p) => ler(path.join(AULA, 'Codigo_Fonte', ...p));
const recuo = (l) => { const n = Math.min(...l.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return l.map((x) => x.slice(n)); };
const metodo = (l, nome) => { const a = l.findIndex((x) => x.includes(nome)); const z = l.findIndex((x, i) => i > a && /^ {8}\}/.test(x)); if (a < 0 || z < 0) throw new Error(nome); return recuo(l.slice(a, z + 1)); };
const lado = (s, t, y, h = 0.45, cor) => txt(s, t, { x: 0.6, y, w: 12.1, h, fontSize: 21, bold: true, color: cor || C.text2, valign: 'middle' });
const rotulo = (s, t, x, y, w, cor) => txt(s, t, { x, y, w, h: 0.42, fontSize: 19, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 7)
  const MC = 'A mochila cheia';
  pres.addSection({ title: MC });
  s = novo('ESCURO', MC);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 7', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Objetos que se juntam', { placeholder: 'title' });
  s.addText('Um time tem jogadores. Uma partida tem gols. E se o todo sumir, as partes continuam?', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Uma oficina, muitos equipamentos', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaCubes', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 25 min · slides 1 a 7. Boas-vindas. A SA1 fechou na aula passada; hoje abre a SA2. A frase para repetir o dia todo: "e se o todo sumir, a parte continua?".');

  s = novo('CONTEUDO', MC);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'A mochila cheia: do vetor para a lista', 'Papel e Visual Studio'],
    ['2', 'E se o todo sumir?', 'Cartas, em grupos de quatro'],
    ['3', 'O time e o elenco', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'A partida e os gols', 'Visual Studio e draw.io'],
    ['5', 'A ordem e a equipe', 'Em dupla: o projeto da oficina e o GitHub'],
    ['', 'Fechamento', 'O semáforo da aula e da dupla']], 0.6, 1.4, 12.1, [0.8, 6.0, 5.3], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, com a capa. E1 25 + E2 20 + E3 24 + E4 30 + E5 32 + E6 80 + E7 14 = 225 min letivos. O intervalo de 15 min fica fora da soma. As duplas são novas e vão até o fim da SA2, mas diga quem é a dupla só depois do intervalo, para ninguém ficar pensando nisso antes da hora.');

  s = novo('CONTEUDO', MC);
  s.addText('A sua folha da SA1', { placeholder: 'title' });
  passos(s, ['Leia em silêncio: um ponto forte e um ajuste em cada critério', 'Compare com a sua autoavaliação', 'Sublinhe um ajuste, só um, para cuidar na SA2', 'Ficou com dúvida? Escreva no verso, e o docente passa na mesa'], 0.6, 1.45, 12.1, 0.84, 1.0, 24);
  destaqueFinal(s, 'A folha é sua. Ninguém precisa mostrar.', 5.65, 1.1, 32);
  s.addNotes('8 min. Entregue uma por uma, virada para baixo, junto com a autoavaliação da Aula 6. Quatro minutos de silêncio. Não comente resultado em voz alta. Quem vai fazer a recuperação paralela já sabe pela folha; combine o prazo ao lado da mesa. Critérios da Aula 7, seção 2.');

  aberturaAtividade(MC, { n: 1, titulo: 'A mochila cheia', formato: 'AT01 · individual · 12 + 15 min', icone: 'FaCode',
    ensinado: ['O limite do vetor', 'A lista que cresce: List', 'Add, Count e foreach'], ferramenta: ['Parte A: papel e, depois, Visual Studio', 'Parte B: Visual Studio', 'Projeto AT01_MochilaCheia'],
    esperado: ['Responder antes de executar', 'Dizer por que a chave não cabe', 'Fazer as quatro trocas'], conduzir: 'a Parte A não vale nota. Passe pelas mesas sem corrigir e conte as mãos no fim.',
    notas: 'AT01: Parte A agora (12 min: papel 7, tela 5); Parte B na próxima etapa (15 min). Diagnóstica (MSEP p. 125). Quem não lembra do vetor mostra isso já na questão 1.' });

  s = novo('ATIVIDADE', MC);
  s.addText('Parte A: leia sem executar', { placeholder: 'title' });
  codigo(s, trecho(FONTE('AT01_MochilaCheia', 'Program.cs'), '// a mochila tem', 'Console.WriteLine($"Itens'), 0.6, 1.4, 7.3, 5.35, 17.5, 'middle');
  passos(s, ['Quantas linhas aparecem? Qual é a última?', 'E se alguém escrever mochila[3] = "Chave";?', 'Onde há o mesmo problema na oficina?'], 8.2, 1.4, 4.5, 1.2, 1.42, 19.5);
  destaqueFinal2(s, 'Sete minutos. No papel.', 8.2, 5.75, 4.5, 1.0, 24);
  s.addNotes('7 min, em silêncio. As questões 1, 2 e 5 do caderno. RESPOSTAS (não projetar): 1) cinco linhas; a última é "Itens: 3"; o erro comum é esquecer o título MOCHILA. 2) O programa para. 5) Nos dois vetores do Program.cs: maquinas e ordens.');

  s = novo('ATIVIDADE', MC);
  s.addText('Agora na tela: ponha a chave', { placeholder: 'title' });
  codigo(s, ['mochila[0] = "Poção";', 'mochila[1] = "Escudo";', 'mochila[2] = "Mapa";', 'mochila[3] = "Chave";   // a sua linha'], 0.6, 1.45, 7.3, 2.15, 20, 'middle');
  passos(s, ['Escreva a linha depois do Mapa', 'Execute e copie o nome do erro', 'Pare com Shift + F5'], 8.2, 1.45, 4.5, 0.62, 0.77, 19.5);
  emLinha(s, 3.9, 2.9, [['Acertou a previsão?', 'Corrija com outra cor, sem apagar', 'FaPencilAlt', C.accent1], ['Que linha você muda', 'para a chave caber?', 'FaWrench', C.accent3], ['E quando chegar', 'o quinto item?', 'FaQuestion', C.accent2]], { tam: 21, tamT: 23 });
  s.addNotes('5 min. RESPOSTAS (não projetar): 3) IndexOutOfRangeException. O programa para antes de mostrar a mochila: a tela fica vazia. 4) A primeira linha: new string[4]. No quinto item, muda de novo. Conte as mãos de cada questão e use a tabela dos Critérios, seção 3, para decidir o que retomar.');

  s = novo('CONTEUDO', MC);
  s.addText('A oficina tem a mesma mochila', { placeholder: 'title' });
  codigo(s, ['Maquina[] maquinas = { prensa02, prensa05, prensa08, prensa11 };'], 0.6, 1.45, 12.1, 0.95, 21, 'middle');
  emLinha(s, 2.75, 3.0, [['Chegou mais uma', 'Que linha você muda?', 'FaIndustry', C.accent1], ['Chegaram dez', 'Você escreve dez nomes entre as chaves?', 'FaTruck', C.accent2], ['Chega às 15 horas', 'O programa já está rodando. E agora?', 'FaClock', C.accent4]], { tam: 21, tamT: 24 });
  destaqueFinal(s, 'O vetor serve quando você sabe quantos são. E quando não sabe?', 6.0, 0.85, 27);
  s.addNotes('3 min. A linha é do cadastro que a turma entregou na Aula 6. Não responda à última pergunta: ela é a próxima etapa. Se alguém disser "um vetor de 100", devolva: "e o que aparece na tela nos 96 lugares vazios?".');

  // ===== E2 (8 a 12)
  const LC = 'A lista que cresce';
  pres.addSection({ title: LC });
  s = novo('CONTEUDO', LC);
  s.addText('O vetor tem lugares contados; a lista cresce', { placeholder: 'title' });
  await imagem(s, AI('vetor_e_lista.png'), 0.6, 1.3, 12.1, 4.6, 'O vetor de três lugares, em que a Chave não cabe, e a lista, em que a Chave entra no fim com Add', { moldura: false });
  destaqueFinal(s, 'Na lista, ninguém diz a posição: o Add põe no fim.', 6.05, 0.8, 28);
  s.addNotes('E2 · 20 min · slides 8 a 12. Os slides 8 a 10 levam 3 min. Aponte a chave nos dois desenhos. A lista também tem posições, de 0 em diante, mas hoje a turma não precisa delas.');

  s = novo('CONTEUDO', LC);
  s.addText('Quatro trocas', { placeholder: 'title' });
  tabela(s, [['', 'No vetor', 'Na lista'],
    ['Nasce', 'new string[3]', 'new List<string>()'],
    ['Entra um item', 'mochila[0] = "Poção";', 'mochila.Add("Poção");'],
    ['Passa por todos', 'for, com o contador i', 'foreach, sem contador'],
    ['Quantos tem', 'mochila.Length', 'mochila.Count']], 0.6, 1.45, 12.1, [3.1, 4.4, 4.6], { tam: 23, rowH: 0.78, negritoCol0: true });
  destaqueFinal(s, 'Entre < e > vai o tipo do que ela guarda: List<string>, List<Maquina>.', 5.75, 1.0, 27);
  s.addNotes('1 min. Só aponte; a turma vai escrever cada uma. List<string> se lê "lista de textos"; List<Maquina>, "lista de máquinas". Se confundirem com a lista fechada da Aula 4 (enum): aquela diz quais valores existem; esta guarda objetos e cresce.');

  s = novo('CONTEUDO', LC);
  s.addText('Leia o foreach em voz alta', { placeholder: 'title' });
  codigo(s, ['foreach (string item in mochila)', '{', '    Console.WriteLine($"- {item}");', '}'], 0.6, 1.45, 12.1, 2.3, 26, 'middle');
  emLinha(s, 3.95, 2.95, [['foreach', 'para cada', 'FaRedo', C.accent1], ['string item', 'texto, que eu chamo de item,', 'FaTag', C.accent2], ['in mochila', 'dentro da mochila', 'FaShoppingBag', C.accent3], ['{ ... }', 'faça isto', 'FaPlay', C.accent4]], { tam: 21, tamT: 24 });
  s.addNotes('1 min. A turma lê junto: "para cada texto, que eu chamo de item, dentro da mochila, faça isto". O nome item é escolha de quem escreve. A cada volta, item é o próximo da lista. Não tem i, não tem colchetes, não tem como passar do fim.');

  s = novo('ATIVIDADE', LC);
  s.addText('Parte B: a mochila que cresce', { placeholder: 'title' });
  passos(s, ['A mochila nasce vazia', 'Poção, Escudo, Mapa e Chave entram com Add', 'O for vira foreach', 'Length vira Count', 'Ponha mais dois itens seus'], 0.6, 1.4, 7.0, 0.76, 0.92, 22);
  consoleTela(s, TELA('AT01_MochilaCheia_solucao'), 7.9, 1.4, 4.8, 3.05, 22);
  txt(s, 'A tela depois do passo 4', { x: 7.9, y: 4.5, w: 4.8, h: 0.4, fontSize: 17, color: C.accent5 });
  destaqueFinal(s, 'No passo 5: em quantos lugares do código você mexeu?', 6.1, 0.75, 27);
  s.addNotes('15 min. Escreva junto no projetor, uma troca por vez; só avance quando a maioria tiver feito. ERROS: List sem parênteses no fim; mochila[0] por costume; Length no lugar de Count (CS1061). RESPOSTAS (não projetar): dois itens a mais, duas linhas Add, e nada mais. No vetor, mexeria também no tamanho e nas posições. List<string> é uma lista de textos; List<Maquina>, de máquinas.');

  s = novo('CONTEUDO', LC);
  s.addText('A posição que não existe continua não existindo', { placeholder: 'title' });
  await imagem(s, AI('vs_lista_cheia.png'), 0.6, 1.35, 8.3, 4.6, 'O Visual Studio parado na linha que pede a posição 4 de uma lista com quatro itens');
  tresCartoes(s, 9.15, 3.55, 1.5, 1.5, 1.3, [['Count = 4', 'posições de 0 a 3', 'FaListOl', C.accent1], ['Pediu a 4', 'o programa parou', 'FaTimes', C.accent4], ['Com foreach', 'isso não acontece', 'FaRedo', C.accent3]], 18);
  destaqueFinal(s, 'Mudou o nome do erro. O engano é o mesmo do vetor.', 6.1, 0.75, 27);
  s.addNotes('2 min. Só mostre: a turma não digita. Captura real de 25/12/2026. No vetor, IndexOutOfRangeException; na lista, ArgumentOutOfRangeException. A posição entre colchetes não é usada hoje; se alguém perguntar, Gabarito, seção 8.');

  // ===== E3 (13 a 17)
  const TS = 'E se o todo sumir?';
  pres.addSection({ title: TS });
  aberturaAtividade(TS, { n: 2, titulo: 'E se o todo sumir?', formato: 'AT02 · grupos de quatro, com cartas · 22 min', icone: 'FaUsers',
    ensinado: ['O todo e as suas partes', 'Partes que somem junto', 'Partes que continuam'], ferramenta: ['Nove cartas e um tabuleiro por grupo', 'Caderno, AT02', 'Sem computador'],
    esperado: ['Responder antes dos outros', 'Dar um motivo', 'Escrever a regra, quando depender dela'], conduzir: 'não diga quantas cartas ficam de cada lado, nem os nomes técnicos antes da correção.',
    notas: 'E3 · 24 min · slides 13 a 17. Forme os grupos em 2 min. Depois: cartas 9, correção 8, nomes 5. Dinâmica de grupo (MSEP p. 121).' });

  s = novo('CONTEUDO', TS);
  s.addText('Uma pergunta só', { placeholder: 'title' });
  destaqueFinal(s, 'E se o todo sumir, a parte continua?', 1.4, 1.2, 38);
  tresCartoes(s, 0.6, 5.95, 2.95, 1.55, 1.35, [['Um caderno e as folhas', 'O caderno pegou fogo. E as folhas?', 'FaBook', C.accent1]], 21);
  tresCartoes(s, 6.75, 5.95, 2.95, 1.55, 1.35, [['Um estojo e as canetas', 'O estojo se perdeu, vazio. E as canetas?', 'FaPencilAlt', C.accent3]], 21);
  destaqueFinal(s, 'Fale sempre da parte: “a folha continua existindo?”', 4.75, 1.0, 28);
  destaqueFinal(s, 'E depois diga por quê.', 5.95, 0.8, 26);
  s.addNotes('Dentro dos 9 min das cartas: 1 min. Use um caderno e um estojo de verdade. RESPOSTAS: as folhas somem junto; as canetas continuam. Estes dois exemplos não estão nas cartas. Peça o motivo logo no primeiro.');

  s = novo('ATIVIDADE', TS);
  s.addText('As cartas na mesa', { placeholder: 'title' });
  await imagem(s, FOLHA('cartas_at02.png'), 0.6, 1.35, 6.5, 4.6, 'As nove cartas, de A a I, cada uma com um todo e as suas partes');
  passos(s, ['Leia a sua carta e responda primeiro', 'O grupo concorda? Ponha no tabuleiro', 'Não concorda? Cada um diz um motivo', 'Não fechou? Escreva a regra que decide'], 7.4, 1.35, 5.3, 1.0, 1.2, 20.5);
  destaqueFinal(s, 'Um minuto por carta. No fim, um grupo explica cada uma.', 6.1, 0.75, 26);
  s.addNotes('9 min de cartas e 8 de correção, uma carta por vez, um grupo por carta. RESPOSTAS (não projetar): somem junto: A casa/cômodos, C partida/gols, E grupo/mensagens, F jogo/fases. Continuam: B time/jogadores, D playlist/músicas, G turma/alunos, H grupo/pessoas. A I depende da regra do jogo. PERGUNTAS QUE AJUDAM: D: "ela sumiu do aplicativo ou só da lista?"; G: "a pergunta é ao contrário: sem a turma, existem os alunos?". O par que vale a aula é E e H: o mesmo grupo de mensagens tem os dois tipos de ligação.');

  s = novo('CONTEUDO', TS);
  s.addText('Cada lado do tabuleiro tem um nome', { placeholder: 'title' });
  await imagem(s, AI('apagou_o_todo.png'), 0.6, 1.25, 12.1, 4.75, 'Agregação: o time acabou e os jogadores continuam. Composição: a partida foi apagada e os gols somem junto', { moldura: false });
  destaqueFinal(s, 'Escreva o nome no tabuleiro e na folha.', 6.1, 0.75, 27);
  s.addNotes('Só depois da correção. 5 min com o próximo. Continua: agregação. Some junto: composição. Um jeito de lembrar: agregar é reunir quem já existe; compor é fazer. O losango vazio e o cheio aparecem de novo depois do intervalo: por enquanto, são só o símbolo de cada lado.');

  s = novo('CONTEUDO', TS);
  s.addText('E a mochila do personagem?', { placeholder: 'title' });
  emLinha(s, 1.45, 3.2, [['No jogo A', 'o personagem cai, e os itens somem', 'FaGhost', C.accent1], ['No jogo B', 'o personagem cai, e os itens ficam no chão', 'FaGamepad', C.accent3]], { tam: 24, tamT: 28 });
  destaqueFinal(s, 'A mesma mochila. Quem decidiu?', 4.95, 0.95, 32);
  destaqueFinal(s, 'Quem faz o programa escolhe a regra e escreve.', 6.1, 0.75, 27);
  s.addNotes('Parte dos 5 min. RESPOSTA: no jogo A é composição; no B, agregação. Pergunte que jogo cada um joga e o que acontece lá. Leve para a oficina: "quem decide se o serviço some com a ordem? O supervisor, e a gente escreve". O tipo não é do todo: é de cada par.');

  // ===== E4 (18 a 25)
  const TE = 'O time e o elenco';
  pres.addSection({ title: TE });
  const TIME = GAB('AT03_TimeDaEscola_solucao', 'Times', 'Time.cs');
  s = novo('CONTEUDO', TE);
  s.addText('A classe que guarda vários tem três peças', { placeholder: 'title' });
  linhas(s, 1.5, 1.15, 1.4, [['O dado', 'Que lista é essa? List<Jogador> Elenco', C.accent1], ['A lista vazia', 'Ela nasce no construtor: new List<Jogador>()', C.accent2], ['O método', 'É por ele que cada um entra: Add', C.accent3]], { tam: 25, tamT: 26, wT: 3.2 });
  destaqueFinal(s, 'Faltou uma? O programa não funciona.', 5.85, 0.95, 30);
  s.addNotes('E4 · 30 min · slides 18 a 25. 3 min. Desenhe 1, 2 e 3 no canto do quadro e deixe até o fim da aula: a turma usa as três peças quatro vezes hoje (Time, Partida, OrdemDeServico e Equipe).');

  aberturaAtividade(TE, { n: 3, titulo: 'O time e o elenco', formato: 'AT03 · individual, junto com o docente · 25 min', icone: 'FaCode',
    ensinado: ['Uma classe que guarda uma lista de fichas', 'As três peças', 'A mesma ficha em duas listas'], ferramenta: ['Visual Studio', 'Projeto AT03_TimeDaEscola', 'Os comentários em Times/Time.cs dizem onde vai cada passo'],
    esperado: ['Escrever as três peças', 'Prever antes de executar', 'Ler a mensagem quando falta uma'], conduzir: 'a classe Jogador está pronta. Escreva junto as peças e deixe as convocações com eles.',
    notas: 'AT03, 25 min: peças 10, programa 8, prever e testar 7. Formativa. História: a escola montou um time, a cidade montou uma seleção, e a Bia foi convocada para as duas.' });

  s = novo('ATIVIDADE', TE);
  s.addText('Passos 1 a 3: as peças do Time', { placeholder: 'title' });
  codigo(s, recuo(TIME.slice(TIME.findIndex((l) => l.includes('public class Time')), TIME.length - 1)), 0.6, 1.35, 8.2, 5.45, 17, 'middle');
  tresCartoes(s, 9.1, 3.6, 1.35, 1.85, 1.6, [['1. O dado', 'uma lista de fichas de Jogador', 'FaListUl', C.accent1], ['2. No construtor', 'a lista nasce vazia', 'FaBoxOpen', C.accent2], ['3. O método', 'recebe a ficha pronta e guarda', 'FaPlus', C.accent3]], 19);
  s.addNotes('10 min. Escreva junto. A classe já vem com o Nome e o construtor; o aluno põe as três linhas das peças. Faça a pergunta na peça 3: "a Bia já existe quando eu chamo Convocar?". Sim: ela chega pronta. O private set impede trocar a lista por outra, de fora.');

  s = novo('ATIVIDADE', TE);
  s.addText('Passos 4 a 6: convoque', { placeholder: 'title' });
  codigo(s, ['// passo 6, dentro do foreach dos times', 'Console.WriteLine($"{time.Nome}: {time.Elenco.Count} no elenco");', '', 'foreach (Jogador jogador in time.Elenco)', '{', '    Console.WriteLine($"- {jogador.Apresentar()}");', '}'], 0.6, 1.35, 12.1, 2.65, 18, 'middle');
  passos(s, ['escola.Convocar(bia); e depois Caio e Lia', 'Seleção: Bia e Nina', 'Um foreach dentro do outro'], 0.6, 4.25, 5.7, 0.76, 0.93, 20);
  consoleTela(s, TELA('AT03_passo6'), 6.6, 4.25, 6.1, 2.62, 16.5);
  s.addNotes('8 min. A primeira convocação é sua; as outras são deles. A Bia entra nas duas listas, com o mesmo objeto. O foreach de fora passa pelos times; o de dentro, pelo elenco daquele time. ERROS: escola.Convocar("Bia") dá CS1503: a lista guarda fichas, e não nomes. foreach em time, e não em time.Elenco, dá CS1579.');

  s = novo('ATIVIDADE', TE);
  s.addText('Passo 7: a Bia se machucou', { placeholder: 'title' });
  codigo(s, ['bia.Machucar();'], 0.6, 1.5, 12.1, 1.2, 32, 'middle');
  destaqueFinal(s, 'Foi no treino da escola. Em quantos times vai aparecer?', 3.0, 1.2, 33);
  tresAoLado(s, 4.55, 1.35, [['Escreva', 'a previsão, no papel', 'FaPencilAlt', C.accent1], ['Levante a mão', 'um time ou dois?', 'FaHandPaper', C.accent2], ['Execute', 'e veja', 'FaPlay', C.accent3]], 21);
  destaqueFinal(s, 'Uma linha só. Por quê?', 6.1, 0.75, 27);
  s.addNotes('3 min. Conte as mãos antes de executar. RESPOSTA (não projetar antes): nos dois. "- Bia (atacante) - com lesão" aparece na escola e na seleção. Muita gente diz "um", porque imagina uma cópia da ficha em cada lista. Não corrija: execute.');

  s = novo('CONTEUDO', TE);
  s.addText('A ficha é uma só', { placeholder: 'title' });
  await imagem(s, AI('mesma_ficha.png'), 0.6, 1.25, 12.1, 4.75, 'Os dois times apontam para a mesma ficha da Bia: mudou aqui, os dois times veem', { moldura: false });
  destaqueFinal(s, 'A lista não guarda uma cópia. Ela aponta para o objeto.', 6.1, 0.75, 28);
  s.addNotes('2 min. É a mesma ideia da Aula 4: a ordem de serviço apontava para a máquina. Compare com a planilha da Aula 1: lá, o nome repetido em duas linhas obrigava a corrigir duas vezes.');

  s = novo('ATIVIDADE', TE);
  s.addText('Passo 8: o time da escola acabou', { placeholder: 'title' });
  codigo(s, ['List<Time> times = new List<Time>();', '// times.Add(escola);', 'times.Add(selecao);'], 0.6, 1.45, 12.1, 1.9, 25, 'middle');
  emLinha(s, 3.65, 2.55, [['Faça', 'ponha // na frente e execute', 'FaCode', C.accent1], ['Olhe', 'a Bia ainda aparece?', 'FaEye', C.accent2], ['Responda', 'agregação ou composição?', 'FaQuestion', C.accent3]], { tam: 22, tamT: 24 });
  destaqueFinal(s, 'Qual carta da dinâmica é igual a esta?', 6.4, 0.55, 23);
  s.addNotes('2 min. RESPOSTAS (não projetar): a Bia continua, na seleção. Então é agregação: o time só reuniu quem já existia. É a carta B. Peça para tirar o // antes de seguir.');

  s = novo('ATIVIDADE', TE);
  s.addText('Passo 9: e sem a peça 2?', { placeholder: 'title' });
  await imagem(s, AI('vs_lista_sem_new.png'), 0.6, 1.35, 8.2, 4.05, 'O Visual Studio parado em Elenco.Add(jogador), com a mensagem Elenco.get retornou null');
  tresCartoes(s, 9.1, 3.6, 1.35, 1.38, 1.22, [['Apague', 'a linha do new, no construtor', 'FaEraser', C.accent4], ['Leia', 'o nome antes de “retornou null”', 'FaSearch', C.accent1], ['Desfaça', 'com Ctrl + Z', 'FaUndo', C.accent3]], 18.5);
  destaqueFinal(s, 'null quer dizer: ninguém criou. A lista não está vazia. Ela não existe.', 5.65, 1.1, 27);
  s.addNotes('2 min. Este erro vai aparecer o resto do ano. A linha amarela é onde o programa parou, e não onde está o defeito. O nome antes de "retornou null" diz quem não foi criado: Elenco. O conserto é no construtor. O Visual Studio já avisava antes de executar: CS8618. Captura real de 25/12/2026.');

  s = novo('ESCURO', TE);
  secao(s, 'Intervalo', 'Quinze minutos. Salve o seu projeto antes de sair.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Enquanto isso: abra o AT04_Campeonato e o arquivo AT04_Campeonato.drawio no computador do projetor e deixe a lista das duplas à mão.');

  // ===== E5 (27 a 34)
  const PG = 'A partida e os gols';
  pres.addSection({ title: PG });
  s = novo('CONTEUDO', PG);
  s.addText('No código, quem faz o new?', { placeholder: 'title' });
  await imagem(s, AI('quem_faz_o_new.png'), 0.6, 1.25, 12.1, 4.75, 'Agregação: Elenco.Add(jogador), o objeto chega pronto. Composição: Gols.Add(new Gol(minuto, autor)), o new fica dentro', { moldura: false });
  destaqueFinal(s, 'Procure a palavra new na linha do Add.', 6.1, 0.75, 29);
  s.addNotes('E5 · 32 min · slides 27 a 34. 2 min. "Qual método recebe a ficha pronta? Qual recebe os dados e fabrica?" Volte à carta C: o gol nasce na partida; ninguém tem um gol no bolso antes do jogo.');

  aberturaAtividade(PG, { n: 4, titulo: 'A partida e os gols', formato: 'AT04 · individual, junto com o docente · 26 min', icone: 'FaCode',
    ensinado: ['A classe que cria as suas partes', 'O losango cheio e o vazio', 'Prender uma ligação no draw.io'], ferramenta: ['Visual Studio, projeto AT04_Campeonato', 'draw.io, arquivo AT04_Campeonato'],
    esperado: ['Fazer as peças 1 e 2 sem ajuda', 'Pôr o new dentro do método', 'Prender três ligações do lado certo'], conduzir: 'conte quantos fazem as peças 1 e 2 sozinhos: é a melhor pista para o desafio.',
    notas: 'AT04, 26 min: Parte A 12 (código), Parte B 14 (diagrama). Entre as duas, 4 min para o losango (slides 31 e 32).' });

  s = novo('ATIVIDADE', PG);
  s.addText('Parte A: o gol nasce dentro', { placeholder: 'title' });
  tresAoLado(s, 1.4, 1.35, [['Peça 1', 'com você: a lista Gols', 'FaListUl', C.accent1], ['Peça 2', 'com você: nasce vazia', 'FaBoxOpen', C.accent2], ['Peça 3', 'é diferente. Veja abaixo', 'FaPlus', C.accent3]], 19.5);
  codigo(s, metodo(GAB('AT04_Campeonato_solucao', 'Partidas', 'Partida.cs'), 'public void RegistrarGol'), 0.6, 3.05, 12.1, 2.2, 20.5, 'middle');
  destaqueFinal(s, 'O método não recebe um gol. Recebe os dados e faz o gol.', 5.55, 1.2, 30);
  s.addNotes('Parte A, 12 min com o próximo slide. Deixe a turma olhar a AT03 e fazer as peças 1 e 2 em Partidas/Partida.cs. RESPOSTA (não projetar): public List<Gol> Gols { get; private set; } e, no construtor, Gols = new List<Gol>();. A classe Gol está pronta e recusa minuto fora de 1 a 120.');

  s = novo('ATIVIDADE', PG);
  s.addText('Registre os três gols e mostre', { placeholder: 'title' });
  consoleTela(s, TELA('AT04_Campeonato_solucao'), 0.6, 1.4, 6.0, 3.35, 23);
  passos(s, ['12 min, Bia; 35 min, Lia; 41 min, Bia', 'Um foreach para mostrar os gols', 'Teste: decisao.RegistrarGol(200, bia);', 'Apague a linha do teste'], 6.9, 1.4, 5.8, 0.76, 0.87, 20);
  destaqueFinal(s, 'No teste, quem recusou: a partida ou o gol?', 5.1, 0.9, 29);
  destaqueFinal(s, 'Compare os dois Add: o que chega nos parênteses? Onde está o new?', 6.15, 0.7, 24);
  s.addNotes('Ainda na Parte A. RESPOSTAS (não projetar): quem recusa é o gol, no construtor dele (ArgumentException). A partida nem precisou conhecer a regra. Na tabela: Time recebe o jogador pronto e o new está no programa; Partida recebe o minuto e o autor, e o new está dentro do RegistrarGol.');

  s = novo('CONTEUDO', PG);
  s.addText('O losango fica do lado de quem guarda a lista', { placeholder: 'title' });
  await imagem(s, AI('onde_fica_o_losango.png'), 0.6, 1.3, 12.1, 3.5, 'A classe que tem a lista fica do lado do losango, e a seta aponta para a parte', { moldura: false });
  tresAoLado(s, 5.0, 1.0, [['Sem losango', 'guarda uma ficha', 'FaArrowRight', C.accent5], ['Vazio', 'agregação', 'FaUnlink', C.accent3], ['Cheio', 'composição', 'FaLink', C.accent1]], 21);
  destaqueFinal(s, 'Vazio: está solto. Cheio: está preso.', 6.2, 0.68, 27);
  s.addNotes('4 min com o próximo slide. A seta é a da Aula 5: sai de quem guarda. A novidade é o losango no começo dela, do lado de quem tem o List<...>. O 0..* quer dizer "nenhum, um ou vários".');

  s = novo('CONTEUDO', PG);
  s.addText('Um grupo de mensagens, duas ligações', { placeholder: 'title' });
  await imagem(s, AI('diagrama_grupo.png'), 0.6, 1.3, 8.6, 3.85, 'Diagrama: Grupo com losango vazio para Pessoa e com losango cheio para Mensagem; Mensagem com seta simples para Pessoa');
  tresCartoes(s, 9.45, 3.25, 1.3, 1.32, 1.18, [['Entrar', 'recebe a pessoa', 'FaUserPlus', C.accent3], ['Enviar', 'cria a mensagem', 'FaComment', C.accent1], ['Uma seta simples', 'cada mensagem tem um autor', 'FaArrowRight', C.accent5]], 17);
  const GRUPO = FONTE('Exemplo_GrupoDaTurma', 'Conversas', 'Grupo.cs').map((l) => l.trim()).filter((l) => l.includes('.Add(')).map((l) => l.replace(/\s+\/\/.*$/, ''));
  codigo(s, GRUPO, 0.6, 5.4, 12.1, 0.98, 20, 'middle');
  txt(s, 'Leia as três ligações em voz alta, da esquerda para a direita.', { x: 0.6, y: 6.45, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Demonstração: execute o Exemplo_GrupoDaTurma e aponte o Entrar e o Enviar, em Conversas/Grupo.cs. São as cartas E e H no mesmo desenho. Leitura: "o grupo tem várias pessoas, e uma pessoa pode estar em vários grupos"; "o grupo tem várias mensagens, e cada mensagem é de um grupo"; "cada mensagem guarda um autor". Se você sair do grupo, continua existindo; se o grupo for apagado, as mensagens vão junto, neste programa.');

  s = novo('ATIVIDADE', PG);
  s.addText('Parte B: prenda as duas pontas', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_02_prender_ponta.png'), 0.6, 1.3, 5.95, 4.1, 'No draw.io, a ponta da ligação sendo solta em cima do nome Jogador');
  await imagem(s, FOLHA('tela_03_prender_losango.png'), 6.75, 1.3, 5.95, 4.1, 'No draw.io, o losango preso no nome Time');
  tresAoLado(s, 5.55, 1.28, [['Clique na linha', 'aparecem as bolinhas azuis', 'FaMousePointer', C.accent1], ['Primeiro a ponta', 'solte no nome Jogador', 'FaArrowRight', C.accent2], ['Depois o losango', 'solte no nome Time', 'FaLink', C.accent3]], 18);
  s.addNotes('Parte B, 14 min com o próximo slide. Faça a primeira no projetor, devagar, dizendo cada gesto. Só solte quando a borda da caixa ficar azul. ERROS: clicar no número, e não na linha; arrastar a linha pelo meio. Ctrl + Z desfaz. Capturas reais de 25/12/2026. Passo a passo: Material Teórico, seção 13.');

  s = novo('ATIVIDADE', PG);
  s.addText('As outras duas são com você', { placeholder: 'title' });
  await imagem(s, FOLHA('at04_inicio.png'), 0.6, 1.3, 6.7, 4.7, 'O arquivo de início: as caixas Time, Jogador, Partida e Gol, e três ligações soltas embaixo');
  passos(s, ['O losango cheio: de quem para quem?', 'A seta simples: quem guarda uma ficha só?', 'Arraste a caixa Gol: a linha vai junto?', 'Salve em BE\\Aula07'], 7.6, 1.3, 5.1, 1.0, 1.23, 20);
  destaqueFinal(s, 'Leia para o colega: “a partida tem vários gols, e cada gol é de uma partida”.', 6.15, 0.72, 23);
  s.addNotes('RESPOSTAS (não projetar): o cheio vai da Partida para o Gol; a seta simples, do Gol para o Jogador (o autor). Leitura do time: "o time tem vários jogadores, e um jogador pode estar em vários times". Quem prendeu ao contrário apaga e copia a peça de Pecas_Ligacoes.drawio. Solução em Gabaritos/drawio.');

  // ===== E6 (35 a 49)
  const OF = 'A oficina, em dupla';
  pres.addSection({ title: OF });
  s = novo('ESCURO', OF);
  secao(s, 'Uma oficina, muitos equipamentos', 'SA2: a Horizonte comprou tornos. O programa precisa receber um equipamento novo sem mexer no que já funciona.', 'FaIndustry', 'E6 · 80 min · slides 35 a 49. A SA2 em 3 min, com o próximo slide. Situação-problema (MSEP p. 116), empresa fictícia. O supervisor quer um painel em que cada equipamento entra com a sua própria inspeção. Hoje: arrumar a casa.');

  s = novo('CONTEUDO', OF);
  s.addText('Seis aulas, um passo por aula', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa2.png'), 0.6, 1.25, 12.1, 4.8, 'As seis aulas da SA2, com a de hoje em destaque: a ordem com vários serviços e a equipe com os técnicos', { moldura: false });
  destaqueFinal(s, 'Os tornos chegam na próxima aula. A casa precisa estar arrumada.', 6.15, 0.72, 26);
  s.addNotes('Parte dos 3 min. Leia só os títulos. A entrega da SA2 é na Aula 12, em dupla. Não prometa datas: elas dependem do calendário oficial (PEN-01).');

  s = novo('CONTEUDO', OF);
  s.addText('Duas pessoas, um repositório', { placeholder: 'title' });
  tabela(s, [['', 'Digita', 'Enquanto isso, a outra pessoa'],
    ['Pessoa 1', 'Parte A: as cinco máquinas\nParte B: a ordem e os serviços', 'lê o caderno, confere e pergunta'],
    ['Pessoa 2', 'Parte C: a equipe e os técnicos\nParte D: o diagrama', 'lê o caderno, confere e pergunta']], 0.6, 1.45, 12.1, [2.0, 5.3, 4.8], { tam: 23, rowH: 1.05, negritoCol0: true });
  tresAoLado(s, 5.0, 1.75, [['Se um errar', 'como o outro avisa?', 'FaComments', C.accent1], ['Se discordarem', 'como vão decidir?', 'FaBalanceScale', C.accent2], ['Escrevam', 'o combinado, no caderno', 'FaPencilAlt', C.accent3]], 21);
  s.addNotes('3 min com o próximo slide. Mostre agora a lista das duplas. Quem não digita trabalha tanto quanto: lê, confere, pergunta. Não toma o teclado. O combinado é escrito na preparação e volta no fechamento. BE-CS03 (PC p. 49); tema Cidadania e Ética (PC p. 28).');

  s = novo('CONTEUDO', OF);
  s.addText('Só começa quem recebeu', { placeholder: 'title' });
  await imagem(s, AI('ciclo_da_dupla.png'), 0.6, 1.3, 12.1, 4.3, 'Pessoa 1: git pull, programe, add e commit, git push. Depois, a Pessoa 2 faz o mesmo ciclo', { moldura: false });
  destaqueFinal(s, 'git pull antes de digitar. git push antes de passar a vez.', 5.8, 1.0, 30);
  s.addNotes('Parte dos 3 min. São dois computadores e um repositório. Se as duas pessoas mexerem ao mesmo tempo, o segundo envio é recusado: git pull --no-edit e git push (Guia do docente, E6).');

  s = novo('CONTEUDO', OF);
  s.addText('Do treino para a oficina', { placeholder: 'title' });
  rotulo(s, 'O que você já fez', 0.6, 1.3, 5.9, C.accent5);
  rotulo(s, 'O que a oficina pede', 6.8, 1.3, 5.9, C.accent5);
  tresCartoes(s, 0.6, 5.9, 1.8, 1.55, 1.35, [['O time e os jogadores', 'AT03', 'FaFutbol', C.accent3], ['A partida e os gols', 'AT04', 'FaFlag', C.accent1]], 22);
  tresCartoes(s, 6.8, 5.9, 1.8, 1.55, 1.35, [['A ordem e os serviços', 'Parte B', 'FaClipboardList', C.accent2], ['A equipe e os técnicos', 'Parte C', 'FaUserCog', C.accent2]], 22);
  destaqueFinal(s, 'Qual treino é igual a cada parte da oficina?', 5.1, 0.95, 31);
  destaqueFinal(s, 'Não responda agora: é a primeira pergunta das Partes B e C.', 6.2, 0.68, 23);
  s.addNotes('2 min com o próximo slide. Não dê a resposta. RESPOSTA (não projetar): a ordem e os serviços são como a partida e os gols (composição); a equipe e os técnicos, como o time e os jogadores (agregação). Peça para deixar a AT03 e a AT04 abertas ao lado.');

  s = novo('CONTEUDO', OF);
  s.addText('A porta dos fundos', { placeholder: 'title' });
  codigo(s, ['// no programa: a ordem 101 está Concluída', 'ordem101.Servicos.Add(new Servico("Pintar a grade", 30));'], 0.6, 1.45, 12.1, 1.45, 21, 'middle');
  tresAoLado(s, 3.2, 1.6, [['Compila?', 'sim', 'FaCheck', C.accent3], ['Executa?', 'sim, e ninguém recusa', 'FaPlay', C.accent2], ['Está certo?', 'não: a ordem já acabou', 'FaTimes', C.accent4]], 22);
  destaqueFinal(s, 'O combinado: o Add da lista de uma classe só aparece dentro dela.', 5.1, 1.0, 28);
  destaqueFinal(s, 'Para conferir: Ctrl + Shift + F e procure por Servicos.Add.', 6.3, 0.6, 22);
  s.addNotes('Parte dos 2 min. A recusa mora no método AdicionarServico, e a linha passou por fora dele. Testado em 25/12/2026: a ordem 101 vai a 85 min. O private set impede trocar a lista, mas não impede pôr coisas nela. As listas do próprio programa (maquinas, ordens, equipes) podem usar Add no Program.cs. Se perguntarem como trancar de vez: Gabarito, seção 8.');

  aberturaAtividade(OF, { n: 5, titulo: 'A ordem e a equipe', formato: 'AT05 · em dupla · 72 min', icone: 'FaUserFriends',
    ensinado: ['Usar as duas ligações no projeto da oficina', 'Atualizar o diagrama', 'Trabalhar a dois no mesmo repositório'], ferramenta: ['Visual Studio e draw.io', 'Terminal e GitHub', 'AT05_BlocosParaCopiar.txt'],
    esperado: ['Decidir antes de programar', 'Fazer os testes, de T1 a T4', 'Três commits, das duas pessoas'], conduzir: 'comece a conferir aos 40 minutos. Pergunte sempre a quem não digitou aquela parte.',
    notas: 'AT05, 72 min: preparação 10, Parte A 8, Parte B 22, Parte C 16, Parte D 16. Quem não começou a Parte B aos 25 min recebe a AT07. Enquanto circula, anote fatos na ficha da dupla (Critérios, seção 6), sem nível.' });

  s = novo('ATIVIDADE', OF);
  s.addText('Preparação: dez minutos', { placeholder: 'title' });
  passos(s, ['Escolham de quem é o cadastro. Empatou? Quem faz aniversário primeiro', 'Pessoa 1: convide, em Settings > Collaborators', 'Pessoa 2: aceite o convite e faça o git clone, na pasta BE', 'As duas: escrevam o combinado da dupla'], 0.6, 1.4, 12.1, 0.78, 0.92, 23);
  terminal(s, ['PS BE> git clone https://github.com/USUARIO-DA-PESSOA-1/cadastro-da-oficina.git'], 0.6, 5.2, 12.1, 0.65, 17);
  destaqueFinal(s, 'Sem conta ou sem internet? Chame já: tem um plano B.', 6.1, 0.72, 26);
  s.addNotes('10 min. É a parte que mais pode atrasar. Guia do Git, seções 25 e 26. Aos 8 min, quem não conseguiu entrar na conta usa o plano B: um computador só, trocando o user.name do repositório para quem digita (Guia do docente, E6). Os dois cadastros têm as mesmas classes, então tanto faz qual continua. O outro fica guardado. Dupla sem projeto: PontoDePartida_Aula6.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A: as cinco máquinas', { placeholder: 'title' });
  tabela(s, [['Máquina', 'Limite', 'Ano', 'Leitura'], ['PRENSA-11', '85 °C', '2021', '85 °C'], ['PRENSA-12', '75 °C', '2023', '75 °C']], 0.6, 1.4, 5.7, [2.1, 1.2, 1.1, 1.3], { tam: 20, rowH: 0.6 });
  passos(s, ['Criem a máquina que falta', 'O vetor maquinas vira uma lista', 'Um Add para cada máquina', 'Colem o Bloco 1 no lugar do for'], 6.6, 1.4, 6.1, 0.7, 0.84, 21);
  destaqueFinal2(s, 'Aparecem cinco máquinas?', 0.6, 3.55, 5.7, 1.05, 25);
  destaqueFinal(s, 'Se chegar mais uma amanhã, quantas linhas vocês escrevem?', 5.1, 1.0, 29);
  destaqueFinal(s, 'Digita a Pessoa 1 · 8 minutos · ainda sem commit', 6.3, 0.6, 22);
  s.addNotes('8 min. É a AT01 de novo. Um fez a prova com a PRENSA-11 e o outro com a PRENSA-12. RESPOSTAS (não projetar): sim, cinco; para mais uma, três linhas: criar, registrar a leitura e o Add. O laço não muda. O bloco é copiado sem o título. Solução em Gabaritos/Codigo/Turno_X e Turno_Y.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B: a ordem e os serviços', { placeholder: 'title' });
  destaqueFinal(s, 'Se a ordem for apagada, os serviços dela continuam?', 1.35, 0.95, 30);
  passos(s, ['Decidam e escrevam: onde vai ficar o new Servico?', 'Criem a classe Servico, com Descricao e Minutos. Menos de 1 minuto: recusa', 'Façam as três peças na OrdemDeServico', 'AdicionarServico recusa se a ordem está Concluída', 'CalcularMinutos soma os minutos, com um foreach'], 0.6, 2.55, 12.1, 0.66, 0.78, 21.5);
  destaqueFinal(s, 'Depois, a Lista de Erros vira a sua lista de tarefas.', 6.5, 0.45, 20);
  s.addNotes('22 min com o próximo slide. Digita a Pessoa 1. Primeiro a decisão, depois o código. RESPOSTAS (não projetar): não continuam; composição; o new fica dentro do AdicionarServico. Depois de mudar o construtor aparecem cinco erros no programa: quatro na criação das ordens e um na linha que mostrava o serviço. Diga antes: "é o que a gente quer". AJUDA: "quem fez o new Gol na AT04?"; "rasgue a ordem 101: alguém ainda vai trocar esse sensor por causa dela?".');

  const TX = TELA('Turno_X');
  s = novo('ATIVIDADE', OF);
  s.addText('Parte B: a tela e os três testes', { placeholder: 'title' });
  consoleTela(s, trecho(TX, 'ORDENS DE SERVIÇO', '104 ').concat(TX[TX.findIndex((l) => l.startsWith('104 ')) + 1]), 0.6, 1.3, 7.7, 3.5, 15);
  tresCartoes(s, 8.55, 4.15, 1.3, 1.2, 1.1, [['T1', 'serviço novo na 101', 'FaVial', C.accent1], ['T2', 'serviço de 0 minuto', 'FaVial', C.accent2], ['T3', 'serviço novo na 104', 'FaVial', C.accent3]], 18.5);
  destaqueFinal(s, 'Escrevam o que esperam. Depois executem. Depois apaguem a linha.', 5.05, 0.75, 25);
  terminal(s, ['PS ...> git commit -m "A ordem tem vários serviços, com o tempo de cada um"'], 0.6, 6.05, 12.1, 0.7, 18);
  s.addNotes('Ainda nos 22 min. A tela é a de quem fez o cartão X; no Y mudam o status e o técnico da 102 e da 103, e a 104 tem 45 min. RESPOSTAS (não projetar): T1 recusa, "A ordem 101 está Concluída. Não dá para adicionar um serviço."; T2 recusa, "Tempo inválido no serviço Limpar o painel: 0 min. Use 1 ou mais."; T3 aceita: a ordem 104 está Em andamento, e a tela passa a mostrar 100 min no cartão X (55 no Y). Os testes vão antes da linha da lista de ordens. No fim: git add ., o commit e o git push. A Pessoa 1 avisa: "enviei".');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C: troca de computador', { placeholder: 'title' });
  terminal(s, ['PS cadastro-da-oficina> git pull'], 0.6, 1.35, 6.2, 0.7, 20);
  destaqueFinal2(s, 'Pessoa 2: primeiro, isto.', 7.05, 1.3, 5.65, 0.8, 24);
  destaqueFinal(s, 'Se a equipe acabar, os técnicos continuam?', 2.3, 0.85, 29);
  tabela(s, [['Técnico', 'Telefone', 'Equipes'], ['Carla Dias', 'ramal 31', 'Manutenção da manhã e Plantão de sábado'], ['Davi Reis', 'ramal 32', 'Manutenção da manhã']], 0.6, 3.4, 12.1, [2.7, 2.2, 7.2], { tam: 21, rowH: 0.52 });
  tresAoLado(s, 5.2, 1.0, [['Criem', 'Tecnico e Equipe', 'FaPlus', C.accent1], ['Troquem', 'por carla.Nome', 'FaExchangeAlt', C.accent2], ['Colem', 'o Bloco 3', 'FaPaste', C.accent3]], 20);
  destaqueFinal(s, 'A Carla mudou de ramal. Em quantos lugares do código vocês mexem?', 6.35, 0.55, 22.5);
  s.addNotes('16 min. Digita a Pessoa 2, no computador dela. É a AT03 de novo. RESPOSTAS (não projetar): continuam; agregação; o método Incluir recebe o técnico pronto. Ramal: um lugar no código, e muda nas duas equipes. T4, carla.Telefone por fora: CS0272, o set é privado. Pergunta da LGPD (Aula 1): por que ramal, e não o celular da pessoa? Guardar só o necessário. Fim: commit "A equipe guarda os seus técnicos" e git push.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D: o diagrama, versão 2', { placeholder: 'title' });
  await imagem(s, FOLHA('at05_inicio.png'), 0.6, 1.3, 7.2, 4.65, 'O arquivo de início da oficina: as caixas da versão 1, três caixas vazias e duas ligações soltas');
  passos(s, ['Preencham as três caixas novas, olhando o código', 'Na OrdemDeServico: quatro mudanças', 'Prendam as duas ligações', 'Salvem em Diagramas e exportem o PNG'], 8.1, 1.3, 4.6, 1.02, 1.21, 19.5);
  destaqueFinal(s, 'Pessoa 1: git pull. Depois, as duas: git shortlog -sn HEAD', 6.15, 0.72, 24);
  s.addNotes('16 min. Digita a Pessoa 2; a Pessoa 1 lê o código em voz alta. RESPOSTAS (não projetar): as quatro mudanças são Servicos: List<Servico>, o construtor sem o serviço, AdicionarServico e CalcularMinutos. O losango cheio fica na OrdemDeServico; o vazio, na Equipe. Quem não terminar traz na Aula 8. Commit: "Diagrama de classes, versão 2". Solução em Gabaritos/drawio.');

  s = novo('ATIVIDADE', OF);
  s.addText('Confiram antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['', 'A gente conferiu'],
    ['V1', 'As cinco máquinas aparecem, e maquinas é uma List'],
    ['V2', 'A ordem 101 mostra dois serviços e 55 min'],
    ['V3', 'T1: a ordem Concluída recusa um serviço novo'],
    ['V4', 'T2: o serviço com 0 minuto é recusado'],
    ['V5', 'A Carla está nas duas equipes e foi criada uma vez só'],
    ['V6', 'Servicos.Add e Tecnicos.Add só aparecem dentro das classes'],
    ['V7', 'O losango cheio está na OrdemDeServico; o vazio, na Equipe'],
    ['V8', 'O git shortlog mostra as duas pessoas']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 21, rowH: 0.57, negritoCol0: true });
  txt(s, 'Quem não digitou explica.', { x: 0.6, y: 6.55, w: 12.1, h: 0.42, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Comece aos 40 min, pela dupla mais adiantada; cerca de 4 min por dupla. Faça a pergunta a quem não digitou aquela parte. Lista formativa, sem nota: "sim" ou "ainda não" (critério dicotômico, MSEP p. 129-133). Casos de dúvida nos Critérios, seção 5.');

  s = novo('ATIVIDADE', OF);
  s.addText('Terminou ou travou?', { placeholder: 'title' });
  await imagem(s, FOLHA('at06_series.png'), 0.6, 1.4, 12.1, 2.65, 'Diagrama: ListaParaAssistir com losango vazio para Serie, e Serie com losango cheio para Episodio');
  tresCartoes(s, 0.6, 5.95, 4.35, 1.5, 1.4, [['Terminou: AT06', 'as séries para assistir. O diagrama está pronto; escreva as classes', 'FaFilm', C.accent3]], 19.5);
  tresCartoes(s, 6.75, 5.95, 4.35, 1.5, 1.4, [['Travou: AT07', 'o mesmo desafio, com o código para completar', 'FaLifeRing', C.accent2]], 19.5);
  destaqueFinal(s, 'Olhem os losangos: qual classe tem o new dentro do método?', 6.05, 0.8, 26);
  s.addNotes('AT06, 15 min, individual, para quem tem a AT05 conferida e enviada. O projeto não compila de propósito. RESPOSTA (não projetar): a Serie, no método que cria o Episodio (losango cheio). A AT07 é indicada pelo docente e substitui o enunciado da AT05; a tela e a conferência são as mesmas.');

  // ===== E7 (50 a 53)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.4, 0.92, 1.07, [['A lista', 'Add põe no fim, Count conta, foreach passa por todos', C.accent1], ['As três peças', 'O dado, a lista vazia e o método', C.accent2], ['Agregação', 'O objeto chega pronto. Losango vazio', C.accent3], ['Composição', 'O new fica dentro. Losango cheio', C.accent1], ['O combinado', 'O Add mora na classe que tem a lista', C.accent4]], { tam: 23, tamT: 24, wT: 3.2 });
  s.addNotes('E7 · 14 min · slides 50 a 53. 3 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com: "e se a ordem 101 for apagada?". Os serviços vão junto. "E a Carla?" Continua.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula e da dupla', { placeholder: 'title' });
  tabela(s, [['A aula: verde, amarelo ou vermelho', 'A dupla: sempre, às vezes ou ainda não'],
    ['1. Sei criar uma lista, pôr itens nela e passar por todos', '4. Digitei a minha parte e expliquei o que fazia'],
    ['2. Sei separar agregação e composição com uma pergunta', '5. Li e perguntei, sem tomar o teclado'],
    ['3. Sei mostrar no código quem faz o new', '6. Quando a gente discordou, os dois falaram antes de decidir']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 22, rowH: 0.98 });
  destaqueFinal(s, 'Cada um na sua folha. Só o docente lê.', 5.75, 1.0, 29);
  s.addNotes('5 min, individual, em silêncio. Recolha as folhas viradas para baixo. Autoavaliação (MSEP p. 129), sem nota. Depois da aula, leia as duas folhas da mesma dupla juntas: histórias muito diferentes pedem uma conversa em separado.');

  s = novo('ESCURO', FE);
  secao(s, 'Os tornos chegaram', 'Aula 8: a prensa tem temperatura, e o torno tem rotação. O que os dois têm em comum?', 'FaCogs', '3 min. Deixe a turma responder por um minuto: nome, ano, limite, status. "E vamos escrever tudo isso duas vezes?" É a herança e a classe abstrata, assunto da Aula 8. No cronograma simulado, ela é no dia seguinte. Lembre quem ficou com o diagrama para terminar.');

  s = novo('CONTEUDO', FE);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.1, [['Projeto', 'git status diz nothing to commit?', 'FaCheckDouble', C.accent3], ['GitHub', 'saia da conta no navegador e no Windows', 'FaSignOutAlt', C.accent4], ['Papel', 'a folha do semáforo entregue', 'FaFileAlt', C.accent1]], 20);
  destaqueFinal(s, 'Hoje cada computador ficou com uma conta aberta.', 4.1, 1.2, 33);
  destaqueFinal(s, 'As duas pessoas saem, cada uma da sua.', 5.6, 1.0, 28);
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
