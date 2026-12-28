// Gera a apresentação da Aula 18 de BE (BE-A018): 07_Programacao_Backend/Aula_018/Apresentacao.pptx
// Uso: node slides_be_a018.js
// Empresa, escola, pessoas, marcas e preços fictícios. As telas do Edge e do Insomnia (sem conta) são reais (27/12/2026).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_018');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a018_slides', exec: path.join(__dirname, 'build', 'be_a018', 'execucoes.json'),
  titulo: 'BE — Aula 18: o parecer e a prova de HTTP', assunto: 'Programação Back-End — BE-A018',
  rodape: 'BE · Aula 18 — Entrega da SA3 · Empresa, escola, pessoas, marcas e preços são fictícios',
  tipos: ['Material'],
});
const { pres, C, novo, txt, imagem, codigo, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas, aberturaAtividade, secao, AI, GABC } = b;
const D = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });
const linha = (comeco) => { const l = GABC('AT06_SalaDeEsportes_com_total').find((x) => x.startsWith(comeco)); if (!l) throw new Error(`Sem a linha ${comeco}`); return l; };   // o código projetado é o que foi testado

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1
  const EN = 'A entrega da SA3';
  pres.addSection({ title: EN });
  s = novo('ESCURO', EN);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 18', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O parecer e a prova', { placeholder: 'title' });
  s.addText('Qual framework a Horizonte deve adotar?', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — última aula', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaBalanceScale', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 10 min · slides 1 a 4. Antes de começar: o servidor AT04_SalaDeEsportes liga nas máquinas? Postman ou Insomnia abre sem conta? O Word abre? Se não, imprima a Folha_do_Parecer_AT02. Kits da chuteira, cartões do painel, cartões e folhas da prova impressos? Quem ficou sem o V3 na Aula 17 (Critérios da Aula 17, seção 3) liga o próprio projeto agora, enquanto a turma se senta: leva um minuto por pessoa.');

  s = novo('CONTEUDO', EN);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'O parecer da chuteira', 'Em dupla, no papel'],
    ['2', 'O parecer da Horizonte', 'Em dupla'],
    ['3', 'O painel', 'A turma toda'],
    ['', 'Intervalo', ''],
    ['4', 'Prova prática de HTTP', 'Individual, no computador'],
    ['5', 'Correção, e um caminho para cada um', 'Individual'],
    ['6', 'O que eu aprendi na SA3', 'Individual, no papel']], 0.6, 1.35, 12.1, [0.8, 6.6, 4.7], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('Um minuto. E1 10 + E2 20 + E3 55 + E4 30 + E5 50 + E6 40 + E7 20 = 225 min letivos. O intervalo de 15 min fica fora da soma.');

  s = novo('CONTEUDO', EN);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', 'Mudei a frase, e o navegador mostra a antiga. O que faltou?', C.accent1], ['Verde', '() => elenco  ou  () => "elenco"?', C.accent3], ['Laranja', 'Onde o projeto anota o pacote que você instalou?', C.accent2], ['Cinza', 'Quem chama o seu MapGet: você ou ele?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('4 min. São as quatro linhas do semáforo da Aula 17. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): fechar a janela preta e ligar de novo; sem aspas, porque com aspas sai a palavra; no .csproj; ele, quando chega um pedido (Critérios da Aula 17, seção 8).');

  s = novo('CONTEUDO', EN);
  s.addText('O que eu vou olhar hoje', { placeholder: 'title' });
  tabela(s, [['', 'A pergunta', 'Quem mostra'],
    ['O parecer', 'Compara três, com quatro critérios ou mais, e recomenda um com razões do caso?', 'A dupla, e cada pessoa explica'],
    ['As fontes', 'Dá para conferir cada dado?', 'A dupla'],
    ['A prova', 'Os pedidos chegaram certos? Você explica o que aconteceu?', 'Cada pessoa'],
    ['O caminho', 'Como você procura quando não sabe?', 'Cada pessoa, nas seis aulas']], 0.6, 1.4, 12.1, [2.1, 6.4, 3.6], { tam: 22, rowH: 0.86, negritoCol0: true });
  destaqueFinal(s, 'Errou no meio do caminho? Conserte. Vale o que fica no fim.', 6.05, 0.85, 29);
  s.addNotes('3 min. São os critérios BE-SA3-CR03, CR04, CR01 e CR05, com palavras simples. O CR02 (o ambiente) foi registrado na Aula 17. Diga: "ninguém recebe nota hoje; a devolutiva individual, por critério, é na Aula 19". A conversão em nota depende do Regimento (PEN-04): não prometa números.');

  // ===== E2
  const CH = 'O parecer da chuteira';
  pres.addSection({ title: CH });
  s = novo('CONTEUDO', CH);
  s.addText('“É a melhor.” Você compraria?', { placeholder: 'title' });
  linhas(s, 1.4, 1.02, 1.2, [['Um amigo', '“Compra essa, é muito boa!”', C.accent5], ['A propaganda', '“A chuteira do ano. Todo mundo quer.”', C.accent5], ['Um parecer', '“Vocês treinam na quadra. Esta é feita para quadra: está na página 4 do catálogo.”', C.accent1]], { tam: 24, tamT: 25, wT: 2.6 });
  destaqueFinal(s, 'Em qual deles você gastaria o dinheiro do time?', 5.3, 1.15, 34);
  s.addNotes('E2 · 20 min · slides 5 a 10. 2 min. Ouça duas respostas e pergunte "o que o terceiro tem que os outros não têm?". Eles vão dizer: a página, a quadra. São a fonte e o "por isso". Não explique ainda: o próximo slide dá nome.');

  s = novo('CONTEUDO', CH);
  s.addText('Uma razão tem três pedaços', { placeholder: 'title' });
  await imagem(s, AI('fato_fonte_por_isso.png'), 0.6, 1.25, 12.1, 4.2, 'Fato: quatro pessoas jogam juntas no Gol de Rua. Fonte: manual do jogo, página 2. Por isso: o campeonato é de duplas, por isso cabem duas por partida', { moldura: false });
  destaqueFinal(s, 'Fato, fonte, por isso.', 5.75, 1.1, 42);
  s.addNotes('3 min. É a primeira frase da aula. Fale devagar, com os dedos: um, dois, três. O teste do "e daí?": leia só o fato, "quatro pessoas jogam juntas", e pergunte à turma "e daí?". Quem responde está fazendo o "por isso".');

  aberturaAtividade(CH, { n: 1, titulo: 'O parecer da chuteira', formato: 'AT01 · em dupla, no papel · 15 min', icone: 'FaFileAlt',
    ensinado: ['Os três pedaços de uma razão', 'Conferir um número na fonte', 'Consertar uma razão fraca'], ferramenta: ['Kit: catálogo e parecer', 'Caderno, AT01'],
    esperado: ['Os três defeitos achados', 'Duas razões reescritas', 'A regra que cada defeito quebra'], conduzir: 'não diga onde está o erro. Pergunte: “você conferiu este número no catálogo?”.',
    notas: 'AT01, 15 min depois desta abertura: conferir 6, consertar 5, correção 4. Formativa, sem registro. É o ensaio do parecer: quem acha o defeito no parecer dos outros acha no próprio.' });

  s = novo('ATIVIDADE', CH);
  s.addText('Três defeitos escondidos', { placeholder: 'title' });
  await imagem(s, D('kit_catalogo.png'), 0.6, 1.3, 4.0, 4.5, 'A página do catálogo Passe Certo 2027, com o piso, o preço e a garantia de três chuteiras', { topo: true });
  await imagem(s, D('kit_parecer.png'), 4.6, 1.3, 4.0, 4.5, 'O parecer da chuteira, com seis partes', { topo: true });
  tresCartoes(s, 8.7, 4.0, 1.3, 1.55, 1.38, [['Um', 'está na tabela', 'FaTable', C.accent1], ['Dois', 'estão nas razões', 'FaListOl', C.accent2], ['A razão 1', 'está certa: é o modelo', 'FaCheck', C.accent3]], 21);
  destaqueFinal(s, 'Confira cada número. Leia cada razão em voz alta.', 6.05, 0.85, 31);
  s.addNotes('11 min. RESPOSTAS (não projetar agora): 1, na tabela, a Quadra Max está por R$ 150, e o catálogo diz R$ 170 (p. 7); 2, a razão 2 é opinião, sem fato e sem fonte; 3, a razão 3 tem fato e fonte, e falta o "por isso". Quem terminar cedo responde à pergunta 4: a recomendação mudou? Então por que consertar?');

  s = novo('ATIVIDADE', CH);
  s.addText('O que cada defeito quebra', { placeholder: 'title' });
  tabela(s, [['Onde', 'O defeito', 'O que falta'], ['Tabela, preço', 'R$ 150. O catálogo diz R$ 170', 'O fato está errado'], ['Razão 2', '“Todo mundo está usando”', 'Fato, fonte e por isso'], ['Razão 3', '“Garantia de 6 meses [3]”', 'Por isso... e daí?']], 0.6, 1.4, 12.1, [2.8, 5.6, 3.7], { tam: 25, rowH: 0.85, negritoCol0: true });
  destaqueFinal(s, 'A Quadra Max continua ganhando. Então por que consertar?', 5.35, 1.2, 33);
  s.addNotes('Correção, 2 min. A pergunta do rodapé é a mais importante. RESPOSTA: porque, se a empresa acha UM número errado, deixa de confiar em todos. Acertar o nome não basta; tem de dar para confiar no caminho.');

  s = novo('ATIVIDADE', CH);
  s.addText('Uma razão que convence', { placeholder: 'title' });
  linhas(s, 1.4, 1.25, 1.45, [['Fato e fonte', 'Ela custa R$ 170 [2].', C.accent1, '1'], ['Por isso', 'O time pode gastar até R$ 180, por isso ela cabe no dinheiro.', C.accent2, '2']], { tam: 27, tamT: 26, wT: 2.6 });
  destaqueFinal(s, 'E a garantia? “E daí?” Quem termina a frase?', 4.6, 1.1, 34);
  frase(s, 'Agora, o parecer é de vocês.', 6.1, C.accent2, 28);
  s.addNotes('2 min. A razão 2 pode ser o preço, como aqui. Peça a uma dupla a razão 3. Uma boa resposta: "A garantia é de 6 meses [3], o dobro da Campo Pro. O time treina três vezes por semana, por isso, se ela abrir no primeiro semestre, a troca não custa nada". Vale qualquer texto com os três pedaços.');

  // ===== E3
  const PA = 'O parecer da Horizonte';
  pres.addSection({ title: PA });
  s = novo('CONTEUDO', PA);
  s.addText('As seis partes do parecer', { placeholder: 'title' });
  await imagem(s, AI('partes_do_parecer.png'), 0.6, 1.2, 8.9, 5.5, 'As seis partes: a pergunta, o caso, a comparação, a recomendação, quando seria outro e as fontes', { moldura: false, esquerda: true });
  tresCartoes(s, 9.75, 2.95, 1.35, 1.75, 1.55, [['Preparam', '1, 2 e 3', 'FaSearch', C.accent1], ['Responde', 'a 4', 'FaBullseye', C.accent2], ['Conferem', '5 e 6', 'FaCheckDouble', C.accent3]], 21);
  s.addNotes('E3 · 55 min · slides 11 a 17. 2 min. São as mesmas seis partes do parecer da chuteira. De uma a duas páginas. O modelo em Word já tem os títulos e as tabelas: as dicas em cinza são para trocar. Quem prefere escrever à mão usa a folha. Entregue agora o Material Teórico: a seção 4 tem um parecer inteiro, de outro tema.');

  aberturaAtividade(PA, { n: 2, titulo: 'O parecer da Horizonte', formato: 'AT02 · em dupla, com uma parte individual · 55 min', icone: 'FaFileSignature', avaliacao: true,
    ensinado: ['Três frameworks, quatro critérios', 'Razões ligadas ao caso (CR03)', 'Fonte em cada dado (CR04)'], ferramenta: ['Word, com o modelo, ou a folha', 'Fichas e “lado a lado”', 'Internet, só para conferir'],
    esperado: ['Uma a duas páginas', 'Um nome e duas razões, ou mais', 'Uma parte escrita por cada pessoa'], conduzir: 'não diga qual é o melhor nem se a escolha está certa. Pergunte “e daí?” e “de onde veio?”.',
    notas: 'AT02, 55 min: orientar 5, escrever 40, parte individual 5, trocar e conferir 5. Instrumento: lista P1 a P8 (Critérios, seção 4). Dupla que trava na folha em branco recebe a AT07, com começos de frase, já nos primeiros minutos. Quem não trouxe fichas trabalha com as da dupla; sem nenhuma, usa os dados do Plano B, e isso fica anotado.' });

  s = novo('ATIVIDADE', PA);
  s.addText('O caso é quem decide', { placeholder: 'title' });
  linhas(s, 1.35, 0.98, 1.12, [['A', 'O sistema só funciona no computador em que foi instalado', C.accent1, 'A'], ['B', 'O supervisor quer o navegador; o Front-End quer os dados', C.accent1, 'B'], ['C', 'A equipe programa em C#; os servidores são Windows', C.accent1, 'C'], ['D', 'O sistema precisa de suporte por vários anos', C.accent1, 'D']].map((x) => ['', x[1], x[2], x[3]]), { tam: 27, wT: 0.1 });
  destaqueFinal(s, 'Uma razão boa termina num destes fatos.', 5.95, 0.95, 34);
  s.addNotes('1 min. São os quatro fatos da Aula 13, também no caderno. "Por isso" sempre aponta para uma letra. Um dado sem letra pode ser verdade e não servir para a Horizonte.');

  s = novo('ATIVIDADE', PA);
  s.addText('O relógio da dupla', { placeholder: 'title' });
  tabela(s, [['Minuto', 'O que fazer', 'Pronto quando...'], ['0 a 8', 'A pergunta e o caso', 'há dois fatos que pesam'], ['8 a 20', 'A comparação', 'nenhum espaço vazio'], ['20 a 32', 'A recomendação', 'um nome e duas razões, ou mais'], ['32 a 40', 'As fontes', 'todo número tem uma linha'], ['40 a 45', 'Quando seria outro: cada pessoa escreve a sua', 'duas situações diferentes'], ['45 a 50', 'Trocar com outra dupla', 'P1 a P8 marcados']], 0.6, 1.35, 12.1, [1.8, 5.9, 4.4], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [5] });
  destaqueFinal(s, 'No minuto 20, troquem quem escreve.', 6.05, 0.85, 32);
  s.addNotes('Deixe este slide projetado durante a escrita. Avise nos minutos 8, 20, 32 e 40. Passe em todas as duplas até o minuto 20 e olhe só a tabela: três nomes, os mesmos critérios, um número em cada dado. Entre 20 e 32, leia uma razão de cada dupla e pergunte "e daí?". Se muitas duplas travarem na comparação, mostre o próximo slide.');

  s = novo('CONTEUDO', PA);
  s.addText('Completo ou enxuto?', { placeholder: 'title' });
  await imagem(s, AI('completo_ou_enxuto.png'), 0.6, 1.15, 12.1, 4.6, 'Enxuto: a quadra aberta. Completo: o clube com as regras da casa. ASP.NET Core e Spring Boot começam pequenos. Django, Laravel e Rails trazem quase tudo', { moldura: false });
  destaqueFinal(s, 'A Horizonte precisa de quanta coisa pronta?', 6.0, 0.95, 34);
  s.addNotes('2 min, no minuto 20 ou antes, se precisar destravar. PC p. 50, 7.2 Modelos e tipos. É uma observação que já está nas fichas ("completo ou enxuto?"). Pode virar um critério da dupla, com a fonte. Os dois lados têm custo: no completo, aprender o jeito da casa; no enxuto, escolher e juntar as peças.');

  s = novo('CONTEUDO', PA);
  s.addText('Agora, sem combinar', { placeholder: 'title' });
  await imagem(s, AI('mudou_o_caso.png'), 0.6, 1.2, 12.1, 3.9, 'Os mesmos três jogos e três casos diferentes. Mudou o caso, mudou a escolha', { moldura: false });
  destaqueFinal(s, 'Se ... mudasse, eu recomendaria ..., porque ...', 5.3, 0.95, 36);
  frase(s, 'Cinco minutos. Cada pessoa escreve uma situação diferente.', 6.4, C.accent2, 27);
  s.addNotes('Minutos 40 a 45. É a parte 5, individual. Mostra se cada pessoa entendeu a RAZÃO da escolha, e ajuda no CR03 de cada uma. No Word: uma escreve na tela e a outra num papel, e depois passam para o arquivo. Uma situação igual à da outra pessoa? Peça outra.');

  s = novo('ATIVIDADE', PA);
  s.addText('Troquem o parecer e confiram', { placeholder: 'title' });
  tabela(s, [['', 'No parecer deles...'], ['P1 e P2', 'três frameworks, quatro critérios ou mais, os mesmos para todos'], ['P3 e P4', 'um nome, e duas razões que citam a Horizonte'], ['P5', 'cada pessoa escreveu quando seria outro'], ['P6 e P7', 'todo dado com número; toda fonte com quem fez, página, endereço e dia'], ['P8', 'números e datas iguais aos das fichas']], 0.6, 1.4, 12.1, [1.9, 10.2], { tam: 23, rowH: 0.7, negritoCol0: true });
  destaqueFinal(s, 'Achou um “falta”? Mostre onde. Eles consertam.', 6.0, 0.95, 33);
  s.addNotes('5 min. A outra dupla marca a coluna dela na folha do caderno. Você NÃO recolhe agora: o parecer é entregue no fim do painel, e até lá pode ser corrigido. É a recuperação contínua. Anote as duplas com muitos "falta" em P6 e P7: são as primeiras que você vai ouvir.');

  // ===== E4
  const PN = 'O painel';
  pres.addSection({ title: PN });
  aberturaAtividade(PN, { n: 3, titulo: 'O painel', formato: 'AT03 · a turma toda · 30 min', icone: 'FaUsers',
    ensinado: ['Defender uma escolha em um minuto', 'Fazer uma boa pergunta', 'Mudar de ideia por causa de um fato'], ferramenta: ['O parecer', 'Cartão do tema', 'Cartões “E se...”'],
    esperado: ['As duas pessoas falam', 'Uma razão ouvida de cada tema', 'O parecer entregue no fim'], conduzir: 'você é o moderador: dá a palavra e marca o tempo. Não diga quem ganhou.',
    notas: 'E4 · 30 min · slides 18 a 23. Painel temático (MSEP p. 123): o moderador abre e combina as regras, cada participante faz a sua síntese, a turma pergunta, e o moderador fecha com um resumo. Regras e preparo 4, falas 16, perguntas e "e se..." 7, resumo 3. Falar em público não é critério: quem não quer falar para a turma defende para você.' });

  s = novo('CONTEUDO', PN);
  s.addText('Quatro temas, uma pergunta', { placeholder: 'title' });
  await imagem(s, AI('painel.png'), 0.6, 1.15, 12.1, 4.55, 'Quatro mesas: linguagem, suporte, Windows e API. Quatro momentos: um minuto por dupla, perguntas, e se, resumo', { moldura: false });
  destaqueFinal(s, 'Qual framework a Horizonte deve adotar?', 5.95, 1.0, 36);
  s.addNotes('2 min. Entregue um cartão de tema por dupla, distribuindo os quatro temas pela sala. Duplas com o mesmo tema falam em seguida. A dupla defende a escolha DELA, olhando pelo tema do cartão. Três minutos de preparo é muito: dois bastam, porque o texto já está pronto.');

  s = novo('ATIVIDADE', PN);
  s.addText('O nosso minuto', { placeholder: 'title' });
  linhas(s, 1.4, 1.2, 1.4, [['Uma pessoa', 'diz o fato e a fonte: “o suporte vai até..., está na página...”', C.accent1, '1'], ['A outra pessoa', 'diz o por isso: “o sistema precisa durar, por isso...”', C.accent2, '2'], ['As duas', 'dizem o nome que recomendam', C.accent3, '3']], { tam: 25, tamT: 25, wT: 3.1 });
  destaqueFinal(s, 'Leia menos. Olhe mais.', 5.75, 1.05, 38);
  s.addNotes('2 min de preparo e 16 de falas: um minuto por dupla, para 16 duplas. Turma maior ou menor? Divida 16 minutos pelo número de duplas. Use um cronômetro que todos vejam. Enquanto falam, marque na ficha (Critérios, seção 5): citou fonte? disse o "por isso"? as duas falaram?');

  s = novo('ATIVIDADE', PN);
  s.addText('O mural da turma', { placeholder: 'title' });
  tabela(s, [['', 'Recomendaram', 'A razão mais forte'], ['Linguagem', '', ''], ['Suporte', '', ''], ['Windows', '', ''], ['API em JSON', '', '']], 0.6, 1.4, 12.1, [2.8, 3.6, 5.7], { tam: 25, rowH: 0.86, negritoCol0: true });
  destaqueFinal(s, 'Duas duplas, o mesmo dado, nomes diferentes? Pode.', 6.0, 0.95, 33);
  s.addNotes('Copie este quadro na lousa e preencha enquanto falam: o nome e duas ou três palavras da razão. É comum quase todas recomendarem ASP.NET Core, porque a equipe já programa em C#. Se for assim, pergunte: "qual razão pesou mais?". Alguém recomendou outro? Ótimo: peça que a turma procure o fato que sustenta. Não corrija a escolha; corrija a razão sem fato.');

  s = novo('ATIVIDADE', PN);
  s.addText('E se...', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.95, 1.4, 1.5, 1.34, [['...a equipe programasse', 'em Python?', 'FaCode', C.accent1], ['...os servidores fossem', 'Linux, e não Windows?', 'FaServer', C.accent3], ['...o sistema fosse usado', 'só por seis meses?', 'FaHourglassHalf', C.accent2]], 23);
  tresCartoes(s, 6.75, 5.95, 1.4, 1.5, 1.34, [['...já houvesse um sistema', 'web em Java?', 'FaCoffee', C.accent1], ['...só uma tela', 'usasse os dados?', 'FaDesktop', C.accent3], ['...fosse só uma página', 'com o telefone da oficina?', 'FaPhone', C.accent2]], 23);
  destaqueFinal(s, 'Mudou o caso. A recomendação muda?', 6.0, 0.95, 36);
  s.addNotes('7 min, com as perguntas. Sorteie três cartões. Quem responde é quem ainda não falou, com 30 segundos para pensar. O que se espera ouvir está no Gabarito, seção 4. O caso do Linux é o melhor: a recomendação pode continuar a mesma, porque o ASP.NET Core também funciona em Linux; muda a RAZÃO. E, para uma página só com telefone e endereço, talvez nenhum framework seja preciso.');

  s = novo('CONTEUDO', PN);
  s.addText('O que a turma concluiu?', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['O fato que mais pesou', 'o que apareceu em mais razões?', 'FaBalanceScale', C.accent1], ['O dado que faltou', 'o que ninguém achou nas páginas?', 'FaQuestionCircle', C.accent2], ['Uma mudança', 'alguém corrigiu o parecer? Por quê?', 'FaSyncAlt', C.accent3]], { tamT: 25, tam: 23 });
  destaqueFinal(s, 'Última chance de corrigir. Depois, entreguem.', 4.9, 1.15, 34);
  frase(s, 'Os dois nomes estão no parecer?', 6.35, C.accent2, 27);
  s.addNotes('3 min. O moderador fecha com um resumo: diga em duas frases o que ouviu, sem dizer quem estava certo. Dê um minuto para a correção final. Recolha: no Word, o arquivo na pasta indicada; no papel, a folha. Só depois libere para o intervalo.');

  s = novo('ESCURO', PN);
  secao(s, 'Intervalo', 'Na volta: cada pessoa com o próprio cartão. Traga o quadro da Aula 15 e a tabela da 16.', 'FaCoffee', '15 min, fora da carga horária. Deixe nas mesas a folha da prova virada para baixo. Distribua os cartões A, B, C e D de modo que vizinhos tenham letras diferentes. Confira se a porta 5080 está livre no computador do projetor.');

  // ===== E5
  const PV = 'Prova prática de HTTP';
  pres.addSection({ title: PV });
  s = novo('CONTEUDO', PV);
  s.addText('Todo pedido tem três momentos', { placeholder: 'title' });
  await imagem(s, AI('entra_faz_sai.png'), 0.6, 1.15, 12.1, 4.55, 'Entra: POST com a ficha da Gabi. Faz: conferiu o nome, deu o número 7, guardou na lista. Sai: 201 Created e a ficha com o número', { moldura: false });
  destaqueFinal(s, 'Entra, faz, sai.', 5.95, 1.0, 42);
  s.addNotes('E5 · 50 min · slides 25 a 30. 1 min. É a segunda frase da aula. Aponte a diferença que mais confunde: "guardou na lista" é o que aconteceu DENTRO da API; "201" é o que ela CONTOU. Pergunte: "se a API guardasse e não respondesse nada, você saberia?".');

  aberturaAtividade(PV, { n: 4, titulo: 'A sala de esportes', formato: 'AT04 · prova prática, individual · 50 min', icone: 'FaPaperPlane', avaliacao: true,
    ensinado: ['Mandar os pedidos certos', 'Explicar entrada, processamento e saída', 'BE-SA3-CR01: sim ou ainda não'], ferramenta: ['Postman, Insomnia ou Pedidos.http', 'O servidor AT04_SalaDeEsportes', 'Cartão e folha da prova'],
    esperado: ['Cinco pedidos no comprovante', 'Cinco linhas na folha', 'Tentar de novo quando errar'], conduzir: 'não leia a mensagem de erro por ninguém. Pergunte: “o que a mensagem diz?”.',
    notas: 'AT04: preparar 5, prova 40, entregar 5. Prova prática (MSEP p. 128). A ferramenta é escolha da pessoa: o critério fala de enviar pedidos, e não do programa usado. Pode consultar o próprio material. Sem colega, sem internet e sem assistente de IA.' });

  s = novo('ATIVIDADE', PV);
  s.addText('Entre com o nome e o cartão', { placeholder: 'title' });
  await imagem(s, AI('nav_entrada.png'), 0.6, 1.3, 7.4, 4.3, 'O navegador com a página Sala de esportes e três marcas: nome, cartão e Começar', { topo: true });
  tresCartoes(s, 8.3, 4.4, 1.3, 1.42, 1.26, [['Copie a pasta', 'AT04_SalaDeEsportes, para BE\\Aula18', 'FaCopy', C.accent1], ['Ctrl + F5', 'a janela preta é o servidor', 'FaPlay', C.accent2], ['Nome e cartão', 'e Começar', 'FaUser', C.accent3]], 20);
  destaqueFinal(s, 'Apareceu a lista com nove fichas? Está pronto.', 5.95, 0.95, 33);
  s.addNotes('AO VIVO, 2 min. Todos juntos, no mesmo passo. "Já existe um servidor ligado neste endereço": há outra janela preta aberta, feche. O nome vai para o arquivo do comprovante, só naquele computador. Quem esquecer de escrever o nome não perde nada: os pedidos ficam guardados e entram no arquivo quando a pessoa clicar em Começar.');

  s = novo('ATIVIDADE', PV);
  s.addText('A primeira linha já está feita', { placeholder: 'title' });
  await imagem(s, AI('insomnia_ficha_1.png'), 0.6, 1.25, 12.1, 2.75, 'O Insomnia com GET em localhost:5080/api/materiais/1 e a resposta 200 OK com a ficha da bola de futsal', { topo: true });
  tabela(s, [['', 'Entra', 'Faz', 'Sai'], ['Mostre a ficha 1', 'GET /api/materiais/1, sem corpo', 'Procurou a ficha 1 e achou. Não mudou nada', '200 OK, com a ficha em JSON']], 0.6, 4.45, 12.1, [2.4, 3.4, 3.6, 2.7], { tam: 19, rowH: 0.55, negritoCol0: true });
  destaqueFinal(s, 'Faça este pedido agora. Voltou a bola de futsal?', 6.05, 0.85, 31);
  s.addNotes('AO VIVO, 2 min. Todos fazem o pedido de exemplo na própria ferramenta. Quem não conseguir tem um problema de ferramenta, e não de prova: resolva já. No Pedidos.http, é clicar em "Enviar solicitação", em cima do GET. Só comece a contar os 40 minutos quando todos tiverem visto a bola de futsal.');

  s = novo('CONTEUDO', PV);
  s.addText('Uma missão por vez', { placeholder: 'title' });
  await imagem(s, AI('prova_em_passos.png'), 0.6, 1.2, 12.1, 3.6, 'Quatro passos: entre, peça, escreva, confira. Repita os passos 2, 3 e 4 em cada missão. São 40 minutos', { moldura: false });
  tresAoLado(s, 4.95, 1.2, [['Pode', 'usar o seu material', 'FaBook', C.accent3], ['Pode', 'errar e tentar de novo', 'FaRedo', C.accent3], ['Hoje, não', 'colega, internet e IA', 'FaBan', C.accent4]], 20);
  frase(s, 'Bagunçou a lista? Desligue e ligue o servidor. O comprovante continua.', 6.35, C.accent2, 23);
  s.addNotes('Deixe este slide projetado durante os 40 minutos. Circule. Olhe por cima do ombro se a pessoa escreve a linha logo depois do pedido: quem deixa para o fim esquece. Se alguém travar 5 minutos no mesmo erro, leia a mensagem JUNTO e pergunte de quem é a vez. Isso é mediação. Dizer o método ou o endereço é resposta: anote. Avise com 20 e com 35 minutos.');

  s = novo('ATIVIDADE', PV);
  s.addText('Antes de entregar, o comprovante', { placeholder: 'title' });
  await imagem(s, AI('nav_comprovante.png'), 0.6, 1.3, 7.6, 3.6, 'O navegador com a página Comprovante da prova de HTTP, com hora, pedido e código', { topo: true });
  tresCartoes(s, 8.4, 4.3, 1.3, 1.25, 1.1, [['Os cinco estão lá?', 'com o código esperado', 'FaListOl', C.accent1], ['Copie o arquivo', 'o que tem o seu nome', 'FaFileAlt', C.accent2], ['Entregue', 'a folha e o cartão', 'FaHandPaper', C.accent3]], 20);
  destaqueFinal(s, 'Tentativas erradas aparecem. Não tem problema nenhum.', 5.3, 1.0, 31);
  s.addNotes('5 min. O comprovante mostra o que foi pedido e o código que voltou. Ele NÃO explica nada: a explicação está na folha. Diga onde copiar o arquivo (pasta da rede ou pen drive). Ele tem o nome da pessoa: não vai para o GitHub. O programa Conferir_Comprovantes.ps1 lê todos os arquivos de uma pasta e mostra quais missões chegaram certas (Guia, seção 5).');

  // ===== E6
  const CO = 'Correção e caminhos';
  pres.addSection({ title: CO });
  s = novo('CONTEUDO', CO);
  s.addText('As cinco missões, no cartão A', { placeholder: 'title' });
  tabela(s, [['', 'Entra', 'Faz', 'Sai'], ['1', 'GET ...?esporte=Futsal', 'Procura os de futsal. Não muda nada', '200, três fichas'], ['2', 'POST, com a ficha inteira', 'Confere, dá um número e guarda', '201, a ficha 10'], ['3', 'PATCH .../3, só a quantidade', 'Acha a ficha 3 e troca só esse campo', '200, a ficha inteira'], ['4', 'DELETE .../7', 'Acha a ficha 7 e tira da lista', '204, sem corpo'], ['5', 'GET .../40', 'Procura e não acha. Não muda nada', '404, um aviso']], 0.6, 1.35, 12.1, [0.7, 4.2, 4.6, 2.6], { tam: 21, rowH: 0.72, negritoCol0: true });
  destaqueFinal(s, 'No seu cartão, o que muda? Os números. O raciocínio é o mesmo.', 6.0, 0.95, 28);
  s.addNotes('E6 · 40 min · slides 31 a 38. Correção coletiva, 10 min, com as folhas já entregues. ESTE SLIDE TEM RESPOSTAS. Os três pontos são o endereço /api/materiais. Peça a cada letra que diga uma linha do seu cartão. Pergunte em cada uma: "o que mudou dentro da sala de esportes?". Nas missões 1 e 5, nada.');

  s = novo('CONTEUDO', CO);
  s.addText('PUT pela metade', { placeholder: 'title' });
  codigo(s, ['PUT /api/materiais/2', '', '{', '  "nome": "Colete azul",', '  "quantidade": 11', '}'], 0.6, 1.4, 5.9, 2.6, 18, 'middle');
  codigo(s, b.TELA('AT04_SalaDeEsportes', b.EXEC['AT04_SalaDeEsportes'].execucoes.findIndex((e) => e.caso === 'PUT pela metade')), 6.8, 1.4, 5.9, 2.6, 18, 'middle');
  destaqueFinal(s, 'Voltou 200. O que se perdeu?', 4.3, 1.0, 36);
  tresAoLado(s, 5.55, 1.15, [['PATCH', 'só o que mudou', 'FaPen', C.accent3], ['PUT', 'a ficha inteira', 'FaFileAlt', C.accent1], ['200', 'não garante tudo', 'FaExclamation', C.accent4]], 21);
  s.addNotes('3 min. Resposta real do servidor da prova. O colete azul era de Futsal, armário 1. Ficou sem esporte e no armário 0. Por isso o quarto passo é CONFERIR. Quem usou PUT com a ficha inteira fez a missão 3 certo: vale igual. Pergunte: "quem apertou F5 na lista teria visto?".');

  s = novo('CONTEUDO', CO);
  s.addText('Duas ideias para levar', { placeholder: 'title' });
  linhas(s, 1.4, 1.35, 1.6, [['404 na missão 5', 'O primeiro número é 4: a vez é de quem pediu. O servidor funcionou.', C.accent1, '1'], ['Site e web service', 'A página é para uma pessoa ver. A API é para outro programa usar: é o web service.', C.accent3, '2']], { tam: 25, tamT: 25, wT: 3.6 });
  destaqueFinal(s, 'HTTP: o combinado do pedido e da resposta.', 5.0, 1.15, 36);
  s.addNotes('2 min. São as respostas da Parte B da folha. Pergunte antes de mostrar. "O 404 é um erro do servidor?": não, ele respondeu o que devia. Ligação com o que vem: na SA4, o Front-End vai usar a API da oficina; é o fato B do caso.');

  s = novo('CONTEUDO', CO);
  s.addText('Agora, um caminho para cada um', { placeholder: 'title' });
  s.addShape(pres.shapes.LINE, { x: 6.65, y: 1.5, w: 0, h: 3.9, line: { color: C.accent5, width: 1.5, dashType: 'dash' }, objectName: 'Divisão' });
  tresCartoes(s, 0.6, 5.8, 1.45, 1.35, 1.2, [['Ficou algo aberto?', 'refaça só essa parte', 'FaRedo', C.accent2], ['Outro cartão, outro tema', 'o mesmo critério', 'FaClone', C.accent2], ['Explique o que mudou', 'em um minuto', 'FaComments', C.accent2]], 22);
  tresCartoes(s, 6.95, 5.75, 1.45, 1.35, 1.2, [['Tudo certo?', 'olhe a API por dentro', 'FaSearch', C.accent1], ['Ache as linhas', 'que você usou por fora', 'FaCode', C.accent1], ['Crie um endereço', 'que soma as quantidades', 'FaPlus', C.accent1]], 22);
  destaqueFinal(s, 'Recuperar é parte da aula. Não é castigo.', 5.8, 1.05, 34);
  s.addNotes('2 min. Chame as pessoas em particular, sem ler nomes em voz alta. Você já sabe por onde começar: olhou as folhas à medida que chegavam e rodou o Conferir_Comprovantes.ps1. Comece por quem errou o pedido. Mais de um terço com o CR01 aberto? Então a recuperação é de todos: corrija mais uma missão junto e aplique o cartão E em dupla (Critérios, seção 7).');

  aberturaAtividade(CO, { n: 5, titulo: 'Recuperação', formato: 'AT05 · individual, por indicação · 30 min', icone: 'FaRedo', avaliacao: true,
    ensinado: ['Só o critério que ficou aberto', 'Com outro cartão ou outro tema'], ferramenta: ['A parte marcada da Recuperacao_SA3', 'O servidor da prova ou o parecer'],
    esperado: ['O que faltava, refeito', 'A explicação do que mudou'], conduzir: 'comece por quem errou o pedido, e não só a explicação. Três minutos por pessoa.',
    notas: 'Recuperação paralela (MSEP p. 157 e BE-SA3, seção 18). Parte 1: HTTP, com os cartões E ou F. Parte 2: o ambiente, com a loja de jogos. Partes 3 e 4: o parecer. Parte 5: autonomia, começa hoje e continua na SA4. O que não couber fica combinado, com data; prazo e nota seguem o Regimento (PEN-04).' });

  aberturaAtividade(CO, { n: 6, titulo: 'Por dentro do servidor', formato: 'AT06 · complementar, individual · 30 min', icone: 'FaCode',
    ensinado: ['Ler um servidor maior que o seu', 'Achar quem decide o 404', 'Criar um endereço que soma'], ferramenta: ['Uma cópia do AT04_SalaDeEsportes', 'Visual Studio e navegador', 'Caderno, AT06'],
    esperado: ['As quatro linhas achadas', 'GET /api/total respondendo'], conduzir: 'deixe explorar. Pergunte: “qual destas linhas você já sabe escrever?”.',
    notas: 'AT06, sem nota. É a ponte para a SA4: a sala de esportes tem a mesma forma da API que eles vão escrever. Só começa quem já entregou a prova. Trabalham numa cópia, para não estragar o comprovante.' });

  s = novo('ATIVIDADE', CO);
  s.addText('Você já conhece estas linhas', { placeholder: 'title' });
  codigo(s, [linha('app.MapGet("/api/materiais", '), '', linha('app.MapGet("/api/materiais/{id:int}"'), '', '// e aqui? GET /api/total'], 0.6, 1.45, 12.1, 3.0, 16, 'middle');
  tresAoLado(s, 4.75, 1.3, [['MapGet', 'como na Aula 17', 'FaCheck', C.accent3], ['{id:int}', 'aqui vai o número', 'FaHashtag', C.accent1], ['Sum', 'como na Aula 10', 'FaPlus', C.accent2]], 22);
  destaqueFinal(s, 'Some as quantidades de toda a lista.', 6.3, 0.72, 29);
  s.addNotes('Só para quem está na AT06. São duas linhas reais do Program.cs da prova. O {id:int} é assunto da Aula 20: diga só "o número que vem no endereço entra nesta variável". Dica, se travarem: a lista inteira é cadastro.Listar(null, null), e o Sum pede uma lambda.');

  s = novo('ATIVIDADE', CO);
  s.addText('61 peças na sala', { placeholder: 'title' });
  codigo(s, ['app.MapGet("/api/total", () =>', '    cadastro.Listar(null, null)', '        .Sum(material => material.Quantidade));'], 0.6, 1.45, 8.4, 2.7, 17, 'middle');
  txt(s, '61', { x: 9.0, y: 1.45, w: 3.7, h: 2.7, fontSize: 130, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'O pedido novo foi para o comprovante. Quem anotou?', 4.45, 1.15, 33);
  frase(s, 'Uma linha só cuida disso: app.Use(comprovante.Anotar)', 5.95, C.accent1, 26);
  s.addNotes('2 min, no fim da AT06, só com quem fez. ESTE SLIDE TEM RESPOSTAS. No arquivo, é uma linha só; aqui está quebrada para caber. O Use é uma parada por onde TODO pedido passa antes de chegar ao endereço. O nome disso (middleware) vem na SA4. Hoje basta a ideia: o framework deixa pôr alguém na porta.');

  // ===== E7
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('ATIVIDADE', FI);
  s.addText('Quando eu não sei, o que eu faço?', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['', 'Procuro, comparo e confiro. Sei dizer por que confiei', C.accent3, '4'], ['', 'Procuro no material e leio a mensagem antes de perguntar', C.accent1, '3'], ['', 'Procuro quando alguém me diz onde', C.accent2, '2'], ['', 'Espero alguém me dizer a resposta', C.accent5, '1']], { tam: 26, wT: 0.1 });
  destaqueFinal(s, 'Autoavaliação: oito minutos, individual, no papel.', 6.05, 0.85, 32);
  s.addNotes('E7 · 20 min · slides 39 a 44. Autoavaliação, 8 min (MSEP p. 129). É a BE-CS04, demonstrar autonomia (PC p. 49). Só você lê. Diga: "não existe resposta certa; eu quero saber como você se vê". Ela ajuda no nível do BE-SA3-CR05, mas não decide sozinha: o que pesa são os fatos anotados desde a Aula 13.');

  s = novo('CONTEUDO', FI);
  s.addText('O que eu vi hoje', { placeholder: 'title' });
  passos(s, ['Um ponto forte da turma', 'Um ponto para treinar', 'Na Aula 19: a sua devolutiva, por critério, em particular', 'Ficou algo aberto? A folha diz o quê, e nós combinamos quando'], 0.6, 1.45, 12.1, 0.85, 1.0, 25);
  destaqueFinal(s, 'Dúvida sobre a sua avaliação? Pergunte ao docente.', 5.75, 1.05, 31);
  s.addNotes('5 min. Devolutiva coletiva, sem nomes. Sugestões de ponto forte: a turma confere o número antes de escrever; mudou o parecer por causa de uma pergunta. Sugestões de ponto a treinar: o "por isso"; dizer o que a API FEZ, e não só o código; escrever a ficha inteira no PUT. Não fale de nota: a conversão segue o Regimento (PEN-04).');

  s = novo('CONTEUDO', FI);
  s.addText('Seis aulas, uma pergunta respondida', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa3.png'), 0.6, 1.15, 12.1, 4.95, 'As seis aulas da SA3, com a aula 18 em destaque', { moldura: false });
  destaqueFinal(s, 'O que você sabe explicar hoje que não sabia na Aula 13?', 6.25, 0.72, 28);
  s.addNotes('2 min. Ouça duas respostas. Se alguém citar a pesquisa, e não o código, comemore: é a BE-CS04 aparecendo.');

  s = novo('CONTEUDO', FI);
  s.addText('A próxima API é a sua', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['Hoje', 'uma API pronta, e você do lado de fora', 'FaDoorOpen', C.accent5], ['Aula 19', 'um projeto vazio e a primeira rota da oficina', 'FaSeedling', C.accent3], ['SA4', 'a API de ordens de serviço da Horizonte', 'FaIndustry', C.accent2]], { tamT: 28, tam: 23 });
  destaqueFinal(s, 'Traga: o projeto da SA2 e “As rotas da oficina”, da Aula 16.', 4.85, 1.15, 31);
  frase(s, 'O curso segue com ASP.NET Core. O seu parecer continua valendo.', 6.3, C.accent2, 24);
  s.addNotes('2 min. Quem recomendou outro framework pode perguntar por que o curso usa ASP.NET Core. Responda com um "por isso": a turma já programa em C#, por isso segue com ele. É a mesma razão do caso. Isso não diminui o parecer de ninguém.');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['A autoavaliação', 'com nome, entregue na minha mão', 'FaClipboardList', C.accent3], ['As janelas', 'desliguem os servidores', 'FaPowerOff', C.accent4]], 20);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Conferiu?', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'O parecer, com os dois nomes. A folha da prova, com o cartão. O arquivo do comprovante.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'Fato, fonte, por isso. Entra, faz, sai.', 5.35, 1.3, 42);
  s.addNotes('3 min. O fechamento é individual. Recolha tudo antes de abrir a porta. Laboratório compartilhado? Depois da aula, apague das máquinas os arquivos Comprovante_, que têm nomes. Depois da aula: Guia do Docente, seção 6: comprovantes, pareceres, níveis e a devolutiva da Aula 19.');

  s = novo('ESCURO', FI);
  secao(s, 'SA3 entregue', 'Na próxima aula, a oficina ganha a sua API.', 'FaFlagCheckered', 'Um segundo de silêncio e tchau. Aula 19: projeto da API, planejamento e primeira rota. Preencha a devolutiva individual da SA3 antes dela.');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
