// Gera a apresentação da Aula 10 de BE (BE-A010): 07_Programacao_Backend/Aula_010/Apresentacao.pptx
// Uso: node slides_be_a010.js
// Empresa, pessoas, times e dados fictícios. As telas do Visual Studio são reais (25/12/2026) e as do console são das execuções (codigo_be_a010.py).
// As respostas das atividades e o código da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_010');
const EXECUCOES = path.join(__dirname, 'build', 'be_a010', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a010_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 10: consultas na lista', assunto: 'Programação Back-End — BE-A010',
  rodape: 'BE · Aula 10 — Consultas na lista · Empresa, pessoas, times e dados são fictícios',
  tipos: ['List', 'Jogador', 'Partida', 'Gol', 'Prensa', 'OrdemDeServico', 'StatusDaOrdem', 'StatusDaMaquina', 'Jogo'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, ler, trecho, AI, FOLHA, TELA } = b;
const FONTE = (...p) => ler(path.join(AULA, 'Codigo_Fonte', ...p));
const PROG = (...p) => ler(path.join(__dirname, 'build', 'be_a010', 'programas', ...p));
const recuo = (l) => { const n = Math.min(...l.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return l.map((x) => x.slice(n)); };
const rotulo = (s, t, x, y, w, cor) => txt(s, t, { x, y, w, h: 0.42, fontSize: 19, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 7)
  const TF = 'Três perguntas, três foreach';
  pres.addSection({ title: TF });
  s = novo('ESCURO', TF);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 10', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Perguntas para a lista', { placeholder: 'title' });
  s.addText('Quem fez mais de 3 gols? Quantos não fizeram nenhum? Quanto trabalho falta? Hoje, cada pergunta cabe em uma linha.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Uma oficina, muitos equipamentos', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaSearch', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 22 min · slides 1 a 7. Boas-vindas. Quarta aula da SA2. Duas frases para repetir o dia todo: "que pergunta eu faço para cada um?" e "perguntar não muda a lista".');

  s = novo('CONTEUDO', TF);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'Três perguntas, três foreach', 'Papel e Visual Studio'],
    ['2', 'As cartas do campeonato', 'Um jogo, em grupos de quatro'],
    ['3', 'As perguntas do campeonato', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'Montes, mural e súmula', 'Visual Studio'],
    ['5', 'Os cartões do supervisor', 'Em dupla: o projeto da oficina e o GitHub'],
    ['', 'Fechamento', 'Qual é a consulta? E o semáforo']], 0.6, 1.4, 12.1, [0.8, 6.0, 5.3], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, com a capa. E1 22 + E2 22 + E3 41 + E4 32 + E5 85 + E6 23 = 225 min letivos. O intervalo de 15 min fica fora da soma. As duplas continuam as mesmas.');

  s = novo('CONTEUDO', TF);
  s.addText('O semáforo da última aula', { placeholder: 'title' });
  linhas(s, 1.5, 1.2, 1.42, [['A promessa', 'Quem promete? Quem responde? Quem avisa se alguém esquecer?', C.accent1], ['“É um” ou “sabe”', 'O pato e o avião: o que junta os dois?', C.accent2], ['O contrato', 'O quadro de ferramentas assinou. O que ele teve que escrever?', C.accent3]], { tam: 23, tamT: 25, wT: 3.3 });
  destaqueFinal(s, 'E a atividade para casa? Quem travou, e em quê?', 5.95, 0.9, 27);
  s.addNotes('4 min. Faça só a pergunta da frase que teve mais vermelhos na Aula 9. RESPOSTAS (não projetar): a base promete com abstract, a derivada responde com override, e quem avisa é o compilador; os dois sabem voar, mas não são da mesma família: interface; o Nome e o Inspecionar. BE-NP1b: dúvida de um minuto, responda agora; a maior, no intervalo. A entrega é na Aula 11. Anote quem ainda precisa de computador.');

  aberturaAtividade(TF, { n: 1, titulo: 'Três perguntas, três foreach', formato: 'AT01 · individual · 14 min', icone: 'FaCode',
    ensinado: ['Ler um foreach como uma pergunta', 'Contar não é somar', 'Achar o que se repete'], ferramenta: ['Papel, por 7 minutos', 'Depois, Visual Studio', 'Projeto AT01_TresPerguntas'],
    esperado: ['A tabela pronta antes de executar', 'A pergunta em português', 'Circular só o que muda'], conduzir: 'não vale nota. Passe pelas mesas sem corrigir. Conte as mãos depois da tela.',
    notas: 'AT01, 14 min: papel 7, tela 3, conversa 4. Diagnóstica (MSEP p. 125).' });

  s = novo('ATIVIDADE', TF);
  s.addText('Leia sem executar', { placeholder: 'title' });
  const T1 = FONTE('AT01_TresPerguntas', 'Program.cs');
  codigo(s, trecho(T1, 'time.Add(new Jogador("Bia"', 'time.Add(new Jogador("Rafa"'), 0.6, 1.35, 12.1, 1.75, 20, 'middle');
  tabela(s, [['Bloco', 'A pergunta, em português', 'O que aparece na tela'], ['A', '', ''], ['B', '', ''], ['C', '', '']], 0.6, 3.35, 12.1, [1.4, 6.2, 4.5], { tam: 23, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'Os três blocos estão no caderno. Preencha antes de executar.', 6.2, 0.75, 27);
  s.addNotes('7 min, em silêncio. Os blocos A, B e C estão no caderno; no slide ficam só a lista e a tabela. RESPOSTAS (não projetar): A: quem fez mais de 3 gols? Bia e Rafa. B: quantos não fizeram gol? 1. C: quantos gols o time fez? 13. O erro mais comum é confundir contar com somar: o B soma 1 por vez, o C soma os gols.');

  s = novo('ATIVIDADE', TF);
  s.addText('Agora na tela', { placeholder: 'title' });
  passos(s, ['Abra o projeto AT01_TresPerguntas e execute', 'Compare com a sua tabela. Corrija com outra cor', 'Volte ao papel: circule só o que muda de um bloco para o outro', 'O técnico quer mais cinco perguntas. Quantos foreach?'], 0.6, 1.45, 12.1, 0.84, 1.0, 24);
  destaqueFinal(s, 'Guarde esse número. Ele vai diminuir.', 5.65, 1.1, 30);
  s.addNotes('3 min de tela e 4 de conversa. RESPOSTAS (não projetar): o que é igual é o foreach que passa por todos; muda a comparação e o que se faz com ela. Cinco perguntas, cinco foreach. Se alguém disser "um, com cinco if", também funciona: "e quem for ler, acha a pergunta 4 onde?". Conte as mãos e use a tabela dos Critérios, seção 3.');

  s = novo('CONTEUDO', TF);
  s.addText('O esqueleto se repete', { placeholder: 'title' });
  await imagem(s, AI('tres_foreach.png'), 0.6, 1.25, 12.1, 4.45, 'Os três blocos com o mesmo esqueleto e, em amarelo, só o que muda', { moldura: false });
  destaqueFinal(s, 'E se eu pudesse escrever só o amarelo?', 5.95, 0.9, 31);
  s.addNotes('2 min. Aponte só o amarelo, um bloco de cada vez. Não responda à última pergunta: ela é o assunto do dia.');

  // ===== E2 (8 a 14)
  const CC = 'As cartas do campeonato';
  pres.addSection({ title: CC });
  aberturaAtividade(CC, { n: 2, titulo: 'As cartas do campeonato', formato: 'AT02 · jogo, em grupos de quatro · 14 min', icone: 'FaUsers',
    ensinado: ['Separar, pôr em fila, contar', 'Somar e fazer montes', 'A mesma pergunta para cada carta'], ferramenta: ['12 cartas por grupo', 'Caderno, AT02', 'Sem computador'],
    esperado: ['Todo mundo mexe em carta', 'A mesa arrumada em cada rodada', 'Dizer a pergunta feita a cada uma'], conduzir: 'leia cada ordem uma vez. Dois minutos por rodada. Os pontos são só do jogo.',
    notas: 'E2 · 22 min · slides 8 a 14. AT02, 14 min: regras e cartas 2, cinco rodadas 10, placar e fechamento 2. Gameficação (MSEP p. 123): o objetivo é um só, fazer a mesma pergunta para cada carta.' });

  s = novo('ATIVIDADE', CC);
  s.addText('Doze jogadores na mesa', { placeholder: 'title' });
  await imagem(s, FOLHA('cartas_at02.png'), 0.6, 1.35, 5.9, 4.2, 'As 12 cartas: quatro jogadores do time Azul, quatro do Verde e quatro do Laranja, com gols e faltas');
  passos(s, ['Espalhem as cartas, com o nome para cima', 'Eu leio a ordem. O grupo arruma a mesa', 'Escrevam a resposta e levantem a mão', 'Todo mundo mexe em carta'], 6.8, 1.35, 5.9, 0.9, 1.1, 21);
  destaqueFinal(s, 'Acertou: 1 ponto. Primeiro grupo certo: mais 1.', 5.9, 0.95, 28);
  s.addNotes('Parte dos 2 min. Se um grupo ficar parado, entregue três cartas para cada pessoa: cada um pergunta para as suas.');

  s = novo('ATIVIDADE', CC);
  s.addText('As cinco ordens', { placeholder: 'title' });
  linhas(s, 1.35, 0.95, 1.08, [['Separem', 'quem fez mais de 3 gols', C.accent1], ['Em fila', 'essas mesmas, de quem fez mais para quem fez menos', C.accent2], ['Contem', 'quem não fez nenhum gol', C.accent3], ['Somem', 'os gols das 12 cartas', C.accent4], ['Montes', 'um para cada time. Quantos gols em cada monte?', C.accent1]], { tam: 25, tamT: 28, wT: 2.4 });
  s.addNotes('10 min: 2 por rodada. Diga a resposta para todos no fim de cada uma. RESPOSTAS (não projetar): 1) Bia, Rafa, Iara e Nina; 2) Bia 7, Nina 6, Iara 5, Rafa 4; 3) 2: Caio e Zeca; 4) 34; 5) Azul 13, Verde 9, Laranja 12. O ERRO MAIS COMUM na rodada 1 é incluir Lia e Gil, com 3 gols: "mais de 3 inclui o 3?". Na rodada 3, peça as duas cartas na mão.');

  s = novo('ATIVIDADE', CC);
  s.addText('Placar, e três perguntas', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.4, 1.5, 1.35, [['Na rodada 1', 'alguma carta sumiu da mesa? Alguma carta mudou?', 'FaLayerGroup', C.accent1], ['Para cada carta', 'que pergunta vocês fizeram?', 'FaQuestion', C.accent2], ['Para todas', 'foi a mesma pergunta?', 'FaEquals', C.accent3]], 24);
  destaqueFinal(s, 'Escrevam no caderno. Depois, a gente conversa.', 5.95, 0.85, 27);
  s.addNotes('2 min. RESPOSTAS (não projetar): nenhuma sumiu e nenhuma mudou, só mudaram de lugar na mesa; a pergunta foi "fez mais de 3 gols?"; sim, a mesma para as 12. A do meio vale a aula.');

  s = novo('CONTEUDO', CC);
  s.addText('Os gestos têm nome', { placeholder: 'title' });
  tabela(s, [['', 'O gesto', 'A pergunta começa com…', 'Em C#'],
    ['1', 'Separar', 'quais…', 'Where'],
    ['2', 'Pôr em fila', 'do maior para o menor…', 'OrderByDescending'],
    ['3', 'Contar', 'quantos…', 'Count'],
    ['4', 'Somar', 'quanto dá, no total…', 'Sum'],
    ['5', 'Fazer montes', 'para cada…', 'GroupBy'],
    ['6', 'Copiar só o que interessa', 'só o nome e…', 'Select']], 0.6, 1.35, 12.1, [0.7, 4.3, 3.9, 3.2], { tam: 21, rowH: 0.65, negritoCol0: true, monoCol: 3 });
  destaqueFinal(s, 'Isto se chama LINQ. Não decore: pense no gesto.', 6.1, 0.8, 29);
  s.addNotes('3 min com o próximo slide. Os seis gestos estão no quadro, com o número: eles ficam lá até o fim. Do menor para o maior é OrderBy. O gesto 6 só aparece depois do intervalo.');

  s = novo('CONTEUDO', CC);
  s.addText('Como ler a seta', { placeholder: 'title' });
  await imagem(s, AI('ler_a_seta.png'), 0.6, 1.4, 12.1, 3.75, 'Antes da seta: para cada jogador. Depois da seta: eu pergunto, fez mais de 3 gols?', { moldura: false });
  destaqueFinal(s, 'Todo mundo junto, em voz alta.', 5.6, 1.1, 33);
  s.addNotes('Leia com a turma, apontando: "para cada jogador, eu pergunto: fez mais de 3 gols?". Peça uma segunda leitura, trocando 3 por 5. O nome antes da seta é escolha de quem escreve: aqui, o mesmo do foreach.');

  s = novo('CONTEUDO', CC);
  s.addText('Quem passou do limite?', { placeholder: 'title' });
  const QL = FONTE('Exemplo_QuemPassouDoLimite', 'Program.cs');
  rotulo(s, 'Do jeito que a gente já sabia', 0.6, 1.2, 7.3);
  codigo(s, QL.slice(QL.findIndex((x) => x.startsWith('List<Prensa> acima')), QL.findIndex((x) => x.startsWith('Console.WriteLine($"Com foreach')) - 1), 0.6, 1.62, 7.3, 2.75, 14, 'middle');
  consoleTela(s, TELA('Exemplo_QuemPassouDoLimite'), 8.1, 1.62, 4.6, 2.75, 14);
  rotulo(s, 'A mesma pergunta', 0.6, 4.45, 7.3);
  codigo(s, [QL.find((x) => x.startsWith('List<Prensa> quentes'))], 0.6, 4.87, 12.1, 0.85, 15, 'middle');
  destaqueFinal(s, 'Quantas linhas tem o primeiro jeito? E o segundo?', 5.95, 0.9, 29);
  s.addNotes('Demonstração, 5 min. É a pergunta que ficou no fim da Aula 9. Abra o Exemplo_QuemPassouDoLimite, mostre os trechos 1 e 2 e execute: a resposta é a mesma, 3. Depois, o trecho 3, com a fila da pior para a melhor. RESPOSTA (não projetar): oito com o foreach, contando a lista vazia e sem a linha em branco; uma com o Where. Apague o .ToList() para mostrar o CS0266, se sobrar tempo: ele volta no passo 3 da AT03.');

  // ===== E3 (15 a 23)
  const PC = 'As perguntas do campeonato';
  pres.addSection({ title: PC });
  aberturaAtividade(PC, { n: 3, titulo: 'As perguntas do campeonato', formato: 'AT03 · individual, junto com o docente · 38 min', icone: 'FaCode',
    ensinado: ['Where, Count e Sum', 'OrderByDescending, para a fila', 'ToList, quando a resposta é lista'], ferramenta: ['Visual Studio', 'AT03_PerguntasDoCampeonato', 'As cartas, ainda na mesa'],
    esperado: ['Ler a seta em voz alta', 'Conferir a tela com as cartas', 'A lista de faltas sem ajuda'], conduzir: 'a turma lê a linha antes de executar. Conte quantos escrevem a lista de faltas sozinhos.',
    notas: 'E3 · 41 min · slides 15 a 22. AT03, 38 min: separar 12, quebrar de propósito 6, contar e somar 8, pôr em fila 8, a sua pergunta 4. Mais 3 min de conversa no slide 22.' });

  s = novo('ATIVIDADE', PC);
  s.addText('Passos 1 e 2: separe', { placeholder: 'title' });
  const P1 = PROG('AT03_passo1', 'Program.cs');
  codigo(s, P1.slice(P1.findIndex((x) => x.startsWith('List<Jogador> artilheiros'))), 0.6, 1.35, 12.1, 3.2, 16, 'middle');
  destaqueFinal(s, 'Leia a seta em voz alta. Depois, execute.', 4.75, 0.9, 28);
  destaqueFinal(s, 'Agora mostre campeonato.Count. Quantos ainda estão na lista?', 5.9, 0.95, 28);
  s.addNotes('12 min com o próximo slide. Digite junto. RESPOSTAS (não projetar): saem Bia, Rafa, Iara e Nina, as mesmas da rodada 1, ainda sem fila. No passo 2, a linha é Console.WriteLine($"Continuam na lista: {campeonato.Count}"); PEÇA O PALPITE ANTES de executar e antes de passar o slide: vem 8, 4... São 12. ERROS: sem a seta (CS0103); .ToList sem parênteses (CS0428).');

  s = novo('CONTEUDO', PC);
  s.addText('Nenhuma carta saiu da mesa', { placeholder: 'title' });
  await imagem(s, AI('pergunta_a_cada_um.png'), 0.6, 1.25, 12.1, 4.75, 'Seis cartas, a mesma pergunta para cada uma, e as três que responderam sim copiadas para a lista nova', { moldura: false });
  destaqueFinal(s, 'Perguntar não muda a lista. A resposta é uma lista nova.', 6.1, 0.8, 28);
  s.addNotes('Mostre só depois do palpite da turma. O desenho tem seis das 12 cartas, para caber. O Where passa por todos, como o foreach: a diferença é que agora só se escreve a pergunta.');

  s = novo('ATIVIDADE', PC);
  s.addText('Passo 3: quebre de propósito', { placeholder: 'title' });
  await imagem(s, AI('vs_sem_tolist.png'), 0.6, 1.3, 12.1, 3.35, 'O Visual Studio com a linha sem ToList sublinhada e o erro CS0266 na Lista de Erros');
  passos(s, ['Apague só o .ToList() e leia a mensagem. Desfaça', 'No Where, deixe só jogador => jogador.Gols. Leia. Desfaça'], 0.6, 4.8, 12.1, 0.65, 0.76, 23);
  destaqueFinal(s, 'Procure duas palavras: IEnumerable e List.', 6.35, 0.6, 25);
  s.addNotes('6 min. A mensagem é comprida: só essas duas palavras importam. RESPOSTAS (não projetar): 1) CS0266: isso ainda não é uma lista, é a pergunta; falta pedir a lista. 2) CS0029 e CS1662: um número não é sim nem não; o Where precisa de uma pergunta de sim ou não. Captura real de 25/12/2026.');

  s = novo('ATIVIDADE', PC);
  s.addText('Passo 4: conte e some', { placeholder: 'title' });
  codigo(s, ['int semGol = campeonato.Count(jogador => jogador.Gols == 0);', 'int gols = campeonato.Sum(jogador => jogador.Gols);'], 0.6, 1.35, 12.1, 1.3, 21, 'middle');
  tresAoLado(s, 2.9, 1.6, [['Count', 'pergunta de sim ou não', 'FaCheckDouble', C.accent1], ['Sum', 'diga o que somar', 'FaPlus', C.accent2], ['ToList?', 'a resposta é um número: não precisa', 'FaTimes', C.accent4]], 20);
  destaqueFinal(s, 'Confere com as rodadas 3 e 4?', 4.7, 0.85, 28);
  destaqueFinal(s, 'Sozinho: quantos do time Verde fizeram pelo menos um gol? Use &&.', 5.8, 1.0, 26);
  s.addNotes('8 min. NÃO AJUDE NA DO TIME VERDE NOS PRIMEIROS 2 MINUTOS. RESPOSTAS (não projetar): sim, 2 e 34. Verde: 3 (Iara, Téo e Lia), com campeonato.Count(jogador => jogador.Time == "Verde" && jogador.Gols > 0). ERROS: pôs a comparação no Sum (CS0029); usou um sinal de igual só (CS0272: o private set da Aula 3 protegeu o dado).');

  s = novo('ATIVIDADE', PC);
  s.addText('Passo 5: ponha em fila', { placeholder: 'title' });
  codigo(s, ['List<Jogador> artilheiros = campeonato', '    .Where(jogador => jogador.Gols > 3)', '    .OrderByDescending(jogador => jogador.Gols)', '    .ToList();'], 0.6, 1.35, 12.1, 2.15, 23, 'middle');
  tresAoLado(s, 3.75, 1.45, [['Um gesto', 'em cada linha', 'FaBars', C.accent1], ['Cada linha', 'recebe o que a de cima entregou', 'FaArrowDown', C.accent2], ['O ponto e vírgula', 'só no ______', 'FaStop', C.accent4]], 20);
  destaqueFinal(s, 'Leia de cima para baixo: do campeonato, separe…', 5.45, 0.95, 29);
  s.addNotes('8 min com o próximo slide. RESPOSTAS (não projetar): o ponto e vírgula fica só no fim; a ordem é Bia, Nina, Iara e Rafa. É aqui que mais gente erra: com ponto e vírgula no meio, o CS1022 aparece na linha DE BAIXO. "A consulta já acabou nessa linha?"');

  s = novo('ATIVIDADE', PC);
  s.addText('Passos 6 e 7: agora é com você', { placeholder: 'title' });
  rotulo(s, 'Sozinho: a lista do juiz', 0.6, 1.3, 5.9);
  consoleTela(s, trecho(TELA('AT03_PerguntasDoCampeonato_solucao'), 'MAIS DE DUAS FALTAS', 'Téo'), 0.6, 1.8, 5.9, 2.35, 22);
  rotulo(s, 'Depois: a sua pergunta', 6.8, 1.3, 5.9);
  passos(s, ['Invente uma pergunta', 'Responda com uma consulta', 'O colega confere nas cartas'], 6.8, 1.8, 5.9, 0.7, 0.83, 21);
  destaqueFinal(s, 'De quem fez mais faltas para quem fez menos.', 4.55, 0.95, 28);
  destaqueFinal(s, 'Travou na pergunta? Escolha um dos seis gestos do quadro.', 5.75, 0.95, 26);
  s.addNotes('A lista do juiz termina os 8 min da fila; a sua pergunta leva 4. NÃO AJUDE NA LISTA NOS PRIMEIROS 3 MINUTOS e conte quantos conseguem: esse número vai para o registro. RESPOSTA (não projetar): Where com Faltas > 2, OrderByDescending com Faltas e ToList. Ideias para quem travar: quem não fez falta (Caio, Lia e Mel); quantas faltas no total (21).');

  s = novo('CONTEUDO', PC);
  s.addText('O foreach morreu?', { placeholder: 'title' });
  tabela(s, [['O foreach só…', 'Então', 'Vira'],
    ['separa', 'é uma pergunta', 'Where'],
    ['conta', 'é uma pergunta', 'Count'],
    ['soma', 'é uma pergunta', 'Sum'],
    ['mostra na tela', 'ele faz alguma coisa', 'fica'],
    ['registra, envia, avisa', 'ele faz alguma coisa', 'fica']], 0.6, 1.4, 12.1, [4.6, 4.5, 3.0], { tam: 24, rowH: 0.7, negritoCol0: true, destaque: [4, 5] });
  destaqueFinal(s, 'Pergunta vira consulta. Fazer, com cada um, é foreach.', 5.95, 0.9, 29);
  s.addNotes('3 min de conversa. Peça à turma para completar a última coluna antes de você ler. É a técnica de código limpo de hoje: menos linhas não é o objetivo; entender rápido é.');

  s = novo('ESCURO', PC);
  secao(s, 'Intervalo', 'Quinze minutos. Salve o seu projeto antes de sair.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Enquanto isso: abra o Exemplo_SumulaDoJogo no computador do projetor e separe os cartões da AT05, uma folha por dupla. Dúvida maior da BE-NP1b: agora.');

  // ===== E4 (24 a 31)
  const MM = 'Montes, mural e súmula';
  pres.addSection({ title: MM });
  aberturaAtividade(MM, { n: 4, titulo: 'Montes, mural e súmula', formato: 'AT04 · individual, junto com o docente · 28 min', icone: 'FaCode',
    ensinado: ['GroupBy: um monte para cada…', 'Select: copiar só o que interessa', 'Uma classe dentro de outra'], ferramenta: ['Visual Studio', 'O seu projeto da AT03', 'Exemplo_SumulaDoJogo'],
    esperado: ['Contar quem fez gol em cada monte', 'Trocar os gols pelo saldo', 'Dizer quem pode usar cada classe'], conduzir: 'volte sempre às cartas. A súmula é só leitura: seis minutos.',
    notas: 'E4 · 32 min · slides 24 a 31. AT04, 28 min: Parte A 10, Parte B 12, Parte C 6. Mais 4 min no slide 31.' });

  s = novo('CONTEUDO', MM);
  s.addText('Um monte para cada time', { placeholder: 'title' });
  await imagem(s, AI('montes.png'), 0.6, 1.25, 12.1, 4.75, 'Os três montes, com o Key em cima, as cartas, a soma dos gols e a contagem', { moldura: false });
  destaqueFinal(s, 'O que as cartas de um monte têm em comum? É o Key.', 6.1, 0.8, 28);
  s.addNotes('Parte dos 10 min da Parte A. Volte à rodada 5: "o que cada monte tinha em comum?". O time. O foreach agora passa de monte em monte; dentro do monte, valem as mesmas perguntas: Sum e Count.');

  s = novo('ATIVIDADE', MM);
  s.addText('Parte A: os montes', { placeholder: 'title' });
  codigo(s, ['foreach (var monte in campeonato.GroupBy(jogador => jogador.Time))', '{', '    Console.WriteLine($"{monte.Key,-10}{monte.Sum(jogador => jogador.Gols)} gols");', '}'], 0.6, 1.35, 12.1, 1.75, 16.5, 'middle');
  passos(s, ['Execute. Confere com a rodada 5?', 'Pare o mouse em cima de var. Que nome é aquele?', 'Sozinho: conte quantos de cada monte fizeram gol'], 0.6, 3.35, 12.1, 0.72, 0.87, 23);
  destaqueFinal(s, 'var: só quando o nome é comprido demais, ou não existe.', 6.1, 0.8, 28);
  s.addNotes('10 min com o slide anterior. RESPOSTAS (não projetar): sim: 13, 9 e 12. O tipo é IGrouping<string, Jogador>: ninguém quer escrever isso. Item 3: {monte.Count(jogador => jogador.Gols > 0)} fizeram gol; dá 3, 3 e 4. ERROS: monte.Time (CS1061): "o monte tem um time ou tem um Key?"; monte.Count sem parênteses (CS1503): lista não pede, monte pede.');

  s = novo('CONTEUDO', MM);
  s.addText('O mural quer só nome e gols', { placeholder: 'title' });
  await imagem(s, AI('so_o_que_interessa.png'), 0.6, 1.3, 12.1, 4.4, 'Da carta inteira do Jogador para uma ficha sem nome de classe, só com Nome e Gols', { moldura: false });
  destaqueFinal(s, 'Criar uma classe nova só para isso?', 5.95, 0.9, 31);
  s.addNotes('Parte dos 12 min da Parte B. O mural vai para a porta da quadra. "Alguém ia criar a classe LinhaDoMural, num arquivo novo, para usar uma vez." Não precisa: depois do new não tem nome de classe. Por isso, tipo anônimo: é o item 4.3.3 do Plano de Curso, no jeito do C#.');

  s = novo('ATIVIDADE', MM);
  s.addText('Parte B: o mural da quadra', { placeholder: 'title' });
  await imagem(s, AI('linha_de_montagem.png'), 0.6, 1.3, 7.0, 4.05, 'Cada linha recebe o que a de cima entregou: 12 cartas, quatro separadas, em fila e só com nome e gols');
  passos(s, ['Digite a consulta do caderno', 'E o foreach, com var linha', 'Execute: quatro linhas', 'Quantos arquivos .cs você criou para isso?'], 7.8, 1.3, 4.9, 0.9, 1.05, 20);
  codigo(s, ['.Select(jogador => new { jogador.Nome, jogador.Gols })'], 0.6, 5.55, 12.1, 0.62, 19, 'middle');
  destaqueFinal(s, 'Leia cada linha: o que ela recebe e o que ela entrega?', 6.3, 0.65, 26);
  s.addNotes('12 min, com o slide anterior e o próximo. RESPOSTA (não projetar): nenhum arquivo. No foreach, var linha: aqui o nome do tipo não existe mesmo. Acompanhe a figura com o dedo: 12 cartas, 4 cartas, 4 em fila, 4 fichas pequenas.');

  s = novo('ATIVIDADE', MM);
  s.addText('O que não foi copiado não existe', { placeholder: 'title' });
  await imagem(s, AI('vs_mural_pede_time.png'), 0.6, 1.3, 12.1, 1.8, 'A Lista de Erros do Visual Studio com o CS1061: o tipo anônimo com Nome e Gols não tem Time');
  passos(s, ['Tente mostrar linha.Time. Leia o que está entre < e >. Desfaça', 'Agora o mural quer o saldo: gols menos faltas', 'Uma conta precisa de nome:'], 0.6, 3.3, 12.1, 0.68, 0.8, 23);
  codigo(s, ['Saldo = jogador.Gols - jogador.Faltas'], 6.3, 4.95, 6.2, 0.58, 17, 'middle');
  destaqueFinal(s, 'Troque no Select e no foreach. A Bia fica com 6.', 5.95, 0.9, 28);
  s.addNotes('RESPOSTAS (não projetar): o tipo anônimo tem só Nome e Gols (CS1061). O Select fica new { jogador.Nome, Saldo = jogador.Gols - jogador.Faltas }: Bia 6, Nina 4, Iara 4, Rafa 2. A fila continua sendo a dos gols. ERRO comum: conta sem nome (CS0746): "como vai se chamar esse dado?". Captura real de 25/12/2026.');

  s = novo('ATIVIDADE', MM);
  s.addText('Parte C: a classe de dentro', { placeholder: 'title' });
  codigo(s, ['public class Partida', '{', '    private List<Gol> gols = new List<Gol>();', '    ...', '', '    private class Gol', '    {', '        ...', '    }', '}'], 0.6, 1.35, 7.0, 3.75, 17, 'middle');
  consoleTela(s, TELA('Exemplo_SumulaDoJogo'), 7.8, 1.35, 4.9, 1.75, 17);
  tresCartoes(s, 7.8, 4.9, 3.3, 0.95, 0.85, [['Um gol sozinho', 'faz sentido?', 'FaFutbol', C.accent1], ['private', 'quem pode usar?', 'FaLock', C.accent4]], 18);
  codigo(s, ['Partida.Gol gol = new Partida.Gol("Bia", 12);'], 0.6, 5.3, 12.1, 0.7, 19, 'middle');
  destaqueFinal(s, 'No Program.cs, tente isto. O que a mensagem diz?', 6.2, 0.72, 26);
  s.addNotes('6 min, só leitura. Abra o Exemplo_SumulaDoJogo; o arquivo inteiro está no projeto, aqui é um resumo. RESPOSTAS (não projetar): a classe Gol está dentro de Partida.cs; fora da partida, um gol sozinho não faz sentido; não compila (CS0122: inacessível devido ao nível de proteção), e é o que a gente quer. É o item 4.3.2 do Plano de Curso: em C#, tipo aninhado.');

  s = novo('CONTEUDO', MM);
  s.addText('Três lugares para uma classe', { placeholder: 'title' });
  await imagem(s, AI('tres_lugares.png'), 0.6, 1.25, 12.1, 4.75, 'Com nome: o programa inteiro usa. De dentro: só a classe de fora. Sem nome: só esta consulta', { moldura: false });
  destaqueFinal(s, 'A pergunta que decide: quem precisa usar?', 6.1, 0.8, 30);
  s.addNotes('4 min. A turma preenche a tabela do item 8 com você. Se perguntarem por internal: não é classe interna; quer dizer "só neste projeto" (Gabarito, seção 8).');

  // ===== E5 (32 a 47)
  const CS = 'Os cartões do supervisor';
  pres.addSection({ title: CS });
  s = novo('ESCURO', CS);
  secao(s, '“Quero cinco respostas”', 'Chegaram mais cinco ordens. O supervisor não quer ler a lista inteira: ele mandou cinco cartões.', 'FaClipboardList', 'E5 · 85 min · slides 32 a 47. 3 min com o próximo slide. Situação-problema (MSEP p. 116), empresa fictícia. "Ele quer saber o que falta, e não o programa inteiro na tela."');

  s = novo('CONTEUDO', CS);
  s.addText('A quarta de seis aulas', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa2.png'), 0.6, 1.25, 12.1, 4.8, 'As seis aulas da SA2, com a de hoje em destaque: perguntar o que o supervisor quer saber', { moldura: false });
  destaqueFinal(s, 'Hoje: a oficina responde a perguntas.', 6.15, 0.72, 28);
  s.addNotes('Parte dos 3 min. Leia só os títulos. Na Aula 11, as ordens ficam guardadas num arquivo; na 12, vem o equipamento surpresa. Não prometa datas (PEN-01).');

  s = novo('CONTEUDO', CS);
  s.addText('Do treino para a oficina', { placeholder: 'title' });
  tabela(s, [['', 'No campeonato', 'Na oficina'],
    ['A lista', 'campeonato', 'ordens'],
    ['Cada um', 'um jogador', '?'],
    ['Separar', 'quem fez mais de 3 gols', 'o que não foi concluído'],
    ['Montes', 'um para cada time', 'um para cada ?'],
    ['Só o que interessa', 'o mural da quadra', 'o mural da oficina']], 0.6, 1.4, 12.1, [3.7, 4.4, 4.0], { tam: 23, rowH: 0.7, negritoCol0: true, destaque: [2, 4] });
  destaqueFinal(s, 'Deixem a AT03 e a AT04 abertas ao lado.', 5.95, 0.9, 29);
  s.addNotes('2 min. A turma completa a coluna da oficina antes de você ler. RESPOSTAS (não projetar): cada um é uma ordem de serviço; um monte para cada técnico.');

  s = novo('CONTEUDO', CS);
  s.addText('Limpar antes de perguntar', { placeholder: 'title' });
  emLinha(s, 1.45, 2.95, [['Um contador', 'no foreach do cadastro das máquinas', 'FaListOl', C.accent1], ['Um acumulador', 'nos minutos da ordem de serviço', 'FaPlus', C.accent2], ['A tela', 'fica igual: guardem uma cópia para comparar', 'FaDesktop', C.accent3]], { tam: 22, tamT: 28 });
  destaqueFinal(s, 'A oficina já conta e soma à mão, em dois lugares.', 4.65, 1.0, 30);
  destaqueFinal(s, 'Menos linhas, a mesma resposta.', 5.95, 0.9, 30);
  s.addNotes('2 min. É a Parte A. Só o que conta e soma sai: o foreach que mostra as máquinas na tela continua. "Se a tela mudar, o que aconteceu?"');

  s = novo('CONTEUDO', CS);
  s.addText('Os papéis invertem de novo', { placeholder: 'title' });
  tabela(s, [['', 'Digita', 'Enquanto isso, a outra pessoa'],
    ['Pessoa 2', 'Parte A: menos linhas\nParte C: cartões 4 e 5', 'lê o cartão, confere e pergunta'],
    ['Pessoa 1', 'Parte B: cartões 1, 2 e 3\nParte D: a pergunta da outra dupla', 'lê o cartão, confere e pergunta']], 0.6, 1.45, 12.1, [2.0, 5.6, 4.5], { tam: 23, rowH: 1.05, negritoCol0: true });
  tresAoLado(s, 5.0, 1.0, [['Comece', 'com git pull', 'FaDownload', C.accent1], ['Termine', 'com git push', 'FaUpload', C.accent3], ['Avise', '“enviei”', 'FaComment', C.accent2]], 21);
  destaqueFinal(s, 'Cada parte, no computador de quem digita.', 6.25, 0.65, 25);
  s.addNotes('2 min. Quem abriu a última aula digitando hoje começa lendo. Cada pessoa tem 34 min de teclado. São três trocas de computador. BE-CS03 (PC p. 49). Trio: a terceira pessoa digita a Parte C.');

  aberturaAtividade(CS, { n: 5, titulo: 'Os cartões do supervisor', formato: 'AT05 · em dupla · 76 min', icone: 'FaUserFriends',
    ensinado: ['Ler uma pergunta e escolher o gesto', 'Uma consulta para cada pergunta', 'Usar a mesma resposta duas vezes'], ferramenta: ['Seis cartões de papel', 'Visual Studio e Terminal', 'AT05_BlocoParaCopiar.txt'],
    esperado: ['A resposta a lápis antes do código', 'Cinco respostas na tela', 'Uma pergunta trocada com outra dupla'], conduzir: 'não deixe abrir o teclado antes dos gestos. Comece a conferir aos 40 minutos.',
    notas: 'AT05, 76 min: preparação 8, Parte A 12, Parte B 22, Parte C 22, Parte D 12. Quem não tiver o cartão 1 aos 30 min recebe a AT07. Enquanto circula, anote fatos na ficha da dupla (Critérios, seção 6), sem nível.' });

  s = novo('ATIVIDADE', CS);
  s.addText('Preparação: que gesto é este?', { placeholder: 'title' });
  await imagem(s, FOLHA('cartoes_at05.png'), 0.6, 1.3, 7.0, 4.75, 'Os cinco cartões com as perguntas do supervisor e o cartão em branco da dupla');
  tresCartoes(s, 7.85, 4.85, 1.3, 1.22, 1.08, [['git pull', 'as duas pessoas', 'FaDownload', C.accent1], ['Executem', 'é a tela da última aula?', 'FaPlay', C.accent3], ['Os cartões', 'na mesa', 'FaLayerGroup', C.accent2], ['O gesto', 'ao lado de cada um', 'FaHandPointer', C.accent4]], 18);
  destaqueFinal(s, 'Nada de código ainda. Só o nome do gesto.', 6.25, 0.68, 27);
  s.addNotes('8 min. Combinem também quem termina o diagrama versão 4, se ficou aberto. RESPOSTAS (não projetar): 1) separar; 2) pôr em fila as que já separou ("dessas"); 3) somar e contar; 4) fazer montes ("cada") e, em cada um, contar e somar; 5) separar e copiar só o que interessa ("mais nada"). Sem internet: plano B, no guia.');

  s = novo('ATIVIDADE', CS);
  s.addText('Parte A: menos linhas, a mesma tela', { placeholder: 'title' });
  passos(s, ['Program.cs: troquem o contador emManutencao por um Count', 'OrdemDeServico: troquem o acumulador do CalcularMinutos por um Sum', 'Executem e comparem com a tela de antes', 'Quantas linhas saíram, nos dois arquivos?'], 0.6, 1.4, 12.1, 0.8, 0.97, 23);
  terminal(s, ['PS ...> git commit -m "Contagem e soma sem foreach"'], 0.6, 5.35, 12.1, 0.72, 19);
  destaqueFinal(s, 'Pessoa 2: git push. Depois, avise: “enviei”.', 6.25, 0.68, 26);
  s.addNotes('12 min. Digita a Pessoa 2. RESPOSTAS (não projetar): int emManutencao = equipamentos.Count(equipamento => equipamento.Status == StatusDaMaquina.EmManutencao); e return Servicos.Sum(servico => servico.Minutos); No nosso gabarito saíram 12 linhas: 5 do Program.cs e 7 da OrdemDeServico. O foreach do cadastro FICA: ele mostra as máquinas. Se a tela mudou: "qual número mudou? Que linha calcula esse número?".');

  s = novo('ATIVIDADE', CS);
  s.addText('Parte B: cartão 1', { placeholder: 'title' });
  passos(s, ['Pessoa 1: git pull. Colem as cinco ordens novas, logo abaixo da 105', 'Respondam o cartão 1 a lápis, olhando a tela', 'No fim do programa: título e consulta, na lista pendentes', 'Cada linha: o número, a máquina e o status'], 0.6, 1.4, 12.1, 0.8, 0.97, 23);
  consoleTela(s, trecho(TELA('AT05_Cartao1_X'), '1. O QUE AINDA', '1. O QUE AINDA'), 0.6, 5.35, 12.1, 0.72, 18);
  destaqueFinal(s, 'O que não é concluído: qual é o sinal de “diferente”?', 6.25, 0.68, 26);
  s.addNotes('Parte B, 22 min com o próximo slide. Digita a Pessoa 1, no computador dela. RESPOSTAS (não projetar): o sinal é !=. List<OrdemDeServico> pendentes = ordens.Where(ordem => ordem.Status != StatusDaOrdem.Concluida).ToList(); No cartão X, 7 linhas: 103, 104, 105, 107, 108, 109 e 110. No Y, 8: entra a 102. "Aberta ou em andamento" também está certo. Os títulos começam com Console.WriteLine() vazio, como no caderno.');

  s = novo('ATIVIDADE', CS);
  s.addText('Parte B: cartões 2 e 3', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.4, 1.35, 1.2, [['2. Dessas, qual é a mais demorada?', 'a lista pendentes em fila. O tempo vem do método CalcularMinutos()', 'FaSortAmountDown', C.accent1], ['3. Quanto trabalho falta?', 'dois números, tirados da lista pendentes', 'FaClock', C.accent2]], 22);
  consoleTela(s, trecho(TELA('AT05_ParteB_X'), '3. QUANTO TRABALHO FALTA?', '310 min'), 0.6, 4.15, 6.0, 1.25, 18);
  destaqueFinal2(s, 'No cartão Y: 325 min e 3 ordens.', 6.8, 4.15, 5.9, 1.25, 25);
  destaqueFinal(s, 'Uma lista, três respostas. Por que não repetir o Where?', 5.7, 1.0, 29);
  s.addNotes('RESPOSTAS (não projetar): 2) pendentes.OrderByDescending(ordem => ordem.CalcularMinutos()).ToList(); no X a fila começa na 104 (90 min) e termina na 109 (15); no Y, começa na 110 (70). 3) pendentes.Sum(ordem => ordem.CalcularMinutos()) e pendentes.Count(ordem => ordem.Tecnico == ""). Não repetir o Where: se o supervisor mudar o que é pendente, muda num lugar só. ERRO comum: CalcularMinutos sem parênteses. Commit "Perguntas 1 a 3 do supervisor" e git push.');

  s = novo('ATIVIDADE', CS);
  s.addText('Parte C: cartão 4', { placeholder: 'title' });
  passos(s, ['Pessoa 2: git pull', 'Um monte para cada técnico, com todas as ordens', 'O monte inteiro se conta com parênteses vazios: monte.Count()', 'Executem. Tem um monte sem nome. Quem são?'], 0.6, 1.4, 12.1, 0.8, 0.95, 23);
  consoleTela(s, trecho(TELA('AT05_Cartao4_X'), '4. QUANTO CADA', 'Davi Reis'), 0.6, 5.3, 7.0, 1.5, 17);
  destaqueFinal2(s, 'Que gesto vem antes dos montes?', 7.8, 5.3, 4.9, 1.5, 25);
  s.addNotes('Parte C, 22 min com os dois próximos slides. Digita a Pessoa 2. A tela é a do cartão X já consertada; no Y: Carla 3 ordens, 125 min; Davi 4 ordens, 180 min. RESPOSTAS (não projetar): o monte sem nome são as ordens que ninguém pegou (X: 4 ordens, 130 min; Y: 3, 110). Antes de fazer montes, separar: ordens.Where(ordem => ordem.Tecnico != "").GroupBy(ordem => ordem.Tecnico). DEIXE EXECUTAR ANTES DE CONSERTAR. Uma frase basta: o número não diz quem trabalha melhor; uma ordem de 90 minutos e três de 15 não são a mesma coisa.');

  s = novo('ATIVIDADE', CS);
  s.addText('Parte C: cartão 5, o mural', { placeholder: 'title' });
  tabela(s, [['No mural', 'De onde vem', 'Precisa de nome?'],
    ['Numero', 'ordem.Numero', 'não'],
    ['Maquina', 'ordem.Equipamento.Nome', 'sim: Nome de quem?'],
    ['Minutos', 'ordem.CalcularMinutos()', 'sim: é um método']], 0.6, 1.4, 12.1, [2.6, 5.2, 4.3], { tam: 22, rowH: 0.65, negritoCol0: true, monoCol: 1 });
  consoleTela(s, trecho(TELA('Turno_X'), '5. O MURAL DA OFICINA', '110'), 0.6, 4.2, 6.0, 1.95, 17);
  tresCartoes(s, 6.8, 5.9, 4.2, 1.02, 0.93, [['Uma linha para cada', 'Where, Select e ToList', 'FaBars', C.accent1], ['Sem classe nova', 'new { } e pronto', 'FaMagic', C.accent2]], 19);
  destaqueFinal(s, 'Só as ordens que ninguém pegou. Mais nada.', 6.3, 0.62, 25);
  s.addNotes('A tela é a do cartão X; no Y, a 103 não aparece, porque a Carla já pegou. RESPOSTA (não projetar): ordens.Where(ordem => ordem.Tecnico == "").Select(ordem => new { ordem.Numero, Maquina = ordem.Equipamento.Nome, Minutos = ordem.CalcularMinutos() }).ToList(), um gesto em cada linha. Sem Minutos =, não compila (CS0746). Sem Maquina =, compila, mas o dado se chama Nome.');

  s = novo('ATIVIDADE', CS);
  s.addText('T1: a Carla pega a ordem 109', { placeholder: 'title' });
  codigo(s, ['ordem109.Iniciar(carla.Nome);'], 0.6, 1.35, 12.1, 0.95, 26, 'middle');
  txt(s, 'Logo depois de ordens.Add(ordem110);', { x: 0.6, y: 2.35, w: 12.1, h: 0.45, fontSize: 19, color: C.text1, valign: 'middle' });
  tabela(s, [['Quais respostas vão mudar?', '1', '2', '3', '4', '5'], ['Nosso palpite', '', '', '', '', ''], ['Na tela', '', '', '', '', '']], 0.6, 3.0, 12.1, [5.1, 1.4, 1.4, 1.4, 1.4, 1.4], { tam: 23, rowH: 0.7, negritoCol0: true });
  destaqueFinal(s, 'Marquem antes de executar.', 5.35, 0.65, 27);
  destaqueFinal(s, 'Em quantas consultas vocês mexeram?', 6.2, 0.7, 29);
  s.addNotes('É o ponto alto. RESPOSTAS (não projetar): mudam 1 (a 109 passa a Em andamento), 3 (uma a menos sem técnico: 3 no X, 2 no Y), 4 (Carla com 4 ordens: 210 min no X, 140 no Y) e 5 (a 109 sai do mural). A 2 não muda: a 109 já estava na fila, com 15 minutos. Em nenhuma consulta: o dado mudou, e as respostas mudaram sozinhas. Depois, apagar a linha. Commit "Perguntas 4 e 5 do supervisor" e git push.');

  s = novo('ATIVIDADE', CS);
  s.addText('Parte D: a pergunta da outra dupla', { placeholder: 'title' });
  passos(s, ['Escrevam uma pergunta no cartão em branco. A resposta tem que estar nos dados', 'Resolvam na mão, atrás do cartão', 'Troquem com a dupla ao lado. Pessoa 1: git pull', 'Respondam com uma consulta, no fim do programa', 'As duas duplas conferem juntas'], 0.6, 1.4, 12.1, 0.75, 0.9, 22);
  destaqueFinal(s, 'Deu diferente? “Como vocês leram a pergunta?”', 6.05, 0.85, 30);
  s.addNotes('12 min. Digita a Pessoa 1. Junte as duplas por proximidade. Perguntas que cabem nos dados: quantas ordens tem cada máquina; quantas são de torno; qual é a mais rápida. Que não cabem: quanto custou; em que dia chegou. Aí, devolva: "onde está esse dado?". Respostas diferentes quase sempre são leituras diferentes: anote o fato na ficha da dupla. Commit "A pergunta da outra dupla" e git push; a Pessoa 2 faz git pull.');

  s = novo('ATIVIDADE', CS);
  s.addText('Confiram antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['', 'A gente conferiu'],
    ['V1', 'Sem contador e sem acumulador, e a tela não mudou'],
    ['V2', 'pendentes vem de um Where e confere com a resposta a lápis'],
    ['V3', 'A fila começa pela ordem mais demorada'],
    ['V4', 'Os dois números do cartão 3 saem da lista pendentes'],
    ['V5', 'Um monte para cada técnico, e nenhum sem nome'],
    ['V6', 'O mural usa new { }, e nenhuma classe nova foi criada'],
    ['V7', 'A pergunta da outra dupla foi respondida e conferida'],
    ['V8', 'Quatro commits de hoje, e as duas pessoas digitaram']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 21, rowH: 0.57, negritoCol0: true });
  txt(s, 'Quem não digitou lê a seta em voz alta.', { x: 0.6, y: 6.55, w: 12.1, h: 0.42, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Comece aos 40 min, pela dupla mais adiantada; cerca de 4 min por dupla. Pergunte a quem não digitou aquela parte. Lista formativa, sem nota: "sim" ou "ainda não" (critério dicotômico, MSEP p. 129-133). Casos de dúvida nos Critérios, seção 5.');

  s = novo('ATIVIDADE', CS);
  s.addText('Terminou ou travou?', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.95, 1.4, 1.75, 1.55, [['Cartão extra', 'Quem precisa de atenção hoje? Peçam ao docente', 'FaStar', C.accent2], ['Terminou: AT06', 'a biblioteca de jogos. Quatro perguntas, sozinho', 'FaGamepad', C.accent3], ['Travou: AT07', 'o mesmo desafio, com o código para completar', 'FaLifeRing', C.accent1]], 20);
  rotulo(s, 'AT06: os três mais jogados', 6.8, 1.35, 5.9);
  consoleTela(s, trecho(TELA('AT06_BibliotecaDeJogos_solucao'), 'OS TRÊS MAIS JOGADOS', 'Rali do Sertão'), 6.8, 1.85, 5.9, 2.0, 18);
  codigo(s, ['.Take(3)   // só os três primeiros'], 6.8, 4.05, 5.9, 0.8, 16, 'middle');
  txt(s, 'Que gestos vêm antes do Take?', { x: 6.8, y: 5.0, w: 5.9, h: 0.8, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Cartão extra, para quem fechou V1 a V8: a lista é a inspecoes, da Aula 9. RESPOSTA (não projetar): o contrato ganha bool PrecisaDeAtencao(), e a consulta é inspecoes.Where(item => item.PrecisaDeAtencao()); saem PRENSA-08, PRENSA-11, TORNO-02 e QUADRO-01 (Gabarito, seção 5). AT06, 15 min, individual: antes do Take(3) vêm a fila e o Select. A AT07 é indicada pelo docente e substitui o enunciado da AT05; os cartões, as telas e a conferência são os mesmos.');

  // ===== E6 (48 a 52)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('ATIVIDADE', FE);
  s.addText('Qual é a consulta?', { placeholder: 'title' });
  tabela(s, [['', 'A pergunta'],
    ['A', 'Quais jogos custam menos de 50 reais?'],
    ['B', 'Quantas pessoas vêm de ônibus?'],
    ['C', 'Quem chegou primeiro, segundo e terceiro na corrida?'],
    ['D', 'Quantas horas eu joguei na semana?'],
    ['E', 'Quantas músicas tem cada artista na playlist?'],
    ['F', 'Uma lista só com o nome e o telefone do time']], 0.6, 1.35, 12.1, [0.9, 11.2], { tam: 23, rowH: 0.62, negritoCol0: true });
  destaqueFinal(s, '1 separar · 2 pôr em fila · 3 contar · 4 somar · 5 montes · 6 copiar', 5.85, 0.95, 27);
  s.addNotes('E6 · 23 min · slides 48 a 52. 5 min. Leia uma pergunta, conte 5 segundos e diga "já!": cada um mostra com os dedos o número do gesto. Uma pessoa explica. RESPOSTAS (não projetar): A 1; B 3; C 2; D 4; E 5 (a palavra "cada"); F 6. Conte as mãos erradas: é o termômetro da turma, sem registro por aluno.');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.4, 0.92, 1.07, [['A seta', 'Para cada um, eu pergunto…', C.accent1], ['ToList()', 'Fecha a resposta que é uma lista. Número não precisa', C.accent2], ['Um gesto por linha', 'E o ponto e vírgula só no fim', C.accent3], ['Key', 'O que um monte tem em comum', C.accent4], ['new { }', 'Só o que interessa, sem criar uma classe', C.accent1]], { tam: 23, tamT: 24, wT: 3.4 });
  s.addNotes('4 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com: "perguntei, separei, pus em fila. Quantas ordens a lista tem?". As mesmas dez.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula e da dupla', { placeholder: 'title' });
  tabela(s, [['A aula: verde, amarelo ou vermelho', 'A dupla: sempre, às vezes ou ainda não'],
    ['1. Sei escolher o gesto certo para uma pergunta', '4. Digitei a minha parte e expliquei o que fazia'],
    ['2. Sei escrever a consulta com a seta e explicar em voz alta', '5. Li e perguntei, sem tomar o teclado'],
    ['3. Sei copiar só o que interessa e dizer quem pode usar cada tipo de classe', '6. Quando a gente discordou, os dois falaram antes de decidir']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 22, rowH: 0.98 });
  destaqueFinal(s, 'E uma coisa que a outra pessoa fez hoje e que ajudou.', 5.75, 1.0, 29);
  s.addNotes('6 min, individual, em silêncio. As frases da dupla são as mesmas das últimas aulas. Recolha as folhas viradas para baixo. Autoavaliação (MSEP p. 129), sem nota. Depois da aula, compare as quatro folhas da mesma pessoa (Aulas 7 a 10).');

  s = novo('ESCURO', FE);
  secao(s, 'Fechou o programa. E as ordens?', 'Aula 11: as ordens ficam guardadas num arquivo. E tragam pronta a atividade para casa, com o seu elenco.', 'FaSave', '5 min. 2 para a BE-NP1b: é para trazer pronta na Aula 11, quando cada um lê o projeto de outra pessoa. 3 para o que vem: "fechem o programa. Onde foram parar as ordens que vocês iniciaram?". Sumiram. É o JSON, assunto da Aula 11. Lembre quem ficou com o diagrama para terminar. Não prometa datas (PEN-01).');

  s = novo('CONTEUDO', FE);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.1, [['Projeto', 'git status diz nothing to commit?', 'FaCheckDouble', C.accent3], ['GitHub', 'saia da conta no navegador e no Windows', 'FaSignOutAlt', C.accent4], ['Papel', 'a folha do semáforo e as cartas entregues', 'FaFileAlt', C.accent1]], 20);
  destaqueFinal(s, 'As duas pessoas saem, cada uma da sua conta.', 4.1, 1.2, 33);
  destaqueFinal(s, 'Quem precisa de computador para a atividade? Fale comigo.', 5.6, 1.0, 27);
  s.addNotes('3 min. Guia do Git, seção 27: sair no site e tirar a conta guardada no Windows. Confira computador por computador. Depois da aula: registro da dupla (Critérios, seção 9).');

  await b.salvar();
}
// Uma faixa de destaque com largura própria.
function destaqueFinal2(s, texto, x, y, w, h, tam) {
  const azul = s._slideLayout._name === 'ATIVIDADE';
  b.cartao(s, x, y, w, h, azul ? {} : { fill: C.background2, sombra: false });
  txt(s, texto, { x: x + 0.25, y, w: w - 0.5, h, fontSize: tam, bold: true, color: C.text2, valign: 'middle' });
}

montar().catch((e) => { console.error(e); process.exit(1); });
