// Gera a apresentação da Aula 15 de BE (BE-A015): 07_Programacao_Backend/Aula_015/Apresentacao.pptx
// Uso: node slides_be_a015.js
// Empresa, pessoas, times e dados fictícios. As telas do Insomnia (sem conta), do Edge e do portal são reais (27/12/2026).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_015');
const EXECUCOES = path.join(__dirname, 'build', 'be_a015', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a015_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 15: de quem é a vez?', assunto: 'Programação Back-End — BE-A015',
  rodape: 'BE · Aula 15 — De quem é a vez? · Empresa, pessoas, times e dados são fictícios',
  tipos: ['Jogador'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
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
  const AQ = 'De quem é a vez?';
  pres.addSection({ title: AQ });
  s = novo('ESCURO', AQ);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 15', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('De quem é a vez?', { placeholder: 'title' });
  s.addText('200, 201, 204, 400, 404... O que esses números têm em comum?', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Qual framework a Horizonte deve adotar?', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaHashtag', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 15 min · slides 1 a 6. A pergunta ficou do fim da Aula 14. Não responda: a turma descobre no jogo (AT02). Antes de começar: o Insomnia abre sem conta nas máquinas? Se não abrir, use o plano B do Guia (seção 7): a aula inteira pelo Pedidos_da_Aula_015.http ou pelo Postman.');

  s = novo('CONTEUDO', AQ);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'De quem é a vez?', 'Individual, no papel'],
    ['2', 'Jogo dos códigos: primeiro tempo', 'Grupos de três ou quatro'],
    ['3', 'Provocar cada família', 'Em dupla, no Insomnia'],
    ['', 'Intervalo', ''],
    ['4', 'Mude uma etiqueta', 'Em dupla, no Insomnia'],
    ['5', 'Que tipo é este arquivo?', 'Em dupla, no navegador'],
    ['6', 'Meu quadro de consulta', 'Individual, no papel'],
    ['7', 'Jogo dos códigos: a final', 'Os mesmos grupos']], 0.6, 1.35, 12.1, [0.8, 6.0, 5.3], { tam: 20, rowH: 0.56, negritoCol0: true, destaque: [4] });
  s.addNotes('Um minuto. E1 15 + E2 30 + E3 50 + E4 45 + E5 35 + E6 15 + E7 20 + E8 15 = 225 min letivos. O intervalo de 15 min fica fora da soma. Ninguém digita C# hoje. Avise: na final, a única consulta é o quadro que cada pessoa vai preencher durante o dia.');

  s = novo('CONTEUDO', AQ);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', 'O time Verde desistiu do campeonato. Que método? Quantos pedidos?', C.accent1], ['Verde', 'Mudou só a posição. O que vai no PATCH? E no PUT?', C.accent3], ['Laranja', 'Quero só os jogos de corrida. Onde escrevo “corrida”?', C.accent2], ['Cinza', 'Veio 415. O que eu olho primeiro?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('2 min. São as quatro frases do semáforo da Aula 14. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): DELETE, um para cada ficha; só a posição no PATCH, a ficha inteira no PUT; na query; o corpo da resposta. Se um terço ou mais parou na mesma coluna da AT06 da Aula 14, troque este slide por um pedido novo da seção 3 dos Critérios da Aula 14 (5 min) e corte o item 2 da AT01.');

  aberturaAtividade(AQ, { n: 1, titulo: 'De quem é a vez?', formato: 'AT01 · individual, no papel · 12 min', icone: 'FaPencilAlt',
    ensinado: ['Uma resposta diz quem precisa agir', 'Relembrar os códigos da Aula 14'], ferramenta: ['Lápis e papel', 'Computador fechado', 'Caderno, AT01'],
    esperado: ['Uma pessoa e uma ação por frase', 'Os sete códigos separados', 'Uma suspeita sobre o primeiro número'], conduzir: 'são 8 minutos em silêncio e 4 de conferência. Não confirme a suspeita: ela é o assunto do jogo.',
    notas: 'AT01, 12 min. As cinco frases do balcão são as cinco famílias de código, na ordem. Não conte isso ainda. Quem faltou na Aula 14 faz só o item 1.' });

  s = novo('ATIVIDADE', AQ);
  s.addText('O balcão responde', { placeholder: 'title' });
  tabela(s, [['O balcão diz', 'Quem precisa agir?', 'O que faz?'], ['“Já estou fazendo. Um minuto.”', '', ''], ['“Aqui está o seu lanche.”', '', ''], ['“Mudamos. Agora é na rua de trás.”', '', ''], ['“Faltou dizer o sabor do suco.”', '', ''], ['“A chapa quebrou.”', '', '']], 0.6, 1.4, 12.1, [6.1, 3.1, 2.9], { tam: 25, rowH: 0.72 });
  destaqueFinal(s, 'O cliente, a lanchonete ou ninguém?', 6.05, 0.9, 33);
  s.addNotes('8 min, com os itens 2 a 4 do caderno. RESPOSTAS (não projetar): ninguém ainda, espera; ninguém, come; o cliente, vai ao outro endereço; o cliente, completa o pedido; a lanchonete, conserta. Vai aparecer "a cozinha" na primeira: aceite, a ideia é que ninguém precisa MUDAR nada.');

  s = novo('ATIVIDADE', AQ);
  s.addText('Sete códigos da Aula 14', { placeholder: 'title' });
  ['200', '201', '204', '400', '404', '405', '415'].forEach((c, i) => {
    b.cartao(s, 0.6 + i * 1.75, 1.5, 1.6, 1.5, {});
    txt(s, c, { x: 0.6 + i * 1.75, y: 1.5, w: 1.6, h: 1.5, fontSize: 38, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  });
  linhas(s, 3.4, 0.85, 1.0, [['Separe', 'Quais deram certo? Quais não deram?', C.accent1], ['Olhe', 'O que cada lado tem em comum?', C.accent3]], { tam: 27, tamT: 26, wT: 2.0 });
  destaqueFinal(s, 'Quando não deu certo, quem consertou?', 5.65, 1.15, 36);
  s.addNotes('Conferência, 4 min. RESPOSTAS (não projetar): deram certo 200, 201 e 204, todos com 2; não deram 400, 404, 405 e 415, todos com 4. Quem consertou fui eu, mudando o pedido. NÃO feche a regra: "será que é sempre assim? E os que começam com 1, 3 e 5?". O jogo responde.');

  // ===== E2
  const JO = 'Jogo dos códigos';
  pres.addSection({ title: JO });
  aberturaAtividade(JO, { n: 2, titulo: 'Jogo dos códigos', formato: 'AT02 · grupos de três ou quatro · 30 min agora e 20 na final', icone: 'FaGamepad',
    ensinado: ['As cinco famílias de código', 'A regra do primeiro número', 'O que fazer com um código novo'], ferramenta: ['Kit do jogo, 3 folhas', 'Tesoura e lápis', 'Caderno, AT02'],
    esperado: ['Cartas separadas pela conversa', 'A regra dita pelo grupo', 'Cinco códigos novos acertados'], conduzir: 'carta no lugar errado? Não corrija. O número vai mostrar no passo seguinte.',
    notas: 'E2 · 30 min · slides 7 a 12: preparar 5, separar 12, descobrir 5, testar 8. Gameficação (MSEP p. 123): jogo de cartas, com o objetivo definido pela BE-CT04. Um kit por grupo: 1 folha de placas, 2 de cartas. Peça a três grupos que recortem enquanto você entrega os outros.' });

  s = novo('CONTEUDO', JO);
  s.addText('Cinco placas, dezesseis cartas', { placeholder: 'title' });
  await imagem(s, D('kit_placas.png'), 0.6, 1.3, 3.9, 5.5, 'A folha com as regras e as cinco placas: a conversa continua; ninguém precisa agir; quem pediu vai a outro lugar; quem pediu muda o pedido; quem cuida do servidor resolve', { topo: true });
  await imagem(s, D('kit_cartas.png'), 4.75, 1.3, 3.9, 5.5, 'Uma folha de cartas, cada uma com a situação, o que o servidor responde e o código no canto', { topo: true });
  passos(s, ['Placas na mesa', 'Tire uma carta', 'Leia em voz alta', 'O grupo decide'], 9.0, 1.4, 3.7, 0.85, 1.0, 23);
  b.cartao(s, 9.0, 5.55, 3.7, 1.2, {});
  txt(s, 'O número fica para depois.', { x: 9.2, y: 5.55, w: 3.3, h: 1.2, fontSize: 23, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('5 min, com o recorte. Mostre uma carta: a situação, o que o servidor responde e, no canto, o código. Peça para taparem o número com o dedo: se alguém separar pelo número, o jogo acaba sem conversa.');

  s = novo('ATIVIDADE', JO);
  s.addText('Quem precisa agir agora?', { placeholder: 'title' });
  linhas(s, 1.35, 0.78, 0.9, [['Continua', 'A conversa ainda não acabou', C.accent5], ['Ninguém', 'Deu certo. Está pronto', C.accent3], ['Quem pediu', 'Vai a outro lugar', C.accent1], ['Quem pediu', 'Muda o pedido', C.accent2], ['O servidor', 'Quem cuida dele resolve', C.accent4]], { tam: 26, tamT: 25, wT: 2.8 });
  destaqueFinal(s, 'Não concordam? Contem a situação com um jogo ou um aplicativo.', 6.0, 0.95, 28);
  s.addNotes('12 min. Circule e ouça as brigas boas: 304 (use a sua cópia), 503 (volte depois), 504 (a loja não respondeu), 403 (só juiz). Não dê a resposta: "deixem onde a maioria achar". Avise com 6 e com 10 minutos. Quem terminar antes escreve mais uma carta, com um caso que já viveu.');

  s = novo('ATIVIDADE', JO);
  s.addText('Agora, olhem os números', { placeholder: 'title' });
  passos(s, ['Olhem os números de cada coluna', 'Alguma carta destoa? Conversem e mudem de lugar', 'Escrevam o número na placa: “começa com...”', 'Copiem a tabela no caderno'], 0.6, 1.4, 12.1, 0.95, 1.1, 27);
  destaqueFinal(s, 'Qual é a regra?', 5.95, 1.0, 40);
  s.addNotes('5 min. RESPOSTAS (não projetar): 1: 100, 101; 2: 200, 201, 204, 206; 3: 301, 302, 304; 4: 400, 401, 403, 404; 5: 500, 503, 504. São 2 + 4 + 3 + 4 + 3 = 16. Peça a um grupo que diga a regra com as palavras dele, antes de mostrar o próximo slide.');

  s = novo('CONTEUDO', JO);
  s.addText('O primeiro número diz de quem é a vez', { placeholder: 'title' });
  await imagem(s, AI('cinco_familias.png'), 0.6, 1.15, 12.1, 4.95, 'As cinco famílias: 1 continua, 2 deu certo, 3 está em outro lugar, 4 o pedido tem um problema, 5 o servidor tem um problema', { moldura: false });
  destaqueFinal(s, 'Preencham a parte 1 do quadro de consulta.', 6.25, 0.72, 29);
  s.addNotes('2 min. Entregue agora o Quadro de Consulta: uma folha por pessoa. Nos livros aparece 1XX, 2XX, 3XX, 4XX e 5XX (PC p. 49). "Erro do cliente" não é "a pessoa errou": cliente é o programa que pediu. Ninguém precisa decorar os códigos: quem programa consulta. O que fica é a regra.');

  s = novo('ATIVIDADE', JO);
  s.addText('A regra funciona com código novo?', { placeholder: 'title' });
  ['202', '307', '410', '429', '502'].forEach((c, i) => {
    b.cartao(s, 0.6 + i * 2.45, 1.6, 2.3, 2.3, {});
    txt(s, c, { x: 0.6 + i * 2.45, y: 1.6, w: 2.3, h: 2.3, fontSize: 56, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  });
  destaqueFinal(s, 'Nenhum estava nas cartas. De quem é a vez?', 4.4, 1.2, 36);
  frase(s, 'O programa também faz isso quando não conhece um código.', 5.95, C.accent2, 26);
  s.addNotes('6 min, um código de cada vez; o grupo mostra com os dedos. RESPOSTAS (não projetar): 202, ninguém ("recebi, faço depois"); 307, quem pediu vai a outro lugar; 410, quem pediu ("existia e saiu"); 429, quem pediu ("vezes demais, vá mais devagar"); 502, quem cuida do servidor. A regra está na norma do HTTP (RFC 9110, seção 15): código desconhecido vale como o x00 da família.');

  // ===== E3
  const PR = 'Provocar cada família';
  pres.addSection({ title: PR });
  s = novo('CONTEUDO', PR);
  s.addText('O portal do campeonato', { placeholder: 'title' });
  await imagem(s, AI('janela_do_portal.png'), 0.6, 1.25, 12.1, 2.35, 'A janela preta do portal com seis pedidos e os códigos 101, 200, 301, 200, 404 e 500', { topo: true });
  tresAoLado(s, 3.95, 1.35, [['Ctrl + F5', 'liga o portal', 'FaPlay', C.accent3], ['Janela preta', 'não fechem', 'FaExclamationTriangle', C.accent4], ['Religou?', 'as fichas voltam', 'FaRedo', C.accent2]], 21);
  destaqueFinal(s, 'Achem aí um código de cada família.', 5.65, 1.15, 36);
  s.addNotes('E3 · 50 min · slides 13 a 23: demonstração 10, AT03 30, conferência 10. AO VIVO, 1 min: abra AT03_PortalDoCampeonato no Visual Studio, Ctrl + F5. É a API da Aula 14, com páginas e novas regras. RESPOSTA (não projetar): 101, 200, 301, 404 e 500. Aponte a última linha: o servidor anotou o erro. Volte a ela na conferência.');

  s = novo('CONTEUDO', PR);
  s.addText('Insomnia: outro programa, o mesmo pedido', { placeholder: 'title' });
  await imagem(s, T('tela_01_sem_conta.png'), 0.6, 1.25, 7.9, 3.75, 'As duas telas de abertura do Insomnia: 1, Continue; 2, Use local Scratch Pad', { topo: true });
  tresCartoes(s, 8.75, 3.95, 1.25, 1.3, 1.15, [['1 · Continue', 'a primeira tela', 'FaArrowRight', C.accent1], ['2 · Scratch Pad', 'o texto de baixo: sem conta', 'FaUserSlash', C.accent2], ['Got It', 'fecha os avisos', 'FaCheck', C.accent3]], 20);
  destaqueFinal(s, 'Ninguém cria conta. Os pedidos ficam neste computador.', 5.4, 1.1, 31);
  s.addNotes('AO VIVO, 2 min. O Insomnia (PC p. 50, 5.2.3) faz o mesmo que o Postman, e só existe em inglês. O texto "Use local Scratch Pad" fica embaixo dos botões de conta: aponte. Logo abaixo dele, a tela avisa que usar o programa é aceitar os termos de uso. Se abrir um convite, escolha "Not right now".');

  s = novo('CONTEUDO', PR);
  s.addText('À esquerda, o que vai. À direita, o que voltou', { placeholder: 'title' });
  await imagem(s, T('tela_03_pedido_e_resposta.png'), 0.6, 1.2, 12.1, 4.65, 'O Insomnia com seis marcas: 1 método, 2 endereço, 3 Send, 4 código, 5 corpo e 6 aba Headers da resposta', { topo: true });
  destaqueFinal(s, 'Onde está o código? E o corpo?', 6.05, 0.9, 33);
  s.addNotes('AO VIVO, 3 min. + Create, HTTP Request. GET, localhost:5080/api/jogadores, Send. RESPOSTA (não projetar): 4 e 5. Verde é família 2; amarelo, família 4; vermelho, família 5: a cor também conta. A aba Headers (6) é o assunto de depois do intervalo. Se a lista da esquerda atrapalhar, o botão no canto de baixo esconde.');

  s = novo('CONTEUDO', PR);
  s.addText('Um pedido que leva dados', { placeholder: 'title' });
  await imagem(s, T('tela_05_corpo.png'), 0.6, 1.2, 6.6, 5.3, 'O Insomnia com três marcas: 1 aba Body, 2 No Body, 3 JSON', { topo: true });
  tresCartoes(s, 7.6, 5.1, 1.3, 1.3, 1.15, [['1 · Body', 'a aba do corpo', 'FaFileAlt', C.accent1], ['2 · No Body', 'clique para trocar', 'FaMousePointer', C.accent3], ['3 · JSON', 'o formato da ficha', 'FaCode', C.accent2]], 22);
  b.cartao(s, 7.6, 5.35, 5.1, 1.15, {});
  txt(s, 'O programa fecha a chave } sozinho.', { x: 7.8, y: 5.35, w: 4.7, h: 1.15, fontSize: 23, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('AO VIVO, 3 min. Mostre com o Rui (Roxo, Ala, 0), não com a Gabi. No Postman eram três cliques (Body, raw, JSON); aqui são dois. Quem digitar } fica com duas chaves: a resposta é 400, "o JSON do corpo tem um erro perto da linha...". Não mostre o Plain Text: é o item 4 da AT04.');

  aberturaAtividade(PR, { n: 3, titulo: 'Provocar cada família', formato: 'AT03 · em dupla, no computador · 40 min', icone: 'FaBolt',
    ensinado: ['Errar de propósito, para conhecer', 'Ler o código e o corpo', 'Erro 4 × erro 5'], ferramenta: ['AT03_PortalDoCampeonato', 'Insomnia, sem conta', 'Navegador, com o F12'],
    esperado: ['Palpite antes de cada envio', 'Dez códigos anotados', 'A janela preta consultada no pedido 8'], conduzir: 'comemore o erro certo. No pedido 8, pergunte: “o que vocês fizeram de errado?”. Nada.',
    notas: 'AT03, 40 min: preparar 5, pedidos 25, conferência 10. A AT08 é a mesma atividade com respostas para escolher: entregue a quem você viu travar no Postman, na Aula 14, sem anunciar. Troca do mouse no pedido 5.' });

  s = novo('ATIVIDADE', PR);
  s.addText('Oito pedidos no Insomnia', { placeholder: 'title' });
  tabela(s, [['', 'O pedido', 'Palpite: 1 a 5'], ['1', 'GET /api/jogadores', ''], ['2', 'POST /api/jogadores, com a ficha sem o nome', ''], ['3', 'O mesmo, corrigido por vocês: é a Gabi', ''], ['4', 'DELETE /api/jogadores/6', ''], ['5', 'GET /api/jogadores/99', ''], ['6', 'DELETE /api/jogadores', ''], ['7', 'GET /api/sumula', ''], ['8', 'GET /api/media?time=Amarelo', '']], 0.6, 1.3, 12.1, [0.8, 8.6, 2.7], { tam: 21, rowH: 0.52, negritoCol0: true });
  destaqueFinal(s, 'Primeiro o palpite. Depois, Send.', 6.25, 0.75, 30);
  s.addNotes('Deixe na tela, 25 min com o próximo. RESPOSTAS (não projetar): 200, 400, 201 (ficha 7), 204, 404, 405, 401, 500. 415 no pedido 2? Escolheram Plain Text: diga "guardem essa, é da próxima atividade". 404 no pedido 4? Já apagaram antes: é só ligar o portal de novo.');

  s = novo('ATIVIDADE', PR);
  s.addText('Dois endereços no navegador', { placeholder: 'title' });
  passos(s, ['Abram uma aba nova e o F12, na aba Rede', 'Digitem localhost:5080/ranking', 'Digitem localhost:5080/ao-vivo e achem a linha canal', 'Leiam a coluna Status'], 0.6, 1.4, 12.1, 0.9, 1.05, 26);
  destaqueFinal(s, 'Vocês digitaram um endereço. Em qual foram parar?', 5.85, 1.1, 33);
  s.addNotes('O F12 abre ANTES do endereço: ele só anota o que passa depois. RESPOSTAS (não projetar): 301 no ranking e, logo abaixo, 200 na artilharia; 101 no canal. Não apareceu o canal? F5. Por que no navegador? O Insomnia segue o 301 sozinho e mostra só o 200 do fim; quem quiser ver lá, a aba Console conta tudo.');

  s = novo('CONTEUDO', PR);
  s.addText('Seis erros, seis motivos', { placeholder: 'title' });
  await imagem(s, AI('erros_do_pedido.png'), 0.6, 1.15, 12.1, 4.95, 'Seis erros do pedido: 400 não entendi, 401 não sei quem é você, 403 sei quem é e não pode, 404 não temos isso, 405 aqui não se faz isso, 415 não leio esse formato', { moldura: false });
  destaqueFinal(s, 'Quais vocês provocaram? Mandar igual adianta?', 6.25, 0.72, 29);
  s.addNotes('Conferência, 3 min. RESPOSTAS (não projetar): 400, 401, 404 e 405; não adianta, alguma coisa no pedido precisa mudar. Os outros dois, 403 e 415, aparecem depois do intervalo. Pergunte a três duplas: "o que vocês mudariam no pedido?".');

  s = novo('CONTEUDO', PR);
  s.addText('O mesmo erro, dois recados', { placeholder: 'title' });
  rotulo(s, 'Para quem pediu: GET /api/media?time=Amarelo, 500', 0.6, 1.25, 12.1, C.accent1);
  consoleTela(s, TELA('AT03_PortalDoCampeonato', 'AT03 média do Amarelo (500)'), 0.6, 1.7, 12.1, 1.5, 17);
  rotulo(s, 'Na janela do servidor', 0.6, 3.4, 12.1, C.accent4);
  consoleTela(s, TELA('AT03_PortalDoCampeonato', 'AT03 a tela do servidor').filter((l) => / 500 /.test(l)).slice(0, 1).map((l) => l.replace(/ {2,}/g, '   ').trim()), 0.6, 3.85, 12.1, 0.9, 19);
  destaqueFinal(s, 'Por que a resposta não conta a linha do erro?', 5.15, 1.25, 36);
  s.addNotes('Conferência, 4 min. RESPOSTAS (não projetar): quem pediu não precisa dela, e o detalhe ajuda quem quer atacar. O Amarelo não tem jogadores: o programa dividiu por zero. O pedido está certo; quem age é quem cuida do servidor. É também o que a AT07 conserta. Regra da profissão: o detalhe fica no servidor; para fora, só um aviso educado.');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte 2 do quadro de consulta', { placeholder: 'title' });
  tabela(s, [['Código', 'O que significa', 'Quem age, e o que faz'], ['404', 'Não temos isso', 'Quem pediu: confere o endereço'], ['101', '', ''], ['200, 201, 204', '', ''], ['301', '', ''], ['400, 401, 405', '', ''], ['500', '', '']], 0.6, 1.4, 12.1, [2.6, 4.9, 4.6], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [1] });
  destaqueFinal(s, 'Cada pessoa no seu. Ele é a sua consulta na final.', 6.0, 0.95, 31);
  s.addNotes('3 min, e o resto fica para a AT06. A linha do 404 é o modelo: o significado com palavras simples e uma AÇÃO. O 415 fica em branco até a AT04. Passe olhando: quem escreve só "erro" na terceira coluna ainda não disse quem age.');

  s = novo('ESCURO', PR);
  secao(s, 'Intervalo', 'Quinze minutos. Podem deixar a janela preta e o Insomnia abertos.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Confira nas folhas da AT03 se alguém ficou sem os pedidos 9 e 10: dá tempo de mostrar na volta. Separe a AT07 para quem terminou cedo.');

  // ===== E4
  const ET = 'As etiquetas do pacote';
  pres.addSection({ title: ET });
  s = novo('CONTEUDO', ET);
  s.addText('O pacote tem uma etiqueta', { placeholder: 'title' });
  await imagem(s, AI('etiquetas.png'), 0.6, 1.1, 12.1, 5.1, 'O pedido e a resposta, cada um com a primeira linha, as etiquetas e o corpo', { moldura: false });
  destaqueFinal(s, 'O entregador precisa abrir a caixa para saber o endereço?', 6.32, 0.66, 27);
  s.addNotes('E4 · 45 min · slides 24 a 30: demonstração 8, Parte A 9, Parte B 18, conferência 10. 3 min aqui. RESPOSTA (não projetar): não, ele lê a etiqueta. O nome oficial é cabeçalho, ou header (PC p. 49, 3.4). O programa cliente escreve as etiquetas sozinho. O método viaja na primeira linha; nas ferramentas, aparece junto das etiquetas (Request Method).');

  s = novo('CONTEUDO', ET);
  s.addText('Escrever uma etiqueta', { placeholder: 'title' });
  await imagem(s, T('tela_04_escrever_etiqueta.png'), 0.6, 1.2, 7.4, 5.2, 'A aba Headers do pedido, com quatro marcas: 1 Headers, 2 o nome, 3 o valor, 4 a caixinha', { topo: true });
  tresCartoes(s, 8.25, 4.45, 1.2, 1.1, 0.97, [['1 · Headers', 'à esquerda: o que vai', 'FaTags', C.accent1], ['2 · O nome', 'Accept-Language', 'FaPencilAlt', C.accent1], ['3 · O valor', 'es', 'FaPencilAlt', C.accent3], ['4 · A caixinha', 'liga e desliga', 'FaCheckSquare', C.accent2]], 20);
  destaqueFinalD(s, 'Uma de cada vez.', 8.25, 5.65, 4.45, 0.75, 26);
  s.addNotes('AO VIVO, 5 min. GET em localhost:5080/api/aviso: volta em português. Aba Headers DA ESQUERDA, Accept-Language e es, Send: volta em espanhol. Desligue a caixinha: português de novo. Não mostre o en: é da turma. Host, User-Agent e Accept já estão lá: o Insomnia escreveu.');

  aberturaAtividade(ET, { n: 4, titulo: 'Mude uma etiqueta', formato: 'AT04 · em dupla, no computador · 37 min', icone: 'FaTags',
    ensinado: ['Ler as etiquetas do próprio pedido', 'Mudar uma e ver o que acontece', 'Accept × Content-Type'], ferramenta: ['O portal ligado', 'Insomnia: Headers e Body', 'Navegador, no espelho'],
    esperado: ['Sem ela, depois com ela', 'Uma etiqueta por vez', 'As seis ligadas ao significado'], conduzir: 'mudou duas coisas juntas? Peça para voltar uma. Só assim se sabe qual fez efeito.',
    notas: 'AT04, 37 min: Parte A 9, Parte B 18, conferência 10. É um experimento: muda uma coisa, observa, desfaz. Etiqueta esquecida ligada é o erro mais comum: a lista "continua em planilha".' });

  s = novo('ATIVIDADE', ET);
  s.addText('Parte A: o espelho', { placeholder: 'title' });
  tabela(s, [['Etiqueta', 'No navegador', 'No Insomnia'], ['Host', '', ''], ['User-Agent', '', ''], ['Accept', '', ''], ['Accept-Language', '', ''], ['Authorization', '', '']], 0.6, 1.4, 12.1, [3.9, 4.1, 4.1], { tam: 25, rowH: 0.7, negritoCol0: true });
  destaqueFinal(s, 'localhost:5080/api/espelho. Quem escreveu essas etiquetas?', 5.95, 0.95, 29);
  s.addNotes('9 min. No Insomnia, antes: método GET e, em Body, No Body; senão o Content-Type do pedido anterior continua indo. RESPOSTAS (não projetar): localhost:5080 nos dois; Mozilla/5.0... Edg × insomnia/13.5.0; text/html × */*; pt-BR × não veio; Authorization não veio em nenhum. Quem escreveu foi o PROGRAMA.');

  s = novo('ATIVIDADE', ET);
  s.addText('Parte B: três etiquetas', { placeholder: 'title' });
  tabela(s, [['', 'O pedido', 'A etiqueta', 'O valor'], ['1', 'GET /api/aviso', 'Accept-Language', 'en'], ['2', 'GET /api/jogadores', 'Accept', 'text/csv'], ['3', 'GET /api/sumula', 'Authorization', 'Bearer arbitragem-2027']], 0.6, 1.4, 12.1, [0.7, 4.1, 3.3, 4.0], { tam: 24, rowH: 0.85, negritoCol0: true });
  tresAoLado(s, 5.05, 1.0, [['Sem ela', 'anotem', 'FaToggleOff', C.accent5], ['Com ela', 'anotem', 'FaToggleOn', C.accent3], ['Desliguem', 'antes da próxima', 'FaPowerOff', C.accent4]], 20);
  destaqueFinal(s, 'Crachá de verdade é segredo: não vai para o Git.', 6.3, 0.68, 28);
  s.addNotes('11 min. RESPOSTAS (não projetar): 1, o aviso em inglês; 2, a mesma lista como planilha (o Insomnia desenha uma tabela); 3, de 401 para 200, com Azul 3 x 1 Verde. "Não conheço este crachá": faltou Bearer, o espaço ou uma letra. Bearer quer dizer "quem traz isto": quem estiver com ele entra.');

  s = novo('ATIVIDADE', ET);
  s.addText('A etiqueta errada', { placeholder: 'title' });
  codigo(s, ['{ "nome": "Rui", "time": "Roxo", "posicao": "Ala", "gols": 0 }'], 0.6, 1.4, 12.1, 0.95, 21, 'middle');
  passos(s, ['POST em /api/jogadores, com esta ficha', 'Em Body, escolham Plain Text. Send', 'Olhem o Content-Type, na aba Headers do pedido', 'Troquem para JSON. Send de novo'], 0.6, 2.65, 12.1, 0.72, 0.82, 25);
  destaqueFinal(s, 'O que mudou: a ficha ou a etiqueta?', 6.1, 0.9, 34);
  s.addNotes('7 min. RESPOSTAS (não projetar): 415, com a explicação; o texto está certinho; text/plain, escrito pelo Insomnia; depois, 201. Mudou só a etiqueta. É o erro que custou tempo na Aula 14: agora ele tem nome. O 415 entra no quadro.');

  s = novo('CONTEUDO', ET);
  s.addText('Um deseja, o outro informa', { placeholder: 'title' });
  await imagem(s, AI('dois_lados.png'), 0.6, 1.2, 12.1, 4.75, 'Accept é o que eu quero receber; Content-Type é o que está aqui dentro', { moldura: false });
  destaqueFinal(s, 'Qual dos dois aparece também na resposta?', 6.15, 0.82, 31);
  s.addNotes('Conferência, 10 min, com a tabela de ligar do caderno. RESPOSTAS (não projetar): o Content-Type. Ligar: Host, com qual servidor; User-Agent, que programa; Accept, em que formato quero; Accept-Language, em que idioma; Content-Type, o que está dentro; Authorization, quem sou eu. Depois, cada pessoa preenche a parte 3 do quadro.');

  // ===== E5
  const TM = 'Tipos de mídia';
  pres.addSection({ title: TM });
  s = novo('CONTEUDO', TM);
  s.addText('Família, barra, formato', { placeholder: 'title' });
  await imagem(s, AI('tipos_de_midia.png'), 0.6, 1.2, 12.1, 4.95, 'O tipo image/png: a família e o formato. Cinco linhas: text, image, video, application e application/vnd, de um fabricante', { moldura: false });
  destaqueFinal(s, 'Uma música em MP3 seria de que família?', 6.32, 0.66, 28);
  s.addNotes('E5 · 35 min · slides 31 a 36: demonstração 7, AT05 20, conferência 8. 3 min aqui. É o valor do Content-Type (PC p. 49, 3.5). RESPOSTA (não projetar): audio, que não está na figura; há mais famílias. O vnd vem de vendor, fabricante. A lista oficial é pública, da IANA: ninguém decora.');

  s = novo('CONTEUDO', TM);
  s.addText('Achar o tipo no F12', { placeholder: 'title' });
  await imagem(s, T('tela_06_f12_tipo.png'), 0.6, 1.2, 8.7, 4.9, 'A página de arquivos com o F12 aberto e quatro marcas: 1 Rede, 2 a linha do arquivo, 3 Cabeçalhos, 4 Content-Type', { topo: true });
  tresCartoes(s, 9.5, 3.2, 1.2, 1.2, 1.05, [['1 · Rede', '', 'FaHandPointRight', C.accent1], ['2 · A linha', '', 'FaHandPointRight', C.accent1], ['3 · Cabeçalhos', '', 'FaHandPointRight', C.accent1], ['4 · O tipo', '', 'FaCheckCircle', C.accent2]], 19);
  destaqueFinal(s, 'A resposta tem etiquetas. O pedido também. Leiam as da resposta.', 6.3, 0.68, 26);
  s.addNotes('AO VIVO, 4 min. Abra o F12 e depois localhost:5080/arquivos. Clique em regulamento.txt; na lista, clique na linha dele; aba Cabeçalhos; role até "Cabeçalhos da resposta" e ache Content-Type. No Edge em inglês, a aba é Headers. Para voltar à página, use a seta do navegador.');

  aberturaAtividade(TM, { n: 5, titulo: 'Que tipo é este arquivo?', formato: 'AT05 · em dupla, no navegador · 28 min', icone: 'FaFileAlt',
    ensinado: ['Ler o tipo de um arquivo', 'Como o navegador decide o que fazer', 'O que uma etiqueta errada causa'], ferramenta: ['localhost:5080/arquivos', 'Navegador, com o F12', 'Caderno, AT05'],
    esperado: ['Seis tipos anotados', 'O que o navegador fez com cada um', 'A explicação do escudo trocado'], conduzir: '“Está estragado?” Faça a dupla comparar os dois Content-Type antes de responder.',
    notas: 'AT05: 20 min em dupla e 8 de conferência. Quem terminar antes faz a AT07 (conserte o servidor). A planilha é baixada para a pasta Downloads: avise para apagarem no fim da aula.' });

  s = novo('ATIVIDADE', TM);
  s.addText('Seis arquivos', { placeholder: 'title' });
  tabela(s, [['O arquivo', 'O Content-Type', 'Mostrou, tocou ou baixou?'], ['regulamento.txt', '', ''], ['regulamento.pdf', '', ''], ['escudo.png', '', ''], ['gol.mp4', '', ''], ['tabela.xlsx', 'copiem só até vnd', ''], ['escudo-trocado.png', '', '']], 0.6, 1.35, 12.1, [4.0, 4.2, 3.9], { tam: 23, rowH: 0.64, negritoCol0: true });
  destaqueFinal(s, 'Um deles vai aparecer estranho. Descubram por quê.', 6.05, 0.9, 32);
  s.addNotes('20 min, com as perguntas 3 a 7. RESPOSTAS (não projetar): text/plain, mostrou; application/pdf, mostrou; image/png, mostrou; video/mp4, tocou; application/vnd..., baixou; text/plain, símbolos. O vídeo aparece com 200 e 206: o navegador busca em pedaços. É a carta 206 do jogo.');

  s = novo('CONTEUDO', TM);
  s.addText('O mesmo arquivo, duas etiquetas', { placeholder: 'title' });
  await imagem(s, AI('etiqueta_trocada.png'), 0.6, 1.2, 12.1, 4.6, 'O mesmo escudo.png: com image/png, o navegador desenha; com text/plain, tenta ler como texto e mostra símbolos', { moldura: false });
  destaqueFinal(s, 'Em quem o navegador acreditou: no nome ou na etiqueta?', 6.0, 0.95, 31);
  s.addNotes('Conferência, 8 min, e a parte 4 do quadro. RESPOSTA (não projetar): na etiqueta. Os dois arquivos são iguais, byte por byte. É por isso que "o vídeo está estragado" muitas vezes não é verdade: primeiro, olhe o Content-Type. Alguns navegadores tentam adivinhar; o portal pede para não adivinhar (Material Teórico, seção 9).');

  s = novo('ATIVIDADE', TM);
  s.addText('Terminou antes? Conserte o servidor', { placeholder: 'title' });
  codigo(s, ['public decimal Media(string? time)', '{', '    List<Jogador> jogadores = Listar(time, null);', '    decimal gols = jogadores.Sum(jogador => jogador.Gols);', '    return gols / jogadores.Count;', '}'], 0.6, 1.35, 12.1, 3.0, 21, 'middle');
  destaqueFinal(s, 'O Amarelo não tem jogadores. Que conta ele tentou fazer?', 4.7, 1.0, 31);
  frase(s, 'O pedido vai ser o mesmo. O código, não.', 6.05, C.accent2, 27);
  s.addNotes('AT07, complementar, 20 min, para quem terminou a AT03, a AT04 ou a AT05. O erro está na linha 69 de Jogadores/Cadastro.cs. RESPOSTA (não projetar): 0 dividido por 0; um if antes da conta: se a lista está vazia, devolve 0. É preciso fechar a janela preta e executar de novo. É o 5 visto do lado de quem conserta.');

  // ===== E6
  const QC = 'Meu quadro de consulta';
  pres.addSection({ title: QC });
  aberturaAtividade(QC, { n: 6, titulo: 'Meu quadro de consulta', formato: 'AT06 · individual, no papel · 15 min', icone: 'FaClipboardList',
    ensinado: ['Resumir para consultar depois', 'Usar a regra num código novo', 'Dizer quem age primeiro'], ferramenta: ['O quadro, que já está quase cheio', 'As folhas de hoje', 'Computador fechado'],
    esperado: ['Quatro partes completas', 'Palavras próprias', 'O 422 resolvido sem procurar'], conduzir: 'não ajude na parte 2 da folha. Anote quem ainda procura o número, e não a família.',
    notas: 'E6 · 15 min · slides 37 e 38: terminar 7, usar 5, conferir 3. É a evidência da aula no plano de ensino: código, significado e quem precisa agir. Individual. Quem tem dificuldade na escrita pode explicar em voz alta.' });

  s = novo('ATIVIDADE', QC);
  s.addText('Agora, use o quadro', { placeholder: 'title' });
  tabela(s, [['A situação', 'De quem é a vez?', 'O que faz primeiro?'], ['O aplicativo de ingressos mostra 503', '', ''], ['O seu programa cria uma ficha: 422', '', ''], ['O F12 mostra 301 num link antigo', '', ''], ['200, e símbolos no lugar da foto', 'que etiqueta?', '']], 0.6, 1.4, 12.1, [6.0, 3.0, 3.1], { tam: 23, rowH: 0.88, negritoCol0: true });
  destaqueFinal(s, 'O 422 não está no quadro. Precisa estar?', 6.0, 0.95, 34);
  s.addNotes('5 min em silêncio e 3 de conferência. RESPOSTAS (não projetar): 503, quem cuida do servidor; 422, quem pediu, ou seja, o meu programa: ler o corpo e corrigir os dados; 301, quem pediu, e o navegador já foi: trocar o link; Content-Type, e espero achar text/plain no lugar de image/png. Recolha a folha da AT06; o quadro fica para a final.');

  // ===== E7
  const FN = 'A final';
  pres.addSection({ title: FN });
  s = novo('CONTEUDO', FN);
  s.addText('A final: dez rodadas', { placeholder: 'title' });
  emLinha(s, 1.3, 3.05, [['30 segundos', 'para o grupo decidir a família', 'FaStopwatch', C.accent1], ['Ao sinal', 'mostrem com os dedos de uma mão, de 1 a 5', 'FaHandPaper', C.accent3], ['Explique', 'o grupo sorteado diz quem age e o que faz', 'FaCommentDots', C.accent2]], { tamT: 27, tam: 22 });
  linhas(s, 4.55, 0.72, 0.84, [['1 ponto', 'pela família certa', C.accent1], ['+ 1 ponto', 'para o grupo sorteado que explicar quem age', C.accent2]], { tam: 25, tamT: 24, wT: 2.2 });
  destaqueFinal(s, 'Só vale consultar o quadro de vocês.', 6.28, 0.7, 30);
  s.addNotes('E7 · 20 min · slides 39 a 50: regras 2, dez rodadas de 1 min e meio, resultado 3. Uma pessoa por grupo mostra a mão; troque a pessoa a cada rodada. Quem não puder ou não quiser mostrar os dedos escreve o número num papel. Sorteie os grupos com papeizinhos. O jogo treina; não vira nota.');

  const RODADAS = [
    ['A loja do jogo responde: “Compra registrada. É o pedido 512.”', 'Família 2 (201). Ninguém precisa agir: foi criado.'],
    ['Você digita um endereço e vai parar em outro, sozinho.', 'Família 3 (301). Quem pediu; o navegador foi por você.'],
    ['O aplicativo pede a escalação do time. A resposta: “Falta dizer o ano.”', 'Família 4 (400). Quem pediu completa o pedido.'],
    ['No placar ao vivo, os gols aparecem sem ninguém apertar F5.', 'Família 1 (101). Ninguém: a conversa está aberta. Se disserem 2, aceite a conversa e lembre a linha "canal" da AT03; o ponto é da família 1.'],
    ['O ranking mostra “Erro interno”. As outras páginas funcionam.', 'Família 5 (500). Quem cuida do servidor procura o erro na janela dele.'],
    ['Você apaga um comentário. Ele some, e a resposta vem vazia.', 'Família 2 (204). Ninguém: deu certo e não há o que mostrar.'],
    ['O aplicativo diz: “Entre na sua conta de novo.”', 'Família 4 (401). Quem pediu mostra o crachá.'],
    ['“Este endereço só aceita GET.” E o pedido foi um POST.', 'Família 4 (405). Quem pediu troca o método.'],
    ['“O servidor está lotado. Volte em cinco minutos.”', 'Família 5 (503). Quem cuida do servidor. Se disserem 4 ("eu volto depois"): voltar é esperar; quem RESOLVE é quem cuida.'],
    ['Um JSON perfeito volta com: “Não leio esse formato.”', 'Família 4 (415). Quem pediu troca a etiqueta Content-Type.'],
  ];
  RODADAS.forEach(([t, r], i) => {
    s = novo('ATIVIDADE', FN);
    s.addText(`Rodada ${i + 1} de 10`, { placeholder: 'title' });
    b.cartao(s, 0.6, 1.5, 12.1, 3.5, {});
    txt(s, t, { x: 1.1, y: 1.5, w: 11.1, h: 3.5, fontSize: 40, bold: true, color: C.text2, valign: 'middle' });
    destaqueFinal(s, i % 2 ? 'Que família? Quem age primeiro?' : 'De 1 a 5: qual é a família?', 5.4, 1.2, 36);
    s.addNotes(`RESPOSTA (não projetar): ${r} 30 segundos para o grupo, a mão ao sinal, e um grupo sorteado explica.`);
  });

  s = novo('CONTEUDO', FN);
  s.addText('Empatou? Um código que não existe', { placeholder: 'title' });
  txt(s, '471', { x: 0.6, y: 1.4, w: 12.1, h: 2.9, fontSize: 150, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Seu programa recebeu isto. E agora?', 4.7, 1.3, 40);
  s.addNotes('3 min, com o resultado, mesmo sem empate. RESPOSTA (não projetar): começa com 4, então a vez é de quem pediu: olhar o pedido, ler o corpo. É o exemplo da própria norma do HTTP (RFC 9110, seção 15): o programa trata o 471 como 400. Feche a frase com a turma: o primeiro número diz de quem é a vez.');

  // ===== E8
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('Deu erro no sistema. O que você diz?', { placeholder: 'title' });
  tabela(s, [['Assim ninguém ajuda', 'Assim se resolve em um minuto'], ['“Não funcionou.”', '“Mandei POST em /api/jogadores, e voltou 415.”'], ['“O site caiu.”', '“A artilharia abre; a média do Amarelo dá 500.”'], ['“O vídeo está estragado.”', '“O vídeo vem com Content-Type text/plain.”']], 0.6, 1.4, 12.1, [4.4, 7.7], { tam: 25, rowH: 0.98 });
  destaqueFinal(s, 'Pedido, código e etiqueta: é assim que se relata um erro.', 5.75, 1.1, 31);
  s.addNotes('E8 · 15 min · slides 51 a 55. 3 min. É a Educação para o Trabalho de hoje (PC p. 28): comunicar um problema com fatos. Peça a duas pessoas que transformem uma frase ruim que já ouviram.');

  s = novo('CONTEUDO', FI);
  s.addText('E a pesquisa em casa?', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['Já comecei', 'conte um dado que você achou e onde', 'FaCheckCircle', C.accent3], ['Travei', 'diga a página e o que procurava', 'FaQuestionCircle', C.accent2], ['Não comecei', 'escreva hoje: que dia e onde', 'FaCalendarAlt', C.accent1]], { tamT: 27, tam: 22 });
  destaqueFinal(s, 'BE-NP2a: três fichas, prontas até a Aula 17.', 4.85, 1.1, 34);
  frase(s, 'Dica: agora você sabe ler a página com o F12.', 6.25, C.accent2, 26);
  s.addNotes('5 min. Resolva no máximo duas dúvidas com a turma; as outras, por escrito. Página oficial que não abre ou dá 404: use o quadro. Quem não começou e não tem computador em casa: horário no laboratório ou na biblioteca, em conversa particular. As horas não presenciais dependem de registro da escola (PEN-09).');

  s = novo('CONTEUDO', FI);
  s.addText('Onde estamos na pesquisa', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa3.png'), 0.6, 1.15, 12.1, 4.95, 'As seis aulas da SA3, com a aula 15 em destaque', { moldura: false });
  destaqueFinal(s, 'Metade do caminho. O que falta para o parecer?', 6.25, 0.72, 29);
  s.addNotes('1 min. Faltam os formatos (16), o framework no computador (17) e o parecer (18). O quadro de hoje não é para decorar: guardem, porque ele volta em todas as próximas aulas.');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['O quadro', 'fica com você. Foto também vale', 'FaClipboardList', C.accent3], ['As janelas', 'fechem o portal e o Insomnia', 'FaPowerOff', C.accent4]], 20);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Hoje eu travei e resolvi com...', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'o material, o corpo da resposta, uma pessoa ou o docente? Marque no fechamento.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'Apaguem a tabela.xlsx da pasta Downloads.', 5.35, 1.3, 33);
  s.addNotes('5 min. O fechamento é individual. Recolha a AT06 e os fechamentos; olhe os quadros antes de saírem, ou peça uma foto pelo meio que a escola usa. As folhas das AT03 a AT05 ficam com a dupla. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'Na próxima aula: a mesma lista, outro formato', 'Hoje ela voltou em JSON e em planilha, só porque a etiqueta mudou. E se o outro sistema só entender um terceiro formato?', 'FaExchangeAlt', '1 min. Aula 16: REST, JSON e XML. Pergunte e não responda: "quem decide o formato: quem pede ou quem responde?".');

  await b.salvar();
}
function destaqueFinalD(s, texto, x, y, w, h, tam) {
  b.cartao(s, x, y, w, h, {});
  txt(s, texto, { x: x + 0.25, y, w: w - 0.5, h, fontSize: tam, bold: true, color: C.text2, valign: 'middle' });
}

montar().catch((e) => { console.error(e); process.exit(1); });
