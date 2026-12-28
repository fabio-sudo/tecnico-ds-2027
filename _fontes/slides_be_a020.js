// Gera a apresentação da Aula 20 de BE (BE-A020): 07_Programacao_Backend/Aula_020/Apresentacao.pptx
// Uso: node slides_be_a020.js
// Empresa, pessoas, times e ordens fictícios. As telas do Postman são reais (28/12/2026), sem conta.
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_020');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a020_slides', exec: path.join(__dirname, 'build', 'be_a020', 'execucoes.json'),
  titulo: 'BE — Aula 20: listar e buscar ordens', assunto: 'Programação Back-End — BE-A020',
  rodape: 'BE · Aula 20 — API da oficina · Empresa, pessoas, times e ordens são fictícios',
  tipos: ['List', 'Jogador', 'JogadoresController', 'OrdemDeServico', 'StatusDaOrdem', 'ActionResult', 'ControllerBase', 'ApiController', 'Route', 'HttpGet', 'DateOnly'],
});
const { pres, C, novo, txt, imagem, codigo, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas, aberturaAtividade, secao, AI } = b;
const D = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });
const CTL = fs.readFileSync(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', 'AT03_ApiDoCampeonato', 'Controllers', 'JogadoresController.cs'), 'utf8').replace(/\r/g, '').replace(/^\uFEFF/, '').split('\n');
const trechoCtl = (de, ate) => { const a = CTL.findIndex((x) => x.includes(de)), z = CTL.findIndex((x, i) => i >= a && x.trimEnd() === ate); if (a < 0 || z < 0) throw new Error(`Sem ${de}..${ate}`); return CTL.slice(a, z + 1); };   // o código projetado é o que foi testado
const semRecuo = (ls) => { const n = Math.min(...ls.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return ls.map((x) => x.slice(n)); };
const BUSCAR = semRecuo(trechoCtl('[HttpGet("{id}")]', '        }'));
// Corta a tela do Postman: só a barra do pedido e a resposta.
const tela = (n, nome, x, y, w, h) => b.recorte(n, nome, x, y, w, h, 1);

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1
  const PR = 'Retomada';
  pres.addSection({ title: PR });
  s = novo('ESCURO', PR);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 20', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Listar e buscar', { placeholder: 'title' });
  s.addText('As ordens entram na API da oficina', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA4 — API de ordens de serviço', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaSearch', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 15 min · slides 1 a 5. Antes de começar: toda dupla tem o projeto no GitHub? Quem foi a Pessoa 2 na Aula 19 tem a pasta api-da-oficina no próprio computador? Os kits da AT02 estão impressos, um por dupla? O Postman abre sem conta? As pastas da Aula 20 estão nas máquinas?');

  s = novo('CONTEUDO', PR);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'O álbum de figurinhas', 'Sozinho e em dupla, no papel'],
    ['2', 'O quebra-cabeça do método', 'Em dupla, com tiras de papel'],
    ['3', 'Os jogadores do campeonato', 'Junto comigo, no computador'],
    ['', 'Intervalo', ''],
    ['3', 'O filtro do campeonato', 'Junto comigo, no computador'],
    ['4', 'As ordens da oficina', 'Em dupla, no projeto de vocês'],
    ['5', 'A outra dupla testa', 'Duas duplas']], 0.6, 1.35, 12.1, [0.8, 6.0, 5.3], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('Um minuto. E1 15 + E2 20 + E3 30 + E4 30 + E5 25 + E6 65 + E7 25 + E8 15 = 225 min letivos. O intervalo de 15 min fica fora da soma. A frase do dia: "teste o certo e teste o errado".');

  s = novo('CONTEUDO', PR);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', 'GET /api/ordens?status=Aberta. O que entra, e onde?', C.accent1], ['Verde', 'Deu 404. Que palavra pode faltar na classe?', C.accent3], ['Laranja', '[Route("api/partidas")] e [HttpGet("hoje")]: que endereço dá?', C.accent2], ['Cinza', 'A sua dupla enviou uma parte. Que comando traz para você?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('4 min. São as quatro linhas do semáforo da Aula 19. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): o status, no filtro; public; /api/partidas/hoje; git pull. São as perguntas previstas nos Critérios da Aula 19, seção 7. Um terço ou mais das duplas sem projeto no GitHub? Use a rota alternativa do Guia, seção 2.');

  s = novo('CONTEUDO', PR);
  s.addText('O supervisor quer só os tornos', { placeholder: 'title' });
  tabela(s, [['', 'Que pedido ele faz?'], ['A', 'GET /api/equipamentos/Torno'], ['B', 'GET /api/equipamentos?tipo=Torno'], ['C', 'GET /api/verTornos'], ['D', 'POST /api/equipamentos/tornos']], 0.6, 1.4, 12.1, [1.1, 11.0], { tam: 30, rowH: 0.78, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'E por que não as outras três?', 5.7, 1.1, 38);
  s.addNotes('4 min. É a pergunta do fechamento da Aula 19. Mãos levantadas para cada letra; depois, uma pessoa por letra explica. RESPOSTA (não projetar): B. A: depois da barra vai o número de UMA máquina, e "Torno" não é o número de ninguém. C: o endereço diz a coisa, não a ação. D: ver é GET. Muita gente na A? Ótimo: a AT01 é sobre isso. Devolva as folhas do fechamento agora, sem comentar nomes.');

  s = novo('CONTEUDO', PR);
  s.addText('Três cartões do quadro são de hoje', { placeholder: 'title' });
  emLinha(s, 1.4, 3.1, [['Todas as ordens', 'GET /api/ordens', 'FaListUl', C.accent1], ['Uma só', 'GET /api/ordens/12', 'FaSearch', C.accent2], ['Só as abertas', 'GET /api/ordens?status=Aberta', 'FaFilter', C.accent3]], { tamT: 28, tam: 21 });
  destaqueFinal(s, 'Hoje, quem foi a Pessoa 2 digita primeiro.', 4.95, 1.1, 37);
  frase(s, 'Antes de programar as ordens, treinamos com jogadores.', 6.3, C.accent2, 26);
  s.addNotes('3 min. Abra o ROTAS.md de uma dupla, com licença dela, e mostre as três linhas com "combinada". No fim da aula, elas dizem "pronta". Alguém faltou na Aula 19? A dupla mostra o projeto em dois minutos e a pessoa clona durante a AT04 (Guia, seção 2).');

  // ===== E2
  const AL = 'O álbum';
  pres.addSection({ title: AL });
  aberturaAtividade(AL, { n: 1, titulo: 'O álbum de figurinhas', formato: 'AT01 · individual, depois em dupla · 20 min', icone: 'FaImages',
    ensinado: ['Pedir uma é diferente de pedir algumas', 'Quando é 404', 'Quando é 200 com lista vazia'], ferramenta: ['Lápis e papel', 'Caderno, AT01', 'Computador fechado'],
    esperado: ['Cinco respostas em português', 'Cinco pedidos com código e corpo', 'A regra completa'], conduzir: 'deixe a dúvida “404 ou lista vazia?” crescer. Só responda no fim.',
    notas: 'E2 · 20 min · slides 6 a 10. AT01: sozinho 5, em dupla 8, a turma 7. É a pergunta 4 do diagnóstico da Aula 13 (ler uma consulta) com outra roupa, e retoma a Aula 14, em que a turma viu o 404 e a lista vazia prontos.' });

  s = novo('ATIVIDADE', AL);
  s.addText('Responda às mensagens', { placeholder: 'title' });
  await imagem(s, AI('album.png'), 0.6, 1.3, 6.9, 4.0, 'O álbum com seis figurinhas coladas, de 1 a 6, e os lugares 7 e 8 vazios', { moldura: false, topo: true });
  tabela(s, [['A mensagem'], ['“Você tem a 3?”'], ['“Tem a 8?”'], ['“Quais do Verde?”'], ['“Quais do Amarelo?”'], ['“Tem a banana?”']], 7.8, 1.35, 4.9, [4.9], { tam: 24, rowH: 0.64 });
  destaqueFinal(s, 'Sozinho, em português. 5 minutos.', 5.75, 1.05, 37);
  s.addNotes('5 min, em silêncio. Quem colecionou figurinhas da Copa já fez isso. Resposta em português mesmo: "tenho, é a Duda". Não fale de código ainda. A última mensagem é boba de propósito.');

  s = novo('ATIVIDADE', AL);
  s.addText('E se quem responde é a API?', { placeholder: 'title' });
  tabela(s, [['A mensagem', 'O pedido', 'Código', 'O corpo'], ['Tem a 3?', 'GET /api/jogadores/__', '', ''], ['Tem a 8?', 'GET /api/jogadores/__', '', ''], ['Quais do Verde?', 'GET /api/jogadores?______', '', ''], ['Quais do Amarelo?', 'GET /api/jogadores?______', '', ''], ['Tem a banana?', 'GET /api/jogadores/banana', '', '']], 0.6, 1.4, 12.1, [3.2, 5.0, 1.4, 2.5], { tam: 23, rowH: 0.7, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'A 8 e o Amarelo dão o mesmo código?', 5.95, 0.95, 36);
  s.addNotes('8 min, em dupla. É a mesma API da Aula 14, e lá a turma viu as respostas. Circule e ouça a conversa sobre a última linha do slide. Conte as duplas que puseram 404 no Amarelo e anote no quadro: "__ duplas". RESPOSTAS (não projetar): /3, 200, a Duda; /8, 404; ?time=Verde, 200, Duda e Léo; ?time=Amarelo, 200, [ ]; banana, 400.');

  s = novo('CONTEUDO', AL);
  s.addText('Uma ou algumas?', { placeholder: 'title' });
  await imagem(s, AI('uma_ou_algumas.png'), 0.6, 1.1, 12.1, 5.7, 'Uma: o número no caminho; achou, 200; não achou, 404. Algumas: o filtro depois do ponto de interrogação; achou, 200 e a lista; não achou, 200 e a lista vazia', { moldura: false });
  s.addNotes('4 min. SÓ PROJETE DEPOIS das duplas. Volte à contagem do quadro. Explique com o álbum: "quais do Amarelo você tem? Nenhuma" é uma resposta certa. "Me mostra a 8" não tem resposta: ela não está ali. Peça que a turma diga a frase em voz alta: uma, achou ou 404; algumas, a lista, mesmo vazia.');

  s = novo('CONTEUDO', AL);
  s.addText('De quem é a vez?', { placeholder: 'title' });
  await imagem(s, AI('codigos_de_hoje.png'), 0.6, 1.15, 12.1, 4.45, '200, está aqui. 404, não existe. 400, não entendi. 500, eu tropecei. A vez de quem pediu nos 4XX, e a nossa nos 5XX', { moldura: false });
  destaqueFinal(s, 'Hoje, é você quem programa dois desses.', 5.85, 1.0, 36);
  s.addNotes('3 min. Retoma a Aula 15 (famílias) e prepara a AT02. PERGUNTE: "quais dois?". RESPOSTA (não projetar): o 200 e o 404. O 400 de hoje vem pronto do framework, e o 500 ninguém quer. Deixe a figura à mão para a AT05.');

  // ===== E3
  const QC = 'O quebra-cabeça';
  pres.addSection({ title: QC });
  aberturaAtividade(QC, { n: 2, titulo: 'O quebra-cabeça do método', formato: 'AT02 · em dupla · 30 min', icone: 'FaPuzzlePiece',
    ensinado: ['O número que vem no endereço', 'Procurar um, que pode não existir', 'Responder 404 ou 200'], ferramenta: ['Kit do Método: 9 tiras e o tabuleiro', 'Tesoura', 'O álbum da AT01'],
    esperado: ['Seis tiras na ordem', 'Três tiras de fora, com o motivo', 'O caminho de três pedidos'], conduzir: 'explique as quatro peças novas e só depois entregue as tiras.',
    notas: 'E3 · 30 min · slides 11 a 17. AT02: explicação 8, montar 9, o caminho 8, a turma 5. É um problema de Parsons: a turma lê e ordena código antes de escrever. Diminui o erro de digitação na AT03.' });

  s = novo('CONTEUDO', QC);
  s.addText('O número chega ao método', { placeholder: 'title' });
  await imagem(s, AI('do_endereco_ao_metodo.png'), 0.6, 1.1, 12.1, 5.7, 'O 3 do endereço passa pela etiqueta HttpGet com id entre chaves, chega ao int id do método e entra na busca', { moldura: false });
  s.addNotes('2 min. Siga o 3 com o dedo, de cima para baixo. As chaves são um lugar vago com nome. PERGUNTE: "e se eu escrever {numero} em cima e int id embaixo?". RESPOSTA (não projetar): compila, o número não chega, e todo pedido dá 404. Testamos.');

  s = novo('CONTEUDO', QC);
  s.addText('E se não tem ninguém?', { placeholder: 'title' });
  tabela(s, [['', 'Achou', 'Não achou'], ['First', 'devolve o jogador', 'o pedido cai: 500'], ['FirstOrDefault', 'devolve o jogador', 'devolve null']], 0.6, 1.4, 12.1, [4.0, 4.0, 4.1], { tam: 28, rowH: 0.9, negritoCol0: true, destaque: [2] });
  destaqueFinal(s, 'null quer dizer “nada”. Ninguém.', 4.5, 1.1, 40);
  frase(s, 'Não é zero. Não é um texto vazio. É a caixa sem nada dentro.', 6.0, C.accent2, 27);
  s.addNotes('2 min. O First é da Aula 10, e ela já avisou que ele para quando a lista está vazia. Numa API, pedir o que não existe é comum: o servidor não pode cair por isso. OrDefault: "ou o vazio". Uma caixa de tênis sem tênis: a caixa existe, e dentro não há nada.');

  s = novo('CONTEUDO', QC);
  s.addText('A interrogação avisa', { placeholder: 'title' });
  await imagem(s, AI('interrogacao.png'), 0.6, 1.2, 12.1, 4.0, 'string com interrogação: o filtro pode não vir. Jogador com interrogação: pode não achar ninguém. Tecnico com interrogação: a ordem aberta ainda não tem técnico', { moldura: false });
  destaqueFinal(s, 'Pode vir null? Então confira antes de usar.', 5.6, 1.15, 36);
  s.addNotes('2 min. Mostre só o do meio agora; os outros dois voltam na AT03, Parte C, e na AT04. Sem a interrogação, o Visual Studio mostra um aviso (CS8600), e o programa roda. Ela não muda o que acontece: ela avisa quem lê e o próprio Visual Studio.');

  s = novo('ATIVIDADE', QC);
  s.addText('Nove tiras. Seis servem', { placeholder: 'title' });
  await imagem(s, D('kit_tabuleiro.png'), 0.6, 1.3, 6.6, 4.65, 'O tabuleiro do kit, com seis lugares numerados', { topo: true });
  tresCartoes(s, 7.5, 5.2, 1.3, 1.5, 1.34, [['Leiam em voz alta', 'o que esta linha faz?', 'FaVolumeUp', C.accent1], ['Montem de 1 a 6', 'e anotem as letras', 'FaSortNumericDown', C.accent3], ['As três de fora', 'por que não servem?', 'FaTrash', C.accent2]], 22);
  destaqueFinal(s, '9 minutos. Ninguém digita nada.', 6.1, 0.82, 34);
  s.addNotes('9 min. Mais 2 min antes, para falar de ActionResult, NotFound() e Ok(): "o método pode devolver um jogador ou um código; por isso o tipo é ActionResult<Jogador>". RESPOSTA (não projetar): F, D, H, C, G, A. Sobram B, E e I. Quem termina cedo escreve por que cada uma não serve. PERGUNTAS para quem trava: "como o método sabe qual número?"; "o que acontece logo depois de procurar?".');

  s = novo('ATIVIDADE', QC);
  s.addText('Sigam o pedido com o dedo', { placeholder: 'title' });
  tabela(s, [['O pedido', 'id', 'achado', 'Passa pelos lugares', 'Código'], ['GET /api/jogadores/3', '3', 'Duda', '1, 2, ...', ''], ['GET /api/jogadores/8', '', '', '', ''], ['GET /api/jogadores/1', '', '', '', '']], 0.6, 1.4, 12.1, [4.6, 1.0, 1.8, 3.1, 1.6], { tam: 25, rowH: 0.92, monoCol: 0 });
  destaqueFinal(s, 'O return acaba o método.', 5.5, 1.2, 42);
  s.addNotes('8 min, com 2 min para o palpite do item 3. É o teste de mesa da Aula 8 de Lógica, agora com pedidos. RESPOSTAS (não projetar): /3 passa por 1, 2, 3, 4 e 6, e dá 200; /8: id 8, achado null, 1, 2, 3, 4 e 5, e dá 404; /1: Bia, 1, 2, 3, 4 e 6, 200. Quem passa pelo 5 não chega ao 6. Palpite do item 3: não responda; eles vão testar na AT03.');

  s = novo('CONTEUDO', QC);
  s.addText('O método, por partes', { placeholder: 'title' });
  await imagem(s, AI('buscar_por_partes.png'), 0.6, 1.05, 12.1, 5.75, 'O método Buscar com seis marcas: o número, o ActionResult, o FirstOrDefault, o if, o NotFound e o Ok', { moldura: false });
  s.addNotes('3 min. SÓ PROJETE DEPOIS que as duplas montaram. Cada dupla corrige o tabuleiro. Compare com o porteiro da festa: olha a lista, não achou o nome, diz "não está"; achou, deixa entrar. Uma pessoa lê o método inteiro em português. O tabuleiro montado fica na mesa: é a cola da AT03.');

  // ===== E4
  const JG = 'Os jogadores';
  pres.addSection({ title: JG });
  aberturaAtividade(JG, { n: 3, titulo: 'Os jogadores do campeonato', formato: 'AT03 · cada um no seu computador · 30 + 25 min', icone: 'FaLaptopCode',
    ensinado: ['A lista e a busca no controller', 'O filtro que vem depois do “?”', 'Guardar pedidos no projeto'], ferramenta: ['Visual Studio 2026', 'Postman, sem conta', 'Pasta AT03_ParaCopiar'],
    esperado: ['200 no 3, 404 no 99', 'O filtro por time', 'Cinco pedidos no arquivo .http'], conduzir: 'o palpite é escrito antes do teste. Sem palpite, não vale enviar.',
    notas: 'E4 · 30 min · slides 18 a 24, e E5 · 25 min · slides 26 a 32. AT03: Parte A 12, Parte B 18, intervalo, Parte C 15, Parte D 10. Apoio: AT07, no lugar das Partes B e C. Quem não tem o projeto da Aula 19 usa a pasta AT03_ApiDoCampeonato.' });

  s = novo('ATIVIDADE', JG);
  s.addText('Parte A: o mesmo molde dos times', { placeholder: 'title' });
  tabela(s, [['', 'TimesController', 'JogadoresController'], ['O endereço', 'api/times', 'api/jogadores'], ['A lista', 'Times.txt', 'Jogadores.txt'], ['O método', 'List<Time> Listar()', 'List<Jogador> Listar()']], 0.6, 1.4, 12.1, [2.9, 4.4, 4.8], { tam: 26, rowH: 0.8, negritoCol0: true, destaque: [] });
  tresAoLado(s, 4.95, 1.2, [['Jogador.cs', 'copie para Modelos', 'FaCopy', C.accent3], ['Controller novo', 'Adicionar, Classe', 'FaPlus', C.accent1], ['Ctrl + F5', 'qual é a sua porta?', 'FaPlay', C.accent2]], 21);
  frase(s, 'Uma coisa, um controller. Agora são três coisas.', 6.35, C.accent2, 26);
  s.addNotes('12 min com o próximo slide. A turma faz quase sozinha: é a Aula 19 de novo. Abra o TimesController do lado e pergunte o que muda. ATENÇÃO: a classe nova nasce sem public. CS0101 (já contém uma definição): a pessoa colou a classe duas vezes. O PartidasController da AT06 da Aula 19 também pode estar lá; não atrapalha.');

  s = novo('CONTEUDO', JG);
  s.addText('O pedido no Postman, sem conta', { placeholder: 'title' });
  await imagem(s, AI('postman_todos.png'), 0.6, 1.25, 7.9, 5.55, 'O Postman com cinco marcas: método, endereço, Send, código e corpo', { topo: true, esquerda: true });
  linhasLado(s, 8.75, 3.95, [['1', 'o método'], ['2', 'o endereço, com a sua porta'], ['3', 'Send: envia'], ['4', 'o código'], ['5', 'o corpo']], 1.3, 0.84, 0.98, 22);
  s.addNotes('AO VIVO. O Postman é o da Aula 14: o cliente leve, sem entrar em conta. Fechou a tela de entrada? Procure o texto que deixa seguir sem conta. A sua porta não é 5080: ela está na janela preta. RESPOSTA do item 4 (não projetar): voltam seis. Postman não abre em alguma máquina: use o navegador para os GET, ou o arquivo .http (Plano B, seção 1).');

  s = novo('CONTEUDO', JG);
  s.addText('Parte B: das tiras para o teclado', { placeholder: 'title' });
  codigo(s, BUSCAR, 0.6, 1.25, 12.1, 4.75, 18, 'middle');
  destaqueFinal(s, 'Digite embaixo do Listar, dentro da classe.', 6.15, 0.8, 32);
  s.addNotes('8 min. Primeiro, peça que copiem do tabuleiro; projete este código para quem travou ou para conferir. ERROS que vão aparecer: CS0103 em NotFound (faltou : ControllerBase); CS0428 (faltaram os parênteses); CS0272 (um igual só); método fora da classe. Todos na seção 12 do Material Teórico.');

  s = novo('ATIVIDADE', JG);
  s.addText('O palpite vem primeiro', { placeholder: 'title' });
  tabela(s, [['O pedido', 'Meu palpite', 'O código', 'Tem corpo?'], ['/api/jogadores/3', '', '', ''], ['/api/jogadores/99', '', '', ''], ['/api/jogadores/abc', '', '', ''], ['/api/jogador/3', '', '', '']], 0.6, 1.4, 12.1, [5.0, 2.6, 2.2, 2.3], { tam: 26, rowH: 0.82, monoCol: 0 });
  destaqueFinal(s, 'Escreva os quatro. Só depois envie.', 5.8, 1.05, 40);
  s.addNotes('5 min. RESPOSTAS (não projetar): 200 e a Duda; 404 com corpo ("title": "Not Found"); 400, "The value \'abc\' is not valid."; 404 sem corpo. Depois do teste, pergunte: "os dois 404 são iguais?". A turma descobre a diferença olhando o corpo. Quem só anotou o código volta e olha.');

  s = novo('CONTEUDO', JG);
  s.addText('Dois 404 diferentes', { placeholder: 'title' });
  await imagem(s, AI('dois_404.png'), 0.6, 1.1, 12.1, 4.85, 'Sem corpo: ninguém atende esse endereço. Com corpo: o método atendeu e não achou', { moldura: false });
  destaqueFinal(s, 'Apareceu um 404? Olhe o corpo.', 6.1, 0.85, 36);
  s.addNotes('2 min. SÓ PROJETE DEPOIS do teste. A comparação: a rua não existe, ou a rua existe e aquela casa não. O primeiro é engano de endereço; o segundo é a sua API trabalhando. É a dica que mais economiza tempo no resto da SA4.');

  s = novo('ATIVIDADE', JG);
  s.addText('E se eu esquecer o if?', { placeholder: 'title' });
  codigo(s, ['Jogador? achado = jogadores.FirstOrDefault(jogador => jogador.Id == id);', '', '// if (achado == null)', '// {', '//     return NotFound();', '// }', '', 'return Ok(achado);'], 0.6, 1.35, 12.1, 3.5, 19, 'middle');
  destaqueFinal(s, 'Peça o 99. Que código veio?', 5.15, 1.1, 40);
  frase(s, 'Compilou. O 3 funciona. Quem ia descobrir?', 6.4, C.accent2, 27);
  s.addNotes('3 min, e o intervalo. RESPOSTA (não projetar): 204, sem corpo: "deu certo, e não há nada para mostrar". A tela fica em branco e a pessoa não sabe por quê. Volte ao palpite do item 3 da AT02: quem acertou? A frase do dia nasce aqui: teste o certo e teste o errado. CONFIRA que todos tiraram as barras.');

  s = novo('ESCURO', JG);
  secao(s, 'Intervalo', 'Na volta, a lista aprende a separar.', 'FaCoffee', 'Intervalo de 15 min, não letivo. Copie AT04_ParaCopiar para as máquinas. Decida quem fará a AT07 no lugar das Partes B e C: quem não chegou ao 404. O Material Teórico pode ser distribuído agora.');

  // ===== E5
  const FT = 'O filtro';
  pres.addSection({ title: FT });
  s = novo('ATIVIDADE', FT);
  s.addText('Antes de mudar o código', { placeholder: 'title' });
  terminalPedido(s, 'GET', '/api/jogadores?time=Azul', 1.45);
  emLinha(s, 2.55, 2.85, [['0', 'jogadores', 'FaTimes', C.accent4], ['2', 'jogadores', 'FaUserFriends', C.accent3], ['6', 'jogadores', 'FaUsers', C.accent1], ['404', 'não existe', 'FaQuestion', C.accent2]], { tamT: 34, tam: 24 });
  destaqueFinal(s, 'Quantos voltam? Vote, e só depois envie.', 5.7, 1.1, 38);
  s.addNotes('E5 · 25 min · slides 26 a 32. 2 min. Mãos para cada opção. RESPOSTA (não projetar): seis. O Listar não olha o que vem depois do "?", e ninguém avisa. Pergunte: "a API disse que não entendeu?". Não: ela devolveu 200. É a primeira surpresa silenciosa da tarde.');

  s = novo('CONTEUDO', FT);
  s.addText('A lista que ouve o filtro', { placeholder: 'title' });
  await imagem(s, AI('listar_por_partes.png'), 0.6, 1.05, 12.1, 5.75, 'O método Listar com cinco marcas: o endereço da classe, string time com interrogação, o if do null, a lista inteira e o Where', { moldura: false });
  s.addNotes('3 min. O nome que vem depois do "?" e o nome da variável são iguais: time e time. Where e ToList são da Aula 10. PERGUNTE: "e se ninguém for do time pedido? Preciso de outro if?". RESPOSTA (não projetar): não; o Where devolve lista vazia sozinho. Esconda o slide quando começarem a completar o caderno.');

  s = novo('ATIVIDADE', FT);
  s.addText('Parte C: completem e testem', { placeholder: 'title' });
  codigo(s, ['[HttpGet]', 'public List<Jogador> Listar(string? time)', '{', '    if (time == ______)', '    {', '        return ____________;', '    }', '', '    return jogadores._______(jogador => jogador.Time == ______).ToList();', '}'], 0.6, 1.3, 12.1, 4.2, 18, 'middle');
  destaqueFinal(s, 'Um [HttpGet] só. Não crie outro método.', 5.8, 1.05, 36);
  s.addNotes('6 min. RESPOSTAS (não projetar): null; jogadores; Where; time. O engano mais comum é escrever um segundo [HttpGet] só para o filtro: compila, e dá 500 com AmbiguousMatchException, porque são dois métodos para o mesmo endereço. Sem a interrogação em string?, o GET sem filtro dá 400: "The time field is required."');

  s = novo('ATIVIDADE', FT);
  s.addText('O palpite vem primeiro, de novo', { placeholder: 'title' });
  tabela(s, [['O pedido', 'Eu acho que voltam', 'Código', 'Voltaram'], ['/api/jogadores', '', '', ''], ['/api/jogadores?time=Azul', '', '', ''], ['/api/jogadores?time=Amarelo', '', '', ''], ['/api/jogadores?time=azul', '', '', ''], ['/api/jogadores?tme=Azul', '', '', '']], 0.6, 1.4, 12.1, [5.7, 3.1, 1.5, 1.8], { tam: 24, rowH: 0.7, monoCol: 0, destaque: [4, 5] });
  destaqueFinal(s, 'Os dois últimos têm um erro. A API avisa?', 5.9, 1.0, 36);
  s.addNotes('4 min. RESPOSTAS (não projetar): 6; 2; 0 e [ ]; 0; 6. Todos com 200. azul com minúscula: para o ==, é outro texto. tme: a API não conhece esse nome, então é como se não houvesse filtro. A conclusão: o código 200 não garante que a resposta é a que você queria. Olhe o corpo.');

  s = novo('CONTEUDO', FT);
  s.addText('Os dois métodos, lado a lado', { placeholder: 'title' });
  await imagem(s, AI('dois_caminhos.png'), 0.6, 1.1, 12.1, 5.7, 'Buscar uma: achou? Não, 404; sim, 200. Listar algumas: veio filtro? Não, 200 e a lista inteira; sim, 200 e os que combinam', { moldura: false });
  s.addNotes('2 min. O fluxograma da Aula 7 de Lógica, com duas decisões. PERGUNTE: "em qual dos dois lados existe um 404?". RESPOSTA (não projetar): só no da esquerda. Quem está no lado direito sempre recebe uma lista.');

  s = novo('ATIVIDADE', FT);
  s.addText('Parte D: guarde os pedidos', { placeholder: 'title' });
  b.bloco(s, ['### O 3: 200 e o jogador', 'GET {{ApiDoCampeonato_HostAddress}}/api/jogadores/3', '', '### O 99 não existe: 404', 'GET {{ApiDoCampeonato_HostAddress}}/api/jogadores/99'], 0.6, 1.35, 12.1, 2.6, 21, 'middle');
  tresAoLado(s, 4.25, 1.35, [['###', 'separa e diz o que se espera', 'FaHashtag', C.accent1], ['{{ }}', 'a porta, num lugar só', 'FaDoorOpen', C.accent3], ['Vai no commit', 'os pedidos não se perdem', 'FaCloudUploadAlt', C.accent2]], 21);
  destaqueFinal(s, 'Faça mais três: todos, o Azul e o Amarelo.', 5.9, 1.0, 34);
  s.addNotes('10 min. O arquivo ApiDoCampeonato.http nasceu com o projeto, na Aula 19. A primeira linha dele guarda a porta. Por que não uma coleção no Postman? Salvar lá pede conta (decisão da Aula 14). O arquivo .http vai para o GitHub e abre no Visual Studio: "Enviar solicitação" aparece em cima de cada pedido. Esse botão não foi testado por nós: se não aparecer, copie o endereço para o Postman.');

  s = novo('CONTEUDO', FT);
  s.addText('Teste o certo e teste o errado', { placeholder: 'title' });
  linhas(s, 1.4, 1.15, 1.35, [['Uma', 'um número que existe, e um que não existe', C.accent2], ['Algumas', 'um filtro que acha, e um que não acha ninguém', C.accent3], ['O corpo', 'o código 200 não basta: olhe o que voltou', C.accent1]], { tam: 27, tamT: 27, wT: 2.4 });
  destaqueFinal(s, 'Todos com os cinco pedidos? Agora, a oficina.', 5.7, 1.1, 35);
  s.addNotes('Fecha a AT03. Confira com a mão levantada: "quem tem 200 no 3 e 404 no 99?". Menos de dois terços? Não abra a AT04 ainda: refaça a Parte B com a turma (Guia, seção 4). Fechem as janelas pretas do campeonato.');

  // ===== E6
  const OF = 'As ordens da oficina';
  pres.addSection({ title: OF });
  aberturaAtividade(OF, { n: 4, titulo: 'As ordens da oficina', formato: 'AT04 · em dupla · 65 min', icone: 'FaIndustry',
    ensinado: ['Cumprir a tabela de rotas', 'Filtrar por um status, que é um enum', 'Trabalhar em revezamento no Git'], ferramenta: ['O projeto da dupla e o GitHub', 'Pasta AT04_ParaCopiar', 'ROTAS.md, QUADRO.md e Postman'],
    esperado: ['Três rotas prontas', 'Seis pedidos no .http', 'Commit das duas pessoas'], conduzir: 'primeiro a tabela de rotas, depois o código da AT03. A resposta está num dos dois.',
    notas: 'E6 · 65 min · slides 33 a 41. AT04: combinar 5, Parte A 24, Parte B 16, Parte C 14, Parte D 6. Avise os tempos em voz alta. Dupla que terminar antes: AT06, só os tornos. Observe o CR08: quem começa, quem avisa que atrasou.' });

  s = novo('CONTEUDO', OF);
  s.addText('Hoje é revezamento', { placeholder: 'title' });
  await imagem(s, AI('revezamento.png'), 0.6, 1.1, 12.1, 5.7, 'Parte A: a Pessoa 1 digita. Parte B: a Pessoa 2 digita. Parte C: os dois, cada um num arquivo. Quem começa faz pull, quem termina faz push', { moldura: false });
  s.addNotes('5 min, com a combinação e o quadro. Como numa corrida de revezamento: o bastão é o push. Quem foi a Pessoa 2 na Aula 19 é a Pessoa 1, e usa a pasta que clonou. Trio: a terceira pessoa faz a Parte C dos papéis. Um cartão por pessoa em FAZENDO.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A: ver todas e procurar uma', { placeholder: 'title' });
  passos(s, ['git pull, na pasta do projeto', 'Copiem os dois arquivos para Modelos, e leiam', 'OrdensController, com a lista de Ordens.txt', 'Listar todas, e buscar pelo número', 'Testem: todas, a 12 e a 99. Commit e push'], 0.6, 1.35, 12.1, 0.8, 0.92, 26);
  destaqueFinal(s, 'O endereço está na tabela de rotas.', 6.1, 0.85, 35);
  s.addNotes('24 min, no computador da Pessoa 1. RESPOSTAS (não projetar): Aberta, EmAndamento, Concluida; string? Tecnico avisa que a ordem pode ainda não ter técnico. A ordem 12 é da PRENSA-11, com a grade de proteção solta. Deu CS0246 em StatusDaOrdem: copiaram só um arquivo. git pull com erro de alteração local: há mudança sem commit da Aula 19; façam o commit antes.');

  s = novo('ATIVIDADE', OF);
  s.addText('O mesmo nome, em três lugares', { placeholder: 'title' });
  codigo(s, ['[HttpGet("{________}")]', 'public ActionResult<OrdemDeServico> Buscar(int ________)', '{', '    OrdemDeServico? achada = ordens.FirstOrDefault(', '        ordem => ordem.Numero == ________);'], 0.6, 1.4, 12.1, 3.1, 20, 'middle');
  destaqueFinal(s, 'Na AT03 era id. Aqui, como se chama?', 4.8, 1.15, 38);
  frase(s, 'Trocou num lugar e esqueceu do outro? Todo número dá 404.', 6.25, C.accent2, 27);
  s.addNotes('Projete quando a maioria estiver no passo 4. RESPOSTA (não projetar): numero, nos três. Quem copia da AT03 e esquece um lugar recebe CS0103 (o nome id não existe) ou, pior, compila e dá 404 com corpo em todo número. É o erro mais provável da tarde.');

  s = novo('ATIVIDADE', OF);
  s.addText('Travou? O que apareceu?', { placeholder: 'title' });
  tabela(s, [['O que aparece', 'Onde olhar'], ['404 sem corpo', 'o endereço, e as chaves da etiqueta'], ['404 em todo número', 'o mesmo nome nos três lugares?'], ['204 na 99', 'cadê o if do null?'], ['500', 'a janela preta diz o motivo'], ['CS0246 em StatusDaOrdem', 'copiaram os dois arquivos?'], ['400 em /api/ordens', 'falta a interrogação no filtro?']], 0.6, 1.35, 12.1, [5.7, 6.4], { tam: 24, rowH: 0.64 });
  destaqueFinal(s, 'Material Teórico, seção 12. Depois, a outra dupla.', 6.05, 0.9, 32);
  s.addNotes('Projete se muita gente travar ao mesmo tempo. Todas estas situações foram provocadas e testadas. O 500 desta aula tem dois motivos: First no lugar de FirstOrDefault, ou dois métodos com o mesmo [HttpGet]. A linha que interessa na janela preta é a que começa com "System."');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B: só as abertas', { placeholder: 'title' });
  tabela(s, [['', 'No campeonato', 'Na oficina'], ['O filtro', 'time', 'status'], ['O que aceita', 'qualquer texto', 'só três palavras'], ['O método', 'Listar(string? time)', 'Listar(____________ status)']], 0.6, 1.4, 12.1, [2.6, 4.4, 5.1], { tam: 25, rowH: 0.85, negritoCol0: true });
  destaqueFinal(s, 'Trocou o computador? git pull antes.', 5.1, 1.1, 38);
  frase(s, 'Depois, testem: Aberta, Concluida e Banana.', 6.4, C.accent2, 27);
  s.addNotes('16 min, no computador da Pessoa 2. RESPOSTAS (não projetar): StatusDaOrdem? status. Aberta: quatro ordens (11, 13, 14 e 15). Concluida: duas (8 e 9). Banana: 400. Usaram string? status? CS0019 na comparação: enum não se compara com texto. Repare que a 14 e a 15 são iguais: foi aberta por engano duas vezes, e sai na Aula 22.');

  s = novo('ATIVIDADE', OF);
  s.addText('Lista vazia ou 400?', { placeholder: 'title' });
  terminalPedido(s, 'GET', '/api/jogadores?time=Amarelo', 1.4);
  terminalPedido(s, 'GET', '/api/ordens?status=Banana', 2.35);
  linhas(s, 3.45, 1.0, 1.2, [['O time', 'a API sabe quais podem existir?', C.accent1], ['O status', 'a API sabe quais podem existir?', C.accent2]], { tam: 27, tamT: 27, wT: 2.4 });
  destaqueFinal(s, 'Por que um deu 200, e o outro, 400?', 6.0, 0.95, 38);
  s.addNotes('2 min, com a turma, no meio da Parte B. RESPOSTA (não projetar): time é um texto livre, e o Amarelo pode entrar no campeonato amanhã: "nenhum" é resposta certa. Status é um enum, só com três palavras: Banana nunca vai existir, e o framework responde 400 antes de chamar o método. É a pergunta 4 da Parte B.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C: dois computadores, dois arquivos', { placeholder: 'title' });
  tabela(s, [['Pessoa 1 — Os pedidos', 'Pessoa 2 — Os papéis'], ['ApiDaOficina.http', 'ROTAS.md e QUADRO.md'], ['todas, a 12, a 99', 'três rotas: “pronta”'], ['só as abertas, e o status Banana', 'três cartões: “Feito”'], ['commit e push', 'commit, git pull --no-edit, push']], 0.6, 1.4, 12.1, [6.05, 6.05], { tam: 25, rowH: 0.76 });
  destaqueFinal(s, 'Cada um no seu arquivo. 14 minutos.', 5.5, 1.15, 37);
  s.addNotes('14 min. É aqui que a divisão aparece: observe para o CR08. Cada pessoa mexe em arquivo diferente, e por isso o Git junta sozinho. O --no-edit evita que abra um editor pedindo mensagem. Alguém fez o pull com mudança sem commit? O Git avisa; commit primeiro.');

  s = novo('CONTEUDO', OF);
  s.addText('“rejected”: a outra pessoa enviou antes', { placeholder: 'title' });
  terminal(s, ['PS BE\\ApiDaOficina> git push', ' ! [rejected]        main -> main (fetch first)', '', 'PS BE\\ApiDaOficina> git pull --no-edit', 'PS BE\\ApiDaOficina> git push'], 0.6, 1.4, 12.1, 2.9, 22);
  destaqueFinal(s, 'Ninguém perdeu nada. Traga, e envie de novo.', 4.7, 1.15, 37);
  frase(s, 'Conflito? Só se os dois mexeram na mesma linha. Aula 19 de Lógica.', 6.2, C.accent2, 25);
  s.addNotes('2 min, quando aparecer a primeira vez: pare a turma e mostre. É o esperado para a segunda pessoa que envia. NUNCA use push --force: apaga o trabalho do outro. Testado num repositório nosso, com os mesmos arquivos: a mensagem é esta, em inglês.');

  // ===== E7
  const TD = 'A outra dupla testa';
  pres.addSection({ title: TD });
  aberturaAtividade(TD, { n: 5, titulo: 'A outra dupla testa', formato: 'AT05 · duas duplas · 25 min', icone: 'FaUserCheck',
    ensinado: ['Testar pelo combinado, não pelo código', 'Dar um retorno que ajuda', 'Corrigir com base no retorno'], ferramenta: ['Postman, no computador da outra dupla', 'Tabela de rotas', 'Caderno, AT05'],
    esperado: ['Oito pedidos com palpite', 'Um bilhete com pedido, veio e esperado', 'A lista B1 a B6 marcada'], conduzir: 'quem testa não abre o código. Quem é testado não explica nada.',
    notas: 'E7 · 25 min · slides 42 a 45. AT05: trocar 2, testar 12, corrigir 8, conferir 3. É a evidência formativa da aula: a lista B1 a B6 (Critérios, seção 3). Número ímpar de duplas: rodízio de três.' });

  s = novo('ATIVIDADE', TD);
  s.addText('Oito pedidos. Primeiro, o que o combinado diz', { placeholder: 'title' });
  tabela(s, [['', 'GET', '', 'GET'], ['1', '/api/ordens', '5', '/api/ordens?status=Aberta'], ['2', '/api/ordens/12', '6', '/api/ordens?status=Concluida'], ['3', '/api/ordens/99', '7', '/api/ordens?status=Banana'], ['4', '/api/ordens/abc', '8', '/api/ordem/12']], 0.6, 1.4, 12.1, [0.7, 4.4, 0.7, 6.3], { tam: 24, rowH: 0.8, negritoCol0: true });
  destaqueFinal(s, 'Escrevam os oito códigos. Só depois enviem.', 5.7, 1.1, 36);
  s.addNotes('12 min. A dona da API deixa ligada e se afasta. RESPOSTAS (não projetar): 1, 200 com oito; 2, 200; 3, 404 com corpo; 4, 400; 5, 200 com quatro; 6, 200 com duas; 7, 400; 8, 404 sem corpo. Nas duas concluídas, todas têm técnico e data: é a regra do supervisor, e hoje ela vem dos dados. A partir da Aula 22, quem garante é o código.');

  s = novo('ATIVIDADE', TD);
  s.addText('Um bilhete que ajuda', { placeholder: 'title' });
  tabela(s, [['Não ajuda', 'Ajuda'], ['“Está errado”', '“O pedido /api/ordens/99 deu 204, e devia dar 404”'], ['“A lista não vai”', '“?status=Aberta trouxe as oito, e deviam ser quatro”']], 0.6, 1.4, 12.1, [3.7, 8.4], { tam: 26, rowH: 1.05 });
  destaqueFinal(s, 'O pedido, o que veio, o que era esperado.', 5.1, 1.15, 38);
  frase(s, 'E uma coisa que funciona bem.', 6.45, C.accent2, 27);
  s.addNotes('2 min para escrever, 8 para corrigir. É a forma de um relato de erro (bug) no trabalho. Quem recebe não se defende: lê, testa e corrige. Dupla sem nada a corrigir: "o pedido mais estranho que conseguirem": /api/ordens/-1 (404), /api/ordens/12.5 (400), ?status= vazio (todas).');

  s = novo('ATIVIDADE', TD);
  s.addText('A lista da dupla', { placeholder: 'title' });
  tabela(s, [['', 'Na nossa API...'], ['B1', '/api/ordens volta 200 e as oito, em JSON'], ['B2', 'a 12 volta 200, e a 99, 404'], ['B3', '?status=Aberta só traz abertas; status que não existe dá 400'], ['B4', 'o .http tem pedidos certos e errados'], ['B5', 'ROTAS.md e QUADRO.md dizem o que a API faz hoje'], ['B6', 'commit das duas pessoas, e roda nos dois computadores']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 25, rowH: 0.62, negritoCol0: true });
  destaqueFinal(s, 'Falta um item? Vira cartão, com nome e prazo.', 6.0, 0.95, 34);
  s.addNotes('3 min, e a sua conferência durante a E7. Passe em cada dupla e peça: "me mostrem o 99". Faltou um item: fica em FAZENDO, com o novo plano da AT04. A lista é formativa e prepara o BE-SA4-CR01, que é verificado na Aula 25. Anote na ficha (Critérios, seção 3).');

  // ===== E8
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('O que o supervisor já consegue fazer', { placeholder: 'title' });
  tabela(s, [['A rota', 'Situação'], ['GET /api/equipamentos', 'pronta'], ['GET /api/ordens', 'pronta hoje'], ['GET /api/ordens?status=Aberta', 'pronta hoje'], ['GET /api/ordens/12', 'pronta hoje'], ['POST /api/ordens', 'Aula 21'], ['PUT, PATCH e DELETE /api/ordens/12', 'Aula 22']], 0.6, 1.35, 12.1, [8.6, 3.5], { tam: 25, rowH: 0.62, monoCol: 0, destaque: [2, 3, 4] });
  destaqueFinal(s, 'Metade da tabela de rotas já responde.', 6.0, 0.95, 37);
  s.addNotes('E8 · 15 min · slides 46 a 50. 2 min. São oito rotas no combinado, e quatro prontas. Peça palmas para a dupla do lado. Quem não terminou tem o plano escrito: diga que está tudo bem e que a Aula 21 começa pelo GET funcionando.');

  s = novo('CONTEUDO', FI);
  s.addText('Um “não achei” bem dito', { placeholder: 'title' });
  linhas(s, 1.4, 1.0, 1.18, [['Na loja', '“Não temos o 42. Temos o 41.” Melhor que o silêncio', C.accent3], ['Na oficina', '“A ordem 99 não existe. Confira o número.”', C.accent2], ['Na equipe', '“Travei no filtro. Preciso de ajuda até as 10.”', C.accent1]], { tam: 26, tamT: 25, wT: 2.7 });
  destaqueFinal(s, 'Quem diz o que falta, e cedo, ajuda todo mundo.', 5.2, 1.2, 35);
  s.addNotes('3 min. É a Educação para o Trabalho de hoje (PC p. 28): comunicação e responsabilidade com o resultado do outro. Ligue com o 204 da AT03: a API que responde "deu certo" quando não achou engana quem depende dela. Ouça duas situações da turma.');

  s = novo('CONTEUDO', FI);
  s.addText('Na Aula 21, a API recebe', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['POST /api/ordens', 'o operador abre uma ordem', 'FaPlusCircle', C.accent1], ['A conferência', 'faltou a máquina? 400', 'FaClipboardCheck', C.accent2], ['A lista cresce', 'e a API precisa se lembrar', 'FaMemory', C.accent3]], { tamT: 26, tam: 23 });
  destaqueFinal(s, 'Quem foi a Pessoa 1 hoje vira a Pessoa 2.', 4.85, 1.1, 35);
  frase(s, 'Tragam: o caderno e a conta do GitHub.', 6.25, C.accent2, 26);
  s.addNotes('2 min. Façam o pull nos dois computadores antes de sair. Curiosidade para deixar no ar: "se eu abrir uma ordem e pedir a lista, ela aparece?". Ainda não: a cada pedido, o controller nasce de novo, com a lista do começo. A Aula 21 resolve.');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['O último push', 'e o pull no outro computador', 'FaCloudUploadAlt', C.accent3], ['A sua conta', 'saia do GitHub neste computador', 'FaSignOutAlt', C.accent4]], 20);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Vinte filmes, nenhum de terror', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'Pediram o filme 50. Pediram os de terror. Que código volta em cada um?', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'Teste o certo e teste o errado.', 5.35, 1.3, 46);
  s.addNotes('8 min. O fechamento é individual, 5 min. RESPOSTAS (não projetar): 404; 200 com lista vazia. Recolha os fechamentos na porta. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'A API já sabe procurar', 'E sabe dizer, com clareza, quando não achou.', 'FaCheckCircle', 'Tchau. Aula 21: POST, abrir uma ordem com dados validados. Na próxima aula, a Pessoa 1 é quem hoje foi a Pessoa 2.');

  await b.salvar();
}

// Um pedido numa faixa escura: o método em destaque e o endereço.
function terminalPedido(s, metodo, endereco, y) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y, w: 12.1, h: 0.8, rectRadius: 0.08, fill: { color: '1B2430' }, line: { type: 'none' }, objectName: 'Pedido' });
  txt(s, [{ text: metodo + ' ', options: { color: '4EC9B0', bold: true } }, { text: endereco, options: { color: 'FFFFFF' } }], { x: 0.9, y, w: 11.5, h: 0.8, fontFace: 'Courier New', fontSize: 27, valign: 'middle' });
}
// Legenda ao lado de uma tela: número e texto.
function linhasLado(s, x, w, itens, y, h, passo, tam) {
  itens.forEach((it, i) => {
    const yy = y + i * passo;
    b.cartao(s, x, yy, w, h);
    b.selo(s, it[0], x + 0.15, yy + (h - 0.56) / 2, 0.56, C.accent2);
    txt(s, it[1], { x: x + 0.88, y: yy, w: w - 1.0, h, fontSize: tam, valign: 'middle' });
  });
}

montar().catch((e) => { console.error(e); process.exit(1); });
