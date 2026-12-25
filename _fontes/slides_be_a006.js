// Gera a apresentação da Aula 6 de BE (BE-A006): 07_Programacao_Backend/Aula_006/Apresentacao.pptx
// Uso: node slides_be_a006.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). As telas do Visual Studio e do draw.io são reais (25/12/2026) e as do console e do Git são das execuções (codigo_be_a006.py).
// As respostas das atividades e as telas da prova ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_006');
const EXECUCOES = path.join(__dirname, 'build', 'be_a006', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a006_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 6: entrega da SA1', assunto: 'Programação Back-End — BE-A006',
  rodape: 'BE · Aula 6 — Entrega da SA1: cadastro da oficina · Empresa, pessoas e dados são fictícios',
  tipos: ['Controle', 'Jogador', 'Maquina', 'StatusDaMaquina', 'OrdemDeServico', 'StatusDaOrdem', 'Musica', 'Artista', 'StatusDaMusica', 'ArgumentException'],
});
const { pres, C, novo, txt, chip, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI, FOLHA, TELA } = b;
const GIT = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8')).roteiro;
const commit = (parte) => GIT.find((g) => g.comando.startsWith('git commit') && g.comando.includes(parte));
const lado = (s, t, y, h = 0.45, cor) => txt(s, t, { x: 0.6, y, w: 12.1, h, fontSize: 21, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 5)
  const AB = 'O dia da entrega';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 6', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O dia da entrega', { placeholder: 'title' });
  s.addText('O cadastro da oficina está pronto? Hoje você confere, explica e entrega.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Da planilha ao objeto: o cadastro da oficina', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaFlagCheckered', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 15 min · slides 1 a 5. Boas-vindas. Hoje fecha a SA1. Diga logo que a prova não pede classe nova: isso baixa a ansiedade. Comece pela frase do semáforo da Aula 5 com mais vermelhos.');

  s = novo('CONTEUDO', AB);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'Que nível é este código?', 'Quatro cartas, em equipe'],
    ['2', 'O último ajuste', 'Visual Studio e Terminal'],
    ['3', 'A minha conferência', 'A tabela de testes e o diagrama'],
    ['4', 'O VAR: um colega confere', 'O computador do colega'],
    ['', 'Intervalo', ''],
    ['5', 'Prova prática da SA1', 'O seu projeto e um cartão'],
    ['', 'Correção e autoavaliação', '']], 0.6, 1.4, 12.1, [0.8, 6.0, 5.3], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [5] });
  s.addNotes('5 min com a retomada do semáforo. Mostre no Visual Studio a linha de código que responde à frase com mais vermelhos. Por exemplo, para a seta: public Maquina Maquina, na OrdemDeServico. "Quem guarda quem?" E1 15 + E2 30 + E3 55 + E4 85 + E5 40 = 225 min letivos. O intervalo de 15 min fica fora da soma.');

  s = novo('CONTEUDO', AB);
  s.addText('A oficina, um passo por aula', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas.png'), 0.6, 1.25, 12.1, 4.75, 'Seis degraus: a ficha, sabe fazer, se protege, lista e ordem, o desenho e, em laranja, a entrega', { moldura: false });
  destaqueFinal(s, 'O que o programa não fazia antes de cada aula?', 6.1, 0.8, 27);
  s.addNotes('2 min. Aponte cada degrau e deixe a turma responder. Aula 1: uma máquina levava o limite da outra. Aula 2: a conta ficava longe da ficha. Aula 3: aceitava -300 graus. Aula 4: aceitava qualquer texto no status e não tinha ordem de serviço. Aula 5: era preciso abrir cinco arquivos para entender.');

  s = novo('CONTEUDO', AB);
  s.addText('Entregar é responder a três perguntas', { placeholder: 'title' });
  emLinha(s, 1.45, 3.3, [['Ele acerta?', 'Você mostra com testes', 'FaCheckDouble', C.accent3], ['Outra pessoa entende?', 'Você mostra com o código limpo e o diagrama', 'FaUsers', C.accent1], ['Você sabe por quê?', 'Você explica', 'FaComments', C.accent2]], { tam: 21, tamT: 24 });
  destaqueFinal(s, '“Funcionou uma vez” não responde a nenhuma das três.', 5.2, 1.1, 29);
  s.addNotes('1 min. São as perguntas da aula inteira: os testes respondem à primeira; a rubrica e o diagrama, à segunda; a Parte C da prova, à terceira.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a mesa', { placeholder: 'title' });
  tresAoLado(s, 1.4, 1.75, [['No computador', 'o projeto da oficina, aberto e executando', 'FaLaptopCode', C.accent1], ['Na mesa', 'as duas tabelas de testes, com os 14 casos', 'FaClipboardList', C.accent2], ['Na pasta Diagramas', 'o arquivo do draw.io e a imagem', 'FaProjectDiagram', C.accent3]], 18.5);
  passos(s, ['Crie a pasta BE\\Aula06 e copie os arquivos de hoje', 'Execute a oficina: a tela é a da última aula?', 'Ainda não enviou o projeto? git push agora'], 0.6, 3.5, 12.1, 0.72, 0.86, 22);
  destaqueFinal(s, 'Falta uma classe ou o diagrama? Avise já: há tempo para terminar.', 6.15, 0.75, 24);
  s.addNotes('7 min. Passe pelas mesas e anote quem está sem a OrdemDeServico ou sem o diagrama: essas pessoas usam os 25 minutos da Atividade 3 para terminar. Quem perdeu o projeto recebe o ponto de partida (Material_do_Docente/PontoDePartida_Aula5) ou faz o git clone do repositório dele.');

  // ===== E2 (6 a 15)
  const RU = 'Que nível é este código?';
  pres.addSection({ title: RU });
  aberturaAtividade(RU, { n: 1, titulo: 'Que nível é este código?', formato: 'AT01 · equipes de quatro, com cartas · 15 min', icone: 'FaGamepad',
    ensinado: ['As três regras do código limpo', 'Os quatro níveis da rubrica', 'Provar com uma linha do código'], ferramenta: ['Um jogo de quatro cartas por equipe', 'Caderno, AT01', 'Sem computador'],
    esperado: ['O nível de cada carta', 'A linha que prova', 'Ouvir quem leu outra carta'], conduzir: 'pergunte sempre “em que linha está isso?”. Não diga o nível antes da conferência.',
    notas: 'E2 · 30 min · slides 6 a 15. AT01: rubrica 4 min, jogo 8, conferência 3. Gameficação com regras e pontos (MSEP p. 123). O placar é só do jogo: não vira nota. Entregue o Material Teórico DEPOIS da conferência: a seção 3 explica o caso de uma das cartas.' });

  s = novo('CONTEUDO', RU);
  s.addText('Três regras para ler uma classe', { placeholder: 'title' });
  linhas(s, 1.45, 1.1, 1.28, [['O nome explica', 'A classe, o dado, o método e o número', C.accent1], ['O método é curto', 'Faz uma coisa só, sem bloco repetido', C.accent3], ['Um assunto por classe', 'Cada dado mora na classe a que pertence', C.accent2]], { tam: 23, tamT: 24, wT: 4.2 });
  destaqueFinal(s, 'As duas primeiras você já conhece de Lógica. A terceira chegou com as classes.', 5.55, 1.1, 25);
  s.addNotes('2 min. São as palavras do critério BE-SA1-CR04: "nomes que explicam, métodos curtos e uma responsabilidade por classe". Responsabilidade é o assunto da classe. O número ganha nome com const.');

  s = novo('CONTEUDO', RU);
  s.addText('Quatro níveis', { placeholder: 'title' });
  tabela(s, [['Nível', 'O que se vê no código'], ['4', 'As três regras valem no programa inteiro, e a pessoa explica por que uma parte ficou assim'], ['3', 'As três regras valem, com um ou dois deslizes pequenos'], ['2', 'Uma das três regras falta no programa, ou os deslizes são muitos'], ['1', 'Faltam duas ou três regras. Só quem escreveu entende']], 0.6, 1.45, 12.1, [1.2, 10.9], { tam: 23, rowH: 0.82, negritoCol0: true });
  destaqueFinal(s, 'O nível é do código, e não da pessoa. Ele muda no próximo commit.', 6.0, 0.85, 26);
  s.addNotes('2 min. Leia do 1 para o 4. "Qual é a diferença entre o 3 e o 4?" É a explicação. Os nomes dos níveis são os mesmos de Lógica: Não desenvolvida, Em desenvolvimento, Desenvolvida, Plenamente desenvolvida.');

  s = novo('ATIVIDADE', RU);
  s.addText('Como se joga', { placeholder: 'title' });
  consoleTela(s, TELA('AT01_Carta_B'), 0.6, 1.4, 6.1, 0.95, 22);
  txt(s, 'É a tela das quatro cartas. O controle gasta bateria a cada partida.', { x: 7.0, y: 1.4, w: 5.7, h: 0.95, fontSize: 20, valign: 'middle' });
  passos(s, ['Cada pessoa fica com uma carta: A, B, C ou D', '3 minutos em silêncio: nome vago, número solto, bloco repetido, dado na classe errada', '2 minutos: cada um mostra o que achou', '3 minutos: a equipe decide os quatro níveis'], 0.6, 2.6, 12.1, 0.72, 0.85, 21);
  destaqueFinal(s, 'Cada nível aparece uma vez só. 2 pontos pelo nível, 1 pela linha que prova.', 6.1, 0.8, 24);
  s.addNotes('8 min. Marque os tempos em voz alta. A tela é da execução real: as quatro cartas mostram exatamente isso. Para o nível 4, a equipe considera que quem escreveu explicou as escolhas. Equipe de três: a carta C fica no meio da mesa.');

  s = novo('ATIVIDADE', RU);
  s.addText('Em que linha está isso?', { placeholder: 'title' });
  tabela(s, [['Carta', 'O nome explica?', 'O método é curto?', 'Um assunto por classe?', 'Nível', 'A linha que prova'], ...['A', 'B', 'C', 'D'].map((c) => [c, '', '', '', '', ''])], 0.6, 1.45, 12.1, [1.0, 2.1, 2.2, 2.6, 1.0, 3.2], { tam: 19, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'A partida passou a gastar 20%. Quantas linhas mudam na B? E na D?', 5.15, 0.8, 26);
  destaqueFinal(s, 'A Lia empresta o controle para o Caio. Em quais cartas o controle é o mesmo?', 6.15, 0.75, 24);
  s.addNotes('3 min com o próximo slide. RESPOSTAS (não projetar). A = 2: a bateria está dentro do Jogador, falta a terceira regra. B = 4. C = 1: Coisa, N, B, o bloco repetido e o método que também escreve na tela. D = 3: dois deslizes, c1 e o 15 escrito em duas linhas. Comece pela C e pela B. A dúvida é entre A e D: "a bateria vai junto com o controle?". 20%: 1 linha na B e 2 na D (e 4 na C). O controle é o mesmo na B e na D. Menos da metade das equipes acertou? Volte ao slide 8.');

  s = novo('CONTEUDO', RU);
  s.addText('A Lia empresta o controle', { placeholder: 'title' });
  await imagem(s, AI('de_quem_e_a_bateria.png'), 0.6, 1.3, 12.1, 4.7, 'À esquerda, a bateria está no jogador: Lia com 85% e Caio com 85%, as duas erradas. À direita, a bateria está no controle: os dois usam o controle azul, com 70%', { moldura: false });
  destaqueFinal(s, 'Dado repetido um dia fica diferente.', 6.1, 0.8, 30);
  s.addNotes('Só depois da conferência. Os números são de execuções reais: com a bateria no jogador, 85% e 85%; com a bateria no controle, 70% e 70%, porque é a mesma. É a ideia da Aula 1, "de quem é este dado?". Ela volta na Parte C da prova. Agora entregue o Material Teórico.');

  aberturaAtividade(RU, { n: 2, titulo: 'O último ajuste', formato: 'AT02 · individual, no Visual Studio e no Terminal · 15 min', icone: 'FaBroom',
    ensinado: ['Ler o próprio código com a rubrica', 'Achar um número solto', 'Ajustar sem mudar a tela'], ferramenta: ['Visual Studio: localizar e renomear', 'Terminal: commit e push', 'Caderno, AT02'],
    esperado: ['O seu nível, com a linha que prova', 'Um ajuste pequeno e testado', 'O commit no site'], conduzir: 'um ajuste só. Quem arruma tudo agora pode quebrar o programa antes da prova.',
    notas: 'AT02 · 15 min: explicação 2, Parte A 4, Parte B 9. O caminho de volta é Ctrl + Z até a tela voltar. Se já salvou e fechou, git restore . volta ao último commit e perde o que não foi gravado: faça junto com o aluno.' });

  s = novo('ATIVIDADE', RU);
  s.addText('Três perguntas para o seu código', { placeholder: 'title' });
  linhas(s, 1.45, 1.1, 1.28, [['Se a regra mudar?', 'Em quantos lugares eu mexo?', C.accent2], ['Leia o nome em voz alta', 'Dá para saber o que ele guarda?', C.accent1], ['De quem é este dado?', 'Ele é mesmo desta classe?', C.accent3]], { tam: 24, tamT: 23, wT: 4.4 });
  destaqueFinal(s, 'É difícil ver o próprio deslize: você já sabe o que o código faz.', 5.55, 1.1, 27);
  s.addNotes('1 min. Material Teórico, seção 4. Use um projeto de voluntário ou o seu para mostrar a primeira pergunta.');

  s = novo('ATIVIDADE', RU);
  s.addText('Parte A — O meu nível, hoje', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.4, 1.22, 1.05, [['Ctrl + F e 150', 'em quantos lugares o número da regra aparece?', 'FaSearch', C.accent1], ['Ctrl + R, Ctrl + R', 'troca um nome em todos os lugares de uma vez', 'FaICursor', C.accent2], ['Role a tela', 'algum método não cabe inteiro nela?', 'FaMouse', C.accent3]], 21);
  destaqueFinal(s, 'Marque o quadro e escreva a linha que prova.', 5.2, 1.0, 28);
  destaqueFinal(s, 'Quatro minutos.', 6.3, 0.6, 22);
  s.addNotes('4 min. Circule e pergunte: "esse nível, qual linha prova?". No projeto de referência, o 150 aparece uma vez: const int TemperaturaMaxima = 150. Guia do Visual Studio, seções 21 e 23. Não use Substituir Tudo com números.');

  s = novo('ATIVIDADE', RU);
  s.addText('Parte B — Um ajuste só', { placeholder: 'title' });
  passos(s, ['Mude uma coisa e salve', 'Execute: a tela continua igual?', 'Mudou um nome da classe? O diagrama muda também', 'Grave, envie e confira no site'], 0.6, 1.4, 5.7, 0.98, 1.13, 19);
  const aj = commit('Ajuste'), ajp = GIT[GIT.indexOf(aj) + 1];
  terminal(s, ['> git add .', '> git commit -m "Ajuste: o contador ganhou', '  um nome que explica"', '[main 01bb090] Ajuste: o contador ganhou...', ' 1 file changed, 3 insertions(+), 3 deletions(-)', '> git push', ajp.saida.split('\n').pop()], 6.6, 1.4, 6.1, 2.3, 14);
  tresCartoes(s, 6.6, 6.1, 3.88, 0.99, 0.9, [['A tela mudou?', 'Ctrl + Z até ela voltar', 'FaUndo', C.accent4], ['Não voltou?', 'chame o docente antes de salvar', 'FaHandPaper', C.accent5]], 18);
  destaqueFinal(s, 'Não há nada para ajustar? Mostre a linha que prova e siga.', 6.15, 0.75, 24);
  s.addNotes('9 min. Respostas reais do Git 2.51.2, quebradas para caber; o código do commit muda em cada computador. Aos 5 minutos, avise: quem ainda não executou, execute agora.');

  // ===== E3 (16 a 27)
  const EN = 'O ensaio da entrega';
  pres.addSection({ title: EN });
  s = novo('ESCURO', EN);
  secao(s, 'O ensaio da entrega', 'Treino é a hora de achar a falha', 'FaRunning', 'E3 · 55 min · slides 16 a 27: demonstração 10 min, AT03 25, AT04 20. Abra o projeto Demonstracao_Controle. Ele tem duas falhas de propósito: não avise.');

  s = novo('CONTEUDO', EN);
  s.addText('A Nina chegou: três lugares', { placeholder: 'title' });
  await imagem(s, AI('tres_lugares.png'), 0.6, 1.25, 12.1, 4.9, 'Um, criar o controle verde e a jogadora Nina. Dois, usar. Três, pôr no vetor. As classes e o laço não mudam', { moldura: false });
  destaqueFinal(s, 'E se eu esquecer o terceiro?', 6.2, 0.72, 27);
  s.addNotes('3 min. Cena 1. Digite os passos 1 e 2 e execute ANTES de mexer no vetor. "Cadê a Nina?" O programa não avisa nada: o laço percorre o vetor. Só então ponha nina no vetor: Nina: controle com 45% de bateria. "Mudei a classe? Mudei o laço?" É a Parte A da prova.');

  s = novo('CONTEUDO', EN);
  s.addText('Teste serve para achar a falha', { placeholder: 'title' });
  await imagem(s, AI('ciclo_do_teste.png'), 0.6, 1.4, 12.1, 2.75, 'Cinco passos: escreva o que você espera, digite uma linha, execute, compare e apague', { moldura: false });
  tresAoLado(s, 4.45, 1.45, [['Escreva antes', 'depois de ver a tela, tudo parece certo', 'FaPencilAlt', C.accent2], ['Uma linha por vez', 'o programa para na primeira recusa', 'FaListOl', C.accent1], ['Apague', 'a linha de teste não fica no programa', 'FaEraser', C.accent3]], 18);
  destaqueFinal(s, 'Bons testes ficam na fronteira: de 0 a 100, teste -1, 0, 100 e 101.', 6.15, 0.75, 25);
  s.addNotes('1 min. Cena 2, começo. Escreva no quadro: "120% de bateria: recusa". O valor 50 passa até num programa errado. Fronteira é o último valor que vale e o primeiro que não vale.');

  s = novo('CONTEUDO', EN);
  s.addText('O programa está certo?', { placeholder: 'title' });
  lado(s, 'O teste: 120% de bateria. Eu espero: recusa.', 1.3);
  codigo(s, ['Controle teste = new Controle(120);'], 0.6, 1.85, 12.1, 0.8, 22, 'middle');
  lado(s, 'O que apareceu:', 2.95);
  consoleTela(s, TELA('Demo_C2'), 0.6, 3.5, 12.1, 1.3, 22);
  destaqueFinal(s, 'Nenhuma mensagem. Isso é bom?', 5.2, 1.0, 32);
  destaqueFinal(s, 'Que pergunta o construtor esqueceu de fazer?', 6.35, 0.6, 23);
  s.addNotes('2 min. Tela real da Demonstracao_Controle. A tela sai inteira, como se nada tivesse acontecido. Silêncio não é aprovação. Abra Controle.cs e leia o construtor em voz alta: ele grava sem perguntar.');

  s = novo('CONTEUDO', EN);
  s.addText('O conserto é na classe', { placeholder: 'title' });
  codigo(s, ['if (bateria < 0 || bateria > BateriaCheia)', '{', '    throw new ArgumentException($"Bateria inválida: {bateria}%. Use de 0 a {BateriaCheia}.");', '}'], 0.6, 1.4, 12.1, 1.75, 14.5);
  lado(s, 'O mesmo teste, de novo:', 3.4);
  terminal(s, ['System.ArgumentException: Bateria inválida: 120%. Use de 0 a 100.'], 0.6, 3.95, 12.1, 0.8, 20);
  tresAoLado(s, 5.0, 1.1, [['Leia a mensagem', 'ela diz o que vale', 'FaComments', C.accent2], ['Apague o teste', 'e execute de novo', 'FaEraser', C.accent3], ['Refaça os outros', 'nada mais quebrou?', 'FaRedo', C.accent1]], 19);
  destaqueFinal(s, 'Falhou no treino? Ótimo. Você achou antes da oficina.', 6.35, 0.6, 23);
  s.addNotes('1 min. Digite a recusa no começo do construtor, a mesma da oficina. A mensagem é real. Execute o teste de novo, apague a linha e execute mais uma vez.');

  s = novo('CONTEUDO', EN);
  s.addText('O diagrama ficou para trás', { placeholder: 'title' });
  await imagem(s, AI('drawio_linha_nova.png'), 0.6, 1.3, 5.6, 4.85, 'draw.io: a caixa Controle com a linha nova, marcada com 1, que nasceu como cópia da última');
  passos(s, ['Conte os métodos no código, com o construtor', 'Conte na caixa: falta um', 'Clique na última linha e Ctrl + Enter', 'A cópia (1) aparece: escreva por cima', 'Exporte a imagem de novo'], 6.5, 1.35, 6.2, 0.82, 0.96, 19);
  destaqueFinal(s, 'A imagem não se atualiza sozinha.', 6.3, 0.65, 25);
  s.addNotes('3 min. Cena 3. Tela real do draw.io. A classe Controle tem três métodos com o construtor: Controle, Jogar e Carregar. A caixa da demonstração tem dois: falta + Carregar(). Exporte o PNG por cima do antigo (Guia do draw.io, seção 9).');

  aberturaAtividade(EN, { n: 3, titulo: 'A minha conferência', formato: 'AT03 · individual · 25 min', icone: 'FaClipboardCheck',
    ensinado: ['Descobrir agora o que falta', 'Testar com a tabela inteira', 'Comparar o código com o diagrama'], ferramenta: ['Visual Studio, com a sua oficina', 'draw.io ou a imagem do diagrama', 'As duas tabelas de testes'],
    esperado: ['Escrever antes de executar', 'Uma linha de teste por vez', 'Consertar o que falhar'], conduzir: 'comece por quem marcou “Não” na ordem de serviço ou no diagrama.',
    notas: 'AT03 · 25 min: lista 3, terminar o que falta 5, casos 12, diagrama 5. Quem está sem a OrdemDeServico ou sem o diagrama usa os 25 minutos nisso. Se faltar muito, combine já a AT07. "Já fiz esses casos." "E o programa mudou depois disso?"' });

  s = novo('ATIVIDADE', EN);
  s.addText('Do que falta para o que falha', { placeholder: 'title' });
  linhas(s, 1.4, 1.0, 1.15, [['3 min', 'O que já está pronto? Marque a lista', C.accent1], ['5 min', 'Termine o que falta, começando pelo primeiro “Não”', C.accent4], ['12 min', 'Os 14 casos, no programa de hoje', C.accent2], ['5 min', 'Conte as linhas: no código e no diagrama', C.accent3]], { tam: 23, tamT: 25, wT: 2.4 });
  destaqueFinal(s, 'Falta uma classe inteira? Chame o docente. Os 25 minutos são seus.', 6.1, 0.8, 25);
  s.addNotes('Deixe na tela. Avise as trocas de tempo em voz alta. O erro mais comum no passo 3 é deixar duas linhas de teste ao mesmo tempo: o programa para na primeira, e a segunda nunca é testada.');

  s = novo('ATIVIDADE', EN);
  s.addText('Não compila ou recusa?', { placeholder: 'title' });
  await imagem(s, AI('vs_porta_nao_existe.png'), 0.6, 1.3, 5.9, 3.0, 'Visual Studio: a linha sublinhada, marcada com 1, e o erro CS0272 na Lista de Erros, marcado com 2');
  await imagem(s, AI('vs_porteiro_recusou.png'), 6.8, 1.3, 5.9, 3.65, 'Visual Studio parado no throw, marcado com 1, com a mensagem, marcada com 2, e o valor, marcado com 3');
  txt(s, 'A porta não existe: olhe o sublinhado vermelho. Nem precisa executar.', { x: 0.6, y: 4.4, w: 5.9, h: 0.85, fontSize: 19, bold: true, color: C.text2 });
  txt(s, 'O porteiro recusou: leia a mensagem.', { x: 6.8, y: 5.0, w: 5.9, h: 0.45, fontSize: 19, bold: true, color: C.text2 });
  destaqueFinal(s, 'A terceira resposta também existe: o programa aceita, e está certo aceitar.', 5.75, 1.05, 26);
  s.addNotes('Apoio dos 14 casos. Telas reais, da Aula 3. RESPOSTAS (não projetar): não compilam os casos 1, 2 e 10; são aceitos o 7, o 8 e o 14; os outros são recusados. As mensagens estão no Gabarito, seção 3. No caso 8, a leitura entra e a situação fica ACIMA DO LIMITE: ele aceitou e avisou.');

  aberturaAtividade(EN, { n: 4, titulo: 'O VAR: um colega confere', formato: 'AT04 · em duplas, trocando de cadeira · 20 min', icone: 'FaVideo',
    ensinado: ['Olhar o trabalho de outra pessoa', 'Dizer o que viu, sem julgar', 'Receber uma conferência'], ferramenta: ['O computador do colega', 'A tabela dos 14 casos', 'Caderno, folha do VAR'],
    esperado: ['Quatro casos anotados', 'Uma classe comparada com o diagrama', 'Nenhuma linha de teste esquecida'], conduzir: 'troque as cadeiras. Quem está no VAR não conserta nada.',
    notas: 'AT04 · 20 min: regras 2, no VAR 10, de volta 8. O que o colega escreve não vale nota e não entra no registro. Evite dupla de quem ainda está terminando com quem já terminou. Número ímpar: um trio, em roda. Algum aluno prefere? Faça você o papel do VAR.' });

  s = novo('ATIVIDADE', EN);
  s.addText('“Olha esse lance”', { placeholder: 'title' });
  await imagem(s, AI('var.png'), 0.6, 1.3, 12.1, 3.75, 'Quem está no VAR escolhe quatro casos, compara o código com o desenho, escreve só o que viu e não conserta nada. Quem fez o programa olha, descobre a causa, decide, corrige, grava e envia', { moldura: false });
  tresAoLado(s, 5.25, 0.95, [['2 min', 'trocar de cadeira', 'FaExchangeAlt', C.accent2], ['10 min', 'no VAR', 'FaVideo', C.accent1], ['8 min', 'corrigir e enviar', 'FaTools', C.accent3]], 20);
  destaqueFinal(s, 'A linha de teste entra e sai. O resto do código é do colega.', 6.35, 0.6, 24);
  s.addNotes('2 min para as regras, com o próximo slide. Aos 6 minutos do VAR, avise: "passe para o diagrama". Os quatro casos: dois de 3 a 9, um de 10 a 13 e um que o programa deve aceitar.');

  s = novo('ATIVIDADE', EN);
  s.addText('Uma anotação que ajuda', { placeholder: 'title' });
  tabela(s, [['Não ajuda', 'Ajuda'], ['“Está errado”', '“Criei um controle com 120%, e o programa aceitou”'], ['“O diagrama está incompleto”', '“No código há Carregar(). Não achei na caixa”'], ['“Funcionou”', '“Testei três recusas e um valor certo: os quatro deram o esperado”']], 0.6, 1.45, 12.1, [4.1, 8.0], { tam: 22, rowH: 0.85 });
  destaqueFinal(s, 'O que eu fiz. O que apareceu.', 5.2, 1.0, 32);
  destaqueFinal(s, 'Assim, quem fez o programa consegue repetir o teste.', 6.35, 0.6, 23);
  s.addNotes('Leia os exemplos em voz alta. Educação para o Trabalho: Leitura e Comunicação (PC p. 28). Se alguém ficar chateado com o que leu, mostre a diferença: a folha fala do programa, e não da pessoa. É melhor saber agora do que na prova.');

  s = novo('ESCURO', EN);
  secao(s, 'Intervalo', '15 minutos. Na volta, a prova prática: o programa já está testado.', 'FaCoffee', 'Não letivo, 15 min. Separe os cartões X e Y e abra o registro (Critérios, seção 7). Se vai usar o conferidor, deixe o pendrive à mão.');

  // ===== E4 (29 a 36)
  const PR = 'Prova prática da SA1';
  pres.addSection({ title: PR });
  aberturaAtividade(PR, { n: 5, titulo: 'Prova prática da SA1', formato: 'AT05 · individual, no computador · 80 min', icone: 'FaClipboardCheck', avaliacao: true,
    ensinado: ['Usar objetos e proteger os dados', 'Ter o diagrama igual ao código', 'Escrever código limpo e explicar'], ferramenta: ['O seu projeto e o seu diagrama', 'O cartão da prova, X ou Y', 'Visual Studio, draw.io e Terminal'],
    esperado: ['A máquina e a ordem novas na tela', 'Os seis testes conferidos', 'A versão entregue no GitHub'], conduzir: 'diga só qual teste falhou. A correção é do aluno, até o fim do tempo.',
    notas: 'E4 · 85 min · slides 29 a 36: orientação 5, prova 80. Prova prática (MSEP p. 128). Vizinhos recebem cartões diferentes. Entregue só agora as folhas da prova (páginas 9 a 13 do caderno) e os cartões. Critérios, seções 2 a 7.' });

  s = novo('ATIVIDADE', PR);
  s.addText('O que pode e o que não pode', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.4, 1.12, 0.98, [['Pode', 'o seu projeto e o caderno', 'FaCheck', C.accent3], ['Pode', 'os materiais, os exemplos e os guias', 'FaCheck', C.accent3], ['Pode', 'corrigir até o fim do tempo', 'FaCheck', C.accent3]], 19);
  tresCartoes(s, 6.8, 5.9, 1.4, 1.12, 0.98, [['Não pode', 'perguntar a um colega', 'FaTimes', C.accent4], ['Não pode', 'pedir a um assistente de IA', 'FaTimes', C.accent4], ['Não precisa', 'criar classe nova', 'FaLightbulb', C.accent1]], 19);
  destaqueFinal(s, 'O docente passa em cada computador, olha os testes e faz duas ou três perguntas.', 5.05, 1.0, 25);
  destaqueFinal(s, 'Os cinco critérios estão na primeira folha da prova.', 6.25, 0.65, 23);
  s.addNotes('1 min. Leia as regras. Diga: "se um teste falhar, eu digo qual, e você pode corrigir". Os critérios são os da BE-SA1, seção 14. Ninguém recebe menção hoje: a devolutiva individual é na Aula 7.');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte A — A máquina e a ordem novas', { placeholder: 'title' });
  passos(s, ['Leia a placa e as notícias do cartão', 'Escreva a linha que você espera ver na tabela', 'Só então digite no programa', 'Execute e copie as duas tabelas'], 0.6, 1.4, 12.1, 0.8, 0.95, 23);
  destaqueFinal(s, '25 minutos. Nenhuma classe e nenhum laço precisam mudar.', 5.4, 0.95, 28);
  destaqueFinal(s, 'Um objeto novo entra em quantos lugares?', 6.45, 0.5, 21);
  s.addNotes('1 min. RESPOSTAS (não projetar). X: PRENSA-11, 85 °C, 2021, leitura 85, Dentro do limite, Operando; ordens 102 Concluída e 104 Em andamento, com Carla Dias. Y: PRENSA-12, 75 °C, 2023, leitura 75, Dentro do limite, Operando; ordens 103 Em andamento, com Carla Dias, e 104 Em andamento, com Davi Reis. Em manutenção: 2 nos dois. As telas completas estão nos Critérios, seção 2.');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte B — O programa recusa?', { placeholder: 'title' });
  tabela(s, [['Teste', 'O que deve acontecer (escreva antes)', 'O que apareceu', 'Confere?'], ['P1', 'aceita, recusa ou não compila?', '', ''], ['P2', '', '', ''], ['...', '', '', '']], 0.6, 1.45, 12.1, [1.2, 5.6, 3.6, 1.7], { tam: 21, rowH: 0.62, negritoCol0: true });
  passos(s, ['A linha entra antes do vetor indicado no cartão', 'Um teste por vez: escreva, cole, execute, compare, apague', 'Falhou? Conserte a classe e faça o teste de novo'], 0.6, 4.15, 12.1, 0.6, 0.71, 21);
  destaqueFinal(s, '20 minutos. No fim, a tela volta a ser a da Parte A.', 6.3, 0.62, 24);
  s.addNotes('1 min. RESPOSTAS (não projetar), nos dois cartões: P1 recusa; P2 ACEITA; P3 recusa; P4 recusa; P5 recusa; P6 não compila (CS0272). O P2 é o que mais engana: no X, 150 °C entra e a máquina avisa ACIMA DO LIMITE; no Y, 0 °C entra. Quando o programa recusa, ele para: é o esperado.');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte C — Explicar', { placeholder: 'title' });
  linhas(s, 1.45, 1.05, 1.22, [['Três dados que existem', 'Em que classe estão? Por que não na outra?', C.accent1], ['Três dados novos', 'Onde você colocaria cada um? Explique', C.accent2], ['Uma linha do seu código', 'Qual delas faz o programa recusar?', C.accent3]], { tam: 22, tamT: 22, wT: 4.4 });
  destaqueFinal(s, '“Está em ___ porque ___. Se estivesse em ___, aconteceria ___.”', 5.35, 0.95, 27);
  destaqueFinal(s, '15 minutos. Frases curtas. Quem preferir, explica falando.', 6.45, 0.5, 21);
  s.addNotes('1 min. É a evidência do CR05 (Critérios, seção 5). RESPOSTAS (não projetar): o fabricante é da Maquina; o dia em que o serviço terminou é da OrdemDeServico; o telefone do técnico não é de nenhuma das duas, é de uma classe Tecnico. Quem precisa de uma pergunta: "a Carla tem três ordens e trocou de número. Em quantos lugares você muda?".');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte D — Conferir e entregar', { placeholder: 'title' });
  const ent = commit('Versão entregue'), entp = GIT[GIT.indexOf(ent) + 1];
  passos(s, ['Conte: no código e no diagrama', 'Mudou o desenho? Exporte a imagem', 'Escreva o comentário da entrega', 'Grave, envie e confira no site'], 0.6, 1.4, 5.7, 0.98, 1.13, 19);
  terminal(s, ['> git status', '> git add .', '> git commit -m "Versão entregue da SA1"'].concat(ent.saida.split('\n').filter((l) => l.trim()), ['> git push', entp.saida.split('\n').pop()]), 6.6, 1.4, 6.1, 2.3, 13.5);
  tresCartoes(s, 6.6, 6.1, 3.88, 0.99, 0.9, [['No site', 'a hora do último commit é a de agora?', 'FaGithub', C.accent2], ['Sem internet?', 'o commit basta; o envio fica para depois', 'FaWifi', C.accent5]], 18);
  destaqueFinal(s, '20 minutos. Guarde estas folhas, as duas tabelas e o cartão: tudo é entregue junto.', 6.15, 0.75, 22);
  s.addNotes('1 min. O comentário é: // Aula 6: versão entregue da SA1. Respostas reais do Git 2.51.2; os códigos mudam em cada computador. RESPOSTAS da contagem no projeto de referência (não projetar): D1 4; dados da Maquina 6; dados da ordem 5; métodos da Maquina 6; métodos da ordem 4; uma linha com sinal de menos; 5 valores nas listas. A seta sai da OrdemDeServico e chega na Maquina. Um projeto com um método a mais tem outros números, e tudo bem.');

  s = novo('ATIVIDADE', PR);
  s.addText('Prova em andamento', { placeholder: 'title' });
  tabela(s, [['Parte', 'O que fazer', 'Tempo', 'Termina aos'], ['A', 'A máquina e a ordem novas', '25 min', '25 min'], ['B', 'Os seis testes', '20 min', '45 min'], ['C', 'Explicar', '15 min', '60 min'], ['D', 'Conferir e entregar', '20 min', '80 min']], 0.6, 1.45, 12.1, [1.4, 6.3, 2.1, 2.3], { tam: 25, rowH: 0.8, negritoCol0: true });
  destaqueFinal(s, 'Escreva antes. Execute. Compare.', 5.8, 1.0, 34);
  s.addNotes('Deixe este slide na tela durante os 80 minutos e avise as trocas aos 25, 45 e 60. Rota: 0 a 10 min, indique a AT07 a quem precisa; 10 a 70 min, cerca de 3 min por aluno; 70 a 80 min, só entregas. Nos 3 minutos: testes, código com o diagrama, conversa. Perguntas da conversa: "o sensor novo mede até 200 °C. O que você muda? Em quantos lugares?" e "por que o técnico está na ordem, e não na máquina?".');

  s = novo('ATIVIDADE', PR);
  s.addText('Terminou antes? A música pulada', { placeholder: 'title' });
  lado(s, 'A playlist do treino, hoje:', 1.3);
  consoleTela(s, TELA('AT06_Playlist'), 0.6, 1.85, 7.4, 1.6, 18);
  tresCartoes(s, 8.3, 4.4, 1.4, 1.15, 1.02, [['AT06', 'falta poder pular uma música', 'FaForward', C.accent2], ['No código', 'um status e um método', 'FaCode', C.accent1]], 18);
  passos(s, ['Só uma música que está na fila pode ser pulada', 'Teste também o que deve ser recusado', 'Atualize o diagrama e a imagem no mesmo dia'], 0.6, 3.85, 12.1, 0.66, 0.78, 22);
  destaqueFinal(s, 'O programa e o desenho mudam juntos.', 6.3, 0.62, 25);
  s.addNotes('AT06, complementar, 15 min, para quem entregou a AT05. Projeto AT06_Playlist, com o diagrama. Tela da execução real. RESPOSTA (não projetar): o valor Pulada na lista e o método Pular na classe Musica, com a pergunta Status != NaFila. No diagrama, duas linhas novas. Solução em Gabaritos/Codigo/AT06_Playlist_solucao.');

  // ===== E5 (37 a 44)
  const FE = 'Correção e fechamento';
  pres.addSection({ title: FE });
  s = novo('ESCURO', FE);
  secao(s, 'Tempo!', 'Entregue as folhas da prova, as duas tabelas de testes e o cartão.', 'FaStopwatch', 'E5 · 40 min · slides 37 a 44: recolher 3, correção 10, autoavaliação 12, SA1 e recuperação 10, próxima aula 5. Confira o nome em todas as folhas.');

  s = novo('CONTEUDO', FE);
  s.addText('Que erro deixaria a tela assim?', { placeholder: 'title' });
  tabela(s, [['O que apareceu', 'O que você perguntaria ao código?'], ['A máquina nova só aparece na ordem 104', ''], ['A leitura da máquina nova é 0 °C', ''], ['A ordem 104 está Aberta e sem técnico', ''], ['O nome da máquina não existe no contexto atual', ''], ['O teste devia recusar, e nada apareceu', '']], 0.6, 1.45, 12.1, [6.6, 5.5], { tam: 20, rowH: 0.68 });
  destaqueFinal(s, 'Quem achou um destes durante a prova? Como descobriu?', 6.0, 0.85, 27);
  s.addNotes('8 min. Projete antes o Turno_X e o Turno_Y executando, para a turma conferir. RESPOSTAS: faltou pôr no vetor; faltou o RegistrarLeitura; faltou o Iniciar; a linha está antes da linha que cria o objeto; o método grava sem perguntar. Ao vivo: troque > por >= no CalcularSituacao e execute: a máquina nova fica ACIMA DO LIMITE. Desfaça. Tire a máquina do vetor: ela some, e nada avisa. Desfaça e feche sem salvar.');

  s = novo('CONTEUDO', FE);
  s.addText('E os três dados novos?', { placeholder: 'title' });
  emLinha(s, 1.45, 3.1, [['De quem se fala?', '“O ... da ...”', 'FaComments', C.accent1], ['Se a ficha sumir', 'o dado some junto?', 'FaEraser', C.accent3], ['Se houver dois', 'o dado se repete?', 'FaCopy', C.accent2]], { tam: 22, tamT: 24 });
  destaqueFinal(s, 'Onde você colocou cada um? Quem colocou em outro lugar?', 4.9, 0.95, 28);
  destaqueFinal(s, 'E se ele não couber em nenhuma das classes?', 6.05, 0.8, 26);
  s.addNotes('2 min. São os dados da Parte C, questão 2. Deixe duas pessoas defenderem respostas diferentes sobre o telefone do técnico. Não feche com certo e errado: feche com "a Carla trocou de número e tem três ordens. Em quantos lugares você muda?". É o gancho da Aula 7: um objeto feito de outros objetos.');

  s = novo('ATIVIDADE', FE);
  s.addText('O que você acha que já sabe?', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.45, 1.2, 1.05, [['O que eu sei fazer', 'nove frases da SA1, um X por linha', 'FaTasks', C.accent1], ['Como eu trabalhei', 'dividi em partes? Testei uma coisa de cada vez?', 'FaPuzzlePiece', C.accent2], ['O meu código na rubrica', 'o nível e a linha que prova', 'FaCode', C.accent3]], 22);
  destaqueFinal(s, 'Dez minutos, no papel. Não vale nota.', 5.25, 0.95, 30);
  destaqueFinal(s, 'Seja sincero: a folha volta para você na próxima aula, com um comentário.', 6.35, 0.6, 22);
  s.addNotes('12 min: 10 para preencher e 2 para recolher. Autoavaliação (MSEP p. 129), folha Autoavaliacao_SA1. Depois da aula, compare com o registro: as diferenças são o melhor assunto da devolutiva.');

  s = novo('CONTEUDO', FE);
  s.addText('Da Aula 1 até hoje', { placeholder: 'title' });
  tabela(s, [['', 'Aula 1', 'Hoje'], ['Uma máquina nova', 'mexe em todos os vetores', 'é um objeto a mais'], ['Limite de -300 °C', 'entra', 'é recusado, com motivo'], ['O status', 'qualquer texto', 'uma lista fechada'], ['Quem fez o serviço', 'dá para esquecer', 'sem nome, a ordem não começa'], ['Entender o programa', 'ler tudo', 'olhar uma página']], 0.6, 1.45, 12.1, [3.5, 4.0, 4.6], { tam: 21, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'O que você faz hoje que não fazia há seis aulas?', 6.0, 0.85, 28);
  s.addNotes('5 min. Deixe a turma completar a coluna "Hoje" antes de ler. Dê uma devolutiva coletiva: um ponto forte da turma e um ponto a treinar. Sem nomes.');

  s = novo('CONTEUDO', FE);
  s.addText('E se faltou alguma coisa?', { placeholder: 'title' });
  passos(s, ['A devolutiva vem por critério, na próxima aula', 'Faltou um critério? Você refaz só essa parte', 'O caso é novo: uma loja de jogos, em passos menores', 'Tem material para estudar e hora para tirar dúvida'], 0.6, 1.45, 12.1, 0.8, 0.95, 23);
  destaqueFinal(s, 'Recuperar é mostrar que agora você sabe.', 5.5, 1.1, 32);
  s.addNotes('5 min. Recuperação paralela, prevista na BE-SA1, seção 18 (MSEP p. 157). Não diga nomes e não prometa data: ela depende do Regimento e do calendário (PEN-04). Folha: Avaliacao/Recuperacao_SA1_Loja_de_Jogos.');

  s = novo('ESCURO', FE);
  secao(s, 'Um objeto feito de outros objetos', 'Aula 7: o cadastro cresce. E uma máquina nova não vai mais obrigar você a mexer no vetor.', 'FaCubes', '3 min. A Aula 7 abre a SA2: composição, agregação e listas. Metade da turma tem a PRENSA-11 e a outra metade, a PRENSA-12: anote quem ficou com cada cartão. Quem faltou hoje faz a prova com o outro cartão, em data combinada.');

  s = novo('CONTEUDO', FE);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.1, [['GitHub', 'saia da conta neste computador', 'FaSignOutAlt', C.accent4], ['Papel', 'prova, tabelas, cartão e autoavaliação entregues', 'FaFileAlt', C.accent1], ['Projeto', 'o git status diz nothing to commit?', 'FaCheckDouble', C.accent3]], 20);
  destaqueFinal(s, 'A SA1 está entregue.', 4.2, 1.3, 40);
  destaqueFinal(s, 'Há seis aulas, a oficina era uma planilha.', 5.8, 0.9, 27);
  s.addNotes('2 min. Confira se todos saíram da conta do GitHub (Guia do Git, seção 27). Depois da aula: registro, devolutiva e lista da recuperação (Guia do Docente, seção 6).');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
