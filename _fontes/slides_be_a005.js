// Gera a apresentação da Aula 5 de BE (BE-A005): 07_Programacao_Backend/Aula_005/Apresentacao.pptx
// Uso: node slides_be_a005.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). As telas do draw.io são reais (capturas_be_a005.py, 25/12/2026) e as do Git são das execuções (codigo_be_a005.py).
// As respostas das atividades e o diagrama pronto da oficina ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_005');
const EXECUCOES = path.join(__dirname, 'build', 'be_a005', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a005_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 5: diagrama de classes', assunto: 'Programação Back-End — BE-A005',
  rodape: 'BE · Aula 5 — Diagrama de classes no draw.io · Empresa, pessoas e dados são fictícios',
  tipos: ['Gol', 'Jogador', 'Personagem', 'Missao', 'StatusDaMissao', 'Banda', 'Show', 'StatusDoShow', 'Maquina', 'StatusDaMaquina', 'OrdemDeServico', 'StatusDaOrdem'],
});
const { pres, C, novo, txt, chip, imagem, codigo, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI, FOLHA } = b;
const GIT = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8')).roteiro;
const lado = (s, t, y, h = 0.45, cor) => txt(s, t, { x: 0.6, y, w: 12.1, h, fontSize: 21, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 5)
  const AB = 'Cinco arquivos para uma pergunta';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 5', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O mapa do programa', { placeholder: 'title' });
  s.addText('Hoje o código não muda. Ele ganha um desenho que qualquer pessoa da equipe entende.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Da planilha ao objeto: o cadastro da oficina', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  circuloIcone(s);
  s.addNotes('E1 · 15 min · slides 1 a 5. Boas-vindas. O cadastro já tem duas classes, duas listas e duas pastas. Hoje a turma desenha tudo isso numa página: é a Etapa 4 da SA1. A entrega é na próxima aula.');

  s = novo('CONTEUDO', AB);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'No código ou na página?', 'Visual Studio e papel, em duplas'],
    ['2', 'Monte o diagrama', 'Peças de papel, em grupo'],
    ['3', 'O quadro de missões: as caixas', 'draw.io'],
    ['', 'Intervalo', ''],
    ['3', 'O quadro de missões: a seta', 'draw.io'],
    ['4', 'Ache os seis erros', 'draw.io e Visual Studio, em duplas'],
    ['5', 'O diagrama da oficina', 'draw.io, Terminal e GitHub'],
    ['', 'Conversa e semáforo', '']], 0.6, 1.4, 12.1, [0.8, 6.3, 5.0], { tam: 20, rowH: 0.56, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, junto com a capa. Leitura rápida. O desafio do dia é o 5. Aproveite e retome, em um minuto, a frase do semáforo da Aula 4 que teve mais vermelhos.');

  s = novo('CONTEUDO', AB);
  s.addText('Alguém novo entrou na equipe', { placeholder: 'title' });
  emLinha(s, 1.5, 2.45, [['“O que o sistema guarda de cada máquina?”', '', 'FaIndustry', C.accent1], ['“O que a ordem de serviço sabe fazer?”', '', 'FaClipboardList', C.accent2], ['“Quais são os status?”', '', 'FaListUl', C.accent3]], { tamT: 22 });
  destaqueFinal(s, 'Que arquivo você abriria primeiro?', 4.3, 1.1, 32);
  destaqueFinal(s, 'E depois? Quantos arquivos até responder às três?', 5.65, 0.95, 26);
  s.addNotes('2 min. A pessoa é fictícia. Deixe a turma responder: Maquina.cs, OrdemDeServico.cs, StatusDaMaquina.cs, StatusDaOrdem.cs. Quem conhece o projeto acha rápido. Quem chegou hoje não conhece.');

  s = novo('CONTEUDO', AB);
  s.addText('Cinco arquivos ou uma página?', { placeholder: 'title' });
  await imagem(s, AI('cinco_arquivos_uma_pagina.png'), 0.6, 1.25, 12.1, 4.75, 'À esquerda, os cinco arquivos do projeto da oficina, com 210 linhas; à direita, uma página com quatro caixas e uma seta', { moldura: false });
  destaqueFinal(s, 'No fim da aula, esta página existe, e é você quem faz.', 6.1, 0.8, 27);
  s.addNotes('3 min. Os números são do projeto do gabarito da Aula 4: Program.cs 59 linhas, StatusDaMaquina.cs 8, Maquina.cs 70, StatusDaOrdem.cs 9 e OrdemDeServico.cs 64. O projeto de cada um pode ter outros números. A página da direita aparece pequena de propósito: ela é o resultado da Atividade 5.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta e o projeto', { placeholder: 'title' });
  terminal(s, ['BE', '├── Aula04', '├── Aula05                     os treinos de hoje', '│   ├── AT01_Festival', '│   ├── AT03_QuadroDeMissoes', '│   ├── AT03_QuadroDeMissoes.drawio', '│   ├── AT04_FaseDoChefe', '│   └── ...', '└── SA1_CadastroDaOficina      a oficina (AT05)'], 0.6, 1.5, 7.6, 3.55, 16.5);
  passos(s, ['Crie a Aula05 e copie os arquivos', 'Abra a oficina e execute', 'Faça o ajuste da Aula 4 e grave'], 8.5, 1.5, 4.2, 1.02, 1.2, 18);
  destaqueFinal(s, 'Oito minutos. A oficina precisa ter as duas classes: Maquina e OrdemDeServico.', 5.4, 1.2, 26);
  s.addNotes('8 min, cronometrados. O .zip traz a pasta Codigo_Fonte e a pasta drawio. Quem parou na Parte D da Aula 4 termina agora ou recebe o ponto de partida (Material_do_Docente/PontoDePartida_Aula4). Peça também para deixar à mão o desenho da BE-NP1a.');

  // ===== E2 (6 a 9)
  const CP = 'No código ou na página?';
  pres.addSection({ title: CP });
  aberturaAtividade(CP, { n: 1, titulo: 'No código ou na página?', formato: 'AT01 · em duplas · 15 min', icone: 'FaSearch', avaliacao: true,
    ensinado: ['Achar uma classe pelo nome do arquivo', 'Ler a lista fechada e a ficha dentro da ficha', 'Achar a recusa no código'], ferramenta: ['Pessoa A: Visual Studio, com AT01_Festival', 'Pessoa B: o diagrama impresso'],
    esperado: ['Responder sem olhar o lado do colega', 'Comparar os tempos', 'Dizer o que cada um conta'], conduzir: 'não explique o diagrama antes. A graça é a turma ler sem ninguém ensinar.',
    notas: 'E2 · 15 min · slides 6 a 9. Diagnóstica, sem nota (MSEP p. 125). Combinar 1 min, corrida 5, conferência 5, conversa 4. Entregue o diagrama em folha separada.' });

  s = novo('ATIVIDADE', CP);
  s.addText('Cinco perguntas, dois caminhos', { placeholder: 'title' });
  tabela(s, [['', 'A pergunta'], ['1', 'O que a banda guarda?'], ['2', 'Quais são os status de um show?'], ['3', 'O show guarda só o nome da banda ou a ficha inteira?'], ['4', 'O que o show sabe fazer? Quantas coisas, contando o construtor?'], ['5', 'O que acontece se alguém encerrar um show que ainda não começou?']], 0.6, 1.4, 12.1, [0.9, 11.2], { tam: 22, rowH: 0.62, negritoCol0: true });
  tresAoLado(s, 5.3, 1.35, [['Pessoa A', 'só o código, no computador', 'FaCode', C.accent1], ['Pessoa B', 'só o diagrama, no papel', 'FaProjectDiagram', C.accent2], ['Anotem', 'o tempo até a pergunta 4', 'FaStopwatch', C.accent3]], 18);
  s.addNotes('Deixe na tela durante os 5 minutos. RESPOSTAS (não projetar). 1: Nome e Estilo. 2: Marcado, NoPalco e Encerrado. 3: a ficha, Banda: Banda. 4: cinco: Show, Comecar, Encerrar, DescreverStatus e Apresentar. 5: o programa recusa: "Só um show No palco pode ser encerrado". Só o código responde a 5. Se a pessoa B disser "dá erro", pergunte em que lugar do desenho está escrito.');

  s = novo('ATIVIDADE', CP);
  s.addText('Aponte a resposta no desenho', { placeholder: 'title' });
  await imagem(s, AI('diagrama_festival.png'), 0.6, 1.25, 7.0, 5.0, 'Diagrama do festival: as classes Show e Banda, a lista StatusDoShow e a seta de Show para Banda');
  tresCartoes(s, 7.95, 4.75, 1.3, 1.6, 1.42, [['Um de cada vez', 'vem à frente e aponta uma resposta', 'FaHandPointer', C.accent1], ['Quem estava no código', 'diz em que arquivo achou', 'FaCode', C.accent2], ['Uma das cinco', 'não está no desenho. Qual?', 'FaQuestion', C.accent4]], 18.5);
  destaqueFinal(s, 'Alguém ensinou você a ler isto?', 6.35, 0.6, 24);
  s.addNotes('5 min. Uma pessoa aponta cada resposta. Quem procurou no código diz o arquivo: Banda.cs, StatusDoShow.cs, Show.cs. A tabela da seção 2 dos Critérios diz o que retomar. A que não está no desenho é a 5.');

  s = novo('CONTEUDO', CP);
  s.addText('Cada um conta uma parte', { placeholder: 'title' });
  tresAoLado(s, 1.5, 1.6, [['O diagrama', 'conta o que existe', 'FaMap', C.accent2], ['O código', 'conta como funciona', 'FaCode', C.accent1], ['Os dois', 'precisam dizer a mesma coisa', 'FaEquals', C.accent3]], 20);
  linhas(s, 3.4, 0.86, 1.0, [['Diagrama de classes', 'é o nome deste mapa', C.accent2], ['UML', 'é a linguagem combinada, no mundo todo, para desenhar programas', C.accent1]], { tam: 22, tamT: 23, wT: 3.9 });
  destaqueFinal(s, 'Como o mapa de um jogo: não mostra cada pedra, mas mostra as cidades e as estradas.', 5.65, 1.05, 25);
  s.addNotes('4 min. Primeiro pergunte à dupla que frase ela escreveu; só depois mostre. É agora que o nome aparece: diagrama de classes (conhecimento 5.1, PC p. 50). A sigla UML vem do inglês Unified Modeling Language, linguagem de modelagem unificada. Quem trabalha em outro país ou em outra linguagem lê o mesmo desenho.');

  // ===== E3 (10 a 15)
  const MD = 'Monte o diagrama';
  pres.addSection({ title: MD });
  aberturaAtividade(MD, { n: 2, titulo: 'Monte o diagrama', formato: 'AT02 · dinâmica, em grupos de quatro · 23 min', icone: 'FaPuzzlePiece',
    ensinado: ['A caixa de uma classe', 'Traduzir uma linha do código', 'De que lado sai a seta'], ferramenta: ['O diagrama vazio, o código e as tiras', 'Sem computador', 'O desenho da BE-NP1a e uma caneta'],
    esperado: ['Ler o código em voz alta', 'Achar a tira de cada linha', 'Explicar por que quatro tiras não servem'], conduzir: 'demonstre só uma linha. Quando o grupo escolher uma tira, pergunte por quê.',
    notas: 'E3 · 28 min · slides 10 a 15: montar 12 min, conferir 5, nomes 5, o seu desenho 6. Dinâmica de grupo (MSEP p. 121). As tiras vão recortadas e misturadas.' });

  s = novo('ATIVIDADE', MD);
  s.addText('Quatro papéis no grupo', { placeholder: 'title' });
  emLinha(s, 1.35, 2.7, [['Lê', 'o código, em voz alta', 'FaBullhorn', C.accent1], ['Procura', 'a tira que diz o mesmo', 'FaSearch', C.accent2], ['Coloca', 'no lugar certo da caixa', 'FaHandPointer', C.accent3], ['Confere', 'e guarda as intrusas', 'FaClipboardCheck', C.accent4]], { tam: 19, tamT: 24 });
  await imagem(s, FOLHA('pecas_at02.png'), 0.6, 4.2, 6.6, 2.3, 'As três folhas da dinâmica: o diagrama vazio, o código e as tiras', { moldura: false });
  tresCartoes(s, 7.5, 5.2, 4.3, 1.12, 1.0, [['Na segunda classe', 'os papéis trocam', 'FaExchangeAlt', C.accent2], ['Só as linhas em preto', 'viram tira', 'FaCode', C.accent1]], 18);
  s.addNotes('2 min para combinar. Em trio, quem coloca também confere. Demonstre UMA linha: "public int Minuto. Que tira diz isso?" + Minuto: int. Dado vai no meio. O que está em cinza na folha do código é o miolo dos métodos: não vira tira.');

  s = novo('ATIVIDADE', MD);
  s.addText('Montem as duas caixas e a seta', { placeholder: 'title' });
  passos(s, ['O nome da classe vai no alto', 'Os dados vão no meio', 'O que tem parênteses vai embaixo', 'A seta sai de quem guarda e aponta para quem é guardado', 'Quatro tiras sobram. O que está errado em cada uma?'], 0.6, 1.4, 12.1, 0.78, 0.92, 23);
  destaqueFinal(s, 'Dez minutos. Em qual das duas classes está escrito o nome da outra?', 6.1, 0.8, 25);
  s.addNotes('10 min de montagem e 5 de conferência. RESPOSTAS (não projetar). Gol: - MinutoMaximo: int = 120; + Minuto: int; + Autor: Jogador; + Gol(minuto: int, autor: Jogador); + Narrar(): string. Jogador: + Nome: string; + Gols: int; + Jogador(nome: string); + MarcarGol(). A seta sai do Gol. INTRUSAS: + string: Nome (ordem trocada); + Autor: string (o tipo é Jogador); - Narrar(): string (o método é public); + MarcarGol: int (faltam os parênteses, e ele não responde nada). Cada grupo explica uma. O diagrama montado está em Gabaritos/drawio.');

  s = novo('CONTEUDO', MD);
  s.addText('A caixa tem três partes', { placeholder: 'title' });
  await imagem(s, AI('partes_da_caixa.png'), 0.6, 1.3, 12.1, 4.35, 'A caixa da classe Gol: 1, o nome da classe; 2, os dados, um por linha, nome dois-pontos tipo; 3, o que ela sabe fazer, sempre com parênteses', { moldura: false });
  destaqueFinal(s, 'Nome. Dados. O que sabe fazer.', 5.85, 0.95, 32);
  s.addNotes('3 min. Mostre só depois da conferência: a figura é a caixa do Gol. Peça para a turma apontar cada parte no diagrama da mesa. É a ficha da Aula 1, com as regras da UML. Os livros chamam os dados de atributos e o que ela sabe fazer de métodos.');

  s = novo('CONTEUDO', MD);
  s.addText('Quem enxerga isto?', { placeholder: 'title' });
  tabela(s, [['No diagrama', 'No código', 'Quem enxerga'], ['+', 'public na frente', 'todas as partes do programa'], ['-', 'sem public', 'só a própria classe']], 0.6, 1.45, 12.1, [2.6, 4.2, 5.3], { tam: 26, rowH: 0.8, negritoCol0: true });
  lado(s, 'Se alguém tentar ler o MinutoMaximo de fora:', 4.1);
  terminal(s, ['error CS0122: "Gol.MinutoMaximo" é inacessível devido ao seu nível de proteção'], 0.6, 4.6, 12.1, 0.75, 16.5);
  destaqueFinal(s, 'O sinal de menos avisa isso no desenho, antes de alguém tentar.', 5.7, 1.0, 27);
  s.addNotes('2 min. A mensagem é real (codigo_be_a005.py, 25/12/2026). A palavra dos livros é visibilidade. A UML tem outros sinais; hoje usamos dois. Um const sem public é privado: em C#, o que não diz nada dentro da classe é privado.');

  s = novo('ATIVIDADE', MD);
  s.addText('Agora, o seu desenho', { placeholder: 'title' });
  await imagem(s, FOLHA('caixa_vazia.png'), 0.6, 1.35, 6.2, 4.6, 'Uma caixa de classe vazia, com o lugar do nome, dos dados e do que ela sabe fazer', { moldura: false });
  passos(s, ['Pegue o desenho da atividade para casa', 'Escolha uma das duas classes', 'Com outra cor: o sinal, nome: tipo, os parênteses'], 7.1, 1.4, 5.6, 1.35, 1.55, 20);
  destaqueFinal(s, 'Não trouxe? Use a classe Filme, que está no caderno.', 6.15, 0.75, 24);
  s.addNotes('6 min, individual. É a hora de ver o item N5 da BE-NP1a de todos: passe pelas mesas, diga uma coisa boa e uma para ajustar. RESPOSTA para quem usa a classe Filme: - NotaMaxima: int = 10; + Titulo: string; + Minutos: int; + Nota: int; + Filme(titulo: string, minutos: int); + Avaliar(nota: int); + Apresentar(): string.');

  // ===== E4 (16 a 26)
  const CX = 'A caixa no draw.io';
  pres.addSection({ title: CX });
  s = novo('CONTEUDO', CX);
  s.addText('Do código para a caixa', { placeholder: 'title' });
  await imagem(s, AI('codigo_e_caixa.png'), 0.6, 1.2, 12.1, 4.85, 'Cinco linhas de código e a tradução de cada uma para o diagrama', { moldura: false });
  destaqueFinal(s, 'Leia os dois-pontos como “é do tipo”.', 6.15, 0.75, 27);
  s.addNotes('E4 · 42 min · slides 16 a 26: exposição 10 min; AT03, Partes A e B, 32 min. 4 min aqui. Cubra o lado direito com a mão e peça a tradução de cada linha. Duas trocas: a ordem muda (primeiro o nome) e o void some. O que o método recebe também é nome: tipo.');

  s = novo('CONTEUDO', CX);
  s.addText('O que fica de fora do mapa', { placeholder: 'title' });
  emLinha(s, 1.45, 3.2, [['O miolo', 'os if, as contas e as mensagens', 'FaCogs', C.accent1], ['private set', 'quem grava continua escrito só no código', 'FaLock', C.accent2], ['Program.cs', 'usa as classes, mas não é uma delas', 'FaPlay', C.accent3]], { tam: 21, tamT: 25 });
  destaqueFinal(s, 'O mapa mostra que a porta existe. A fechadura está no código.', 5.0, 0.95, 28);
  destaqueFinal(s, 'O que existe? Está no diagrama. Como funciona? Está no código.', 6.1, 0.75, 24);
  s.addNotes('3 min. Se alguém perguntar pelo private set: o sinal + diz que o dado é público para ler. A trava da gravação é conferida no código e na tabela de testes. É uma escolha deste curso, para o desenho ficar simples.');

  s = novo('CONTEUDO', CX);
  s.addText('A lista fechada também tem caixa', { placeholder: 'title' });
  await imagem(s, AI('lista_no_diagrama.png'), 0.6, 1.4, 12.1, 3.75, 'O código do enum StatusDaFase e a caixa correspondente, com a palavra enumeration, o nome e os três valores', { moldura: false });
  destaqueFinal(s, 'Sem sinal, sem tipo, sem parênteses. Só os valores.', 5.35, 0.85, 28);
  destaqueFinal(s, 'A palavra «enumeration» fica em cima do nome.', 6.3, 0.62, 22);
  s.addNotes('3 min. Os valores vão na ordem do código e com o nome do código: EmAndamento, sem espaço e sem acento. A cor laranja é escolha nossa, e não regra da UML. Quem diferencia é a palavra «enumeration».');

  aberturaAtividade(CX, { n: 3, titulo: 'O quadro de missões no draw.io', formato: 'AT03 · individual, junto com o docente · 47 min', icone: 'FaProjectDiagram',
    ensinado: ['Trocar um texto e criar uma linha', 'Preencher a caixa de uma lista', 'Depois do intervalo: prender a seta'], ferramenta: ['draw.io, com AT03_QuadroDeMissoes.drawio', 'O código aberto ao lado'],
    esperado: ['Fazer a primeira caixa junto', 'Traduzir no papel antes de digitar', 'Fazer a segunda caixa sozinho'], conduzir: 'um gesto por vez, no projetor. Mostre, espere e só então passe ao próximo.',
    notas: 'AT03 · 47 min: Parte A 12 e Parte B 20, antes do intervalo; Parte C 15, depois. Resposta: Gabaritos/drawio/AT03_QuadroDeMissoes_solucao.drawio. Tenha o Visual Studio e o draw.io lado a lado no projetor.' });

  s = novo('ATIVIDADE', CX);
  s.addText('As peças já estão na página', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_01_pecas.png'), 0.6, 1.25, 8.2, 4.65, 'draw.io com o arquivo de início: caixas de classe 1 e 2, a lista 3 e a seta 4');
  tresCartoes(s, 9.05, 3.65, 1.25, 1.18, 1.05, [['1 e 2', 'as caixas de classe', 'FaIdCard', C.accent1], ['3', 'a lista fechada', 'FaListUl', C.accent2], ['4', 'a seta, ainda solta', 'FaLongArrowAltRight', C.accent5], ['Lado a lado', 'tecla Windows + seta', 'FaColumns', C.accent3]], 17);
  destaqueFinal(s, 'Arquivo > Abrir de > Dispositivo... > AT03_QuadroDeMissoes.drawio', 6.1, 0.75, 24);
  s.addNotes('2 min. Tela real do app.diagrams.net, em português (25/12/2026). Abra também o projeto AT03_QuadroDeMissoes no Visual Studio, no arquivo Personagem.cs. Se aparecer uma janela de propaganda, feche no X. A tela está pequena? Ctrl e a roda do mouse.');

  s = novo('ATIVIDADE', CX);
  s.addText('Parte A — Trocar um texto', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_02_nome.png'), 0.6, 1.4, 5.9, 3.1, 'A caixa com NomeDaClasse selecionado em azul');
  await imagem(s, FOLHA('tela_03_dado.png'), 6.8, 1.4, 5.9, 3.1, 'A linha mais Dado, tipo, selecionada em azul');
  passos(s, ['Dois cliques no texto: ele fica azul', 'Digite por cima e aperte Enter'], 0.6, 4.7, 12.1, 0.68, 0.8, 23);
  destaqueFinal(s, 'Caixa da direita: Personagem. Primeiro dado: + Nome: string', 6.32, 0.62, 23);
  s.addNotes('4 min. Primeiro o nome, depois o dado. O Enter termina a edição: não quebra a linha. Quem clica uma vez só escolhe a caixa, e não o texto: mais dois cliques. A linha inteira é digitada, com o sinal.');

  s = novo('ATIVIDADE', CX);
  s.addText('Parte A — O ritmo do teclado', { placeholder: 'title' });
  emLinha(s, 1.35, 2.75, [['Digita', 'a linha inteira', 'FaKeyboard', C.accent1], ['Enter', 'termina a linha', 'FaCheck', C.accent3], ['Ctrl + Enter', 'cria uma igual, embaixo', 'FaPlus', C.accent2], ['F2', 'abre a nova para escrever', 'FaPencilAlt', C.accent4]], { tam: 19, tamT: 24 });
  await imagem(s, FOLHA('tela_04_linha_nova.png'), 0.6, 4.3, 5.0, 2.55, 'Depois do Ctrl mais Enter, a caixa tem duas linhas iguais');
  tresCartoes(s, 5.9, 6.8, 4.3, 1.3, 1.18, [['A caixa cresce sozinha', 'você só escreve', 'FaExpandArrowsAlt', C.accent3], ['Sobrou uma linha?', 'clique nela e aperte Delete', 'FaTrash', C.accent4]], 19);
  s.addNotes('4 min. Fale o ritmo em voz alta, junto com a turma: digita, Enter, Ctrl + Enter, F2. A segunda linha da Personagem é + Nivel: int. Em alguns notebooks, a tecla F2 pede a tecla Fn; dois cliques fazem o mesmo.');

  s = novo('ATIVIDADE', CX);
  s.addText('Parte A — A primeira caixa pronta', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_05_personagem.png'), 0.6, 1.4, 7.0, 4.1, 'A caixa Personagem com Nome, Nivel e o construtor');
  passos(s, ['O construtor vai na parte de baixo', 'Confira com o Personagem.cs, linha por linha', 'Salve na sua pasta BE\\Aula05'], 7.9, 1.4, 4.8, 1.25, 1.42, 19);
  destaqueFinal(s, 'Arquivo > Salvar como... > Dispositivo', 5.85, 0.95, 28);
  s.addNotes('2 min. São três linhas de C# e três linhas no desenho. A janela de salvar está no Guia do draw.io, seção 7. Se o navegador mandar o arquivo para Downloads, mova para a pasta. Espere a maioria ter a caixa pronta e salva.');

  s = novo('ATIVIDADE', CX);
  s.addText('Parte B — Traduza antes de digitar', { placeholder: 'title' });
  tabela(s, [['No código (Missao.cs)', 'No diagrama'], ['public string Nome { get; private set; }', '+ Nome: string'], ['public Personagem Heroi { get; private set; }', '?'], ['public StatusDaMissao Status { get; private set; }', '?'], ['public Missao(string nome, Personagem heroi)', '?'], ['public void Iniciar()', '?'], ['public void Concluir()', '?'], ['public string DescreverStatus()', '?']], 0.6, 1.35, 12.1, [8.0, 4.1], { tam: 18, rowH: 0.52, monoCol: 0 });
  destaqueFinal(s, 'Seis minutos no papel. Depois, a caixa da esquerda no draw.io.', 5.85, 0.95, 26);
  s.addNotes('6 min no papel, com conferência em voz alta; 8 min para a caixa. RESPOSTAS (não projetar): + Heroi: Personagem; + Status: StatusDaMissao; + Missao(nome: string, heroi: Personagem); + Iniciar(); + Concluir(); + DescreverStatus(): string. Agora o aluno faz sozinho: passe pelas mesas.');

  s = novo('ATIVIDADE', CX);
  s.addText('Parte B — A lista StatusDaMissao', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_06_lista.png'), 0.6, 1.4, 7.4, 2.75, 'A caixa da lista em edição, com só a palavra NomeDaLista selecionada');
  tresCartoes(s, 8.3, 4.4, 1.4, 1.42, 1.3, [['Certo', 'só o nome está azul', 'FaCheck', C.accent3], ['Cuidado', 'se tudo ficar azul, a palavra de cima some', 'FaExclamation', C.accent4]], 18.5);
  passos(s, ['Dois cliques no nome', 'Mais dois cliques em cima de NomeDaLista. Digite e Enter', 'Os três valores, na ordem do código, um por linha'], 0.6, 4.4, 12.1, 0.68, 0.8, 21);
  s.addNotes('6 min. É o único gesto novo: mostre duas vezes. Se «enumeration» sumir, Ctrl + Z e tentar de novo. RESPOSTA (não projetar): Disponivel, EmAndamento e Concluida, sem acento e sem espaço, como no StatusDaMissao.cs. Os valores usam o mesmo ritmo: digita, Enter, Ctrl + Enter, F2. Lembre de salvar.');

  s = novo('ATIVIDADE', CX);
  s.addText('Algo deu errado no draw.io?', { placeholder: 'title' });
  tabela(s, [['O que aconteceu', 'O que fazer'], ['O Enter não quebrou a linha', 'Ctrl + Enter cria a linha nova'], ['A linha saiu da caixa', 'Ctrl + Z. Para mover a caixa, arraste pelo nome'], ['Sobrou uma linha', 'Clique nela e aperte Delete'], ['A palavra «enumeration» sumiu', 'Ctrl + Z e tente de novo, com calma'], ['O texto aparece cortado', 'Clique no nome e arraste a bolinha azul da direita']], 0.6, 1.4, 12.1, [5.3, 6.8], { tam: 21, rowH: 0.66, negritoCol0: true });
  destaqueFinal(s, 'Ctrl + Z desfaz qualquer engano. Pode tentar.', 5.75, 1.0, 29);
  s.addNotes('Deixe este slide na tela enquanto a turma trabalha na Parte B. As situações foram reproduzidas na tela em 25/12/2026. A lista completa está no Gabarito, seção 9. Se a turma estiver atrasada, faça a lista junto, no projetor.');

  // ===== Intervalo (27)
  const IN = 'Intervalo';
  pres.addSection({ title: IN });
  s = novo('ESCURO', IN);
  secao(s, 'Intervalo', '15 minutos. Salve o seu desenho antes de sair.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Aproveite para ver quem ainda não terminou a caixa Missao.');

  // ===== E5 (28 a 32)
  const SE = 'A seta';
  pres.addSection({ title: SE });
  s = novo('CONTEUDO', SE);
  s.addText('Quem guarda quem?', { placeholder: 'title' });
  codigo(s, ['class Gol', '{', '    public int Minuto { ... }', '    public Jogador Autor { ... }', '}'], 0.6, 1.45, 6.7, 2.5, 18, 'middle');
  codigo(s, ['class Jogador', '{', '    public string Nome { ... }', '    public int Gols { ... }', '}'], 7.6, 1.45, 5.1, 2.5, 18, 'middle');
  destaqueFinal(s, 'Qual das duas tem um dado do tipo da outra?', 4.25, 0.95, 31);
  destaqueFinal(s, 'A seta sai de quem guarda e aponta para quem é guardado.', 5.4, 0.85, 27);
  destaqueFinal(s, 'Essa ligação se chama associação.', 6.4, 0.6, 21);
  s.addNotes('E5 · 20 min · slides 28 a 32: exposição 5 min e Parte C da AT03 15 min. 3 min aqui. O Gol tem um dado do tipo Jogador. Quem pensa "o jogador fez o gol" vira a seta: a frase é verdadeira, mas o desenho responde a outra pergunta. O código foi resumido: as chaves com reticências são { get; private set; }. Relacionamentos de objetos: conhecimento 4.8 (PC p. 50). Composição e agregação chegam na Aula 7.');

  s = novo('CONTEUDO', SE);
  s.addText('Os números das pontas', { placeholder: 'title' });
  await imagem(s, AI('seta_guarda.png'), 0.6, 1.3, 12.1, 4.35, 'Seta de Gol para Jogador. Perto de Gol, 0..*; perto de Jogador, 1. Cada gol guarda 1 jogador; cada jogador pode estar em nenhum, em um ou em vários gols', { moldura: false });
  destaqueFinal(s, 'Cada número se lê do lado em que está. O asterisco quer dizer “quantos forem”.', 5.85, 0.95, 24);
  s.addNotes('2 min. Leia com a turma, nos dois sentidos. Hoje todas as setas têm os mesmos números, e a peça já vem com eles. Se perguntarem quando muda: na Aula 7, quando uma ficha guardar uma lista de fichas. A lista fechada não recebe seta: o tipo do dado já diz qual é.');

  s = novo('ATIVIDADE', SE);
  s.addText('Parte C — Primeiro, a ponta', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_08_seta_escolhida.png'), 0.6, 1.4, 5.0, 3.2, 'A seta escolhida: a ponta marcada com 1 e o começo marcado com 2');
  await imagem(s, FOLHA('tela_09_prender_ponta.png'), 5.9, 1.4, 6.8, 3.2, 'A ponta da seta sendo levada até a caixa Personagem, com a borda azul');
  passos(s, ['Clique na seta: aparecem as bolinhas azuis', 'Arraste a ponta (1) até o nome Personagem', 'A borda da caixa ficou azul? Solte'], 0.6, 4.8, 12.1, 0.58, 0.69, 20);
  s.addNotes('3 min. Mostre no projetor uma vez e espere. É preciso soltar em cima do NOME da caixa, e não numa linha. Na ordem contrária, com a seta na vertical, os números podem ficar um em cima do outro.');

  s = novo('ATIVIDADE', SE);
  s.addText('Parte C — Depois, o começo', { placeholder: 'title' });
  await imagem(s, FOLHA('tela_10_prender_comeco.png'), 0.6, 1.4, 7.0, 4.45, 'O começo da seta sendo levado até a caixa Missao, com a borda azul');
  passos(s, ['Arraste o começo (2) até o nome Missao', 'Teste: arraste a caixa Personagem. A seta foi junto?', 'Ctrl + Z para voltar', 'Leia a seta para o colega, nos dois sentidos'], 7.9, 1.4, 4.8, 1.0, 1.15, 17.5);
  destaqueFinal(s, 'A seta ficou para trás? Faltou prender: leve a bolinha até o nome.', 6.15, 0.75, 24);
  s.addNotes('3 min para prender e 4 min para o teste e a leitura. Leitura: cada missão guarda 1 personagem; cada personagem pode estar em nenhuma, em uma ou em várias missões. Um número fora do lugar: clicar nele e arrastar.');

  s = novo('ATIVIDADE', SE);
  s.addText('Parte C — Dois arquivos', { placeholder: 'title' });
  tabela(s, [['Arquivo', 'Para quê', 'Como'], ['.drawio', 'abrir e mudar depois', 'Ctrl + S'], ['.png', 'ver sem o draw.io', 'Arquivo > Exportar... > PNG']], 0.6, 1.45, 12.1, [2.4, 4.4, 5.3], { tam: 25, rowH: 0.8, negritoCol0: true });
  passos(s, ['Salve o AT03_QuadroDeMissoes.drawio', 'Exporte com o nome AT03_QuadroDeMissoes.png', 'Abra a imagem. Está inteira? Dá para ler?'], 0.6, 4.05, 12.1, 0.64, 0.75, 22);
  destaqueFinal(s, 'Mudou o desenho? Exporte de novo.', 6.35, 0.6, 23);
  s.addNotes('5 min. A janela de exportar está no Guia do draw.io, seção 9. É o ensaio da Parte D do desafio: na oficina, os dois arquivos vão para o commit.');

  // ===== E6 (33 a 35)
  const ER = 'Ache os seis erros';
  pres.addSection({ title: ER });
  aberturaAtividade(ER, { n: 4, titulo: 'Ache os seis erros', formato: 'AT04 · revisão, em duplas · 18 min', icone: 'FaSearch',
    ensinado: ['Conferir um desenho com método', 'Começar pelo código', 'Achar também o que falta'], ferramenta: ['O projeto AT04_FaseDoChefe', 'O diagrama com erros, no draw.io'],
    esperado: ['Um lê o código, o outro aponta o desenho', 'Um erro em cada item da lista', 'Corrigir no draw.io'], conduzir: 'não diga certo nem errado. Pergunte: o que o código diz?',
    notas: 'E6 · 18 min · slides 33 a 35: regra 1, achar 9, corrigir 4, fechar 4. O código está certo: quem tem erros é o diagrama. Resposta: Gabaritos/drawio/AT04_FaseDoChefe_solucao.drawio.' });

  s = novo('ATIVIDADE', ER);
  s.addText('Desenhado com pressa', { placeholder: 'title' });
  await imagem(s, FOLHA('at04_para_conferir.png'), 0.6, 1.2, 7.8, 5.1, 'Diagrama para conferir, com seis erros: as classes Fase e Chefe, a lista StatusFase e a seta');
  tresCartoes(s, 8.7, 4.0, 1.25, 1.65, 1.48, [['Está bonito', 'mas ninguém conferiu', 'FaSmile', C.accent2], ['Um lê', 'o código, em voz alta', 'FaCode', C.accent1], ['O outro aponta', 'com o dedo no desenho', 'FaHandPointer', C.accent3]], 18.5);
  destaqueFinal(s, 'Comecem pelo código. Quem começa pelo desenho não vê o que falta.', 6.4, 0.55, 20);
  s.addNotes('Deixe na tela durante os 9 minutos, ou use o arquivo no draw.io. As respostas estão nas anotações do próximo slide.');

  s = novo('ATIVIDADE', ER);
  s.addText('Um erro em cada item', { placeholder: 'title' });
  tabela(s, [['Item', 'O que conferir', 'No diagrama', 'No código'], ['D1', 'Os nomes das classes e das listas', '', ''], ['D2', 'Os dados e os tipos', '', ''], ['D3', 'Os métodos: falta algum?', '', ''], ['D4', 'Os sinais + e -', '', ''], ['D5', 'Os valores da lista', '', ''], ['D6', 'O lado da seta', '', '']], 0.6, 1.4, 12.1, [1.0, 5.1, 3.0, 3.0], { tam: 21, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Guarde esta lista: é com ela que o seu diagrama vai ser conferido.', 5.9, 0.95, 26);
  s.addNotes('RESPOSTAS (não projetar). D1: a lista se chama StatusFase; no código é StatusDaFase. D2: Vida está como string; é int. D3: falta + Vencer(), na Fase. D4: VidaMaxima é const, sem public: o sinal é -. D5: o primeiro valor é Bloqueada, e não Fechada. D6: a seta está ao contrário: quem guarda é a Fase, que tem Chefe: Chefe. Fechar em 4 min: uma dupla para cada item. Pergunte qual foi o mais difícil; o D3 é uma ausência, e por isso é o que mais escapa.');

  // ===== E7 (36 a 44)
  const OF = 'O diagrama da oficina';
  pres.addSection({ title: OF });
  s = novo('CONTEUDO', OF);
  s.addText('O pedido da oficina', { placeholder: 'title' });
  txt(s, '“Vamos ter mais gente cuidando do sistema. Quero uma página que mostre o que ele guarda e o que ele sabe fazer. E quero que ela esteja certa.”', { x: 0.9, y: 1.4, w: 11.5, h: 1.75, fontSize: 29, italic: true, color: C.text2, valign: 'middle' });
  tresAoLado(s, 3.45, 1.6, [['Uma página', 'quatro caixas e uma seta', 'FaFileAlt', C.accent1], ['Certa', 'igual ao código, linha por linha', 'FaCheck', C.accent3], ['Junto do código', 'no projeto e no GitHub', 'FaFolderOpen', C.accent2]], 19);
  destaqueFinal(s, 'O código manda. O diagrama mostra o seu projeto, e não o do colega.', 5.45, 1.1, 28);
  s.addNotes('E7 · 72 min · slides 36 a 44. 2 min aqui, dentro da Parte A. É a Etapa 4 da BE-SA1. Pedido fictício, do supervisor da oficina. Quem criou mais um status ou mais um método na Aula 4 desenha o que tem.');

  aberturaAtividade(OF, { n: 5, titulo: 'O diagrama da oficina', formato: 'AT05 · desafio da SA1, individual · 72 min', icone: 'FaIndustry',
    ensinado: ['Desenhar o próprio projeto', 'Provar que o desenho está certo', 'Guardar o desenho com o código'], ferramenta: ['draw.io, com AT05_Oficina.drawio', 'O seu SA1_CadastroDaOficina', 'Terminal e GitHub'],
    esperado: ['Quatro caixas e a seta presa', 'A lista D1 a D6 preenchida por um colega', 'O .drawio e o .png no commit'], conduzir: 'uma parte de cada vez. Quem ainda está na Parte A aos 25 minutos vai para a AT07.',
    notas: 'AT05 · 72 min: A 20, B 24, C 16, D 12. Confira D1 a D7 no computador do aluno (Critérios, seção 3). Durante a Parte B, dê a devolutiva da BE-NP1a a quem falta: 3 min por aluno. Resposta: Gabaritos/drawio/AT05_Oficina_solucao.' });

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A — A classe Maquina', { placeholder: 'title' });
  await imagem(s, FOLHA('at05_inicio.png'), 0.6, 1.35, 5.9, 4.55, 'O arquivo de início da oficina: duas caixas de classe, duas listas e a seta, sem preencher');
  passos(s, ['Crie a pasta Diagramas no projeto', 'Salve lá: Diagrama_de_Classes.drawio', 'Conte no código: quantos dados? E métodos?', 'Preencha a caixa de baixo'], 6.8, 1.35, 5.9, 1.0, 1.18, 19);
  destaqueFinal(s, 'Uma das linhas leva o sinal de menos. Qual?', 6.12, 0.78, 27);
  s.addNotes('20 min, com o pedido. RESPOSTAS (não projetar): no projeto do gabarito, a Maquina tem 6 dados, contando o const, e 6 coisas que sabe fazer, contando o construtor. A linha com o menos: - TemperaturaMaxima: int = 150. A caixa completa está no Gabarito, seção 5. Quem contou antes de desenhar percebe sozinho o que faltou.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B — A ordem e as duas listas', { placeholder: 'title' });
  tabela(s, [['O que desenhar', 'Onde olhar', 'Cuidado'], ['OrdemDeServico', 'Ordens/OrdemDeServico.cs', 'O construtor recebe três coisas'], ['StatusDaOrdem', 'Ordens/StatusDaOrdem.cs', 'Os nomes do código, sem acento'], ['StatusDaMaquina', 'Maquinas/StatusDaMaquina.cs', 'Quatro cliques, para não apagar o «enumeration»']], 0.6, 1.4, 12.1, [3.2, 4.0, 4.9], { tam: 19, rowH: 0.8, negritoCol0: true });
  tresAoLado(s, 4.85, 1.2, [['Conte', 'antes de desenhar', 'FaCalculator', C.accent2], ['Traduza', 'nome: tipo', 'FaExchangeAlt', C.accent1], ['Salve', 'Ctrl + S', 'FaSave', C.accent3]], 18);
  destaqueFinal(s, 'Um dado com o nome igual ao do tipo pode? Leia no código.', 6.25, 0.65, 23);
  s.addNotes('24 min. RESPOSTAS (não projetar): a OrdemDeServico tem 5 dados e 4 coisas que sabe fazer. Maquina: Maquina está certo: nome e tipo iguais, como no código. Listas: Aberta, EmAndamento, Concluida; Operando, EmManutencao. É o melhor momento para a devolutiva da BE-NP1a: um ponto forte e um ajuste por aluno.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C — A seta e a troca de lugar', { placeholder: 'title' });
  passos(s, ['Prenda a seta: primeiro a ponta, depois o começo', 'Leia a seta nos dois sentidos, em voz alta', 'Troque de lugar com um colega', 'Preencha a coluna Colega da lista D1 a D6', 'Volte e corrija o que foi apontado'], 0.6, 1.4, 7.4, 0.8, 0.94, 20);
  tresCartoes(s, 8.3, 4.4, 1.4, 1.58, 1.42, [['Quem confere', 'lê o código e põe o dedo na tela', 'FaCode', C.accent1], ['Só aponta', 'não corrige pelo colega', 'FaHandPointer', C.accent2], ['Quem recebe', 'ouve, confere e decide', 'FaUserCheck', C.accent3]], 18);
  destaqueFinal(s, 'Achar um erro no desenho do colega é um favor.', 6.2, 0.7, 25);
  s.addNotes('16 min: 5 para a seta, 7 para a troca, 4 para corrigir. Revisão em pares, como está na linha BE-A005 do plano de ensino. RESPOSTA (não projetar): a seta sai da OrdemDeServico, que tem o dado Maquina: Maquina. Cada ordem guarda 1 máquina; cada máquina pode estar em nenhuma, em uma ou em várias ordens. Forme as duplas por quem terminou junto. Ficou alguém sem par? Confira você.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D — A imagem, o commit e o envio', { placeholder: 'title' });
  const cm = GIT.find((g) => g.comando.startsWith('git commit') && g.comando.includes('Diagrama de classes')).saida.split('\n');
  terminal(s, ['PS ...> git status', '        Diagramas/', 'PS ...> git add .', 'PS ...> git commit -m "Diagrama de classes da oficina, versão 1"'].concat(cm, ['PS ...> git push']), 0.6, 1.35, 12.1, 2.75, 14.5);
  passos(s, ['Exporte o PNG antes do commit, na pasta Diagramas', 'Confira na resposta: 2 files changed', 'No site do GitHub, abra o .png'], 0.6, 4.25, 12.1, 0.58, 0.68, 20);
  destaqueFinal(s, 'Sem internet? O commit basta. O envio fica para a próxima aula.', 6.35, 0.55, 20);
  s.addNotes('12 min. Respostas reais do Git 2.51.2; o código do commit muda em cada computador. O git status aparece resumido. Se a resposta disser 1 file changed, falta o .drawio ou o .png. É o ciclo de todo dia: Guia do Git, seção 23. Quem recebeu o ponto de partida precisa antes do git init e do primeiro commit (Guia do Git, seções 20 a 22).');

  s = novo('ATIVIDADE', OF);
  s.addText('Confira com a lista', { placeholder: 'title' });
  tabela(s, [['', 'O diagrama tem...'], ['D1', 'uma caixa para cada classe e cada lista, com o mesmo nome do código'], ['D2', 'todos os dados, no formato nome: tipo'], ['D3', 'todos os métodos e o construtor, com parênteses e com o que recebem'], ['D4', 'o sinal + no que é public e o sinal - no que não é'], ['D5', 'as listas com «enumeration» e os valores na ordem do código'], ['D6', 'a seta presa nas duas caixas, saindo de quem guarda'], ['D7', 'o .drawio e o .png na pasta Diagramas, no commit e no GitHub']], 0.6, 1.4, 12.1, [1.0, 11.1], { tam: 20, rowH: 0.57, negritoCol0: true });
  destaqueFinal(s, 'Primeiro você, depois um colega, depois o docente.', 6.2, 0.7, 24);
  s.addNotes('Cerca de 2 min por aluno. Comece pelo código aberto e aponte uma linha: "onde está isto no desenho?". Os itens D1 a D4 são as palavras do critério BE-SA1-CR03, que é avaliado na Aula 6. Hoje é formativo.');

  s = novo('ATIVIDADE', OF);
  s.addText('Travou? Pergunte a si mesmo', { placeholder: 'title' });
  linhas(s, 1.4, 0.8, 0.94, [['Que sinal?', 'Tem public na frente?', C.accent1], ['Que tipo?', 'Que palavra vem antes do nome, no código?', C.accent2], ['Tem parênteses?', 'Se tem no código, tem no desenho', C.accent3], ['E no fim da linha?', 'O método responde alguma coisa?', C.accent4], ['A seta sai de onde?', 'Quem tem um dado do tipo da outra classe?', C.accent1]], { tam: 21, tamT: 21, wT: 3.6 });
  destaqueFinal(s, 'Olhar o código, o material, um colega. Depois, o docente.', 6.2, 0.7, 24);
  s.addNotes('Deixe este slide na tela durante as Partes A e B. São as mesmas perguntas que o docente faz no lugar de dar a resposta (Guia do docente, E7).');

  s = novo('ATIVIDADE', OF);
  s.addText('Terminou antes? O caminho contrário', { placeholder: 'title' });
  await imagem(s, FOLHA('at06_reserva_da_quadra.png'), 0.6, 1.3, 7.6, 4.7, 'Diagrama da reserva da quadra: as classes Reserva e Quadra, a lista StatusDaReserva e a seta');
  tresCartoes(s, 8.5, 4.2, 1.35, 1.6, 1.42, [['AT06', 'o diagrama veio primeiro', 'FaProjectDiagram', C.accent2], ['O programa está pronto', 'mas não compila', 'FaDesktop', C.accent4], ['Faltam as classes', 'escreva o que o desenho pede', 'FaCode', C.accent1]], 18);
  destaqueFinal(s, 'O que o desenho não conta e você vai precisar descobrir?', 6.2, 0.7, 24);
  s.addNotes('AT06, complementar, 20 min, para quem tem a AT05 conferida e no commit. Projeto AT06_ReservaDaQuadra. RESPOSTA (não projetar): o desenho não conta as regras: a hora vai de 0 a 22, a reserva nasce Marcada e só uma Marcada pode ser cancelada. Elas estão no caderno. Solução em Gabaritos/Codigo.');

  // ===== E8 (45 a 48)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Mapa velho, caminho errado', { placeholder: 'title' });
  tresAoLado(s, 1.35, 1.45, [['O desenho do painel', 'diz: o disjuntor 3 desliga a prensa', 'FaBolt', C.accent2], ['Mês passado', 'a ligação mudou, e o desenho não', 'FaExchangeAlt', C.accent4], ['Hoje', 'alguém vai consertar a prensa', 'FaTools', C.accent1]], 17.5);
  await imagem(s, AI('andam_juntos.png'), 0.6, 3.0, 12.1, 2.8, 'Ontem, o código e o diagrama diziam Gols; hoje, o código diz TotalDeGols e o diagrama continua com Gols', { moldura: false });
  destaqueFinal(s, 'Mudou o código? Muda o desenho no mesmo dia.', 6.05, 0.85, 30);
  s.addNotes('E8 · 15 min · slides 45 a 48. Conversa de 4 min (Educação para o Trabalho: Saúde e Segurança do Trabalho, PC p. 28). História fictícia. "O que pode acontecer com quem confia no desenho do painel?" Espere. Depois traga para o programa: quem lê o diagrama confia nele. Documentação de sistemas está no padrão de desempenho 1.2.3 (PC p. 14).');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.45, 0.92, 1.06, [['A caixa', 'Nome, dados e o que sabe fazer', C.accent1], ['O sinal', '+ todos enxergam; - só a classe', C.accent2], ['A linha', 'Primeiro o nome, depois o tipo', C.accent3], ['A seta', 'Sai de quem guarda', C.accent4], ['A conferência', 'Começa pelo código', C.accent1]], { tam: 22, tamT: 23 });
  s.addNotes('3 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com a pergunta do começo: "e a pessoa nova da equipe, que arquivo abre primeiro?". O Diagrama_de_Classes.png.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei traduzir uma linha do código para o diagrama: sinal, nome, tipo e parênteses.', '', '', ''], ['2. Sei preencher uma caixa e criar linhas no draw.io.', '', '', ''], ['3. Sei dizer de que lado a seta sai e ler os números das pontas.', '', '', ''], ['4. Sei conferir um diagrama com o código, linha por linha.', '', '', ''], ['5. O diagrama da minha oficina está igual ao código, dentro do projeto e no commit.', '', '', '']], 0.6, 1.45, 12.1, [8.2, 1.3, 1.3, 1.3], { tam: 19, rowH: 0.7 });
  destaqueFinal(s, 'Verde: faço sozinho. Amarelo: com ajuda. Vermelho: ainda não.', 6.0, 0.8, 22);
  s.addNotes('4 min, individual, no caderno. Recolha as folhas e conte os vermelhos de cada frase. A Aula 6 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  secao(s, 'Chegou a hora da entrega', 'Aula 6: o cadastro da oficina. Traga o projeto com o diagrama e as duas tabelas de testes, casos 1 a 14.', 'FaFlagCheckered', '4 min. A Aula 6 fecha a SA1: o programa, o diagrama e a tabela de testes. No cronograma simulado, ela é no dia seguinte. Peça para anotar o que trazer: o projeto com a pasta Diagramas e as folhas das Aulas 3 e 4, com os casos 1 a 14. Diga em voz alta o que a turma fez bem na BE-NP1a, sem citar nomes.');

  await b.salvar();
}

// O ícone da capa: um mapa.
function circuloIcone(s) { b.circuloIcone(s, 'FaMapMarkedAlt', 10.0, 2.45, 2.3, C.accent2); }

montar().catch((e) => { console.error(e); process.exit(1); });
