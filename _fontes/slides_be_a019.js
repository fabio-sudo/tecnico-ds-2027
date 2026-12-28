// Gera a apresentação da Aula 19 de BE (BE-A019): 07_Programacao_Backend/Aula_019/Apresentacao.pptx
// Uso: node slides_be_a019.js
// Empresa, pessoas, times e placares fictícios. As telas do Visual Studio e do Edge e a janela do servidor são reais (28/12/2026).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_019');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a019_slides', exec: path.join(__dirname, 'build', 'be_a019', 'execucoes.json'),
  titulo: 'BE — Aula 19: o projeto e a primeira rota', assunto: 'Programação Back-End — BE-A019',
  rodape: 'BE · Aula 19 — API da oficina · Empresa, pessoas, times e placares são fictícios',
  tipos: ['List', 'Time', 'TimesController', 'ControllerBase', 'ApiController', 'Route', 'HttpGet', 'Equipamento'],
});
const { pres, C, novo, txt, imagem, codigo, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas, aberturaAtividade, secao, AI } = b;
const D = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });
const CTL = fs.readFileSync(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', 'AT04_ApiDoCampeonato', 'Controllers', 'TimesController.cs'), 'utf8').replace(/\r/g, '').replace(/^\uFEFF/, '').split('\n');
const trechoCtl = (de, ate) => { const a = CTL.findIndex((x) => x.includes(de)), z = CTL.findIndex((x, i) => i >= a && x.includes(ate)); if (a < 0 || z < 0) throw new Error(`Sem ${de}..${ate}`); return CTL.slice(a, z + 1); };   // o código projetado é o que foi testado
const semRecuo = (ls) => { const n = Math.min(...ls.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return ls.map((x) => x.slice(n)); };
const perto = (arq, nome, larg = 900, alt = 200) => b.recorte(arq, nome, 0, 0, larg, alt, 1);

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1
  const PR = 'O projeto';
  pres.addSection({ title: PR });
  s = novo('ESCURO', PR);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 19', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O projeto e a primeira rota', { placeholder: 'title' });
  s.addText('A API da oficina começa hoje', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA4 — API de ordens de serviço', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaProjectDiagram', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 20 min · slides 1 a 7. Antes de começar: o modelo "API Web do ASP.NET Core" aparece no Visual Studio? As duplas estão definidas? Todos conseguem entrar no GitHub? Os kits da AT03 estão impressos, um por dupla? A Devolutiva Individual da SA3 está na mão?');

  s = novo('CONTEUDO', PR);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'O projeto e as duplas', 'Conversa'],
    ['2', 'Cada um por si', 'Sozinho, no papel'],
    ['3', 'A tabela de rotas da oficina', 'Em dupla, no papel'],
    ['4', 'O quadro do projeto', 'Em dupla, com cartões'],
    ['', 'Intervalo', ''],
    ['5', 'A primeira rota do campeonato', 'Junto comigo, no computador'],
    ['6', 'A API da oficina nasce', 'Em dupla, no GitHub']], 0.6, 1.35, 12.1, [0.8, 6.3, 5.0], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [5] });
  s.addNotes('Um minuto. E1 20 + E2 20 + E3 40 + E4 20 + E5 45 + E6 65 + E7 15 = 225 min letivos. O intervalo de 15 min fica fora da soma. Diga a frase do dia: "primeiro o combinado, depois o código". Por isso o computador só abre depois do intervalo.');

  s = novo('CONTEUDO', PR);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', '“O Django tem um guia para Windows.” O que falta?', C.accent1], ['Verde', 'A ordem 12 ficou pronta. Que pedido conclui?', C.accent3], ['Laranja', 'Voltou 204. O que aconteceu lá dentro?', C.accent2], ['Cinza', 'Que modelo você escolhe? O que desmarca?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('4 min, com a devolutiva. São as quatro linhas do semáforo da Aula 18. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): a fonte e o "por isso"; PATCH /ordens/12, com a nova situação no corpo; achou a ficha e tirou da lista; ASP.NET Core Vazio, e desmarca o HTTPS (hoje o modelo é outro: avise). Entregue agora a Devolutiva Individual da SA3 a cada pessoa, sem ler em voz alta.');

  s = novo('CONTEUDO', PR);
  s.addText('A Horizonte aprovou. Agora ela quer a API', { placeholder: 'title' });
  emLinha(s, 1.4, 3.1, [['O painel', 'do supervisor, na oficina', 'FaDesktop', C.accent1], ['As páginas', 'que vocês fazem em Front\u2011End', 'FaGlobe', C.accent3], ['O aplicativo', 'dos técnicos, no próximo semestre', 'FaMobileAlt', C.accent2]], { tamT: 27, tam: 23 });
  destaqueFinal(s, 'Os três vão pedir dados à sua API.', 4.95, 1.1, 38);
  frase(s, 'Uma regra ninguém quebra: não se conclui ordem sem técnico e sem data.', 6.3, C.accent2, 25);
  s.addNotes('3 min. Abre a SA4 (BE-SA4, projeto, MSEP p. 118). A Metalúrgica Horizonte é fictícia e a turma a conhece desde Lógica. Pergunte: "quem usa a API nunca vê o nosso código. O que essa pessoa precisa saber?". Guarde a resposta para o slide 11.');

  s = novo('CONTEUDO', PR);
  s.addText('A mesma API, até a Aula 34', { placeholder: 'title' });
  await imagem(s, AI('etapas_da_sa4.png'), 0.6, 1.25, 12.1, 4.0, 'As quatro etapas do projeto: rotas, testes, banco de dados, entrega e apresentação', { moldura: false });
  destaqueFinal(s, 'Hoje: a tabela, o quadro e uma rota no ar.', 5.6, 1.15, 36);
  s.addNotes('2 min. São 16 aulas e quatro entregas. Ninguém precisa entender hoje as palavras das etapas 2 e 3. O que importa: nada é jogado fora. O projeto que nasce hoje é o mesmo que será apresentado. As datas estão no cronograma da turma; o calendário é simulado (PEN-01).');

  s = novo('CONTEUDO', PR);
  s.addText('Como o projeto será avaliado', { placeholder: 'title' });
  tabela(s, [['', 'Com palavras simples'], ['1', 'As rotas respondem o que foi combinado'], ['2', 'A tabela diz a verdade, e dado errado volta com 400'], ['3', 'As regras são cumpridas e têm teste'], ['4', 'O banco nasce do zero, e os dados não somem'], ['5', 'Outra dupla roda a API só lendo o README'], ['6', 'O desenho das classes é igual ao sistema'], ['7', 'Cada parte do código faz uma coisa só'], ['8', 'A dupla se organiza: quadro, prazo e novo plano']], 0.6, 1.3, 12.1, [0.8, 11.3], { tam: 22, rowH: 0.56, negritoCol0: true, destaque: [8] });
  frase(s, 'O 8 começa a contar hoje.', 6.45, C.accent2, 27);
  s.addNotes('4 min. A turma tem direito de saber os critérios desde o começo (MSEP p. 129). É a página 2 do caderno. Leia os oito, sem explicar cada um. Pare no 5: "outra dupla, sem falar com vocês". Pare no 8: é a autogestão, com rubrica de quatro níveis, observada da Aula 19 à 34. A conversão em nota ou menção depende do Regimento (PEN-04): não prometa números.');

  s = novo('CONTEUDO', PR);
  s.addText('A sua dupla do projeto', { placeholder: 'title' });
  emLinha(s, 1.4, 3.1, [['Os dois programam', 'e trocam de lugar a cada aula', 'FaKeyboard', C.accent1], ['Os dois sabem tudo', 'qualquer um explica qualquer parte', 'FaComments', C.accent3], ['Os dois têm o projeto', 'se um faltar, o outro continua', 'FaCopy', C.accent2]], { tamT: 25, tam: 23 });
  destaqueFinal(s, 'Sentem juntos. Escrevam os dois nomes na página 2.', 4.95, 1.15, 33);
  s.addNotes('3 min. As duplas são definidas por você, antes da aula, com o que sabe da SA3 (Guia, seção 1). Número ímpar: um trio, com três papéis. A nota não é da dupla: na Aula 34, cada pessoa é ouvida sozinha. Alguém com o BE-SA3-CR02 ainda não atingido? Essa pessoa será a Pessoa 1 da AT05, com você por perto.');

  // ===== E2
  const CS = 'Cada um por si';
  pres.addSection({ title: CS });
  aberturaAtividade(CS, { n: 1, titulo: 'Cada um por si', formato: 'AT01 · individual, depois em dupla · 20 min', icone: 'FaUser',
    ensinado: ['Lembrar método e endereço', 'Por que é preciso combinar', 'Entra, a API faz, sai'], ferramenta: ['Lápis e papel', 'Caderno, AT01', 'Computador fechado'],
    esperado: ['Três pedidos escritos sozinho', 'A comparação, letra por letra', 'Uma surpresa'], conduzir: 'não corrija ninguém. A diferença entre as respostas é a aula.',
    notas: 'E2 · 20 min · slides 8 a 12. AT01: sozinho 4, comparar 5, a turma 6, explicação 5. Ninguém está errado nesta parte. É um aquecimento da Aula 16 e o motivo da tabela de rotas.' });

  s = novo('ATIVIDADE', CS);
  s.addText('Sozinho e em silêncio', { placeholder: 'title' });
  tabela(s, [['O que a tela precisa', 'Método', 'O endereço', 'O que volta'], ['Ver todos os jogadores', '', '', ''], ['Cadastrar uma partida nova', '', '', ''], ['Ver só as partidas de sábado', '', '', '']], 0.6, 1.4, 12.1, [4.9, 1.8, 3.2, 2.2], { tam: 26, rowH: 0.95, negritoCol0: true });
  destaqueFinal(s, 'Não mostre. Não pergunte. 4 minutos.', 5.6, 1.15, 40);
  s.addNotes('4 min. O silêncio é importante: a graça está na diferença. Perguntaram "é com /api ou sem?": responda "escreva do seu jeito". O endereço começa depois de localhost:5080.');

  s = novo('ATIVIDADE', CS);
  s.addText('Agora, letra por letra', { placeholder: 'title' });
  tresAoLado(s, 1.45, 1.5, [['/jogadores', 'ou /jogador?', 'FaUsers', C.accent1], ['/partidas', 'ou /api/partidas?', 'FaFutbol', C.accent3], ['?dia=sabado', 'ou ?data=sábado?', 'FaCalendarAlt', C.accent2]], 25);
  destaqueFinal(s, 'Uma letra diferente é diferente.', 3.4, 1.15, 40);
  frase(s, 'Quem ficou igual nas três? Levante a mão com a sua dupla.', 5.0, C.accent1, 29);
  frase(s, 'E se um fizesse a tela, e o outro, a API?', 5.8, C.accent2, 29);
  s.addNotes('5 min em dupla e 6 com a turma. Conte as mãos e escreva no quadro: "___ de ___ duplas". Quase sempre é zero ou uma. Peça que três pessoas leiam o endereço que escreveram para as partidas de sábado e anote os três no quadro, um embaixo do outro. As três respostas podem estar certas. Alguém ficou igual nas três? Ótimo: "e com a dupla do lado, também?".');

  s = novo('CONTEUDO', CS);
  s.addText('Os dois trabalharam. Nada funciona', { placeholder: 'title' });
  await imagem(s, AI('combinado.png'), 0.6, 1.15, 12.1, 4.9, 'Cada um por si: a tela pede /ordens, a API responde em /api/verOrdens, e dá 404. Com o combinado: os dois usam /api/ordens, e dá 200', { moldura: false });
  destaqueFinal(s, 'Primeiro o combinado, depois o código.', 6.2, 0.78, 33);
  s.addNotes('2 min. Volte à pergunta do slide 4: quem usa a API precisa saber o combinado. A comparação é o mapa de botões de um jogo: quem fez e quem joga leram o mesmo mapa. O nome técnico do nosso é TABELA DE ROTAS. Rota = método + endereço.');

  s = novo('CONTEUDO', CS);
  s.addText('Entra, a API faz, sai', { placeholder: 'title' });
  await imagem(s, AI('linha_da_tabela.png'), 0.6, 1.15, 12.1, 4.7, 'Abrir uma ordem: entra o equipamento e o problema, no corpo; a API confere, dá o número e guarda; sai 201, ou 400 se falta um dado', { moldura: false });
  destaqueFinal(s, 'E quando dá errado? Também se combina.', 6.05, 0.9, 34);
  s.addNotes('3 min. É a capacidade BE-CT06 (PC p. 48): entrada, processamento e saída. Entra: diga o quê e ONDE. A API faz: comece com um verbo. Sai: dois códigos, um para quando dá certo e outro para quando dá errado. Na prova da Aula 18, a turma escreveu isto DEPOIS de ver a resposta. Hoje escreve ANTES de existir a API.');

  // ===== E3
  const TR = 'A tabela de rotas';
  pres.addSection({ title: TR });
  aberturaAtividade(TR, { n: 2, titulo: 'A tabela de rotas da oficina', formato: 'AT02 · em dupla · 40 min', icone: 'FaTable',
    ensinado: ['Tirar as rotas de uma conversa', 'Definir entrada, trabalho e saída', 'Conferir o trabalho de outra dupla'], ferramenta: ['Caderno, AT02', 'A folha da AT06 da Aula 16', 'O quadro de consulta da Aula 15'],
    esperado: ['Oito rotas, duas já prontas', 'Os códigos do certo e do errado', 'A lista T1 a T5 marcada'], conduzir: 'responda com pergunta: é uma ou são algumas? O que muda na ordem?',
    notas: 'E3 · 40 min · slides 13 a 19. AT02: escrever 25, trocar e conferir 10, fechar a da turma 5. É a parte 1 do BE-SA4-CR02, hoje formativa. Quem fez a AT06 da Aula 16 já tem metade: deixe consultar.' });

  s = novo('ATIVIDADE', TR);
  s.addText('O que o supervisor contou', { placeholder: 'title' });
  tabela(s, [['Ele disse', 'Então ele quer...'], ['“Quero ver todas as máquinas e todas as ordens.”', 'ver'], ['“De manhã, só me interessam as abertas.”', 'ver só algumas'], ['“Clico numa ordem e quero ver ela.”', 'ver uma'], ['“O operador diz a máquina e o problema.”', 'abrir'], ['“Escreveu errado? A gente corrige a ordem inteira.”', 'corrigir'], ['“Terminou: quem consertou, e quando.”', 'concluir'], ['“Aberta por engano tem de sair da lista.”', 'apagar']], 0.6, 1.3, 12.1, [8.9, 3.2], { tam: 23, rowH: 0.6 });
  destaqueFinal(s, 'Cada linha vira um pedido.', 6.2, 0.8, 32);
  s.addNotes('3 min. Peça que alguém leia a fala inteira, na página 4 do caderno. Cubra a segunda coluna com a mão no projetor, ou pergunte antes de mostrar. "O número quem dá é o sistema" está na fala e costuma passar batido: volta na linha de abrir.');

  s = novo('CONTEUDO', TR);
  s.addText('Quatro regras do nosso combinado', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['/api', 'todo endereço começa assim', C.accent1], ['A coisa', 'no plural: equipamentos, ordens', C.accent3], ['Uma ou algumas?', 'uma: o número no caminho. Algumas: filtro depois do “?”', C.accent2], ['O status', 'Aberta, EmAndamento ou Concluida', C.accent5]], { tam: 25, tamT: 25, wT: 3.6 });
  destaqueFinal(s, 'O endereço diz a coisa. O método diz a ação.', 6.05, 0.85, 32);
  s.addNotes('2 min. As duas primeiras linhas da tabela já vêm prontas: leia com a turma. Por que /api? Separa os dados das páginas do site; é costume, e hoje vira regra nossa. Por que Concluida sem acento? É o nome que estará no código, no enum da Aula 4. O acento fica para a tela.');

  s = novo('ATIVIDADE', TR);
  s.addText('Seis linhas para completar', { placeholder: 'title' });
  tabela(s, [['Para...', 'Método e endereço', 'Entra', 'A API faz', 'Sai'], ['ver as ordens', 'GET /api/ordens', 'nada', 'lista todas', '200 e a lista'], ['ver só as abertas', '', '', '', ''], ['ver uma, a 12', '', '', '', ''], ['abrir uma ordem', '', '', '', ''], ['corrigir a 12 inteira', '', '', '', ''], ['concluir a 12', '', '', '', ''], ['apagar a 15', '', '', '', '']], 0.6, 1.35, 12.1, [3.2, 3.2, 1.7, 2.0, 2.0], { tam: 21, rowH: 0.58, negritoCol0: true });
  destaqueFinal(s, '25 minutos. Em “Entra”, digam também onde.', 6.15, 0.82, 32);
  s.addNotes('Deixe projetado. Avise com 10 e com 20 minutos. PERGUNTAS para quem trava: "é uma ou são algumas?"; "o que muda na ordem: tudo ou um pedaço?"; "e se a 12 não existir?"; "o que o supervisor disse sobre concluir?". NÃO dê a linha pronta. A linha que mais dá conversa é a de concluir: o corpo leva status, técnico e data. Respostas aceitas: Gabarito, seção 2.');

  s = novo('ATIVIDADE', TR);
  s.addText('Troquem com outra dupla', { placeholder: 'title' });
  tabela(s, [['', 'Na tabela da outra dupla...'], ['T1', '/api e a coisa, no plural, sem verbo'], ['T2', 'o método combina com a ação'], ['T3', '“Entra” diz o quê e onde'], ['T4', '“A API faz” começa com verbo; concluir cita técnico e data'], ['T5', '“Sai” tem o código, também quando dá errado']], 0.6, 1.4, 12.1, [1.1, 11.0], { tam: 25, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'Falta alguma coisa? Escreva em que linha.', 5.85, 1.0, 35);
  s.addNotes('10 min. Quem confere não corrige: escreve a linha. A outra dupla é que decide e conserta. É o costume da revisão de pull request, da Aula 18 de Lógica. Circule e veja se a T5 está sendo levada a sério: é a que mais passa sem olhar.');

  s = novo('ATIVIDADE', TR);
  s.addText('Duas perguntas de quem vai usar a API', { placeholder: 'title' });
  linhas(s, 1.5, 1.35, 1.6, [['Não há nenhuma aberta', 'sai um erro ou uma lista vazia?', C.accent1], ['Pedi a ordem 99', 'sai um erro ou uma lista vazia?', C.accent2]], { tam: 30, tamT: 27, wT: 4.6 });
  destaqueFinal(s, 'Qual é a diferença entre as duas?', 5.1, 1.2, 38);
  s.addNotes('2 min, antes de mostrar a tabela da turma. RESPOSTAS (não projetar): sem nenhuma aberta, 200 e lista vazia, porque a pergunta foi respondida: "nenhuma". A 99 não existe: 404. Peça que levantem a mão para cada opção antes de explicar.');

  s = novo('CONTEUDO', TR);
  s.addText('A tabela da turma', { placeholder: 'title' });
  tabela(s, [['Para...', 'Método e endereço', 'Entra', 'Sai'], ['ver os equipamentos', 'GET /api/equipamentos', 'nada', '200'], ['ver as ordens', 'GET /api/ordens', 'nada', '200'], ['ver só as abertas', 'GET /api/ordens?status=Aberta', 'o status, no filtro', '200, mesmo vazia'], ['ver a 12', 'GET /api/ordens/12', 'o número, no caminho', '200 ou 404'], ['abrir', 'POST /api/ordens', 'máquina e problema, no corpo', '201 ou 400'], ['corrigir a 12', 'PUT /api/ordens/12', 'número e a ordem inteira', '200, 400 ou 404'], ['concluir a 12', 'PATCH /api/ordens/12', 'número; status, técnico e data', '200, 400 ou 404'], ['apagar a 15', 'DELETE /api/ordens/15', 'o número, no caminho', '204 ou 404']], 0.6, 1.25, 12.1, [2.4, 4.4, 3.35, 1.95], { tam: 17, rowH: 0.53, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Agora a turma inteira usa os mesmos endereços.', 6.25, 0.75, 31);
  s.addNotes('5 min. SÓ PROJETE DEPOIS da conferência entre as duplas. Cada dupla corrige a sua com outra cor. Outra solução boa apareceu? Reconheça em voz alta e explique: "também funciona, mas combinado é combinado". A coluna "A API faz" está no Gabarito, seção 2. Esta tabela é a da Etapa 1 inteira: Aulas 19 a 22.');

  // ===== E4
  const QD = 'O quadro do projeto';
  pres.addSection({ title: QD });
  aberturaAtividade(QD, { n: 3, titulo: 'O quadro do projeto', formato: 'AT03 · em dupla · 20 min', icone: 'FaColumns',
    ensinado: ['Pôr tarefas em ordem', 'Dizer quando está pronto', 'Dividir sem atropelar'], ferramenta: ['Kit: 12 cartões e 3 títulos', 'Tesoura', 'A tabela de rotas'],
    esperado: ['Doze cartões em ordem', 'Três “pronto quando” escritos', 'Um cartão com nome para cada um'], conduzir: 'não arrume o quadro deles. Pergunte: dá para fazer este sem aquele?',
    notas: 'E4 · 20 min · slides 20 a 26. AT03: explicação 4, arrumar 9, calendário 4, conferência 3. É a primeira observação da autogestão, o BE-SA4-CR08 (Critérios, seção 4).' });

  s = novo('CONTEUDO', QD);
  s.addText('Missões: a fazer, fazendo, feito', { placeholder: 'title' });
  await imagem(s, AI('quadro.png'), 0.6, 1.1, 7.9, 5.6, 'O quadro com três colunas: a fazer, fazendo e feito', { moldura: false });
  tresCartoes(s, 8.8, 3.9, 1.25, 1.82, 1.62, [['Um por pessoa', 'em FAZENDO', 'FaUser', C.accent2], ['Outro confere', 'quem fez não confere', 'FaCheckDouble', C.accent3], ['O quadro mostra', 'o atraso, cedo', 'FaClock', C.accent1]], 21);
  s.addNotes('2 min. O nome mais usado é kanban. Compare com a lista de missões de um jogo. Pergunte: "por que só um cartão por pessoa?". Quem começa cinco coisas não termina nenhuma. O quadro não está na ementa: é meio para a capacidade BE-CS01, autogestão (PC p. 49).');

  s = novo('ATIVIDADE', QD);
  s.addText('Pronto quando...', { placeholder: 'title' });
  tabela(s, [['Fraco', 'Bom'], ['Pronto quando funcionar', 'Pronto quando /api/times volta 200 e os quatro times'], ['Pronto quando a busca estiver boa', 'Pronto quando o time 2 aparece, e o 99 dá 404']], 0.6, 1.4, 12.1, [4.6, 7.5], { tam: 26, rowH: 1.0 });
  destaqueFinal(s, 'Outra pessoa consegue conferir só olhando?', 5.3, 1.2, 36);
  s.addNotes('2 min. Os exemplos são do campeonato, de propósito: os três cartões em branco são da oficina (GET da 12, POST e DELETE). A pista está na coluna "Sai" da tabela de rotas.');

  s = novo('ATIVIDADE', QD);
  s.addText('Arrumem os doze cartões', { placeholder: 'title' });
  await imagem(s, D('kit_cartoes.png'), 0.6, 1.3, 6.6, 4.5, 'A folha com os doze cartões do projeto', { topo: true });
  tresCartoes(s, 7.5, 5.2, 1.3, 1.5, 1.34, [['O que vem primeiro?', 'este precisa de outro pronto?', 'FaSortAmountDown', C.accent1], ['Completem três', '“pronto quando...”', 'FaPencilAlt', C.accent2], ['Peguem os dois de cima', 'um nome em cada', 'FaHandPaper', C.accent3]], 21);
  destaqueFinal(s, '9 minutos, com tesoura e conversa.', 6.0, 0.9, 34);
  s.addNotes('9 min. Os cartões saem fora de ordem na folha. RESPOSTA (não projetar): os dois primeiros são "O projeto no GitHub" e "GET /api/equipamentos". Há mais de uma ordem boa: buscar por número e filtrar podem trocar. O que não pode: concluir antes de listar; coleção de pedidos antes das rotas; banco antes de haver ordem. Cartões que ninguém entende ainda (banco de memória, documentação): vão para baixo, e é uma boa resposta.');

  s = novo('CONTEUDO', QD);
  s.addText('O calendário do projeto', { placeholder: 'title' });
  tabela(s, [['Aula', 'Os cartões'], ['19 — hoje', 'O projeto no GitHub · GET /api/equipamentos'], ['20', 'GET /api/ordens · a 12 · só as abertas'], ['21', 'POST /api/ordens'], ['22', 'PUT e PATCH · DELETE'], ['23', 'As regras num lugar só'], ['24', 'As ordens num banco de memória'], ['25 — Etapa 1', 'A coleção de pedidos · a documentação']], 0.6, 1.3, 12.1, [2.8, 9.3], { tam: 23, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Escrevam a aula em cada cartão.', 6.2, 0.8, 33);
  s.addNotes('4 min. SÓ PROJETE DEPOIS que arrumaram. Compare: "quem pôs diferente? Por quê?". A coleção de pedidos é a atividade não presencial BE-NP2b, entre as Aulas 22 e 25. A ordem das aulas é a do plano de ensino. O quadro da mesa vira o arquivo QUADRO.md depois do intervalo: não joguem os cartões fora.');

  s = novo('ATIVIDADE', QD);
  s.addText('E se um cartão atrasar?', { placeholder: 'title' });
  emLinha(s, 1.45, 3.1, [['Trocar quem faz', 'ou fazer juntos', 'FaExchangeAlt', C.accent1], ['Trocar a ordem', 'o que dá para adiantar?', 'FaSort', C.accent3], ['Pedir ajuda', 'antes da última hora', 'FaLifeRing', C.accent2]], { tamT: 28, tam: 25 });
  destaqueFinal(s, 'Replanejar é parte do plano. Esconder é que não.', 5.0, 1.15, 34);
  s.addNotes('Conferência, 3 min. Cada dupla mostra os dois cartões que foram para FAZENDO, com nome. É o que a rubrica de autogestão valoriza: replanejar às claras. Quem atrasa e avisa está em nível melhor do que quem atrasa e disfarça. Anote na ficha quem dividiu e quem deixou tudo com uma pessoa só.');

  s = novo('ESCURO', QD);
  secao(s, 'Intervalo', 'Na volta, o combinado vira código.', 'FaCoffee', 'Intervalo de 15 min, não letivo. Prepare o Visual Studio na tela "Criar um projeto". Copie as pastas AT04_ParaCopiar e AT05_ParaCopiar para as máquinas. Separe a AT07 para quem você decidiu apoiar. O Material Teórico pode ser distribuído agora.');

  // ===== E5
  const RT = 'A primeira rota';
  pres.addSection({ title: RT });
  aberturaAtividade(RT, { n: 4, titulo: 'A primeira rota do campeonato', formato: 'AT04 · cada um no seu computador · 45 min', icone: 'FaLaptopCode',
    ensinado: ['Criar um projeto de API', 'O que é um controller', 'Que linhas formam o endereço'], ferramenta: ['Visual Studio 2026', 'Pasta AT04_ParaCopiar', 'Navegador'],
    esperado: ['/api/times em JSON', '/api/times/lider, feito pela pessoa', 'O palpite antes do teste'], conduzir: 'faça uma parte, pare, e só então a turma faz. Todos com a lista antes do líder.',
    notas: 'E5 · 45 min · slides 27 a 38. AT04: criar 10, olhar e limpar 6, a classe e o controller 16, a sua rota 8, conferência 5. Apoio: AT07, no lugar das Partes C e D. Quem terminar: AT06.' });

  s = novo('CONTEUDO', RT);
  s.addText('Uma coisa, um controller', { placeholder: 'title' });
  await imagem(s, AI('uma_coisa_um_controller.png'), 0.6, 1.1, 12.1, 5.65, 'De um lado, todas as rotas no Program.cs. Do outro, um controller para times, um para partidas e um para jogadores', { moldura: false });
  s.addNotes('3 min, ainda dentro da Parte A. Na Aula 17, cada rota era uma linha no Program.cs. Com três, ótimo. Com oito, e com conferências, vira uma mochila sem bolso. Controller é a classe que atende os pedidos de UMA coisa. Não é o controle do videogame. Pergunte: "a API da oficina vai ter quantos?". RESPOSTA (não projetar): dois, EquipamentosController e OrdensController.');

  s = novo('CONTEUDO', RT);
  s.addText('Outro modelo: API Web do ASP.NET Core', { placeholder: 'title' });
  await imagem(s, AI('vs_criar_modelo.png'), 0.6, 1.3, 7.4, 5.4, 'A janela Criar um novo projeto, com três marcas: pesquisa, API Web do ASP.NET Core e Próximo', { topo: true });
  tresCartoes(s, 8.3, 4.4, 1.3, 1.62, 1.44, [['1. Pesquise', 'API Web', 'FaSearch', C.accent1], ['2. Leia o nome', 'o vizinho é (native AOT)', 'FaCheck', C.accent2], ['3. Próximo', 'nome: ApiDoCampeonato', 'FaArrowRight', C.accent3]], 21);
  s.addNotes('AO VIVO. O vizinho "ASP.NET Core API Web (native AOT)" é outro modelo e não tem controllers: é o engano mais comum. Na tela do nome: ApiDoCampeonato, pasta BE\\Aula19 e a caixa "mesmo diretório" marcada, como na Aula 17. Não aparece na lista? Clique em "Limpar tudo" nos filtros. Não existe naquela máquina? Plano B, seção 1.');

  s = novo('CONTEUDO', RT);
  s.addText('Três caixas para conferir', { placeholder: 'title' });
  await imagem(s, AI('vs_criar_opcoes.png'), 0.6, 1.3, 6.4, 5.35, 'A janela Informações adicionais: HTTPS desmarcado, OpenAPI desmarcado, Usar controles marcado', { topo: true });
  tresCartoes(s, 7.3, 5.4, 1.3, 1.62, 1.44, [['1. HTTPS: desmarque', 'como na Aula 17', 'FaLockOpen', C.accent4], ['2. OpenAPI: desmarque', 'é da Aula 25', 'FaFileAlt', C.accent4], ['3. Usar controles: marcada', 'são os controllers', 'FaCheckSquare', C.accent3]], 21);
  s.addNotes('AO VIVO, e espere todos chegarem nesta tela. "Usar controles" é a tradução do Visual Studio para controllers. Sem ela, o modelo põe as rotas no Program.cs, e a pasta Controllers não aparece. OpenAPI marcada pede um pacote: sem internet, o projeto não compila. Esqueceu uma caixa? É mais rápido criar de novo.');

  s = novo('CONTEUDO', RT);
  s.addText('Ligou, e o navegador não abriu', { placeholder: 'title' });
  await imagem(s, await perto(AI('janela_do_servidor.png'), 'servidor.png', 760, 216), 0.6, 1.4, 6.3, 1.9, 'A janela do servidor com Now listening on: http://localhost:5080', { topo: true });
  await imagem(s, await perto(AI('nav_previsao.png'), 'previsao.png', 660, 220), 7.1, 1.4, 5.6, 1.9, 'O navegador em localhost:5080/weatherforecast com uma lista em JSON', { topo: true });
  tresAoLado(s, 3.55, 1.3, [['Está certo', 'este modelo não abre', 'FaCheck', C.accent3], ['Ache a porta', 'na janela preta', 'FaDoorOpen', C.accent1], ['/weatherforecast', 'a previsão do tempo', 'FaCloudSun', C.accent2]], 21);
  frase(s, 'localhost, dois-pontos, a sua porta, /weatherforecast', 5.05, C.accent1, 27);
  destaqueFinal(s, 'Funcionou? Agora apague o exemplo.', 5.8, 1.05, 36);
  s.addNotes('AO VIVO, Parte B, 6 min. Ctrl + F5, com todos ao mesmo tempo. Neste modelo, o navegador não abre: a pessoa escreve o endereço. Os números da previsão são sorteados, e cada tela mostra uma lista diferente. Depois: fechar a janela preta e apagar DOIS arquivos, WeatherForecast.cs e Controllers\\WeatherForecastController.cs. Apagou só um? Erro CS0246 em WeatherForecast: falta apagar o outro.');

  s = novo('ATIVIDADE', RT);
  s.addText('Duas pastas, dois arquivos', { placeholder: 'title' });
  tabela(s, [['A pasta', 'O arquivo', 'O que guarda'], ['Modelos', 'Time.cs', 'os dados de um time'], ['Controllers', 'TimesController.cs', 'quem atende os pedidos']], 0.6, 1.4, 12.1, [3.0, 4.2, 4.9], { tam: 26, rowH: 0.8, negritoCol0: true, monoCol: 1 });
  tresAoLado(s, 4.1, 1.35, [['Modelos', 'crie a pasta', 'FaFolderPlus', C.accent1], ['Time.cs', 'copie pronto', 'FaCopy', C.accent3], ['TimesController', 'Adicionar, Classe', 'FaPlus', C.accent2]], 22);
  destaqueFinal(s, 'Time.cs: já viu uma classe assim?', 5.8, 1.05, 36);
  s.addNotes('Parte C, 16 min com os dois próximos slides. Botão direito no PROJETO, Adicionar, Nova Pasta. Botão direito em Controllers, Adicionar, Classe. Não use "Controlador...": abre um assistente que não ajuda hoje. O Time.cs é a classe da Aula 2, com construtor. O Visual Studio cria a classe nova sem public: por isso o caderno manda apagar tudo e escrever.');

  s = novo('CONTEUDO', RT);
  s.addText('O controller inteiro', { placeholder: 'title' });
  codigo(s, semRecuo(trechoCtl('[ApiController]', 'ControllerBase')).concat(['{', '    // a lista do arquivo Times.txt', ''], semRecuo(trechoCtl('[HttpGet]', '}')).map((x) => '    ' + x), ['}']), 0.6, 1.3, 12.1, 4.6, 20, 'middle');
  destaqueFinal(s, 'Antes de ligar: em que endereço vai aparecer?', 6.1, 0.85, 34);
  s.addNotes('Digite AO VIVO, devagar, e a turma acompanha. Em cima vão os dois using e o namespace, que estão no caderno. A lista é colada no lugar do comentário. Pare antes de ligar e ouça os palpites. RESPOSTA (não projetar): /api/times. Quem disser "/api/Listar" deu a melhor resposta errada do dia: o nome do método não entra no endereço.');

  s = novo('CONTEUDO', RT);
  s.addText('O controller por partes', { placeholder: 'title' });
  await imagem(s, AI('controller_por_partes.png'), 0.6, 1.05, 12.1, 5.75, 'O controller com seis marcas: ApiController, Route, o nome da classe, os dados, HttpGet e return', { moldura: false });
  s.addNotes('3 min. Uma marca por vez; a turma liga os números na tabela do item 7 do caderno. O que está entre colchetes é uma etiqueta que o framework lê (atributo). : ControllerBase é herança, da Aula 6: a classe ganha pronto o que todo controller precisa. O número 4 é provisório: as Aulas 21 e 24 resolvem onde guardar.');

  s = novo('CONTEUDO', RT);
  s.addText('A lista do C# chegou ao navegador', { placeholder: 'title' });
  await imagem(s, await perto(AI('nav_times.png'), 'times.png', 1125, 215), 0.6, 1.4, 12.1, 2.6, 'O navegador em localhost:5080/api/times com os quatro times em JSON', { topo: true });
  destaqueFinal(s, 'Quem achou o seu controller?', 4.35, 1.15, 40);
  frase(s, 'Você não escreveu nada no Program.cs. Abra e procure a linha.', 5.85, C.accent2, 27);
  s.addNotes('2 min, depois que a maioria testou. RESPOSTA (não projetar): app.MapControllers(). Ela procura todos os controllers do projeto. Deu 404? Classe sem public ou endereço diferente: Material Teórico, seção 10. Todos com a lista na tela antes de seguir para o líder.');

  s = novo('ATIVIDADE', RT);
  s.addText('A sua rota: quem lidera?', { placeholder: 'title' });
  codigo(s, ['[HttpGet("________")]', 'public Time Lider()', '{', '    return times.________________(time => time.Pontos).First();', '}'], 0.6, 1.4, 12.1, 3.0, 21, 'middle');
  destaqueFinal(s, 'GET /api/times/lider devolve um time só.', 4.75, 1.15, 36);
  frase(s, 'Lembre da Aula 10: do maior para o menor, e pega o primeiro.', 6.2, C.accent2, 26);
  s.addNotes('Parte D, 8 min, individual. RESPOSTAS (não projetar): lider; OrderByDescending. Resultado com os times do arquivo: Laranja, 9 pontos. ERROS que ensinam: "/lider" com barra: o endereço vira /lider; "api/times/lider": fica repetido; OrderBy: volta o Roxo, que tem 1. Quem terminar: o arquivo .http e a AT06.');

  s = novo('CONTEUDO', RT);
  s.addText('O endereço é uma soma', { placeholder: 'title' });
  await imagem(s, AI('endereco_montado.png'), 0.6, 1.3, 12.1, 3.75, 'Route api/times, na classe, mais HttpGet lider, no método, formam GET /api/times/lider', { moldura: false });
  destaqueFinal(s, 'E [HttpGet("empates")] no PartidasController?', 5.45, 1.2, 34);
  s.addNotes('Conferência, 3 min. RESPOSTA (não projetar): /api/partidas/empates. O pedaço vai sem barra no começo e sem repetir o endereço da classe. O nome do método (Listar, Lider) não aparece: é para quem lê o código.');

  s = novo('CONTEUDO', RT);
  s.addText('Do pedido ao seu método', { placeholder: 'title' });
  await imagem(s, AI('do_pedido_ao_metodo.png'), 0.6, 1.25, 12.1, 4.1, 'O pedido chega, o MapControllers procura, a classe é achada pelo endereço, o método procura o time, a resposta sai em JSON', { moldura: false });
  destaqueFinal(s, 'Em que passo nasce o 404 de /api/time?', 5.65, 1.1, 36);
  s.addNotes('2 min. RESPOSTA (não projetar): no 2, quando o MapControllers não acha ninguém com esse endereço. É a mesma figura da Aula 17, com a classe no meio. Fechem as janelas pretas: agora o projeto é outro.');

  // ===== E6
  const OF = 'A API da oficina';
  pres.addSection({ title: OF });
  aberturaAtividade(OF, { n: 5, titulo: 'A API da oficina nasce', formato: 'AT05 · em dupla · 65 min', icone: 'FaIndustry',
    ensinado: ['Fazer a rota que está na tabela', 'Pôr o projeto da dupla no GitHub', 'Rodar o projeto só com o README'], ferramenta: ['Visual Studio, Terminal e GitHub', 'Pasta AT05_ParaCopiar', 'Tabela de rotas e quadro'],
    esperado: ['/api/equipamentos nos dois computadores', 'ROTAS.md, QUADRO.md e README.md', 'Um commit de cada pessoa'], conduzir: 'na Parte C, quem criou não põe a mão. O silêncio mostra o que falta no README.',
    notas: 'E6 · 65 min · slides 39 a 48. AT05: combinar 3, Parte A 22, Parte B 14, Parte C 12, Parte D 6, conferência 8. É a primeira peça do portfólio da SA4. Avise os tempos em voz alta: quem fica na Parte A depois de 25 minutos recebe ajuda sua.' });

  s = novo('CONTEUDO', OF);
  s.addText('Um projeto, dois computadores', { placeholder: 'title' });
  await imagem(s, AI('projeto_da_dupla.png'), 0.6, 1.15, 12.1, 4.5, 'A Pessoa 1 cria e faz push. A Pessoa 2 faz clone, executa e faz push. A Pessoa 1 faz pull', { moldura: false });
  destaqueFinal(s, 'Quem é a Pessoa 1 hoje? Na Aula 20, trocam.', 5.95, 0.95, 34);
  s.addNotes('3 min. Os comandos são os das Aulas 15 a 19 de Lógica. Trio: a terceira pessoa clona também e cuida do QUADRO.md. Alguém sem conta no GitHub (PEN-10)? Essa pessoa trabalha hoje no computador da dupla, com o próprio nome no commit, e a conta dela fica combinada até a Aula 20: Plano B, seção 3.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A: um digita, o outro dita', { placeholder: 'title' });
  passos(s, ['Projeto ApiDaOficina, com as mesmas três caixas', 'Apaguem a previsão do tempo', 'Modelos: a classe Equipamento, com quatro dados', 'Controllers: EquipamentosController e a lista', 'Testem o endereço que está na tabela de rotas'], 0.6, 1.35, 12.1, 0.8, 0.92, 26);
  destaqueFinal(s, 'Que dados tem uma máquina? A lista conta.', 6.1, 0.85, 34);
  s.addNotes('22 min, um computador. A classe não vem pronta: eles olham new Equipamento(1, "PRENSA-02", "Prensa", 2015) e descobrem. RESPOSTA (não projetar): Id int, Nome string, Tipo string, Ano int. A pasta é BE, e não BE\\Aula19: o projeto vive até a Aula 34. O erro mais provável é o CS0050: a classe nova ficou sem public. Ótimo erro: a dica está na mensagem.');

  s = novo('CONTEUDO', OF);
  s.addText('Onde fica cada coisa', { placeholder: 'title' });
  await imagem(s, AI('pastas.png'), 0.6, 1.05, 12.1, 5.75, 'A pasta ApiDaOficina: Controllers, Modelos, Properties, Program.cs, os pedidos guardados e os papéis do projeto', { moldura: false });
  s.addNotes('Deixe projetado durante a Parte A. Compare com a pasta do campeonato: é a mesma arrumação. Os três papéis entram na Parte B. Nome de projeto, de pasta e de classe sem espaço e sem acento.');

  s = novo('ATIVIDADE', OF);
  s.addText('Travou? O que a mensagem diz?', { placeholder: 'title' });
  tabela(s, [['O que aparece', 'Onde olhar'], ['404', 'a classe é public? O endereço é igual?'], ['CS0050', 'a classe Equipamento é public?'], ['CS0246 em Equipamento', 'falta um using. De que pasta?'], ['CS0246 em HttpGet', 'falta o outro using'], ['... an attribute route', 'cadê o [Route] da classe?'], ['address already in use', 'há outra janela preta aberta?']], 0.6, 1.35, 12.1, [5.7, 6.4], { tam: 24, rowH: 0.64, monoCol: 0 });
  destaqueFinal(s, 'Material Teórico, seção 10. Depois, a outra dupla.', 6.05, 0.9, 32);
  s.addNotes('Projete se muita gente travar ao mesmo tempo. Todas estas mensagens foram provocadas e testadas. O campeonato ainda ligado na mesma porta não acontece, porque as portas são sorteadas; duas janelas do MESMO projeto, sim.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B: cada um com um cartão', { placeholder: 'title' });
  tabela(s, [['Pessoa 1 — O projeto no GitHub', 'Pessoa 2 — Os papéis do projeto'], ['README.md: a porta e os nomes', 'ROTAS.md: a tabela da turma'], ['git init, gitignore, commit', 'QUADRO.md: quem e “pronto quando”'], ['Repositório api-da-oficina, privado', 'Os cartões de hoje em “Fazendo”'], ['push e convite', 'Aceitar o convite']], 0.6, 1.35, 12.1, [6.05, 6.05], { tam: 24, rowH: 0.76 });
  destaqueFinal(s, 'Dois computadores, ao mesmo tempo. 14 minutos.', 5.55, 1.15, 34);
  s.addNotes('14 min. É aqui que a divisão aparece. Observe para o CR08: os dois estão trabalhando? Privado: o repositório é da dupla. Convite: Guia do Git, seção 26. O convite chega por e-mail e também aparece no site. A Pessoa 2 trabalha nos arquivos .md fora do projeto: só copia depois do clone.');

  s = novo('ATIVIDADE', OF);
  s.addText('A primeira versão vai para o GitHub', { placeholder: 'title' });
  terminal(s, ['git init', 'dotnet new gitignore', 'git add .', 'git status', 'git commit -m "Primeira rota: GET /api/equipamentos"', 'git remote add origin https://github.com/SEU-USUARIO/api-da-oficina.git', 'git branch -M main', 'git push -u origin main'], 0.6, 1.3, 12.1, 4.3, 19);
  destaqueFinal(s, 'bin e obj apareceram no git status? Pare aí.', 5.85, 1.0, 35);
  s.addNotes('Na pasta que tem o .csproj. O gitignore vem ANTES do add. O repositório é criado vazio no site, sem README, sem gitignore. bin e obj apareceram: faltou o gitignore; crie, faça git rm -r --cached bin obj e git add de novo. Pediu nome e e-mail? Configure só neste projeto, como na Aula 1.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C: só o README pode ajudar', { placeholder: 'title' });
  tresAoLado(s, 1.45, 1.5, [['Pessoa 2', 'clona, lê e executa', 'FaDownload', C.accent2], ['Pessoa 1', 'olha, e não põe a mão', 'FaHandPaper', C.accent1], ['O que faltou?', 'vira texto no README', 'FaPencilAlt', C.accent3]], 24);
  terminal(s, ['git clone https://github.com/SEU-USUARIO/api-da-oficina.git'], 0.6, 3.3, 12.1, 0.95, 21);
  destaqueFinal(s, 'Na Aula 34, quem vai fazer isto é outra dupla.', 4.6, 1.15, 36);
  frase(s, 'Depois: copiar ROTAS e QUADRO, commit e push. A Pessoa 1 faz pull.', 6.1, C.accent2, 25);
  s.addNotes('12 min. É um ensaio do BE-SA4-CR05. "Na minha máquina funciona" não vale. A porta é a mesma nos dois computadores, porque o launchSettings.json vai junto. Erro 404 no clone: o convite não foi aceito, ou a conta aberta no computador é outra (Guia do Git, seções 27 e 28).');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D: o outro confere', { placeholder: 'title' });
  tabela(s, [['', 'No projeto da dupla...'], ['G1', 'GET /api/equipamentos volta 200 e a lista'], ['G2', 'privado, sem bin e obj, com commit dos dois'], ['G3', 'roda nos dois computadores'], ['G4', 'ROTAS.md com as oito rotas'], ['G5', 'QUADRO.md com quem e “pronto quando”'], ['G6', 'README diz como executar, com a porta certa']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 25, rowH: 0.62, negritoCol0: true });
  destaqueFinal(s, 'Aconteceu? O cartão vai para FEITO.', 6.0, 0.95, 36);
  s.addNotes('6 min, e mais 8 de conferência com você. Passe em cada dupla com a lista G1 a G6 (Critérios, seção 3). Peça que a Pessoa 2 mostre a API rodando e que a Pessoa 1 explique a tabela: cada um mostra o que o outro fez. Anote o endereço do repositório de cada dupla e peça o convite, se você for acompanhar por lá.');

  s = novo('ATIVIDADE', OF);
  s.addText('Não deu tempo? Escrevam o novo plano', { placeholder: 'title' });
  emLinha(s, 1.45, 3.1, [['O que falta', 'uma frase, um cartão', 'FaClipboardList', C.accent1], ['Quem faz', 'um nome', 'FaUser', C.accent3], ['Até quando', 'antes da Aula 20', 'FaCalendarCheck', C.accent2]], { tamT: 28, tam: 25 });
  destaqueFinal(s, 'O cartão fica em FAZENDO. É informação, não é erro.', 5.0, 1.15, 33);
  s.addNotes('Use se houver dupla atrasada: quase sempre há. A tarefa que falta precisa caber fora da aula, com os recursos que a pessoa tem. Quem não tem computador em casa: combine um horário no laboratório (PEN-05). Anote o novo plano na ficha: conta a favor no CR08.');

  // ===== E7
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('Hoje cedo, ninguém igual. E agora?', { placeholder: 'title' });
  await imagem(s, await perto(D('nav_equipamentos.png'), 'equipamentos.png', 1125, 250), 0.6, 1.4, 12.1, 2.95, 'O navegador em localhost:5080/api/equipamentos com as seis máquinas em JSON', { topo: true });
  destaqueFinal(s, 'O mesmo endereço, em todas as APIs da sala.', 4.7, 1.15, 37);
  frase(s, 'O que fez a diferença?', 6.15, C.accent2, 29);
  s.addNotes('E7 · 15 min · slides 49 a 53. 2 min. Volte ao número anotado no quadro na AT01. Peça que duas duplas troquem de computador: o endereço funciona, só muda a porta. RESPOSTA (não projetar): o combinado escrito, antes do código.');

  s = novo('CONTEUDO', FI);
  s.addText('Quem planeja enxerga o atraso cedo', { placeholder: 'title' });
  linhas(s, 1.4, 1.0, 1.18, [['No campeonato', 'a tabela de jogos sai antes do primeiro apito', C.accent3], ['Na oficina', 'a ordem diz quem, o quê e até quando', C.accent2], ['No código', 'a rota e o quadro vêm antes da primeira linha', C.accent1]], { tam: 26, tamT: 25, wT: 3.2 });
  destaqueFinal(s, 'O que já está no seu plano para a Aula 20?', 5.2, 1.2, 35);
  s.addNotes('3 min. É a Educação para o Trabalho de hoje (PC p. 28): Planejamento e Organização do Trabalho. Ouça duas respostas. Uma boa resposta diz UMA coisa, com nome e prazo. "Vou estudar" ainda não é um plano.');

  s = novo('CONTEUDO', FI);
  s.addText('Na Aula 20, chegam as ordens', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['Todas', 'GET /api/ordens', 'FaListUl', C.accent1], ['Só as abertas', 'o filtro, depois do “?”', 'FaFilter', C.accent3], ['Uma só', 'e o 404, quando não existe', 'FaSearch', C.accent2]], { tamT: 27, tam: 23 });
  destaqueFinal(s, 'Quem foi a Pessoa 1 hoje vira a Pessoa 2.', 4.85, 1.1, 35);
  frase(s, 'Tragam: o caderno, os cartões e a conta do GitHub.', 6.25, C.accent2, 26);
  s.addNotes('3 min. A Pessoa 2 digita na próxima aula, com o projeto clonado hoje. Por isso o pull precisa estar feito nos dois. Quem tem recuperação da SA3 em aberto: conversa particular, com data (Critérios da Aula 18, seção 8).');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['O último push', 'o projeto está no GitHub?', 'FaCloudUploadAlt', C.accent3], ['A sua conta', 'saia do GitHub neste computador', 'FaSignOutAlt', C.accent4]], 20);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'O supervisor quer só os tornos', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'Que pedido ele faz? Escreva no fechamento, sem consultar.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'Uma coisa, um controller.', 5.35, 1.3, 46);
  s.addNotes('7 min. O fechamento é individual, 5 min. RESPOSTA (não projetar): GET /api/equipamentos?tipo=Torno. Aceite outro nome de filtro que faça sentido. Sair da conta: Guia do Git, seção 27. Recolha os fechamentos na porta. As folhas da AT02 e os cartões ficam com a dupla. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'A API da dupla está no ar', 'Hoje ela tem uma rota. Na Aula 34, ela tem uma oficina inteira.', 'FaRocket', 'Um segundo de silêncio e tchau. "No ar" aqui quer dizer rodando no computador da dupla: nada foi publicado na internet. Aula 20: GET, listar e buscar ordens.');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
