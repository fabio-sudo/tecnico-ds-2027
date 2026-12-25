// Gera a apresentação da Aula 4 de BE (BE-A004): 07_Programacao_Backend/Aula_004/Apresentacao.pptx
// Uso: node slides_be_a004.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). As telas do console e do Git são das execuções reais (codigo_be_a004.py, 25/12/2026).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_004');
const EXECUCOES = path.join(__dirname, 'build', 'be_a004', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a004_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 4: enumerações e pacotes', assunto: 'Programação Back-End — BE-A004',
  rodape: 'BE · Aula 4 — Enumerações e pacotes: a ordem de serviço · Empresa, pessoas e dados são fictícios',
  tipos: ['Jogador', 'PosicaoEmCampo', 'Personagem', 'Missao', 'StatusDaMissao', 'Copo', 'TamanhoDoCopo', 'Banda', 'Show', 'StatusDoShow', 'Maquina', 'StatusDaMaquina', 'OrdemDeServico', 'StatusDaOrdem', 'ArgumentException', 'InvalidOperationException'],
});
const { pres, C, novo, txt, chip, cartao, circuloIcone, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, parte, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI, FOLHA, CF, EXEC, TELA, trecho, ler } = b;
const GIT = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8')).roteiro;
const semMargem = (l) => { const n = Math.min(...l.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return l.map((x) => x.slice(n)); };
// A mensagem com que o programa parou, sem o começo em inglês.
const RECUSA = (nome) => { const m = EXEC[nome].execucoes[0].erro[0].match(/(?:Argument|InvalidOperation)Exception: (.*)$/); if (!m) throw new Error('Sem recusa: ' + nome); return m[1]; };
const DE = (nome, ini, n) => { const t = TELA(nome); const i = t.findIndex((l) => l.startsWith(ini)); if (i < 0) throw new Error('Linha não encontrada: ' + ini); return t.slice(i, n ? i + n : undefined); };
const lado = (s, t, y, h = 0.45, cor) => txt(s, t, { x: 0.6, y, w: 12.1, h, fontSize: 21, bold: true, color: cor || C.text2, valign: 'middle' });

// O caminho do status: três lugares e duas setas, com o nome do método em cima de cada seta.
function caminho(s, y, lugares, metodos) {
  const w = 3.1, vao = (12.1 - 3 * w) / 2, cores = [C.accent1, C.accent2, C.accent3];
  lugares.forEach((t, i) => {
    const x = 0.6 + i * (w + vao);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.95, rectRadius: 0.4, fill: { color: C.background1 }, line: { color: cores[i], width: 2.5 }, objectName: 'Lugar ' + t });
    txt(s, t, { x, y, w, h: 0.95, fontSize: 24, bold: true, color: cores[i], align: 'center', valign: 'middle' });
    if (i < 2) {
      s.addShape(pres.shapes.LINE, { x: x + w + 0.08, y: y + 0.55, w: vao - 0.16, h: 0, line: { color: C.accent5, width: 3, endArrowType: 'triangle' }, objectName: 'Seta ' + metodos[i] });
      txt(s, metodos[i], { x: x + w, y: y + 0.02, w: vao, h: 0.42, fontFace: 'Courier New', fontSize: 13, bold: true, align: 'center', valign: 'middle' });
    }
  });
}

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;
  const MISSOES = CF('AT04_QuadroDeMissoes');

  // ===== E1 (1 a 5)
  const AB = 'A prensa que sumiu da conta';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 4', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Cada coisa no seu lugar', { placeholder: 'title' });
  s.addText('O status só aceita o que está na lista. E cada classe ganha a própria gaveta.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Da planilha ao objeto: o cadastro da oficina', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  circuloIcone(s, 'FaListUl', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 12 min · slides 1 a 5. Boas-vindas. A aula passada terminou com uma pergunta: e se o erro for de quem fez a ficha? Hoje a turma vê o estrago e aprende a impedir. No fim do dia, o cadastro da oficina ganha a segunda classe: a ordem de serviço.');

  s = novo('CONTEUDO', AB);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'Quem joga no gol? O que ficou da Aula 3', 'Papel e Visual Studio'],
    ['2', 'O quadro de missões', 'Quadro, cartões e pedidos, em grupo'],
    ['3', 'A lista fechada', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'O quadro de missões, no código e nas gavetas', 'Visual Studio'],
    ['5', 'A ordem de serviço', 'Visual Studio, Terminal e GitHub'],
    ['', 'Conversa e semáforo', '']], 0.6, 1.45, 12.1, [0.8, 6.7, 4.6], { tam: 20, rowH: 0.6, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, junto com a capa. Leitura rápida. O desafio do dia é o 5. Aproveite e retome, em um minuto, a frase do semáforo da Aula 3 que teve mais vermelhos.');

  s = novo('CONTEUDO', AB);
  s.addText('Quantas prensas estão em manutenção?', { placeholder: 'title' });
  consoleTela(s, TELA('Historia_a_prensa_sumiu'), 0.6, 1.5, 12.1, 2.65, 19);
  tresAoLado(s, 4.45, 1.3, [['A tabela', 'mostra uma prensa parada', 'FaIndustry', C.accent2], ['A conta', 'diz zero', 'FaCalculator', C.accent4], ['O programa', 'executou sem avisar', 'FaDesktop', C.accent5]], 19);
  destaqueFinal(s, 'Quem está errado: a tabela ou a conta?', 6.0, 0.85, 30);
  s.addNotes('2 min. Tela real: é o cadastro da Aula 3, com uma única palavra escrita de outro jeito dentro da classe. Espere. Alguém vai olhar a última coluna e achar a diferença: manutencao, sem til e sem cedilha. Não explique ainda.');

  s = novo('CONTEUDO', AB);
  s.addText('Ache a diferença', { placeholder: 'title' });
  lado(s, 'O que a classe gravou:', 1.4);
  codigo(s, ['Status = "Em manutencao";'], 0.6, 1.9, 12.1, 0.95, 26, 'middle');
  lado(s, 'O que a conta procurou:', 3.05);
  codigo(s, ['if (maquinas[i].Status == "Em manutenção")'], 0.6, 3.55, 12.1, 0.95, 26, 'middle');
  destaqueFinal(s, 'Para você, é a mesma coisa. Para o computador, são dois textos.', 4.8, 0.85, 27);
  destaqueFinal(s, 'E se o status só pudesse sair de uma lista pronta?', 5.85, 0.95, 28);
  s.addNotes('2 min. O dado está trancado desde a Aula 3: ninguém de fora grava "Batata". O erro agora é de quem escreveu a classe. Texto aceita qualquer coisa, e o Visual Studio não confere ortografia. Colha ideias para a pergunta e guarde.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta de hoje', { placeholder: 'title' });
  terminal(s, ['BE', '├── Aula01', '├── Aula02', '├── Aula03', '├── Aula04                     os treinos de hoje', '│   ├── AT01_QuemJogaNoGol', '│   ├── AT03_ListaFechada', '│   ├── AT04_QuadroDeMissoes', '│   └── ...', '└── SA1_CadastroDaOficina      a oficina (AT05)'], 0.6, 1.5, 7.6, 3.75, 16.5);
  passos(s, ['Dentro da BE, crie a Aula04', 'Copie os arquivos da aula', 'Não mexa na pasta da oficina'], 8.5, 1.5, 4.2, 1.05, 1.22, 18);
  destaqueFinal(s, 'A oficina é a mesma da Aula 3. Hoje ela ganha as ordens de serviço.', 5.6, 1.1, 26);
  s.addNotes('6 min. O .zip traz só a pasta Codigo_Fonte. O projeto SA1_CadastroDaOficina é o do aluno, com o histórico do Git. Quem não tem o projeto recebe o ponto de partida (Material_do_Docente/PontoDePartida_Aula3).');

  // ===== E2 (6 a 10)
  const DI = 'O que ficou da Aula 3';
  pres.addSection({ title: DI });
  aberturaAtividade(DI, { n: 1, titulo: 'Quem joga no gol?', formato: 'AT01 · individual, no papel e depois na tela · 13 min', icone: 'FaPencilAlt', avaliacao: true,
    ensinado: ['Ler e gravar, da Aula 3', 'O construtor que confere', 'O vetor de fichas e a contagem', 'Sem nota: é para saber por onde começar'], ferramenta: ['Papel e lápis, por 8 minutos', 'Depois, o Visual Studio, para conferir'],
    esperado: ['Responder antes de executar', 'Escrever as cinco linhas da tela', 'Dizer por que a conta não bate'], conduzir: 'silêncio nos 8 minutos. Não corrija nas mesas: a tela corrige.',
    notas: 'E2 · 21 min · slides 6 a 10: AT01 13 min e ajuste da Aula 3 8 min. Avaliação diagnóstica (MSEP p. 125 e 152). Diga que não vale nota.' });

  s = novo('ATIVIDADE', DI);
  s.addText('Leia sem executar', { placeholder: 'title' });
  const A1 = CF('AT01_QuemJogaNoGol'), meio = A1.findIndex((l) => l.includes('public Jogador('));
  const topo1 = A1.slice(0, meio); while (topo1[topo1.length - 1].trim() === '') topo1.pop();
  codigo(s, b.semVazias(topo1), 0.6, 1.2, 5.7, 5.7, 12.4, 'middle');
  codigo(s, b.semVazias(A1.slice(meio)), 6.45, 1.2, 6.25, 5.7, 11.2, 'middle');
  s.addNotes('Deixe este slide na tela durante os 8 minutos. À esquerda, o programa e o começo da classe; à direita, o resto do mesmo arquivo: o construtor e os métodos. As linhas em branco foram tiradas para o texto caber; o aluno tem o programa inteiro no caderno.');

  s = novo('ATIVIDADE', DI);
  s.addText('Responda no caderno', { placeholder: 'title' });
  tabela(s, [['', 'A pergunta'], ['1', 'Quem pode ler a camisa? Quem pode gravar? Que palavra diz isso?'], ['2', 'O que aparece na tela?'], ['3', 'Quantas pessoas jogam no gol, de verdade? E o programa diz quantas?'], ['4', 'Por que a conta não bate?'], ['5', 'O que acontece com a camisa 0?'], ['6', 'E com a posição “Batata”? Alguém recusa?']], 0.6, 1.45, 12.1, [0.9, 11.2], { tam: 22, rowH: 0.74, negritoCol0: true });
  s.addNotes('RESPOSTAS (não projetar). 1: ler, todo mundo; gravar, só a própria ficha; private. 2: ' + TELA('AT01_QuemJogaNoGol').join(' · ') + '. 3: duas de verdade (Ana e Caio); o programa diz 1. 4: o Caio foi escrito com "gol", em minúscula. 5: o construtor recusa: ' + RECUSA('AT01_camisa_0') + ' 6: é aceita; ninguém confere a posição.');

  s = novo('ATIVIDADE', DI);
  s.addText('Agora confira na tela', { placeholder: 'title' });
  passos(s, ['Abra o projeto AT01_QuemJogaNoGol e execute', 'Corrija a sua folha com outra cor. Não apague', 'Marque no programa a linha que estragou a conta'], 0.6, 1.5, 12.1, 1.05, 1.25, 23);
  destaqueFinal(s, 'A camisa tem um porteiro. E a posição?', 5.5, 1.2, 32);
  s.addNotes('5 min. Conte as mãos em cada pergunta e use a tabela da seção 2 dos Critérios. A pergunta do rodapé é a ponte: o construtor confere o número, mas o texto passa. "Como a gente ensina ao programa que só existem quatro posições?" Guarde as respostas para a Atividade 3.');

  s = novo('ATIVIDADE', DI);
  s.addText('O seu ajuste da Aula 3', { placeholder: 'title' });
  tresAoLado(s, 1.5, 1.7, [['Um ajuste', 'o que o docente anotou no seu cadastro', 'FaPencilAlt', C.accent2], ['Execute', 'a tela é a da Aula 3', 'FaPlay', C.accent3], ['Grave', 'git add . e git commit', 'FaCheck', C.accent1]], 19);
  consoleTela(s, TELA('SA1_CadastroDaOficina'), 0.6, 3.45, 12.1, 2.35, 17);
  destaqueFinal(s, 'Oito minutos. O cadastro precisa executar: ele volta no desafio.', 6.0, 0.8, 23);
  s.addNotes('8 min, cronometrados. Quem não terminou a Parte D da Aula 3 termina agora. Quem não enviou o projeto ao GitHub envia agora. Quem está sem o projeto recebe o ponto de partida. Aos 8 minutos, para: quem não chegou lá usa o ponto de partida no desafio.');

  // ===== E3 (11 a 15)
  const DN = 'O quadro de missões';
  pres.addSection({ title: DN });
  aberturaAtividade(DN, { n: 2, titulo: 'O quadro de missões', formato: 'AT02 · dinâmica, em grupos de quatro · 15 min', icone: 'FaTrello',
    ensinado: ['Uma lista fechada de lugares', 'A ordem certa para andar', 'Dois motivos para dizer não'], ferramenta: ['Um quadro com três lugares', 'Quatro cartões, as regras e dez pedidos', 'Sem computador'],
    esperado: ['Olhar onde o cartão está antes de responder', 'Dizer o motivo de cada recusa', 'Separar os dois motivos'], conduzir: 'demonstre só o pedido 1. Não diga quantos são recusados.',
    notas: 'E3 · 22 min · slides 11 a 15: dinâmica 15 min e nomes 7 min. Dinâmica de grupo (MSEP p. 121). Os pedidos vão empilhados na ordem, com o 1 em cima.' });

  s = novo('ATIVIDADE', DN);
  s.addText('Quem faz o quê no grupo', { placeholder: 'title' });
  tresAoLado(s, 1.45, 1.7, [['O quadro', 'só move o cartão quando deixarem', 'FaTrello', C.accent3], ['As regras', 'uma pessoa lê e decide', 'FaClipboardList', C.accent2], ['Os pedidos', 'dois leem em voz alta', 'FaBullhorn', C.accent1]], 19);
  await imagem(s, FOLHA('cartas_at02.png'), 0.6, 3.3, 7.6, 2.65, 'O quadro com os lugares Disponível, Em andamento e Concluída, os quatro cartões de missão, as regras e os dez pedidos', { moldura: false });
  tresCartoes(s, 8.4, 4.3, 3.4, 1.32, 1.18, [['No começo', 'os quatro cartões em Disponível', 'FaPlay', C.accent3], ['No pedido 6', 'os papéis trocam', 'FaExchangeAlt', C.accent2]], 18);
  destaqueFinal(s, 'A resposta é “aceito” ou “recusado”. Se recusar, diga o motivo.', 6.1, 0.78, 24);
  s.addNotes('2 min para combinar. As regras são lidas uma vez, em voz alta. Em trio, só um lê os pedidos. Demonstre com o pedido 1, Comece "Resgatar o gato": "onde está o cartão?" Em Disponível. "Pode começar?" Pode. O cartão vai para Em andamento.');

  s = novo('ATIVIDADE', DN);
  s.addText('Os dez pedidos', { placeholder: 'title' });
  passos(s, ['Virem um pedido por vez, na ordem', 'Olhem onde o cartão está. Leiam a regra. Respondam', 'Todos anotam na tabela do caderno'], 0.6, 1.5, 12.1, 0.8, 0.95, 22);
  tabela(s, [['Nº', 'O pedido', 'Aceito?', 'Para onde foi, ou o motivo'], ['1', 'Comece “Resgatar o gato”', 'aceito', 'foi para Em andamento'], ['2', 'Termine “Abrir o portão”', '?', '?']], 0.6, 4.45, 12.1, [0.9, 4.6, 1.8, 4.8], { tam: 20, rowH: 0.42, negritoCol0: true });
  destaqueFinal(s, 'O lugar existe? E a hora é essa?', 5.95, 0.85, 30);
  s.addNotes('9 min nos pedidos e 4 min de conversa. RESPOSTAS (não projetar). Recusados: 4 e 8, porque o lugar não existe ("Quase pronta" e "Cancelada"); 2 e 6, porque a hora está errada. Aceitos: 1, 3, 5, 7, 9 e 10. O 10 só quer contar: uma missão em andamento. No fim: gato e portão em Concluída, mapa em Em andamento, dragão em Disponível. O 9 é igual ao 2: o que mudou foi o lugar do cartão. Se alguém disser que Cancelada deveria existir, está certo: quem decide a lista é o dono do quadro.');

  s = novo('CONTEUDO', DN);
  s.addText('Lista aberta ou lista fechada?', { placeholder: 'title' });
  await imagem(s, AI('lista_aberta_e_fechada.png'), 0.6, 1.35, 12.1, 4.3, 'À esquerda, um texto, que aceita Gol, gol, goleiro e Batata. À direita, a lista fechada de posições, que só aceita Gol, Defesa, Meio e Ataque', { moldura: false });
  destaqueFinal(s, 'Na lista fechada, só existe o que está escrito nela.', 5.85, 0.95, 30);
  s.addNotes('4 min. O quadro de papel é uma lista fechada: três lugares, e só três. Peça exemplos: os naipes do baralho, os dias da semana, as cores do semáforo, os tamanhos de camiseta. E o que não é lista fechada? O nome de uma pessoa, o título de uma música. Em C#, a lista fechada se chama enumeração: enum.');

  s = novo('CONTEUDO', DN);
  s.addText('Do quadro para o código', { placeholder: 'title' });
  await imagem(s, AI('quadro_e_codigo.png'), 0.6, 1.25, 7.9, 4.6, 'O quadro com três colunas, cada uma com um cartão, e uma seta de cada coluna para um valor da lista: Disponivel, EmAndamento, Concluida', { moldura: false });
  tresCartoes(s, 8.7, 4.0, 1.5, 2.05, 1.85, [['Não está na lista', 'o Visual Studio avisa antes de executar', 'FaListUl', C.accent4], ['A hora está errada', 'a ficha recusa, com o motivo', 'FaClock', C.accent2]], 19);
  destaqueFinal(s, 'Na dinâmica: que pedidos foram de cada tipo?', 6.0, 0.85, 28);
  s.addNotes('3 min. Volte aos pedidos 4 e 2. "Quase pronta" (4) não está na lista: com a lista fechada, esse engano nem começa a executar. Terminar o que ninguém começou (2): o lugar existe, mas a hora está errada, e quem recusa é a ficha, com o programa andando. São as duas metades da aula.');

  // ===== E4 (16 a 25)
  const LI = 'A lista fechada no código';
  pres.addSection({ title: LI });
  s = novo('CONTEUDO', LI);
  s.addText('As partes da lista', { placeholder: 'title' });
  await imagem(s, AI('partes_da_lista.png'), 0.6, 1.3, 12.1, 4.35, 'A lista PosicaoEmCampo: a palavra enum e o nome da lista; um valor por linha, com vírgula; o último vai sem vírgula', { moldura: false });
  destaqueFinal(s, 'Vírgula entre os valores. Sem aspas, sem acento e sem espaço.', 5.85, 0.95, 28);
  s.addNotes('E4 · 34 min · slides 16 a 25: exposição 7 min e AT03 27 min. 3 min aqui. Leia: "existe uma lista chamada PosicaoEmCampo; nela, só há quatro valores". O nome fica no singular: cada pessoa tem UMA posição. A turma vai querer pôr ponto e vírgula: aponte a vírgula. A vírgula depois do último também é aceita.');

  s = novo('CONTEUDO', LI);
  s.addText('Onde a lista entra', { placeholder: 'title' });
  lado(s, 'O nome da lista é o tipo do dado, no lugar de string:', 1.35);
  codigo(s, ['public PosicaoEmCampo Posicao { get; private set; }'], 0.6, 1.85, 12.1, 0.8, 21, 'middle');
  lado(s, 'Para escolher: o nome da lista, um ponto e o valor:', 2.85);
  codigo(s, ['Jogador ana = new Jogador("Ana", 1, PosicaoEmCampo.Gol);'], 0.6, 3.35, 12.1, 0.8, 21, 'middle');
  lado(s, 'Para perguntar, igual:', 4.35);
  codigo(s, ['if (time[i].Posicao == PosicaoEmCampo.Gol)'], 0.6, 4.85, 12.1, 0.8, 21, 'middle');
  destaqueFinal(s, 'Digite o ponto e escolha. Assim não há como errar a letra.', 5.95, 0.85, 27);
  s.addNotes('2 min. Compare com int e string: o tipo diz o que cabe no dado. Em Posicao, agora só cabe um dos quatro valores. Lembre: propriedade com private set é da Aula 3 e não muda.');

  s = novo('CONTEUDO', LI);
  s.addText('O nome no código, o texto na tela', { placeholder: 'title' });
  codigo(s, semMargem(trecho(CF('Exemplo_CopoDeAcai'), '    public int CalcularMl', '    }')), 0.6, 1.3, 6.6, 4.5, 12.2, 'middle');
  consoleTela(s, TELA('Exemplo_CopoDeAcai'), 7.5, 1.3, 5.2, 1.5, 17);
  tresCartoes(s, 7.5, 5.2, 3.05, 1.42, 1.28, [['Medio', 'sem acento: é o nome no código', 'FaCode', C.accent1], ['500 ml', 'é o que o cliente entende', 'FaIceCream', C.accent3]], 18.5);
  destaqueFinal(s, 'Um método olha a lista e responde o que a pessoa precisa ler.', 6.0, 0.85, 27);
  s.addNotes('2 min. Projeto Exemplo_CopoDeAcai: três tamanhos, e só três. A primeira linha da tela é Console.WriteLine(rita.Tamanho): sai Medio, sem acento, porque é o nome escrito no código. No quadro de missões e na oficina, o método se chama DescreverStatus e responde "Em andamento", com espaço, ou "Concluída", com acento.');

  aberturaAtividade(LI, { n: 3, titulo: 'A lista fechada', formato: 'AT03 · individual, junto com o docente · 27 min', icone: 'FaLaptopCode',
    ensinado: ['Escrever uma lista fechada', 'Trocar o tipo de um dado', 'Usar os erros como lista de tarefas'], ferramenta: ['Visual Studio', 'O projeto AT03_ListaFechada'],
    esperado: ['Executar quando o passo pedir', 'Não se assustar com os erros: corrigir um por vez', 'Escolher o valor depois do ponto'], conduzir: 'escreva junto, no projetor. Só avance quando a maioria tiver a tela do passo.',
    notas: 'AT03 · 27 min · slides 19 a 25. Tempo dos passos: 3, 8, 9, 4 e 3. Solução: AT03_ListaFechada_solucao.' });

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 1 — Piore de propósito', { placeholder: 'title' });
  lado(s, 'Depois das quatro fichas, escreva:', 1.4);
  codigo(s, ['bia.MudarPosicao("Batata");'], 0.6, 1.95, 12.1, 0.95, 26, 'middle');
  consoleTela(s, TELA('AT03_passo1'), 0.6, 3.15, 12.1, 2.05, 19);
  destaqueFinal(s, 'O Visual Studio reclamou?', 5.5, 1.2, 34);
  s.addNotes('3 min. Não reclamou. A Bia joga na posição Batata, e o Caio continua fora da conta. É a última vez que isso funciona.');

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 2 — Escreva a lista', { placeholder: 'title' });
  codigo(s, ['enum PosicaoEmCampo', '{', '    Gol,', '    Defesa,', '    Meio,', '    Ataque', '}'], 0.6, 1.4, 5.2, 3.1, 20, 'middle');
  linhas2(s, 6.1, 1.4, 6.6, [['Onde', 'acima de class Jogador', C.accent1], ['Na propriedade', 'string vira PosicaoEmCampo', C.accent2], ['No construtor', 'string vira PosicaoEmCampo', C.accent2], ['No MudarPosicao', 'string vira PosicaoEmCampo', C.accent2]], 0.68, 0.8, 18);
  destaqueFinal(s, 'Quantos erros apareceram? Calma: é o que a gente quer.', 4.85, 0.85, 27);
  destaqueFinal(s, 'O Visual Studio achou todos os lugares que usavam texto.', 5.9, 0.85, 26);
  s.addNotes('8 min. RESPOSTA (não projetar): seis erros. Cinco são CS1503, "não é possível converter de string para PosicaoEmCampo": os quatro new e o MudarPosicao. Um é CS0019, no if: não dá para comparar a lista com um texto. Diga antes que vão aparecer. Quem vê erros DENTRO da classe (CS0029) trocou só a propriedade: faltam o construtor e o método. Se a lista ficou no começo do arquivo: CS8803.');

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 3 — Escolha da lista', { placeholder: 'title' });
  codigo(s, ['Jogador ana = new Jogador("Ana", 1, PosicaoEmCampo.Gol);'], 0.6, 1.4, 12.1, 0.8, 21, 'middle');
  passos(s, ['Troque cada texto por um valor da lista', 'Troque também a pergunta do if. Sem aspas', 'A Bia vai para o Meio. O Caio joga no Gol'], 0.6, 2.45, 6.6, 0.95, 1.12, 19);
  consoleTela(s, TELA('AT03_passo3'), 7.5, 2.45, 5.2, 3.2, 22);
  destaqueFinal(s, 'A conta bateu. Por que ninguém mais escreve “gol” com letra minúscula?', 6.0, 0.85, 24);
  s.addNotes('9 min. Digite PosicaoEmCampo e pare no ponto: as quatro opções aparecem. Peça para escolher com as setas e o Tab, em vez de digitar. A cada linha corrigida, um erro some. Resposta da pergunta: gol, em minúscula, não está na lista; o Visual Studio avisa antes de executar.');

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 4 — Ataque a lista', { placeholder: 'title' });
  await imagem(s, AI('vs_fora_da_lista.png'), 0.6, 1.35, 12.1, 3.75, 'Visual Studio: a linha bia.MudarPosicao(PosicaoEmCampo.Batata) marcada em vermelho e, na Lista de Erros, o CS0117: PosicaoEmCampo não contém uma definição para Batata', { esquerda: true, topo: true });
  destaqueFinal(s, 'O erro apareceu antes ou depois de executar?', 5.35, 0.75, 28);
  destaqueFinal(s, 'Volte para Meio e siga.', 6.22, 0.65, 23);
  s.addNotes('4 min. Tela real do Visual Studio 2026 (25/12/2026). Antes de executar. O código é CS0117: a lista não tem esse valor. Compare com o passo 1: a mesma "Batata", agora barrada. É melhor descobrir aqui do que na fábrica.');

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 5 — Uma posição nova', { placeholder: 'title' });
  linhas(s, 1.5, 1.05, 1.2, [['O campeonato', 'criou a posição Lateral', C.accent2], ['Na lista', 'escreva o valor novo. Cuidado com a vírgula', C.accent1], ['No programa', 'mude a Bia para ele', C.accent3]], { tam: 23, tamT: 23 });
  consoleTela(s, DE('AT03_passo5_lateral', '4 - Bia', 1), 0.6, 5.15, 5.6, 0.85, 22);
  txt(s, 'E na classe, quantas linhas mudaram?', { x: 6.6, y: 5.15, w: 6.1, h: 0.85, fontSize: 25, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('3 min. RESPOSTA (não projetar): na classe, nenhuma. O valor novo entra num lugar só: a lista. Se a posição fosse um texto conferido com if, cada lugar da conferência teria de mudar.');

  s = novo('CONTEUDO', LI);
  s.addText('Leia o erro antes de chamar', { placeholder: 'title' });
  tabela(s, [['O que você escreveu', 'O que aparece', 'O que fazer'], ['Gol; na lista', '"," esperado', 'trocar por vírgula'], ['"Gol" na lista', 'Identificador esperado', 'tirar as aspas'], ['MudarPosicao(Meio)', 'O nome "Meio" não existe...', 'pôr o nome da lista antes'], ['PosicaoEmCampo.meio', '...não contém uma definição...', 'escrever como está na lista'], ['Posicao == "Gol"', 'O operador "==" não pode...', 'comparar com a lista']], 0.6, 1.45, 12.1, [4.3, 4.4, 3.4], { tam: 19, rowH: 0.68, monoCol: 0 });
  destaqueFinal(s, 'O Visual Studio mostra a linha. Comece sempre pelo primeiro erro.', 5.85, 0.95, 26);
  s.addNotes('Slide de consulta durante a AT03. Todas as situações foram testadas: CS1003, CS1001, CS0103, CS0117 e CS0019. A lista completa está no Material Teórico, seção 15, e no Gabarito, seção 8.');

  s = novo('ESCURO', LI);
  secao(s, 'Intervalo', '15 minutos. Na volta: uma missão terminou sem nunca ter começado.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Veja quem não terminou o passo 3. Deixe abertos, cada um numa janela, os projetos Demonstracao_ShowNumArquivoSo e Exemplo_ShowOrganizado.');

  // ===== E5 (27 a 36)
  const GA = 'A hora certa e as gavetas';
  pres.addSection({ title: GA });
  s = novo('CONTEUDO', GA);
  s.addText('Uma ficha dentro da outra', { placeholder: 'title' });
  await imagem(s, AI('ficha_dentro_da_ficha.png'), 0.6, 1.25, 12.1, 3.55, 'A ficha da missão tem Nome, Heroi e Status. O dado Heroi aponta para a ficha da Lia, que tem Nome e Nivel', { moldura: false });
  codigo(s, ['Console.WriteLine(gato.Heroi.Nome);   // da missão à pessoa, dela ao nome'], 0.6, 4.95, 12.1, 0.75, 18, 'middle');
  destaqueFinal(s, 'A missão não guarda o nome da Lia. Guarda a ficha da Lia.', 5.95, 0.88, 28);
  s.addNotes('E5 · 40 min · slides 27 a 36: três ideias e a demonstração 10 min, AT04 30 min. 3 min aqui. Leia a linha em voz alta, um ponto de cada vez. Se a ficha da Lia mudar, a missão já mostra a mudança: é a mesma ficha, e não uma cópia. O nome técnico dessa ligação chega na Aula 5.');

  s = novo('CONTEUDO', GA);
  s.addText('A hora certa', { placeholder: 'title' });
  caminho(s, 1.45, ['Disponível', 'Em andamento', 'Concluída'], ['Iniciar()', 'Concluir()']);
  lado(s, 'Cada método pergunta: a missão está no lugar de onde a minha seta sai?', 2.65);
  codigo(s, semMargem(trecho(MISSOES, '        if (Status != StatusDaMissao.Disponivel)', '        Status = StatusDaMissao.EmAndamento')), 0.6, 3.2, 12.1, 2.6, 16, 'middle');
  destaqueFinal(s, 'InvalidOperationException: o pedido existe, mas a hora está errada.', 6.02, 0.82, 25);
  s.addNotes('2 min. O sinal != quer dizer "é diferente de" (Aula 6 de Lógica). O trecho é o miolo do Iniciar. Leia: "se o status é diferente de Disponível, recuse". Compare com a ArgumentException da Aula 3: lá, o VALOR não servia (camisa 0); aqui, a HORA não serve. O dado está com private set: ninguém muda o status sem passar por um desses métodos.');

  s = novo('CONTEUDO', GA);
  s.addText('Um arquivo para cada classe', { placeholder: 'title' });
  await imagem(s, AI('gavetas_do_projeto.png'), 0.6, 1.3, 12.1, 4.4, 'O projeto antes, com tudo no Program.cs, e depois, com as pastas Personagens e Missoes e um arquivo para cada classe', { moldura: false });
  destaqueFinal(s, 'O nome do arquivo é o nome da classe. Fica fácil de achar.', 5.85, 0.95, 28);
  s.addNotes('1 min, junto com o próximo. Pergunte: "onde você guarda as meias? E os cadernos?". Num projeto de verdade há centenas de classes: ninguém procura rolando um arquivo só. Também fica mais fácil para duas pessoas trabalharem ao mesmo tempo: cada uma mexe num arquivo (conflitos, da Aula 19 de Lógica, que ainda virá).');

  s = novo('CONTEUDO', GA);
  s.addText('O endereço da classe', { placeholder: 'title' });
  await imagem(s, AI('partes_do_arquivo.png'), 0.6, 1.25, 12.1, 4.5, 'O arquivo Missao.cs: 1, using abre a outra gaveta; 2, namespace é o endereço, projeto ponto pasta; 3, public class, para as outras gavetas enxergarem', { moldura: false });
  destaqueFinal(s, 'Na ementa, chama-se pacote. Em C#, a palavra é namespace.', 5.9, 0.9, 27);
  s.addNotes('1 min. O Visual Studio escreve o namespace sozinho quando a classe é criada dentro da pasta. O using abre a gaveta: fica na primeira linha. O public deixa as outras gavetas enxergarem. Esta é a palavra da ementa: 4.2 Pacotes (PC p. 49).');

  s = novo('CONTEUDO', GA);
  s.addText('Demonstração — O festival', { placeholder: 'title' });
  chip(s, 'Num arquivo só', 0.6, 1.4, 3.0, C.accent4);
  terminal(s, ['Demonstracao_ShowNumArquivoSo', '└── Program.cs        90 linhas', '', '    Onde está a classe Show?'], 0.6, 1.95, 5.95, 2.45, 16);
  chip(s, 'Cada classe na sua gaveta', 6.75, 1.4, 3.6, C.accent3);
  terminal(s, ['Exemplo_ShowOrganizado', '├── Program.cs        19 linhas', '├── Bandas', '│   └── Banda.cs', '└── Shows', '    ├── Show.cs', '    └── StatusDoShow.cs'], 6.75, 1.95, 5.95, 2.45, 16);
  consoleTela(s, TELA('Exemplo_ShowOrganizado'), 0.6, 4.6, 12.1, 1.35, 19);
  destaqueFinal(s, 'A tela é a mesma. O que mudou para quem vai consertar o programa?', 6.12, 0.75, 24);
  s.addNotes('3 min. Só o docente faz, com os dois projetos já abertos. No primeiro: "onde está a classe Show?". Role até achar. No segundo, o nome do arquivo responde. Execute os dois: a tela é igual. Se sobrar um minuto, apague a primeira linha do Program.cs organizado, mostre o CS0246 e desfaça com Ctrl + Z.');

  aberturaAtividade(GA, { n: 4, titulo: 'O quadro, no código e nas gavetas', formato: 'AT04 · individual, junto com o docente · 30 min', icone: 'FaFolderOpen',
    ensinado: ['Recusar fora de hora', 'Criar pasta e classe no Visual Studio', 'Usar namespace, using e public'], ferramenta: ['Visual Studio', 'O projeto AT04_QuadroDeMissoes'],
    esperado: ['Escrever a recusa do Concluir olhando o Iniciar', 'Fazer a primeira gaveta junto', 'Fazer a segunda gaveta sozinho'], conduzir: 'uma classe de cada vez. Executar depois de cada arquivo.',
    notas: 'AT04 · 30 min: Parte A 5, Parte B 9, Parte C 16 (primeira gaveta 8, segunda 8). Solução: AT04_QuadroDeMissoes_solucao. A Parte C é o ensaio da oficina: anote quem fez a segunda gaveta sem ajuda.' });

  s = novo('ATIVIDADE', GA);
  s.addText('Parte A — Ache o absurdo', { placeholder: 'title' });
  consoleTela(s, TELA('AT04_QuadroDeMissoes'), 0.6, 1.5, 12.1, 1.65, 24);
  passos(s, ['Que missão foi concluída sem nunca começar? Que linha fez isso?', 'O Iniciar confere onde a missão está. E o Concluir?', 'O que quadro[i].Heroi.Nome mostra? Por que tem dois pontos?'], 0.6, 3.45, 12.1, 0.72, 0.85, 21);
  destaqueFinal(s, 'No papel, o seu grupo recusou esse pedido. Qual era?', 6.08, 0.8, 26);
  s.addNotes('5 min. RESPOSTAS (não projetar). 1: Abrir o portão; a linha portao.Concluir();. 2: o Concluir não confere nada. 3: o nome de quem faz a missão; o primeiro ponto vai da missão à pessoa, o segundo vai da pessoa ao nome. O pedido da dinâmica é o 2.');

  s = novo('ATIVIDADE', GA);
  s.addText('Parte B — A hora certa', { placeholder: 'title' });
  lado(s, 'O modelo está no Iniciar. No Concluir, a sua mensagem fica assim:', 1.35);
  consoleTela(s, [RECUSA('AT04_parteB_recusa')], 0.6, 1.9, 12.1, 0.85, 17.5);
  passos(s, ['Escreva o if antes da linha que muda o status', 'Execute: o programa para no seu throw. Shift + F5', 'O Theo ainda não começou: apague a linha que concluía o portão'], 0.6, 3.0, 12.1, 0.72, 0.85, 21);
  consoleTela(s, TELA('AT04_parteB'), 0.6, 5.6, 12.1, 1.25, 17);
  s.addNotes('9 min. RESPOSTA (não projetar): if (Status != StatusDaMissao.EmAndamento) { throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para concluir uma missão Em andamento."); }. Quem escreve == no lugar de != vê: ' + RECUSA('ERRO_igual_no_lugar_do_diferente') + ' Peça para ler em voz alta. Quem muda o status antes de perguntar recusa toda missão. O texto com acento mora no DescreverStatus.');

  s = novo('ATIVIDADE', GA);
  s.addText('Parte C — A primeira gaveta, juntos', { placeholder: 'title' });
  passos(s, ['Botão direito no projeto: Adicionar > Nova Pasta. Personagens', 'Botão direito na pasta: Adicionar > Classe... Personagem.cs', 'Recorte a classe do Program.cs. Cole no lugar da vazia', 'Escreva public antes de class', 'Leia o erro do Program.cs'], 0.6, 1.35, 6.3, 0.8, 0.92, 16.5);
  await imagem(s, AI('vs_falta_o_using.png'), 7.1, 1.35, 5.6, 2.1, 'Visual Studio: as linhas com Personagem sublinhadas em vermelho e, na Lista de Erros, o CS0246, que pergunta se está faltando uma diretiva using', { esquerda: true, topo: true });
  tresCartoes(s, 7.1, 5.6, 3.6, 1.18, 1.05, [['Não estragou', 'a classe só mudou de gaveta', 'FaSmile', C.accent3], ['Falta abrir', 'a própria mensagem dá a dica', 'FaFolderOpen', C.accent2]], 18);
  codigo(s, ['using AT04_QuadroDeMissoes.Personagens;'], 0.6, 6.05, 12.1, 0.8, 22, 'middle');
  s.addNotes('8 min, passo a passo, no projetor. A tela é real (25/12/2026), de um momento um pouco diferente: nela, a gaveta Missoes já está aberta e falta a Personagens. O erro é o mesmo, CS0246. O using vai na primeira linha do Program.cs. Erros comuns: colar dentro da classe vazia (CS0542); copiar em vez de recortar; clicar na solução, e não no projeto; escrever o nome da classe no using. Se o arquivo novo vier com internal class, troque por public. Os menus não foram clicados na conferência deste material: teste no laboratório antes (PEN-05).');

  s = novo('ATIVIDADE', GA);
  s.addText('Parte C — A segunda gaveta é sua', { placeholder: 'title' });
  await imagem(s, AI('vs_gavetas.png'), 0.6, 1.35, 7.4, 2.05, 'Visual Studio: o arquivo StatusDaMissao.cs, com namespace e public enum, e o Gerenciador de Soluções com as pastas Missoes e Personagens', { esquerda: true, topo: true });
  tresCartoes(s, 8.3, 4.4, 1.35, 1.06, 0.95, [['Pasta Missoes', 'StatusDaMissao.cs e Missao.cs', 'FaFolderOpen', C.accent1], ['Na lista', 'troque class por enum', 'FaListUl', C.accent2]], 17);
  tabela(s, [['Confira', ''], ['A lista começa com public enum, e a classe, com public class', ''], ['O Program.cs abre as duas gavetas com using', ''], ['O Missao.cs também tem um using. Qual?', ''], ['No Program.cs não sobrou nenhuma classe e nenhuma lista', '']], 0.6, 3.65, 12.1, [11.1, 1.0], { tam: 19, rowH: 0.45 });
  destaqueFinal(s, 'A tela é igual à da Parte B?', 6.12, 0.75, 27);
  s.addNotes('8 min. RESPOSTA (não projetar): o Missao.cs precisa de using AT04_QuadroDeMissoes.Personagens; porque a missão guarda uma pessoa. A lista não precisa: está na mesma gaveta da missão. Acessibilidade inconsistente (CS0051 e CS0053) quer dizer que faltou um public, ou que a classe foi copiada e ficou também no Program.cs. Anote quem fez sem ajuda.');

  // ===== E6 (37 a 48)
  const OF = 'A ordem de serviço';
  pres.addSection({ title: OF });
  s = novo('CONTEUDO', OF);
  s.addText('Quem trocou a correia da PRENSA-05?', { placeholder: 'title' });
  await imagem(s, FOLHA('planilha_ordens.png'), 0.6, 1.4, 12.1, 2.4, 'Planilha: ordem 101, PRENSA-02, Trocar o sensor de temperatura, Concluída, Carla Dias; ordem 102, PRENSA-05, Trocar a correia do motor, Concluída, sem técnico; ordem 103, PRENSA-08, Lubrificar as guias, Aberta, sem técnico');
  tresAoLado(s, 4.05, 1.4, [['Concluída', 'sem dizer quem fez', 'FaQuestion', C.accent4], ['Reaberta', 'para refazer a conferência', 'FaRedo', C.accent2], ['“Isso não pode”', 'disse o supervisor', 'FaHandPaper', C.accent1]], 18.5);
  destaqueFinal(s, 'Como o programa novo impede essa história?', 5.75, 1.05, 30);
  s.addNotes('E6 · 78 min · slides 37 a 48: introdução 5 min e AT05 73 min. 2 min aqui. É a falha contada na BE-SA1 (seção 9). Na planilha, qualquer pessoa escreve "Concluída" na célula. Dados fictícios.');

  s = novo('CONTEUDO', OF);
  s.addText('O caminho da ordem', { placeholder: 'title' });
  await imagem(s, AI('caminho_do_status.png'), 0.6, 1.4, 12.1, 3.6, 'O caminho da ordem de serviço: de Aberta, com Iniciar(tecnico), para Em andamento; com Concluir, para Concluída. Pular direto de Aberta para Concluída é recusado, fora de hora', { moldura: false });
  destaqueFinal(s, 'Para começar, é preciso dizer quem vai fazer.', 5.45, 1.2, 32);
  s.addNotes('2 min. É o caminho do quadro de missões, com uma novidade: o Iniciar pede o nome do técnico. Pergunte: "por onde a ordem 102 passou, na planilha?". Pelo atalho vermelho.');

  s = novo('CONTEUDO', OF);
  s.addText('É o mesmo caminho do treino', { placeholder: 'title' });
  tabela(s, [['No treino', 'Na oficina'], ['A posição de quem joga', 'O status da máquina e o da ordem'], ['A missão guarda a pessoa', 'A ordem guarda a máquina'], ['Só conclui uma missão Em andamento', 'Só conclui uma ordem Em andamento'], ['Pastas Personagens e Missoes', 'Pastas Maquinas e Ordens']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 23, rowH: 0.78 });
  destaqueFinal(s, 'Se travar, abra a sua AT04 ou o Exemplo_ShowOrganizado ao lado.', 5.65, 1.0, 26);
  s.addNotes('1 min. Deixe o Exemplo_ShowOrganizado aberto no projetor durante o desafio. A forma é igual; só muda o assunto.');

  aberturaAtividade(OF, { n: 5, titulo: 'A ordem de serviço', formato: 'AT05 · desafio da SA1, individual · 73 min', icone: 'FaIndustry',
    ensinado: ['Criar a segunda classe do cadastro', 'Proteger o caminho do status', 'Organizar o próprio projeto'], ferramenta: ['O seu SA1_CadastroDaOficina', 'Visual Studio e Terminal', 'GitHub, só no envio'],
    esperado: ['Duas pastas e quatro arquivos novos', 'Cinco casos anotados', 'Três commits e o envio'], conduzir: 'uma parte de cada vez. Quem ainda está na Parte B aos 30 minutos vai para a AT07.',
    notas: 'AT05 · 73 min: A 6, B 14, C 13, D 24, E 16. Confira V1 a V6 no computador do aluno (Critérios, seção 3). Solução: SA1_CadastroDaOficina_aula04.' });

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A — Da planilha para a ficha', { placeholder: 'title' });
  tabela(s, [['Coluna da planilha', 'Nome na classe', 'Tipo'], ['Ordem', 'Numero', '?'], ['Máquina', 'Maquina', '?'], ['Serviço', 'Servico', '?'], ['Status', 'Status', '?'], ['Técnico', 'Tecnico', '?']], 0.6, 1.45, 12.1, [4.4, 4.4, 3.3], { tam: 22, rowH: 0.6, monoCol: 1 });
  destaqueFinal(s, 'Na coluna da máquina: guardar o nome ou a ficha? Por quê?', 5.35, 0.75, 27);
  destaqueFinal(s, 'Número, texto, uma lista ou outra ficha?', 6.22, 0.65, 23);
  s.addNotes('6 min, no papel. RESPOSTAS (não projetar). Numero: int. Maquina: Maquina, a classe. Servico: string. Status: StatusDaOrdem, a lista. Tecnico: string. A ficha é melhor: com ela, a ordem chega ao limite, ao ano e ao status da prensa; e o nome não pode ser digitado errado. Os valores do status: Aberta, Em andamento, Concluída. A regra que impede a história da 102: só começa com o nome do técnico, e só conclui depois de começar.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B — O status da máquina vira lista', { placeholder: 'title' });
  passos(s, ['Acima da classe, a lista StatusDaMaquina: Operando e EmManutencao', 'Troque o tipo do Status e as três linhas que gravam nele', 'Troque a pergunta do if, no programa', 'Escreva o DescreverStatus e use na linha da tabela'], 0.6, 1.4, 12.1, 0.72, 0.84, 21);
  consoleTela(s, DE('AT05_parteB', 'PRENSA-08', 2), 0.6, 4.85, 12.1, 1.0, 18.5);
  terminal(s, ['PS ...> git add .', 'PS ...> git commit -m "Maquina: o status agora é uma lista fechada"'], 0.6, 6.0, 12.1, 0.85, 15);
  s.addNotes('14 min. A tela não pode mudar: é a da Aula 3. Se aparecer EmManutencao, o programa mostra o Status, e não o DescreverStatus. As três linhas que gravam estão no construtor, no EnviarParaManutencao e no VoltarAOperar. É o primeiro commit do dia. RESPOSTA só no Gabarito, seção 5.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C — A primeira gaveta da oficina', { placeholder: 'title' });
  terminal(s, ['SA1_CadastroDaOficina', '├── Program.cs', '└── Maquinas', '    ├── Maquina.cs', '    └── StatusDaMaquina.cs'], 0.6, 1.45, 5.6, 2.5, 18);
  tresCartoes(s, 6.5, 6.2, 1.45, 1.3, 1.18, [['Recorte inteira', 'da palavra class até a última chave dela', 'FaCut', C.accent2], ['Abra a gaveta', 'qual é a linha do using?', 'FaFolderOpen', C.accent1]], 19);
  linhas2(s, 0.6, 4.2, 12.1, [['Execute', 'a tela é a mesma', C.accent3]], 0.75, 0.9, 22);
  terminal(s, ['PS ...> git add .', 'PS ...> git commit -m "Maquina e StatusDaMaquina em arquivos próprios, na pasta Maquinas"'], 0.6, 5.2, 12.1, 0.9, 15);
  destaqueFinal(s, 'O ponto do git add . leva a pasta nova junto.', 6.25, 0.62, 21);
  s.addNotes('13 min. É a AT04 de novo. RESPOSTA (não projetar): using SA1_CadastroDaOficina.Maquinas;. A classe Maquina tem uma constante no começo: recortar tudo. Sem o ponto no git add, a pasta nova fica de fora: no git status, ela aparece em Untracked files.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D — A classe OrdemDeServico', { placeholder: 'title' });
  tabela(s, [['Parte', 'O que faz', 'O que recusa'], ['Construtor', 'Nasce Aberta, com o técnico em branco', '—'], ['Iniciar(string tecnico)', 'Guarda o técnico e passa para Em andamento', 'Se não está Aberta. Se o técnico veio em branco'], ['Concluir()', 'Passa para Concluída', 'Se não está Em andamento'], ['DescreverStatus()', 'Responde o texto com acento', '—']], 0.6, 1.4, 12.1, [4.0, 4.2, 3.9], { tam: 18, rowH: 0.68, monoCol: 0 });
  tresAoLado(s, 5.15, 0.95, [['A gaveta', 'Ordens, com 2 arquivos', 'FaFolderOpen', C.accent1], ['A lista', 'StatusDaOrdem', 'FaListUl', C.accent2], ['A classe', 'cinco dados trancados', 'FaIdCard', C.accent3]], 15);
  destaqueFinal(s, 'Primeiro confere. Depois muda.', 6.25, 0.65, 24);
  s.addNotes('24 min, com o próximo slide. RESPOSTA só no Gabarito, seção 5. O OrdemDeServico.cs precisa de um using: a ordem guarda uma máquina, que mora em Maquinas. Dois avisos diferentes: InvalidOperationException para a hora errada, ArgumentException para o técnico em branco. Quem usar o mesmo para os dois também atende.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D — As três ordens na tela', { placeholder: 'title' });
  passos(s, ['Abra o arquivo AT05_BlocoDasOrdens.txt e copie tudo', 'Cole no fim do Program.cs', 'Abra a gaveta Ordens, na primeira linha, e execute'], 0.6, 1.4, 12.1, 0.72, 0.84, 22);
  consoleTela(s, DE('AT05_parteD', 'ORDENS DE SERVIÇO'), 0.6, 3.98, 12.1, 2.05, 17.5);
  destaqueFinal(s, 'Por que a coluna do técnico da ordem 103 está vazia?', 6.2, 0.68, 24);
  s.addNotes('O bloco vai pronto porque o trabalho do dia é a classe, e não o alinhamento da tabela. O arquivo está em Codigo_Fonte e abre no Bloco de Notas. Resposta: ninguém pegou o serviço ainda; ela está Aberta. A ordem 102 foi reaberta pelo supervisor e agora tem um técnico: Davi Reis.');

  s = novo('ATIVIDADE', OF);
  s.addText('A sua tabela de testes continua', { placeholder: 'title' });
  tabela(s, [['Caso', 'O que tentar', 'Espero', 'Aconteceu'],
    ['10', 'ordem103.Status = StatusDaOrdem.Concluida;', '', ''], ['11', 'ordem103.Concluir();', '', ''],
    ['12', 'ordem103.Iniciar("");', '', ''], ['13', 'ordem101.Iniciar("Davi Reis");', '', ''], ['14', 'ordem103.Iniciar("Carla Dias");', '', '']], 0.6, 1.4, 12.1, [0.9, 6.5, 1.7, 3.0], { tam: 18, rowH: 0.58, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Escreva cada linha depois de ordem102.Iniciar("Davi Reis"); e apague em seguida.', 5.15, 0.75, 22);
  destaqueFinal(s, 'Que casos contam a história da ordem 102?', 6.08, 0.78, 26);
  s.addNotes('RESPOSTAS (não projetar). 10: não compila (CS0272). 11: ' + RECUSA('AT05_caso11_concluir_aberta') + ' 12: ' + RECUSA('AT05_caso12_sem_tecnico') + ' 13: ' + RECUSA('AT05_caso13_iniciar_concluida') + ' 14: aceita; a 103 fica Em andamento, com Carla Dias. A história da 102: casos 11 e 12; o 10 também vale, porque é o atalho. Primeiro a previsão, depois o teste. A tabela é guardada com a da Aula 3 para a entrega, na Aula 6.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte E — Grave e envie', { placeholder: 'title' });
  const log = GIT.filter((g) => g.comando.startsWith('git log --oneline')).pop();
  terminal(s, ['PS ...> git add .', 'PS ...> git commit -m "OrdemDeServico com status em lista fechada e técnico obrigatório"', 'PS ...> git log --oneline'].concat(log.saida.split('\n').slice(0, 3), ['...', 'PS ...> git push']), 0.6, 1.45, 12.1, 2.5, 15);
  passos(s, ['Confira que a tela é a da Parte D antes do commit', 'No log, os três commits de hoje', 'No site, atualize a página: a pasta Ordens apareceu? E a marca Private?'], 0.6, 4.15, 12.1, 0.62, 0.72, 20);
  destaqueFinal(s, 'Sem internet? Os commits bastam. O envio fica para a próxima aula.', 6.3, 0.58, 20);
  s.addNotes('16 min, com os testes e a conferência. Respostas reais do Git 2.51.2; os códigos mudam em cada computador. É o ciclo de todo dia: Guia do Git, seção 23. Quem ainda não fez o primeiro envio usa as seções 21 e 22. O envio deste projeto foi testado com um repositório no próprio computador.');

  s = novo('ATIVIDADE', OF);
  s.addText('Confira antes de chamar', { placeholder: 'title' });
  tabela(s, [['', 'Eu tenho...'], ['V1', 'a tabela da Parte A, e sei por que a ordem guarda a ficha da máquina'], ['V2', 'dois status em lista fechada, e o texto com acento só no DescreverStatus'], ['V3', 'uma ordem que nasce Aberta, exige o técnico e não pula etapas'], ['V4', 'os casos 10 a 14 testados e a tela final igual à da Parte D'], ['V5', 'duas pastas, um arquivo para cada classe e cada lista'], ['V6', 'os três commits de hoje e o envio ao GitHub (ou o envio combinado)']], 0.6, 1.4, 12.1, [1.0, 11.1], { tam: 20, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Terminou antes? Atividade 6: a Lia em dois lugares.', 5.95, 0.85, 24);
  s.addNotes('Cerca de 2 min por aluno; comece por quem terminou antes. Peça um caso ao vivo: o 11. Quem parou na Parte C já mostrou o status em lista fechada; a Parte D é a primeira coisa da Aula 5. Observe também o código limpo (Critérios, seção 5), sem nível. Enquanto isso, veja a BE-NP1a de quem já terminou.');

  // ===== E7 (49 a 52)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Quem fez o serviço?', { placeholder: 'title' });
  emLinha(s, 1.4, 3.05, [['A PRENSA-02 travou de novo', 'A ordem 101 diz: Carla Dias. Dá para perguntar', 'FaCogs', C.accent1], ['O Davi fez o serviço', 'mas escreveu o nome da Carla', 'FaUserEdit', C.accent4], ['O programa aceita', 'Há um nome. Ele não sabe de quem é a mão', 'FaCheck', C.accent5]], { tam: 18.5, tamT: 21 });
  destaqueFinal(s, 'Quem pode se machucar com um nome falso?', 4.7, 0.95, 29);
  destaqueFinal(s, 'O programa garante que há um nome. A verdade depende das pessoas.', 5.85, 1.0, 26);
  s.addNotes('E7 · 18 min · slides 49 a 52. Conversa de 6 min (Educação para o Trabalho: Cidadania e Ética; Saúde e Segurança do Trabalho, PC p. 28). Saber quem fez, o quê e quando se chama rastreabilidade: está no padrão de desempenho 1.2.3 (PC p. 14). Não julgue as respostas: peça para dizerem para quem o nome serve. Pessoas fictícias.');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.45, 0.92, 1.06, [['A lista fechada', 'Só existe o que está escrito nela', C.accent1], ['O texto na tela', 'Quem responde é um método', C.accent2], ['A hora errada', 'O valor serve, mas agora não', C.accent4], ['A ficha na ficha', 'A ordem guarda a máquina', C.accent3], ['A gaveta', 'Um arquivo para cada classe', C.accent1]], { tam: 22, tamT: 23 });
  s.addNotes('3 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com a pergunta do começo: "a PRENSA-08 ainda some da conta?". Não: "Em manutencao", sem til, não está na lista.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei escrever uma lista fechada e escolher um valor dela.', '', '', ''], ['2. Sei guardar uma ficha dentro da outra e chegar aos dados dela.', '', '', ''], ['3. Sei recusar um pedido fora de hora e dizer o motivo.', '', '', ''], ['4. Sei levar uma classe para um arquivo próprio, numa pasta, e abrir com using.', '', '', ''], ['5. Minha OrdemDeServico passou nos casos 10 a 14, com os commits gravados.', '', '', '']], 0.6, 1.45, 12.1, [8.2, 1.3, 1.3, 1.3], { tam: 19, rowH: 0.7 });
  destaqueFinal(s, 'Verde: faço sozinho. Amarelo: com ajuda. Vermelho: ainda não.', 6.0, 0.8, 22);
  s.addNotes('4 min, individual, no caderno. Recolha as folhas e conte os vermelhos de cada frase. A Aula 5 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  secao(s, 'E se desse para ver tudo numa página?', 'Aula 5: o diagrama de classes. Traga o projeto e o desenho da atividade para casa.', 'FaProjectDiagram', '5 min. O cadastro já tem duas classes, duas listas e duas pastas: para entender, é preciso abrir quatro arquivos. Na Aula 5, a turma desenha tudo no draw.io. Peça para anotar o que trazer: o projeto e o desenho da BE-NP1a. Pergunte, sem expor ninguém, quem ainda precisa de computador e confirme o horário combinado.');

  await b.salvar();
}

// Linhas curtas, com título e texto, numa largura escolhida.
function linhas2(s, x, y, w, itens, h, passo, tam) {
  itens.forEach((it, i) => {
    const yy = y + i * passo;
    cartao(s, x, yy, w, h, { line: it[2] });
    txt(s, [{ text: it[0] + ': ', options: { bold: true, color: it[2] } }, { text: it[1] }], { x: x + 0.25, y: yy, w: w - 0.4, h, fontSize: tam, valign: 'middle' });
  });
}

montar().catch((e) => { console.error(e); process.exit(1); });
