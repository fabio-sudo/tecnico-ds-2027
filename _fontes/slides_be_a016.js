// Gera a apresentação da Aula 16 de BE (BE-A016): 07_Programacao_Backend/Aula_016/Apresentacao.pptx
// Uso: node slides_be_a016.js
// Empresa, pessoas, times, loja e dados fictícios. As telas do Insomnia (sem conta), do Edge e do servidor são reais (27/12/2026).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_016');
const EXECUCOES = path.join(__dirname, 'build', 'be_a016', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a016_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 16: que endereço é esse?', assunto: 'Programação Back-End — BE-A016',
  rodape: 'BE · Aula 16 — REST, JSON e XML · Empresa, pessoas, times e dados são fictícios',
  tipos: [],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI } = b;
const DADOS = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8'));
const CORPO = (caso) => {
  const e = Object.values(DADOS.programas).flatMap((p) => p.execucoes).find((x) => x.caso === caso);
  if (!e) throw new Error(`Sem execução: ${caso}`);
  return e.tela.replace(/\n+$/, '').split('\n');
};
const D = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const T = (n) => path.join(AULA, 'Atividades', 'img', n);
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });
const rotulo = (s, t, x, y, w, cor, tam = 19) => txt(s, t, { x, y, w, h: 0.42, fontSize: tam, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1
  const AQ = 'Aquecimento';
  pres.addSection({ title: AQ });
  s = novo('ESCURO', AQ);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 16', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Que endereço é esse?', { placeholder: 'title' });
  s.addText('Web services: REST, JSON e XML', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Qual framework a Horizonte deve adotar?', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaMapSigns', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 15 min · slides 1 a 6. Antes de começar: o Insomnia abre sem conta nas máquinas? Os kits da AT02 estão impressos, um por grupo? Se o Insomnia não abrir, use o plano B do Guia (seção 7): a aula inteira pelo Pedidos_da_Aula_016.http, no Visual Studio.');

  s = novo('CONTEUDO', AQ);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'O que este endereço faz?', 'Individual, no papel'],
    ['2', 'Monte o pedido', 'Grupos, com cartões'],
    ['3', 'Conserte os endereços', 'Em dupla, no Insomnia'],
    ['', 'Intervalo', ''],
    ['4', 'O mesmo time, em duas roupas', 'Em dupla, no Insomnia'],
    ['5', 'Conserte o XML', 'Em dupla, no Insomnia'],
    ['6', 'As rotas da oficina', 'Individual, no papel']], 0.6, 1.35, 12.1, [0.8, 6.3, 5.0], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('Um minuto. E1 15 + E2 30 + E3 50 + E4 35 + E5 40 + E6 30 + E7 10 + E8 15 = 225 min letivos. O intervalo de 15 min fica fora da soma. Ninguém digita C# hoje: é a última aula antes do primeiro projeto web.');

  s = novo('CONTEUDO', AQ);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', 'Apareceu um 429. De quem é a vez?', C.accent1], ['Verde', 'O site mostra 503. Trocar a senha ajuda?', C.accent3], ['Laranja', 'Quero a lista em planilha. Que etiqueta escrevo?', C.accent2], ['Cinza', 'A foto apareceu como símbolos. O que eu olho?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('2 min. São as quatro frases do semáforo da Aula 15. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): de quem pediu, começa com 4; não, o servidor está lotado; Accept; o Content-Type da resposta. Se um terço ou mais errou o 422 da AT06 da Aula 15, troque este slide por três códigos novos (seção 3 dos Critérios da Aula 15) e corte o item 4 da AT01.');

  aberturaAtividade(AQ, { n: 1, titulo: 'O que este endereço faz?', formato: 'AT01 · individual, no papel · 12 min', icone: 'FaPencilAlt',
    ensinado: ['Ler um pedido sem ajuda', 'Um endereço pode esconder ou enganar'], ferramenta: ['Lápis e papel', 'Computador fechado', 'Caderno, AT01'],
    esperado: ['Seis palpites com nota', 'Um endereço que dá medo', 'Uma suspeita sobre os bons'], conduzir: 'são 8 minutos em silêncio e 4 de conferência. Não existe palpite errado: existe endereço ruim.',
    notas: 'AT01, 12 min. O objetivo é sentir o problema antes de ouvir a palavra REST. Não corrija os palpites.' });

  s = novo('ATIVIDADE', AQ);
  s.addText('O que você acha que faz?', { placeholder: 'title' });
  tabela(s, [['', 'O pedido', 'O que faz', 'Nota: 1 a 5'], ['a', 'GET /times', '', ''], ['b', 'GET /times/2', '', ''], ['c', 'GET /pg7?x=2&t=1', '', ''], ['d', 'GET /apagarFoto?n=8', '', ''], ['e', 'GET /musicas?estilo=samba', '', ''], ['f', 'POST /listar', '', '']], 0.6, 1.35, 12.1, [0.8, 5.4, 4.0, 1.9], { tam: 24, rowH: 0.64, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Nota 5: entendi na hora.', 6.1, 0.85, 33);
  s.addNotes('8 min, com os itens 2 a 4 do caderno. RESPOSTAS (não projetar): a, todos os times; b, o time 2; c, ninguém sabe; d, apaga a foto 8; e, só os sambas; f, lista não sei o quê, e com POST.');

  s = novo('ATIVIDADE', AQ);
  s.addText('Em qual você teria medo de clicar?', { placeholder: 'title' });
  codigo(s, ['GET /apagarFoto?n=8', '', 'GET /pg7?x=2&t=1'], 0.6, 1.5, 12.1, 2.3, 34, 'middle');
  tresAoLado(s, 4.15, 1.3, [['Um avisa', 'e apaga assim mesmo', 'FaTrashAlt', C.accent4], ['Outro esconde', 'e ninguém sabe', 'FaQuestionCircle', C.accent5], ['E os bons?', 'o que têm em comum?', 'FaThumbsUp', C.accent3]], 21);
  destaqueFinal(s, 'Todo link que se clica é um GET.', 5.8, 1.05, 36);
  s.addNotes('Conferência, 4 min. RESPOSTAS (não projetar): o d, porque o clique já apaga; aceite também o c. Método e endereço não combinam no d (GET mostra) e no f (POST cria). Os bons têm nomes de COISAS. Guarde a palavra "coisa": ela volta no próximo slide. Não fale ainda em recurso.');

  // ===== E2
  const MP = 'Monte o pedido';
  pres.addSection({ title: MP });
  s = novo('CONTEUDO', MP);
  s.addText('Um responde para gente. O outro, para programa', { placeholder: 'title' });
  await imagem(s, AI('dois_formatos.png'), 0.6, 1.2, 12.1, 4.6, 'Um servidor no meio: à esquerda, manda HTML para uma pessoa ver; à direita, manda JSON para outro programa usar', { moldura: false });
  destaqueFinal(s, 'O aplicativo do placar usa qual dos dois?', 6.05, 0.9, 33);
  s.addNotes('E2 · 30 min · slides 7 a 14: exposição 10, AT02 20. 4 min aqui. RESPOSTA (não projetar): o da direita. A figura é a da Aula 13. O nome novo: um serviço que um programa oferece a outros programas, pela rede, é um WEB SERVICE (PC p. 48, 2.1). A nossa API é um. Peça mais um exemplo: mapa no aplicativo de entrega, ranking do jogo, cálculo do frete.');

  s = novo('CONTEUDO', MP);
  s.addText('Um serviço cuida de coisas', { placeholder: 'title' });
  emLinha(s, 1.4, 3.1, [['Campeonato', 'times e jogadores', 'FaFutbol', C.accent3], ['Loja de jogos', 'jogos e comentários', 'FaGamepad', C.accent1], ['Oficina', 'ordens e equipamentos', 'FaTools', C.accent2]], { tamT: 27, tam: 24 });
  destaqueFinal(s, 'No aplicativo que você mais usa, quais são as coisas?', 4.95, 1.1, 33);
  frase(s, 'Cada coisa ganha um endereço.', 6.3, C.accent2, 28);
  s.addNotes('3 min. Ouça três aplicativos: vídeos, conversas, músicas, seguidores. São sempre nomes, no plural. Nos livros, a coisa se chama RECURSO (PC p. 48, 2.2.1): escreva a palavra na lousa. Se alguém disser "curtir", pergunte: "isso é uma coisa ou uma ação?".');

  s = novo('CONTEUDO', MP);
  s.addText('Cinco ações que vocês já conhecem', { placeholder: 'title' });
  tabela(s, [['O método', 'A ação', 'Leva corpo?'], ['GET', 'Mostrar', ''], ['POST', 'Criar', ''], ['PUT', 'Trocar inteiro', ''], ['PATCH', 'Mudar um pedaço', ''], ['DELETE', 'Apagar', '']], 0.6, 1.4, 12.1, [3.6, 5.1, 3.4], { tam: 27, rowH: 0.72, negritoCol0: true, monoCol: 0 });
  destaqueFinal(s, 'Da Aula 14. Quais levam dados no corpo?', 6.0, 0.95, 33);
  s.addNotes('3 min. RESPOSTAS (não projetar): POST, PUT e PATCH. É só para lembrar. O kit tem um cartão de método para cada um. Não monte nenhum endereço na lousa: é o trabalho do grupo.');

  aberturaAtividade(MP, { n: 2, titulo: 'Monte o pedido', formato: 'AT02 · grupos de três ou quatro · 20 min', icone: 'FaPuzzlePiece',
    ensinado: ['Montar um pedido com peças', 'Uma coisa, todas ou só algumas', 'Onde fica a ação'], ferramenta: ['Kit: tabuleiro, cartões e missões', 'Tesoura', 'Caderno, AT02'],
    esperado: ['Oito pedidos montados', 'Cada um lido em voz alta', 'Cartões pretos que sobram'], conduzir: 'pegaram um cartão preto? Não corrija. Pergunte: “o método já não disse isso?”.',
    notas: 'AT02, 20 min: recortar 3, montar 12, conferir 5. Trabalho em grupo (MSEP p. 121). Os cartões pretos são armadilhas de propósito. Não avise: eles são a descoberta.' });

  s = novo('CONTEUDO', MP);
  s.addText('O tabuleiro e as peças', { placeholder: 'title' });
  await imagem(s, D('kit_tabuleiro.png'), 0.6, 1.35, 6.0, 4.2, 'O tabuleiro do kit, com as casas para o método, a coisa, qual, a coisa de dentro e o filtro', { topo: true });
  await imagem(s, D('kit_cartoes.png'), 6.8, 1.35, 5.9, 4.2, 'A folha de cartões: métodos, coisas, números, filtros e corpo', { topo: true });
  destaqueFinal(s, 'Uma missão, um pedido. Nem toda casa é usada.', 5.95, 0.95, 32);
  s.addNotes('Um minuto, com o recorte. Uma pessoa lê a missão, o grupo monta, outra pessoa lê o pedido montado em voz alta, e alguém copia no caderno. Troque os papéis a cada missão.');

  s = novo('ATIVIDADE', MP);
  s.addText('Oito missões da secretaria', { placeholder: 'title' });
  tabela(s, [['', 'A missão', '', 'A missão'], ['1', 'Todos os times', '5', 'Inscreva um jogador novo'], ['2', 'Só o time 2', '6', 'O jogador 5 mudou de posição'], ['3', 'Os jogadores do time 2', '7', 'A ficha do 5 veio errada: troque inteira'], ['4', 'Só quem joga no gol', '8', 'O jogador 5 saiu do campeonato']], 0.6, 1.4, 12.1, [0.6, 4.6, 0.6, 6.3], { tam: 23, rowH: 0.8, negritoCol0: true });
  destaqueFinal(s, 'Montou? Leia em voz alta. Depois, copie.', 5.8, 1.05, 34);
  s.addNotes('12 min. RESPOSTAS (não projetar): 1 GET /times; 2 GET /times/2; 3 GET /times/2/jogadores; 4 GET /jogadores?posicao=Gol; 5 POST /jogadores, com corpo; 6 PATCH /jogadores/5, com corpo; 7 PUT /jogadores/5, com corpo; 8 DELETE /jogadores/5. Avise com 6 e com 10 minutos.');

  s = novo('ATIVIDADE', MP);
  s.addText('E os cartões pretos que sobraram?', { placeholder: 'title' });
  ['/listar', '/apagar', '/novo', '/mudar', '/goleiros', '/time2'].forEach((c, i) => {
    const x = 0.6 + (i % 3) * 4.1, y = 1.45 + Math.floor(i / 3) * 1.45;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.9, h: 1.25, rectRadius: 0.1, fill: { color: '1B2430' }, line: { type: 'none' }, objectName: 'Cartão preto' });
    txt(s, c, { x, y, w: 3.9, h: 1.25, fontSize: 32, bold: true, fontFace: 'Courier New', color: C.background1, align: 'center', valign: 'middle' });
  });
  destaqueFinal(s, 'O que eles têm em comum? Por que ninguém precisou?', 4.75, 1.1, 33);
  frase(s, 'E as missões 6, 7 e 8: o endereço mudou?', 6.15, C.accent2, 28);
  s.addNotes('Conferência, 3 min. RESPOSTAS (não projetar): quatro têm uma ação, e o método já disse a ação; os outros dois colam o filtro ou o número no nome da coisa. Nas missões 6, 7 e 8, o endereço é o mesmo, /jogadores/5: só mudou o método. Peça a um grupo que diga a regra com as palavras dele antes do próximo slide.');

  s = novo('CONTEUDO', MP);
  s.addText('REST: a coisa no endereço, a ação no método', { placeholder: 'title' });
  await imagem(s, AI('pecas_do_endereco.png'), 0.6, 1.25, 12.1, 4.7, 'As peças do pedido: GET é a ação; /times é a coisa, no plural; /2 diz qual; /jogadores são as coisas de dentro; ?posicao=Gol é o filtro. O endereço diz a coisa, o método diz a ação', { moldura: false });
  destaqueFinal(s, 'Como fica “os alas do time 1”?', 6.15, 0.85, 33);
  s.addNotes('2 min. RESPOSTA (não projetar): GET /times/1/jogadores?posicao=Ala. Esse jeito de desenhar tem nome: REST (PC p. 48, 2.2). Não é um programa e não se instala: é um combinado. A figura da frase vale para o curso inteiro: deixe-a na lousa.');

  // ===== E3
  const CE = 'Conserte os endereços';
  pres.addSection({ title: CE });
  s = novo('CONTEUDO', CE);
  s.addText('A API antiga do campeonato', { placeholder: 'title' });
  await imagem(s, AI('pagina_da_api_antiga.png'), 0.6, 1.2, 7.6, 5.45, 'A página da API antiga no navegador, com a lista dos oito endereços e o número de fichas no cadastro: 6', { topo: true });
  tresCartoes(s, 8.45, 4.25, 1.3, 1.35, 1.18, [['Ela funciona', 'mas ninguém entende', 'FaCheckCircle', C.accent3], ['São links', 'dá para clicar', 'FaMousePointer', C.accent1], ['Fichas: 6', 'guardem o número', 'FaUsers', C.accent2]], 21);
  b.cartao(s, 8.45, 5.45, 4.25, 1.2, {});
  txt(s, 'O que acontece se eu clicar no 7?', { x: 8.65, y: 5.45, w: 3.85, h: 1.2, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E3 · 50 min · slides 15 a 23: demonstração 8, AT03 42. AO VIVO, 4 min: abra AT03_DuasPortas no Visual Studio, Ctrl + F5; o navegador abre sozinho nesta página. Mostre a janela preta ao lado. Leia dois endereços em voz alta. Peça palpites antes de clicar no item 7.');

  s = novo('CONTEUDO', CE);
  s.addText('Só cliquei. E apagou', { placeholder: 'title' });
  await imagem(s, D('tela_14_clique_apagou.png'), 0.6, 1.25, 12.1, 2.75, 'O navegador depois do clique no item 7: aviso, ficha 4 apagada', { topo: true });
  tresAoLado(s, 4.25, 1.3, [['O buscador', 'abre todos os links', 'FaSearch', C.accent1], ['O aplicativo', 'abre para a miniatura', 'FaCommentDots', C.accent3], ['O navegador', 'às vezes se adianta', 'FaForward', C.accent2]], 20);
  destaqueFinal(s, 'GET só mostra. Quem apaga é DELETE.', 5.85, 1.0, 36);
  s.addNotes('AO VIVO, 4 min. Clique no item 7: "Ficha 4 apagada." Volte à página: Fichas no cadastro, 5. Pergunte: "alguém confirmou?". Programas também abrem links sozinhos, sem ninguém clicar: nos três casos, a ficha some. A regra é da norma do HTTP: GET é um método seguro (RFC 9110, 9.2.1). Feche a janela preta e ligue de novo: as fichas voltam.');

  aberturaAtividade(CE, { n: 3, titulo: 'Conserte os endereços', formato: 'AT03 · em dupla, no computador · 42 min', icone: 'FaWrench',
    ensinado: ['Tirar a ação do endereço', 'Caminho ou filtro', 'Provar que o novo faz o mesmo'], ferramenta: ['AT03_DuasPortas', 'Insomnia, sem conta', 'Quadro de consulta da Aula 15'],
    esperado: ['Oito endereços escritos antes do teste', 'O corpo da resposta lido no erro', 'A tabela de rotas corrigida'], conduzir: 'não diga o endereço certo. A API nova explica o erro: “o que a resposta contou?”.',
    notas: 'AT03, 42 min: preparar 4, consertar 28, conferir 10. A AT08 é a mesma atividade com respostas para escolher: entregue a quem travou nas missões 3 e 4 do kit, sem anunciar. Troca do mouse no item 5.' });

  s = novo('ATIVIDADE', CE);
  s.addText('Preparar e trabalhar', { placeholder: 'title' });
  passos(s, ['Copiem AT03_DuasPortas para BE\\Aula16. Ctrl + F5', 'Vejam o que o antigo faz. Não peçam o 6 e o 7', 'Escrevam o certo na tabela', 'Testem no Insomnia: localhost:5080/api...', 'Voltou a mesma coisa? Anotem o código'], 0.6, 1.35, 12.1, 0.8, 0.92, 26);
  destaqueFinal(s, 'Primeiro o papel. Depois, Send.', 6.05, 0.85, 34);
  s.addNotes('4 min para preparar. "Já existe um servidor ligado neste endereço"? É a janela preta da Aula 15: fechem. No Insomnia: Continue, Use local Scratch Pad, + Create, HTTP Request. A janela preta não pode ser fechada.');

  s = novo('ATIVIDADE', CE);
  s.addText('Os oito endereços', { placeholder: 'title' });
  tabela(s, [['', 'O que faz', 'A API antiga'], ['1', 'Mostra os times', 'GET /antiga/listarTimes'], ['2', 'Mostra o time 1', 'GET /antiga/time?numero=1'], ['3', 'Mostra os jogadores do time 1', 'GET /antiga/jogadoresDoTime1'], ['4', 'Mostra quem joga no gol', 'GET /antiga/buscarGoleiros'], ['5', 'Cria um jogador', 'POST /antiga/salvarJogador'], ['6', 'Muda a posição do jogador 3', 'GET /antiga/mudarPosicao?jogador=3...'], ['7', 'Apaga o jogador 4', 'GET /antiga/apagarJogador?numero=4'], ['8', 'Mostra os times, em XML', 'GET /antiga/timesEmXml']], 0.6, 1.3, 12.1, [0.6, 4.6, 6.9], { tam: 20, rowH: 0.52, negritoCol0: true, monoCol: 2 });
  destaqueFinal(s, 'O 8 tem uma pista na Aula 15: uma etiqueta.', 6.2, 0.75, 30);
  s.addNotes('28 min. Deixe na tela. RESPOSTAS (não projetar): 1 GET /api/times; 2 GET /api/times/1; 3 GET /api/times/1/jogadores; 4 GET /api/jogadores?posicao=Gol; 5 POST /api/jogadores (201); 6 PATCH /api/jogadores/3 com o corpo b; 7 DELETE /api/jogadores/4 (204); 8 GET /api/times com Accept: application/xml.');

  s = novo('ATIVIDADE', CE);
  s.addText('Não voltou? A resposta conta por quê', { placeholder: 'title' });
  rotulo(s, 'GET localhost:5080/api/listarTimes', 0.6, 1.35, 12.1, C.accent1, 24);
  consoleTela(s, CORPO('AT03 nova, verbo no endereço (404)'), 0.6, 1.9, 12.1, 1.75, 19);
  tresAoLado(s, 4.0, 1.4, [['O código', 'começa com 4: é comigo', 'FaHashtag', C.accent1], ['O corpo', 'diz o que estranhou', 'FaFileAlt', C.accent3], ['O papel', 'risque e tente de novo', 'FaPencilAlt', C.accent2]], 21);
  destaqueFinal(s, 'O que sobrou de ação neste endereço?', 5.8, 1.05, 35);
  s.addNotes('Mostre no começo da prática, em um minuto, e volte aos slides dos oito endereços. RESPOSTA (não projetar): "listar". É a leitura de erro da Aula 15 em uso: primeiro número, corpo, mudança. Quem escreve no singular recebe a mesma mensagem; quem usa ?numero=1 recebe 400 com a pista da barra.');

  s = novo('CONTEUDO', CE);
  s.addText('A tabela de rotas, corrigida', { placeholder: 'title' });
  tabela(s, [['', 'Antes', 'Agora', ''], ['1', '/listarTimes', 'GET /times', '200'], ['2', '/time?numero=1', 'GET /times/1', '200'], ['3', '/jogadoresDoTime1', 'GET /times/1/jogadores', '200'], ['4', '/buscarGoleiros', 'GET /jogadores?posicao=Gol', '200'], ['5', '/salvarJogador', 'POST /jogadores', '201'], ['6', '/mudarPosicao?...', 'PATCH /jogadores/3', '200'], ['7', '/apagarJogador?numero=4', 'DELETE /jogadores/4', '204'], ['8', '/timesEmXml', 'GET /times', '200']], 0.6, 1.3, 12.1, [0.6, 4.6, 5.8, 1.1], { tam: 21, rowH: 0.53, negritoCol0: true, monoCol: 2 });
  destaqueFinal(s, 'Que palavras sumiram? Para onde a ação foi?', 6.25, 0.72, 30);
  s.addNotes('Conferência, 5 min. Só projete depois que todas as duplas tiverem as oito linhas escritas. RESPOSTAS (não projetar): listar, buscar, salvar, mudar, apagar; a ação foi para o método. O 1 e o 8 têm o mesmo endereço: o "em XML" foi para a etiqueta Accept. O 3 tem outra forma certa: GET /jogadores?time=Azul.');

  s = novo('CONTEUDO', CE);
  s.addText('O time 99 não existe', { placeholder: 'title' });
  rotulo(s, 'A porta antiga', 0.6, 1.2, 5.9, C.accent4, 22);
  await imagem(s, D('tela_03_antiga_99.png'), 0.6, 1.7, 5.95, 3.2, 'Insomnia: GET /antiga/time?numero=99 volta 200 OK, e o corpo diz: não temos o time 99', { topo: true });
  rotulo(s, 'A porta nova', 6.75, 1.2, 5.9, C.accent3, 22);
  await imagem(s, D('tela_04_nova_99.png'), 6.75, 1.7, 5.95, 3.2, 'Insomnia: GET /api/times/99 volta 404 Not Found, com o mesmo corpo', { topo: true });
  b.cartao(s, 0.6, 3.55, 5.95, 1.0, {}); b.cartao(s, 6.75, 3.55, 5.95, 1.0, {});
  txt(s, '200 OK', { x: 0.6, y: 3.55, w: 5.95, h: 1.0, fontSize: 40, bold: true, color: C.accent4, align: 'center', valign: 'middle' });
  txt(s, '404 Not Found', { x: 6.75, y: 3.55, w: 5.95, h: 1.0, fontSize: 40, bold: true, color: C.accent3, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'O corpo é igual. Qual das duas um programa entende?', 5.0, 1.15, 33);
  s.addNotes('Conferência, 5 min, com as perguntas 5 e 6. RESPOSTA (não projetar): a nova. O programa olha primeiro o código. Com 200, ele acha que deu certo e tenta mostrar um time que não existe. É a mesma ideia do código da Aula 15: a primeira linha precisa dizer a verdade.');

  s = novo('ESCURO', CE);
  secao(s, 'Intervalo', 'Quinze minutos. Podem deixar a janela preta e o Insomnia abertos.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Passe os olhos nas tabelas da AT03: alguma dupla ficou sem o item 8? Ela precisa dele na volta. Separe a AT07 para quem terminou cedo. O Material Teórico pode ser entregue agora: antes, ele responderia à AT03.');

  // ===== E4
  const DR = 'O mesmo dado, em duas roupas';
  pres.addSection({ title: DR });
  s = novo('CONTEUDO', DR);
  s.addText('O dado é o mesmo. Só muda a roupa', { placeholder: 'title' });
  await imagem(s, AI('duas_roupas_do_jogo.png'), 0.6, 1.15, 12.1, 5.0, 'O jogo Corrida Turbo em JSON e em XML, com a mesma cor para o mesmo dado', { moldura: false });
  destaqueFinal(s, 'Achem o preço dos dois lados. Algum dado sumiu?', 6.3, 0.68, 29);
  s.addNotes('E4 · 35 min · slides 24 a 30: exposição 5, AT04 30. 3 min aqui. É o que voltou no item 8 da AT03. A cor é o dado: laranja, o título; verde, o preço. RESPOSTA (não projetar): 50, e não sumiu nenhum. XML é mais velho que o JSON e continua em uso (PC p. 48, 2.4).');

  s = novo('CONTEUDO', DR);
  s.addText('Como se lê um XML', { placeholder: 'title' });
  await imagem(s, AI('partes_do_xml.png'), 0.6, 1.15, 12.1, 5.0, 'As partes do XML: 1, a primeira linha; 2, a tag de fora, que abraça tudo; 3, um atributo dentro da tag; 4, uma tag com o seu valor', { moldura: false });
  destaqueFinal(s, 'No HTML, os nomes já existem. Aqui, quem inventa é você.', 6.3, 0.68, 28);
  s.addNotes('2 min. Aponte só quatro coisas: a tag abre, tem um valor e fecha com a barra; a tag de fora; o atributo. As regras ficam para a próxima atividade: não adiante.');

  aberturaAtividade(DR, { n: 4, titulo: 'O mesmo time, em duas roupas', formato: 'AT04 · em dupla, no computador · 30 min', icone: 'FaTshirt',
    ensinado: ['Pedir o mesmo dado em dois formatos', 'Ler um XML', 'Quando cada formato serve'], ferramenta: ['A API ligada', 'Insomnia: aba Headers', 'Visual Studio, no fim'],
    esperado: ['Seis dados copiados dos dois lados', 'Uma diferença descoberta', 'Uma escolha com motivo'], conduzir: 'peça que copiem com todos os sinais. As aspas são a pista da Parte B.',
    notas: 'AT04, 30 min: Parte A 10, Parte B 10, conferência 10. É a segunda metade da evidência da aula: a comparação JSON × XML.' });

  s = novo('CONTEUDO', DR);
  s.addText('Pedir em XML', { placeholder: 'title' });
  await imagem(s, T('tela_01_pedir_xml.png'), 0.6, 1.2, 12.1, 3.85, 'O Insomnia com quatro marcas: 1 Headers, 2 Accept com application/xml, 3 Send, 4 o tamanho da resposta', { topo: true });
  destaqueFinal(s, 'Primeiro sem o Accept. Depois com ele. O tamanho é o 4.', 5.35, 1.0, 31);
  frase(s, 'B é byte: aqui, quase uma letra.', 6.5, C.accent2, 25);
  s.addNotes('AO VIVO, 1 min, sem mostrar a resposta inteira: a dupla é que copia. O endereço é localhost:5080/api/times/1. A marca 4 mostra os bytes; se não aparecer, a janela está estreita.');

  s = novo('ATIVIDADE', DR);
  s.addText('Copiem como está escrito', { placeholder: 'title' });
  tabela(s, [['O dado', 'Em JSON', 'Em XML'], ['O número do time', '', ''], ['O nome', '', ''], ['Os pontos', '', ''], ['Se está inscrito', '', ''], ['As duas cores', '', ''], ['O tamanho, em B', '', '']], 0.6, 1.35, 12.1, [3.7, 4.2, 4.2], { tam: 25, rowH: 0.64, negritoCol0: true });
  destaqueFinal(s, 'Aspas, barras e sinais também contam.', 6.1, 0.85, 33);
  s.addNotes('Parte A, 10 min. RESPOSTAS (não projetar): "id": 1 × id="1" dentro da tag time; "nome": "Azul" × <nome>Azul</nome>; "pontos": 6 × <pontos>6</pontos>; true dos dois lados; a lista entre colchetes × duas tags cor dentro de cores; 118 B × 201 B. Quem pediu o time com fichas mexidas na AT03 tem os mesmos números: os times não mudam.');

  s = novo('ATIVIDADE', DR);
  s.addText('Descubram a diferença', { placeholder: 'title' });
  passos(s, ['Tapem os nomes. Em qual ainda se vê que 6 é número?', 'Na ficha da Bia, quantas vezes aparece “nome”?', 'Qual é a tag que abraça todas as fichas?', 'Dois cliques no nome do projeto: JSON ou XML?', 'Para cada situação, que formato vocês usariam?'], 0.6, 1.35, 12.1, 0.8, 0.92, 26);
  destaqueFinal(s, 'Quem escolheu o formato: quem pediu ou o servidor?', 6.05, 0.85, 31);
  s.addNotes('Parte B, 10 min. RESPOSTAS (não projetar): no JSON, pelas aspas; 1 no JSON e 2 no XML; jogadores; XML, com a tag Project; placar em JSON, governo em XML, projeto em XML. Quem escolheu foi quem pediu, com o Accept; o servidor só atende se souber.');

  s = novo('CONTEUDO', DR);
  s.addText('JSON ou XML?', { placeholder: 'title' });
  tabela(s, [['', 'JSON', 'XML'], ['O time Azul', '118 B', '201 B'], ['Sabe o que é número', 'Sim', 'Não: tudo é texto'], ['Uma lista', '[ ]', 'tags repetidas'], ['Onde se encontra', 'aplicativos e APIs novas', 'nota fiscal, sistemas antigos, arquivos de projeto']], 0.6, 1.4, 12.1, [3.5, 3.9, 4.7], { tam: 24, rowH: 0.85, negritoCol0: true });
  destaqueFinal(s, 'A pergunta certa: que formato o outro lado recebe?', 5.9, 1.0, 33);
  s.addNotes('Conferência, 10 min. Confira a Parte A com a figura duas_roupas_do_time (Gabarito, seção 4), abrindo o pedido ao vivo. Ninguém é "melhor". A nota fiscal eletrônica usa XML: o portal oficial publica os esquemas. A planilha da Aula 15, com o tipo ...openxmlformats..., também tem XML dentro. "XML é mais seguro"? Peça o motivo: hoje ninguém viu isso.');

  // ===== E5
  const CX = 'Conserte o XML';
  pres.addSection({ title: CX });
  s = novo('CONTEUDO', CX);
  s.addText('Quatro regras', { placeholder: 'title' });
  await imagem(s, AI('quatro_regras.png'), 0.6, 1.1, 8.7, 5.75, 'As quatro regras do XML, com o que não vale e o que vale', { moldura: false, esquerda: true });
  tresCartoes(s, 9.75, 2.95, 1.25, 1.75, 1.55, [['Uma só', 'de fora', 'FaBox', C.accent1], ['Abriu?', 'feche igual', 'FaLock', C.accent3], ['& e <', 'têm código', 'FaCode', C.accent2]], 21);
  s.addNotes('E5 · 40 min · slides 31 a 37: exposição 8, AT05 32. 5 min aqui, uma regra de cada vez: tape o "Vale" com a mão e pergunte como se conserta. A regra 4 existe porque o < começa uma tag e o & começa um código. As regras também estão na folha da AT05: ninguém precisa copiar.');

  s = novo('ATIVIDADE', CX);
  s.addText('Vale ou não vale?', { placeholder: 'title' });
  codigo(s, ['1   <jogo><titulo>Corrida Turbo</jogo></titulo>', '', '2   <jogo id=7><preco>50</preco></jogo>', '', '3   <jogo><preco>caro</preco></jogo>'], 0.6, 1.45, 12.1, 3.2, 26, 'middle');
  destaqueFinal(s, 'Mão aberta, vale. Mão fechada, não vale.', 5.0, 1.1, 35);
  frase(s, 'Um deles vai dar conversa.', 6.35, C.accent2, 27);
  s.addNotes('3 min. RESPOSTAS (não projetar): 1 não vale, a última que abriu fecha primeiro; 2 não vale, o valor do atributo vai entre aspas; 3 VALE: segue as quatro regras, e o XML não sabe que preço devia ser número. Não resolva a conversa do 3: ela volta na Parte B da AT05. Quem não puder mostrar a mão responde com um papel.');

  aberturaAtividade(CX, { n: 5, titulo: 'Conserte o XML', formato: 'AT05 · em dupla, no computador · 32 min', icone: 'FaWrench',
    ensinado: ['Usar a mensagem de erro', 'As quatro regras, na prática', 'Escrever um XML do zero'], ferramenta: ['ficha_1.xml a ficha_4.xml', 'Insomnia: Body, XML', 'Visual Studio, para abrir'],
    esperado: ['Quatro erros achados e consertados', 'A ficha da Vivi escrita no papel', '201 nas cinco'], conduzir: 'mandem com o erro primeiro. “Em que linha ela disse que está?”',
    notas: 'AT05, 32 min: Parte A 14, Parte B 10, conferência 8. Observação da autonomia (BE-CS04): quem lê a mensagem antes de chamar? Comece por quem você ainda não observou nas Aulas 13 a 15.' });

  s = novo('ATIVIDADE', CX);
  s.addText('Um erro em cada ficha', { placeholder: 'title' });
  await imagem(s, T('tela_02_corpo_xml.png'), 0.6, 1.3, 5.4, 4.4, 'A aba Body do Insomnia, com 1, Body, e 2, a opção XML', { topo: true, esquerda: true });
  passos(s, ['POST em localhost:5080/api/jogadores', 'Body, XML. Accept desligado', 'Copiem a ficha e mandem com o erro', 'Leiam, consertem e mandem de novo'], 6.35, 1.3, 6.35, 0.95, 1.1, 23);
  destaqueFinal(s, 'Que regra foi quebrada? 201 encerra a ficha.', 5.95, 0.95, 32);
  s.addNotes('Parte A, 14 min. RESPOSTAS (não projetar): ficha 1, regra 2, <time> não fechou; ficha 2, regra 3, <nome> com </Nome>; ficha 3, regra 4, & solto; ficha 4, regra 1, duas tags de fora: pôr <jogadores> em volta. A ficha 4 cria duas fichas. O Insomnia não fecha as tags sozinho.');

  s = novo('ATIVIDADE', CX);
  s.addText('Agora, do zero: a ficha da Vivi', { placeholder: 'title' });
  codigo(s, ['{', '  "nome": "Vivi",', '  "time": "Roxo",', '  "posicao": "Gol",', '  "gols": 1', '}'], 0.6, 1.4, 5.7, 3.4, 25, 'middle');
  b.cartao(s, 6.6, 1.4, 6.1, 3.4, {});
  txt(s, 'Em XML, no papel.\nDepois, no Insomnia.', { x: 6.9, y: 1.4, w: 5.5, h: 3.4, fontSize: 32, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Voltou 201? Troquem o 1 por “um” e mandem.', 5.2, 1.1, 34);
  s.addNotes('Parte B, 10 min. Uma pessoa escreve no papel, a outra confere pelas quatro regras; depois invertem para digitar. RESPOSTAS (não projetar): 201; com "um", 400: "A tag <gols> traz "um", e isso não é um número inteiro." Tag de fora com outro nome dá 400 também: o XML está certo, mas o combinado com esta API é jogador.');

  s = novo('CONTEUDO', CX);
  s.addText('Bem escrito não quer dizer certo', { placeholder: 'title' });
  tabela(s, [['O que chegou', 'Segue as regras?', 'A API aceita?'], ['<gols>1</gols>', '', ''], ['<gols>1</Gols>', '', ''], ['<gols>um</gols>', '', '']], 0.6, 1.4, 12.1, [5.3, 3.4, 3.4], { tam: 28, rowH: 0.95, monoCol: 0 });
  destaqueFinal(s, 'Quem percebeu o “um”: o XML ou o programa?', 5.5, 1.15, 36);
  s.addNotes('Conferência, 8 min. RESPOSTAS (não projetar): sim e sim; não e não; SIM e não. Quem percebeu foi o programa. No JSON as aspas já mostram: 1 é número, "um" é texto. Quando empresas trocam XML, combinam os tipos num segundo arquivo, o esquema (PC p. 48, 2.4.2). E a pergunta 2: a resposta veio em JSON porque o Accept estava desligado.');

  s = novo('ATIVIDADE', CX);
  s.addText('Terminou antes? Abra a carta', { placeholder: 'title' });
  passos(s, ['POST em localhost:5080/servico, Body, XML', 'Colem o arquivo carta_soap.xml, da pasta Fichas', 'Achem a ação: onde ela está escrita?', 'Peçam o time 99. De quem é a vez?'], 0.6, 1.4, 12.1, 0.92, 1.06, 27);
  destaqueFinal(s, 'Aqui o endereço não conta nada. Quem conta?', 5.9, 1.0, 34);
  s.addNotes('AT07, complementar, 20 min, para quem terminou a AT03, a AT04 ou a AT05. RESPOSTAS (não projetar): dentro do corpo, na tag BuscarTime; volta 500, e a regra da Aula 15 engana: o SOAP 1.1 manda responder 500 a qualquer erro. Peça a essa pessoa que conte na E7.');

  // ===== E6
  const RO = 'As rotas da oficina';
  pres.addSection({ title: RO });
  aberturaAtividade(RO, { n: 6, titulo: 'As rotas da oficina', formato: 'AT06 · individual, no papel · 30 min', icone: 'FaClipboardList',
    ensinado: ['Desenhar rotas para outro sistema', 'O que entra e o que sai', 'JSON e XML lado a lado'], ferramenta: ['As folhas de hoje', 'Quadro de consulta da Aula 15', 'Computador fechado'],
    esperado: ['Quatro rotas sem ação no endereço', 'Entrada e saída em cada uma', 'A ordem 12 em XML'], conduzir: 'não ajude nas rotas. Anote o que ficou no endereço: ação, número ou singular.',
    notas: 'E6 · 30 min · slides 38 a 41: 24 sozinho, 6 de conferência. É a evidência da aula no plano de ensino: tabela de rotas corrigida e comparação JSON × XML. Quem tem dificuldade na escrita pode explicar em voz alta.' });

  s = novo('ATIVIDADE', RO);
  s.addText('O rascunho da oficina', { placeholder: 'title' });
  tabela(s, [['O que faz', 'O rascunho', 'O certo'], ['Mostra todas as ordens', 'GET /verOrdens', ''], ['As ordens do equipamento 8', 'GET /ordensDaMaquina8', ''], ['Muda a ordem 12 para Concluída', 'GET /fecharOrdem?n=12', ''], ['Apaga a ordem 15, aberta por engano', 'POST /excluirOrdem/15', '']], 0.6, 1.4, 12.1, [4.7, 4.5, 2.9], { tam: 22, rowH: 0.85, monoCol: 1 });
  destaqueFinal(s, 'Em cada linha: o que entra? O que sai?', 5.9, 1.0, 35);
  s.addNotes('14 min para o item 1. São duas coisas: ordens e equipamentos. RESPOSTAS (não projetar): GET /ordens; GET /equipamentos/8/ordens ou GET /ordens?equipamento=8; PATCH /ordens/12, com a situação no corpo; DELETE /ordens/15. "Entra" é número, filtro ou corpo; "sai" é o código e o dado (BE-CT06). Na SA4, essa API vai ser da turma.');

  s = novo('ATIVIDADE', RO);
  s.addText('A ordem 12, na outra roupa', { placeholder: 'title' });
  codigo(s, ['{', '  "id": 12,', '  "equipamento": "PRENSA-08",', '  "horas": 3,', '  "pecas": [', '    "correia",', '    "rolamento"', '  ]', '}'], 0.6, 1.35, 6.2, 4.35, 23, 'middle');
  tresCartoes(s, 7.1, 5.6, 1.35, 1.48, 1.3, [['Todos os dados', 'nenhum pode sumir', 'FaCheckDouble', C.accent1], ['As quatro regras', 'confira uma por uma', 'FaListOl', C.accent3], ['A lista', 'são duas peças, não uma', 'FaCogs', C.accent2]], 23);
  destaqueFinal(s, 'Depois: uma diferença que você viu hoje.', 5.95, 0.95, 33);
  s.addNotes('10 min para os itens 2, 3 e 4. RESPOSTA (não projetar): <ordem id="12"> com equipamento, horas e pecas, e duas tags peca dentro. Aceite o número numa tag. Não aceite <pecas>correia, rolamento</pecas>: viraram um texto só. Lembre a lista R1 a R5 antes de entregarem.');

  s = novo('CONTEUDO', RO);
  s.addText('Duas respostas certas', { placeholder: 'title' });
  codigo(s, ['GET /equipamentos/8/ordens', '', 'GET /ordens?equipamento=8'], 0.6, 1.5, 12.1, 2.4, 34, 'middle');
  tresAoLado(s, 4.2, 1.35, [['Pelo caminho', 'quando a ordem é “do” equipamento', 'FaSitemap', C.accent1], ['Pelo filtro', 'quando quero só algumas', 'FaFilter', C.accent3], ['O que não vale', 'misturar no mesmo sistema', 'FaTimesCircle', C.accent4]], 19);
  destaqueFinal(s, 'Quem decide? A equipe. E anota para todos seguirem.', 5.9, 1.0, 32);
  s.addNotes('Conferência, 6 min, depois de recolher as folhas. Peça a duas pessoas que leiam a linha do equipamento 8: devem aparecer as duas formas. Pergunte pelo PATCH: "Concluída está escrita onde?" (no corpo). É a conversa que a equipe vai ter na SA4, quando desenhar a API da oficina.');

  // ===== E7
  const SO = 'Outro jeito: SOAP';
  pres.addSection({ title: SO });
  s = novo('CONTEUDO', SO);
  s.addText('Antes, a ação ia dentro da carta', { placeholder: 'title' });
  await imagem(s, AI('rest_e_soap.png'), 0.6, 1.1, 12.1, 5.1, 'REST: cada coisa tem o seu endereço e a ação está no método. SOAP: um endereço só, e a ação está dentro da carta em XML', { moldura: false });
  destaqueFinal(s, 'Dá para saber o que o da direita faz sem abrir a carta?', 6.32, 0.66, 28);
  s.addNotes('E7 · 10 min · slides 42 e 43. 5 min aqui. RESPOSTA (não projetar): não; o endereço e o método são sempre os mesmos. O curso recomenda conhecer o SOAP (PC p. 51): nesta aula, só para reconhecer. Se alguém fez a AT07, é essa pessoa quem conta.');

  s = novo('CONTEUDO', SO);
  s.addText('Uma carta de verdade', { placeholder: 'title' });
  await imagem(s, D('tela_12_carta.png'), 0.6, 1.15, 12.1, 4.85, 'O Insomnia com POST em /servico: à esquerda, o envelope com BuscarTime e o número 1; à direita, o envelope com o time Azul', { topo: true });
  destaqueFinal(s, 'Achem: o envelope, a ação e o time Azul.', 6.2, 0.8, 32);
  s.addNotes('AO VIVO, 5 min. POST em localhost:5080/servico, Body, XML, com a carta_soap.xml. Troque o 1 por 99: volta 500, com a explicação dentro da carta. Pergunte: "pela Aula 15, de quem seria a vez?". RESPOSTA (não projetar): pareceria do servidor, mas o pedido é que está errado. No SOAP 1.1 todo erro é 500: é preciso abrir a carta. Ainda há serviços assim em bancos, indústrias e governos.');

  // ===== E8
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('Um combinado que o time inteiro segue', { placeholder: 'title' });
  linhas(s, 1.4, 1.0, 1.18, [['Sem combinado', '/verOrdens, /listaOrdens, /ordem_todas', C.accent4], ['Com combinado', '/ordens', C.accent3], ['Quem ganha', 'quem chega depois e consegue adivinhar', C.accent1]], { tam: 26, tamT: 25, wT: 3.4 });
  destaqueFinal(s, 'Onde mais, na sua vida, um combinado evita perguntas?', 5.2, 1.2, 33);
  s.addNotes('E8 · 15 min · slides 44 a 48. 3 min. É a Educação para o Trabalho de hoje (PC p. 28): seguir um padrão da equipe, mesmo quando você faria de outro jeito. Exemplos: placas de trânsito, regras do jogo, cores dos fios, 5S na oficina.');

  s = novo('CONTEUDO', FI);
  s.addText('A pesquisa é para a próxima aula', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['Três fichas', 'ASP.NET Core e mais dois frameworks', 'FaClone', C.accent1], ['Mesmos critérios', 'na mesma ordem, para comparar', 'FaBalanceScale', C.accent3], ['De onde veio', 'o endereço e o dia de cada dado', 'FaLink', C.accent2]], { tamT: 27, tam: 22 });
  destaqueFinal(s, 'BE-NP2a: a conferência é no começo da Aula 17.', 4.85, 1.1, 34);
  frase(s, 'Travou? Diga hoje: a página e o que procurava.', 6.25, C.accent2, 26);
  s.addNotes('5 min. É a última chance de tirar dúvida antes da entrega. Resolva no máximo duas com a turma; as outras, por escrito. Quem não tem computador em casa: horário no laboratório ou na biblioteca, em conversa particular. As horas não presenciais dependem de registro da escola (PEN-09).');

  s = novo('CONTEUDO', FI);
  s.addText('Onde estamos na pesquisa', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa3.png'), 0.6, 1.15, 12.1, 4.95, 'As seis aulas da SA3, com a aula 16 em destaque', { moldura: false });
  destaqueFinal(s, 'Que critério de hoje entra na escolha do framework?', 6.25, 0.72, 29);
  s.addNotes('1 min. RESPOSTA possível: "ele fala JSON e XML?" e "é fácil escrever rotas nele?". Quem quiser pode juntar esse critério às três fichas. Faltam o framework no computador (17) e o parecer (18).');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['A folha da AT06', 'confira se está com nome', 'FaClipboardList', C.accent3], ['As janelas', 'fechem a API e o Insomnia', 'FaPowerOff', C.accent4]], 20);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Hoje eu travei e resolvi com...', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'o material, o corpo da resposta, uma pessoa ou o docente? Marque no fechamento.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'O endereço diz a coisa. O método diz a ação.', 5.35, 1.3, 38);
  s.addNotes('5 min. O fechamento é individual. Recolha a AT06, se ainda não recolheu, e os fechamentos. As folhas das AT03 a AT05 ficam com a dupla: a tabela de rotas volta na SA4. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'Na próxima aula: o seu primeiro servidor', 'A API de hoje veio pronta. Quantas linhas de C# você acha que são precisas para ligar uma?', 'FaRocket', '1 min. Aula 17: o primeiro projeto ASP.NET Core. Pergunte e não responda. Peça que escrevam o palpite no canto do caderno: ele é conferido na próxima aula. E lembre as três fichas da BE-NP2a.');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
