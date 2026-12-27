// Gera a apresentação da Aula 14 de BE (BE-A014): 07_Programacao_Backend/Aula_014/Apresentacao.pptx
// Uso: node slides_be_a014.js
// Empresa, pessoas, times e dados fictícios. As telas do Postman (sem conta), do Visual Studio, do Edge e da API são reais (27/12/2026).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_014');
const EXECUCOES = path.join(__dirname, 'build', 'be_a014', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a014_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 14: ver, criar, trocar e apagar', assunto: 'Programação Back-End — BE-A014',
  rodape: 'BE · Aula 14 — Ver, criar, trocar e apagar · Empresa, pessoas, times e dados são fictícios',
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
  const AQ = 'Do objeto ao JSON';
  pres.addSection({ title: AQ });
  s = novo('ESCURO', AQ);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 14', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Ver, criar, trocar e apagar', { placeholder: 'title' });
  s.addText('O GET quer dizer “quero ver”. E como se diz “quero apagar”?', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Qual framework a Horizonte deve adotar?', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaComments', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 20 min · slides 1 a 7. A pergunta ficou do fim da Aula 13. Não responda: a turma responde na secretaria (AT02). Antes de começar: o Postman abre sem pedir conta nas máquinas? Se não abrir, use o plano B do Guia (seção 3): a aula inteira pelo Pedidos.http.');

  s = novo('CONTEUDO', AQ);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'Do objeto ao JSON', 'Individual, no papel'],
    ['2', 'A secretaria do campeonato', 'Grupos de três ou quatro'],
    ['3', 'Ver e criar, no Postman', 'Em dupla, no computador'],
    ['', 'Intervalo', ''],
    ['4', 'Trocar e apagar', 'Em dupla, no computador'],
    ['5', 'Dia de transferência', 'Em dupla; o arquivo vai para o Git'],
    ['6', 'Entrada, processamento e saída', 'Individual, no papel'],
    ['7', 'A pesquisa em casa', 'A dupla da pesquisa']], 0.6, 1.35, 12.1, [0.8, 5.6, 5.7], { tam: 20, rowH: 0.56, negritoCol0: true, destaque: [4] });
  s.addNotes('Um minuto. E1 20 + E2 35 + E3 55 + E4 35 + E5 35 + E6 15 + E7 20 + E8 10 = 225 min letivos. O intervalo de 15 min fica fora da soma. As duplas são as novas, formadas na Aula 13. Ninguém digita C# hoje.');

  s = novo('CONTEUDO', AQ);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', 'Quem falou primeiro: o navegador ou o servidor?', C.accent1], ['Verde', 'Veio 404. Preciso ligar o servidor?', C.accent3], ['Laranja', 'Mudei o preço no F12. Quanto eu pago?', C.accent2], ['Cinza', 'Abri o F12, e a lista está vazia. O que eu faço?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('3 min. São as quatro frases do semáforo da Aula 13. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): o navegador, sempre; não, porque alguém respondeu; o preço do servidor, a tela é só a cópia; apertar F5, porque o F12 só anota depois de aberto.');

  aberturaAtividade(AQ, { n: 1, titulo: 'Do objeto ao JSON', formato: 'AT01 · individual, no papel · 12 min', icone: 'FaPencilAlt',
    ensinado: ['Relembrar: cada objeto tem os seus dados', 'Relembrar: vírgula e aspas no JSON', 'É a escrita que vamos usar hoje'], ferramenta: ['Lápis e papel', 'Computador fechado', 'Caderno, AT01'],
    esperado: ['Duas fichas preenchidas', 'Um JSON escrito à mão', 'Dois erros marcados'], conduzir: 'são 8 minutos em silêncio e 4 de conferência. Quem errou corrige com outra cor.',
    notas: 'AT01, 12 min. Retoma as questões 1 e 5 da diagnóstica (AT02 da Aula 13). Se metade ou mais acertou as duas na Aula 13, faça só o item 3 e ganhe 5 minutos para a AT04.' });

  s = novo('ATIVIDADE', AQ);
  s.addText('Quantos gols de cada um?', { placeholder: 'title' });
  codigo(s, ['Jogador nina = new Jogador("Nina", "Roxo");', 'Jogador davi = new Jogador("Davi", "Azul");', 'nina.MarcarGol();', 'nina.MarcarGol();', 'davi.MarcarGol();', 'nina.MarcarGol();'], 0.6, 1.4, 12.1, 3.0, 22, 'middle');
  destaqueFinal(s, 'Preencha as duas fichas. Depois, escreva a da Nina em JSON.', 4.75, 1.1, 30);
  frase(s, 'Oito minutos. Os campos: nome, time e gols.', 6.15, C.accent2, 25);
  s.addNotes('8 min. RESPOSTAS (não projetar): Nina, Roxo, 3; Davi, Azul, 1. Quem escreveu 4 para os dois pensa que o gol é da classe: desenhe dois quadrados no quadro.');

  s = novo('CONTEUDO', AQ);
  s.addText('Só um está certo', { placeholder: 'title' });
  [['A', '{ "nome": "Davi" "time": "Azul", "gols": 1 }'], ['B', '{ "nome": "Davi", "time": Azul, "gols": 1 }'], ['C', '{ "nome": "Davi", "time": "Azul", "gols": 1 }']].forEach(([l, j], i) => {
    const y = 1.4 + i * 1.25;
    txt(s, l, { x: 0.6, y, w: 0.9, h: 1.0, fontSize: 40, bold: true, color: C.accent1, align: 'center', valign: 'middle' });
    codigo(s, [j], 1.6, y, 11.1, 1.0, 24, 'middle');
  });
  destaqueFinal(s, 'Cadê o erro dos outros dois?', 5.35, 1.2, 38);
  s.addNotes('4 min, com o próximo. RESPOSTAS (não projetar): C está certo; em A falta a vírgula depois de "Davi"; em B, Azul está sem aspas. São os dois erros que a API vai apontar hoje, com o código 400.');

  s = novo('CONTEUDO', AQ);
  s.addText('Chegou gente nova no campeonato', { placeholder: 'title' });
  await imagem(s, AI('artilharia_antes.png'), 0.6, 1.3, 7.4, 4.3, 'A página da artilharia, com os seis jogadores: Caio 5, Iara 4, Bia 3, Léo 2, Duda 1 e Enzo 0', { topo: true });
  tresCartoes(s, 8.25, 4.45, 1.3, 1.42, 1.28, [['Chegou a Gabi', 'do Verde', 'FaUserPlus', C.accent3], ['O Caio fez um gol', 'agora são 6', 'FaFutbol', C.accent1], ['O Enzo saiu', 'do campeonato', 'FaUserMinus', C.accent4]], 21);
  destaqueFinal(s, 'O navegador só sabe pedir para ver. E agora?', 5.9, 1.0, 34);
  s.addNotes('1 min. É a pergunta do dia. Página real, montada pela API que a turma vai usar. Ouça um ou dois palpites e siga para a secretaria, sem confirmar.');

  // ===== E2
  const SE = 'A secretaria do campeonato';
  pres.addSection({ title: SE });
  aberturaAtividade(SE, { n: 2, titulo: 'A secretaria do campeonato', formato: 'AT02 · grupos de três ou quatro · 35 min', icone: 'FaFolderOpen',
    ensinado: ['Seis tipos de pedido', 'Trocar um pedaço × trocar tudo', 'O nome de cada um na web'], ferramenta: ['Kit da secretaria, 3 folhas', 'Tesoura e lápis', 'Caderno, AT02'],
    esperado: ['A secretaria faz só o que o cartão pede', 'Papéis trocados a cada dois cartões', 'Uma linha da tabela por cartão'], conduzir: 'se a secretaria “ajudar” e completar um dado, pergunte: “estava no cartão?”.',
    notas: 'E2 · 35 min · slides 8 a 13: papéis e recorte 5, cartões 18, conversa 7, os nomes certos 5. Dinâmica de grupo (MSEP p. 121). Um kit por grupo: 1 folha de regras, 1 de fichas, 1 de cartões. Não use ainda GET, POST e os outros nomes: eles chegam no slide 12.' });

  s = novo('CONTEUDO', SE);
  s.addText('Três papéis, um arquivo de fichas', { placeholder: 'title' });
  emLinha(s, 1.45, 3.1, [['Cliente', 'lê o cartão em voz alta. Nunca toca nas fichas', 'FaUser', C.accent1], ['Secretaria', 'faz só o que o cartão pede e responde', 'FaFolderOpen', C.accent3], ['Conferência', 'olha se foi só isso mesmo e anota na tabela', 'FaClipboardCheck', C.accent2]], { tamT: 27, tam: 22 });
  destaqueFinal(s, 'A secretaria não adivinha e não completa.', 4.85, 1.05, 34);
  frase(s, 'A cada dois cartões, troquem os papéis.', 6.15, C.accent2, 27);
  s.addNotes('5 min, com o recorte das fichas e dos cartões. Em grupo de quatro, duas pessoas na secretaria. Antes de começar, a secretaria põe as quatro fichas prontas em ordem na mesa e deixa as em branco ao lado. As respostas são frases curtas: estão na folha de regras.');

  s = novo('ATIVIDADE', SE);
  s.addText('Oito cartões, dois minutos cada', { placeholder: 'title' });
  await imagem(s, D('kit_cartoes.png'), 0.6, 1.3, 4.4, 5.5, 'A folha com os oito cartões de pedido', { topo: true });
  passos(s, ['O cliente lê o cartão', 'A secretaria mexe nas fichas, e só no que foi pedido', 'A secretaria responde com uma frase', 'A conferência anota: o que fez, o que respondeu'], 5.4, 1.3, 7.3, 0.98, 1.12, 24);
  destaqueFinalD(s, 'Cartões 5 e 7: leiam duas vezes.', 5.4, 5.95, 7.3, 0.85, 28);
  s.addNotes('18 min. Avise o tempo a cada dois cartões, junto com a troca de papéis. Fique perto no cartão 5: alguém vai escrever "Fixo" na ficha nova, porque estava na antiga. Pergunte só: "o cartão mandou guardar a posição?". No 7, a secretaria procura, não acha e responde.');

  s = novo('CONTEUDO', SE);
  s.addText('Conversem', { placeholder: 'title' });
  linhas(s, 1.4, 1.2, 1.4, [['Cartão 5', 'O que ficou vazio na ficha 3? De quem foi o erro?', C.accent2], ['Cartões 6 e 7', 'São iguais. Por que a resposta mudou?', C.accent4], ['Os dados', 'Quais cartões levaram dados junto? Por que os outros não?', C.accent3]], { tam: 27, tamT: 26, wT: 2.7 });
  destaqueFinal(s, 'E se a secretaria tivesse “dado um jeitinho”?', 5.75, 1.1, 34);
  s.addNotes('7 min: 4 no grupo e 3 com a turma. RESPOSTAS (não projetar): a posição; de quem escreveu o cartão. O pedido é igual, mas o arquivo mudou: a ficha 4 já não existia. Os cartões 3, 4 e 5 levaram dados; ver, apagar e perguntar só precisam dizer com quem. Um programa não dá jeitinho: ele faz o que o pedido diz.');

  s = novo('ATIVIDADE', SE);
  s.addText('Seis nomes para seis cartões', { placeholder: 'title' });
  tabela(s, [['No cartão', 'Na web'], ['Ver', '?'], ['Criar', '?'], ['Trocar um pedaço', '?'], ['Trocar tudo', '?'], ['Apagar', '?'], ['Perguntar o que pode', '?']], 0.6, 1.4, 6.6, [4.3, 2.3], { tam: 25, rowH: 0.66, negritoCol0: true });
  tresCartoes(s, 7.6, 5.1, 1.4, 1.58, 1.42, [['DELETE e GET', '', 'FaTag', C.accent1], ['OPTIONS e PATCH', '', 'FaTag', C.accent3], ['POST e PUT', '', 'FaTag', C.accent2]], 26);
  destaqueFinal(s, 'Em inglês, a ação do cartão se chama método.', 6.2, 0.75, 29);
  s.addNotes('2 min. A turma escreve no caderno antes de ver. GET todos conhecem, e DELETE quase todos adivinham: comece por eles. PATCH é remendo; PUT é pôr no lugar; POST é postar. PUT e PATCH costumam sair trocados: o próximo slide resolve.');

  s = novo('CONTEUDO', SE);
  s.addText('Os seis métodos', { placeholder: 'title' });
  await imagem(s, AI('seis_metodos.png'), 0.6, 1.15, 12.1, 4.95, 'GET ver, POST criar, PATCH trocar um pedaço, PUT trocar tudo, DELETE apagar e OPTIONS perguntar o que pode, com o endereço, o corpo e o código de cada um', { moldura: false });
  destaqueFinal(s, 'O método diz o que fazer. O endereço, com quem. O corpo leva os dados.', 6.25, 0.72, 25);
  s.addNotes('3 min. A turma completa a tabela e copia a frase. Pergunte: por que criar vai para a lista, e trocar vai para uma ficha? RESPOSTA (não projetar): a ficha nova ainda não tem número. Os códigos 201 e 204 aparecem hoje; o porquê deles é a Aula 15. Entregue o Material Teórico (seções 2 e 3).');

  // ===== E3
  const VE = 'Ver e criar, no Postman';
  pres.addSection({ title: VE });
  s = novo('CONTEUDO', VE);
  s.addText('A secretaria virou programa', { placeholder: 'title' });
  await imagem(s, AI('janela_da_api.png'), 0.6, 1.3, 12.1, 3.45, 'A janela preta da API do campeonato, com sete pedidos: método, endereço, código e o que o servidor fez', { topo: true });
  tresAoLado(s, 5.0, 1.2, [['Ctrl + F5', 'liga a API', 'FaPlay', C.accent3], ['Janela preta', 'não fechem', 'FaExclamationTriangle', C.accent4], ['Religou?', 'volta ao começo', 'FaRedo', C.accent2]], 20);
  destaqueFinal(s, 'Podem errar à vontade: é só ligar de novo.', 6.3, 0.68, 27);
  s.addNotes('E3 · 55 min · slides 14 a 28: demonstração 10, AT03 25, demonstração do corpo 5, AT04 Parte A 15. AO VIVO, 1 min: abra AT03_ApiDoCampeonato no Visual Studio, Ctrl + F5. Tela real, dos pedidos da AT05. As fichas ficam na memória. "Já existe um servidor ligado": é o site da Aula 13; feche a outra janela preta.');

  s = novo('CONTEUDO', VE);
  s.addText('Quem pode pedir?', { placeholder: 'title' });
  await imagem(s, AI('tres_clientes.png'), 0.6, 1.15, 12.1, 4.95, 'Três clientes apontam para a API: o navegador, que só faz GET; o Postman, que faz qualquer pedido, com botões; e o arquivo Pedidos.http, que faz e guarda', { moldura: false });
  destaqueFinal(s, 'Por que o navegador não basta para apagar?', 6.25, 0.72, 30);
  s.addNotes('1 min. RESPOSTA (não projetar): porque digitar um endereço só faz GET. Não há onde escolher outro método, nem onde escrever um corpo. Para o servidor, tanto faz quem pede: ele lê método, endereço e corpo. O curl, da AT07 da Aula 13, também era um cliente. O Postman é uma ferramenta de quem programa: mostra o pedido e a resposta inteiros.');

  s = novo('CONTEUDO', VE);
  s.addText('Postman: ninguém cria conta', { placeholder: 'title' });
  await imagem(s, T('tela_01_sem_conta.png'), 0.6, 1.3, 12.1, 4.2, 'As duas telas de abertura: 1, Continue without an account; 2, Open Lightweight API Client', { topo: true });
  destaqueFinal(s, 'Primeiro o texto pequeno (1). Depois o botão (2).', 5.75, 1.0, 33);
  s.addNotes('AO VIVO, 1 min. O texto pequeno passa despercebido: aponte. Quem já tem conta também usa sem entrar. Sem conta, o Postman envia qualquer pedido e guarda o histórico neste computador; só não guarda coleções. Por isso os pedidos vão para um arquivo do projeto, na AT05. Se aparecer a faixa azul de aviso, feche no X.');

  s = novo('CONTEUDO', VE);
  s.addText('O primeiro pedido', { placeholder: 'title' });
  await imagem(s, T('tela_02_primeiro_pedido.png'), 0.6, 1.2, 8.4, 5.2, 'O Postman com cinco marcas: 1 método, 2 endereço, 3 Send, 4 código e 5 corpo da resposta', { topo: true });
  tresCartoes(s, 9.25, 3.45, 1.2, 1.0, 0.88, [['1', 'o método', 'FaHandPointRight', C.accent1], ['2', 'o endereço', 'FaMapMarkerAlt', C.accent1], ['3', 'enviar', 'FaPaperPlane', C.accent2], ['4', 'o código', 'FaCheckCircle', C.accent3], ['5', 'o que voltou', 'FaFileAlt', C.accent3]], 19);
  frase(s, 'Quais números são do pedido? Quais são da resposta?', 6.42, C.accent2, 25);
  s.addNotes('AO VIVO, 3 min. GET, localhost:5080/api/jogadores, Send. RESPOSTA (não projetar): 1, 2 e 3 são do pedido; 4 e 5, da resposta. Aponte a palavra Body duas vezes: a de cima é o que vai, a de baixo é o que voltou. Mostre a linha nova na janela preta.');

  s = novo('CONTEUDO', VE);
  s.addText('Filtrar: a aba Params', { placeholder: 'title' });
  await imagem(s, T('tela_03_params.png'), 0.6, 1.2, 12.1, 4.55, 'A aba Params com time e Azul na mesma linha, e o endereço que mudou sozinho para ?time=Azul', { topo: true });
  destaqueFinal(s, 'Olhe o endereço (3). Quem escreveu aquele pedaço?', 6.0, 0.95, 32);
  s.addNotes('AO VIVO, 3 min. Aba Params (1); time e Azul na MESMA linha (2); o endereço muda sozinho (3). Troque para as seis fichas e volte, desmarcando a caixinha. RESPOSTA (não projetar): o Postman. Se o nome e o valor ficarem em linhas diferentes, o endereço vira ?time&=Azul, e voltam as seis fichas.');

  s = novo('CONTEUDO', VE);
  s.addText('Travou? A regra dos três', { placeholder: 'title' });
  emLinha(s, 1.45, 2.95, [['O material', 'o caderno e o Material Teórico', 'FaBook', C.accent1], ['A resposta', 'o corpo do erro diz o que houve, em português', 'FaCommentDots', C.accent3], ['Uma pessoa', 'alguém da turma que já passou por ali', 'FaUserFriends', C.accent2]], { numeros: true, tamT: 27, tam: 21 });
  destaqueFinal(s, 'Depois, chame. E conte o que você já tentou.', 4.75, 1.15, 34);
  frase(s, 'Ninguém fica travado mais de 5 minutos.', 6.2, C.accent2, 25);
  s.addNotes('1 min. BE-CS04, Demonstrar autonomia (PC p. 49). Hoje a segunda fonte é a própria API: todo erro vem explicado. Quando chamarem, pergunte: "o que a resposta diz?". Observe primeiro quem você não viu na Aula 13.');

  aberturaAtividade(VE, { n: 3, titulo: 'Ver, no Postman', formato: 'AT03 · em dupla, no computador · 25 min', icone: 'FaSearch',
    ensinado: ['Fazer um GET no Postman', 'Filtrar com a query', '“Não existe” × “não tem ninguém”'], ferramenta: ['AT03_ApiDoCampeonato', 'Postman, sem conta', 'Navegador'],
    esperado: ['Oito pedidos anotados', 'Olhar o endereço antes do Send', 'Trocar quem usa o mouse'], conduzir: 'na conferência, comece pelo item 7. É ele que separa quem entendeu de quem copiou.',
    notas: 'AT03, 25 min: preparar 5, pedidos 15, conferência 5. As duplas são as da pesquisa. Quem terminar antes ajuda a dupla do lado a ligar a API ou começa a AT04.' });

  s = novo('ATIVIDADE', VE);
  s.addText('Oito pedidos para ver', { placeholder: 'title' });
  passos(s, ['A lista, a ficha 2 e a ficha 99', 'Só o time Azul', 'Só quem é Ala', 'Os Alas do time Verde', 'O time Amarelo', 'O filtro do Azul, no navegador'], 0.6, 1.4, 7.6, 0.72, 0.82, 23);
  tresCartoes(s, 8.5, 4.2, 1.4, 1.62, 1.45, [['Preparar', '5 minutos', 'FaPlay', C.accent3], ['Pedir', '15 minutos', 'FaPaperPlane', C.accent1], ['Anotar', 'o código e quantas fichas', 'FaPencilAlt', C.accent2]], 21);
  destaqueFinal(s, 'Olhem o endereço antes de cada Send.', 6.4, 0.6, 26);
  s.addNotes('20 min. RESPOSTAS (não projetar): 6 fichas; Caio; 404; 2 fichas; 3; 1, o Léo; 200 com zero; funciona, com GET. Vieram as seis no filtro? O nome do campo está errado (é posicao, sem cedilha) ou ficou em outra linha. Could not send request: a janela preta foi fechada.');

  s = novo('CONTEUDO', VE);
  s.addText('Dois jeitos de voltar “nada”', { placeholder: 'title' });
  rotulo(s, 'GET /api/jogadores/99', 0.6, 1.25, 5.9, C.accent4);
  consoleTela(s, TELA('AT03_ApiDoCampeonato', 'AT03 a ficha 99'), 0.6, 1.7, 5.9, 1.75, 18);
  txt(s, '404', { x: 0.6, y: 3.6, w: 5.9, h: 1.1, fontSize: 60, bold: true, color: C.accent4, align: 'center', valign: 'middle' });
  rotulo(s, 'GET /api/jogadores?time=Amarelo', 6.8, 1.25, 5.9, C.accent3);
  consoleTela(s, TELA('AT03_ApiDoCampeonato', 'AT03 filtro vazio'), 6.8, 1.7, 5.9, 1.75, 30);
  txt(s, '200', { x: 6.8, y: 3.6, w: 5.9, h: 1.1, fontSize: 60, bold: true, color: C.accent3, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Por que o segundo não é erro?', 5.1, 1.35, 40);
  s.addNotes('Conferência, 3 min. Respostas reais da API. RESPOSTA (não projetar): na 99 eu pedi UMA ficha, e ela não existe. No Amarelo eu perguntei QUEM joga lá, e a resposta certa é "ninguém": uma lista vazia. Compare: "me passa o telefone da Ana" e "quem aqui se chama Ana?".');

  s = novo('CONTEUDO', VE);
  s.addText('Onde vai o dado', { placeholder: 'title' });
  await imagem(s, AI('onde_vai_o_dado.png'), 0.6, 1.15, 12.1, 4.95, 'No caminho, diz com quem; na query, filtra; no corpo, carrega', { moldura: false });
  destaqueFinal(s, 'A senha de um site: em qual dos três ela vai?', 6.25, 0.72, 29);
  s.addNotes('2 min, fechando a conferência. Os dois primeiros a turma já usou; o corpo é o próximo passo. RESPOSTA (não projetar): no corpo. O endereço fica escrito no histórico do navegador e em outros lugares. "Query filtra, corpo carrega": peça para copiarem.');

  s = novo('CONTEUDO', VE);
  s.addText('Um pedido que leva dados', { placeholder: 'title' });
  await imagem(s, T('tela_04_corpo.png'), 0.6, 1.2, 8.6, 4.6, 'O Postman com quatro marcas: 1 POST, 2 Body, 3 raw e 4 JSON, com a ficha da Gabi no corpo', { topo: true });
  tresCartoes(s, 9.45, 3.25, 1.2, 1.06, 0.94, [['1', 'POST', 'FaHandPointRight', C.accent1], ['2', 'Body', 'FaFileAlt', C.accent3], ['3', 'raw', 'FaDotCircle', C.accent3], ['4', 'JSON', 'FaCode', C.accent2]], 20);
  destaqueFinal(s, 'Esqueceu o 4? A API devolve 415 e explica.', 6.0, 0.95, 32);
  s.addNotes('AO VIVO, 5 min. NÃO envie a Gabi: mostre com outra ficha (Rui, Azul, Ala, 0). Mostre o erro de propósito: deixe em Text e envie: 415, com a explicação. Depois escolha JSON. O Postman fecha a chave sozinho: quem digita } fica com duas. Escreveu o endereço e apareceu uma lista por cima das abas? Esc.');

  aberturaAtividade(VE, { n: 4, titulo: 'Criar, trocar e apagar', formato: 'AT04 · em dupla, no computador · 15 + 35 min', icone: 'FaEdit',
    ensinado: ['Mandar uma ficha no corpo', 'PATCH × PUT', 'DELETE e OPTIONS'], ferramenta: ['A API ligada', 'Postman: Body, raw, JSON', 'A artilharia, no navegador'],
    esperado: ['Palpite escrito antes', 'Ler o corpo quando der erro', 'As três partes anotadas'], conduzir: 'deu erro? Não conserte. Pergunte: “o que a resposta diz?”.',
    notas: 'AT04: Parte A agora, 15 min; Partes B e C depois do intervalo, 27, e conferência, 8. A AT08 é a mesma atividade com respostas para escolher: entregue a quem você viu travar na AT03, sem anunciar.' });

  s = novo('ATIVIDADE', VE);
  s.addText('Parte A: chegou a Gabi', { placeholder: 'title' });
  tabela(s, [['Nome', 'Time', 'Posição', 'Gols'], ['Gabi', 'Verde', 'Gol', '0']], 0.6, 1.4, 12.1, [3.4, 3.1, 3.1, 2.5], { tam: 30, rowH: 0.8 });
  passos(s, ['POST no endereço da lista', 'Body, raw, JSON: escrevam a ficha', 'Send. Que código? Que número ela ganhou?', 'F5 na artilharia'], 0.6, 3.25, 12.1, 0.68, 0.77, 24);
  destaqueFinal(s, 'Quem escolheu o número da ficha?', 6.4, 0.6, 26);
  s.addNotes('15 min. RESPOSTAS (não projetar): 201; ficha 7; o servidor. Voltou 8? Clicaram duas vezes: há duas Gabis (é a AT07). Erros mais comuns: 415, ficou em Text; 400 "perto da linha", falta vírgula na linha de cima; 405, o endereço tem um número no fim.');

  s = novo('CONTEUDO', VE);
  s.addText('Deu erro? Leia o corpo', { placeholder: 'title' });
  tabela(s, [['Código', 'A API diz', 'Confira'], ['415', 'não chegou como JSON', 'a lista ao lado de raw está em Text?'], ['400', 'tem um erro perto da linha 3', 'vírgula e aspas, na linha 3 e na de cima'], ['400', 'falta o nome', 'o campo se chama "nome"?'], ['405', 'este endereço não aceita POST', 'tem um número no fim do endereço?'], ['Nenhum', 'Could not send request', 'a janela preta está aberta?']], 0.6, 1.4, 12.1, [1.6, 5.0, 5.5], { tam: 23, rowH: 0.72, negritoCol0: true });
  destaqueFinal(s, 'Erro também é resposta. E esta explica o motivo.', 6.0, 0.95, 32);
  s.addNotes('Deixe na tela durante a Parte A. Todas as mensagens são da própria API; a última é do Postman. "Perto da linha 3": quem esqueceu a vírgula esqueceu na linha 2. O sentido dos números (por que começam com 4) é da Aula 15.');

  s = novo('ESCURO', VE);
  secao(s, 'Intervalo', 'Quinze minutos. Deixem a janela preta aberta: a Gabi mora na memória.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Quem desligar a API perde a Gabi e volta às seis fichas: não atrapalha a Parte B. Enquanto isso, veja as folhas da Parte A e escolha quem recebe a AT08.');

  // ===== E4
  const TR = 'Trocar e apagar';
  pres.addSection({ title: TR });
  s = novo('ATIVIDADE', TR);
  s.addText('Parte B: um pedaço ou tudo?', { placeholder: 'title' });
  tabela(s, [['', 'O pedido', 'O que vai no corpo'], ['1', 'PATCH na ficha 1', 'só os gols: 4'], ['2', 'PUT na ficha 5', 'a ficha inteira: Iara, Azul, Fixo, 4'], ['3', 'PUT na ficha 5', 'só o nome, Iara, e os gols: 5']], 0.6, 1.4, 12.1, [0.8, 4.6, 6.7], { tam: 27, rowH: 0.85, negritoCol0: true, destaque: [3] });
  destaqueFinal(s, 'Escrevam: como a ficha vai ficar? Só depois enviem.', 5.05, 1.1, 32);
  frase(s, 'Sobrou estrago? Consertem no fim.', 6.4, C.accent2, 26);
  s.addNotes('E4 · 35 min · slides 29 a 33: Parte B 15, Parte C 12, conferência 8. O palpite é obrigatório. RESPOSTAS (não projetar): 1, só os gols mudam; 2, fica igual ao corpo; 3, time e posição ficam VAZIOS, com código 200. Conserto: PUT com a ficha inteira, ou PATCH com time e posição; aceite os dois.');

  s = novo('ATIVIDADE', TR);
  s.addText('Parte C: apagar e perguntar', { placeholder: 'title' });
  linhas(s, 1.4, 0.95, 1.1, [['DELETE', 'na ficha 6. Que código? O que voltou no corpo?', C.accent4], ['DELETE', 'na ficha 6, outra vez', C.accent4], ['OPTIONS', 'na lista e na ficha 1: a resposta está na aba Headers', C.accent5]], { tam: 25, tamT: 26, wT: 2.3 });
  await imagem(s, T('tela_05_options_onde.png'), 0.6, 4.75, 12.1, 0.9, 'A barra da resposta, com o número 1 na aba Headers', { topo: true });
  destaqueFinal(s, 'Ninguém perguntou “tem certeza?”. Por quê?', 5.95, 0.95, 32);
  s.addNotes('12 min. RESPOSTAS (não projetar): 204 e corpo vazio; 404, "Não temos a ficha 6."; Allow: GET, POST, OPTIONS na lista e GET, PUT, PATCH, DELETE, OPTIONS na ficha. A pergunta final: quem pergunta "tem certeza?" é a tela do aplicativo. O servidor atende o pedido; por isso os sistemas conferem quem pede.');

  s = novo('CONTEUDO', TR);
  s.addText('O que não veio ficou vazio', { placeholder: 'title' });
  await imagem(s, AI('pedaco_ou_tudo.png'), 0.6, 1.1, 12.1, 5.1, 'À esquerda, o PATCH troca só os gols e o resto fica. À direita, o PUT com nome e gols deixa time e posição vazios', { moldura: false });
  destaqueFinal(s, 'Voltou 200. Então estava tudo certo?', 6.32, 0.66, 28);
  s.addNotes('Conferência, 4 min. RESPOSTA (não projetar): o código diz que o PEDIDO foi atendido. A ideia é que era ruim. É o cartão 5 da secretaria. Dica profissional: antes do PUT, faça um GET, copie o corpo, mude o que precisa e mande tudo de volta.');

  s = novo('CONTEUDO', TR);
  s.addText('O que o servidor anotou', { placeholder: 'title' });
  tabela(s, [['O pedido', 'Código', 'O que o servidor fez'], ['PATCH /api/jogadores/1', '200', 'trocou só os gols'], ['PUT /api/jogadores/5', '200', 'trocou a ficha inteira'], ['DELETE /api/jogadores/6', '204', 'apagou a ficha 6'], ['DELETE /api/jogadores/6', '404', 'nada mudou'], ['OPTIONS /api/jogadores', '204', 'disse o que aceita']], 0.6, 1.4, 12.1, [5.7, 1.7, 4.7], { tam: 24, rowH: 0.7 });
  destaqueFinal(s, 'A lista não aceita DELETE. Quem decidiu isso?', 5.95, 0.95, 32);
  s.addNotes('Conferência, 4 min. São as linhas da janela preta: peça que cada dupla ache as suas. RESPOSTA (não projetar): quem programou a API. Se a lista aceitasse, um pedido só apagaria o campeonato. Na SA4, quem decide é a dupla.');

  s = novo('ATIVIDADE', TR);
  s.addText('Terminou antes? Mande duas vezes', { placeholder: 'title' });
  tabela(s, [['O pedido', '1ª vez', '2ª vez', 'Mudou algo?'], ['POST: criar a Nina', '', '', ''], ['PATCH: a ficha 2 com 6 gols', '', '', ''], ['PUT: a ficha 3 inteira', '', '', ''], ['DELETE: a ficha 4', '', '', '']], 0.6, 1.4, 12.1, [5.3, 2.0, 2.0, 2.8], { tam: 24, rowH: 0.74, negritoCol0: true });
  destaqueFinal(s, 'O Wi-Fi caiu na hora do clique. Você clica de novo?', 5.4, 1.2, 33);
  s.addNotes('AT07, complementar, 15 min, para quem terminou a AT04 ou a AT05. Precisa ligar a API de novo. RESPOSTAS (não projetar): só o POST cria outra; o DELETE devolve 204 e depois 404. A figura com a resposta está no Material Teórico, seção 11.');

  // ===== E5
  const DT = 'Dia de transferência';
  pres.addSection({ title: DT });
  s = novo('CONTEUDO', DT);
  s.addText('Pedidos que vão para o Git', { placeholder: 'title' });
  await imagem(s, T('tela_06_arquivo_http.png'), 0.6, 1.2, 7.9, 5.1, 'O Pedidos.http no Visual Studio: 1, o endereço guardado em arroba api; 2, Enviar solicitação; 3, o método e o endereço; 4, o corpo', { topo: true });
  tresCartoes(s, 8.75, 3.95, 1.2, 1.28, 1.14, [['1 · @api', 'guarda o endereço', 'FaMapMarkerAlt', C.accent1], ['2 · Enviar', 'em cima de cada pedido', 'FaPaperPlane', C.accent2], ['3 · O pedido', 'método e endereço', 'FaHandPointRight', C.accent3], ['4 · O corpo', 'depois de uma linha vazia', 'FaFileAlt', C.accent3]], 19);
  destaqueFinal(s, 'Três sinais # começam um pedido novo.', 6.4, 0.6, 26);
  s.addNotes('E5 · 35 min · slides 34 a 37: demonstração 6, AT05 24, guardar e trocar 5. AO VIVO: abra Pedidos.http, dentro do projeto. Envie o a: a resposta abre à direita. Um sublinhado vermelho na linha @api, na primeira vez, pode ser ignorado: some quando se fecha e reabre o arquivo. Por que um arquivo? Porque o histórico do Postman fica só naquele computador.');

  aberturaAtividade(DT, { n: 5, titulo: 'Dia de transferência', formato: 'AT05 · em dupla, no computador · 29 min', icone: 'FaExchangeAlt',
    ensinado: ['Escolher o método pela notícia', 'Escrever um pedido em texto', 'Guardar os pedidos no projeto'], ferramenta: ['Pedidos.http', 'Visual Studio', 'Git, para guardar'],
    esperado: ['A tabela antes do arquivo', 'Um pedido de cada método', 'A lista final igual à da turma'], conduzir: 'peça a tabela pronta antes do teclado. O erro mais caro é escolher PUT para mudar um gol.',
    notas: 'AT05: 24 min para planejar, escrever e enviar; 5 para guardar e trocar. É a evidência do plano de ensino: um pedido de cada método. O gabarito executável está em Gabaritos/Codigo/Pedidos_exemplo.http.' });

  s = novo('ATIVIDADE', DT);
  s.addText('As notícias do dia', { placeholder: 'title' });
  tabela(s, [['', 'A notícia', 'Método?'], ['a', 'Quem joga no Verde?', 'GET'], ['b', 'Chegou a Nina, do Roxo, Ala, nenhum gol', 'POST'], ['c', 'A ficha 2 marcou mais um gol. Agora são 6', '?'], ['d', 'A ficha 3 estava toda errada: Duda, Laranja, Ala, 2 gols', '?'], ['e', 'A ficha 4 saiu do campeonato', '?'], ['f', 'O que dá para fazer no endereço da lista?', '?']], 0.6, 1.35, 12.1, [0.8, 8.9, 2.4], { tam: 24, rowH: 0.64, negritoCol0: true });
  destaqueFinal(s, 'Antes: desliguem e liguem a API. As fichas voltam ao começo.', 6.1, 0.85, 28);
  s.addNotes('24 min. RESPOSTAS (não projetar): c PATCH /2; d PUT /3; e DELETE /4; f OPTIONS na lista. Quem esquecer de ligar a API de novo fica com uma lista diferente. Erros no arquivo: faltou a linha em branco antes do corpo; faltou Content-Type (415); faltou o ### (dois pedidos viram um só).');

  s = novo('ATIVIDADE', DT);
  s.addText('A lista de vocês ficou assim?', { placeholder: 'title' });
  await imagem(s, AI('artilharia_depois.png'), 0.6, 1.3, 7.4, 4.3, 'A artilharia no fim do dia: Caio com 6, Iara 4, Bia 3, Duda e Léo com 2 e Nina com 0; sem o Enzo', { topo: true });
  passos(s, ['O nome da dupla no arquivo', 'git add .', 'git commit', 'git push'], 8.25, 1.3, 4.45, 0.9, 1.05, 23);
  destaqueFinal(s, 'Outra dupla lê o arquivo e diz, sem enviar, o que cada pedido faz.', 5.95, 0.95, 27);
  s.addNotes('5 min. Página real, depois dos pedidos do gabarito. Confira: seis fichas, sem a 4, com a Nina. A Duda está no Laranja. O arquivo vai para a pasta Aula14 do repositório de uma das pessoas (Guia do Git, seção 23). A leitura por outra dupla é o teste de documentação: quem lê entende sem perguntar?');

  // ===== E6
  const EP = 'Entrada, processamento e saída';
  pres.addSection({ title: EP });
  s = novo('CONTEUDO', EP);
  s.addText('Um pedido em três partes', { placeholder: 'title' });
  await imagem(s, AI('entrada_processamento_saida.png'), 0.6, 1.2, 12.1, 4.5, 'A ficha 2 marcou mais um gol: entrada, processamento e saída', { moldura: false });
  destaqueFinal(s, 'Em Lógica, quem fazia a entrada? E agora?', 5.95, 0.95, 33);
  s.addNotes('E6 · 15 min · slides 38 a 40: AT06, 10; correção, 5. Este slide usa 1 dos 10 minutos. RESPOSTA (não projetar): em Lógica, a pessoa digitava; agora, a entrada chega dentro do pedido. É a capacidade BE-CT06 (PC p. 48): definir entrada, processamento e saída antes de programar.');

  aberturaAtividade(EP, { n: 6, titulo: 'Entrada, processamento e saída', formato: 'AT06 · individual, no papel · 15 min', icone: 'FaPencilAlt',
    ensinado: ['Planejar um pedido no papel', 'Separar as três partes', 'Pensar no que pode dar errado'], ferramenta: ['Lápis e papel', 'Computador fechado', 'A tabela das seis fichas'],
    esperado: ['Três notícias planejadas', 'O número da ficha no endereço', 'Uma saída que não é 200'], conduzir: 'não ajude enquanto escrevem. Anote em que coluna cada pessoa parou.',
    notas: 'AT06: 1 min com o modelo, 9 em silêncio e 5 de correção. É a evidência individual da aula para BE-CT06. Com o computador fechado. As fichas são as do começo, sem as mudanças do dia. Quem tem dificuldade na escrita pode explicar em voz alta.' });

  s = novo('ATIVIDADE', EP);
  s.addText('Três notícias, três colunas', { placeholder: 'title' });
  tabela(s, [['A notícia', 'Entrada', 'Processamento', 'Saída'], ['Quem joga no Roxo?', '', '', ''], ['O Léo agora é Fixo', '', '', ''], ['Apagar a ficha 99', '', '', '']], 0.6, 1.4, 12.1, [3.7, 3.0, 3.0, 2.4], { tam: 24, rowH: 0.95, negritoCol0: true });
  destaqueFinal(s, 'Pensem também no que pode dar errado.', 5.5, 1.2, 34);
  s.addNotes('Deixe na tela: 9 min em silêncio e a correção. CORREÇÃO, 5 min, por coluna: três pessoas dizem a entrada; três, a saída. Pergunte: qual delas não devolve 200? RESPOSTAS (não projetar): GET ?time=Roxo, 200 e a Iara; PATCH /6 com posicao Fixo, 200 e a ficha; DELETE /99, 404. Pergunta 4: Léo, time vazio, Fixo, 0 gols. Recolha a folha.');

  // ===== E7
  const PC = 'A pesquisa em casa';
  pres.addSection({ title: PC });
  s = novo('CONTEUDO', PC);
  s.addText('Biblioteca ou framework?', { placeholder: 'title' });
  emLinha(s, 1.45, 3.1, [['Biblioteca', 'a bola: você usa quando quer. O seu código chama', 'FaFutbol', C.accent1], ['Framework', 'o campeonato: já tem tabela, juiz e regras. Ele chama o seu código', 'FaTrophy', C.accent2]], { tamT: 30, tam: 24 });
  destaqueFinal(s, 'A System.Text.Json, do semestre passado, é qual das duas?', 4.9, 1.1, 30);
  frase(s, 'Framework: uma base pronta para construir programas.', 6.25, C.accent2, 26);
  s.addNotes('E7 · 20 min · slides 41 a 45: o que é framework 5, a primeira linha juntos 8, escolher 4, combinar acesso 3. RESPOSTA (não projetar): biblioteca; vocês chamavam o Serialize. Definição e tipos são os conhecimentos 7.1 e 7.2 (PC p. 50) e estão no Material Teórico, seção 12.');

  s = novo('CONTEUDO', PC);
  s.addText('Cinco candidatos', { placeholder: 'title' });
  tabela(s, [['Framework', 'Linguagem', 'Na nossa pesquisa'], ['ASP.NET Core', 'C#', 'todas as duplas'], ['Django', 'Python', ''], ['Laravel', 'PHP', ''], ['Spring Boot', 'Java', ''], ['Rails', 'Ruby', '']], 0.6, 1.4, 12.1, [4.4, 3.2, 4.5], { tam: 26, rowH: 0.7, negritoCol0: true, destaque: [1] });
  destaqueFinal(s, 'A dupla escolhe mais dois. Por quê esses?', 5.95, 0.95, 34);
  s.addNotes('4 min. Os quatro de baixo são os citados no Plano de Curso (p. 51). Aceite qualquer motivo, até curiosidade: aqui ninguém está recomendando. Escreva no quadro quem pegou qual. Se puder, que nenhum fique sem dupla: a partilha da Aula 17 fica mais rica.');

  aberturaAtividade(PC, { n: 'BE-NP2a', titulo: 'coleta da pesquisa', formato: 'Fora da aula · 5 horas · até a Aula 17', icone: 'FaSearch',
    ensinado: ['Ler a página de quem faz', 'Comparar com os mesmos critérios', 'Anotar de onde veio cada dado'], ferramenta: ['Roteiro_BE-NP2a', 'Páginas oficiais', 'A folha da pesquisa, da Aula 13'],
    esperado: ['Três fichas preenchidas', 'Endereço e dia em cada dado', '“Não informado”, quando não achar'], conduzir: 'faça a primeira linha com a turma. Quem sai sabendo preencher uma, preenche as outras.',
    notas: 'Entregue o Roteiro_BE-NP2a impresso. 5 horas não presenciais: preparar 1, coletar 3, conferir 1. Uma ficha por framework, uma folha por pessoa. Conferência no começo da Aula 17.' });

  s = novo('CONTEUDO', PC);
  s.addText('A primeira linha, juntos', { placeholder: 'title' });
  tabela(s, [['O que comparar', 'O que a página oficial diz', 'Onde', 'Dia'], ['1. Linguagem', '?', 'learn.microsoft.com, Visão geral do ASP.NET Core', 'hoje'], ['2. Até quando tem suporte', '?', 'dotnet.microsoft.com, Política de suporte', 'hoje']], 0.6, 1.45, 12.1, [3.3, 3.5, 4.2, 1.1], { tam: 22, rowH: 0.95, negritoCol0: true });
  tresAoLado(s, 4.55, 1.35, [['Oficial', 'quem faz o framework', 'FaCheckCircle', C.accent3], ['Suas palavras', 'e números iguais', 'FaPencilAlt', C.accent1], ['Não achou?', '“não informado”', 'FaQuestionCircle', C.accent2]], 20);
  destaqueFinal(s, 'A inteligência artificial traduz e explica. Ela não é fonte.', 6.15, 0.8, 28);
  s.addNotes('AO VIVO, 8 min: abra as duas páginas (endereços no roteiro e nas Referências) e preencha a linha 1 com a turma. Na 2, só ache a tabela e pergunte: "que versão a Horizonte usaria? Até que dia ela tem suporte?". Em 27/12/2026, a página dizia .NET 10 até 14/11/2028: confira antes da aula, porque muda.');

  s = novo('CONTEUDO', PC);
  s.addText('Como cada um vai fazer?', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['Em casa', 'com computador e internet', 'FaHome', C.accent1], ['Na escola', 'laboratório ou biblioteca, com horário marcado', 'FaSchool', C.accent3], ['Em dupla', 'cada pessoa começa por um; depois, troquem e confiram', 'FaUserFriends', C.accent2]], { tamT: 27, tam: 22 });
  destaqueFinal(s, 'Escreva hoje, no roteiro: que dia e onde.', 4.85, 1.1, 34);
  frase(s, 'Travou? Traga a dúvida na Aula 15 ou na 16.', 6.25, C.accent2, 26);
  s.addNotes('3 min. Ninguém fica sem caminho. Quem disse na Aula 13 que não tem acesso fora da escola já sai com horário marcado: fale com a pessoa em particular, não diante da turma. O registro das horas não presenciais depende da escola (PEN-09).');

  // ===== E8
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('Cinco perguntas para fechar', { placeholder: 'title' });
  passos(s, ['Como se diz “quero apagar”?', 'Mudou um campo só: PATCH ou PUT?', 'O filtro vai onde? E a ficha nova?', 'Voltou 204, com o corpo vazio. Deu errado?', 'Quem dá o número da ficha?'], 0.6, 1.4, 12.1, 0.82, 0.95, 26);
  destaqueFinal(s, 'O método diz o que fazer. O endereço, com quem. O corpo leva os dados.', 6.2, 0.75, 25);
  s.addNotes('E8 · 10 min · slides 46 a 49. 4 min, uma pessoa por pergunta. RESPOSTAS (não projetar): DELETE; PATCH; o filtro na query, a ficha no corpo; não, deu certo e não há o que mostrar; o servidor.');

  s = novo('CONTEUDO', FI);
  s.addText('Onde estamos na pesquisa', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa3.png'), 0.6, 1.15, 12.1, 4.95, 'As seis aulas da SA3, com a aula 14 em destaque', { moldura: false });
  destaqueFinal(s, 'Até a Aula 17: as três fichas da pesquisa.', 6.25, 0.72, 29);
  s.addNotes('1 min. Faltam os códigos e cabeçalhos (15), os formatos (16), o framework no computador (17) e o parecer (18). O que a turma fez hoje no Postman é o que a prova de HTTP da Aula 18 pede.');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['As folhas', 'AT06 na mesa do docente; o roteiro vai com você', 'FaFileAlt', C.accent3], ['A API e o Postman', 'fechem as janelas', 'FaPowerOff', C.accent4]], 19);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Hoje eu travei e resolvi com...', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'o material, a mensagem da API, uma pessoa ou o docente? Marque no fechamento.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'O Pedidos.http está no repositório? Confira no site.', 5.35, 1.3, 33);
  s.addNotes('4 min. O fechamento é individual. Recolha a AT06 e os fechamentos. A folha da AT04 fica com a dupla. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'Na próxima aula: o que dizem os números?', '200, 201, 204, 400, 404... Eles têm famílias. E um pedido leva mais coisas do que você viu hoje.', 'FaHashtag', '1 min. Aula 15: cabeçalhos, tipos de conteúdo e códigos de status. Pergunte e não responda: "quais códigos de hoje foram culpa de quem pediu? O que eles têm em comum?".');

  await b.salvar();
}
function destaqueFinalD(s, texto, x, y, w, h, tam) {
  b.cartao(s, x, y, w, h, {});
  txt(s, texto, { x: x + 0.25, y, w: w - 0.5, h, fontSize: tam, bold: true, color: C.text2, valign: 'middle' });
}

montar().catch((e) => { console.error(e); process.exit(1); });
