// Gera a apresentação da Aula 1 de BE (BE-A001): 07_Programacao_Backend/Aula_001/Apresentacao.pptx
// Uso: node slides_be_a001.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). As telas do console e do Git são das execuções reais (codigo_be_a001.py, 24/12/2026).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_001');
const EXECUCOES = path.join(__dirname, 'build', 'be_a001', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a001_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 1: classes e objetos', assunto: 'Programação Back-End — BE-A001',
  rodape: 'BE · Aula 1 — Classes e objetos: dos vetores soltos à ficha da máquina · Empresa, pessoas e dados são fictícios',
  tipos: ['Jogador', 'Personagem', 'Maquina'],
});
const { pres, C, novo, txt, chip, selo, cartao, circuloIcone, imagem, codigo, consoleTela, terminal, tabela, passos, lista, destaqueFinal, parte, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI, FOLHA, CF, GABC, TELA, trecho, semVazias } = b;
const GIT = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8')).roteiro;

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 7)
  const AB = 'O começo do Back-End';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 1', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Dos vetores soltos à ficha', { placeholder: 'title' });
  s.addText('Hoje os dados de cada pessoa e de cada máquina passam a andar juntos.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Da planilha ao objeto: o cadastro da oficina', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  circuloIcone(s, 'FaIdCard', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 15 min · slides 1 a 7. Boas-vindas à unidade. Diga que nada de Lógica foi embora: vetor, for, if e Git continuam. A novidade de hoje é uma só: guardar junto o que pertence à mesma pessoa.');

  s = novo('CONTEUDO', AB);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'O elenco em três vetores: o que ficou de Lógica?', 'Papel'],
    ['2', 'Soltos ou em ficha?', 'Cartas, em grupo'],
    ['3', 'A ficha do jogador', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'Os personagens do jogo', 'Visual Studio'],
    ['5', 'O cadastro da oficina', 'Excel, Visual Studio e Terminal'],
    ['', 'Conversa, semáforo e próxima aula', '']], 0.6, 1.45, 12.1, [0.8, 7.4, 3.9], { tam: 20, rowH: 0.6, negritoCol0: true, destaque: [4] });
  s.addNotes('Leitura rápida (1 min). O desafio do dia é o 5. Os quatro anteriores existem para que ele fique fácil.');

  s = novo('CONTEUDO', AB);
  s.addText('O que é back-end?', { placeholder: 'title' });
  parte(s, 0.6, 'Front-end', 'O que você vê', ['O mapa e os botões do jogo', 'As cores e os sons', 'A lista de amigos na tela'], C.accent1, 5.95, 25, 3.85);
  parte(s, 6.75, 'Back-end', 'O que decide e guarda', ['O seu nível e os seus itens', 'Quem ganhou a partida', 'Quem pode entrar na sala'], C.accent2, 5.95, 25, 3.85);
  destaqueFinal(s, 'A tela pode mudar toda semana. Os dados precisam continuar certos.', 5.6, 1.0, 24);
  s.addNotes('Pergunte antes de mostrar: "se eu trocar de celular, por que o meu nível no jogo continua lá?". Porque ele está guardado no servidor, e não na tela. É essa parte que a turma vai construir.');

  s = novo('CONTEUDO', AB);
  s.addText('O caminho desta unidade', { placeholder: 'title' });
  emLinha(s, 1.55, 3.6, [['Objetos', 'Um programa de console, com os dados bem organizados', 'FaIdCard', C.accent2], ['API', 'O programa que responde a outros programas', 'FaExchangeAlt', C.accent1], ['Banco de dados', 'O que continua guardado quando o programa fecha', 'FaDatabase', C.accent3], ['Painel', 'Com testes, segurança e entrega', 'FaChartBar', C.accent5]], { tam: 19, tamT: 23 });
  destaqueFinal(s, 'Estamos no primeiro: objetos.', 5.6, 1.0, 26);
  s.addNotes('Mapa em 1 min, sem explicar cada parte. A unidade tem 52 aulas e 6 situações de aprendizagem (Plano de Ensino v0.1). O que a turma precisa guardar: tudo começa por dados bem organizados.');

  s = novo('CONTEUDO', AB);
  s.addText('Na semana passada, na oficina', { placeholder: 'title' });
  await imagem(s, FOLHA('planilha_maquinas.png'), 0.6, 1.45, 7.5, 2.4, 'Planilha da oficina com três prensas: limites 70, 80 e 95 graus e o status de cada uma', { esquerda: true, topo: true });
  txt(s, 'Pela planilha, 90 °C na PRENSA-08 é normal. E pela máquina?', { x: 0.6, y: 3.75, w: 7.5, h: 1.3, fontSize: 25, bold: true, color: C.accent4, valign: 'middle' });
  tresCartoes(s, 8.4, 4.3, 1.45, 1.22, 1.1, [['Alguém organizou', 'só a coluna dos limites', 'FaSortAmountDown', C.accent2], ['A PRENSA-08', 'chegou a 90 °C', 'FaThermometerHalf', C.accent4], ['Ninguém estranhou', 'a planilha diz 95', 'FaEyeSlash', C.accent5]], 18);
  destaqueFinal(s, 'Os dados continuam lá. Só que na linha errada.', 5.6, 1.0, 26);
  s.addNotes('É a história da SA1 (BE-SA1, seção 9). Empresa e dados fictícios. Não diga ainda quais são os limites certos: a turma vai descobrir com as placas na AT05. Pergunte: "a planilha avisou alguém?". Não: ela não sabe que os dados se separaram.');

  s = novo('CONTEUDO', AB);
  s.addText('O pedido do supervisor', { placeholder: 'title' });
  destaqueFinal(s, '“Quero um cadastro em que os dados de cada máquina andem juntos.”', 1.45, 1.15, 26);
  tabela(s, [['Aula', 'O que o cadastro ganha'], ['1 (hoje)', 'A ficha da máquina: a classe Maquina'], ['2', 'O que a máquina sabe fazer'], ['3', 'O dado protegido: valor sem sentido não entra'], ['4 e 5', 'A ordem de serviço e o desenho das classes'], ['6', 'Testes e entrega da SA1']], 0.6, 2.95, 12.1, [2.4, 9.7], { tam: 21, rowH: 0.6, negritoCol0: true, destaque: [1] });
  s.addNotes('A SA1 tem 6 aulas e termina com uma prova prática (Aula 6). A avaliação de hoje é diagnóstica e formativa: não há nota.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta de hoje', { placeholder: 'title' });
  terminal(s, ['BE', '├── Aula01                     os treinos de hoje', '│   ├── AT01_ElencoDoTime', '│   ├── AT04_PersonagensDoJogo', '│   └── ...', '└── SA1_CadastroDaOficina      a oficina (AT05)'], 0.6, 1.5, 7.6, 3.0, 17);
  passos(s, ['Crie a pasta BE, ao lado da LOG', 'Dentro dela, crie a Aula01', 'Copie os arquivos da aula'], 8.5, 1.5, 4.2, 0.92, 1.04, 18);
  destaqueFinal(s, 'O projeto da oficina fica fora da Aula01: ele vai crescer por seis aulas.', 5.2, 1.0, 23);
  s.addNotes('3 min. O .zip traz as pastas Codigo_Fonte e a planilha. O SA1_CadastroDaOficina só é copiado na AT05, Parte B: hoje de manhã ninguém mexe nele.');

  // ===== E2 (8 a 11)
  const DI = 'O que ficou de Lógica';
  pres.addSection({ title: DI });
  aberturaAtividade(DI, { n: 1, titulo: 'O elenco em três vetores', formato: 'AT01 · individual, no papel e depois na tela · 20 min', icone: 'FaPencilAlt', avaliacao: true,
    ensinado: ['Ler um vetor pela posição', 'Percorrer com o for', 'Acumular e filtrar', 'Sem nota: é para saber por onde começar'], ferramenta: ['Papel e lápis, por 12 minutos', 'Depois, o Visual Studio, para conferir'],
    esperado: ['Escrever a tela antes de executar', 'Corrigir com outra cor', 'Perceber que um jogador está em três lugares'], conduzir: 'silêncio nos 12 minutos. Quem termina antes relê a pergunta 6.',
    notas: 'E2 · 20 min · slides 8 a 11. Avaliação diagnóstica (MSEP p. 125 e 152). Diga com todas as letras: não vale nota. Quem errar mostra ao docente o que retomar.' });

  s = novo('ATIVIDADE', DI);
  s.addText('Leia sem executar', { placeholder: 'title' });
  codigo(s, CF('AT01_ElencoDoTime'), 0.6, 1.5, 12.1, 5.1, 20, 'middle');
  s.addNotes('Deixe este slide na tela durante os 12 minutos. O acento e o traço fazem parte da resposta da pergunta 3. Total esperado: 24 gols.');

  s = novo('ATIVIDADE', DI);
  s.addText('Responda no caderno', { placeholder: 'title' });
  tabela(s, [['', 'A pergunta'], ['1', 'Quantas linhas aparecem na tela?'], ['2', 'Quanto vale nomes[2]?'], ['3', 'Escreva a terceira linha da tela, igualzinha'], ['4', 'Quanto aparece no total?'], ['5', 'Só quem fez 5 gols ou mais: que if falta?'], ['6', 'A Eva entrou no time. Em quantos lugares você mexe?']], 0.6, 1.45, 12.1, [0.9, 11.2], { tam: 23, rowH: 0.74, negritoCol0: true });
  s.addNotes('RESPOSTAS (não projetar). 1: cinco linhas, quatro jogadores e o total. 2: Caio. 3: "8 - Caio: 5 gols". 4: 24. 5: if (gols[i] >= 5). 6: em três lugares, um em cada vetor. Se esquecer um, o programa para com IndexOutOfRangeException depois da quarta linha (testado).');

  s = novo('ATIVIDADE', DI);
  s.addText('Agora confira na tela', { placeholder: 'title' });
  passos(s, ['Abra o projeto AT01_ElencoDoTime e execute', 'Compare com a sua folha, linha por linha', 'Corrija com outra cor. Não apague', 'Levante a mão: qual pergunta foi a mais difícil?'], 0.6, 1.5, 12.1, 0.9, 1.05, 22);
  destaqueFinal(s, 'Um jogador, três vetores. O que liga um ao outro?', 5.85, 0.95, 26);
  s.addNotes('8 min. Conte as mãos em cada pergunta e use a tabela da seção 2 dos Critérios para decidir o que retomar. A resposta da pergunta do rodapé: só a posição. Se a posição se perde, a ligação acaba. É o gancho da dinâmica.');

  // ===== E3 (12 a 18)
  const DN = 'Soltos ou em ficha?';
  pres.addSection({ title: DN });
  aberturaAtividade(DN, { n: 2, titulo: 'Soltos ou em ficha?', formato: 'AT02 · dinâmica, em grupos de quatro · 18 min', icone: 'FaIdCard',
    ensinado: ['Por que os dados de uma pessoa andam juntos', 'A ideia de modelo e de ficha preenchida'], ferramenta: ['Envelope A: 12 cartas soltas', 'Envelope B: fichas', 'Sem computador'],
    esperado: ['Ver três linhas ficarem erradas na rodada A', 'Ver nenhuma ficar errada na rodada B', 'Dizer por quê com as próprias palavras'], conduzir: 'não avise que vai dar errado. Deixe o grupo ler as linhas em voz alta e descobrir.',
    notas: 'E3 · 25 min · slides 12 a 18: dinâmica 18 min e conversa 7 min. Dinâmica de grupo (MSEP p. 121). Entregue só o envelope A. O B fica com você até a rodada B.' });

  s = novo('ATIVIDADE', DN);
  s.addText('Cada um cuida de um vetor', { placeholder: 'title' });
  tresAoLado(s, 1.5, 1.6, [['Nomes', 'quatro cartas azuis', 'FaUser', C.accent1], ['Camisas', 'quatro cartas laranja', 'FaTshirt', C.accent2], ['Gols', 'quatro cartas verdes', 'FaFutbol', C.accent3]], 19);
  cartao(s, 0.6, 3.4, 12.1, 1.3);
  circuloIcone(s, 'FaBullhorn', 0.85, 3.65, 0.8, C.accent5);
  txt(s, [{ text: 'Narrador: ', options: { bold: true, color: C.text2 } }, { text: 'lê as ordens, preenche a tabela e lê o resultado em voz alta.' }], { x: 1.95, y: 3.4, w: 10.5, h: 1.3, fontSize: 21, valign: 'middle' });
  destaqueFinal(s, 'Montem as linhas do time na mesa, na ordem da Atividade 1.', 5.1, 1.1, 25);
  s.addNotes('2 min para combinar os papéis e montar. Trio: o narrador também cuida das camisas. Grupo de cinco: dois narradores, um lê e outro escreve. A regra importante: cada um só mexe nas próprias cartas.');

  s = novo('ATIVIDADE', DN);
  s.addText('Rodada A — cartas soltas', { placeholder: 'title' });
  destaqueFinal(s, 'Ordem: “Organizem os gols, do maior para o menor.”', 1.45, 1.15, 30);
  passos(s, ['Só quem cuida dos gols mexe, e só nas cartas de gols', 'Leiam cada linha em voz alta e preencham a tabela', 'Somem os gols da mesa. O total mudou?', 'A Eva chegou: camisa 7, 12 gols. Quantas cartas novas?'], 0.6, 2.95, 12.1, 0.8, 0.95, 21);
  s.addNotes('7 min. RESPOSTAS (não projetar): os gols ficam 9, 7, 5, 3. Ana, Bia e Duda ficam erradas. O Caio fica certo por sorte, porque o 5 já estava no lugar. O total continua 24. A Eva pede 3 cartas novas. Pergunta para os grupos: "se eu só olhasse o total, perceberia?".');

  s = novo('ATIVIDADE', DN);
  s.addText('Rodada B — em ficha', { placeholder: 'title' });
  destaqueFinal(s, 'A mesma ordem: “Organizem os gols, do maior para o menor.”', 1.45, 1.15, 28);
  passos(s, ['Montem o time com as fichas preenchidas', 'Cumpram a ordem. Alguma linha ficou errada?', 'A Eva chegou. Usem uma ficha em branco', 'Completem as duas frases do fim'], 0.6, 2.95, 12.1, 0.8, 0.95, 21);
  s.addNotes('5 min. Troque o envelope A pelo B. A ordem é igual, mas a ficha vai inteira: nenhuma linha errada, e a Eva é uma ficha só. Frases do fim, em resposta livre: a ficha em branco serve para fazer as outras (é o modelo); a ficha preenchida é um jogador de verdade.');

  s = novo('CONTEUDO', DN);
  s.addText('O que aconteceu na mesa', { placeholder: 'title' });
  await imagem(s, AI('vetores_soltos.png'), 0.6, 1.4, 12.1, 4.2, 'À esquerda, os dados certos. À direita, só os gols foram organizados, e três jogadores ficaram com o gol de outro', { moldura: false });
  destaqueFinal(s, 'O programa não avisa. O total continua 24. O erro parece verdade.', 5.8, 0.95, 25);
  s.addNotes('2 min. Só mostre depois da dinâmica. Existe o projeto Exemplo_SoOsGolsMudaram com esta situação. A Duda, artilheira, virou a última. Volte à oficina: é o que aconteceu com os limites das prensas.');

  s = novo('CONTEUDO', DN);
  s.addText('Um modelo, quantas fichas você quiser', { placeholder: 'title' });
  await imagem(s, AI('modelo_e_fichas.png'), 0.6, 1.4, 12.1, 4.4, 'A ficha em branco é a classe Jogador. As fichas preenchidas são os objetos ana e bia', { moldura: false });
  destaqueFinal(s, 'Quem cria uma ficha nova é a palavra new.', 5.95, 0.85, 26);
  s.addNotes('3 min. Segure uma ficha em branco e uma preenchida, as da dinâmica. A em branco é a classe: ela não tem os dados de ninguém. As preenchidas são os objetos.');

  s = novo('CONTEUDO', DN);
  s.addText('Três palavras novas', { placeholder: 'title' });
  linhas(s, 1.5, 1.15, 1.32, [['Classe', 'O modelo da ficha: diz quais campos existem', C.accent1], ['Objeto', 'Uma ficha criada e preenchida: ana, bia, caio', C.accent2], ['Atributo', 'Um campo da ficha: Nome, Camisa, Gols', C.accent3]], { tam: 23, tamT: 26 });
  destaqueFinal(s, 'No perfil do seu jogo favorito: o que é a classe? O que é o objeto?', 5.7, 1.05, 24);
  s.addNotes('2 min. A tela "criar perfil", vazia, é a classe. O perfil de cada um é um objeto. Os atributos: apelido, nível, pontos. Outros exemplos, se precisar: a matrícula da escola, a ficha da academia. Programação orientada a objetos é organizar o programa assim.');

  // ===== E4 (19 a 30)
  const FI = 'Da ficha ao código';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('A ficha em branco, em C#', { placeholder: 'title' });
  await imagem(s, AI('partes_da_classe.png'), 0.6, 1.4, 12.1, 4.1, 'As partes da classe Jogador: o nome, no singular e com maiúscula, e os atributos com os tipos', { moldura: false });
  destaqueFinal(s, 'public: o resto do programa pode usar este campo. Na Aula 3, a ficha se protege.', 5.8, 0.95, 23);
  s.addNotes('E4 · 45 min · slides 19 a 28: exposição 10 min e AT03 35 min. Leia de cima para baixo. O texto começa com "" para não ficar sem valor. O número já começa com 0. Não aprofunde o public: diga só a frase do rodapé.');

  s = novo('CONTEUDO', FI);
  s.addText('Criar e preencher', { placeholder: 'title' });
  await imagem(s, AI('codigo_preenche_a_ficha.png'), 0.6, 1.4, 12.1, 4.0, 'Cada linha do código preenche um campo da ficha da Ana', { moldura: false });
  destaqueFinal(s, 'ana.Nome: da ficha ana, o Nome. Leia em voz alta.', 5.75, 1.0, 27);
  s.addNotes('4 min. Faça a turma ler em voz alta: "da ficha ana, a Camisa"; "da ficha ana, os Gols". Essa leitura evita o erro mais comum, que é escrever Jogador.Nome.');

  s = novo('CONTEUDO', FI);
  s.addText('Onde cada coisa fica', { placeholder: 'title' });
  codigo(s, CF('Exemplo_UmaFicha'), 0.6, 1.45, 8.6, 5.2, 14.5, 'middle');
  tresCartoes(s, 9.5, 3.2, 1.45, 2.65, 2.45, [['Em cima, o programa', 'Cria a ficha, preenche e mostra', 'FaPlay', C.accent2], ['No fim, o modelo', 'A classe é a última coisa do arquivo', 'FaIdCard', C.accent1]], 19);
  s.addNotes('2 min. Regra de hoje: a classe fica no fim do Program.cs. Se ela vier antes, o compilador reclama (CS8803). Na Aula 4, cada classe ganha o próprio arquivo. Se perguntarem "por que o programa usa Jogador antes de ele aparecer?": o C# lê o arquivo inteiro antes de executar.');

  aberturaAtividade(FI, { n: 3, titulo: 'A ficha do jogador', formato: 'AT03 · individual, junto com o docente · 35 min', icone: 'FaLaptopCode',
    ensinado: ['Escrever uma classe', 'Criar objetos com new', 'Preencher, mostrar e mudar um dado', 'Acrescentar um atributo'], ferramenta: ['Visual Studio, projeto novo', 'AT03_FichaDoJogador, na pasta BE\\Aula01'],
    esperado: ['Executar a cada passo', 'Duas fichas com a mesma classe', 'Saber em que lugar entra um dado novo'], conduzir: 'escreva junto, no projetor. Só avance quando a maioria tiver a tela do passo.',
    notas: 'AT03 · 35 min · slides 22 a 28. Tempo dos passos: 8, 7, 5, 4, 4 e 7. Solução: AT03_FichaDoJogador_solucao.' });

  const J = CF('Exemplo_DuasFichas');
  s = novo('ATIVIDADE', FI);
  s.addText('Passo 1 — O modelo', { placeholder: 'title' });
  codigo(s, ['// AT03 - A ficha do jogador (prática guiada)', ''].concat(trecho(J, 'class Jogador', '}')), 0.6, 1.5, 7.7, 3.7, 18, 'middle');
  tresCartoes(s, 8.6, 4.1, 1.5, 1.27, 1.13, [['Projeto novo', 'Aplicativo do Console', 'FaPlusCircle', C.accent1], ['Apague tudo', 'e escreva o modelo', 'FaEraser', C.accent1], ['Não execute ainda', 'só existe o modelo', 'FaHandPaper', C.accent4]], 18);
  destaqueFinal(s, 'Quantos jogadores existem agora?', 5.5, 1.1, 28);
  s.addNotes('8 min. Resposta: nenhum. Só existe a ficha em branco. Quem executar vê o erro CS5001: o programa não tem nada para fazer. Não é um erro de digitação. Siga para o passo 2.');

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 2 — A primeira ficha', { placeholder: 'title' });
  codigo(s, trecho(CF('Exemplo_UmaFicha'), 'Jogador ana', 'Console.WriteLine'), 0.6, 1.5, 12.1, 2.9, 20, 'middle');
  consoleTela(s, TELA('Exemplo_UmaFicha'), 0.6, 4.65, 5.6, 0.9, 20);
  txt(s, 'Escreva acima da classe. Depois execute.', { x: 6.6, y: 4.65, w: 6.1, h: 0.9, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  destaqueFinal(s, 'Que palavra criou a ficha? Que sinal escolhe o campo?', 5.85, 0.95, 25);
  s.addNotes('7 min. new criou a ficha. O ponto escolhe o campo. Quando digitarem "ana." o Visual Studio mostra a lista com Camisa, Gols e Nome: aponte isso no projetor. A lista veio da classe que eles escreveram.');

  s = novo('ATIVIDADE', FI);
  s.addText('Passos 3 e 4 — Outra ficha e um gol', { placeholder: 'title' });
  parte(s, 0.6, 'Passo 3 · 5 min', 'A Bia', ['Camisa 4, 3 gols', 'Mostre as duas'], C.accent1, 5.95, 21);
  consoleTela(s, TELA('AT03_passo3'), 0.9, 4.2, 5.35, 1.2, 18);
  parte(s, 6.75, 'Passo 4 · 4 min', 'Gol da Ana!', ['Antes das linhas que mostram:'], C.accent2, 5.95, 21);
  codigo(s, ['ana.Gols = ana.Gols + 1;'], 7.05, 3.05, 5.35, 0.8, 18, 'middle');
  txt(s, 'Antes de executar: os gols da Bia mudam?', { x: 7.05, y: 4.2, w: 5.35, h: 1.2, fontSize: 23, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Você escreveu a classe de novo?', { x: 0.9, y: 5.65, w: 5.35, h: 0.8, fontSize: 19, valign: 'middle' });
  s.addNotes('9 min. A classe não é escrita de novo: um modelo, duas fichas. No passo 4, peça as mãos antes de executar: "muda" ou "não muda"? Não muda. Cada objeto tem os seus dados. A tela fica 8 e 3. Anote quantos acertaram (Critérios, seção 7).');

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 5 — A ficha em branco', { placeholder: 'title' });
  codigo(s, ['Jogador caio = new Jogador();', 'Console.WriteLine($"{caio.Camisa} - {caio.Nome}: {caio.Gols} gols");'], 0.6, 1.6, 12.1, 1.5, 19, 'middle');
  tresAoLado(s, 3.45, 1.7, [['Escreva', 'no fim, antes da classe', 'FaPencilAlt', C.accent1], ['Execute', 'e anote o que aparece', 'FaPlay', C.accent3], ['Apague', 'essas duas linhas', 'FaEraser', C.accent4]], 20);
  destaqueFinal(s, 'O 0 é de verdade ou alguém esqueceu de preencher?', 5.6, 1.1, 27);
  s.addNotes('4 min. Se houver tempo, mostre a ficha por dentro na janela Locais do depurador (Material Teórico, seção 11). Aparece "0 - : 0 gols": o texto está vazio, e os números valem 0. O programa não sabe a diferença entre "fez 0 gols" e "ninguém preencheu". Guarde esta pergunta: na Aula 2, o construtor resolve.');

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 6 — Um campo novo no modelo', { placeholder: 'title' });
  passos(s, ['Na classe: public string Posicao = "";', 'A Ana é atacante. A Bia é goleira', 'Mostre a posição no fim de cada linha'], 0.6, 1.5, 7.0, 0.95, 1.1, 20);
  consoleTela(s, TELA('AT03_FichaDoJogador_solucao'), 7.9, 1.5, 4.8, 1.25, 18);
  tresCartoes(s, 7.9, 4.8, 2.95, 1.7, 1.7, [['No modelo', 'em quantos lugares você mexeu?', 'FaQuestion', C.accent2]], 20);
  destaqueFinal(s, 'Na Atividade 1, um dado novo pedia um vetor novo. E aqui?', 5.3, 1.1, 26);
  s.addNotes('7 min. Resposta: uma linha no modelo. Todas as fichas ganham o campo. Se alguém escrever ana.Posicao antes de mudar a classe, aparece CS1061: o campo ainda não existe no modelo. É um erro ótimo para mostrar no projetor.');

  s = novo('CONTEUDO', FI);
  s.addText('Leia o erro antes de chamar', { placeholder: 'title' });
  tabela(s, [['O que você escreveu', 'O que o Visual Studio diz', 'O que falta'], ['Jogador ana;', 'Uso de variável local não atribuída "ana"', 'criar a ficha: = new Jogador()'], ['Jogador.Nome = "Ana";', 'Uma referência de objeto é necessária...', 'dizer de quem é: ana.Nome'], ['ana.nome = "Ana";', 'não contém uma definição para "nome"', 'a letra maiúscula: Nome'], ['string Nome = "";', 'é inacessível devido ao seu nível de proteção', 'a palavra public']], 0.6, 1.45, 12.1, [3.6, 4.9, 3.6], { tam: 18, rowH: 0.78, monoCol: 0 });
  destaqueFinal(s, 'A mensagem diz a linha. Comece por ela.', 5.85, 0.95, 26);
  s.addNotes('Slide de consulta durante a AT03. Todas as mensagens são reais (testadas). A lista completa está no Material Teórico, seção 15, e no Gabarito, seção 8.');

  s = novo('ESCURO', FI);
  secao(s, 'Intervalo', '15 minutos. Na volta: três personagens com os níveis trocados.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Aproveite para ver quem não terminou o passo 6 e deixar o AT04_PersonagensDoJogo aberto no projetor.');

  // ===== E5 (31 a 37)
  const VF = 'Um vetor de fichas';
  pres.addSection({ title: VF });
  s = novo('CONTEUDO', VF);
  s.addText('O vetor agora guarda fichas inteiras', { placeholder: 'title' });
  await imagem(s, AI('vetor_de_fichas.png'), 0.6, 1.4, 12.1, 3.7, 'O vetor time tem quatro posições, e cada uma guarda uma ficha inteira', { moldura: false });
  codigo(s, ['Jogador[] time = { ana, bia, caio, duda };'], 0.6, 5.3, 12.1, 0.75, 20, 'middle');
  txt(s, 'E o time[0].Nome? E o time[3].Camisa?', { x: 0.6, y: 6.2, w: 12.1, h: 0.6, fontSize: 24, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  s.addNotes('E5 · 30 min · slides 30 a 35: AT04 25 min e demonstração 5 min. Este slide e o próximo entram no começo da Parte B da AT04. Pergunte: "qual é o time[0].Nome? E o time[3].Camisa?". Ana e 11.');

  aberturaAtividade(VF, { n: 4, titulo: 'Os personagens do jogo', formato: 'AT04 · individual, junto com o docente · 25 min', icone: 'FaGamepad',
    ensinado: ['Trocar três vetores por um vetor de fichas', 'Percorrer com o for de sempre', 'Contar com uma condição'], ferramenta: ['Visual Studio', 'O projeto AT04_PersonagensDoJogo'],
    esperado: ['Achar os níveis trocados', 'Criar a classe Personagem sozinho', 'Apagar os vetores antigos sem medo'], conduzir: 'a classe e o primeiro personagem junto; o segundo e o terceiro, cada um no seu ritmo.',
    notas: 'AT04 · 25 min: Parte A 5, Parte B 13, Parte C 7. Solução: AT04_PersonagensDoJogo_solucao.' });

  s = novo('ATIVIDADE', VF);
  s.addText('Parte A — O que está errado?', { placeholder: 'title' });
  txt(s, 'Na tela do jogo', { x: 0.6, y: 1.4, w: 5.8, h: 0.45, fontSize: 20, bold: true, color: C.accent3, valign: 'middle' });
  tabela(s, [['Personagem', 'Nível', 'Vida'], ['Lia', '5', '80'], ['Theo', '12', '60'], ['Kai', '9', '100']], 0.6, 1.95, 5.8, [2.8, 1.5, 1.5], { tam: 22, rowH: 0.62, negritoCol0: true });
  txt(s, 'No programa', { x: 6.9, y: 1.4, w: 5.8, h: 0.45, fontSize: 20, bold: true, color: C.accent4, valign: 'middle' });
  consoleTela(s, TELA('AT04_PersonagensDoJogo'), 6.9, 1.95, 5.8, 2.48, 21);
  destaqueFinal(s, 'Quem está com o nível errado? O programa avisou?', 5.2, 1.2, 28);
  s.addNotes('5 min. RESPOSTA (não projetar): os três. A ordem dos níveis virou 12, 9, 5; o certo é Lia 5, Theo 12, Kai 9. As vidas estão certas. O programa não avisou.');

  s = novo('ATIVIDADE', VF);
  s.addText('Parte B — Um personagem, uma ficha', { placeholder: 'title' });
  passos(s, ['No fim: a classe Personagem, com Nome, Nivel e Vida', 'Acima: lia, theo e kai, com os valores da tela do jogo', 'Um vetor só: Personagem[] grupo = { lia, theo, kai };', 'No for: nomes[i] vira grupo[i].Nome', 'Apague os três vetores antigos e execute'], 0.6, 1.5, 12.1, 0.86, 0.99, 21);
  s.addNotes('13 min. Escreva junto a classe e a lia. Os outros dois, cada um faz. No item 4, faça uma troca no projetor e execute; o nível e a vida ficam com eles. Se ao apagar os vetores aparecer CS0103 (o nome não existe), ainda há uma linha usando o vetor antigo: é a mensagem que ajuda a achar.');

  s = novo('ATIVIDADE', VF);
  s.addText('Parte C — Quem pode ir à missão?', { placeholder: 'title' });
  consoleTela(s, TELA('AT04_PersonagensDoJogo_solucao'), 0.6, 1.5, 6.6, 2.7, 20);
  tresCartoes(s, 7.6, 5.1, 1.5, 0.94, 0.82, [['Nível 9 ou mais', '', 'FaFlag', C.accent2], ['Um contador, antes do for', '', 'FaCalculator', C.accent1], ['Um if, dentro do for', '', 'FaCodeBranch', C.accent3]], 19);
  destaqueFinal(s, 'Alguém organizou o grupo pelo nível. O nome acompanha?', 5.0, 1.3, 28);
  s.addNotes('7 min. O if: if (grupo[i].Nivel >= 9). O contador é o mesmo de Lógica. Resposta da pergunta: acompanha, porque a ficha vai inteira. A demonstração a seguir prova isso.');

  s = novo('CONTEUDO', VF);
  s.addText('Demonstração — Trocar de lugar', { placeholder: 'title' });
  await imagem(s, AI('troca_de_lugar.png'), 0.6, 1.35, 12.1, 3.6, 'Ana na posição 0 e Duda na 1. Depois da troca, as fichas mudam de lugar inteiras', { moldura: false });
  consoleTela(s, TELA('Demonstracao_TrocaDeLugar'), 0.6, 5.1, 5.0, 1.05, 18);
  txt(s, 'antes e depois', { x: 5.65, y: 5.1, w: 2.0, h: 1.05, fontSize: 16, color: C.accent5, align: 'center', valign: 'middle' });
  consoleTela(s, TELA('Demonstracao_TrocaDeLugar_pronta'), 7.7, 5.1, 5.0, 1.05, 18);
  txt(s, 'Mudou o lugar. Nenhum gol trocou de dono.', { x: 0.6, y: 6.25, w: 12.1, h: 0.6, fontSize: 23, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  s.addNotes('5 min. Projeto Demonstracao_TrocaDeLugar. O docente digita três linhas depois do vetor: Jogador guardada = fila[0]; fila[0] = fila[1]; fila[1] = guardada; e executa. O aluno só assiste: a ordenação completa não é assunto desta aula. Mostre com as fichas de papel: para trocar duas de lugar, uma fica na mão.');

  // ===== E6 (38 a 48)
  const OF = 'O cadastro da oficina';
  pres.addSection({ title: OF });
  s = novo('CONTEUDO', OF);
  s.addText('A tela que o supervisor quer', { placeholder: 'title' });
  consoleTela(s, TELA('SA1_CadastroDaOficina_aula01'), 0.6, 1.5, 12.1, 2.8, 22);
  tresAoLado(s, 4.55, 1.3, [['Limite', 'o da placa', 'FaThermometerHalf', C.accent4], ['Ano', 'um dado a mais', 'FaCalendarCheck', C.accent1], ['Contagem', 'com o if', 'FaCalculator', C.accent3]], 18);
  destaqueFinal(s, 'Cada linha desta tabela é uma ficha.', 6.05, 0.8, 25);
  s.addNotes('E6 · 75 min · slides 36 a 46: introdução 10 min e AT05 65 min. Mostre a tela final primeiro: o aluno trabalha melhor quando sabe aonde quer chegar. Os limites aparecem aqui porque são o resultado esperado; quais estavam errados na planilha é a turma que descobre.');

  s = novo('CONTEUDO', OF);
  s.addText('É o mesmo caminho do treino', { placeholder: 'title' });
  tabela(s, [['No treino', 'Na oficina'], ['class Jogador', 'class Maquina'], ['Nome, Camisa, Gols', 'Nome, LimiteDeTemperatura, Status'], ['ana, bia, caio', 'prensa02, prensa05, prensa08'], ['Jogador[] time', 'Maquina[] maquinas']], 0.6, 1.45, 12.1, [4.8, 7.3], { tam: 23, rowH: 0.78 });
  destaqueFinal(s, 'Se travar, abra o Exemplo_TimeDeFichas ao lado.', 5.65, 1.0, 26);
  s.addNotes('2 min. Deixe o Exemplo_TimeDeFichas aberto no projetor durante o desafio. A forma é igual; só muda o assunto.');

  s = novo('CONTEUDO', OF);
  s.addText('De quem é este dado?', { placeholder: 'title' });
  tabela(s, [['No futebol', 'Do jogador', 'Da partida', 'Por quê'], ['Número da camisa', 'X', '', 'É da pessoa: vale em todas as partidas'], ['Data do jogo', '', 'X', 'Mudou o jogo, mudou a data'], ['Titular ou reserva', 'X', '', 'É a situação da pessoa'], ['Marcada ou encerrada', '', 'X', 'É a situação do jogo']], 0.6, 1.45, 12.1, [3.5, 1.7, 1.7, 5.2], { tam: 20, rowH: 0.7, negritoCol0: true });
  destaqueFinal(s, 'Os dois últimos se chamam “status”. São dados diferentes, um em cada ficha.', 5.4, 1.15, 23);
  s.addNotes('4 min. É a preparação da Parte A da AT05, em que o status aparece duas vezes: "Operando" é da máquina; "Concluída" é da ordem. Não dê o exemplo da oficina: use só o do futebol. Este raciocínio é o pensamento analítico (BE-CS02).');

  aberturaAtividade(OF, { n: 5, titulo: 'O cadastro da oficina', formato: 'AT05 · desafio da SA1, individual · 65 min', icone: 'FaIndustry',
    ensinado: ['Achar o defeito de uma planilha', 'Decidir de quem é cada dado', 'Criar a classe Maquina e três objetos'], ferramenta: ['Excel, para ler a planilha', 'Visual Studio', 'Terminal, para o Git'],
    esperado: ['Os três limites corrigidos pela placa', 'Nenhum vetor paralelo no fim', 'Dois commits: o antes e o depois'], conduzir: 'uma parte de cada vez. Quem não terminou a Parte C em 45 minutos vai para a AT07.',
    notas: 'AT05 · 65 min: A 15, B 10, C 16, D 10, E 7, F 7. Confira V1 a V6 no computador do aluno (Critérios, seção 3). Solução: SA1_CadastroDaOficina_aula01.' });

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A — A planilha e a placa', { placeholder: 'title' });
  await imagem(s, FOLHA('placas_das_maquinas.png'), 0.6, 1.4, 12.1, 3.2, 'Placas das três prensas, com o limite de temperatura e o ano de fabricação', { moldura: false });
  passos(s, ['Abra a planilha, aba Maquinas. Compare com as placas', 'Aba Ordens: de quem é cada dado? Escreva o porquê'], 0.6, 4.75, 7.9, 0.85, 1.0, 19);
  tresCartoes(s, 8.8, 3.9, 4.75, 1.0, 1.85, [['A placa está certa', 'é do fabricante', 'FaCheckCircle', C.accent3]], 19);
  s.addNotes('15 min. RESPOSTAS (não projetar). Os três limites da planilha estão errados: 70, 80 e 95; o certo é 80, 95 e 70. A PRENSA-08 a 90 °C parecia normal pela planilha (95), mas passou do limite da placa (70). Alguém organizou só a coluna do limite, do menor para o maior. Da máquina: limite, ano, status Operando/Em manutenção. Da ordem: serviço, técnico, status Aberta/Concluída.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B — O programa antigo e o primeiro commit', { placeholder: 'title' });
  const PSB = (c) => `PS BE\\SA1_CadastroDaOficina> ${c}`;
  terminal(s, [PSB('git init'), PSB('dotnet new gitignore'), PSB('git config user.name "Ana Souza"'), PSB('git config user.email "ana.souza@example.com"'), PSB('git add .'), PSB('git commit -m "Programa antigo da oficina: um vetor para cada coluna"')].concat(GIT[5].saida.split('\n').slice(0, 2)), 0.6, 1.5, 12.1, 3.3, 15.5);
  tresAoLado(s, 5.0, 1.15, [['A pasta certa', 'a do Program.cs', 'FaFolderOpen', C.accent1], ['O seu nome', 'e o seu e-mail', 'FaUserEdit', C.accent2], ['git status', 'precisa estar limpo', 'FaCheck', C.accent3]], 17);
  txt(s, 'Por que gravar o programa errado? Para comparar o antes e o depois.', { x: 0.6, y: 6.25, w: 12.1, h: 0.6, fontSize: 21, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  s.addNotes('10 min. São os comandos da Aula 9 de Lógica (Guia do Git, seção 19). Resposta real. Se o Visual Studio salvou um arquivo de solução na pasta, aparecem 4 arquivos em vez de 3. Também está certo. O git config sem --global vale só para esta pasta: os computadores do laboratório são de todos.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C — A ficha da máquina', { placeholder: 'title' });
  passos(s, ['No fim do Program.cs: a classe Maquina, com três atributos', 'Depois dos comentários: prensa02, prensa05 e prensa08', 'O limite vem da placa. O status vem da planilha', 'Teste: mostre só os três limites', 'Deu certo? Apague as linhas de teste'], 0.6, 1.5, 8.6, 0.86, 0.99, 20);
  consoleTela(s, TELA('AT05_parteC'), 9.6, 1.5, 3.1, 1.7, 22);
  tresCartoes(s, 9.6, 3.1, 3.5, 1.4, 2.85, [['Um passo por vez', 'Teste antes de mexer na tabela', 'FaWalking', C.accent2]], 17);
  s.addNotes('16 min. É a parte que mais pede ajuda. O tipo dos atributos: string, int e string. Quem copia as quatro linhas de uma ficha para a outra costuma esquecer de trocar o nome da variável em uma delas: o teste dos três limites mostra isso.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D — Um vetor só', { placeholder: 'title' });
  tabela(s, [['Estava', 'Fica'], ['nomes.Length', 'maquinas.Length'], ['{nomes[i],-10}', '{maquinas[i].Nome,-10}'], ['{limites[i],6}', '?'], ['{status[i]}', '?']], 0.6, 1.5, 7.4, [3.4, 4.0], { tam: 20, rowH: 0.66, monoCol: 1 });
  tresCartoes(s, 8.3, 4.4, 1.5, 1.14, 1.0, [['Uma troca', 'e execute', 'FaExchangeAlt', C.accent1], ['Outra troca', 'e execute', 'FaExchangeAlt', C.accent1], ['No fim', 'apague os três vetores', 'FaEraser', C.accent4]], 18);
  destaqueFinal(s, 'Apagou e apareceu um erro? Alguém ainda usa o vetor antigo. A mensagem diz onde.', 5.4, 1.15, 23);
  s.addNotes('10 min. Os dois pontos de interrogação são {maquinas[i].LimiteDeTemperatura,6} e {maquinas[i].Status}. O -10 e o 6 continuam: são o alinhamento, que a turma já usa desde a tabela de Lógica. O erro ao apagar cedo demais é o CS0103.');

  s = novo('ATIVIDADE', OF);
  s.addText('Partes E e F — Mais um dado e o segundo commit', { placeholder: 'title' });
  parte(s, 0.6, 'Parte E · 7 min', 'O ano e a contagem', ['O ano, no modelo e em cada ficha', 'Na tabela: {maquinas[i].Ano,7}', 'O contador das que estão "Em manutenção"', 'Compare com a tela esperada'], C.accent1, 5.95, 23);
  parte(s, 6.75, 'Parte F · 7 min', 'Commit e conferência', ['git status e git add .', 'git commit -m "Cadastro com a classe Maquina e três objetos"', 'git log --oneline: dois commits', 'git status: limpo'], C.accent3, 5.95, 23);
  s.addNotes('14 min. Se a contagem der 0, compare o texto do if com o da ficha, letra por letra: é quase sempre o acento de "manutenção". Se um ano aparecer 0, faltou preencher aquela ficha. ' + GIT[9].saida.split('\n').map((l) => l.trim()).join(' · '));

  s = novo('CONTEUDO', OF);
  s.addText('Se o programa parar: o lugar vazio', { placeholder: 'title' });
  await imagem(s, AI('vs_lugar_vazio.png'), 0.6, 1.4, 7.4, 5.3, 'Visual Studio parado na linha 19: time[] era null, e a posição 2 do vetor está com null', { esquerda: true, topo: true });
  tresCartoes(s, 8.8, 3.9, 1.4, 1.42, 1.28, [['1. O que faltou', 'time[] era null', 'FaExclamationTriangle', C.accent4], ['2. Onde parou', 'a linha destacada', 'FaHandPointUp', C.accent1], ['3. Qual posição', 'a que está com null', 'FaSearch', C.accent2]], 17);
  txt(s, 'null: aqui não tem ficha. Crie a que falta.', { x: 8.8, y: 5.75, w: 3.9, h: 0.95, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Slide de consulta. Use se alguém cair neste erro ou nos últimos minutos do desafio. Tela real do projeto Exemplo_LugarVazio, no Visual Studio 2026. Aparece quando o vetor é criado com new Jogador[3] e só duas posições recebem uma ficha.');

  s = novo('ATIVIDADE', OF);
  s.addText('Confira antes de chamar', { placeholder: 'title' });
  tabela(s, [['', 'Eu tenho...'], ['V1', 'os três limites errados e a tabela “De quem é este dado?”, com o porquê'], ['V2', 'a classe Maquina, com os limites das placas'], ['V3', 'três new Maquina(), um vetor só e nenhum vetor antigo'], ['V4', 'a tela igual à esperada'], ['V5', 'como explicar classe e objeto, e onde entra um dado novo'], ['V6', 'dois commits e o git status limpo']], 0.6, 1.4, 12.1, [1.0, 11.1], { tam: 20, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Terminou antes? Atividade 6: duas variáveis, uma ficha só.', 5.95, 0.85, 23);
  s.addNotes('A conferência leva cerca de 2 min por aluno: olhe a tabela da Parte A, a tela, o código e o Terminal. Pergunta do V5: "o supervisor quer guardar o fabricante. Onde você começa a mexer?". No modelo. Quem parou na Parte C continua no começo da Aula 2.');

  // ===== E7 (49 a 53)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Que dados guardar sobre uma pessoa?', { placeholder: 'title' });
  destaqueFinal(s, 'A ficha do jogador do time da escola. Entra ou fica de fora?', 1.4, 0.95, 24);
  emLinha(s, 2.75, 2.4, [['Nome', ' ', 'FaUser', C.accent1], ['CPF', ' ', 'FaIdCard', C.accent1], ['Camisa', ' ', 'FaTshirt', C.accent1], ['Endereço', ' ', 'FaHome', C.accent1], ['Religião', ' ', 'FaQuestion', C.accent1]], { tam: 16, tamT: 22 });
  destaqueFinal(s, 'A pergunta é: o programa precisa deste dado para funcionar?', 5.65, 1.1, 26);
  s.addNotes('E7 · 15 min · slides 47 a 50. Conversa de 4 min (Educação para o Trabalho: Cidadania e Ética, PC p. 28). Mãos levantadas em cada dado. Nome e camisa, sim. CPF, endereço e religião não são necessários para um time da escola, e guardar é um risco. A LGPD (Lei 13.709/2018, art. 6º, III) chama isso de necessidade: só o mínimo. Ninguém precisa contar dados próprios.');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.45, 0.92, 1.06, [['A ficha', 'Dado da mesma pessoa ou da mesma máquina fica junto', C.accent2], ['A classe', 'É o modelo. Escreve uma vez, no fim do arquivo', C.accent1], ['O objeto', 'É a ficha preenchida. Quem cria é o new', C.accent2], ['O ponto', 'Escolhe o campo: da ficha ana, o Nome', C.accent3], ['O vetor', 'Um só, com as fichas inteiras', C.accent1]], { tam: 21, tamT: 23 });
  s.addNotes('4 min. Peça à turma que complete cada linha antes de ler. Termine com a pergunta: "o que teria acontecido na oficina se o cadastro fosse assim?".');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei explicar por que os dados precisam andar juntos.', '', '', ''], ['2. Sei escrever uma classe com atributos.', '', '', ''], ['3. Sei criar um objeto com new e preencher.', '', '', ''], ['4. Sei percorrer um vetor de objetos com o for.', '', '', ''], ['5. Meu cadastro usa a classe Maquina, com o commit gravado.', '', '', '']], 0.6, 1.45, 12.1, [7.9, 1.4, 1.4, 1.4], { tam: 20, rowH: 0.72 });
  destaqueFinal(s, 'Verde: faço sozinho. Amarelo: com ajuda. Vermelho: ainda não.', 6.0, 0.8, 22);
  s.addNotes('4 min, individual, no caderno. Recolha as folhas e conte os vermelhos de cada frase. A Aula 2 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  secao(s, 'E se a máquina soubesse fazer?', 'Aula 2: a ficha ganha ações, e nenhuma ficha nasce em branco.', 'FaCogs', '3 min. Pergunte: "quem muda o status da máquina quando ela vai para a manutenção?". Hoje, qualquer linha do programa. Na Aula 2 (métodos e construtor), a própria máquina. Antes disso, a turma passa pela Aula 14 de Lógica, que apresenta os métodos, conforme o cronograma simulado. Peça que guardem o projeto SA1_CadastroDaOficina.');

  await b.salvar();
  console.log(pres.slides ? pres.slides.length + ' slides' : '');
}

montar().catch((e) => { console.error(e); process.exit(1); });
