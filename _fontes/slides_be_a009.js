// Gera a apresentação da Aula 9 de BE (BE-A009): 07_Programacao_Backend/Aula_009/Apresentacao.pptx
// Uso: node slides_be_a009.js
// Empresa, pessoas e dados fictícios. As telas do Visual Studio e do draw.io são reais (25/12/2026) e as do console e do Git são das execuções (codigo_be_a009.py).
// As respostas das atividades e o código da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_009');
const EXECUCOES = path.join(__dirname, 'build', 'be_a009', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a009_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 9: polimorfismo e interface', assunto: 'Programação Back-End — BE-A009',
  rodape: 'BE · Aula 9 — Polimorfismo e interface · Empresa, pessoas e dados são fictícios',
  tipos: ['List', 'Personagem', 'Guerreiro', 'Mago', 'Arqueiro', 'Curandeiro', 'IAtingivel', 'Barril', 'Porta', 'Jogador', 'Goleiro', 'Zagueiro', 'Atacante', 'IRecarregavel', 'Celular', 'Patinete', 'Controle', 'Equipamento', 'Prensa', 'Torno', 'IInspecionavel', 'QuadroDeFerramentas', 'Skatista'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, ler, trecho, AI, FOLHA, TELA } = b;
const GAB = (...p) => ler(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', ...p));
const FONTE = (...p) => ler(path.join(AULA, 'Codigo_Fonte', ...p));
const recuo = (l) => { const n = Math.min(...l.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return l.map((x) => x.slice(n)); };
const classe = (l) => recuo(l.slice(l.findIndex((x) => /^ {4}public (abstract )?class/.test(x)), l.findLastIndex((x) => x === '}')));
const rotulo = (s, t, x, y, w, cor) => txt(s, t, { x, y, w, h: 0.42, fontSize: 19, bold: true, color: cor || C.text2, valign: 'middle' });
const PROG = (...p) => ler(path.join(__dirname, 'build', 'be_a009', 'programas', ...p));
// Um método inteiro, da linha que contém o texto até a chave que fecha, sem o recuo da classe.
const metodo = (l, texto) => { const i = l.findIndex((x) => x.includes(texto)); const r = l[i].match(/^ */)[0]; return recuo(l.slice(i, i + l.slice(i).findIndex((x) => x === r + '}') + 1)); };

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 7)
  const FI = 'A arqueira que faz magia';
  pres.addSection({ title: FI });
  s = novo('ESCURO', FI);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 9', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O mesmo pedido, respostas diferentes', { placeholder: 'title' });
  s.addText('“Ataquem!” O guerreiro usa a espada, o mago usa o fogo. Quem pede precisa saber quem é quem?', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Uma oficina, muitos equipamentos', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaBullhorn', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 22 min · slides 1 a 7. Boas-vindas. Terceira aula da SA2. Duas frases para repetir o dia todo: "quem pede não precisa saber quem responde" e "é um ou sabe?".');

  s = novo('CONTEUDO', FI);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'A fila de if', 'Papel e Visual Studio'],
    ['2', 'O mesmo pedido', 'Cartas, em grupos de quatro'],
    ['3', 'Todos atacam, cada um do seu jeito', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'A sala do barril', 'Placas, em dupla, e Visual Studio'],
    ['5', 'Façam a sua inspeção', 'Em dupla: o projeto da oficina e o GitHub'],
    ['', 'Fechamento', 'A atividade para casa e o semáforo']], 0.6, 1.4, 12.1, [0.8, 6.0, 5.3], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, com a capa. E1 22 + E2 20 + E3 43 + E4 32 + E5 85 + E6 23 = 225 min letivos. O intervalo de 15 min fica fora da soma. As duplas continuam as mesmas.');

  s = novo('CONTEUDO', FI);
  s.addText('O semáforo da última aula', { placeholder: 'title' });
  linhas(s, 1.5, 1.2, 1.42, [['“É um”', 'Todo mago é um guerreiro? Por que não?', C.accent1], ['As duas peças', 'O que vem depois do nome da classe? E do construtor?', C.accent2], ['abstract', 'Dá para fazer new Equipamento? Isso é bom ou ruim?', C.accent3]], { tam: 23, tamT: 25, wT: 3.3 });
  destaqueFinal(s, 'O diagrama da última aula ainda está aberto? Levante a mão.', 5.95, 0.9, 27);
  s.addNotes('3 min. Faça só a pergunta da frase que teve mais vermelhos na Aula 8. RESPOSTAS (não projetar): não, os dois são personagens; dois-pontos e o nome da base, depois base(...) no construtor; não dá, e é bom: um equipamento que não é de tipo nenhum não existe. Anote no quadro quem tem o diagrama para terminar: ele não trava a aula, o arquivo de hoje já traz as caixas dele.');

  aberturaAtividade(FI, { n: 1, titulo: 'A fila de if', formato: 'AT01 · individual · 15 min', icone: 'FaCode',
    ensinado: ['Ler uma fila de if', 'Prever a resposta de cada um', 'Descobrir o que a fila esconde'], ferramenta: ['Papel, por 7 minutos', 'Depois, Visual Studio', 'Projeto AT01_AFilaDeIf'],
    esperado: ['A tabela pronta antes de executar', 'Achar quem foi esquecido', 'Contar em quantos métodos mexer'], conduzir: 'não vale nota. Passe pelas mesas sem corrigir. Não deixe consertar com mais um else if.',
    notas: 'AT01, 15 min: papel 7, tela 4, conversa 4. Diagnóstica (MSEP p. 125).' });

  s = novo('ATIVIDADE', FI);
  s.addText('Leia sem executar', { placeholder: 'title' });
  const FILA = FONTE('AT01_AFilaDeIf', 'Personagens', 'Personagem.cs');
  codigo(s, metodo(FILA, 'string Atacar()'), 0.6, 1.35, 5.95, 4.55, 14.5, 'middle');
  codigo(s, metodo(FILA, 'string Defender()'), 6.75, 1.35, 5.95, 3.3, 14.5, 'middle');
  destaqueFinal2(s, 'O que a Nina responde?', 6.75, 4.85, 5.95, 1.05, 28);
  destaqueFinal(s, 'Bruna é guerreira. Milo é mago. Nina é arqueira. Preencha a tabela.', 6.15, 0.75, 25);
  s.addNotes('7 min, em silêncio. RESPOSTAS (não projetar): Bruna: golpe de espada, levanta o escudo. Milo: bola de fogo, cria uma barreira de magia. Nina: flecha certeira, cria uma barreira de magia. O erro mais comum é inventar uma defesa de arqueira: "onde está escrito isso?".');

  s = novo('ATIVIDADE', FI);
  s.addText('Agora na tela', { placeholder: 'title' });
  passos(s, ['Abra o projeto AT01_AFilaDeIf e execute', 'Compare com a sua previsão. Corrija com outra cor', 'O que está estranho? O programa avisou alguém?', 'Vai chegar a curandeira. E se o jogo tiver dez ações?'], 0.6, 1.45, 12.1, 0.84, 1.0, 24);
  destaqueFinal(s, 'Não conserte ainda. Daqui a pouco, a fila some inteira.', 5.65, 1.1, 29);
  s.addNotes('4 min de tela e 4 de conversa. RESPOSTAS (não projetar): a Nina, arqueira, cria uma barreira de magia: caiu no else do Defender. O programa não avisou ninguém. Dois métodos para mexer; com dez ações, dez. Quem deveria saber como o arqueiro se defende é o próprio Arqueiro. Conte as mãos e use a tabela dos Critérios, seção 3. Quem quiser pôr mais um else if: "e quando chegar a curandeira?".');

  s = novo('CONTEUDO', FI);
  s.addText('Cada ação tem a sua fila', { placeholder: 'title' });
  await imagem(s, AI('fila_de_if.png'), 0.6, 1.3, 12.1, 4.45, 'As filas de Atacar e de Defender. No Defender, o arqueiro caiu no else e cria uma barreira de magia', { moldura: false });
  destaqueFinal(s, 'E se cada um soubesse a sua resposta?', 5.95, 0.9, 31);
  s.addNotes('2 min. Só agora mostre o esquecido em vermelho. Conte com o dedo: uma fila para cada ação. Não responda à última pergunta: ela é o assunto do dia.');

  // ===== E2 (8 a 14)
  const MP = 'O mesmo pedido';
  pres.addSection({ title: MP });
  aberturaAtividade(MP, { n: 2, titulo: 'O mesmo pedido', formato: 'AT02 · grupos de quatro, com cartas · 14 min', icone: 'FaUsers',
    ensinado: ['Um pedido serve para todos', 'Cada um responde do seu jeito', 'Quem pede não precisa saber quem é'], ferramenta: ['Oito cartas por grupo', 'Caderno, AT02', 'Sem computador'],
    esperado: ['Uma frase curta por rodada', 'Não dizer qual é o papel', 'Perceber que o pedido não mudou'], conduzir: 'fale cada pedido uma vez só, para a sala toda. Na terceira rodada, a carta em branco tem que entrar.',
    notas: 'E2 · 20 min · slides 8 a 14. AT02, 14 min: cartas 2, três rodadas 8, fechamento 4. Dinâmica de grupo (MSEP p. 121).' });

  s = novo('ATIVIDADE', MP);
  s.addText('Pegue uma carta e não mostre', { placeholder: 'title' });
  await imagem(s, FOLHA('cartas_at02.png'), 0.6, 1.35, 5.6, 4.0, 'As oito cartas da atividade: sete papéis e uma em branco');
  passos(s, ['Eu faço um pedido só, para todo mundo', 'Responda em uma frase, sem dizer quem você é', 'Leia a frase. O grupo adivinha', 'Rodada nova, carta nova'], 6.5, 1.35, 6.2, 0.86, 1.05, 21);
  destaqueFinal(s, 'A carta em branco: invente um papel. Ela entra na rodada 3.', 5.85, 0.95, 27);
  s.addNotes('Parte dos 2 min. As cartas que sobram ficam no monte. Quem não sabe o que uma bombeira faz primeiro: "o que você faria, se fosse?".');

  s = novo('ATIVIDADE', MP);
  s.addText('Os três pedidos', { placeholder: 'title' });
  linhas(s, 1.45, 1.25, 1.5, [['Rodada 1', 'Comece o trabalho!', C.accent1], ['Rodada 2', 'Se proteja!', C.accent2], ['Rodada 3', 'Comemore!', C.accent3]], { tam: 34, tamT: 25, wT: 3.0 });
  destaqueFinal(s, 'Trinta segundos para escrever. Depois, um lê e o grupo adivinha.', 6.0, 0.85, 25);
  s.addNotes('8 min: cerca de 2 min e 40 s por rodada. Fale o pedido uma vez só, com voz de técnico. Não explique para cada um. Confira se a carta em branco entrou na terceira.');

  s = novo('ATIVIDADE', MP);
  s.addText('O pedido mudou?', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.4, 1.5, 1.35, [['Quem pediu', 'precisou saber quem era quem?', 'FaBullhorn', C.accent1], ['A carta inventada', 'entrou um papel que nem existia. O pedido mudou? E o que mudou?', 'FaMagic', C.accent2], ['A AT01', 'o que está diferente no jeito de pedir?', 'FaCode', C.accent4]], 23);
  destaqueFinal(s, 'Escreva as três respostas. Depois, a gente conversa.', 5.95, 0.85, 27);
  s.addNotes('4 min. RESPOSTAS (não projetar): não precisou; o pedido não mudou, só entrou mais uma resposta; na AT01, o programa pergunta "quem é você?" antes de cada resposta, e aqui ninguém perguntou. A do meio vale a aula.');

  s = novo('CONTEUDO', MP);
  s.addText('Isso tem nome: polimorfismo', { placeholder: 'title' });
  await imagem(s, AI('mesmo_pedido.png'), 0.6, 1.3, 12.1, 4.3, 'O pedido Ataquem chega a Bruna, Milo, Nina e Lia, e cada um responde do seu jeito', { moldura: false });
  destaqueFinal(s, 'Um pedido só. Muitas formas de responder.', 5.85, 0.95, 32);
  s.addNotes('2 min. Escreva a palavra no quadro uma vez e siga. A ideia já está na mesa deles: foi o que o grupo fez com as cartas.');

  s = novo('CONTEUDO', MP);
  s.addText('O treino do time', { placeholder: 'title' });
  codigo(s, trecho(FONTE('Exemplo_TreinoDoTime', 'Program.cs'), 'List<Jogador> time', '}'), 0.6, 1.3, 12.1, 3.7, 15, 'middle');
  consoleTela(s, TELA('Exemplo_TreinoDoTime'), 0.6, 5.12, 6.4, 1.78, 14);
  destaqueFinal2(s, 'Onde o programa pergunta a posição?', 7.2, 5.12, 5.5, 1.78, 26);
  s.addNotes('Demonstração, 4 min com o próximo slide. Abra o Exemplo_TreinoDoTime no Visual Studio e execute. RESPOSTA (não projetar): em lugar nenhum. O foreach só pede: treine.');

  s = novo('CONTEUDO', MP);
  s.addText('Alguém prometeu, alguém respondeu', { placeholder: 'title' });
  await imagem(s, AI('diagrama_treino.png'), 0.6, 1.3, 12.1, 4.45, 'Jogador, abstrata, com o método Treinar em itálico; Goleiro, Zagueiro e Atacante, cada um com o seu Treinar', { moldura: false });
  destaqueFinal(s, 'Jogador promete: todo jogador treina. Cada um diz como.', 5.95, 0.9, 28);
  s.addNotes('Mostre Jogador.cs e Goleiro.cs lado a lado no Visual Studio, sem explicar as palavras abstract e override: elas são da AT03. No diagrama, o Treinar da base está em itálico: é a promessa.');

  // ===== E3 (15 a 24)
  const TA = 'Todos atacam';
  pres.addSection({ title: TA });
  aberturaAtividade(TA, { n: 3, titulo: 'Todos atacam, cada um do seu jeito', formato: 'AT03 · individual, junto com o docente · 40 min', icone: 'FaCode',
    ensinado: ['Prometer na base: abstract', 'Responder na derivada: override', 'Incluir um tipo sem mexer no resto'], ferramenta: ['Visual Studio', 'Projeto AT03_TodosAtacam', 'A Lista de Erros'],
    esperado: ['Ler os erros como tarefas', 'O ataque do arqueiro sem ajuda', 'Dizer que o foreach não mudou'], conduzir: 'primeiro a promessa, depois as respostas. Conte quantos escrevem o ataque do arqueiro sozinhos.',
    notas: 'E3 · 43 min · slides 15 a 23. AT03, 40 min: promessa 10, respostas 14, tipo novo 8, quebrar 5, virtual 3. Mais 3 min de conversa no slide 20.' });

  s = novo('ATIVIDADE', TA);
  s.addText('Passos 1 e 2: peça e prometa', { placeholder: 'title' });
  rotulo(s, 'Passo 1: no foreach, peça o ataque', 0.6, 1.3, 12.1);
  codigo(s, ['Console.WriteLine($"- {personagem.Nome}: {personagem.Atacar()}");'], 0.6, 1.8, 12.1, 0.85, 19, 'middle');
  destaqueFinal(s, 'Não compila. Quem não sabe atacar?', 2.85, 0.85, 29);
  rotulo(s, 'Passo 2: no fim da classe Personagem, prometa', 0.6, 4.0, 12.1);
  codigo(s, ['public abstract string Atacar();'], 0.6, 4.5, 12.1, 0.85, 21, 'middle');
  tresAoLado(s, 5.6, 1.2, [['abstract', 'é a promessa', 'FaHandshake', C.accent2], ['; no fim', 'sem chaves', 'FaTimes', C.accent4], ['A base', 'não sabe como', 'FaQuestion', C.accent1]], 20);
  s.addNotes('10 min com o próximo slide. RESPOSTA do passo 1 (não projetar): o Personagem (CS1061). "Mas o guerreiro sabe?" Ainda não. E o foreach só enxerga o que a base promete. ERROS: pôs chaves (CS0500); esqueceu o ponto e vírgula (CS1002).');

  s = novo('ATIVIDADE', TA);
  s.addText('Isto é erro ou lista de tarefas?', { placeholder: 'title' });
  await imagem(s, AI('vs_tres_devem.png'), 0.6, 1.3, 12.1, 4.6, 'O Visual Studio com o Guerreiro sublinhado e três erros CS0534: Arqueiro, Guerreiro e Mago');
  destaqueFinal(s, 'Quantos estão devendo uma resposta? Quem são?', 6.1, 0.8, 28);
  s.addNotes('Pare aqui. São três nomes: Arqueiro, Guerreiro e Mago. Cada resposta escrita apaga uma linha da lista. Compare com a AT01: lá, o arqueiro foi esquecido, e ninguém avisou. Captura real de 25/12/2026.');

  s = novo('ATIVIDADE', TA);
  s.addText('Passo 3: o guerreiro responde', { placeholder: 'title' });
  rotulo(s, 'A Personagem prometeu', 0.6, 1.3, 12.1);
  codigo(s, ['public abstract string Atacar();'], 0.6, 1.78, 12.1, 0.8, 21, 'middle');
  rotulo(s, 'No fim da classe Guerreiro, a resposta', 0.6, 2.75, 12.1);
  codigo(s, metodo(GAB('AT03_TodosAtacam_solucao', 'Personagens', 'Guerreiro.cs'), 'string Atacar()'), 0.6, 3.23, 12.1, 1.75, 21, 'middle');
  tresAoLado(s, 5.15, 0.95, [['O nome', 'é o mesmo', 'FaEquals', C.accent1], ['A palavra', 'é override', 'FaReply', C.accent2], ['Agora', 'tem chaves', 'FaCode', C.accent3]], 19);
  destaqueFinal(s, 'Escreva e execute. Quantos erros sobraram?', 6.25, 0.68, 27);
  s.addNotes('14 min com o próximo slide. O guerreiro, juntos. Compare as duas linhas: só mudam a palavra e as chaves. RESPOSTA (não projetar): sobraram dois. ERROS: CS0115, o nome ficou diferente do prometido; CS0508, trocou string por void.');

  s = novo('ATIVIDADE', TA);
  s.addText('Passos 4 e 5: o mago e o arqueiro', { placeholder: 'title' });
  tresAoLado(s, 1.4, 1.75, [['O mago, com você', 'antes do return, ele gasta mana', 'FaMagic', C.accent1], ['O arqueiro, sozinho', 'ele também gasta alguma coisa', 'FaBullseye', C.accent2], ['Os dois', 'uma promessa, um override', 'FaCheckDouble', C.accent3]], 20);
  consoleTela(s, TELA('AT03_TodosAtacam_solucao').slice(0, 4), 0.6, 3.4, 12.1, 2.3, 22);
  destaqueFinal(s, 'Quantos if perguntam o tipo do personagem?', 5.95, 0.9, 30);
  s.addNotes('NÃO AJUDE NO ARQUEIRO NOS PRIMEIROS 4 MINUTOS e conte quantos conseguem. RESPOSTAS (não projetar): o mago chama LancarMagia(); o arqueiro, Atirar(); nenhum if. Solução em Gabaritos/Codigo/AT03_TodosAtacam_solucao.');

  s = novo('CONTEUDO', TA);
  s.addText('Quem escolhe a resposta é o objeto', { placeholder: 'title' });
  await imagem(s, AI('quem_escolhe.png'), 0.6, 1.3, 12.1, 4.55, 'A variável é um Personagem e diz o que dá para pedir. O objeto é um Mago e diz como fazer', { moldura: false });
  destaqueFinal(s, 'O Milo nasceu com new Mago. Ele é mago em qualquer lista.', 6.05, 0.8, 27);
  s.addNotes('3 min de conversa, entre o passo 5 e o 6. "A variável é um Personagem. Como o programa sabe que é a bola de fogo?" A variável diz o que dá para pedir. O objeto diz como fazer.');

  s = novo('ATIVIDADE', TA);
  s.addText('Passo 6: chegou a curandeira', { placeholder: 'title' });
  passos(s, ['Escreva a classe Curandeiro, com as duas peças', 'A Lia não tem dado novo', 'Ela não ataca: cura. É a resposta dela', 'Crie a Lia no programa e ponha no grupo'], 0.6, 1.4, 12.1, 0.75, 0.9, 23);
  consoleTela(s, TELA('AT03_TodosAtacam_solucao').slice(4, 5), 0.6, 5.05, 12.1, 0.8, 21);
  destaqueFinal(s, 'Que linhas do foreach você mudou? E da Personagem?', 6.1, 0.8, 28);
  s.addNotes('8 min. RESPOSTA (não projetar): nenhuma. Espere a turma dizer: é o ponto alto da atividade. Entrou um tipo que nem existia, e o que já funcionava não foi tocado. ERRO comum: esquecer o construtor com base(nome) (CS7036).');

  s = novo('ATIVIDADE', TA);
  s.addText('Passos 7 e 8: quebre de propósito', { placeholder: 'title' });
  passos(s, ['No Guerreiro, apague só a palavra override. Execute', 'Leia o aviso amarelo até o fim'], 0.6, 1.35, 12.1, 0.75, 0.9, 24);
  codigo(s, ['warning CS0114: "Guerreiro.Atacar()" oculta o membro herdado', '"Personagem.Atacar()". Para que o membro atual substitua essa', 'implementação, adicione a palavra-chave ________.'], 0.6, 3.25, 12.1, 1.35, 18, 'middle');
  tresAoLado(s, 4.8, 1.1, [['Na AT01', 'esquecer era fácil', 'FaBellSlash', C.accent4], ['Na AT03', 'dá para esquecer?', 'FaQuestion', C.accent1], ['Quem avisa?', 'escreva o nome', 'FaBell', C.accent3]], 20);
  destaqueFinal(s, 'Ponha a palavra de volta e execute.', 6.15, 0.75, 27);
  s.addNotes('5 min. O aviso continua com uma frase sobre a palavra new; deixe passar. RESPOSTAS (não projetar): a palavra é override; na AT03 não dá para esquecer, porque o programa não compila; quem avisa é o compilador, com o CS0534.');

  s = novo('CONTEUDO', TA);
  s.addText('virtual: a resposta padrão', { placeholder: 'title' });
  rotulo(s, 'Na Personagem', 0.6, 1.25, 6.4);
  codigo(s, metodo(PROG('AT03_com_defesa', 'Personagens', 'Personagem.cs'), 'string Defender()'), 0.6, 1.7, 6.6, 1.65, 17, 'middle');
  rotulo(s, 'No Guerreiro', 0.6, 3.45, 6.4);
  codigo(s, metodo(PROG('AT03_com_defesa', 'Personagens', 'Guerreiro.cs'), 'string Defender()'), 0.6, 3.9, 6.6, 1.95, 17, 'middle');
  consoleTela(s, TELA('AT03_com_defesa'), 7.4, 1.7, 5.3, 2.3, 15);
  tresCartoes(s, 7.4, 5.3, 4.15, 0.9, 0.8, [['abstract', 'obriga', 'FaExclamation', C.accent4], ['virtual', 'deixa escolher', 'FaHandPointer', C.accent3]], 17);
  destaqueFinal(s, 'Quem não responde usa a resposta da base.', 6.1, 0.8, 28);
  s.addNotes('3 min, só você digita. Na Personagem, o Defender com virtual e a resposta padrão. No Guerreiro, o override. Execute: só a Bruna responde diferente. Na oficina não haverá virtual: ninguém pode ficar sem inspeção.');

  s = novo('ESCURO', TA);
  secao(s, 'Intervalo', 'Quinze minutos. Salve o seu projeto antes de sair.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Enquanto isso: distribua as placas É UM e SABE, um par por dupla, e abra o Exemplo_NaTomada no computador do projetor.');

  // ===== E4 (25 a 33)
  const SB = 'A sala do barril';
  pres.addSection({ title: SB });
  aberturaAtividade(SB, { n: 4, titulo: 'A sala do barril', formato: 'AT04 · dupla com placas, depois individual · 28 min', icone: 'FaBomb',
    ensinado: ['Família ou habilidade?', 'Escrever um contrato: interface', 'Assinar e cumprir'], ferramenta: ['Placas É UM e SABE', 'Visual Studio', 'O seu projeto da AT03'],
    esperado: ['Decidir com a frase', 'Ler o que falta no contrato', 'A classe Porta sem ajuda'], conduzir: 'chame a dupla que levantou uma placa diferente. No barril, primeiro assinar vazio e ler os erros.',
    notas: 'E4 · 32 min · slides 25 a 33. AT04, 28 min: Parte A 6 (placas), Parte B 22 (código). Mais 4 min nos slides 32 e 33.' });

  s = novo('ATIVIDADE', SB);
  s.addText('Parte A: o que junta os dois?', { placeholder: 'title' });
  tabela(s, [['', 'Os dois', '', 'Os dois'],
    ['1', 'O guerreiro e o mago', '4', 'O pato e o avião'],
    ['2', 'O celular e o violão', '5', 'A prensa e o torno'],
    ['3', 'O gato e o cachorro', '6', 'A prensa e o quadro de ferramentas']], 0.6, 1.4, 12.1, [0.7, 4.7, 0.8, 5.9], { tam: 24, rowH: 0.72, negritoCol0: true });
  emLinhaDuas(s, 4.5, 1.35, [['É UM', 'são da mesma família', 'FaSitemap', C.accent2], ['SABE', 'só têm a mesma habilidade', 'FaHandshake', C.accent3]]);
  destaqueFinal(s, 'No “já”, levantem a placa. Complete: “os dois são…” ou “os dois sabem…”.', 6.1, 0.8, 23);
  s.addNotes('6 min com o próximo slide: cerca de 45 segundos por par. Leia o par, conte 10 segundos e diga "já!". RESPOSTAS (não projetar): É UM: 1 (personagem), 3 (animal) e 5 (equipamento). SABE: 2 (tocar música), 4 (voar) e 6 (passar por inspeção). No par 6 vem o silêncio: guarde, é a Parte B da AT05.');

  s = novo('CONTEUDO', SB);
  s.addText('Família ou habilidade?', { placeholder: 'title' });
  await imagem(s, AI('familia_ou_habilidade.png'), 0.6, 1.25, 12.1, 4.85, 'É UM junta a mesma família e pede classe base. SABE junta a mesma habilidade e pede interface', { moldura: false });
  destaqueFinal(s, 'É um? Classe base. Só sabe fazer? Interface.', 6.2, 0.72, 29);
  s.addNotes('Feche a Parte A aqui. O barril leva dano, como o guerreiro. Mas ele não é um personagem.');

  s = novo('CONTEUDO', SB);
  s.addText('A interface é um contrato', { placeholder: 'title' });
  await imagem(s, AI('contrato.png'), 0.6, 1.3, 12.1, 4.65, 'O contrato IAtingivel pede o Nome e o ReceberDano; Personagem, Barril e Porta assinam', { moldura: false });
  destaqueFinal(s, 'O contrato diz o que é preciso. Quem assina diz como.', 6.1, 0.8, 28);
  s.addNotes('1 min. O I no começo do nome é de interface. Quem assina se compromete a ter tudo o que está na lista.');

  s = novo('ATIVIDADE', SB);
  s.addText('Parte B: escreva o contrato', { placeholder: 'title' });
  codigo(s, classeOuInterface(GAB('AT04_SalaDoBarril_solucao', 'Cenario', 'IAtingivel.cs')), 0.6, 1.35, 7.0, 2.1, 19, 'middle');
  tresCartoes(s, 7.85, 4.85, 1.35, 1.1, 1.0, [['Pasta Cenario', 'Adicionar > Classe', 'FaFolderPlus', C.accent1], ['Troque', 'class por interface', 'FaPencilAlt', C.accent2]], 17);
  rotulo(s, 'O personagem assina', 0.6, 3.65, 12.1);
  codigo(s, ['using AT03_TodosAtacam.Cenario;          // no alto', 'public abstract class Personagem : IAtingivel'], 0.6, 4.12, 12.1, 1.2, 19, 'middle');
  destaqueFinal(s, 'Execute. A tela mudou? Por que o C# não reclamou?', 5.6, 1.1, 29);
  s.addNotes('6 min. Itens 1 a 3. RESPOSTAS (não projetar): 1) se o Barril herdasse de Personagem, o C# ia cobrar o Atacar; 3) a tela não mudou, e o C# não reclamou porque a Personagem já tinha o Nome e o ReceberDano. No contrato não há public nem chaves nos métodos.');

  s = novo('ATIVIDADE', SB);
  s.addText('O barril assina, mas não cumpre', { placeholder: 'title' });
  await imagem(s, AI('vs_contrato_vazio.png'), 0.6, 1.3, 12.1, 3.85, 'O Visual Studio com a classe Barril vazia, IAtingivel sublinhado e dois erros CS0535');
  tresAoLado(s, 5.3, 0.95, [['Nome', 'e Estado: textos', 'FaTag', C.accent1], ['Nasce', '“inteiro”', 'FaBox', C.accent3], ['Com dano', '“em pedaços”', 'FaBomb', C.accent4]], 19);
  destaqueFinal(s, 'O que falta? Agora, cumpra o contrato. Sem override.', 6.4, 0.6, 25);
  s.addNotes('8 min. Itens 4 e 5. Primeiro, a classe vazia: dois erros, um para cada item do contrato. Depois, escrevem os dados, o construtor e o método, com public. RESPOSTA (não projetar): faltam o Nome e o ReceberDano. POR QUE SEM OVERRIDE: não há resposta da base para trocar. Captura real de 25/12/2026.');

  s = novo('ATIVIDADE', SB);
  s.addText('A explosão, e a porta com você', { placeholder: 'title' });
  consoleTela(s, trecho(TELA('AT04_SalaDoBarril_solucao'), 'A BOLA DE FOGO', 'Porta do castelo: '), 0.6, 1.35, 6.9, 3.95, 18);
  passos(s, ['Digite a explosão do caderno', 'A lista é de IAtingivel', 'Sozinho: a classe Porta', 'Nasce “trancada”. Com dano, “arrombada”'], 7.75, 1.35, 4.95, 0.88, 1.02, 19);
  destaqueFinal(s, 'Dentro do foreach da sala, dá para mostrar alvo.Vida? Por quê?', 5.6, 1.1, 27);
  s.addNotes('8 min. Itens 6 a 8. NÃO AJUDE NA PORTA NOS PRIMEIROS 3 MINUTOS: conte quantos conseguem. RESPOSTA (não projetar): não dá (CS1061). A lista só enxerga o que está no contrato, e o barril não tem vida. ERROS: esqueceu de assinar (CS1503, no Add); faltou o using da pasta Cenario (CS0246).');

  s = novo('CONTEUDO', SB);
  s.addText('Classe abstrata ou interface?', { placeholder: 'title' });
  tabela(s, [['', 'Classe abstrata', 'Interface'],
    ['A frase', 'todo ___ é um ___', '___ sabe ___'],
    ['O que junta', 'a mesma família', 'a mesma habilidade'],
    ['O que entrega pronto', 'dados, construtor e métodos', 'nada: só a lista do que é preciso ter'],
    ['Quantas por classe', 'uma', 'quantas precisar'],
    ['Na derivada', 'override', 'public, sem override']], 0.6, 1.4, 12.1, [3.4, 4.1, 4.6], { tam: 21, rowH: 0.72, negritoCol0: true });
  destaqueFinal(s, 'As duas dizem: quem não responder não compila.', 6.0, 0.85, 28);
  s.addNotes('2 min. Uma frase para cada lado. Se perguntarem se a classe pode ter as duas: pode, a base vem primeiro, e as interfaces, depois da vírgula (Gabarito, seção 9).');

  s = novo('CONTEUDO', SB);
  s.addText('Na tomada', { placeholder: 'title' });
  await imagem(s, AI('diagrama_tomada.png'), 0.6, 1.3, 7.4, 3.6, 'IRecarregavel, com a linha tracejada e o triângulo vazio; Celular, Patinete e Controle assinam', { moldura: false });
  codigo(s, classeOuInterface(FONTE('Exemplo_NaTomada', 'Aparelhos', 'IRecarregavel.cs')).map((l) => l.replace(/ +\/\/.*/, '')), 8.2, 1.3, 4.5, 1.75, 15, 'middle');
  consoleTela(s, TELA('Exemplo_NaTomada'), 8.2, 3.25, 4.5, 1.65, 12.5);
  destaqueFinal(s, 'Eles são parentes? O que os três sabem fazer?', 5.2, 0.8, 29);
  destaqueFinal(s, 'No diagrama, a linha do contrato é tracejada.', 6.2, 0.7, 26);
  s.addNotes('2 min. Execute o Exemplo_NaTomada. RESPOSTA (não projetar): não são parentes; os três sabem recarregar. "O controle nem tem Bateria. Quebrou o contrato?" Não: o contrato só pede o nome e os minutos.');

  // ===== E5 (34 a 49)
  const IN = 'Façam a sua inspeção';
  pres.addSection({ title: IN });
  s = novo('ESCURO', IN);
  secao(s, '“Quero um relatório só”', 'O supervisor quer ver, de manhã, tudo o que passa por inspeção: prensas, tornos e o quadro de ferramentas.', 'FaClipboardList', 'E5 · 85 min · slides 34 a 49. 3 min com o próximo slide. Situação-problema (MSEP p. 116), empresa fictícia. "Cada um se confere de um jeito. Vamos pôr um if para cada tipo?"');

  s = novo('CONTEUDO', IN);
  s.addText('A terceira de seis aulas', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa2.png'), 0.6, 1.25, 12.1, 4.8, 'As seis aulas da SA2, com a de hoje em destaque: cada um responde à inspeção', { moldura: false });
  destaqueFinal(s, 'Hoje: um pedido só, e cada um responde do seu jeito.', 6.15, 0.72, 27);
  s.addNotes('Parte dos 3 min. Leia só os títulos. Na Aula 12, a dupla recebe um equipamento surpresa: hoje ela prepara o programa para isso. Não prometa datas (PEN-01).');

  s = novo('CONTEUDO', IN);
  s.addText('Do treino para a oficina', { placeholder: 'title' });
  tabela(s, [['', 'No jogo', 'Na oficina'],
    ['O pedido', 'Atacar', 'Inspecionar'],
    ['Quem promete', 'Personagem', 'Equipamento'],
    ['Quem responde', 'Guerreiro, Mago, Arqueiro', 'Prensa e Torno'],
    ['Quem não é da família', 'o barril e a porta', '?'],
    ['O contrato', 'IAtingivel', '?']], 0.6, 1.4, 12.1, [3.9, 4.4, 3.8], { tam: 23, rowH: 0.7, negritoCol0: true, destaque: [4, 5] });
  destaqueFinal(s, 'As duas últimas são da Parte B. Quem já tem um palpite?', 5.95, 0.9, 28);
  s.addNotes('2 min. A turma completa a coluna da oficina antes de você ler. RESPOSTAS (não projetar): o quadro de ferramentas e o IInspecionavel. Peça para deixar a AT03 e a AT04 abertas ao lado.');

  s = novo('CONTEUDO', IN);
  s.addText('Apagar código também é programar', { placeholder: 'title' });
  emLinha(s, 1.45, 2.95, [['Escreva', 'primeiro, o relatório novo', 'FaPencilAlt', C.accent1], ['Compare', 'ele mostra tudo o que o antigo mostrava?', 'FaBalanceScale', C.accent2], ['Apague', 'só então, as tabelas antigas', 'FaEraser', C.accent4]], { tam: 22, tamT: 28 });
  destaqueFinal(s, 'Vocês vão apagar duas tabelas que fizeram na última aula.', 4.65, 1.0, 29);
  destaqueFinal(s, 'Está tudo no Git. Nada se perde.', 5.95, 0.9, 28);
  s.addNotes('2 min. As tabelas PRENSAS e TORNOS não foram perda de tempo: elas mostraram o problema. A ordem importa: quem apaga primeiro fica sem ter com o que comparar. Nos Critérios, o fato novo da ficha da dupla é este: como conversaram antes de apagar o que uma das pessoas escreveu.');

  s = novo('CONTEUDO', IN);
  s.addText('Os papéis invertem de novo', { placeholder: 'title' });
  tabela(s, [['', 'Digita', 'Enquanto isso, a outra pessoa'],
    ['Pessoa 1', 'Parte A: um pedido só\nParte D: o diagrama', 'lê o caderno, confere e pergunta'],
    ['Pessoa 2', 'Parte B: o quadro de ferramentas\nParte C: a segunda medida', 'lê o caderno, confere e pergunta']], 0.6, 1.45, 12.1, [2.0, 5.6, 4.5], { tam: 23, rowH: 1.05, negritoCol0: true });
  tresAoLado(s, 5.0, 1.0, [['Comece', 'com git pull', 'FaDownload', C.accent1], ['Termine', 'com git push', 'FaUpload', C.accent3], ['Avise', '“enviei”', 'FaComment', C.accent2]], 21);
  destaqueFinal(s, 'Cada parte, no computador de quem digita.', 6.25, 0.65, 25);
  s.addNotes('2 min. São duas trocas de computador: da A para a B e da C para a D. Pessoa 1: 38 min de teclado. Pessoa 2: 32. BE-CS03 (PC p. 49). Trio: a terceira pessoa digita a Parte C.');

  aberturaAtividade(IN, { n: 5, titulo: 'Façam a sua inspeção', formato: 'AT05 · em dupla · 76 min', icone: 'FaUserFriends',
    ensinado: ['Trocar perguntas por um pedido só', 'Pôr na lista quem não é da família', 'Provar que o relatório não muda'], ferramenta: ['Visual Studio e draw.io', 'Terminal e GitHub', 'AT05_BlocosParaCopiar.txt'],
    esperado: ['Um Program.cs menor no fim da Parte A', 'Oito linhas em um foreach', 'Os testes, de T1 a T4'], conduzir: 'comece a conferir aos 45 minutos. Pergunte sempre a quem não digitou aquela parte.',
    notas: 'AT05, 76 min: preparação 6, Parte A 24, Parte B 22, Parte C 10, Parte D 14. Quem não tiver a promessa e as duas respostas aos 18 min recebe a AT07. Enquanto circula, anote fatos na ficha da dupla (Critérios, seção 6), sem nível.' });

  s = novo('ATIVIDADE', IN);
  s.addText('Parte A: a promessa da oficina', { placeholder: 'title' });
  passos(s, ['As duas pessoas: git pull. Anotem quantas linhas tem o Program.cs', 'Renomeiem CalcularSituacao para Inspecionar, na Prensa e na Torno', 'Escrevam a promessa no fim da classe Equipamento', 'Executem. Leiam os erros e os avisos. Consertem', 'Façam a tabela INSPEÇÃO DO DIA, com um foreach em equipamentos'], 0.6, 1.4, 12.1, 0.78, 0.92, 22);
  destaqueFinal(s, 'É o “ataquem!” de novo. Deixem a AT03 aberta ao lado.', 6.15, 0.75, 27);
  s.addNotes('Preparação 6 min; Parte A 24 min com o próximo slide. Digita a Pessoa 1. RESPOSTAS (não projetar): public abstract string Inspecionar(); na Equipamento. Aparecem dois erros CS0534 e dois avisos CS0114: falta override na Prensa e na Torno. A tabela nova entra depois da linha do Em manutenção. Renomear: Ctrl + R, Ctrl + R, ou botão direito.');

  s = novo('ATIVIDADE', IN);
  s.addText('Parte A: um relatório só', { placeholder: 'title' });
  passos(s, ['Cada um conta a sua medida', 'Apaguem as tabelas PRENSAS e TORNOS', 'Fiquem com uma lista só: equipamentos', 'Executem e contem as linhas de novo'], 0.6, 1.35, 5.1, 0.86, 1.0, 19.5);
  consoleTela(s, trecho(TELA('AT05_ParteA_X'), 'INSPEÇÃO DO DIA', 'TORNO-02'), 5.9, 1.35, 6.8, 3.85, 15);
  terminal(s, ['PS ...> git commit -m "Cada equipamento faz a sua inspeção"'], 0.6, 5.5, 12.1, 0.7, 18);
  destaqueFinal(s, 'Pessoa 1: git push. Depois, avise: “enviei”.', 6.4, 0.55, 23);
  s.addNotes('A tela é a do cartão X; no Y, a PRENSA-12 vem antes da PRENSA-11. O item 6 é o que mais embaralha: as listas prensas e tornos só existiam para as tabelas. Se a dupla se perder, deixe as três listas e siga. RESPOSTA (não projetar): o nosso Program.cs foi de 166 para 144 linhas. O commit apaga 40 linhas e escreve 24. Solução em Gabaritos/Codigo/Turno_X e Turno_Y.');

  s = novo('ATIVIDADE', IN);
  s.addText('Parte B: o quadro é um equipamento?', { placeholder: 'title' });
  tresAoLado(s, 1.4, 1.6, [['Ele tem ano?', 'e tem status?', 'FaCalendarAlt', C.accent1], ['Vai para', 'a manutenção?', 'FaTools', C.accent4], ['O que ele sabe', 'fazer?', 'FaClipboardCheck', C.accent3]], 21);
  passos(s, ['Pasta Inspecoes: a interface IInspecionavel, com Nome e Inspecionar', 'A Equipamento assina, com o using no alto. Executem', 'O que mais foi preciso escrever na Equipamento?'], 0.6, 3.3, 12.1, 0.72, 0.87, 22);
  terminal(s, ['PS cadastro-da-oficina> git pull'], 0.6, 6.1, 5.9, 0.7, 18);
  destaqueFinal2(s, 'Pessoa 2: primeiro, isto.', 6.8, 6.05, 5.9, 0.8, 24);
  s.addNotes('Parte B, 22 min com os dois próximos slides. Digita a Pessoa 2, no computador dela. RESPOSTAS (não projetar): não é um equipamento: não tem ano, nem status, nem vai para a manutenção; ele sabe passar por inspeção. Nada mais foi preciso escrever na Equipamento: a promessa abstract já cumpre o contrato. Quem quer herdar para ganhar o Nome: "e que ano vocês vão pôr no quadro?".');

  s = novo('ATIVIDADE', IN);
  s.addText('Parte B: o quadro assina o contrato', { placeholder: 'title' });
  tabela(s, [['QuadroDeFerramentas', 'O que é', 'Recusa'],
    ['Nome', 'texto', ''],
    ['Ganchos', 'número: um para cada ferramenta', ''],
    ['Penduradas', 'número: as que estavam no lugar', ''],
    ['O construtor', 'recebe nome e ganchos', 'menos de 1 gancho'],
    ['RegistrarContagem', 'guarda a contagem', 'menos de 0 ou mais que os ganchos'],
    ['Inspecionar', 'responde “INCOMPLETO” ou “Completo”', '']], 0.6, 1.3, 12.1, [3.1, 4.5, 4.5], { tam: 18, rowH: 0.49, negritoCol0: true });
  passos(s, ['QUADRO-01, com 24 ganchos. Contagem de hoje: 22', 'A lista inspecoes, de IInspecionavel: os equipamentos e o quadro'], 0.6, 4.9, 12.1, 0.6, 0.7, 20);
  destaqueFinal(s, 'No foreach da tabela, troquem o tipo e a lista. Entrou a oitava linha?', 6.35, 0.6, 22);
  s.addNotes('É a Porta da AT04 com duas recusas. RESPOSTA (não projetar): List<IInspecionavel> inspecoes; um foreach que copia os equipamentos e um Add para o quadro; foreach (IInspecionavel item in inspecoes). ERROS: "Inspecoes" sublinhado: a pasta e o namespace não têm o mesmo nome; override no quadro (CS0115).');

  s = novo('ATIVIDADE', IN);
  s.addText('Parte B: três testes', { placeholder: 'title' });
  tabela(s, [['', 'A linha', 'O que vocês esperam?'],
    ['T1', 'quadro01.RegistrarContagem(30);', ''],
    ['T2', 'equipamentos.Add(quadro01);', ''],
    ['T3', 'quadro01.EnviarParaManutencao();', '']], 0.6, 1.4, 12.1, [0.9, 7.2, 4.0], { tam: 21, rowH: 0.85, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Um teste que não compila também é resposta.', 5.0, 0.85, 29);
  destaqueFinal(s, 'Depois da linha inspecoes.Add(quadro01); uma por vez. Depois, apaguem.', 6.1, 0.75, 22);
  s.addNotes('RESPOSTAS (não projetar): T1 recusa: "Contagem inválida no QUADRO-01: 30 ferramentas. Use de 0 a 24." T2 não compila (CS1503): o quadro não é um Equipamento. T3 não compila (CS1061): o quadro não vai para a manutenção. O compilador recusou uma ideia errada antes de o programa existir. Fim: commit "O quadro de ferramentas entra na inspeção" e git push.');

  s = novo('ATIVIDADE', IN);
  s.addText('Parte C: a segunda medida', { placeholder: 'title' });
  tabela(s, [['', 'A medida nova', 'O texto da inspeção'],
    ['Prensa', 'vibração, até 7 mm/s', '76 °C (até 80), 4 mm/s (até 7)'],
    ['Torno', 'desgaste da ferramenta, até 80%', '1800 rpm (até 2000), ferramenta 35% gasta (até 80)']], 0.6, 1.35, 12.1, [1.5, 4.4, 6.2], { tam: 19, rowH: 0.62, negritoCol0: true });
  passos(s, ['Colem os três blocos, cada um no seu lugar', 'Mudem o Inspecionar: a medida cresce, e o if ganha uma segunda pergunta (||)', 'Antes de executar: a PRENSA-11 vibra a 9 mm/s. O que vai aparecer?', 'T4: torno01.RegistrarDesgaste(90); depois, apaguem'], 0.6, 3.45, 12.1, 0.6, 0.71, 20);
  destaqueFinal(s, 'Quantas linhas mudaram no foreach? E na Equipamento?', 6.35, 0.62, 25);
  s.addNotes('10 min. Digita a Pessoa 2. Os valores são fictícios. RESPOSTAS (não projetar): a PRENSA-11 passa a ACIMA DO LIMITE, pela vibração, mesmo com 85 °C de 85; nenhuma linha mudou no foreach, na Equipamento nem no contrato: é a prova da aula. T4: o TORNO-01 passa a ACIMA DO LIMITE, com 90% de desgaste. Commit "A inspeção confere duas medidas" e git push. Um minuto de conversa: onde podem estar as duas ferramentas que faltam no quadro? O programa conta; quem procura, antes de ligar, é uma pessoa.');

  s = novo('CONTEUDO', IN);
  s.addText('Três sinais novos no diagrama', { placeholder: 'title' });
  await imagem(s, AI('tres_sinais_novos.png'), 0.6, 1.35, 12.1, 3.9, 'Interface: a palavra interface em cima do nome. Assinar o contrato: linha tracejada com triângulo vazio. Método abstrato: em itálico', { moldura: false });
  destaqueFinal(s, 'Linha cheia: é um. Linha tracejada: assina o contrato.', 5.5, 1.1, 30);
  s.addNotes('Parte dos 14 min da Parte D. O triângulo continua encostado em quem promete: a base ou a interface.');

  s = novo('ATIVIDADE', IN);
  s.addText('Parte D: o diagrama, versão 4', { placeholder: 'title' });
  await imagem(s, FOLHA('at05_inicio.png'), 0.6, 1.3, 6.2, 4.45, 'O arquivo de início da oficina: uma caixa verde NomeDaInterface, uma caixa azul NomeDaClasse e duas linhas tracejadas soltas');
  passos(s, ['Na Equipamento: a linha nova, em itálico', 'A caixa verde e a caixa azul, iguais ao código', 'As duas linhas tracejadas: primeiro o triângulo'], 7.05, 1.3, 5.65, 0.88, 1.02, 19);
  await imagem(s, FOLHA('tela_01_linha_nova.png'), 7.05, 4.4, 2.9, 1.35, 'A linha nova escolhida, em itálico, embaixo da linha copiada');
  txt(s, 'Um clique na linha,\nCtrl + D e Ctrl + I', { x: 10.1, y: 4.4, w: 2.6, h: 1.35, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  destaqueFinal(s, 'Quem assinou o contrato? É daí que saem as linhas.', 6.05, 0.8, 28);
  s.addNotes('14 min. Digita a Pessoa 1, depois de um git pull; a Pessoa 2 lê o código em voz alta. RESPOSTAS (não projetar): IInspecionavel com + Nome: string e + Inspecionar(): string; QuadroDeFerramentas com três dados, o construtor e dois métodos; as linhas saem da Equipamento e do QuadroDeFerramentas, e os triângulos encostam na IInspecionavel. Com dois cliques, o Ctrl + D copia a caixa inteira: Ctrl + Z. Commit "Diagrama de classes, versão 4". Quem não terminar traz na Aula 10.');

  s = novo('ATIVIDADE', IN);
  s.addText('Confiram antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['', 'A gente conferiu'],
    ['V1', 'Equipamento promete com abstract; Prensa e Torno respondem com override'],
    ['V2', 'Um foreach só na inspeção. Nenhum if pergunta o tipo'],
    ['V3', 'Equipamento e QuadroDeFerramentas assinam IInspecionavel'],
    ['V4', 'Oito linhas: cinco prensas, dois tornos e o quadro'],
    ['V5', 'T1: a contagem 30 é recusada. T2 e T3 não compilam'],
    ['V6', 'PRENSA-11 acima do limite, pela vibração, e o foreach não mudou'],
    ['V7', 'Os dois triângulos das tracejadas encostam na IInspecionavel'],
    ['V8', 'Quatro commits de hoje, e as duas pessoas digitaram']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 21, rowH: 0.57, negritoCol0: true });
  txt(s, 'Quem não digitou explica.', { x: 0.6, y: 6.55, w: 12.1, h: 0.42, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Comece aos 45 min, pela dupla mais adiantada; cerca de 4 min por dupla. Faça a pergunta a quem não digitou aquela parte. Lista formativa, sem nota: "sim" ou "ainda não" (critério dicotômico, MSEP p. 129-133). Casos de dúvida nos Critérios, seção 5.');

  s = novo('ATIVIDADE', IN);
  s.addText('Terminou ou travou?', { placeholder: 'title' });
  consoleTela(s, TELA('AT06_PlaylistMisturada'), 0.6, 1.4, 12.1, 1.45, 21);
  tresCartoes(s, 0.6, 5.95, 3.1, 1.9, 1.75, [['Terminou: AT06', 'a playlist misturada. Troquem a fila de if, sem mudar a tela', 'FaMusic', C.accent3]], 20);
  tresCartoes(s, 6.75, 5.95, 3.1, 1.9, 1.75, [['Travou: AT07', 'o mesmo desafio, com o código para completar', 'FaLifeRing', C.accent2]], 20);
  destaqueFinal(s, 'Quer mais um? Baixar(), com uma resposta padrão. Que palavra vai na base?', 5.25, 1.0, 24);
  s.addNotes('AT06, 15 min, individual, para quem tem a AT05 conferida e enviada. RESPOSTAS (não projetar): três classes (Musica, Podcast e Audio) e a base Faixa, abstract; o dado Tipo some; só mudam as linhas do new. No "quer mais um", a palavra é virtual. A AT07 é indicada pelo docente e substitui o enunciado da AT05; a tela e a conferência são as mesmas.');

  // ===== E6 (50 a 54)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('ATIVIDADE', FE);
  s.addText('Para casa: o seu elenco', { placeholder: 'title' });
  passos(s, ['O tema é seu: banda, time, cozinha…', 'Três tipos, cada um com um dado só dele', 'Todos respondem ao mesmo pedido: Agir()', 'Meia página: o que é comum e o que não é'], 0.6, 1.35, 6.7, 0.86, 1.02, 20.5);
  consoleTela(s, TELA('NP1b_CadaUmDoSeuJeito'), 7.5, 1.35, 5.2, 2.2, 12.8);
  tresCartoes(s, 7.5, 5.2, 3.75, 0.95, 0.85, [['5 horas', 'fora da aula', 'FaClock', C.accent1], ['Aula 11', 'traga pronto', 'FaCalendarCheck', C.accent3]], 18);
  destaqueFinal(s, 'Personagem inventado, e não um colega. Escreva agora o seu tema.', 5.85, 0.95, 26);
  s.addNotes('E6 · 23 min · slides 50 a 54. 7 min. Entregue o Roteiro_BE-NP1b e execute o NP1b_CadaUmDoSeuJeito (1 min): o Skatista é o modelo. 2 min para escreverem o tema; ouça três. Entrega e devolutiva na Aula 11, em conversa em duplas. As 5 h são das 30 h não presenciais; a plataforma e a forma de registro dependem da escola (PEN-09). Pergunte, sem expor ninguém, quem precisa de computador: peça para falar com você no fim da aula.');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.4, 0.92, 1.07, [['Polimorfismo', 'Um pedido só. Cada objeto responde do seu jeito', C.accent1], ['abstract', 'A base promete, sem dizer como', C.accent2], ['override', 'A derivada responde. Quem não responder não compila', C.accent3], ['interface', 'Um contrato, para quem não é da família', C.accent4], ['virtual', 'Uma resposta padrão. Responde quem quiser', C.accent1]], { tam: 23, tamT: 24, wT: 3.2 });
  s.addNotes('4 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com: "entrou a vibração. Quanto do foreach mudou?". Nada.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula e da dupla', { placeholder: 'title' });
  tabela(s, [['A aula: verde, amarelo ou vermelho', 'A dupla: sempre, às vezes ou ainda não'],
    ['1. Sei fazer cada tipo responder, com abstract e override', '4. Digitei a minha parte e expliquei o que fazia'],
    ['2. Sei decidir com “é um” e “sabe”', '5. Li e perguntei, sem tomar o teclado'],
    ['3. Sei escrever uma interface e cumprir o contrato', '6. Quando a gente discordou, os dois falaram antes de decidir']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 22, rowH: 0.98 });
  destaqueFinal(s, 'E uma coisa que a outra pessoa fez hoje e que ajudou.', 5.75, 1.0, 29);
  s.addNotes('6 min, individual, em silêncio. As frases da dupla são as mesmas das últimas aulas. Recolha as folhas viradas para baixo. Autoavaliação (MSEP p. 129), sem nota. Depois da aula, compare as três folhas da mesma pessoa (Aulas 7, 8 e 9).');

  s = novo('ESCURO', FE);
  secao(s, 'Quem está acima do limite?', 'Aula 10: o relatório mostra tudo. O supervisor quer perguntar à lista, e ter a resposta em uma linha.', 'FaSearch', '3 min. "Quais estão acima do limite? Qual é a pior? Quantas prensas são de antes de 2016?" Hoje daria para responder com um foreach e um if para cada pergunta. É o LINQ, assunto da Aula 10. Lembre quem ficou com o diagrama para terminar.');

  s = novo('CONTEUDO', FE);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.1, [['Projeto', 'git status diz nothing to commit?', 'FaCheckDouble', C.accent3], ['GitHub', 'saia da conta no navegador e no Windows', 'FaSignOutAlt', C.accent4], ['Papel', 'a folha do semáforo entregue', 'FaFileAlt', C.accent1]], 20);
  destaqueFinal(s, 'As duas pessoas saem, cada uma da sua conta.', 4.1, 1.2, 33);
  destaqueFinal(s, 'Diagrama por terminar? Combinem quem traz na Aula 10.', 5.6, 1.0, 28);
  s.addNotes('3 min. Guia do Git, seção 27: sair no site e tirar a conta guardada no Windows. Confira computador por computador. Depois da aula: registro da dupla (Critérios, seção 10).');

  await b.salvar();
}
// A interface inteira, sem o recuo do namespace.
function classeOuInterface(l) {
  return recuo(l.slice(l.findIndex((x) => /^ {4}public (abstract )?(class|interface)/.test(x)), l.findLastIndex((x) => x === '}')));
}
// Dois cartões lado a lado, com ícone.
function emLinhaDuas(s, y, h, itens) {
  itens.forEach(([t, d, ic, cor], i) => {
    const x = 0.6 + i * 6.15;
    b.cartao(s, x, y, 5.95, h);
    b.circuloIcone(s, ic, x + 0.25, y + (h - 0.85) / 2, 0.85, cor);
    txt(s, t, { x: x + 1.35, y: y + 0.12, w: 4.4, h: h / 2 - 0.05, fontSize: 28, bold: true, color: C.text2, valign: 'middle' });
    txt(s, d, { x: x + 1.35, y: y + h / 2 + 0.02, w: 4.4, h: h / 2 - 0.15, fontSize: 21, color: C.text1, valign: 'middle' });
  });
}
// Uma faixa de destaque com largura própria.
function destaqueFinal2(s, texto, x, y, w, h, tam) {
  const azul = s._slideLayout._name === 'ATIVIDADE';
  b.cartao(s, x, y, w, h, azul ? {} : { fill: C.background2, sombra: false });
  txt(s, texto, { x: x + 0.25, y, w: w - 0.5, h, fontSize: tam, bold: true, color: C.text2, valign: 'middle' });
}

montar().catch((e) => { console.error(e); process.exit(1); });
