// Gera a apresentação da Aula 21 de BE (BE-A021): 07_Programacao_Backend/Aula_021/Apresentacao.pptx
// Uso: node slides_be_a021.js
// Empresa, pessoas, times e ordens fictícios. As telas do Postman são reais (28/12/2026), sem conta.
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_021');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a021_slides', exec: path.join(__dirname, 'build', 'be_a021', 'execucoes.json'),
  titulo: 'BE — Aula 21: abrir uma ordem com dados validados', assunto: 'Programação Back-End — BE-A021',
  rodape: 'BE · Aula 21 — API da oficina · Empresa, pessoas, times e ordens são fictícios',
  tipos: ['List', 'Jogador', 'JogadoresController', 'OrdemDeServico', 'StatusDaOrdem', 'ActionResult', 'ControllerBase', 'ApiController', 'Route', 'HttpGet', 'HttpPost', 'NovoJogador', 'NovaOrdem', 'Required'],
});
const { pres, C, novo, txt, imagem, codigo, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas, aberturaAtividade, secao, AI } = b;
const D = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });
const CTL = fs.readFileSync(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', 'AT03_ApiDoCampeonato', 'Controllers', 'JogadoresController.cs'), 'utf8').replace(/\r/g, '').replace(/^\uFEFF/, '').split('\n');
const trechoCtl = (de, ate) => { const a = CTL.findIndex((x) => x.includes(de)), z = CTL.findIndex((x, i) => i >= a && x.trimEnd() === ate); if (a < 0 || z < 0) throw new Error(`Sem ${de}..${ate}`); return CTL.slice(a, z + 1); };   // o código projetado é o que foi testado
const semRecuo = (ls) => { const n = Math.min(...ls.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return ls.map((x) => x.slice(n)); };
const INSCREVER = semRecuo(trechoCtl('[HttpPost]', '        }'));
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
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 21', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Abrir uma ordem', { placeholder: 'title' });
  s.addText('A API aprende a receber, e a recusar', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA4 — API de ordens de serviço', { x: 0.8, y: 6.55, w: 10.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaPlusCircle', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 15 min · slides 1 a 5. Antes de começar: toda dupla tem as rotas GET no GitHub? Os kits do balcão estão impressos, um por grupo de quatro? O Postman abre sem conta? As pastas da Aula 21 estão nas máquinas?');

  s = novo('CONTEUDO', PR);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'A tela do personagem', 'Sozinho e em dupla, no papel'],
    ['2', 'O balcão de inscrições', 'Em grupos de quatro, com cartões'],
    ['3', 'A inscrição no campeonato', 'Junto comigo, no computador'],
    ['', 'Intervalo', ''],
    ['3', 'Recusar o que está errado', 'Junto comigo, no computador'],
    ['4', 'Abrir uma ordem', 'Em dupla, no projeto de vocês'],
    ['5', 'A outra dupla tenta enganar', 'Duas duplas']], 0.6, 1.35, 12.1, [0.8, 6.0, 5.3], { tam: 22, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('Um minuto. E1 15 + E2 20 + E3 30 + E4 35 + E5 25 + E6 60 + E7 25 + E8 15 = 225 min letivos. O intervalo de 15 min fica fora da soma. A frase do dia: "peça só o que a pessoa sabe; o resto é com a API".');

  s = novo('CONTEUDO', PR);
  s.addText('Uma pergunta que ficou', { placeholder: 'title' });
  linhas(s, 1.4, 0.98, 1.14, [['Azul', 'Pedi os jogos de xadrez, e não há nenhum. Que código volta?', C.accent1], ['Verde', 'O que o FirstOrDefault devolve quando ninguém tem aquele número?', C.accent3], ['Laranja', '?estilo=Corrida. Que nome tem a variável, no método?', C.accent2], ['Cinza', 'A busca do 3 funcionou. Que outro pedido eu faço?', C.accent5]], { tam: 25, tamT: 24, wT: 1.9 });
  destaqueFinal(s, 'Conte para a pessoa do lado. Um minuto.', 6.05, 0.85, 31);
  s.addNotes('4 min. São as quatro linhas do semáforo da Aula 20. Use SÓ a que teve mais vermelhos: diga a cor. RESPOSTAS (não projetar): 200, com lista vazia; null; estilo; um número que não existe. São as perguntas previstas nos Critérios da Aula 20, seção 7. Um terço ou mais das duplas sem a busca pronta? Use a rota alternativa do Guia, seção 2.');

  s = novo('CONTEUDO', PR);
  s.addText('Vinte filmes, nenhum de terror', { placeholder: 'title' });
  terminalPedido(s, 'GET', '/api/filmes/50', 1.45);
  terminalPedido(s, 'GET', '/api/filmes?genero=Terror', 2.45);
  tresAoLado(s, 3.65, 1.75, [['404 e 404', 'nenhum dos dois achou', 'FaEquals', C.accent4], ['404 e 200', 'só o primeiro é “não achei”', 'FaArrowUp', C.accent3], ['200 e 404', 'só o segundo é “não achei”', 'FaArrowDown', C.accent1]], 24);
  destaqueFinal(s, 'Qual é a dupla de códigos?', 5.75, 1.05, 38);
  s.addNotes('4 min. É a pergunta do fechamento da Aula 20. Mãos para cada opção; depois, uma pessoa por opção explica. RESPOSTA (não projetar): 404 e 200. O filme 50 é um só, e não existe. "Os de terror" é um filtro: a lista vem vazia. Devolva as folhas do fechamento agora, sem comentar nomes.');

  s = novo('CONTEUDO', PR);
  s.addText('O cartão de hoje', { placeholder: 'title' });
  terminalPedido(s, 'POST', '/api/ordens', 1.4);
  tresAoLado(s, 2.55, 2.15, [['Entra', 'o equipamento e o problema', 'FaSignInAlt', C.accent1], ['A API faz', 'confere, dá o número e guarda', 'FaCogs', C.accent2], ['Sai', '201 e a ordem. 400 se falta dado', 'FaSignOutAlt', C.accent3]], 24);
  destaqueFinal(s, 'Quem foi a Pessoa 1 na Aula 20 é a Pessoa 2 hoje.', 5.05, 1.05, 33);
  frase(s, 'Antes da oficina, treinamos com um jogo e com o campeonato.', 6.3, C.accent2, 26);
  s.addNotes('2 min. É a linha do ROTAS.md que vocês combinaram na Aula 19. Pergunte: "por que o operador não manda o número da ordem?". Não responda: é a AT01. Alguém faltou na Aula 20? A pessoa traz o projeto da dupla com git pull e faz a AT07 no lugar da Parte A (Guia, seção 2).');

  // ===== E2
  const AL = 'O personagem';
  pres.addSection({ title: AL });
  aberturaAtividade(AL, { n: 1, titulo: 'A tela do personagem', formato: 'AT01 · individual, depois em dupla · 20 min', icone: 'FaGamepad',
    ensinado: ['O que a pessoa escreve', 'O que o sistema decide', 'O que acontece quando falta um dado'], ferramenta: ['Lápis e papel', 'Caderno, AT01', 'Computador fechado'],
    esperado: ['Seis dados separados', 'Três formulários julgados', 'O formulário da oficina: dois campos'], conduzir: 'pergunte sempre “de onde veio este valor?”. Não fale em DTO ainda.',
    notas: 'E2 · 20 min · slides 6 a 10. AT01: sozinho 5, em dupla 8 (4 para os formulários, 4 para a oficina), a turma 7. É a entrada, o processamento e a saída da Aula 2 de Lógica com outra roupa.' });

  s = novo('ATIVIDADE', AL);
  s.addText('Quem preencheu cada dado?', { placeholder: 'title' });
  await imagem(s, AI('personagem.png'), 0.6, 1.25, 12.1, 4.45, 'A tela do jogo com o personagem Luna: nome, classe, número do personagem, nível, moedas e data de criação', { moldura: false });
  destaqueFinal(s, 'A pessoa ou o jogo? Sozinho, 5 minutos.', 5.9, 1.0, 37);
  s.addNotes('5 min, em silêncio. Quem já criou um personagem lembra o que o jogo perguntou. RESPOSTAS (não projetar): a pessoa escreve nome e classe; o jogo decide número, nível, moedas e data. Alguém pode dizer que em certos jogos a pessoa não escolhe a classe: aceite, se explicar.');

  s = novo('ATIVIDADE', AL);
  s.addText('Chegaram três formulários', { placeholder: 'title' });
  tabela(s, [['', 'Nome', 'Classe', 'E mais'], ['A', 'Bento', 'Guerreiro', ''], ['B', '(em branco)', 'Maga', ''], ['C', 'Zeca', 'Arqueiro', 'nível: 99']], 0.6, 1.4, 12.1, [1.0, 4.0, 4.0, 3.1], { tam: 28, rowH: 0.92, negritoCol0: true });
  destaqueFinal(s, 'O jogo cria? E o que ele responde?', 5.45, 1.2, 40);
  s.addNotes('4 min, em dupla. RESPOSTAS (não projetar): A cria, e diz o número. B não cria, e avisa: "escreva um nome". C cria, no nível 1: o 99 é ignorado, porque a tela não tem esse campo. No C vai haver briga boa: uns recusam, outros ignoram. As duas escolhas existem. A nossa API vai ignorar, e hoje eles veem isso acontecer.');

  s = novo('ATIVIDADE', AL);
  s.addText('Agora, a ordem de serviço', { placeholder: 'title' });
  tabela(s, [['O dado', 'O operador escreve', 'A API decide', 'Começa com'], ['número', '', '', ''], ['equipamento', '', '', ''], ['problema', '', '', ''], ['status', '', '', ''], ['técnico', '', '', ''], ['concluída em', '', '', '']], 0.6, 1.35, 12.1, [3.1, 3.4, 2.8, 2.8], { tam: 24, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'O operador está ao lado da prensa. O que ele sabe?', 5.85, 1.05, 34);
  s.addNotes('4 min, em dupla, e 3 min com a turma. RESPOSTAS (não projetar): o operador escreve equipamento e problema. A API decide número (o próximo), status (Aberta), técnico e data (nada, null). Pergunta do caderno: com o status no formulário, alguém abre a ordem já concluída, e o conserto some da fila.');

  s = novo('CONTEUDO', AL);
  s.addText('Peça só o que a pessoa sabe', { placeholder: 'title' });
  await imagem(s, AI('formulario_e_ficha.png'), 0.6, 1.1, 12.1, 5.7, 'NovoJogador, com nome, time e posição; a API dá o número e põe zero gols; Jogador, com os cinco dados', { moldura: false });
  s.addNotes('4 min. SÓ PROJETE DEPOIS das duplas. O formulário tem três dados, e a ficha, cinco. O nome do formulário no mercado é DTO, palavra da Aula 11: uma classe só com dados, feita para viajar. PERGUNTE: "se a pessoa mandar gols: 50, onde ele cabe?". Em lugar nenhum: não há campo. Turma em coro: peça só o que a pessoa sabe; o resto é com a API.');

  // ===== E3
  const BL = 'O balcão';
  pres.addSection({ title: BL });
  aberturaAtividade(BL, { n: 2, titulo: 'O balcão de inscrições', formato: 'AT02 · grupos de quatro · 30 min', icone: 'FaUserFriends',
    ensinado: ['Conferir antes de guardar', 'Responder 201, 400 ou 415', 'Por que a lista precisa ficar no balcão'], ferramenta: ['Kit do Balcão: 8 cartões', 'Folha de conferência', 'Caderno do balcão'],
    esperado: ['Rodada 1: dois jogadores com o 7', 'Rodada 2: oito respostas certas', 'Quatro linhas novas no caderno'], conduzir: 'a cada cartão, troca quem atende. É a regra que faz a atividade funcionar.',
    notas: 'E3 · 30 min · slides 11 a 16. AT02: explicação 5, rodada 1 em 6, rodada 2 em 11, a turma 8. Quatro papéis: cliente, quem atende, quem confere e quem anota; a cada cartão, todos giram. Trio também funciona. Os oito cartões foram enviados à API de verdade, na mesma ordem: as respostas são estas.' });

  s = novo('ATIVIDADE', BL);
  s.addText('Rodada 1: cada um com a sua folha', { placeholder: 'title' });
  passos(s, ['O 1º atendente recebe o cartão 1', 'Confere, escreve na folha dele e responde', 'Dobra a folha, guarda no bolso e sai', 'O 2º atendente faz igual com o cartão 2', 'Alguém pergunta: “quem está inscrito?”'], 0.6, 1.35, 12.1, 0.8, 0.92, 26);
  destaqueFinal(s, 'O 3º atendente responde o quê?', 6.1, 0.85, 36);
  s.addNotes('6 min. RESPOSTAS (não projetar): Nina recebe o 7, e Otto também. O terceiro atendente só conhece os seis do começo. Deixe o incômodo aparecer: "professor, está errado!". É para estar. PERGUNTE: "o que vocês mudariam no balcão?". A turma chega sozinha ao caderno único.');

  s = novo('CONTEUDO', BL);
  s.addText('O caderno fica no balcão', { placeholder: 'title' });
  await imagem(s, AI('dois_cadernos.png'), 0.6, 1.05, 12.1, 5.8, 'Sem static, cada atendente traz o próprio caderno, e dois jogadores recebem o 7. Com static, o caderno é um só, e os oito estão nele', { moldura: false });
  s.addNotes('2 min, depois da rodada 1. A API troca de atendente a cada pedido: ela cria um controller novo. A palavra static vai aparecer na AT03; por enquanto, basta "um só, para todos". Agora entregue o caderno do balcão e comece a rodada 2.');

  s = novo('ATIVIDADE', BL);
  s.addText('Rodada 2: oito cartões, um caderno só', { placeholder: 'title' });
  await imagem(s, await tela(D('kit_conferencia.png'), 'conferencia.png', 56, 60, 1476, 1300), 0.6, 1.3, 5.3, 4.65, 'A folha de conferência do kit, com cinco perguntas na ordem', { topo: true });
  tresCartoes(s, 6.2, 6.5, 1.3, 1.5, 1.34, [['Siga a conferência', 'na ordem, sem inventar regra', 'FaClipboardList', C.accent1], ['Deu “não”?', 'responda, e não escreva nada', 'FaBan', C.accent4], ['Passou em tudo?', 'escreva, aumente a senha e diga 201', 'FaCheck', C.accent3]], 22);
  destaqueFinal(s, 'A cada cartão, troca quem atende. 11 minutos.', 6.1, 0.82, 32);
  s.addNotes('11 min. RESPOSTAS (não projetar): 1, 201 número 7; 2, 201 número 8; 3, 400 "Escreva o time."; 4, 400 "Escreva o nome do jogador."; 5, 201 número 9, com 0 gols; 6, 415; 7, 400, não dá para ler; 8, 201 número 10. Grupo que recusa o 5 ou o 8: pergunte "em que linha da conferência ele parou?". Nenhuma: então passa.');

  s = novo('CONTEUDO', BL);
  s.addText('Certo ou errado?', { placeholder: 'title' });
  await imagem(s, AI('certo_ou_errado.png'), 0.6, 1.1, 12.1, 5.7, 'Os dados estão certos? Não: 400, volta a mensagem, nada mudou na lista. Sim: 201, volta o jogador criado, tem um a mais na lista', { moldura: false });
  s.addNotes('4 min. Confira o caderno: quantas linhas novas? RESPOSTA (não projetar): quatro (7, 8, 9 e 10). Quem escreveu e depois recusou descobre o erro aqui. Converse sobre o cartão 5 (Rita com 0 gols) e o 8 (duas Ninas: a API não vê repetição; é a idempotência da Aula 14). Turma em coro: certo, 201 e guardou; errado, 400 e nada mudou.');

  s = novo('CONTEUDO', BL);
  s.addText('Os códigos de hoje', { placeholder: 'title' });
  await imagem(s, AI('codigos_de_hoje.png'), 0.6, 1.15, 12.1, 4.45, '201, criei. 400, dado errado. 415, formato errado. 405, aqui não. Só o 201 guardou', { moldura: false });
  destaqueFinal(s, 'O cartão 6 dava para entender. Por que 415?', 5.85, 1.0, 35);
  s.addNotes('2 min. RESPOSTA (não projetar): porque o balcão só lê application/json; o cartão veio como text/plain. Uma pessoa entenderia; o programa não. No Postman, é o corpo que ficou em Text. O 405 vai aparecer quando a janela preta for a do programa antigo.');

  // ===== E4
  const JG = 'A inscrição';
  pres.addSection({ title: JG });
  aberturaAtividade(JG, { n: 3, titulo: 'A inscrição no campeonato', formato: 'AT03 · cada um no seu computador · 35 + 25 min', icone: 'FaLaptopCode',
    ensinado: ['O formulário e o método que cria', 'static: a lista que não esquece', 'A regra e a mensagem em cima do dado'], ferramenta: ['Visual Studio 2026', 'Postman, sem conta', 'O ApiDoCampeonato da Aula 20'],
    esperado: ['201 para a Nina, e ela na lista', '400 com a mensagem', 'Três pedidos no arquivo .http'], conduzir: 'deixe a lista esquecer a Nina. O erro ensina o static.',
    notas: 'E4 · 35 min · slides 17 a 24, e E5 · 25 min · slides 26 a 30. AT03: Parte A 20, Parte B 15, intervalo, Parte C 15, Parte D 10. Apoio: AT07, no lugar da Parte A e do começo da B. Quem não tem o projeto da Aula 20 usa a pasta AT03_ApiDoCampeonato.' });

  s = novo('ATIVIDADE', JG);
  s.addText('Parte A: o formulário', { placeholder: 'title' });
  codigo(s, ['public class NovoJogador', '{', '    public string Nome { get; set; } = "";', '    public string ______________________', '    public string ______________________', '}'], 0.6, 1.35, 7.4, 3.3, 19, 'middle');
  tresCartoes(s, 8.3, 4.4, 1.35, 1.15, 1.0, [['Três dados', 'só os da pessoa', 'FaUserEdit', C.accent1], ['Sem private', 'quem enche é o .NET', 'FaUnlock', C.accent2], ['Sem acento', 'Posicao, igual ao JSON', 'FaSpellCheck', C.accent3]], 20);
  destaqueFinal(s, 'Na Aula 3 era private set. Por que mudou?', 5.1, 1.15, 36);
  s.addNotes('6 min, com a criação do arquivo em Modelos. RESPOSTA (não projetar): na Aula 3, ninguém de fora podia mudar os gols. Aqui, o formulário chega vazio, e o .NET precisa encher com o que veio no corpo. Com private set, testamos: os três dados ficam em branco. O = "" é o começo: um texto vazio.');

  s = novo('ATIVIDADE', JG);
  s.addText('Parte A: o método que cria', { placeholder: 'title' });
  codigo(s, ['[Http________]', 'public ActionResult<Jogador> Inscrever(____________ novo)', '{', '    Jogador jogador = new Jogador(proximoId, novo.Nome, ______, ______, __);', '    jogadores.______(jogador);', '    proximoId++;', '', '    return Created($"/api/jogadores/{jogador.Id}", jogador);', '}'], 0.6, 1.3, 12.1, 4.2, 18, 'middle');
  destaqueFinal(s, 'É o balcão da AT02, em C#. Completem.', 5.8, 1.05, 37);
  s.addNotes('8 min. Antes, o campo private int proximoId = 7; em cima da lista. RESPOSTAS (não projetar): Post; NovoJogador; novo.Time; novo.Posicao; 0; Add. Ainda SEM static: o próximo passo depende disso. Alguém que já sabe pôs static? Peça que tire por cinco minutos. ERROS: CS7036 (faltou um dado); CS1503 (Add(novo) no lugar de Add(jogador)).');

  s = novo('CONTEUDO', JG);
  s.addText('O método, por partes', { placeholder: 'title' });
  await imagem(s, AI('inscrever_por_partes.png'), 0.6, 1.05, 12.1, 5.75, 'O método Inscrever com seis marcas: HttpPost, o formulário, o jogador que nasce, o Add, a senha e o Created', { moldura: false });
  s.addNotes('3 min. SÓ PROJETE DEPOIS que tentaram. Compare cada marca com o balcão: 2 é o cartão, 3 e 4 são a linha no caderno, 5 é a senha, 6 é a resposta. O endereço é o mesmo da lista; o que muda é o método do pedido.');

  s = novo('CONTEUDO', JG);
  s.addText('O pedido com corpo, no Postman', { placeholder: 'title' });
  await imagem(s, AI('postman_post.png'), 0.6, 1.25, 7.9, 4.0, 'O Postman com seis marcas: POST, endereço, Body, raw, JSON e Send', { topo: true, esquerda: true });
  linhasLado(s, 8.75, 3.95, [['1', 'POST'], ['2', 'o endereço, com a sua porta'], ['3', 'a aba Body'], ['4', 'raw'], ['5', 'JSON, no lugar de Text'], ['6', 'Send: envia']], 1.25, 0.74, 0.88, 22);
  frase(s, 'Que código voltou? Que número a Nina recebeu?', 5.6, C.accent2, 25);
  s.addNotes('AO VIVO, 3 min. O cliente leve do Postman, sem conta, como nas Aulas 14 e 20. O engano da vez é o passo 5: ele começa em Text, e a API responde 415. RESPOSTAS (não projetar): 201; 7. Mostre a aba Headers da resposta: Location: /api/jogadores/7. Voltou 405? A janela preta é a do programa antigo.');

  s = novo('CONTEUDO', JG);
  s.addText('201: criei', { placeholder: 'title' });
  await imagem(s, AI('resposta_201.png'), 0.6, 1.1, 12.1, 5.7, 'O código 201 Created; as etiquetas Location e Content-Type; o corpo com o jogador e o id 7', { moldura: false });
  s.addNotes('2 min. Retoma a Aula 15: a etiqueta Location. Para que o corpo volta, se a pessoa já sabe o nome? Porque ela não sabia o número. Compare com o pedido no balcão da lanchonete: você sai com a senha na mão.');

  s = novo('ATIVIDADE', JG);
  s.addText('Parte B: cadê a Nina?', { placeholder: 'title' });
  tabela(s, [['', 'O pedido', 'Meu palpite', 'O que veio'], ['a', 'GET /api/jogadores: quantos são?', '', ''], ['b', 'POST da Nina outra vez: que número?', '', ''], ['c', 'GET /api/jogadores/7: que código?', '', '']], 0.6, 1.4, 12.1, [0.8, 6.3, 2.5, 2.5], { tam: 25, rowH: 0.92, negritoCol0: true });
  destaqueFinal(s, 'Que rodada da AT02 é esta?', 5.45, 1.2, 42);
  s.addNotes('6 min. RESPOSTAS (não projetar): a, seis; b, 7 de novo; c, 404. É a rodada 1: cada pedido tem um controller novo, com a lista do começo. Não entregue a palavra ainda. Pergunte: "quem levou o caderno?". O próprio 201 enganou: a API disse que criou, e criou mesmo, numa lista que foi embora.');

  s = novo('ATIVIDADE', JG);
  s.addText('static: um só, para todos', { placeholder: 'title' });
  codigo(s, ['private static int proximoId = 7;', '', 'private static List<Jogador> jogadores = new List<Jogador>'], 0.6, 1.35, 12.1, 1.95, 21, 'middle');
  tresAoLado(s, 3.55, 1.6, [['Só na lista?', 'todos nascem com o 7', 'FaClone', C.accent4], ['Só no número?', 'ninguém fica guardado', 'FaGhost', C.accent2], ['Nos dois', '7, 8, 9... e na lista', 'FaCheckDouble', C.accent3]], 23);
  destaqueFinal(s, 'Agora desligue a API e ligue de novo. E a Nina?', 5.5, 1.2, 35);
  s.addNotes('9 min. A palavra entra DEPOIS de private, nos dois campos. RESPOSTAS da tabela 9 (não projetar): Nina 7, Otto 8, oito jogadores. Desligou e ligou: seis de novo. O static guarda na memória do programa; fechou a janela, acabou. Guardar de verdade é trabalho de um banco de dados. Diga que é uma solução provisória: a Aula 23 começa a arrumar isso.');

  s = novo('ESCURO', JG);
  secao(s, 'Intervalo', 'Pense: que coisa errada alguém poderia mandar?', 'FaCoffee', 'Intervalo de 15 min, não letivo. Decida quem fará a AT07: quem não chegou ao 201. Confira se a pasta AT05_Testes está nas máquinas. O Material Teórico pode ser distribuído agora.');

  // ===== E5
  const FT = 'A regra';
  pres.addSection({ title: FT });
  s = novo('ATIVIDADE', FT);
  s.addText('Mande um corpo sem o nome', { placeholder: 'title' });
  b.bloco(s, ['{', '    "time": "Roxo",', '    "posicao": "Ala"', '}'], 0.6, 1.35, 5.6, 2.6, 24, 'middle');
  linhasLado(s, 6.6, 6.1, [['?', 'Que código volta?'], ['?', 'O que fica guardado no nome?']], 1.5, 1.05, 1.25, 27);
  destaqueFinal(s, 'Vote: a API aceita ou recusa?', 4.45, 1.3, 42);
  frase(s, 'Antes de mudar o código. Só depois envie.', 6.1, C.accent2, 27);
  s.addNotes('E5 · 25 min · slides 26 a 30. 3 min. RESPOSTA (não projetar): 201, e o nome fica vazio: "". Existe agora uma pessoa sem nome no campeonato. Compare com o balcão: a folha de conferência da AT02 ainda não está no programa. Alguém recebeu 400 em inglês? Faltou o = "" no formulário.');

  s = novo('CONTEUDO', FT);
  s.addText('A regra em cima do dado', { placeholder: 'title' });
  await imagem(s, AI('regra_por_partes.png'), 0.6, 1.05, 12.1, 5.75, 'Required, obrigatório; ErrorMessage, o aviso; get e set, pode ler e encher; e a resposta 400 com a mensagem', { moldura: false });
  s.addNotes('4 min. É a folha de conferência do balcão, escrita em cima de cada dado. Sublinhou de vermelho? Falta o using System.ComponentModel.DataAnnotations; no alto (a lâmpada do Visual Studio oferece). Quem lê a regra é o [ApiController], a etiqueta da Aula 19: ele confere antes de chamar o método.');

  s = novo('ATIVIDADE', FT);
  s.addText('O palpite vem primeiro', { placeholder: 'title' });
  tabela(s, [['O corpo', 'Meu palpite', 'Código', 'Que avisos?'], ['sem o nome', '', '', ''], ['"nome": "   " (só espaços)', '', '', ''], ['{ } vazio', '', '', ''], ['a Nina, completa', '', '', ''], ['a Nina, sem uma vírgula', '', '', '']], 0.6, 1.4, 12.1, [5.0, 2.5, 1.7, 2.9], { tam: 24, rowH: 0.7 });
  destaqueFinal(s, 'Cinco pedidos. Quantos entram na lista?', 5.9, 1.0, 37);
  s.addNotes('8 min. RESPOSTAS (não projetar): 400, "Escreva o nome do jogador."; 400, o mesmo; 400, com os três avisos; 201; 400, em inglês, "is invalid after a value". Entra um só. O aviso útil está em errors. No JSON quebrado, o framework diz a linha contando do zero: LineNumber 2 é a terceira. PERGUNTE: "quem escreveu o if?". Ninguém: foi a etiqueta.');

  s = novo('ATIVIDADE', FT);
  s.addText('Parte D: guarde os pedidos', { placeholder: 'title' });
  b.bloco(s, ['### Inscrever a Nina: 201 e a jogadora', 'POST {{ApiDoCampeonato_HostAddress}}/api/jogadores', 'Content-Type: application/json', '', '{', '    "nome": "Nina",', '    "time": "Roxo",', '    "posicao": "Ala"', '}'], 0.6, 1.3, 7.7, 4.3, 16, 'middle');
  tresCartoes(s, 8.6, 4.1, 1.3, 1.5, 1.3, [['Content-Type', 'embaixo do endereço', 'FaTag', C.accent2], ['Linha em branco', 'antes do corpo', 'FaArrowsAltV', C.accent4], ['Mais dois', 'sem o nome, e a lista', 'FaPlus', C.accent3]], 20);
  destaqueFinal(s, 'Um pedido certo, e um errado de propósito.', 5.9, 1.0, 35);
  s.addNotes('10 min. Sem a linha em branco, o arquivo entende o corpo como outra etiqueta. RESPOSTA do item 17 (não projetar): sete, se a API foi ligada agora; o sem nome não entra. O botão "Enviar solicitação" não foi testado por nós: se não aparecer, copie o corpo para o Postman.');

  s = novo('CONTEUDO', FT);
  s.addText('A API agora confere antes de guardar', { placeholder: 'title' });
  linhas(s, 1.4, 1.15, 1.35, [['O formulário', 'só o que a pessoa sabe', C.accent1], ['O método', 'dá o número, guarda e responde 201', C.accent3], ['A regra', 'falta um dado? 400, e nada muda', C.accent2]], { tam: 27, tamT: 27, wT: 2.7 });
  destaqueFinal(s, 'Nina na lista, e 400 sem o nome? Agora, a oficina.', 5.7, 1.1, 34);
  s.addNotes('Fecha a AT03. Confira com a mão levantada: "quem tem a Nina na lista e recebe 400 sem o nome?". Menos de dois terços? Não abra a AT04 ainda: refaça a Parte C com a turma (Guia, seção 4). Fechem as janelas pretas do campeonato.');

  // ===== E6
  const OF = 'Abrir uma ordem';
  pres.addSection({ title: OF });
  aberturaAtividade(OF, { n: 4, titulo: 'Abrir uma ordem', formato: 'AT04 · em dupla · 60 min', icone: 'FaIndustry',
    ensinado: ['Cumprir a tabela de rotas', 'Escrever para quem usa a API', 'Revezar no Git'], ferramenta: ['O projeto da dupla e o GitHub', 'O código da AT03', 'ROTAS.md, QUADRO.md e Postman'],
    esperado: ['A ordem 16, Aberta, na lista', '400 com um aviso claro', 'Quatro pedidos no .http'], conduzir: 'a resposta está na tabela de rotas ou no código da AT03. Aponte qual dos dois.',
    notas: 'E6 · 60 min · slides 31 a 37. AT04: combinar 5, Parte A 22, Parte B 14, Parte C 13, Parte D 6. Avise os tempos em voz alta. Dupla que terminar antes: AT06, cadastrar uma máquina. Observe o CR08: quem começa, quem avisa que atrasou.' });

  s = novo('CONTEUDO', OF);
  s.addText('O revezamento de hoje', { placeholder: 'title' });
  await imagem(s, AI('revezamento.png'), 0.6, 1.1, 12.1, 5.7, 'Parte A: a Pessoa 1 digita o formulário e o POST. Parte B: a Pessoa 2 digita as regras. Parte C: os dois, cada um num arquivo', { moldura: false });
  s.addNotes('5 min, com a combinação e o quadro. Quem foi a Pessoa 1 na Aula 20 é a Pessoa 2. Trio: a terceira pessoa faz a Parte C dos papéis. O cartão POST /api/ordens passa para FAZENDO.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A: a API recebe', { placeholder: 'title' });
  passos(s, ['git pull, na pasta do projeto', 'Leiam a linha do POST no ROTAS.md', 'NovaOrdem.cs, só com o que entra', 'static no número e na lista. A última é a 15', 'O método Abrir. Testem. Commit e push'], 0.6, 1.35, 12.1, 0.8, 0.92, 26);
  destaqueFinal(s, 'Quem dita está com a tabela na mão.', 6.1, 0.85, 35);
  s.addNotes('22 min, no computador da Pessoa 1. RESPOSTAS (não projetar): entram o equipamento e o problema; a API confere, dá o número e guarda como Aberta; saem 201 e a ordem, ou 400. O número da vez começa em 16. Depois do POST, a lista tem nove ordens.');

  s = novo('ATIVIDADE', OF);
  s.addText('Seis dados, nesta ordem', { placeholder: 'title' });
  tabela(s, [['1 número', '2 equipamento', '3 problema', '4 status', '5 técnico', '6 concluída em'], ['proximoNumero', '', '', 'StatusDaOrdem.____', '', '']], 0.6, 1.45, 12.1, [2.2, 2.1, 1.7, 2.8, 1.5, 1.8], { tam: 19, rowH: 0.95 });
  destaqueFinal(s, 'Olhem a tabela da AT01. Quem decide cada um?', 3.75, 1.2, 36);
  frase(s, 'Ninguém consertou ainda. O que vai no técnico e na data?', 5.35, C.accent2, 27);
  s.addNotes('Projete quando a maioria estiver no passo 5. RESPOSTA (não projetar): nova.Equipamento, nova.Problema, StatusDaOrdem.Aberta, null, null. null é da Aula 20: "nada". ERROS: CS7036 (faltou um dado), CS1503 ("Aberta" entre aspas é texto, e o status é um enum). Puseram o status no formulário? Pergunte o que o operador apressado faria com ele.');

  s = novo('ATIVIDADE', OF);
  s.addText('Travou? O que apareceu?', { placeholder: 'title' });
  tabela(s, [['O que aparece', 'Onde olhar'], ['405', 'a janela preta é a do programa antigo?'], ['415', 'o corpo está em Text? Troque para JSON'], ['201, e a lista não mudou', 'static na lista? E o Add?'], ['201, sempre com o 16', 'static no número? E o ++?'], ['400, e os dados vieram certos', 'private set no formulário? Nome igual?'], ['CS0246 em Required', 'falta o using no alto']], 0.6, 1.35, 12.1, [5.4, 6.7], { tam: 24, rowH: 0.64 });
  destaqueFinal(s, 'Material Teórico, seção 12. Depois, a outra dupla.', 6.05, 0.9, 32);
  s.addNotes('Projete se muita gente travar ao mesmo tempo. Todas estas situações foram provocadas e testadas. A mais traiçoeira é o private set: compila sem aviso, e todo POST dá 400 com todas as mensagens.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B: escreva para o operador', { placeholder: 'title' });
  tabela(s, [['A mensagem', 'Ajuda quem está ao lado da prensa?'], ['“Campo inválido.”', ''], ['“The Problema field is required.”', ''], ['“Escreva o problema.”', '']], 0.6, 1.35, 12.1, [6.0, 6.1], { tam: 26, rowH: 0.84 });
  destaqueFinal(s, 'Trocou o computador? git pull antes.', 4.95, 1.05, 38);
  frase(s, 'Diga o que fazer, em português, sem palavra de programador.', 6.2, C.accent2, 26);
  s.addNotes('14 min, no computador da Pessoa 2. A segunda mensagem é a que o framework escreve sozinho, quando a regra não tem ErrorMessage: testado. RESPOSTAS dos testes (não projetar): sem o problema, 400 com um aviso; equipamento vazio, 400; { }, 400 com os dois avisos. Nenhuma ordem incompleta entra.');

  s = novo('ATIVIDADE', OF);
  s.addText('Partes C e D: pedidos, papéis e conferência', { placeholder: 'title' });
  tabela(s, [['Pessoa 1 — Os pedidos', 'Pessoa 2 — Os papéis'], ['ApiDaOficina.http', 'ROTAS.md e QUADRO.md'], ['uma certa, e a ordem 16', 'a rota fica “pronta”'], ['sem o problema, e equipamento vazio', 'o cartão vai para “Feito”'], ['commit e push', 'commit, git pull --no-edit, push']], 0.6, 1.4, 12.1, [6.05, 6.05], { tam: 25, rowH: 0.76 });
  destaqueFinal(s, 'A 16 deu 404? A API foi ligada agora: crie antes.', 5.5, 1.15, 34);
  s.addNotes('13 min, e mais 6 da Parte D. É aqui que a divisão aparece: observe para o CR08. A segunda pessoa que envia recebe rejected: git pull --no-edit e git push de novo, como na Aula 20. Na Parte D, a Pessoa 1 envia os quatro pedidos na ordem do arquivo. A lista recomeça em oito a cada vez que a API liga.');

  // ===== E7
  const TD = 'Tentar enganar';
  pres.addSection({ title: TD });
  aberturaAtividade(TD, { n: 5, titulo: 'A outra dupla tenta enganar a API', formato: 'AT05 · duas duplas · 25 min', icone: 'FaUserSecret',
    ensinado: ['Testar o errado de propósito', 'Conferir a lista, e não só o código', 'Achar o que ainda passa'], ferramenta: ['TesteDaOutraDupla.http', 'Postman', 'Caderno, AT05'],
    esperado: ['Oito pedidos com palpite', 'O furo da PRENSA-99 encontrado', 'A lista C1 a C6 marcada'], conduzir: 'comece com a API recém-ligada: oito ordens na lista.',
    notas: 'E7 · 25 min · slides 38 a 41. AT05: trocar 2, testar 12, corrigir 8, conferir 3. É a evidência formativa da aula: a lista C1 a C6 (Critérios, seção 3). Número ímpar de duplas: rodízio de três. Só vale tentar enganar com os pedidos: ninguém mexe no código do outro.' });

  s = novo('ATIVIDADE', TD);
  s.addText('Quem consegue fazer o gol?', { placeholder: 'title' });
  tabela(s, [['', 'O pedido', '', 'O pedido'], ['1', 'POST: uma ordem certa', '5', 'POST: número 1 e já Concluida'], ['2', 'GET: a ordem que nasceu', '6', 'POST: falta uma vírgula'], ['3', 'POST: sem o problema', '7', 'POST: máquina que não existe'], ['4', 'POST: problema só com espaços', '8', 'GET: a lista inteira']], 0.6, 1.4, 12.1, [0.7, 5.3, 0.7, 5.4], { tam: 23, rowH: 0.8, negritoCol0: true });
  destaqueFinal(s, 'Escrevam os oito códigos. Só depois enviem.', 5.7, 1.1, 36);
  s.addNotes('12 min. A dona da API desliga, liga e se afasta. RESPOSTAS (não projetar): 1, 201, número 16; 2, 200; 3, 400; 4, 400; 5, 201, número 17 e Aberta: o esperto foi ignorado; 6, 400; 7, 201, número 18: passou!; 8, 200, com onze ordens. "Quantas deveriam ser?" rende: pela tabela de hoje, onze; pelo bom senso, dez.');

  s = novo('CONTEUDO', TD);
  s.addText('O pedido 7 fez o gol', { placeholder: 'title' });
  linhas(s, 1.4, 1.2, 1.4, [['A regra viu', 'o dado veio?', C.accent3], ['A regra não viu', 'o dado faz sentido?', C.accent4]], { tam: 30, tamT: 28, wT: 3.4 });
  destaqueFinal(s, 'Não é para corrigir hoje. É para virar cartão.', 4.45, 1.2, 36);
  frase(s, 'As regras da oficina ganham um lugar só delas na Aula 23.', 6.05, C.accent2, 27);
  s.addNotes('2 min, depois dos testes. [Required] confere se veio, e só. "A oficina tem essa máquina?" é uma regra do negócio, e precisa olhar a lista de equipamentos. Dupla adiantada quer resolver agora? Diga que anote a ideia no cartão: na Aula 23, o lugar certo existe. Encontrar o furo é resultado bom, não é falha da dupla.');

  s = novo('ATIVIDADE', TD);
  s.addText('A lista da dupla', { placeholder: 'title' });
  tabela(s, [['', 'Na nossa API...'], ['C1', 'POST com os dois dados volta 201, a ordem e o Location'], ['C2', 'a ordem nova está na lista, com número novo e Aberta'], ['C3', 'falta um dado: 400, um aviso claro, e nada guardado'], ['C4', 'o operador não escolhe o número nem o status'], ['C5', 'o .http, o ROTAS.md e o QUADRO.md estão em dia'], ['C6', 'commit das duas pessoas, e roda nos dois computadores']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 25, rowH: 0.62, negritoCol0: true });
  destaqueFinal(s, 'Falta um item? Vira cartão, com nome e prazo.', 6.0, 0.95, 34);
  s.addNotes('8 min para corrigir e 3 para conferir. Passe em cada dupla e peça: "me mostrem o sem problema, e depois a lista". Faltou um item: fica em FAZENDO, com o novo plano da AT04. A lista é formativa e prepara o BE-SA4-CR01, que é verificado na Aula 25. Anote na ficha (Critérios, seção 3).');

  // ===== E8
  const FI = 'Fechamento';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('O que a oficina já consegue fazer', { placeholder: 'title' });
  tabela(s, [['A rota', 'Situação'], ['GET /api/equipamentos', 'pronta'], ['GET /api/ordens', 'pronta'], ['GET /api/ordens?status=Aberta', 'pronta'], ['GET /api/ordens/12', 'pronta'], ['POST /api/ordens', 'pronta hoje'], ['PUT, PATCH e DELETE /api/ordens/12', 'Aula 22']], 0.6, 1.35, 12.1, [8.6, 3.5], { tam: 25, rowH: 0.62, monoCol: 0, destaque: [5] });
  destaqueFinal(s, 'O operador abre a ordem sozinho.', 6.0, 0.95, 38);
  s.addNotes('E8 · 15 min · slides 42 a 46. 2 min. São oito rotas no combinado, e cinco prontas. O papel e o telefonema do começo da SA4 deixaram de ser necessários para abrir uma ordem. Quem não terminou tem o plano escrito: a Aula 22 começa pela busca funcionando.');

  s = novo('CONTEUDO', FI);
  s.addText('Um “não” que ajuda', { placeholder: 'title' });
  linhas(s, 1.4, 1.0, 1.18, [['Na loja', '“Faltou o CEP.” Melhor que “cadastro recusado”', C.accent3], ['Na oficina', '“Escreva o problema.” O operador resolve na hora', C.accent2], ['Na equipe', '“Faltou o prazo no seu cartão. Quer pôr agora?”', C.accent1]], { tam: 26, tamT: 25, wT: 2.7 });
  destaqueFinal(s, 'Quem recusa explica o que falta.', 5.2, 1.2, 40);
  s.addNotes('3 min. É a Educação para o Trabalho de hoje (PC p. 28): comunicação clara com quem depende do seu trabalho. Peça que cada dupla leia em voz alta a mensagem que escreveu, e a turma diz se o operador entenderia. Ouça três.');

  s = novo('CONTEUDO', FI);
  s.addText('Na Aula 22, a ordem anda', { placeholder: 'title' });
  emLinha(s, 1.45, 3.0, [['PATCH', 'o técnico conclui a ordem', 'FaWrench', C.accent1], ['PUT', 'corrigir a ordem inteira', 'FaPen', C.accent2], ['DELETE', 'a 15 foi aberta por engano', 'FaTrashAlt', C.accent4]], { tamT: 30, tam: 23 });
  destaqueFinal(s, 'Quem foi a Pessoa 1 hoje vira a Pessoa 2.', 4.85, 1.1, 35);
  frase(s, 'Tragam: o caderno e a conta do GitHub.', 6.25, C.accent2, 26);
  s.addNotes('2 min. Façam o pull nos dois computadores antes de sair. Curiosidade para deixar no ar: "se eu apagar a ordem 15, a próxima será a 16 ou a 17?". Não responda. O número da vez não volta: é por isso que a senha é um contador, e não o tamanho da lista.');

  s = novo('ATIVIDADE', FI);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['O semáforo', 'quatro linhas, entregue na porta', 'FaTrafficLight', C.accent1], ['O último push', 'e o pull no outro computador', 'FaCloudUploadAlt', C.accent3], ['A sua conta', 'saia do GitHub neste computador', 'FaSignOutAlt', C.accent4]], 20);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Um filme novo, sem o título', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'Que código volta? Quantos filmes entraram na lista? E quem dá o número do filme?', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'Sozinho, em cinco minutos.', 5.35, 1.3, 44);
  s.addNotes('8 min. O fechamento é individual, 5 min. RESPOSTAS (não projetar): 400; nenhum; a API. Quem tem dúvida pensa no balcão: deu 400, alguém escreveu no caderno? Recolha os fechamentos na porta. Depois da aula: Guia do Docente, seção 6.');

  s = novo('ESCURO', FI);
  secao(s, 'A API já sabe receber', 'Certo: 201 e guardou. Errado: 400 e nada mudou.', 'FaCheckCircle', 'Tchau. Leiam a frase juntos, em voz alta. Aula 22: PUT, PATCH e DELETE, o ciclo completo da ordem. Na próxima aula, a Pessoa 1 é quem hoje foi a Pessoa 2.');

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
