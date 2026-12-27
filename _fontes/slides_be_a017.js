// Gera a apresentação da Aula 17 de BE (BE-A017): 07_Programacao_Backend/Aula_017/Apresentacao.pptx
// Uso: node slides_be_a017.js
// Empresa, pessoas, times e placares fictícios. As telas do Visual Studio, do Terminal, do Edge e do Insomnia (sem conta) são reais (27/12/2026).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_017');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a017_slides', exec: path.join(__dirname, 'build', 'be_a017', 'execucoes.json'),
  titulo: 'BE — Aula 17: o seu primeiro servidor', assunto: 'Programação Back-End — BE-A017',
  rodape: 'BE · Aula 17 — ASP.NET Core · Empresa, pessoas, times e placares são fictícios',
  tipos: ['WebApplication', 'List', 'Jogador', 'DateTime'],
});
const { pres, C, novo, txt, imagem, codigo, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas, aberturaAtividade, secao, AI, GABC } = b;
const D = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });
const linha = (p, comeco) => { const l = GABC(p).find((x) => x.startsWith(comeco)); if (!l) throw new Error(`Sem a linha ${comeco} em ${p}`); return l; };   // o código projetado é o que foi testado

const perto = (arq, nome) => b.recorte(arq, nome, 0, 0, 640, 200, 1);      // só o lado esquerdo do navegador: a letra fica legível na projeção

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1
  const FM = 'As fichas na mesa';
  pres.addSection({ title: FM });
  s = novo('ESCURO', FM);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 17', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O seu primeiro servidor', { placeholder: 'title' });
  s.addText('Um framework na prática: ASP.NET Core', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Qual framework a Horizonte deve adotar?', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaServer', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 35 min · slides 1 a 7. Antes de começar: o modelo "ASP.NET Core Vazio" aparece no Visual Studio das máquinas? O NuGet responde? Se não, prepare a pasta Pacotes (Plano_B/LEIA-ME.md). Os kits da AT02 estão impressos, um por grupo?');

  s = novo('CONTEUDO', FM);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'As três fichas na mesa', 'Em dupla'],
    ['2', 'Quem cuida disso?', 'Grupos, com cartões'],
    ['3', 'O primeiro servidor', 'Junto comigo, no computador'],
    ['', 'Intervalo', ''],
    ['4', 'Os endereços do time', 'No computador'],
    ['5', 'A peça de fora', 'No computador'],
    ['6', 'Do zero, sem ajuda', 'Individual, no computador']], 0.6, 1.35, 12.1, [0.8, 6.3, 5.0], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('Um minuto. E1 35 + E2 20 + E3 45 + E4 35 + E5 30 + E6 45 + E7 15 = 225 min letivos. O intervalo de 15 min fica fora da soma. Diga já: no fim da aula, cada pessoa cria um servidor sozinha, e isso é avaliado (sim ou ainda não).');

  s = novo('CONTEUDO', FM);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', 'GET /apagarFoto?n=8. Conserte em voz alta.', C.accent1], ['Verde', 'Só os jogos de corrida: vai na barra ou no “?”', C.accent3], ['Laranja', 'Que etiqueta pede a resposta em XML?', C.accent2], ['Cinza', '<nome>Azul</Nome>: qual é o erro?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('4 min. São as quatro linhas do semáforo da Aula 16. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): DELETE /fotos/8; no filtro, /jogos?estilo=corrida; Accept; abriu com minúscula e fechou com maiúscula. Se um terço ou mais errou o R1 da AT06 da Aula 16, troque este slide por três endereços para consertar: GET /buscarMusica?n=5, GET /deletarFoto/8 e POST /novoComentario (Critérios da Aula 16, seção 5).');

  aberturaAtividade(FM, { n: 1, titulo: 'As três fichas na mesa', formato: 'AT01 · em dupla · 30 min', icone: 'FaClone',
    ensinado: ['Conferir uma fonte', 'Comparar com os mesmos critérios', 'Separar fato de opinião'], ferramenta: ['As fichas da BE-NP2a', 'Navegador, para abrir as fontes', 'Caderno, AT01'],
    esperado: ['A ficha do colega conferida', 'Os três lado a lado', 'Um voto provisório, com motivo'], conduzir: 'não diga qual é o melhor. Hoje é voto provisório: o parecer é da Aula 18.',
    notas: 'AT01, 30 min: conferir 12, comparar 12, conferência 6. É a devolutiva da BE-NP2a: passe nas mesas com a lista N1 a N6 (Critérios, seção 4). Quem não trouxe faz agora a parte que dá, com a dupla, e combina o prazo em conversa particular.' });

  s = novo('ATIVIDADE', FM);
  s.addText('Troquem as fichas e confiram', { placeholder: 'title' });
  tabela(s, [['', 'Na ficha do colega...'], ['N1', 'há três fichas: ASP.NET Core e mais duas'], ['N2', 'os critérios são os mesmos nas três'], ['N3', 'cada dado tem endereço e dia'], ['N4', 'as páginas são de quem faz o framework'], ['N5', 'o texto é da pessoa; números iguais aos da página'], ['N6', 'está explicado o que é um framework']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 24, rowH: 0.62, negritoCol0: true });
  destaqueFinal(s, 'Abra um endereço de cada ficha. O dado está lá?', 6.0, 0.95, 33);
  s.addNotes('12 min. Enquanto conferem, passe em cada mesa e registre N1 a N6. Página que mudou desde a leitura não é erro: vale o dia anotado. Vídeo, blog ou assistente de IA como fonte: "quem FAZ esse framework diz isso onde?". Para conferir os dados: Gabarito, seção 1.');

  s = novo('ATIVIDADE', FM);
  s.addText('Agora, os três lado a lado', { placeholder: 'title' });
  tabela(s, [['O que comparar', 'ASP.NET Core', 'O segundo', 'O terceiro'], ['Linguagem', '', '', ''], ['Até quando tem suporte', '', '', ''], ['Funciona em Windows', '', '', ''], ['Fazer API em JSON', '', '', ''], ['O nosso critério', '', '', '']], 0.6, 1.4, 12.1, [4.0, 2.7, 2.7, 2.7], { tam: 24, rowH: 0.72, negritoCol0: true });
  destaqueFinal(s, 'Não sabem? Escrevam “não informado”.', 6.0, 0.95, 34);
  s.addNotes('12 min, com o voto provisório. Poucas palavras em cada espaço. "Não informado" é um dado, e um dado que pesa. Os últimos 4 minutos são para o item 3, o voto: cada pessoa escreve o seu, mesmo que a dupla discorde.');

  s = novo('ATIVIDADE', FM);
  s.addText('Fato ou opinião?', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['A', '“É o mais famoso.”', C.accent5, 'A'], ['B', '“A equipe já programa em C#.”', C.accent5, 'B'], ['C', '“Tem suporte até a data que está na ficha.”', C.accent5, 'C'], ['D', '“O site dele é bonito.”', C.accent5, 'D']].map((x) => ['', x[1], x[2], x[3]]), { tam: 29, wT: 0.1 });
  destaqueFinal(s, 'Que linha do quadro sustenta o seu voto?', 6.05, 0.85, 33);
  s.addNotes('Conferência, 6 min. Polegar para cima: fato que serve para a Horizonte. RESPOSTAS (não projetar): A, opinião, até alguém trazer uma fonte e um porquê; B, fato do caso; C, fato, com fonte; D, opinião. Depois, ouça três votos provisórios e pergunte sempre: "que linha do quadro diz isso?". NÃO diga qual é o melhor: a recomendação é avaliada na Aula 18 (BE-SA3-CR03).');

  // ===== E2
  const QC = 'Quem cuida disso?';
  pres.addSection({ title: QC });
  s = novo('CONTEUDO', QC);
  s.addText('O time não constrói o ginásio', { placeholder: 'title' });
  emLinha(s, 1.4, 3.1, [['A quadra', 'já está pintada', 'FaBorderAll', C.accent1], ['O juiz', 'já conhece as regras', 'FaUserTie', C.accent1], ['A tabela', 'já diz quem joga e quando', 'FaCalendarAlt', C.accent1], ['O time', 'é você quem leva', 'FaUsers', C.accent2]], { tamT: 26, tam: 23 });
  destaqueFinal(s, 'Framework: uma base pronta para construir programas.', 4.95, 1.1, 34);
  frase(s, 'O nosso é o ASP.NET Core, do .NET.', 6.3, C.accent2, 28);
  s.addNotes('E2 · 20 min · slides 8 a 11. 4 min aqui. Pergunte antes: "para jogar um campeonato, o que o time precisa construir?". Framework (PC p. 50, 7.1): traz a parte que se repete em todo site. O ASP.NET Core é gratuito, de código aberto e funciona em Windows, Linux e macOS. O que exatamente ele faz? É o que o grupo vai descobrir com os cartões.');

  aberturaAtividade(QC, { n: 2, titulo: 'Quem cuida disso?', formato: 'AT02 · grupos de três ou quatro · 16 min', icone: 'FaPuzzlePiece',
    ensinado: ['O que um servidor precisa fazer', 'O que já vem pronto', 'O que é trabalho de quem programa'], ferramenta: ['Kit: tabuleiro e 12 cartões', 'Tesoura', 'Caderno, AT02'],
    esperado: ['Doze cartões separados', 'Um porquê para cada um', 'Uma boa discussão'], conduzir: 'não diga quantos vão de cada lado. Deu briga? Leve a pergunta da loja de jogos.',
    notas: 'AT02: montar 11, conferir 5. Trabalho em grupo (MSEP p. 121). Os cartões estão misturados na folha de propósito.' });

  s = novo('ATIVIDADE', QC);
  s.addText('Um cartão, um lado, um porquê', { placeholder: 'title' });
  await imagem(s, D('kit_tabuleiro.png'), 0.6, 1.35, 6.0, 4.2, 'O tabuleiro do kit, com os lados Já vem pronto e É com você', { topo: true });
  await imagem(s, D('kit_cartoes.png'), 6.8, 1.35, 5.9, 4.2, 'A folha com os doze cartões', { topo: true });
  destaqueFinal(s, 'Se fosse uma loja de jogos, isto mudaria?', 5.95, 0.95, 36);
  s.addNotes('11 min, com o recorte. Se muda de um site para outro, é com você. Se é igual para todo mundo, já vem pronto. RESPOSTAS (não projetar): pronto = esperar pedidos, separar método e endereço, 404, lista em JSON, Content-Type, duas pessoas ao mesmo tempo, 405; você = endereços, quem joga, boas-vindas, 3 a 1, o que cada endereço devolve. Avise com 6 e com 9 minutos.');

  s = novo('CONTEUDO', QC);
  s.addText('Sete já vêm prontos', { placeholder: 'title' });
  tabela(s, [['Já vem pronto', 'É com você'], ['Ficar esperando os pedidos', 'Escolher os endereços'], ['Separar o método e o endereço', 'Decidir quem joga'], ['404 e 405', 'A frase de boas-vindas'], ['Lista do C# em JSON', 'O placar: 3 a 1'], ['A etiqueta Content-Type', 'O que cada endereço devolve'], ['Duas pessoas ao mesmo tempo', '']], 0.6, 1.35, 12.1, [6.3, 5.8], { tam: 25, rowH: 0.62 });
  destaqueFinal(s, 'O framework cuida do pedido. Você cuida da resposta.', 6.0, 0.95, 34);
  s.addNotes('Conferência, 5 min. O 404 e o 405 eram dois cartões. Pergunte qual deu mais discussão. Quase sempre é "lista em JSON": prometa a prova. "Daqui a pouco, no computador, vocês vão testar um por um, no servidor de vocês" (AT04, Parte C). A frase do rodapé é a frase da aula: peça que leiam juntos.');

  // ===== E3
  const PS = 'O primeiro servidor';
  pres.addSection({ title: PS });
  aberturaAtividade(PS, { n: 3, titulo: 'O primeiro servidor', formato: 'AT03 · cada um no seu computador · 45 min', icone: 'FaLaptopCode',
    ensinado: ['Conferir o ambiente', 'Criar e ligar um projeto web', 'Ler as quatro linhas', 'Criar um endereço'], ferramenta: ['Visual Studio 2026 e .NET 10', 'Terminal', 'Navegador'],
    esperado: ['A janela preta ligada', 'A própria frase no navegador', 'Um endereço só da pessoa'], conduzir: 'faça primeiro, pare, e só depois a turma faz. Ninguém corre na frente.',
    notas: 'E3 · 45 min · slides 12 a 23. AT03: abertura 5, criar e ligar 15, as quatro linhas 10, o meu endereço 10, conferência 5. É a parte mais guiada do dia. Passo a passo com telas no Guia, seção 4.' });

  s = novo('CONTEUDO', PS);
  s.addText('Primeiro, o ambiente', { placeholder: 'title' });
  await imagem(s, AI('terminal_ambiente.png'), 0.6, 1.4, 12.1, 0.75, 'O Terminal com o comando dotnet --version e a resposta 10.0.100', { topo: true });
  tresCartoes(s, 0.6, 12.1, 2.45, 1.12, 1.0, [['.NET 10', 'o número tem de começar com 10', 'FaCogs', C.accent1], ['Visual Studio, com a parte de web', 'o modelo ASP.NET Core Vazio aparece na lista', 'FaLaptopCode', C.accent3], ['Navegador e Insomnia', 'para fazer os pedidos', 'FaGlobe', C.accent2]], 23);
  destaqueFinal(s, 'Quem confere antes não descobre no meio.', 6.0, 0.95, 35);
  s.addNotes('AO VIVO, 3 min. PC p. 48, 1.4 e 1.4.1. Abra o Terminal e digite dotnet --version. Cada um anota o seu. Apareceu 8 ou 9? Aquela máquina precisa de atenção: forme dupla e avise a equipe do laboratório (PEN-05).');

  s = novo('CONTEUDO', PS);
  s.addText('Escolher o modelo', { placeholder: 'title' });
  await imagem(s, AI('vs_criar_modelo.png'), 0.6, 1.3, 7.4, 5.4, 'A janela Criar um novo projeto, com três marcas: pesquisa, ASP.NET Core Vazio e Próximo', { topo: true });
  tresCartoes(s, 8.3, 4.4, 1.3, 1.62, 1.44, [['1. Pesquise', 'ASP.NET Core Vazio', 'FaSearch', C.accent1], ['2. Confira o nome', 'há outros parecidos', 'FaCheck', C.accent2], ['3. Próximo', '', 'FaArrowRight', C.accent3]], 21);
  s.addNotes('AO VIVO. Criar um projeto. A lista tem muitos modelos web: leia o nome em voz alta. "Vazio" quer dizer: o mínimo, e a gente entende todas as linhas. Não achou? Clique em "Limpar tudo" nos filtros. Não existe naquela máquina? Plano B, seção 1: dotnet new web --no-https.');

  s = novo('CONTEUDO', PS);
  s.addText('Nome, pasta e uma caixa marcada', { placeholder: 'title' });
  await imagem(s, AI('vs_criar_nome.png'), 0.6, 1.35, 7.4, 4.3, 'A janela Configurar seu novo projeto, com três marcas: nome, local e a caixa mesmo diretório', { topo: true });
  tresCartoes(s, 8.3, 4.4, 1.35, 1.4, 1.24, [['1. O nome', 'MeuPrimeiroServidor', 'FaFont', C.accent1], ['2. A pasta', 'BE\\Aula17', 'FaFolderOpen', C.accent2], ['3. Marque a caixa', 'tudo numa pasta só', 'FaCheckSquare', C.accent3]], 21);
  destaqueFinal(s, 'Sem espaço e sem acento no nome.', 5.95, 0.95, 34);
  s.addNotes('AO VIVO. A caixa 3 é novidade: "Colocar a solução e o projeto no mesmo diretório". Com ela marcada, o .csproj fica na pasta MeuPrimeiroServidor, e o Terminal acha o projeto na AT05. Sem ela, há duas pastas com o mesmo nome, uma dentro da outra, e muita gente abre a errada.');

  s = novo('CONTEUDO', PS);
  s.addText('Hoje, sem HTTPS', { placeholder: 'title' });
  await imagem(s, AI('vs_criar_sem_https.png'), 0.6, 1.35, 7.4, 4.3, 'A janela Informações adicionais, com duas marcas: .NET 10.0 e a caixa Configurar para HTTPS, desmarcada', { topo: true });
  tresCartoes(s, 8.3, 4.4, 1.35, 1.4, 1.24, [['1. .NET 10.0', 'já vem escolhido', 'FaCogs', C.accent1], ['2. Desmarque', 'Configurar para HTTPS', 'FaLockOpen', C.accent4], ['Criar', 'e esperar um pouco', 'FaRocket', C.accent3]], 21);
  destaqueFinal(s, 'Cliente e servidor estão no mesmo computador.', 5.95, 0.95, 34);
  s.addNotes('AO VIVO. O HTTPS embaralha a conversa para ninguém ler no caminho (Aula 13). Num site publicado, é indispensável. Aqui não há caminho, e ele pediria um certificado que trava o começo. Esqueceu de desmarcar? Na janela preta aparecem dois endereços: use o que começa com http. Ou crie de novo.');

  s = novo('CONTEUDO', PS);
  s.addText('Ctrl + F5: a janela preta é o servidor', { placeholder: 'title' });
  await imagem(s, AI('janela_do_servidor.png'), 0.6, 1.35, 7.4, 2.5, 'A janela do servidor, com uma marca em Now listening on: http://localhost:5080', { topo: true });
  await imagem(s, await perto(AI('nav_hello.png'), 'hello.png'), 8.2, 1.35, 4.5, 2.5, 'O navegador em localhost:5080 com o texto Hello World!', { topo: true });
  await imagem(s, AI('vs_botao_executar.png'), 0.6, 4.3, 8.9, 0.85, 'A barra do Visual Studio, com uma marca no botão Iniciar Sem Depurar', { topo: true, esquerda: true });
  txt(s, 'Ou este botão', { x: 10.75, y: 4.3, w: 1.95, h: 0.8, fontSize: 21, bold: true, color: C.accent4, valign: 'middle' });
  destaqueFinal(s, '“Estou ouvindo em...” Qual é a sua porta?', 5.65, 1.1, 36);
  s.addNotes('AO VIVO, com todos ligando ao mesmo tempo. Comemore: é o primeiro servidor de cada um. "Now listening on" quer dizer "estou ouvindo em". A porta é sorteada: a sua é diferente da do colega e do caderno. Todos anotam. A primeira vez pode demorar uns segundos. Se o Windows perguntar do firewall, pode cancelar: só este computador vai usar. Todos têm o Hello World na tela antes de seguir.');

  s = novo('ATIVIDADE', PS);
  s.addText('Só isto faz um servidor', { placeholder: 'title' });
  codigo(s, ['var builder = WebApplication.CreateBuilder(args);', 'var app = builder.Build();', '', 'app.MapGet("/", () => "Hello World!");', '', 'app.Run();'], 0.6, 1.4, 12.1, 3.7, 27, 'middle');
  destaqueFinal(s, 'O que cada linha faz? Escreva um palpite.', 5.5, 1.15, 38);
  s.addNotes('3 min, em silêncio, na tabela da Parte D. Não explique ainda. Quem quiser traduz: builder é construtor; build, construir; map, mapear; run, rodar. Pergunte: "em que linha está o Hello World! que vocês viram?".');

  s = novo('CONTEUDO', PS);
  s.addText('Prepara, monta, combina e liga', { placeholder: 'title' });
  await imagem(s, AI('quatro_linhas.png'), 0.6, 1.15, 12.1, 5.6, 'As quatro linhas: prepara, monta, combina este endereço com esta resposta, liga e fica esperando pedidos', { moldura: false });
  s.addNotes('4 min. Uma linha por vez, e a turma corrige o próprio palpite na terceira coluna. Por que var? O nome do tipo é comprido, e o lado direito já diz (Aula 10). args são textos que alguém pode passar ao ligar: aqui fica como está. Nas APIs prontas das Aulas 13 a 16, os nomes eram preparo e servidor: são as mesmas duas linhas.');

  s = novo('CONTEUDO', PS);
  s.addText('A linha que é sua', { placeholder: 'title' });
  codigo(s, ['app.MapGet("/", () => "Hello World!");'], 0.6, 1.4, 12.1, 1.1, 32, 'middle');
  tabela(s, [['A peça', 'O que ela diz'], ['.MapGet', '“Quando chegar um GET...'], ['"/"', '...neste endereço...'], ['() =>', '...faça isto:'], ['"Hello World!"', 'responda com este texto.”']], 0.6, 2.75, 12.1, [4.2, 7.9], { tam: 26, rowH: 0.62, monoCol: 0 });
  destaqueFinal(s, 'A seta é a da Aula 10. Hoje, os parênteses vão vazios.', 6.1, 0.8, 29);
  s.addNotes('3 min. É a expressão lambda da Aula 10 (jogador => jogador.Gols > 3). Lá, ela recebia um jogador. Aqui, a resposta não precisa de nenhum dado: os parênteses ficam vazios. Leia a tabela como uma frase só, com a turma repetindo.');

  s = novo('ATIVIDADE', PS);
  s.addText('Um endereço, uma linha', { placeholder: 'title' });
  codigo(s, [linha('AT03_MeuPrimeiroServidor', 'app.MapGet("/",'), linha('AT03_MeuPrimeiroServidor', 'app.MapGet("/placar"'), '', 'app.Run();'], 0.6, 1.4, 12.1, 2.4, 23, 'middle');
  tresAoLado(s, 4.1, 1.35, [['Feche', 'a janela preta', 'FaPowerOff', C.accent4], ['Mude', 'o código e salve', 'FaPencilAlt', C.accent1], ['Ligue', 'Ctrl + F5', 'FaPlay', C.accent3]], 22);
  destaqueFinal(s, 'Depois, crie um endereço só seu.', 5.8, 1.05, 38);
  s.addNotes('10 min. Primeiro trocam a frase do "/". Depois, o /placar. Depois, um endereço da pessoa. A linha nova vai ANTES do app.Run(). O endereço no navegador: localhost, a sua porta, barra, placar. Deu 404? A linha está embaixo do Run, ou o servidor é o antigo. Quem terminar cria mais um.');

  s = novo('ATIVIDADE', PS);
  s.addText('Feche a janela preta e atualize a página', { placeholder: 'title' });
  await imagem(s, await perto(AI('nav_placar.png'), 'placar.png'), 0.6, 1.4, 7.2, 3.6, 'O navegador em localhost:5080/placar com o texto Azul 3 x 1 Verde', { topo: true });
  tresCartoes(s, 8.1, 4.6, 1.4, 1.4, 1.24, [['O que aconteceu?', '', 'FaQuestionCircle', C.accent1], ['Cadê o servidor?', '', 'FaServer', C.accent4], ['E o colega?', 'ele consegue abrir o seu?', 'FaUsers', C.accent2]], 23);
  destaqueFinal(s, 'Quem espera os pedidos quando o programa fecha?', 5.75, 1.1, 34);
  s.addNotes('Conferência, 2 min. RESPOSTAS (não projetar): o navegador não consegue conectar; o servidor ERA aquela janela; não, localhost é sempre o próprio computador (Aula 13). Ninguém espera: o app.Run() é que ficava esperando.');

  s = novo('CONTEUDO', PS);
  s.addText('O seu código é o passo 3', { placeholder: 'title' });
  await imagem(s, AI('do_pedido_a_resposta.png'), 0.6, 1.1, 12.1, 5.0, 'O cliente manda GET /placar. O framework recebe, acha a linha, chama o seu código e embala a resposta', { moldura: false });
  destaqueFinal(s, 'Em que passo nasceria um 404?', 6.25, 0.72, 30);
  s.addNotes('3 min. Conte com o dedo na figura. RESPOSTA (não projetar): no 2, quando ele não acha a linha. Nesse caso, o passo 3 nem acontece. Volte aos cartões da AT02: quais estão nos passos 1, 2 e 4? Todos os "já vem pronto".');

  s = novo('ESCURO', PS);
  secao(s, 'Intervalo', 'Na volta, o servidor entrega a lista do time.', 'FaCoffee', 'Intervalo de 15 min, não letivo. Deixe o Visual Studio aberto. Aproveite para ajudar quem não conseguiu criar o projeto: a pasta MeuPrimeiroServidor do Plano B está pronta (porta 5080). Entregue a AT08 a quem você decidiu apoiar. O Material Teórico pode ser distribuído agora.');

  // ===== E4
  const ET = 'Os endereços do time';
  pres.addSection({ title: ET });
  aberturaAtividade(ET, { n: 4, titulo: 'Os endereços do time', formato: 'AT04 · individual, conferência em dupla · 35 min', icone: 'FaListUl',
    ensinado: ['Devolver uma lista do C#', 'O que o framework faz sem você pedir'], ferramenta: ['O projeto da AT03', 'Pasta AT04_ParaCopiar', 'Navegador e Insomnia'],
    esperado: ['Uma previsão antes do teste', 'A lista em JSON', 'Seis testes conferidos'], conduzir: 'peça a previsão antes de ligar. O susto do JSON é o melhor momento da aula.',
    notas: 'E4 · 35 min · slides 25 a 30. AT04: abertura 5, Parte A 10, Parte B 8, Parte C 9, conferência 3. Apoio: AT08, no lugar da AT04, por sua indicação. Quem terminar: AT07.' });

  s = novo('CONTEUDO', ET);
  s.addText('A lista você já sabe fazer', { placeholder: 'title' });
  codigo(s, ['List<Jogador> elenco = new List<Jogador>', '{', '    new Jogador("Lia", "Gol", 0),', '    new Jogador("Bia", "Pivô", 5),', '    new Jogador("Caio", "Ala", 3)', '};'], 0.6, 1.4, 12.1, 3.2, 26, 'middle');
  tresAoLado(s, 4.9, 1.2, [['Jogador.cs', 'copie para o projeto', 'FaFileCode', C.accent1], ['Elenco.txt', 'cole embaixo do Build', 'FaPaste', C.accent3], ['Os nomes', 'troque, se quiser', 'FaPencilAlt', C.accent2]], 20);
  frase(s, 'É uma classe com construtor e uma List. Nada novo.', 6.3, C.accent2, 27);
  s.addNotes('Parte A, 10 min. Mostre onde fica a pasta do projeto: botão direito no nome do projeto, Abrir Pasta no Explorador de Arquivos. Copiou o Jogador.cs para lá, ele aparece no Gerenciador de Soluções. A lista vai DEPOIS da linha do Build e ANTES dos MapGet. Erro CS0246 em Jogador: o arquivo foi para outra pasta.');

  s = novo('ATIVIDADE', ET);
  s.addText('O que vai aparecer no navegador?', { placeholder: 'title' });
  codigo(s, ['app.MapGet("/jogadores", () => ________ );'], 0.6, 1.5, 12.1, 1.3, 32, 'middle');
  tresAoLado(s, 3.15, 1.5, [['Com aspas', 'sai a palavra', 'FaQuoteLeft', C.accent5], ['Sem aspas', 'sai a lista', 'FaListUl', C.accent1], ['Mas...', 'com que cara?', 'FaQuestionCircle', C.accent2]], 23);
  destaqueFinal(s, 'Escreva a previsão. Só depois, Ctrl + F5.', 5.1, 1.2, 37);
  s.addNotes('Parte B, 8 min, com o desafio do /artilheiro. RESPOSTA (não projetar): elenco, sem aspas. Ouça duas previsões em voz alta antes de alguém ligar. Previsões comuns: "vai aparecer List<Jogador>", "vai dar erro". O /artilheiro usa OrderByDescending e First, da Aula 10.');

  s = novo('CONTEUDO', ET);
  s.addText('Quem escreveu este JSON?', { placeholder: 'title' });
  await imagem(s, D('nav_jogadores.png'), 0.6, 1.35, 12.1, 3.4, 'O navegador em localhost:5080/jogadores com a lista em JSON: Lia, Bia e Caio', { topo: true });
  destaqueFinal(s, 'Na Aula 11, você chamou o conversor. Hoje, quem chamou?', 5.1, 1.1, 31);
  frase(s, 'E repare: Nome virou nome.', 6.4, C.accent2, 27);
  s.addNotes('2 min, depois que a maioria testou. RESPOSTA (não projetar): o framework. Você devolveu a lista, e ele embalou (passo 4 da figura). Um texto sai como texto; uma lista ou um objeto sai como JSON. A primeira letra fica minúscula: é o costume do JSON.');

  s = novo('ATIVIDADE', ET);
  s.addText('Teste o que você não escreveu', { placeholder: 'title' });
  tabela(s, [['', 'O pedido, no Insomnia', 'O que voltou?', 'Eu ou o framework?'], ['1', 'GET /xyz', '', ''], ['2', 'POST /placar', '', ''], ['3', 'GET /placar', 'Content-Type:', ''], ['4', 'GET /jogadores', 'Content-Type:', ''], ['5', 'GET /jogadores', 'Nome virou...', ''], ['6', 'GET /jogadores', 'quem está na lista', '']], 0.6, 1.4, 12.1, [0.7, 4.6, 3.7, 3.1], { tam: 23, rowH: 0.62, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'O endereço começa com localhost e a sua porta.', 6.0, 0.95, 32);
  s.addNotes('Parte C, 9 min. É a prova dos cartões da AT02. O Content-Type está na aba Headers da RESPOSTA, à direita (Aula 15). RESPOSTAS (não projetar): 404; 405; text/plain; application/json; nome; os jogadores da pessoa. O 404 vem com o corpo vazio: nas APIs das Aulas 15 e 16, alguém escreveu a mensagem.');

  s = novo('CONTEUDO', ET);
  s.addText('Você escreveu a resposta. Só ela', { placeholder: 'title' });
  await imagem(s, D('tela_03_metodo_errado.png'), 0.6, 1.35, 12.1, 2.75, 'O Insomnia com POST em /placar e a resposta 405 Method Not Allowed', { topo: true });
  tabela(s, [['O framework', 'Você'], ['404, 405, as etiquetas, o JSON, a letra minúscula', 'os endereços e os jogadores']], 0.6, 4.3, 12.1, [7.6, 4.5], { tam: 25, rowH: 0.62 });
  destaqueFinal(s, 'Quantas linhas suas para o 405 existir?', 5.9, 1.0, 36);
  s.addNotes('Conferência, 3 min. RESPOSTA (não projetar): nenhuma. Cinco dos seis testes foram trabalho do framework. Pergunte: "se o site fosse de uma loja de jogos, o que mudaria no Program.cs?": a lista, a classe e os MapGet. As três outras linhas ficam iguais.');

  // ===== E5
  const PF = 'A peça de fora';
  pres.addSection({ title: PF });
  s = novo('CONTEUDO', PF);
  s.addText('Você conta assim para um amigo?', { placeholder: 'title' });
  await imagem(s, await perto(AI('nav_sem_pacote.png'), 'sem_pacote.png'), 0.6, 1.4, 12.1, 3.3, 'O navegador em /ultimo-jogo com o texto Último jogo: 24/12/2026 00:00:00', { topo: true });
  destaqueFinal(s, 'Alguém já escreveu o código que resolve isso.', 4.95, 1.1, 36);
  frase(s, 'E deixou pronto, de graça, para todos.', 6.3, C.accent2, 28);
  s.addNotes('E5 · 30 min · slides 31 a 40. 1 min. Pergunte: "como você diria isso a um amigo?". ("Há três dias", "faz três dias".) Quantas linhas para programar isso, com ontem, semana passada, um mês? Muitas. DateTime é o tipo do C# que guarda dia e hora: aqui basta saber isso.');

  aberturaAtividade(PF, { n: 5, titulo: 'A peça de fora', formato: 'AT05 · individual, conferência em dupla · 29 min', icone: 'FaBoxOpen',
    ensinado: ['Escolher um pacote', 'Instalar pelo Terminal', 'Onde o projeto anota', 'O que é uma dependência'], ferramenta: ['Página do NuGet', 'Terminal, na pasta do projeto', 'Visual Studio'],
    esperado: ['Quatro perguntas respondidas', 'A linha nova no .csproj', '/ultimo-jogo em português de gente'], conduzir: 'ninguém instala antes de responder às quatro perguntas.',
    notas: 'AT05: quatro perguntas 5, antes do pacote 3, instalar 8, usar 7, conferência 6. PC p. 48, 1.4.3 Gerenciamento de dependências. Sem internet: Plano B, seção 2, com a pasta Pacotes.' });

  s = novo('ATIVIDADE', PF);
  s.addText('Antes de instalar, quatro perguntas', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['O que ele faz?', 'e eu preciso disso?', C.accent1], ['Quem fez?', 'o nome do autor', C.accent3], ['Qual versão?', 'a que foi testada', C.accent2], ['Qual licença?', 'o que o autor deixa fazer', C.accent5]], { tam: 26, tamT: 26, wT: 4.0 });
  destaqueFinal(s, 'nuget.org/packages/Humanizer.Core.pt-BR', 6.05, 0.85, 31);
  s.addNotes('5 min. São as perguntas da Aula 13 de Lógica (Guia do Visual Studio, seção 19). RESPOSTAS (não projetar): escreve datas e números do jeito que a gente fala; Humanizer; 3.0.10; MIT. Há versão mais nova na página? Fique com a 3.0.10: é a que foi testada, e a sala inteira vê a mesma coisa. Confira o nome letra por letra: existem pacotes com nomes parecidos.');

  s = novo('ATIVIDADE', PF);
  s.addText('Instalar é um comando', { placeholder: 'title' });
  terminal(s, ['dotnet add package Humanizer.Core.pt-BR --version 3.0.10'], 0.6, 1.4, 12.1, 0.95, 24);
  await imagem(s, AI('terminal_instalar.png'), 0.6, 2.6, 7.6, 3.1, 'O Terminal com a instalação do pacote, até a linha restaurado', { topo: true });
  tresCartoes(s, 8.5, 4.2, 2.6, 1.02, 0.9, [['Na pasta certa', 'a que tem o .csproj', 'FaFolderOpen', C.accent1], ['Letra por letra', 'ou copie do caderno', 'FaSpellCheck', C.accent3], ['Deu certo?', '“restaurado”, no fim', 'FaCheck', C.accent2]], 18);
  destaqueFinal(s, 'Explorador de Arquivos, botão direito, Abrir no Terminal.', 5.95, 0.95, 31);
  s.addNotes('AO VIVO, depois a turma. 8 min para a Parte C inteira. Feche o servidor antes. "Não foi possível localizar um projeto": está na pasta errada. "Não há versões disponíveis": nome errado. NU1301: sem internet; use a pasta Pacotes com --source. Quem prefere a janela do Visual Studio: Guia do Visual Studio, seção 19.');

  s = novo('CONTEUDO', PF);
  s.addText('O projeto anota a peça', { placeholder: 'title' });
  await imagem(s, AI('vs_pacote_no_csproj.png'), 0.6, 1.35, 12.1, 4.1, 'O arquivo .csproj com a linha PackageReference, Humanizer.Core.pt-BR, versão 3.0.10', { topo: true });
  destaqueFinal(s, 'É a lista de compras. Quem recebe o projeto baixa por ela.', 5.8, 1.1, 32);
  s.addNotes('2 min. Dois cliques no nome do projeto. É o XML da Aula 16. O pacote é do PROJETO, e não do computador: em outro projeto, instala de novo. O Git guarda esta linha, e não os arquivos do pacote.');

  s = novo('CONTEUDO', PF);
  s.addText('Pediu um. Vieram dois', { placeholder: 'title' });
  await imagem(s, AI('um_pacote_vieram_dois.png'), 0.6, 1.2, 12.1, 3.95, 'O seu projeto pede Humanizer.Core.pt-BR, que precisa de Humanizer.Core. O pacote de que outro precisa se chama dependência', { moldura: false });
  terminal(s, ['dotnet list package --include-transitive'], 0.6, 5.3, 12.1, 0.8, 24);
  frase(s, 'Instalar um é confiar em todos os que vêm junto.', 6.3, C.accent2, 28);
  s.addNotes('2 min. A palavra é DEPENDÊNCIA (PC p. 48, 1.4.3). Transitivo, no Terminal, quer dizer "veio por causa de outro". Pergunte: "e se aquele segundo pacote tivesse um problema de segurança?". Teria o seu projeto também. Por isso as quatro perguntas.');

  s = novo('ATIVIDADE', PF);
  s.addText('Agora, usar', { placeholder: 'title' });
  codigo(s, ['using Humanizer;', '', linha('AT05_MeuPrimeiroServidor', 'DateTime'), ...linha('AT05_MeuPrimeiroServidor', 'app.MapGet("/ultimo-jogo"').replace('=> $', '=>\n    $').split('\n')], 0.6, 1.4, 12.1, 2.7, 25, 'middle');
  tresAoLado(s, 4.4, 1.3, [['using', 'na primeira linha', 'FaPlug', C.accent1], ['.Humanize()', 'você chama', 'FaPhone', C.accent3], ['/narrador', '3.ToWords()', 'FaMicrophone', C.accent2]], 22);
  destaqueFinal(s, 'Teste também com -1 e com -400.', 6.0, 0.95, 35);
  s.addNotes('Parte D, 7 min. O endereço já existe, desde a Parte B: só entra o .Humanize() dentro das chaves. Falta o using: CS1061. Tem o using e falta o pacote: CS0246. Apareceu em inglês? O Windows está em inglês: Plano B, seção 3. O /narrador é da pessoa: o placar por extenso.');

  s = novo('CONTEUDO', PF);
  s.addText('Do jeito que a gente fala', { placeholder: 'title' });
  await imagem(s, await perto(D('nav_com_pacote.png'), 'com_pacote.png'), 0.6, 1.35, 5.95, 2.1, 'O navegador em /ultimo-jogo com o texto Último jogo: 3 dias atrás', { topo: true });
  await imagem(s, await perto(D('nav_narrador.png'), 'narrador.png'), 6.75, 1.35, 5.95, 2.1, 'O navegador em /narrador com o texto Azul três, Verde um!', { topo: true });
  tabela(s, [['No código', 'No site'], ['AddDays(-1)', 'ontem'], ['AddDays(-400)', 'um ano atrás']], 0.6, 3.6, 12.1, [6.0, 6.1], { tam: 25, rowH: 0.62, monoCol: 0 });
  destaqueFinal(s, 'Quantas linhas você escreveu para isso?', 5.85, 1.0, 36);
  s.addNotes('Conferência, 2 min. Quase nenhuma: um using e um .Humanize(). O /narrador: $"Azul {3.ToWords()}, Verde {1.ToWords()}!". Quem quer outra conta: -40, -7. Número positivo fala do futuro ("em 4 dias").');

  s = novo('CONTEUDO', PF);
  s.addText('Quem chama quem?', { placeholder: 'title' });
  await imagem(s, AI('quem_chama_quem.png'), 0.6, 1.1, 12.1, 5.0, 'Biblioteca, a bola: o seu código chama a biblioteca. Framework, o campeonato: o framework chama o seu código', { moldura: false });
  destaqueFinal(s, 'Hoje você usou os dois no mesmo arquivo. Onde?', 6.25, 0.72, 30);
  s.addNotes('2 min. RESPOSTAS (não projetar): Humanize() é a biblioteca: você chama, na hora que quer. O MapGet é o framework: você deixa combinado, e ele chama quando chega um pedido. É a mesma bola e o mesmo campeonato da Aula 14, e é o item N6 da ficha.');

  s = novo('CONTEUDO', PF);
  s.addText('Eu não chamei. Ele chamou', { placeholder: 'title' });
  await imagem(s, D('quem_chama.png'), 0.6, 1.35, 12.1, 2.4, 'A janela do servidor: a cada pedido, a linha O framework chamou o meu código', { topo: true });
  tresAoLado(s, 4.0, 1.35, [['Liguei', 'nada aconteceu', 'FaPlay', C.accent5], ['Abri /placar', 'uma linha', 'FaGlobe', C.accent1], ['Abri de novo', 'mais uma linha', 'FaRedo', C.accent2]], 22);
  destaqueFinal(s, 'O seu código só roda quando chega um pedido.', 5.7, 1.1, 36);
  s.addNotes('AO VIVO, 2 min. Projeto Demonstracao_QuemChama, porta 5080. Ligue e mostre: nenhuma linha ">>>". Abra /placar: aparece uma. Atualize três vezes: mais três. Aperte Ctrl + C na janela: a última linha do Program.cs só aparece agora, porque estava depois do app.Run(). Sem tempo? Use a tela deste slide.');

  // ===== E6
  const DZ = 'Do zero, sem ajuda';
  pres.addSection({ title: DZ });
  s = novo('CONTEUDO', DZ);
  s.addText('Agora é com você', { placeholder: 'title' });
  await imagem(s, AI('cria_roda_instala.png'), 0.6, 1.2, 12.1, 4.3, 'Cria: ASP.NET Core Vazio, sem HTTPS. Roda: Ctrl + F5 e o navegador responde. Instala: dotnet add package e o .csproj mostra', { moldura: false });
  destaqueFinal(s, 'A API da Horizonte vai começar exatamente assim.', 5.85, 1.05, 34);
  s.addNotes('E6 · 45 min · slides 41 a 47. 1 min. Os três verbos são o critério BE-SA3-CR02. Na SA4 (Aula 19 em diante), o projeto da oficina nasce de um projeto vazio. Hoje cada um prova que sabe começar.');

  aberturaAtividade(DZ, { n: 6, titulo: 'Do zero, sem ajuda', formato: 'AT06 · individual · 45 min', icone: 'FaUserCheck', avaliacao: true,
    ensinado: ['Criar, rodar e instalar, sem ajuda', 'BE-SA3-CR02: sim ou ainda não'], ferramenta: ['Visual Studio, Terminal e navegador', 'Caderno e material: pode consultar', 'Folha da AT06'],
    esperado: ['Um projeto novo, rodando', 'Dois endereços da pessoa', 'Um pacote instalado e usado'], conduzir: 'se você disser o comando, anote no V6. Problema da máquina não é ajuda.',
    notas: 'AT06: enunciado 3, sozinho 32, Git 5, conferência 5. Instrumento: lista de verificação do ambiente (Critérios, seção 3). Comece a circular pelas pessoas que você ainda não observou na SA3 (BE-CS04).' });

  s = novo('ATIVIDADE', DZ);
  s.addText('O site do jogo ou do esporte que você gosta', { placeholder: 'title' });
  passos(s, ['Um projeto novo, com um nome seu', 'O endereço / com uma frase de boas-vindas', 'Dois endereços seus. Um devolve uma lista', 'O pacote Humanizer.Core.pt-BR 3.0.10, instalado e usado'], 0.6, 1.4, 12.1, 0.86, 1.02, 26);
  destaqueFinal(s, 'Pode consultar o caderno e o material. Ninguém diz o comando.', 5.75, 1.1, 29);
  s.addNotes('Leia junto, 2 min. Não vale o time da aula nem o jogo de corrida do Material Teórico. Vale lista de textos: List<string>. Perguntou "posso olhar o meu projeto da AT05?": pode, e deve. Assistente de IA e colega: hoje, não. Diga por quê: "quero saber o que VOCÊ já faz".');

  s = novo('ATIVIDADE', DZ);
  s.addText('A lista que eu vou conferir na sua tela', { placeholder: 'title' });
  tabela(s, [['', 'No meu projeto...'], ['V1', 'sei a versão do .NET'], ['V2', 'o projeto foi criado do zero, hoje'], ['V3', 'ele roda, e o / responde'], ['V4', 'dois endereços meus; um devolve uma lista'], ['V5', 'o pacote está no .csproj e um endereço usa'], ['V6', 'fiz sem ninguém me dizer o comando']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 25, rowH: 0.62, negritoCol0: true });
  destaqueFinal(s, 'Marque a coluna “Eu” e me chame.', 6.0, 0.95, 36);
  s.addNotes('Deixe este slide projetado durante os 32 minutos. A conferência leva uns 90 segundos por pessoa: atualize a página dela, abra o .csproj, olhe um endereço. Turma grande não cabe em 32 minutos: comece por quem terminou cedo e use também os 10 minutos finais. Quem sobrar: V2, V4 e V5 pelos arquivos, depois da aula; V3 no começo da Aula 18 (Critérios, seção 3).');

  s = novo('ATIVIDADE', DZ);
  s.addText('Travou? Leia a mensagem inteira', { placeholder: 'title' });
  tabela(s, [['O que aparece', 'Onde olhar'], ['error CS1002', 'no número da linha'], ['404 num endereço seu', 'antes ou depois do Run?'], ['a frase antiga', 'a janela preta é a antiga?'], ['não localizou um projeto', 'em que pasta está o Terminal?'], ['Humanizer não encontrado', 'está instalado neste projeto?']], 0.6, 1.4, 12.1, [5.6, 6.5], { tam: 25, rowH: 0.7 });
  destaqueFinal(s, 'Caderno, material, mensagem. Depois, o docente.', 6.0, 0.95, 34);
  s.addNotes('Projete se muita gente travar ao mesmo tempo. São perguntas, e não respostas: não contam como ajuda no V6. Se você precisar dizer o comando ou mostrar a linha, ajude sem demora e anote "com ajuda". Isso não é castigo: a pessoa refaz na recuperação (Critérios, seção 5).');

  s = novo('ATIVIDADE', DZ);
  s.addText('Terminou? Guarde no Git', { placeholder: 'title' });
  terminal(s, ['git init', 'dotnet new gitignore', 'git add .', 'git commit -m "Primeiro projeto web"'], 0.6, 1.4, 12.1, 2.7, 27);
  tresAoLado(s, 4.4, 1.3, [['Na pasta', 'do projeto novo', 'FaFolderOpen', C.accent1], ['gitignore', 'antes do add', 'FaBan', C.accent2], ['git status', 'pasta limpa?', 'FaCheck', C.accent3]], 22);
  destaqueFinal(s, 'As pastas bin e obj foram junto?', 6.0, 0.95, 36);
  s.addNotes('5 min, só para quem já tem a lista pronta. Não entra no critério. RESPOSTA (não projetar): não, o gitignore deixou de fora. A ordem importa: gitignore antes do add. Pediu nome e e-mail? Configure só neste projeto, como na Aula 1. O GitHub fica para a Aula 19. Terminou tudo? AT07.');

  s = novo('ATIVIDADE', DZ);
  s.addText('Mostre para a pessoa do lado', { placeholder: 'title' });
  emLinha(s, 1.45, 3.1, [['Um endereço', 'do qual você gostou', 'FaStar', C.accent1], ['Uma linha', 'que você sabe explicar', 'FaCode', C.accent3], ['Um momento', 'em que travou, e o que fez', 'FaLifeRing', C.accent2]], { tamT: 28, tam: 25 });
  destaqueFinal(s, 'Três minutos. Depois, troquem.', 5.0, 1.15, 38);
  s.addNotes('Conferência, 5 min. Enquanto conversam, confira quem falta. O terceiro cartão é observação de autonomia (BE-CS04): ouça COMO a pessoa saiu do problema. Não publique e não abra para a rede: cada um mostra no próprio computador.');

  // ===== E7
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('O palpite da Aula 16', { placeholder: 'title' });
  txt(s, '4', { x: 0.6, y: 1.35, w: 4.2, h: 3.7, fontSize: 200, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  codigo(s, ['var builder = WebApplication.CreateBuilder(args);', 'var app = builder.Build();', 'app.MapGet("/", () => "Hello World!");', 'app.Run();'], 5.0, 1.6, 7.7, 3.2, 17, 'middle');
  destaqueFinal(s, 'Quem chegou perto? E por que cabe em tão pouco?', 5.35, 1.2, 35);
  s.addNotes('E7 · 15 min · slides 48 a 53. 2 min. Peça os palpites anotados no canto do caderno. RESPOSTA (não projetar): porque o framework faz o resto. São sete cartões da AT02 em três linhas que ninguém precisou escrever.');

  s = novo('CONTEUDO', FI);
  s.addText('Quem prepara, começa sem sustos', { placeholder: 'title' });
  linhas(s, 1.4, 1.0, 1.18, [['No jogo', 'aquecer, conferir o uniforme e a bola', C.accent3], ['Na oficina', 'conferir a ferramenta e a peça antes de ligar', C.accent2], ['No código', 'conferir a versão, a pasta e a internet', C.accent1]], { tam: 26, tamT: 25, wT: 2.9 });
  destaqueFinal(s, 'O que você vai conferir antes de começar um projeto?', 5.2, 1.2, 34);
  s.addNotes('3 min. É a Educação para o Trabalho de hoje (PC p. 28): Planejamento e Organização do Trabalho. Ouça duas respostas. Uma boa resposta traz algo que atrapalhou hoje: a pasta errada, a porta, a janela antiga.');

  s = novo('CONTEUDO', FI);
  s.addText('Onde estamos na pesquisa', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa3.png'), 0.6, 1.15, 12.1, 4.95, 'As seis aulas da SA3, com a aula 17 em destaque', { moldura: false });
  destaqueFinal(s, 'O que você viu hoje muda o seu voto provisório?', 6.25, 0.72, 29);
  s.addNotes('2 min. Volte à folha da AT01. Alguém mudou de ideia? O que viu hoje é um dado sobre o ASP.NET Core: "criei e rodei em 15 minutos". Mas cuidado: ninguém testou os outros dois no computador. Isso também precisa aparecer no parecer.');

  s = novo('CONTEUDO', FI);
  s.addText('A próxima aula fecha a pesquisa', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['O parecer', 'a dupla recomenda um framework e defende', 'FaBalanceScale', C.accent1], ['A prova prática', 'HTTP no Insomnia, das Aulas 13 a 16', 'FaClipboardCheck', C.accent2], ['Traga', 'as três fichas e o “lado a lado” de hoje', 'FaClone', C.accent3]], { tamT: 27, tam: 22 });
  destaqueFinal(s, 'Releia: o quadro da Aula 15 e a tabela de rotas da 16.', 4.85, 1.1, 32);
  frase(s, 'Falta ficha? Combine hoje até quando.', 6.25, C.accent2, 26);
  s.addNotes('3 min. A Aula 18 é a avaliação somativa da SA3. Diga o que será pedido, sem mostrar a prova: mandar pedidos, ler códigos e etiquetas, consertar endereço; e um parecer curto, com fonte. A nota e o peso dependem do Regimento (PEN-04): não prometa números. Quem deve fichas: conversa particular, com data.');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['A folha da AT06', 'com nome e a coluna “Eu”', 'FaClipboardList', C.accent3], ['As janelas', 'desliguem os servidores', 'FaPowerOff', C.accent4]], 20);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Hoje eu travei e resolvi com...', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'o material, a mensagem de erro, uma pessoa ou o docente? Marque no fechamento.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'Cria, roda, instala.', 5.35, 1.3, 46);
  s.addNotes('5 min. O fechamento é individual. Recolha as folhas da AT06 com a sua coluna preenchida e os fechamentos. Os projetos ficam na pasta BE\\Aula17 de cada um. As folhas da AT01 voltam com a dupla: são usadas na Aula 18. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'Na próxima aula: o que a Horizonte deve adotar?', 'Você já tem os dados. Falta defender a escolha.', 'FaBalanceScale', 'Um segundo de silêncio e tchau. Aula 18: parecer e prova prática. Reserve o Insomnia nas máquinas.');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
