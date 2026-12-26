// Gera a apresentação da Aula 13 de BE (BE-A013): 07_Programacao_Backend/Aula_013/Apresentacao.pptx
// Uso: node slides_be_a013.js
// Empresa, pessoas, times, preços e dados fictícios. As telas do navegador (Edge) e da janela do servidor são reais (26/12/2026).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_013');
const EXECUCOES = path.join(__dirname, 'build', 'be_a013', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a013_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 13: o caminho de um pedido', assunto: 'Programação Back-End — BE-A013',
  rodape: 'BE · Aula 13 — O caminho de um pedido · Empresa, pessoas, times e dados são fictícios',
  tipos: ['List', 'Jogador', 'Atleta'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI } = b;
const DADOS = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8'));
const TELA = (nome, caso) => {
  const e = DADOS.programas[nome].execucoes.find((x) => !caso || x.caso === caso);
  if (!e) throw new Error(`Sem execução: ${nome}, ${caso}`);
  return e.tela.replace(/\n+$/, '').split('\n');
};
const D = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const T = (n) => path.join(AULA, 'Atividades', 'img', n);
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });
const rotulo = (s, t, x, y, w, cor) => txt(s, t, { x, y, w, h: 0.42, fontSize: 19, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1
  const BV = 'A volta';
  pres.addSection({ title: BV });
  s = novo('ESCURO', BV);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 13', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O caminho de um pedido', { placeholder: 'title' });
  s.addText('Digitei um endereço e apertei Enter. O que aconteceu até a página aparecer?', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Qual framework a Horizonte deve adotar?', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaGlobe', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 30 min · slides 1 a 10. Primeira aula do segundo semestre e da SA3. Hoje ninguém digita C#: os dois programas vêm prontos. Duas perguntas para repetir o dia todo: "quem pediu?" e "quem respondeu?".');

  s = novo('CONTEUDO', BV);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'O que eu já sei', 'Um desenho e seis perguntas, no papel'],
    ['2', 'Na lanchonete', 'Grupos de quatro, em pé'],
    ['3', 'O site do campeonato por dentro', 'Em dupla, no computador'],
    ['', 'Intervalo', ''],
    ['4', 'De onde isso veio', 'A turma vira linha do tempo'],
    ['5', 'A oficina no navegador', 'Em dupla, com as ordens de vocês'],
    ['6', 'O mapa do pedido e a pesquisa', 'Individual; depois, em dupla nova']], 0.6, 1.4, 12.1, [0.8, 5.6, 5.7], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('4 min, com a capa. E1 30 + E2 30 + E3 55 + E4 20 + E5 30 + E6 15 + E7 35 + E8 10 = 225 min letivos. O intervalo de 15 min fica fora da soma. As duplas da SA2 continuam até a oficina; a dupla nova é formada na pesquisa.');

  s = novo('CONTEUDO', BV);
  s.addText('A sua folha da oficina', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Leia', 'o que o seu trabalho mostrou, critério por critério', C.accent1], ['Procure', 'um acerto que merece ser repetido', C.accent3], ['Marque', 'o próximo passo que você vai fazer primeiro', C.accent2]], { tam: 23, tamT: 25, wT: 2.5 });
  destaqueFinal(s, 'Só você e o docente leem esta folha.', 5.05, 0.95, 30);
  frase(s, 'Quer conversar sobre ela? Combine agora um horário.', 6.25);
  s.addNotes('6 min. Entregue virada para baixo, de mesa em mesa: Devolutiva_Individual_SA2, preenchida antes da aula. Silêncio nos primeiros 3 minutos. Quem tem critério aberto combina com você a data do próximo passo do roteiro (Aula 12). Não fale de nota: a menção segue o Regimento (PEN-04).');

  aberturaAtividade(BV, { n: 1, titulo: 'O mapa do pedido', formato: 'AT01 · Parte A, individual, no papel · 5 min', icone: 'FaPencilAlt',
    ensinado: ['Hoje, nada ainda', 'A turma mostra o que já imagina', 'No fim do dia, cada um refaz'], ferramenta: ['Lápis e papel', 'Sem celular', 'Caderno, AT01'],
    esperado: ['Um desenho com setas', 'Palpites de todo tipo', 'Ninguém apaga'], conduzir: 'não corrija nem ajude. Diga só: “é o seu palpite, e ele vai valer no fim da aula”.',
    notas: 'AT01, Parte A, 5 min com o próximo slide. É diagnóstico: o que aparece no desenho diz de onde a turma parte (Gabarito, seção 1). A Parte B, no fim da aula, é a evidência principal do dia.' });

  s = novo('ATIVIDADE', BV);
  s.addText('Digitei e apertei Enter', { placeholder: 'title' });
  b.cartao(s, 0.6, 1.5, 12.1, 2.1, {});
  txt(s, 'O que aconteceu até a página aparecer?', { x: 0.9, y: 1.5, w: 11.5, h: 2.1, fontSize: 46, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  tresAoLado(s, 3.95, 1.6, [['Desenhe', 'com setas', 'FaPencilAlt', C.accent1], ['Não pesquise', 'nem no celular', 'FaEyeSlash', C.accent4], ['Não apague', 'o palpite fica', 'FaHeart', C.accent2]], 20);
  destaqueFinal(s, 'Aqui não existe resposta errada.', 5.9, 0.95, 31);
  s.addNotes('5 min. Passe pelas mesas sem comentar. Repare em três coisas: aparece outro computador do outro lado? Há uma seta de volta? Alguém escreveu "programa"? Peça para marcarem o quanto têm certeza.');

  aberturaAtividade(BV, { n: 2, titulo: 'O que ficou do primeiro semestre', formato: 'AT02 · individual, no papel · 15 min', icone: 'FaSeedling',
    ensinado: ['Nada novo: é um treino leve', 'Classes, listas, JSON e Git', 'O que cada um ainda lembra'], ferramenta: ['Lápis e papel', 'Computador fechado', 'Caderno, AT02'],
    esperado: ['Seis respostas', '“Não lembro” também informa', 'Conferir o próprio papel'], conduzir: 'são 10 minutos em silêncio e 5 de conferência. Sem nota, sem pontos.',
    notas: 'AT02, 15 min: responder 10, conferir 5. Avaliação diagnóstica (MSEP p. 125 e 152). Recolha no fim da conferência: as folhas formam as duplas novas da AT06 e decidem os aquecimentos das próximas aulas (Critérios e Instrumentos, seção 1). Leia também a pergunta sobre computador fora da escola.' });

  s = novo('ATIVIDADE', BV);
  s.addText('Dez minutos, computador fechado', { placeholder: 'title' });
  passos(s, ['Responda o que você lembra', 'Não lembra? Escreva “não lembro” e siga', 'Terminou? Responda à pergunta do fim da folha'], 0.6, 1.45, 12.1, 0.95, 1.12, 26);
  destaqueFinal(s, 'Não vale nota. Vale para o treino das próximas semanas.', 5.1, 1.2, 32);
  s.addNotes('10 min. Quem terminar em 4 minutos relê a questão 2. A pergunta do fim (computador e internet fora da escola) é só para você: a pesquisa em casa, a BE-NP2a, precisa de um plano para quem não tem.');

  s = novo('CONTEUDO', BV);
  s.addText('Conferindo: 1 e 2', { placeholder: 'title' });
  codigo(s, ['Jogador bia = new Jogador("Bia");', 'Jogador caio = new Jogador("Caio");', 'bia.MarcarGol();', 'bia.MarcarGol();'], 0.6, 1.4, 7.2, 2.05, 19, 'middle');
  consoleTela(s, TELA('retomada_objetos'), 8.05, 1.4, 4.65, 0.85, 22);
  txt(s, 'Quantos objetos?', { x: 8.05, y: 2.45, w: 4.65, h: 1.0, fontSize: 28, bold: true, color: C.accent2, valign: 'middle', align: 'center' });
  codigo(s, ['caio.Gols = 10;'], 0.6, 3.8, 7.2, 0.95, 24, 'middle');
  txt(s, 'Quem pode mudar os gols do Caio?', { x: 8.05, y: 3.7, w: 4.65, h: 1.15, fontSize: 26, bold: true, color: C.accent2, valign: 'middle', align: 'center' });
  destaqueFinal(s, 'Cada objeto guarda os seus dados. E a classe cuida deles.', 5.3, 1.2, 31);
  s.addNotes('2 min. Tela real. RESPOSTAS (não projetar): dois objetos; só a própria classe, por causa do private set: a linha não compila (CS0272). Quem respondeu "Caio 2" pensa que os gols são da classe: desenhe dois quadrados no quadro.');

  s = novo('CONTEUDO', BV);
  s.addText('Conferindo: 3 e 4', { placeholder: 'title' });
  codigo(s, ['foreach (Atleta atleta in time)', '{', '    Console.WriteLine(atleta.Treinar());', '}'], 0.6, 1.4, 12.1, 2.0, 21, 'middle');
  frase(s, 'O que ele não precisa perguntar?', 3.5, C.accent2, 26);
  codigo(s, ['jogadores.Where(j => j.Gols > 1).ToList();'], 0.6, 4.3, 12.1, 0.95, 24, 'middle');
  destaqueFinal(s, 'E esta linha, que pergunta ela faz?', 5.6, 1.1, 33);
  s.addNotes('1 min e meio. RESPOSTAS (não projetar): o tipo de cada um ("você é goleira?"), porque cada classe tem o seu Treinar; "quais jogadores fizeram mais de um gol?".');

  s = novo('CONTEUDO', BV);
  s.addText('Conferindo: 5 e 6', { placeholder: 'title' });
  codigo(s, ['{', '  "Casa": "Azul"', '  "GolsCasa": 2,', '  "Visitante": Verde', '}'], 0.6, 1.4, 6.0, 2.7, 23, 'middle');
  txt(s, 'Ache os dois erros antes do programa.', { x: 6.95, y: 1.4, w: 5.75, h: 2.7, fontSize: 34, bold: true, color: C.accent2, valign: 'middle' });
  emLinha(s, 4.35, 2.45, [['git pull', 'trazer', 'FaDownload', C.accent1], ['git add .', 'separar', 'FaBoxOpen', C.accent3], ['git commit', 'registrar', 'FaSave', C.accent2], ['git push', 'enviar', 'FaUpload', C.accent5]], { numeros: true, tamT: 24, tam: 20 });
  s.addNotes('1 min e meio. RESPOSTAS (não projetar): falta a vírgula depois de "Azul"; falta aspas em Verde. O JSON aparece em todas as aulas da SA3: se muita gente errou, faça o aquecimento na Aula 14. Recolha as folhas da AT02. A da AT01 fica com a pessoa.');

  // ===== E2
  const LA = 'Na lanchonete';
  pres.addSection({ title: LA });
  aberturaAtividade(LA, { n: 3, titulo: 'Na lanchonete', formato: 'AT03 · grupos de quatro, em pé · 30 min', icone: 'FaHamburger',
    ensinado: ['Quem pede e quem responde', 'O que é uma requisição', '“Não temos” × “ninguém respondeu”'], ferramenta: ['Kit da lanchonete, 3 folhas', 'Tesoura e lápis', 'Caderno, AT03'],
    esperado: ['Pedido só pelo papel', 'Trocar de papel a cada rodada', 'Uma linha da tabela por rodada'], conduzir: 'cliente e cozinha não se falam. Se falarem, a rodada recomeça.',
    notas: 'E2 · 30 min · slides 11 a 17: papéis 4, rodadas 16, de volta à web 8, os nomes certos 2. Dinâmica de grupo (MSEP p. 121): o objetivo é um só, dar corpo ao pedido e à resposta. Não use ainda as palavras cliente, servidor e requisição: elas chegam no slide 16. Turma que não fecha em grupos de quatro: grupo de cinco com dois garçons, ou de três sem observador.' });

  s = novo('CONTEUDO', LA);
  s.addText('Quatro papéis', { placeholder: 'title' });
  emLinha(s, 1.45, 3.15, [['Cliente', 'Escreve o pedido no papel. Não entra na cozinha', 'FaUser', C.accent1], ['Garçom', 'Leva o papel e traz a bandeja. Não muda nada', 'FaWalking', C.accent5], ['Cozinha', 'Lê, procura na lista dela e responde', 'FaUtensils', C.accent3], ['Observador', 'Lê a rodada em voz alta e anota na tabela', 'FaEye', C.accent2]], { tamT: 25, tam: 19 });
  destaqueFinal(s, 'O pedido vai só pelo papel. Ninguém grita.', 4.9, 1.0, 32);
  frase(s, 'A cada rodada, os papéis trocam.', 6.15, C.accent2, 26);
  s.addNotes('4 min: distribuir o kit, recortar os papéis de pedido e as bandejas, combinar as regras. O preenchimento é sempre igual: Para, Ação, O quê. Guarde essa ideia para o slide 16: esse jeito combinado é o HTTP.');

  s = novo('ATIVIDADE', LA);
  s.addText('Cinco rodadas', { placeholder: 'title' });
  linhas(s, 1.35, 0.82, 0.94, [['O pedido certo', 'um X-salada', C.accent1], ['O combo', 'X-salada, batata e suco: um papel para cada coisa', C.accent1], ['Fora do cardápio', 'uma pizza', C.accent2], ['A cozinha fechou', 'uma batata; a cozinha vira de costas e não responde nada', C.accent4], ['O preço riscado', 'risque o seu cardápio, X-salada por R$ 2, e peça a conta', C.accent3]], { tam: 22, tamT: 23, wT: 3.4 });
  destaqueFinal(s, 'Três minutos cada. Anotem antes de trocar.', 6.15, 0.8, 29);
  s.addNotes('16 min. Você marca o tempo: 3 minutos por rodada e 1 de sobra. Rodada 4: a cozinha precisa mesmo ficar muda, sem gesto. Deixe o silêncio incomodar por uns 20 segundos. Rodada 5: a cozinha usa a lista DELA, que o cliente não vê.');

  s = novo('CONTEUDO', LA);
  s.addText('Duas vezes sem comida', { placeholder: 'title' });
  tabela(s, [['', 'Rodada 3: a pizza', 'Rodada 4: a cozinha fechou'], ['O papel saiu?', 'saiu', 'saiu'], ['A cozinha leu?', 'leu e procurou', '?'], ['Voltou alguma coisa?', '“não temos isso”', 'nada']], 0.6, 1.45, 12.1, [3.7, 4.2, 4.2], { tam: 25, rowH: 0.85, negritoCol0: true });
  destaqueFinal(s, 'Qual das duas é pior para o cliente? Por quê?', 5.2, 1.3, 36);
  s.addNotes('3 min, dos 8 de "de volta à web". Ouça dois grupos. RESPOSTA (não projetar): na 3 o cliente sabe o motivo e pode pedir outra coisa. Na 4 ele não sabe se demora, se ouviram ou se fechou. É a diferença entre o código 404 e nenhum código, que a turma vai ver na tela daqui a pouco.');

  s = novo('CONTEUDO', LA);
  s.addText('O preço riscado', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.0, [['No cardápio', 'do cliente: R$ 2', 'FaPencilAlt', C.accent4], ['Na lista', 'da cozinha: R$ 20', 'FaClipboardList', C.accent3], ['Na conta', 'quanto vem?', 'FaQuestionCircle', C.accent2]], 23);
  destaqueFinal(s, 'Quem decide o preço?', 4.1, 1.5, 46);
  frase(s, 'O que aconteceria se a cozinha acreditasse no cliente?', 6.0, C.accent2, 27);
  s.addNotes('2 min. RESPOSTA (não projetar): R$ 20. O cliente riscou a cópia dele. Se a cozinha acreditasse, a lanchonete quebrava. É a regra mais importante do back-end, e volta na AT04 com o F12: o servidor não confia no que vem do navegador.');

  s = novo('CONTEUDO', LA);
  s.addText('A lanchonete e a web', { placeholder: 'title' });
  await imagem(s, AI('lanchonete.png'), 0.6, 1.2, 12.1, 4.85, 'Cliente, garçom e cozinha em cima; navegador, rede e servidor embaixo; no meio, o papel do pedido, que é a requisição, e a bandeja, que é a resposta', { moldura: false });
  destaqueFinal(s, 'E o jeito combinado de preencher o papel?', 6.2, 0.75, 28);
  s.addNotes('3 min. Antes deste slide, a turma liga os traços no caderno. RESPOSTA (não projetar): é o HTTP. O engano mais comum é ligar o garçom ao HTTP: o garçom leva, é a rede; o HTTP é a regra de como o papel é escrito, que qualquer cozinha entende.');

  s = novo('CONTEUDO', LA);
  s.addText('Os nomes certos', { placeholder: 'title' });
  tabela(s, [['Na web se diz', 'Quer dizer'], ['Cliente', 'quem pede: o navegador, um aplicativo, um jogo'], ['Servidor', 'o programa que recebe o pedido e responde'], ['Requisição', 'o pedido'], ['Resposta', 'o que volta: um código e um conteúdo'], ['HTTP', 'as regras da conversa entre os dois']], 0.6, 1.4, 12.1, [3.2, 8.9], { tam: 25, rowH: 0.76, negritoCol0: true });
  destaqueFinal(s, 'Esta unidade fica do lado de qual deles?', 6.1, 0.85, 31);
  s.addNotes('2 min. A turma anota as cinco palavras. RESPOSTA (não projetar): do servidor. Back-end é o que fica do lado da cozinha; front-end, o que aparece para o cliente. Depois deste slide, entregue o Material Teórico (seções 2 a 5).');

  // ===== E3
  const DP = 'O site do campeonato por dentro';
  pres.addSection({ title: DP });
  s = novo('CONTEUDO', DP);
  s.addText('Os dois lados, no mesmo computador', { placeholder: 'title' });
  rotulo(s, 'O navegador', 0.6, 1.2, 5.6, C.accent1);
  await imagem(s, AI('pagina_do_campeonato.png'), 0.6, 1.65, 5.6, 4.1, 'A página do Campeonato do Bairro com Azul 2 a 1 Verde e Laranja 3 a 3 Roxo', { topo: true });
  rotulo(s, 'O servidor', 6.5, 1.2, 6.2, C.accent3);
  await imagem(s, AI('janela_do_servidor.png'), 6.5, 1.65, 6.2, 4.1, 'A janela preta do servidor com seis pedidos, todos com resposta 200', { topo: true });
  tresCartoes(s, 6.5, 6.2, 4.25, 0.82, 0.72, [['Um programa em C#', '', 'FaCode', C.accent3], ['Fechar a janela é desligar o servidor', '', 'FaPowerOff', C.accent4]], 19);
  destaqueFinal(s, 'Abri uma página. Por que tantas linhas?', 5.95, 0.95, 34);
  s.addNotes('E3 · 55 min · slides 18 a 30: demonstração 8, AT04 42, conferência 5. AO VIVO: abra AT04_SiteDoCampeonato no Visual Studio, Ctrl + F5, e ponha as duas janelas lado a lado (Windows + seta). Telas reais. NÃO responda à pergunta: é a Parte A da atividade. Aponte só: a janela preta é um programa em C#, e fechar a janela desliga o servidor.');

  s = novo('CONTEUDO', DP);
  s.addText('O F12 mostra a conversa', { placeholder: 'title' });
  await imagem(s, T('tela_01_rede.png'), 0.6, 1.2, 12.1, 4.3, 'O navegador em localhost:5080/api/jogos com o F12 na aba Rede: 1 na aba Rede e 2 na linha jogos', { topo: true });
  tresAoLado(s, 5.45, 1.25, [['F12', 'abre as ferramentas', 'FaKeyboard', C.accent1], ['Rede', 'a aba do Wi-Fi (1)', 'FaWifi', C.accent3], ['F5', 'a lista começa vazia', 'FaRedo', C.accent2]], 19);
  s.addNotes('AO VIVO, 3 min. Digite localhost:5080/api/jogos: o mesmo placar, em JSON. F12, aba Rede (1), F5, clique em jogos (2). A lista começa vazia porque o F12 só anota depois que abre. Painel estreito esconde os nomes das abas: alargue. O favicon.ico é o navegador procurando o desenho da aba: o nosso servidor não conta esse pedido.');

  s = novo('CONTEUDO', DP);
  s.addText('Um pedido por dentro', { placeholder: 'title' });
  await imagem(s, D('tela_10_cabecalhos_de_perto.png'), 0.6, 1.25, 7.9, 4.5, 'A aba Cabeçalhos com três marcas: 3 no endereço, 4 no método GET e 5 no código 200 OK', { topo: true });
  tresCartoes(s, 8.75, 3.95, 1.25, 1.42, 1.28, [['3 · O quê', 'o endereço que eu pedi', 'FaMapMarkerAlt', C.accent1], ['4 · A ação', 'GET: quero ver', 'FaHandPointRight', C.accent2], ['5 · Como foi', '200: deu certo', 'FaCheckCircle', C.accent3]], 20);
  destaqueFinal(s, 'Que partes vieram do cliente? E do servidor?', 5.95, 0.95, 31);
  s.addNotes('AO VIVO, 2 min. RESPOSTA (não projetar): o endereço e o método foram no pedido; o código veio na resposta. Mostre rápido a aba Resposta: é o JSON, do jeito que chegou. Existem outros métodos (Aula 14) e outros códigos (Aula 15): hoje bastam GET, 200 e 404.');

  s = novo('CONTEUDO', DP);
  s.addText('O endereço, por partes', { placeholder: 'title' });
  await imagem(s, AI('partes_do_endereco.png'), 0.6, 1.3, 12.1, 3.7, 'http, as regras da conversa; localhost, qual computador; 5080, qual programa nele; /api/jogos, o que eu quero', { moldura: false });
  destaqueFinal(s, 'Dois programas podem atender no mesmo computador?', 5.35, 1.2, 33);
  s.addNotes('1 min. RESPOSTA (não projetar): podem, cada um na sua porta. O campeonato atende na 5080; a oficina, depois do intervalo, na 5090. localhost é um nome especial: este computador aqui. Nada do que a turma abrir hoje aparece na internet.');

  s = novo('CONTEUDO', DP);
  s.addText('Travou? A regra dos três', { placeholder: 'title' });
  emLinha(s, 1.45, 2.95, [['O material', 'o caderno e o Material Teórico', 'FaBook', C.accent1], ['A tela', 'a janela do servidor e o F12 dizem o que houve', 'FaDesktop', C.accent3], ['Uma pessoa', 'alguém da turma que já passou por ali', 'FaUserFriends', C.accent2]], { numeros: true, tamT: 27, tam: 21 });
  destaqueFinal(s, 'Depois, chame. E conte o que você já tentou.', 4.75, 1.15, 34);
  frase(s, 'Ninguém fica travado mais de 5 minutos.', 6.2, C.accent2, 25);
  s.addNotes('1 min. É a capacidade BE-CS04, Demonstrar autonomia (PC p. 49), e começa hoje. Quando alguém chamar, pergunte: "o que você já tentou?". Se não tentou, indique o lugar ("olhe a coluna Resposta da janela preta") e volte em 2 minutos. Anote na ficha de observação só o que viu, sem nível.');

  aberturaAtividade(DP, { n: 4, titulo: 'O site do campeonato por dentro', formato: 'AT04 · em dupla, no computador · 42 min', icone: 'FaDesktop',
    ensinado: ['Contar pedidos na janela do servidor', 'Ler um pedido no F12', 'O que é cópia e o que é verdade'], ferramenta: ['AT04_SiteDoCampeonato', 'Visual Studio, Ctrl + F5', 'Navegador, F12'],
    esperado: ['Palpite antes de testar', 'Resposta com o que está na tela', 'Trocar quem usa o mouse'], conduzir: 'na Parte C, não deixe testar sem escrever o palpite. É ele que faz a pessoa pensar.',
    notas: 'AT04, 42 min: Parte A 10, Parte B 12, Parte C 20. As duplas são as da SA2. A AT08 é a mesma atividade com respostas para escolher: entregue a quem você viu travar na AT03 ou na AT02, sem anunciar.' });

  s = novo('ATIVIDADE', DP);
  s.addText('Partes A e B: contar e abrir', { placeholder: 'title' });
  passos(s, ['Copiem a pasta para BE\\Aula13 e executem', 'Palpite: quantos pedidos uma página faz?', 'Contem na janela preta. Depois, F5', 'F12, aba Rede: três dados do pedido', 'A aba Resposta tem alguma palavra do C#?'], 0.6, 1.4, 8.2, 0.82, 0.95, 23);
  tresCartoes(s, 9.05, 3.65, 1.4, 1.62, 1.45, [['Parte A', '10 minutos', 'FaListOl', C.accent1], ['Parte B', '12 minutos', 'FaSearch', C.accent3], ['Trocar', 'quem usa o mouse', 'FaExchangeAlt', C.accent2]], 20);
  destaqueFinal(s, 'Não fechem a janela preta: ela é o servidor.', 6.2, 0.75, 28);
  s.addNotes('22 min. RESPOSTAS (não projetar): 6 pedidos; mais 6 a cada F5; nenhuma palavra do C#. "Apareceram 12": a página abriu duas vezes, uma pelo Visual Studio e outra pela dupla. "Este servidor já está ligado em outra janela": feche a outra janela preta. O navegador não abriu: digite localhost:5080.');

  s = novo('ATIVIDADE', DP);
  s.addText('Parte C: quatro experiências', { placeholder: 'title' });
  linhas(s, 1.4, 0.9, 1.03, [['Peçam /ranking', 'uma página que não existe', C.accent2], ['Fechem a janela preta', 'e apertem F5', C.accent4], ['Mudem o placar no F12', 'aba Elementos: 2 vira 9. Depois, F5', C.accent1], ['Mudem o jogos.json', 'no Visual Studio: 2 vira 5, Ctrl + S. Depois, F5', C.accent3]], { tam: 23, tamT: 24, wT: 4.1 });
  destaqueFinal(s, 'Primeiro o palpite. Depois o teste.', 5.7, 1.1, 36);
  s.addNotes('20 min, 5 por experiência. RESPOSTAS (não projetar): 404, escrita pelo servidor; nenhum código, escrita pelo navegador; volta para 2, porque era só a cópia; fica 5, para todo mundo, sem executar de novo. Erro 500 no F5 da experiência 4: o jogos.json ficou com um erro, e a página diz a linha. Terminou antes? AT07, próximo slide.');

  s = novo('ATIVIDADE', DP);
  s.addText('Terminou antes? A resposta por escrito', { placeholder: 'title' });
  terminal(s, ['PS C:\\Aula13> curl.exe -i http://localhost:5080/ranking'].concat(TELA('AT04_SiteDoCampeonato', 'AT07 inexistente').slice(0, 6)), 0.6, 1.4, 12.1, 3.0, 18);
  destaqueFinal(s, 'O curl pede e mostra tudo, sem desenhar nada.', 4.75, 1.0, 32);
  frase(s, 'O servidor sabe se quem pediu foi o navegador?', 6.05, C.accent2, 27);
  s.addNotes('AT07, complementar, 15 min, com o site ligado. O curl já vem no Windows. No Windows PowerShell, escreva curl.exe: sem o .exe, ele chama outro comando. Tela real, só o começo da resposta. RESPOSTA (não projetar): na nossa janela, as linhas são iguais.');

  s = novo('CONTEUDO', DP);
  s.addText('Uma página, seis pedidos', { placeholder: 'title' });
  await imagem(s, AI('varios_pedidos.png'), 0.6, 1.2, 12.1, 4.85, 'A página do campeonato e os seis pedidos: a página, o estilo e os quatro escudos', { moldura: false });
  destaqueFinal(s, 'Quem mandou o navegador pedir os escudos?', 6.2, 0.75, 29);
  s.addNotes('Conferência, 5 min com os dois próximos. RESPOSTA (não projetar): a própria página. Ela chegou primeiro e dizia "aqui vai a imagem /escudos/azul.svg". É o combo: um papel para cada coisa.');

  s = novo('CONTEUDO', DP);
  s.addText('Quem respondeu?', { placeholder: 'title' });
  await imagem(s, AI('quem_respondeu.png'), 0.6, 1.15, 12.1, 4.95, 'À esquerda, o servidor respondeu não temos, com o código 404. À direita, ninguém respondeu, e o F12 não mostra código', { moldura: false });
  destaqueFinal(s, 'Veio um código? Então alguém respondeu.', 6.25, 0.72, 29);
  s.addNotes('Rodadas 3 e 4 da lanchonete. Pergunte: "um cliente liga e diz que o site não funciona. Qual é a primeira pergunta que você faz?" RESPOSTA (não projetar): "apareceu algum código?".');

  s = novo('CONTEUDO', DP);
  s.addText('A cópia e a verdade', { placeholder: 'title' });
  await imagem(s, AI('copia_e_verdade.png'), 0.6, 1.15, 12.1, 4.95, 'À esquerda, mudei no navegador: só a minha cópia. À direita, mudei no servidor: vale para todos', { moldura: false });
  destaqueFinal(s, 'Num jogo on-line, onde ficam as suas moedas?', 6.25, 0.72, 29);
  s.addNotes('RESPOSTA (não projetar): no servidor do jogo. Quem muda o número no próprio celular muda só a cópia; na hora de comprar, o servidor confere e recusa. É a rodada 5, do preço riscado.');

  s = novo('ESCURO', DP);
  secao(s, 'Intervalo', 'Quinze minutos. Pode deixar o servidor ligado: sem pedido, ele só espera.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Enquanto isso: separe os seis cartões da linha do tempo e os seis anos, embaralhados; forme as duplas novas com as folhas da AT02 (Critérios e Instrumentos, seção 1); confira se o ordens.json das duplas está à mão.');

  // ===== E4
  const HI = 'De onde isso veio';
  pres.addSection({ title: HI });
  s = novo('ATIVIDADE', HI);
  s.addText('A turma vira linha do tempo', { placeholder: 'title' });
  passos(s, ['Seis grupos, um cartão para cada', 'Leiam em voz alta e entrem na fila, do mais antigo ao mais novo', 'Discordou? Diga por quê', 'Fila pronta: chegam os seis anos'], 0.6, 1.45, 12.1, 0.92, 1.08, 26);
  destaqueFinal(s, 'O que precisa existir antes do seu cartão?', 5.95, 0.95, 32);
  s.addNotes('E4 · 20 min · slides 31 a 36: linha do tempo 10, ambiente e características 10. Entregue os cartões SEM os anos. 4 min para a fila, 2 para discutir, 2 para distribuir os anos. RESPOSTA (não projetar): 1990 Nasce a web; 1993 Livre para todos; 1995 A página montada na hora; 1997 As regras por escrito; 2005 O que se repete já vem pronto; 2016 O nosso candidato. Erro comum: as regras antes da web. O futebol começou com o livro de regras?');

  s = novo('CONTEUDO', HI);
  s.addText('Os seis cartões em ordem', { placeholder: 'title' });
  await imagem(s, AI('linha_do_tempo.png'), 0.6, 1.3, 12.1, 4.2, '1990 nasce a web; 1993 livre para todos; 1995 a página montada na hora; 1997 as regras por escrito; 2005 o que se repete já vem pronto; 2016 o nosso candidato', { moldura: false });
  destaqueFinal(s, 'A web nasceu para cientistas lerem os mesmos textos.', 5.75, 1.05, 32);
  s.addNotes('2 min. Fontes: CERN, manual do PHP, RFC 2068, Django Software Foundation e Microsoft (Referências). Pergunte quem na sala nasceu depois de cada cartão; as datas não são para decorar.');

  s = novo('CONTEUDO', HI);
  s.addText('O que o servidor aprendeu a fazer', { placeholder: 'title' });
  emLinha(s, 1.45, 3.3, [['Entregar', 'páginas prontas, iguais para todos', 'FaFileAlt', C.accent1], ['Montar na hora', 'um programa lê os dados e escreve a página', 'FaCogs', C.accent3], ['Dar só os dados', 'para aplicativos, painéis e jogos', 'FaDatabase', C.accent2]], { numeros: true, tamT: 27, tam: 22 });
  destaqueFinal(s, 'O site do campeonato faz quais dessas três coisas?', 5.15, 1.3, 34);
  s.addNotes('1 min. RESPOSTA (não projetar): as três. O estilo e os escudos são arquivos prontos; a página dos placares é montada na hora; o /api/jogos dá só os dados.');

  s = novo('CONTEUDO', HI);
  s.addText('O ambiente de desenvolvimento web', { placeholder: 'title' });
  emLinha(s, 1.45, 3.05, [['Editor', 'onde se escreve o código: Visual Studio', 'FaCode', C.accent1], ['Servidor local', 'a janela preta, em localhost', 'FaServer', C.accent3], ['Navegador', 'para pedir e para ver, com o F12', 'FaGlobe', C.accent2]], { tamT: 27, tam: 21 });
  destaqueFinal(s, 'É o que se usa para construir e testar um sistema que funciona pela web.', 4.85, 1.1, 27);
  frase(s, 'Alguém de fora consegue abrir o seu localhost?', 6.2, C.accent2, 27);
  s.addNotes('2 min. Conhecimentos 1 e 1.1 do Plano (PC p. 48). RESPOSTA (não projetar): não. localhost é sempre o computador de quem digita. Colocar no servidor do laboratório é assunto da Aula 50.');

  s = novo('CONTEUDO', HI);
  s.addText('Cinco características', { placeholder: 'title' });
  linhas(s, 1.3, 0.84, 0.95, [['Roda no servidor', 'o C# não vai para o navegador', C.accent1], ['Trabalha a pedido', 'sem pedido, ele só espera', C.accent2], ['Atende muita gente', 'todos veem os mesmos dados', C.accent3], ['Guarda e confere', 'não acredita no que vem do navegador', C.accent4], ['Fala um combinado', 'HTML para pessoas, JSON para programas', C.accent5]], { tam: 22, tamT: 23, wT: 3.9 });
  destaqueFinal(s, 'Em que momento de hoje você viu cada uma?', 6.15, 0.8, 30);
  s.addNotes('4 min. Conhecimento 1.3 do Plano (PC p. 48). A turma diz a prova, uma por linha. RESPOSTAS (não projetar): a aba Resposta sem C#; a janela parada enquanto ninguém aperta F5; o jogos.json mudado; o 9 que voltou para 2; a página e o /api/jogos.');

  s = novo('CONTEUDO', HI);
  s.addText('Os mesmos dados, dois formatos', { placeholder: 'title' });
  await imagem(s, AI('dois_formatos.png'), 0.6, 1.2, 12.1, 4.85, 'O servidor no centro: GET barra devolve HTML, para uma pessoa; GET /api/jogos devolve JSON, para outro programa', { moldura: false });
  destaqueFinal(s, 'E o painel em outra cidade, qual dos dois ele pede?', 6.2, 0.75, 28);
  s.addNotes('1 min. É a pergunta que ficou da Aula 12, o painel da oficina em outra cidade. RESPOSTA (não projetar): o JSON. O painel é outro programa: ele quer os dados, e não o desenho.');

  // ===== E5
  const OF = 'A oficina no navegador';
  pres.addSection({ title: OF });
  aberturaAtividade(OF, { n: 5, titulo: 'A oficina no navegador', formato: 'AT05 · em dupla, no computador · 30 min', icone: 'FaCogs',
    ensinado: ['Ver a oficina da SA2 num site', 'Separar os dois trabalhos', 'Decidir onde se muda um dado'], ferramenta: ['AT05_OficinaNaWeb', 'O ordens.json da dupla', 'Navegador, F12'],
    esperado: ['As ordens da dupla na tela', 'Oito tarefas, cada uma com um lado', 'Três porquês escritos'], conduzir: 'na Parte B, a letra N ou S vale pouco. O que vale é o porquê.',
    notas: 'E5 · 30 min · slides 37 a 41: Parte A 10, Parte B 10, Parte C e conferência 10. O código do servidor vem pronto; na SA4, cada dupla constrói a API da oficina. O arquivo da dupla deu erro 500? Use o ordens.json que veio na pasta e siga: a causa se procura depois.' });

  s = novo('ATIVIDADE', OF);
  s.addText('As ordens de vocês, num site', { placeholder: 'title' });
  await imagem(s, AI('oficina_no_navegador.png'), 0.6, 1.3, 5.7, 4.6, 'O navegador com a página Oficina Horizonte: falta fazer 390 min e a tabela das ordens', { topo: true });
  passos(s, ['Copiem o ordens.json da dupla para a pasta', 'Executem: localhost:5090', 'Cliquem na ordem 108. E o endereço?', 'Digitem /ordens/999', 'Digitem /api/ordens'], 6.55, 1.3, 6.15, 0.8, 0.92, 21);
  destaqueFinal(s, 'Quantos pedidos esta página fez?', 6.1, 0.85, 32);
  s.addNotes('Parte A, 10 min. Tela real, com o arquivo que veio pronto. RESPOSTAS (não projetar): 390 min, ou 375 para quem fez o cartão Y da prova; 3 pedidos (a página, o estilo e a engrenagem); /ordens/108; 404; as ordens em JSON. Os dois servidores podem ficar ligados: cada um tem a sua porta.');

  s = novo('ATIVIDADE', OF);
  s.addText('De quem é o trabalho?', { placeholder: 'title' });
  tabela(s, [['', 'Navegador ou servidor?', '', 'Navegador ou servidor?'], ['1', 'Desenhar a tabela', '5', 'Decidir que a 999 não existe'], ['2', 'Ler o ordens.json', '6', 'Mostrar a letra maior'], ['3', 'Somar os minutos', '7', 'Guardar que a 111 terminou'], ['4', 'Fazer o pedido do clique', '8', 'Conferir quem pode mudar']], 0.6, 1.45, 12.1, [0.7, 5.1, 0.7, 5.6], { tam: 24, rowH: 0.82, negritoCol0: true });
  destaqueFinal(s, 'Escolham três e escrevam o porquê.', 5.85, 1.05, 34);
  s.addNotes('Parte B, 10 min. RESPOSTAS (não projetar): 1 N, 2 S, 3 S, 4 N, 5 S, 6 N, 7 S, 8 S. A 3 divide opiniões: o navegador também sabe somar. Aceite com argumento e pergunte: "se a pessoa mudar os números no F12, qual soma vale?".');

  s = novo('ATIVIDADE', OF);
  s.addText('A ordem 111 terminou', { placeholder: 'title' });
  txt(s, 'Davi, Carla e o supervisor estão com a página aberta. Onde se muda, para os três verem?', { x: 0.6, y: 1.25, w: 12.1, h: 1.0, fontSize: 27, color: C.text1, valign: 'middle' });
  emLinha(s, 2.45, 2.6, [['No F12', 'do navegador do Davi', 'FaUser', C.accent1], ['No ordens.json', 'do servidor', 'FaServer', C.accent1], ['Em cada computador', 'um por um', 'FaDesktop', C.accent1]], { tamT: 26, tam: 21 });
  destaqueFinal(s, 'Mudem, salvem e apertem F5. Quanto falta agora?', 5.4, 1.1, 32);
  s.addNotes('Parte C. O status no arquivo é "Concluida", sem espaço e sem acento. RESPOSTAS (não projetar): no ordens.json do servidor; de 390 para 270, ou de 375 para 285 no cartão Y. Os outros dois só veem depois do F5: o servidor não avisa ninguém por conta própria.');

  s = novo('CONTEUDO', OF);
  s.addText('Os porquês', { placeholder: 'title' });
  tabela(s, [['Navegador', 'Servidor'], ['desenha a tabela: cada pessoa tem uma tela', 'lê o arquivo: o navegador nem enxerga a pasta'], ['aumenta a letra: muda só para quem pediu', 'guarda a mudança: precisa valer amanhã e para todos'], ['faz o pedido: quem pede é o cliente', 'confere quem pode: no navegador, qualquer um risca']], 0.6, 1.45, 12.1, [5.7, 6.4], { tam: 23, rowH: 0.95 });
  destaqueFinal(s, 'O que mudou desde a oficina da Aula 12?', 5.55, 1.2, 36);
  s.addNotes('Conferência, 4 min, dentro dos 30. Peça que as duplas leiam os porquês antes de mostrar a tabela. RESPOSTAS (não projetar) para a última: qualquer navegador vê; ninguém instala o programa; todos veem os mesmos dados.');

  // ===== E6
  const MA = 'O mapa do pedido';
  pres.addSection({ title: MA });
  s = novo('ATIVIDADE', MA);
  s.addText('Agora, o mapa completo', { placeholder: 'title' });
  await imagem(s, T('mapa_em_branco.png'), 0.6, 1.4, 8.4, 4.4, 'O mapa do pedido com os espaços em branco');
  tresCartoes(s, 9.15, 3.55, 1.25, 1.32, 1.18, [['Individual', '10 minutos', 'FaPencilAlt', C.accent1], ['Sem consulta', 'o que você sabe', 'FaEyeSlash', C.accent4], ['Compare', 'com o palpite do começo', 'FaExchangeAlt', C.accent2]], 19);
  destaqueFinal(s, 'Quem é, o que passa e o que acontece em cada passo.', 6.2, 0.75, 27);
  s.addNotes('E6 · 15 min · slides 42 e 43: AT01, Parte B, 10; correção 5. É a evidência principal da aula (BE-CT04). Pessoas com dificuldade na escrita podem explicar em voz alta para você, apontando o mapa. Não ajude durante os 10 minutos: anote quem parou em qual passo.');

  s = novo('CONTEUDO', MA);
  s.addText('O caminho de um pedido, passo a passo', { placeholder: 'title' });
  await imagem(s, AI('caminho_do_pedido.png'), 0.6, 1.15, 12.1, 5.0, 'Seis passos: digitar, pedir, levar, montar, responder e desenhar', { moldura: false });
  destaqueFinal(s, 'O que mudou no seu desenho?', 6.25, 0.72, 30);
  s.addNotes('Correção, 5 min, com caneta de outra cor. Peça que uma pessoa por passo diga em voz alta. Depois, duas ou três contam o que mudou da Parte A para a B. Recolha a folha: sai daqui a decisão de retomar ou seguir na Aula 14.');

  // ===== E7
  const PE = 'A pergunta da pesquisa';
  pres.addSection({ title: PE });
  s = novo('ESCURO', PE);
  secao(s, 'Qual framework a Horizonte deve adotar?', 'A equipe programa em C#, os servidores são Windows, e o sistema precisa durar anos.', 'FaSearch', 'E7 · 35 min · slides 44 a 50: contexto 5, AT06 25, partilha 5. Abre a BE-SA3, pesquisa aplicada (MSEP p. 114-115). Conte a história: o sistema da oficina funciona, mas só no computador onde foi instalado. A TI não quer escolher uma ferramenta porque está na moda. Framework: uma base pronta, com o que quase todo sistema precisa.');

  s = novo('CONTEUDO', PE);
  s.addText('As seis aulas da pesquisa', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa3.png'), 0.6, 1.15, 12.1, 4.95, 'Seis degraus, da aula 13 à 18: o caminho, a conversa, os códigos, os formatos, o framework e o parecer', { moldura: false });
  destaqueFinal(s, 'No fim, um parecer: o que vocês recomendam, e por quê.', 6.25, 0.72, 28);
  s.addNotes('2 min. Mostre os cinco critérios da SA3 no Plano de Ensino, com as palavras da turma: conversar com uma API; preparar o ambiente; comparar três frameworks em pelo menos quatro critérios; dizer a fonte de cada afirmação; autonomia. A pesquisa em casa, com data combinada, fica entre as Aulas 14 e 17.');

  aberturaAtividade(PE, { n: 6, titulo: 'A pergunta da pesquisa', formato: 'AT06 · em dupla nova, no papel · 25 min', icone: 'FaQuestion',
    ensinado: ['Fazer uma pergunta pesquisável', 'Tirar um critério de um fato', 'Escolher em quem acreditar'], ferramenta: ['Caderno, AT06', 'Material Teórico, seções 10 e 12', 'Lápis'],
    esperado: ['Quatro critérios, cada um com um fato', 'Uma pergunta com três partes', 'Cinco fontes julgadas'], conduzir: 'não diga qual framework é o melhor, nem o seu preferido. Devolva: “melhor para quem?”.',
    notas: 'AT06, 25 min: fatos 3, já sabemos × descobrir 5, critérios 7, pergunta 5, fontes 5. Leia em voz alta as duplas novas, sem explicar o motivo da formação. Primeiro combinado da dupla: quem escreve e quem lê os fatos; trocam na pergunta.' });

  s = novo('CONTEUDO', PE);
  s.addText('Qual é a melhor chuteira?', { placeholder: 'title' });
  await imagem(s, AI('boa_pergunta.png'), 0.6, 1.2, 12.1, 4.75, 'A pergunta em três partes: as opções, para quem e onde, e os critérios', { moldura: false });
  destaqueFinal(s, 'Sem “para quem”, dá para responder?', 6.1, 0.85, 32);
  s.addNotes('2 min, antes de começar. RESPOSTA (não projetar): não. Cada um responde pelo gosto. As três partes: as opções; para quem e onde; os critérios.');

  s = novo('CONTEUDO', PE);
  s.addText('Do fato ao critério', { placeholder: 'title' });
  tabela(s, [['Um fato', 'Então importa', 'E eu pergunto'], ['O time treina na quadra', 'o solado', 'serve para piso liso?'], ['São 20 atletas', 'o preço', 'quanto custa o par?'], ['A empresa precisa de suporte por anos', '?', '?']], 0.6, 1.45, 12.1, [5.0, 3.0, 4.1], { tam: 24, rowH: 0.92, destaque: [3] });
  destaqueFinal(s, 'Sem fato, o critério é só gosto.', 5.4, 1.2, 38);
  s.addNotes('1 min. RESPOSTA (não projetar): importa o tempo de suporte; pergunto até quando a versão atual recebe correção. Se uma dupla escrever "ser famoso", devolva: por causa de qual fato?');

  s = novo('ATIVIDADE', PE);
  s.addText('Em dupla nova', { placeholder: 'title' });
  linhas(s, 1.35, 0.82, 0.94, [['Os fatos', 'sublinhem o que ajuda a escolher · 3 min', C.accent1], ['Já sabemos, falta descobrir', 'duas colunas · 5 min', C.accent1], ['Os critérios', 'quatro ou mais, cada um com um fato · 7 min', C.accent3], ['A pergunta', 'as três partes · 5 min', C.accent2], ['De quem eu acredito?', 'cinco fontes: P, C ou N · 5 min', C.accent4]], { tam: 22, tamT: 22, wT: 4.0 });
  destaqueFinal(s, 'Duas duplas leem a pergunta para a turma.', 6.15, 0.8, 30);
  s.addNotes('25 min, com este slide na tela. Avise a cada mudança de parte. Passe por todas as duplas na parte dos critérios: é onde trava. Nos 5 min finais, duas duplas leem a pergunta; a turma diz se achou as três partes. Quem não terminou as fontes termina em casa.');

  s = novo('CONTEUDO', PE);
  s.addText('De quem eu acredito?', { placeholder: 'title' });
  tabela(s, [['A fonte', 'No parecer?', 'Por quê'], ['A documentação oficial', 'sim', 'quem faz a ferramenta diz o que ela faz'], ['Um vídeo “os 10 melhores”', 'só para começar', 'melhor para quem?'], ['A inteligência artificial', 'só para começar', 'pode errar e inventar: confira na fonte'], ['“Não presta, use outro”', 'não', 'opinião sem explicação']], 0.6, 1.45, 12.1, [4.2, 2.9, 5.0], { tam: 23, rowH: 0.82, negritoCol0: true });
  destaqueFinal(s, 'Achou? Anote o endereço e a data em que leu.', 5.85, 1.05, 32);
  s.addNotes('Mostre só na partilha, depois que as duplas marcaram. As datas de suporte do .NET, na página da Microsoft: sim, é quem dá o suporte. Para "é o melhor", procure alguém que não venda. É a semente do critério 4 da SA3: toda afirmação do parecer tem fonte.');

  // ===== E8
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('Cinco perguntas para fechar', { placeholder: 'title' });
  passos(s, ['Quem pede e quem responde?', 'Abri uma página: por que vários pedidos?', 'Veio 404. O servidor está ligado?', 'Mudei no F12. Quem mais viu?', 'O que não pode faltar numa pergunta de pesquisa?'], 0.6, 1.4, 12.1, 0.82, 0.95, 26);
  destaqueFinal(s, 'Digitei um endereço e apertei Enter. E agora, você sabe?', 6.2, 0.75, 28);
  s.addNotes('E8 · 10 min · slides 51 a 53. 4 min, uma pessoa por pergunta. RESPOSTAS (não projetar): o cliente pede, o servidor responde; porque a página diz o que falta, e o navegador pede cada coisa; está, porque alguém respondeu; ninguém, era só a cópia; as opções, para quem e os critérios.');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['As folhas', 'AT01 na mesa do docente; AT06 fica com você', 'FaFileAlt', C.accent3], ['Os servidores', 'fechem as janelas pretas', 'FaPowerOff', C.accent4]], 19);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Hoje eu travei e resolvi com...', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'o material, a tela, uma pessoa ou o docente? Marque no fechamento.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'Guarde a folha da pesquisa: ela abre o parecer.', 5.35, 1.3, 34);
  s.addNotes('4 min. O fechamento é individual. Recolha as folhas da AT01 (Parte B) e os fechamentos. A AT06 fica com a dupla: tire uma foto da folha para a pasta da turma, se a escola usar uma. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'Na próxima aula: e para mudar?', 'Hoje só pedimos para ver. Vamos criar, trocar e apagar, conversando com uma API pronta.', 'FaComments', '2 min. Aula 14: métodos HTTP e parâmetros, com a API do campeonato, entregue pronta. Pergunte e não responda: "o GET quer dizer quero ver. Como o navegador diria quero apagar?".');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
