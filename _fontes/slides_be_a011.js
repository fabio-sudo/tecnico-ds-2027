// Gera a apresentação da Aula 11 de BE (BE-A011): 07_Programacao_Backend/Aula_011/Apresentacao.pptx
// Uso: node slides_be_a011.js
// Empresa, pessoas, times e dados fictícios. As telas do Visual Studio são reais (26/12/2026) e as do console são das execuções (codigo_be_a011.py).
// As respostas das atividades e o código da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_011');
const EXECUCOES = path.join(__dirname, 'build', 'be_a011', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a011_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 11: salvar e carregar em JSON', assunto: 'Programação Back-End — BE-A011',
  rodape: 'BE · Aula 11 — Salvar e carregar em JSON · Empresa, pessoas, times e dados são fictícios',
  tipos: ['List', 'JogoSalvo', 'JsonSerializer', 'JsonSerializerOptions', 'JsonException', 'ArquivoDeOrdens', 'OrdemGravada', 'OrdemDeServico', 'Equipamento'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, trecho, AI } = b;
const EXEC = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8')).programas;
const TELA = (nome, caso) => {   // a tela de um programa, pelo nome do caso
  const e = EXEC[nome].execucoes.find((x) => !caso || x.caso === caso);
  if (!e) throw new Error(`Sem execução: ${nome}, ${caso}`);
  return e.tela.replace(/\n+$/, '').split('\n');
};
const rotulo = (s, t, x, y, w, cor) => txt(s, t, { x, y, w, h: 0.42, fontSize: 19, bold: true, color: cor || C.text2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;

  // ===== E1 (1 a 7)
  const LP = 'Ler o projeto de outra pessoa';
  pres.addSection({ title: LP });
  s = novo('ESCURO', LP);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 11', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('A oficina não esquece', { placeholder: 'title' });
  s.addText('O programa fecha, e as ordens somem. Hoje elas vão para um arquivo e voltam quando a oficina abre de novo.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Uma oficina, muitos equipamentos', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaSave', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 25 min · slides 1 a 7. Boas-vindas. Quinta aula da SA2. Duas frases para repetir o dia todo: "onde isso ficou guardado?" e "volta do arquivo o que o construtor recebe".');

  s = novo('CONTEUDO', LP);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'Ler o projeto de outra pessoa', 'A atividade para casa, no Visual Studio'],
    ['2', 'O fiscal de JSON', 'Papel e Visual Studio'],
    ['3', 'O jogo que lembra', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'O save estragado', 'Visual Studio'],
    ['5', 'A oficina não esquece', 'Em dupla: o projeto da oficina e o GitHub'],
    ['', 'Fechamento', 'Passa ou não passa? E o semáforo']], 0.6, 1.4, 12.1, [0.8, 5.6, 5.7], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, com a capa. E1 25 + E2 27 + E3 33 + E4 30 + E5 88 + E6 22 = 225 min letivos. O intervalo de 15 min fica fora da soma. As duplas da SA2 continuam as mesmas; só na atividade 1 a dupla é outra.');

  s = novo('CONTEUDO', LP);
  s.addText('O semáforo da última aula', { placeholder: 'title' });
  linhas(s, 1.5, 1.2, 1.42, [['Escolher o gesto', 'Quantas músicas tem cada artista na playlist? Que gesto é esse?', C.accent1], ['A seta', 'Quais jogos custam menos de 50 reais? O que vem antes e depois da seta?', C.accent2], ['new { }', 'O mural guardou nome e gols. Em que arquivo está essa classe?', C.accent3]], { tam: 22, tamT: 25, wT: 3.3 });
  destaqueFinal(s, 'As cinco respostas do supervisor continuam funcionando?', 5.95, 0.9, 27);
  s.addNotes('3 min. Faça só a pergunta da frase que teve mais vermelhos na Aula 10. RESPOSTAS (não projetar): fazer montes, por causa da palavra "cada"; antes da seta, jogo; depois, jogo.Preco < 50; em nenhum arquivo: é um tipo anônimo.');

  aberturaAtividade(LP, { n: 1, titulo: 'Ler o projeto de outra pessoa', formato: 'AT01 · em dupla, com outra pessoa · 18 min', icone: 'FaCode',
    ensinado: ['Ler um código que não é seu', 'Achar o que é comum aos tipos', 'Receber uma devolutiva'], ferramenta: ['A sua atividade para casa', 'Visual Studio', 'AT01_ProjetoParaLer, para quem não trouxe'],
    esperado: ['Quatro respostas tiradas do código', 'Contar o que entendeu', 'Marcar a própria lista'], conduzir: 'quem fez não explica. A leitura do colega é a devolutiva. Olhe N4 e N5 em cada projeto.',
    notas: 'AT01, 18 min: trocar de lugar 2, ler 7, conversar 6, marcar a própria lista 3. É a devolutiva da BE-NP1b, formativa. Dupla DIFERENTE da dupla da SA2. Quem não trouxe usa o AT01_ProjetoParaLer e combina a data com você.' });

  s = novo('ATIVIDADE', LP);
  s.addText('Troque de lugar e leia', { placeholder: 'title' });
  passos(s, ['Forme dupla com quem não é a sua dupla da SA2', 'Deixe o projeto aberto e a explicação virada para baixo', 'Sente no lugar da outra pessoa. Execute uma vez', 'Leia em silêncio, 7 minutos, e preencha a tabela'], 0.6, 1.45, 12.1, 0.84, 1.0, 24);
  destaqueFinal(s, 'Quem fez não explica. O código tem que falar sozinho.', 5.65, 1.1, 30);
  s.addNotes('2 min para trocar e 7 de leitura, em silêncio. Circule com a lista da turma. Olhe dois itens em cada projeto: N4 (nenhum if pergunta o tipo) e N5 (a explicação com as próprias palavras). Se quem leu não entendeu, isso já é a devolutiva. RESPOSTAS do projeto pronto (não projetar): chef, confeiteira e garçom; o comum está em Personagem; o dado próprio é Prato, Camadas ou Mesas; quem gasta mais é o garçom, 40.');

  s = novo('ATIVIDADE', LP);
  s.addText('Conte o que você entendeu', { placeholder: 'title' });
  emLinha(s, 1.45, 2.95, [['Quem leu', 'conta primeiro, olhando as quatro respostas', 'FaComment', C.accent1], ['Quem fez', 'escuta. No fim, diz: “é isso” ou “faltou isto”', 'FaUser', C.accent2], ['Troquem', 'três minutos para cada um', 'FaExchangeAlt', C.accent3]], { tam: 22, tamT: 28 });
  destaqueFinal(s, 'Fale do código: “em que linha eu vi isso?”', 4.65, 1.0, 30);
  destaqueFinal(s, 'Depois, volte ao seu lugar e marque N1 a N6 no seu projeto.', 5.95, 0.9, 27);
  s.addNotes('6 min de conversa: avise a troca aos 3. Depois, 3 min para cada um marcar a própria lista. Um "ainda não" ganha uma data, escrita no caderno. Se virar crítica à pessoa, volte ao código. Registre N1 a N6 nos Critérios, seção 9. As horas não presenciais seguem a regra da escola (PEN-09).');

  s = novo('CONTEUDO', LP);
  s.addText('Fechou sem salvar', { placeholder: 'title' });
  await imagem(s, AI('esquece_e_lembra.png'), 0.6, 1.2, 12.1, 4.75, 'Sem arquivo, o programa esquece. Com arquivo, ele grava antes de fechar e carrega quando abre', { moldura: false });
  destaqueFinal(s, 'E a oficina, quando fecha: onde ficam as ordens?', 6.1, 0.8, 30);
  s.addNotes('2 min. "Desliguei o videogame sem salvar. O que acontece?" Todo mundo sabe. RESPOSTA (não projetar): em lugar nenhum. A memória se apaga quando o programa fecha; toda vez, as dez ordens voltam ao começo, porque estão escritas no Program.cs.');

  // ===== E2 (8 a 14)
  const FJ = 'O fiscal de JSON';
  pres.addSection({ title: FJ });
  s = novo('CONTEUDO', FJ);
  s.addText('JSON: um texto com regras', { placeholder: 'title' });
  await imagem(s, AI('partes_do_json.png'), 0.6, 1.2, 12.1, 4.75, 'Um arquivo JSON com as partes marcadas: colchetes, chaves, texto, número, true ou false e a vírgula', { moldura: false });
  destaqueFinal(s, 'Pessoas leem. Programas também, até os de outra linguagem.', 6.1, 0.8, 28);
  s.addNotes('E2 · 27 min · slides 8 a 14. 7 min para os três slides da exposição. Lê-se "jeisson". Aponte de cima para baixo: colchetes, lista; chaves, objeto. É o conhecimento 2.3 da ementa (PC p. 48).');

  s = novo('CONTEUDO', FJ);
  s.addText('Cinco regras', { placeholder: 'title' });
  linhas(s, 1.35, 0.95, 1.08, [['"Fase"', 'O nome do dado vai entre aspas duplas', C.accent1], ['"Bia"  3  true', 'Texto com aspas. Número, true e false, sem', C.accent2], ['"Fase": 3,', 'Entre um dado e o próximo, vírgula', C.accent3], ['"Zerado": false', 'Depois do último, nada', C.accent4], ['7.5', 'Número quebrado usa ponto', C.accent1]], { tam: 25, tamT: 25, wT: 3.6 });
  s.addNotes('Uma regra por vez, com um exemplo no quadro. As duas que mais derrubam são a 3 e a 4: a vírgula que falta e a que sobra. true e false são com letra minúscula.');

  s = novo('CONTEUDO', FJ);
  s.addText('Vocês já conhecem os tipos', { placeholder: 'title' });
  tabela(s, [['No JSON', 'Um exemplo', 'No C#'],
    ['Texto', '"PRENSA-08"', 'string'],
    ['Número', '90  ou  7.5', 'int, double'],
    ['Verdadeiro ou falso', 'true, false', 'bool'],
    ['Objeto', '{ "Minutos": 40 }', 'um objeto de uma classe'],
    ['Lista', '[ ... ]', 'List<...>']], 0.6, 1.4, 12.1, [3.9, 4.4, 3.8], { tam: 24, rowH: 0.7, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Uma lista de ordens: que símbolo abre e que símbolo fecha?', 5.95, 0.9, 28);
  s.addNotes('RESPOSTA (não projetar): abre com [ e fecha com ]. A turma completa a última coluna antes de você ler. Conhecimentos 2.3.2 e 2.3.4 (PC p. 48). Se perguntarem por data: vai como texto.');

  aberturaAtividade(FJ, { n: 2, titulo: 'O fiscal de JSON', formato: 'AT02 · jogo, em dupla · 18 min', icone: 'FaSearch',
    ensinado: ['Ler um JSON com olho de fiscal', 'Achar a vírgula que falta', 'Achar a vírgula que sobra'], ferramenta: ['Papel, por 8 minutos', 'Depois, Visual Studio', 'Projeto AT02_FiscalDeJson'],
    esperado: ['Dizer a linha do defeito', 'Dizer a regra quebrada', 'Os seis arquivos passando'], conduzir: 'sem computador no começo. Passe pelas mesas sem corrigir. Os pontos são só do jogo.',
    notas: 'AT02, 18 min: papel 8, programa fiscal 4, conserto 6. Gameficação (MSEP p. 123): o objetivo é um só, reconhecer as regras do JSON.' });

  s = novo('ATIVIDADE', FJ);
  s.addText('Seis arquivos. Quais passam?', { placeholder: 'title' });
  passos(s, ['No papel, 8 minutos: quem passa e quem não passa?', 'Quem não passa: em que linha está o defeito?', 'Só depois, abram o AT02_FiscalDeJson e executem', 'Cada resposta certa da dupla vale 1 ponto'], 0.6, 1.4, 12.1, 0.8, 0.95, 24);
  destaqueFinal(s, 'O programa diz a linha em que ele parou. É a do defeito?', 5.5, 1.1, 30);
  s.addNotes('8 min no papel e 4 na tela. Os seis arquivos estão no caderno. RESPOSTAS (não projetar): A passa; B falta a vírgula na linha 2, e o programa para na 3; C, Fase sem aspas, linha 3; D passa: é uma lista; E, vírgula sobrando na linha 4, e o programa para na 5; F, 7,5 com vírgula, linha 3. "Por que ele parou depois?" Porque só na linha seguinte ele tem certeza.');

  s = novo('ATIVIDADE', FJ);
  s.addText('O conserto', { placeholder: 'title' });
  await imagem(s, AI('vs_virgula_esquecida.png'), 0.6, 1.35, 7.2, 3.1, 'O arquivo JSON aberto no Visual Studio, com o risquinho verde onde falta a vírgula e o contador de avisos no rodapé');
  tresCartoes(s, 8.05, 4.65, 1.35, 1.08, 0.94, [['Pasta saves', 'abram cada arquivo', 'FaFolderOpen', C.accent1], ['Risquinho verde', 'mostra o lugar', 'FaSearch', C.accent3], ['É um aviso', 'o programa compila', 'FaExclamation', C.accent2]], 19);
  destaqueFinal(s, 'Consertem os quatro. A meta: seis vezes a palavra “passa”.', 4.75, 0.9, 28);
  destaqueFinal(s, 'Escrevam no caderno uma regra para lembrar.', 5.95, 0.85, 27);
  s.addNotes('6 min. A imagem é do jogo da próxima atividade: captura real de 26/12/2026. É um aviso, e não um erro, porque um arquivo de dados não impede o programa de compilar. O problema só aparece quando o programa lê. RESPOSTAS (não projetar): B, vírgula depois de "Rafa"; C, "Fase"; E, tirar a última vírgula; F, 7.5.');

  s = novo('CONTEUDO', FJ);
  s.addText('Onde a gente tropeçou?', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.1, [['Falta', 'vírgula entre um dado e o próximo', 'FaMinus', C.accent4], ['Sobra', 'vírgula depois do último', 'FaPlus', C.accent2], ['Troca', '7,5 no lugar de 7.5', 'FaExchangeAlt', C.accent1]], 21);
  destaqueFinal(s, 'Olhe a linha indicada. E a de cima.', 4.1, 1.2, 36);
  destaqueFinal(s, 'Quem errou o arquivo E? Mão levantada.', 5.6, 1.0, 28);
  s.addNotes('2 min. O arquivo E, da vírgula sobrando, é o que mais gente deixa passar. Se mais da metade errou, escreva no quadro um objeto de três linhas e peça para alguém pôr as vírgulas: são duas, e não três.');

  // ===== E3 (15 a 23)
  const JL = 'O jogo que lembra';
  pres.addSection({ title: JL });
  aberturaAtividade(JL, { n: 3, titulo: 'O jogo que lembra', formato: 'AT03 · individual, junto com o docente · 30 min', icone: 'FaCode',
    ensinado: ['Gravar uma lista num arquivo', 'Carregar a lista de volta', 'Onde o arquivo fica'], ferramenta: ['Visual Studio', 'Projeto AT03_JogoSalvo', 'Gerenciador de Soluções'],
    esperado: ['Achar o arquivo no projeto', 'A fase da Bia subindo', 'Dizer de onde veio o número'], conduzir: 'digite junto. A turma executa várias vezes seguidas: é a repetição que mostra o arquivo.',
    notas: 'E3 · 33 min · slides 15 a 22. AT03, 30 min: ver o problema 4, gravar 8, um dado por linha 4, carregar 10, mexer no arquivo 4. Mais 3 min do exemplo no slide 22.' });

  s = novo('ATIVIDADE', JL);
  s.addText('Passo 1: ele esquece', { placeholder: 'title' });
  rotulo(s, 'Primeira vez', 0.6, 1.3, 5.9);
  consoleTela(s, TELA('AT03_JogoSalvo', 'primeira'), 0.6, 1.8, 5.9, 2.0, 16);
  rotulo(s, 'Segunda vez', 6.8, 1.3, 5.9);
  consoleTela(s, TELA('AT03_JogoSalvo', 'segunda'), 6.8, 1.8, 5.9, 2.0, 16);
  destaqueFinal(s, 'A Bia jogou duas vezes. Cadê a primeira?', 4.2, 1.1, 32);
  destaqueFinal(s, 'Execute duas vezes e responda no caderno.', 5.65, 0.95, 27);
  s.addNotes('4 min. Telas reais. RESPOSTA (não projetar): a fase é 4, nas duas. A primeira não ficou guardada em lugar nenhum: o programa começa sempre criando os mesmos três jogos.');

  s = novo('CONTEUDO', JL);
  s.addText('Onde o arquivo mora', { placeholder: 'title' });
  await imagem(s, AI('tres_pastas.png'), 0.6, 1.35, 12.1, 4.2, 'As pastas AT03_JogoSalvo, bin, Debug e net10.0, e três setas para subir até a pasta do projeto', { moldura: false });
  destaqueFinal(s, 'O caminho já está pronto no seu código. Achou a linha?', 5.85, 0.95, 28);
  s.addNotes('1 min, antes de gravar. O programa executa lá embaixo, em net10.0. Cada ../ sobe uma pasta. Com dois, o arquivo fica dentro de bin e não aparece no Gerenciador. RESPOSTA: string caminho = "../../../saves.json";');

  s = novo('ATIVIDADE', JL);
  s.addText('Passo 2: grave', { placeholder: 'title' });
  codigo(s, ['using System.Text.Json;   // na primeira linha'], 0.6, 1.3, 12.1, 0.72, 20, 'middle');
  codigo(s, ['string texto = JsonSerializer.Serialize(saves);   // no fim do programa', 'File.WriteAllText(caminho, texto);'], 0.6, 2.2, 12.1, 1.2, 19, 'middle');
  tresAoLado(s, 3.65, 1.5, [['Serialize', 'os objetos viram texto', 'FaCode', C.accent1], ['WriteAllText', 'o texto vira arquivo', 'FaSave', C.accent3], ['A tela', 'mudou alguma coisa?', 'FaDesktop', C.accent2]], 20);
  destaqueFinal(s, 'Olhe o Gerenciador de Soluções. Apareceu um arquivo?', 5.4, 0.9, 29);
  txt(s, 'Abra com dois cliques. Em quantas linhas ele está?', { x: 0.6, y: 6.45, w: 12.1, h: 0.45, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('8 min. Digite junto. RESPOSTAS (não projetar): a tela não muda; aparece o saves.json, tudo em uma linha. Se não aparecer, clique em Atualizar no Gerenciador. ERRO comum: faltou o using (CS0103, JsonSerializer não existe).');

  s = novo('ATIVIDADE', JL);
  s.addText('Passo 3: um dado por linha', { placeholder: 'title' });
  codigo(s, ['JsonSerializerOptions formato = new JsonSerializerOptions();', 'formato.WriteIndented = true;', '', 'string texto = JsonSerializer.Serialize(saves, formato);'], 0.6, 1.3, 12.1, 1.85, 19, 'middle');
  await imagem(s, AI('vs_arquivo_no_projeto.png'), 0.6, 3.35, 7.4, 3.1, 'O saves.json aberto e, à direita, marcado no Gerenciador de Soluções');
  tresCartoes(s, 8.25, 4.45, 3.35, 1.07, 0.95, [['Uma lista', 'onde abre?', 'FaBars', C.accent1], ['Um objeto', 'onde fecha?', 'FaCube', C.accent3], ['Um número', 'tem aspas?', 'FaQuestion', C.accent2]], 19);
  txt(s, 'Aponte para o seu colega, na tela.', { x: 0.6, y: 6.53, w: 12.1, h: 0.42, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('4 min. Captura real de 26/12/2026. São 17 linhas. Os espaços e as linhas são só para nós: para o programa, é o mesmo arquivo. O formato vai junto no Serialize.');

  s = novo('ATIVIDADE', JL);
  s.addText('Passo 4: carregue', { placeholder: 'title' });
  destaqueFinal(s, 'Apague as quatro linhas que criam a lista. No lugar delas:', 1.3, 0.75, 26);
  codigo(s, ['string lido = File.ReadAllText(caminho);', 'List<JogoSalvo> saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido)', '    ?? new List<JogoSalvo>();'], 0.6, 2.25, 12.1, 1.55, 18.5, 'middle');
  tresAoLado(s, 4.05, 1.5, [['ReadAllText', 'o arquivo vira texto', 'FaFileAlt', C.accent3], ['Deserialize', 'o texto vira objetos', 'FaCubes', C.accent1], ['??', 'não veio nada? Lista vazia', 'FaQuestion', C.accent2]], 20);
  destaqueFinal(s, 'Execute três vezes. Bia: ____ , ____ , ____', 5.85, 0.95, 31);
  s.addNotes('10 min. É a parte em que mais gente se perde: APAGAR as quatro linhas (a List e os três Add). Se ficarem as duas coisas, CS0128: saves já foi definida. RESPOSTAS (não projetar): 5, 6 e 7, mais uma para cada execução extra. Rafa continua em 10: no PassarDeFase, quem já zerou não sobe. Ouça a sala: alguém vai dizer "ele lembrou!".');

  s = novo('ATIVIDADE', JL);
  s.addText('Passo 5: mexa no arquivo', { placeholder: 'title' });
  passos(s, ['Feche o programa. Abra o saves.json', 'Ponha um quarto jogador, à mão. Cuidado com a vírgula', 'Execute. Ele apareceu?', 'Agora, fase 99. O programa desconfiou?'], 0.6, 1.4, 7.0, 0.95, 1.1, 21);
  codigo(s, ['  {', '    "Jogador": "Nina",', '    "Fase": 5,', '    "Zerado": false', '  }', ']'], 7.85, 1.4, 4.85, 2.55, 18, 'middle');
  b.cartao(s, 7.85, 4.15, 4.85, 1.5, {});
  txt(s, 'A Nina era a última. Agora, vem mais alguém depois dela.', { x: 8.1, y: 4.15, w: 4.4, h: 1.5, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  destaqueFinal(s, 'O que isso ensina sobre guardar dados num arquivo aberto?', 6.0, 0.9, 27);
  s.addNotes('4 min. RESPOSTAS (não projetar): aparece, se a vírgula de quem deixou de ser o último estiver lá. Com 99, o programa não desconfia: vira 100. "Isso é hackear o save." Um arquivo de texto não protege nada; quem protege é a regra na classe, como a Servico faz com 0 minuto. Nunca se guarda senha assim.');

  s = novo('CONTEUDO', JL);
  s.addText('Dois programas, um arquivo', { placeholder: 'title' });
  rotulo(s, 'leituras.json: quem gravou foi o sensor', 0.6, 1.25, 6.0);
  codigo(s, b.ler(path.join(AULA, 'Codigo_Fonte', 'Exemplo_LeiturasDaPrensa', 'leituras.json')), 0.6, 1.7, 6.0, 2.75, 15.5, 'middle');
  rotulo(s, 'O nosso programa leu e perguntou', 6.85, 1.25, 5.85);
  consoleTela(s, TELA('Exemplo_LeiturasDaPrensa'), 6.85, 1.7, 5.85, 1.35, 16);
  codigo(s, ['leituras.Where(leitura =>', '    leitura.Temperatura > limite)'], 6.85, 3.25, 5.85, 1.2, 17, 'middle');
  destaqueFinal(s, 'Eles nunca se viram. O que os dois combinaram?', 4.8, 1.0, 31);
  destaqueFinal(s, 'E a resposta vai para outro arquivo: resumo.json.', 6.05, 0.8, 27);
  s.addNotes('Demonstração, 3 min. Abra o Exemplo_LeiturasDaPrensa e execute. RESPOSTA (não projetar): combinaram o formato: JSON, com os nomes Hora e Temperatura. O Where é o da Aula 10. O resumo.json é gravado com um tipo anônimo. É assim que máquina, sistema e aplicativo conversam.');

  s = novo('ESCURO', JL);
  secao(s, 'Intervalo', 'Quinze minutos. Salve o seu projeto antes de sair.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Enquanto isso: confira se cada computador tem a pasta exemplos dentro do AT03_JogoSalvo e separe os cadernos da AT05, um por dupla.');

  // ===== E4 (24 a 31)
  const SE = 'O save estragado';
  pres.addSection({ title: SE });
  aberturaAtividade(SE, { n: 4, titulo: 'O save estragado', formato: 'AT04 · individual, junto com o docente · 28 min', icone: 'FaBug',
    ensinado: ['Ler a exceção do arquivo', 'try e catch, sem perder os dados', 'Por que um dado não volta'], ferramenta: ['Visual Studio', 'O seu projeto da AT03', 'A pasta exemplos'],
    esperado: ['Dizer a linha do defeito', 'Tratar o erro com try e catch', 'Explicar por que um dado não voltou'], conduzir: 'digite junto a Parte B. Depois de cada teste, a turma abre o arquivo e conta o que viu.',
    notas: 'E4 · 30 min · slides 24 a 31. AT04, 28 min: Parte A 6, Parte B 12, Parte C 10. Mais 2 min da regra do dia. NÃO AVISE que os dados vão sumir na Parte B, e NÃO CONTE quem é o culpado das moedas na Parte C: as duas descobertas são da turma.' });

  s = novo('ATIVIDADE', SE);
  s.addText('Parte A: estrague de propósito', { placeholder: 'title' });
  passos(s, ['Copie o conteúdo de exemplos/tres_jogos_sem_virgula.json', 'Cole no lugar do que está no saves.json. Execute'], 0.6, 1.3, 12.1, 0.68, 0.8, 23);
  await imagem(s, AI('vs_excecao_json.png'), 0.6, 3.0, 12.1, 2.85, 'O Visual Studio parado no Deserialize, com a janela da exceção: JsonException, LineNumber 8');
  destaqueFinal(s, 'O nome da exceção, o LineNumber e a linha do defeito.', 6.1, 0.8, 28);
  s.addNotes('6 min. Captura real de 26/12/2026. RESPOSTAS (não projetar): JsonException; 8; falta a vírgula no fim da linha 8 do editor. O computador conta a partir do ZERO: LineNumber 8 é a linha 9, onde ele percebeu. O defeito está na de cima. A coincidência do 8 confunde: refaça a conta com a turma.');

  s = novo('ATIVIDADE', SE);
  s.addText('Parte B: trate o erro', { placeholder: 'title' });
  codigo(s, ['List<JogoSalvo> saves = new List<JogoSalvo>();', '', 'try', '{', '    string lido = File.ReadAllText(caminho);', '    saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido) ?? saves;', '}', 'catch (JsonException erro)', '{', '    Console.WriteLine($"O arquivo parou na linha {erro.LineNumber + 1}.");', '}'], 0.6, 1.3, 12.1, 3.75, 17, 'middle');
  consoleTela(s, TELA('AT04_ParteB', 'vírgula apagada'), 0.6, 5.2, 6.0, 1.05, 17);
  b.cartao(s, 6.85, 5.2, 5.85, 1.05, {});
  txt(s, 'O programa não caiu. Deu certo?', { x: 7.1, y: 5.2, w: 5.4, h: 1.05, fontSize: 26, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Agora abra o saves.json.', { x: 0.6, y: 6.4, w: 12.1, h: 0.5, fontSize: 24, bold: true, color: C.accent4, valign: 'middle' });
  s.addNotes('Parte dos 12 min. Eles leram try e catch na Aula 3; hoje, escrevem. Digite junto. Festeje pouco e peça para abrirem o arquivo. ESPERE O SILÊNCIO antes de passar o slide. RESPOSTA (não projetar): só tem []. Quem apagou foi o nosso programa: a lista estava vazia, e o WriteAllText gravou por cima.');

  s = novo('ATIVIDADE', SE);
  s.addText('Quem apagou os jogos?', { placeholder: 'title' });
  emLinha(s, 1.35, 2.7, [['Não leu', 'a lista ficou vazia', 'FaTimes', C.accent4], ['Não caiu', 'e seguiu em frente', 'FaRunning', C.accent2], ['Gravou', 'por cima dos três jogos', 'FaSave', C.accent1]], { tam: 21, tamT: 27, numeros: true });
  rotulo(s, 'Dentro do catch, antes que o programa grave por cima:', 0.6, 4.2, 12.1);
  codigo(s, ['File.Copy(caminho, "../../../saves_com_erro.json", true);'], 0.6, 4.65, 12.1, 0.8, 21, 'middle');
  destaqueFinal(s, 'Esconder o erro é pior que cair. Avise e guarde uma cópia.', 5.75, 1.0, 29);
  s.addNotes('Deixe a turma dizer onde pôr a cópia ANTES de mostrar este slide. Colem de novo o exemplo sem a vírgula e executem. RESPOSTAS (não projetar): dois arquivos; o saves_com_erro.json dá para consertar, porque ainda tem os três jogos. O true quer dizer: se já existe uma cópia, troque.');

  s = novo('ATIVIDADE', SE);
  s.addText('Parte C: agora com moedas', { placeholder: 'title' });
  codigo(s, ['public int Moedas { get; private set; }', '', 'public void GanharMoedas(int moedas)', '{', '    Moedas = Moedas + moedas;', '}'], 0.6, 1.35, 7.3, 2.45, 18, 'middle');
  tresCartoes(s, 8.15, 4.55, 1.35, 1.28, 1.17, [['Na classe', 'a propriedade e o método', 'FaCube', C.accent1], ['No foreach', '10 moedas para cada um', 'FaCoins', C.accent2]], 20);
  codigo(s, ['save.GanharMoedas(10);'], 0.6, 4.0, 12.1, 0.72, 20, 'middle');
  destaqueFinal(s, 'Cole o exemplos/tres_jogos.json e execute três vezes.', 4.95, 0.85, 28);
  destaqueFinal(s, 'As fases sobem. E as moedas?', 6.0, 0.9, 32);
  s.addNotes('10 min com os dois próximos slides. A linha do Console.WriteLine, com as moedas, está no caderno. RESPOSTA (não projetar): 10, 10 e 10. No arquivo, elas estão: "Moedas": 10. Faça todos abrirem o saves.json para ver.');

  s = novo('ATIVIDADE', SE);
  s.addText('Está no arquivo. Não está no objeto', { placeholder: 'title' });
  codigo(s, ['{', '  "Jogador": "Bia",', '  "Fase": 5,', '  "Zerado": false,', '  "Moedas": 10', '}'], 0.6, 1.4, 5.6, 2.75, 20, 'middle');
  codigo(s, ['public JogoSalvo(string jogador,', '    int fase, bool zerado)', '{', '    Jogador = jogador;', '    Fase = fase;', '    Zerado = zerado;', '}'], 6.45, 1.4, 6.25, 2.75, 18, 'middle');
  destaqueFinal(s, 'Quem monta o objeto quando o arquivo é lido?', 4.5, 1.1, 33);
  destaqueFinal(s, 'Compare os dois quadros antes de responder.', 5.95, 0.9, 27);
  s.addNotes('NÃO CONTE. Espere pelo menos um minuto. RESPOSTA (não projetar): o construtor. Ele recebe três dados, e o arquivo tem quatro. Anote quantos descobriram sozinhos: o número vai para o registro.');

  s = novo('CONTEUDO', SE);
  s.addText('O construtor é a porta de volta', { placeholder: 'title' });
  await imagem(s, AI('o_que_volta.png'), 0.6, 1.2, 12.1, 4.75, 'O construtor recebe jogador, fase e zerado. As moedas não têm lugar e voltam como zero', { moldura: false });
  destaqueFinal(s, 'Conserte o seu construtor. As moedas têm que subir: 20, 30, 40.', 6.1, 0.8, 27);
  s.addNotes('Mostre só depois da resposta da turma. RESPOSTA (não projetar): public JogoSalvo(string jogador, int fase, bool zerado, int moedas), com Moedas = moedas; O nome do parâmetro é o da propriedade, com minúscula: com outro nome, o programa para (InvalidOperationException). ERRO comum: recebeu e não guardou; as moedas continuam em 10.');

  s = novo('CONTEUDO', SE);
  s.addText('A regra do dia', { placeholder: 'title' });
  destaqueFinal(s, 'Volta do arquivo o que o ____________ recebe.', 1.6, 1.5, 40);
  tresAoLado(s, 3.55, 1.7, [['Gravar', 'leva todas as propriedades', 'FaUpload', C.accent1], ['Carregar', 'usa o construtor', 'FaDownload', C.accent3], ['Deu erro', 'avise e guarde uma cópia', 'FaLifeRing', C.accent4]], 21);
  destaqueFinal(s, 'Terminou antes? Apague o saves.json, execute e trate o outro erro.', 5.75, 1.0, 26);
  s.addNotes('2 min. A turma completa, e você escreve no quadro: construtor. Quem terminar antes: a exceção é FileNotFoundException; um segundo catch, com "Primeira vez: ainda não há jogo salvo."');

  // ===== E5 (32 a 47)
  const ON = 'A oficina não esquece';
  pres.addSection({ title: ON });
  s = novo('CONTEUDO', ON);
  s.addText('“Concluí ontem. Hoje voltou”', { placeholder: 'title' });
  await imagem(s, AI('seis_aulas_sa2.png'), 0.6, 1.2, 12.1, 4.75, 'As seis aulas da SA2, com a de hoje em destaque: guardar as ordens no arquivo', { moldura: false });
  destaqueFinal(s, 'A quinta de seis aulas: as ordens ficam guardadas.', 6.1, 0.8, 29);
  s.addNotes('E5 · 88 min · slides 32 a 47. 2 min. Situação-problema (MSEP p. 116), empresa fictícia. A Carla concluiu a ordem 108 ontem; hoje o programa abriu, e ela estava em andamento de novo. Na Aula 12 vem a entrega, com o equipamento surpresa. Não prometa datas (PEN-01).');

  s = novo('CONTEUDO', ON);
  s.addText('Do treino para a oficina', { placeholder: 'title' });
  tabela(s, [['', 'No jogo', 'Na oficina'],
    ['A lista', 'saves', 'ordens'],
    ['O arquivo', 'saves.json', '?'],
    ['Muda a cada dia', 'a fase', '?'],
    ['Quem lê e grava', 'o Program.cs', 'uma classe só para isso'],
    ['Arquivo com erro', 'avisa e guarda uma cópia', 'igual']], 0.6, 1.4, 12.1, [3.7, 4.2, 4.2], { tam: 24, rowH: 0.7, negritoCol0: true, destaque: [2, 3] });
  destaqueFinal(s, 'Deixem a AT03 e a AT04 abertas ao lado.', 5.95, 0.9, 29);
  s.addNotes('2 min. A turma completa a coluna da oficina antes de você ler. RESPOSTAS (não projetar): ordens.json; o status da ordem.');

  s = novo('CONTEUDO', ON);
  s.addText('A ordem vira uma ficha', { placeholder: 'title' });
  await imagem(s, AI('ordem_vira_ficha.png'), 0.6, 1.15, 12.1, 4.95, 'A ordem, com o objeto e as regras, vira a ficha, só com dados, e vai para o arquivo. Na volta, é refeita pelos próprios métodos', { moldura: false });
  destaqueFinal(s, 'Por que não gravar a ordem direto, como no jogo?', 6.2, 0.72, 28);
  s.addNotes('2 min. RESPOSTA (não projetar): dentro da ordem mora um Equipamento, que é uma classe abstrata: o programa não consegue criar um na volta. Foi testado: gravar, até grava; carregar, não. E a máquina já está no cadastro: basta o nome dela. O que tem regra não viaja; viaja a ficha.');

  s = novo('CONTEUDO', ON);
  s.addText('Uma classe para cuidar do arquivo', { placeholder: 'title' });
  tabela(s, [['ArquivoDeOrdens', 'O que faz', 'Quem escreve'],
    ['Gravar(ordens)', 'as ordens viram fichas, texto e arquivo', 'vocês, na Parte A'],
    ['Carregar(equipamentos)', 'o arquivo vira texto, fichas e ordens', 'vocês, na Parte B'],
    ['GuardarCopia()', 'copia o arquivo com erro', 'já está pronto'],
    ['FazerFicha e RefazerOrdem', 'da ordem para a ficha, e a volta', 'já estão prontos']], 0.6, 1.4, 12.1, [4.0, 5.1, 3.0], { tam: 21, rowH: 0.78, negritoCol0: true, destaque: [1, 2] });
  destaqueFinal(s, 'O resto do programa só pede: “grave”, “carregue”.', 5.75, 1.0, 31);
  s.addNotes('2 min com o próximo slide. É a técnica de código limpo de hoje: se um dia for um banco de dados, só esta classe muda. O formato (um dado por linha, acentos e o status por extenso) já está no construtor: Material Teórico, seção 12.');

  s = novo('CONTEUDO', ON);
  s.addText('Os papéis invertem de novo', { placeholder: 'title' });
  tabela(s, [['', 'Digita', 'Enquanto isso, a outra pessoa'],
    ['Pessoa 1', 'Parte A: gravar\nParte C: o fim do turno', 'lê o caderno, confere a tela e o arquivo'],
    ['Pessoa 2', 'Parte B: carregar\nParte D: o arquivo com erro', 'lê o caderno, confere a tela e o arquivo']], 0.6, 1.45, 12.1, [2.0, 5.0, 5.1], { tam: 23, rowH: 1.05, negritoCol0: true });
  tresAoLado(s, 5.0, 1.0, [['Comece', 'com git pull', 'FaDownload', C.accent1], ['Termine', 'com git push', 'FaUpload', C.accent3], ['Avise', '“enviei”', 'FaComment', C.accent2]], 21);
  destaqueFinal(s, 'Cada parte, no computador de quem digita.', 6.25, 0.65, 25);
  s.addNotes('Cada pessoa tem de 36 a 38 min de teclado. São três trocas de computador. BE-CS03 (PC p. 49). Trio: a terceira pessoa digita a Parte C.');

  aberturaAtividade(ON, { n: 5, titulo: 'A oficina não esquece', formato: 'AT05 · em dupla · 80 min', icone: 'FaUserFriends',
    ensinado: ['Gravar objetos que têm regras', 'Carregar e refazer as ordens', 'Proteger os dados do arquivo'], ferramenta: ['Visual Studio e Terminal', 'A pasta AT05_Arquivos', 'GitHub'],
    esperado: ['A mesma tela, com menos código', 'A 108 concluída amanhã também', 'O arquivo com erro não derruba'], conduzir: 'a Parte B é a mais importante: não encurte. Comece a conferir aos 45 minutos.',
    notas: 'AT05, 80 min: preparação 6, Parte A 20, Parte B 22, Parte C 16, Parte D 16. Quem não tiver o Gravar aos 18 min recebe a AT07. Enquanto circula, anote fatos na ficha da dupla (Critérios, seção 6), sem nível.' });

  s = novo('ATIVIDADE', ON);
  s.addText('Preparação', { placeholder: 'title' });
  passos(s, ['As duas pessoas: git pull. Executem', 'É a tela do fim da Aula 10?', 'Copiem a tela inteira para o Bloco de Notas', 'Conversem: por que não dá para gravar a lista ordens direto?'], 0.6, 1.4, 12.1, 0.84, 1.0, 24);
  destaqueFinal(s, 'A tela guardada é o gabarito da Parte B.', 5.65, 1.1, 32);
  s.addNotes('6 min. RESPOSTA (não projetar): Equipamento é uma classe abstrata. Sem internet: plano B, no guia. Dupla sem projeto: PontoDePartida_Aula10.');

  s = novo('ATIVIDADE', ON);
  s.addText('Parte A: gravar', { placeholder: 'title' });
  passos(s, ['Copiem a pasta Arquivos para dentro do projeto', 'Leiam OrdemGravada.cs: o que ela tem? O que ela não tem?', 'No ArquivoDeOrdens, escrevam o Gravar'], 0.6, 1.35, 12.1, 0.74, 0.88, 23);
  tresAoLado(s, 4.1, 1.55, [['1. fichas', 'Select e FazerFicha', 'FaListOl', C.accent1], ['2. texto', 'Serialize, com o formato', 'FaCode', C.accent2], ['3. arquivo', 'WriteAllText, no Caminho', 'FaSave', C.accent3]], 20);
  destaqueFinal(s, 'O Gravar são três linhas, uma para cada cartão.', 5.95, 0.9, 29);
  s.addNotes('Parte A, 20 min com o próximo slide. Digita a Pessoa 1. RESPOSTA (não projetar): List<OrdemGravada> fichas = ordens.Select(ordem => FazerFicha(ordem)).ToList(); string texto = JsonSerializer.Serialize(fichas, formato); File.WriteAllText(Caminho, texto); A OrdemGravada só tem dados e o construtor: nenhuma regra. A pasta Arquivos fica AO LADO de Maquinas e Ordens.');

  s = novo('ATIVIDADE', ON);
  s.addText('Parte A: peçam para gravar', { placeholder: 'title' });
  rotulo(s, 'Antes da linha que cria a ordem101:', 0.6, 1.2, 12.1);
  codigo(s, ['ArquivoDeOrdens arquivo = new ArquivoDeOrdens("../../../ordens.json");'], 0.6, 1.65, 12.1, 0.75, 18.5, 'middle');
  rotulo(s, 'No fim do programa:', 0.6, 2.5, 12.1);
  codigo(s, ['arquivo.Gravar(ordens);', 'Console.WriteLine();', 'Console.WriteLine($"{ordens.Count} ordens gravadas.");'], 0.6, 2.95, 12.1, 1.4, 18.5, 'middle');
  destaqueFinal(s, 'Abram o ordens.json e procurem a 103. O status está por extenso?', 4.6, 0.85, 26);
  terminal(s, ['PS ...> git commit -m "Ordens gravadas em JSON"'], 0.6, 5.65, 12.1, 0.65, 18);
  txt(s, 'Pessoa 1: git push. Depois, avise: “enviei”.', { x: 0.6, y: 6.45, w: 12.1, h: 0.45, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Falta também o using SA1_CadastroDaOficina.Arquivos; no alto. Sem ele, CS0246: ArquivoDeOrdens não foi encontrado. RESPOSTAS (não projetar): "Status": "Aberta" no cartão X; "EmAndamento", com a Carla Dias, no Y. Se aparecer número no status ou o arquivo em uma linha, faltou o formato no Serialize.');

  s = novo('ATIVIDADE', ON);
  s.addText('Parte B: carregar', { placeholder: 'title' });
  passos(s, ['Pessoa 2: git pull. O ordens.json veio junto?', 'Escrevam o Carregar: texto, fichas, ordens. O mesmo formato!', 'No Program.cs, apaguem da ordem101 até ordens.Add(ordem110);'], 0.6, 1.35, 12.1, 0.74, 0.88, 23);
  rotulo(s, 'No lugar de mais de 50 linhas, uma:', 0.6, 3.95, 12.1);
  codigo(s, ['List<OrdemDeServico> ordens = arquivo.Carregar(equipamentos);'], 0.6, 4.4, 12.1, 0.8, 20, 'middle');
  destaqueFinal(s, 'T1: comparem com a tela guardada. O que mudou?', 5.45, 0.85, 30);
  txt(s, 'Commit: “Ordens carregadas do arquivo”. Depois, git push.', { x: 0.6, y: 6.45, w: 12.1, h: 0.45, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Parte B, 22 min. Digita a Pessoa 2, no computador dela. RESPOSTAS (não projetar): string texto = File.ReadAllText(Caminho); List<OrdemGravada> fichas = JsonSerializer.Deserialize<List<OrdemGravada>>(texto, formato) ?? new List<OrdemGravada>(); return fichas.Select(ficha => RefazerOrdem(ficha, equipamentos)).ToList(); T1: nada muda. Peça a prova: mudem um tempo no ordens.json e executem. O RefazerOrdem chama Iniciar e Concluir porque o Status tem private set, e assim as regras continuam valendo. No gabarito, o Program.cs passa de 244 para 190 linhas.');

  s = novo('ATIVIDADE', ON);
  s.addText('Parte C: o fim do turno', { placeholder: 'title' });
  codigo(s, ['Console.Write("Antes de fechar: que ordem foi concluída? (0 para nenhuma) ");', 'int numero = Convert.ToInt32(Console.ReadLine());'], 0.6, 1.3, 12.1, 1.15, 17, 'middle');
  rotulo(s, 'Se o número for maior que zero, achem a ordem e concluam:', 0.6, 2.55, 12.1);
  codigo(s, ['ordens.First(ordem => ordem.Numero == numero).Concluir();'], 0.6, 3.0, 12.1, 0.8, 20, 'middle');
  tresAoLado(s, 4.05, 1.4, [['T2: 108', 'digitem e fechem', 'FaCheckDouble', C.accent1], ['Abram de novo', 'digitem 0', 'FaPlay', C.accent3], ['Pergunta 3', 'quanto trabalho falta?', 'FaClock', C.accent2]], 21);
  destaqueFinal(s, 'Faltavam 310 minutos. E agora?', 5.75, 0.9, 32);
  s.addNotes('Parte C, 16 min com o próximo slide. Digita a Pessoa 1. As linhas vão antes do arquivo.Gravar(ordens). No cartão Y, faltavam 325. RESPOSTAS (não projetar): 270 no X e 285 no Y: a 108 tinha 40 minutos. É O PONTO ALTO DA AULA: peça para a dupla ler o número em voz alta. A primeira tela ainda mostra 310: a pergunta vem no fim. O efeito aparece quando o programa abre de novo.');

  s = novo('ATIVIDADE', ON);
  s.addText('Parte C: a regra continua valendo', { placeholder: 'title' });
  rotulo(s, 'T3: executem e digitem 105', 0.6, 1.25, 12.1);
  consoleTela(s, trecho(TELA('AT05_ParteC_X', 'recusada'), 'Antes de fechar', 'A ordem 105'), 0.6, 1.7, 12.1, 1.15, 17);
  passos(s, ['Sem o try, o programa cai. Que exceção é essa?', 'Tratem como na AT04, com catch (InvalidOperationException recusa)', 'Mostrem recusa.Message'], 0.6, 3.1, 12.1, 0.7, 0.82, 22);
  destaqueFinal(s, 'Quem escreveu essa frase? Quando?', 5.65, 0.72, 29);
  txt(s, 'Commit: “Conclusão da ordem antes de fechar”. Depois, git push.', { x: 0.6, y: 6.47, w: 12.1, h: 0.45, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('RESPOSTAS (não projetar): InvalidOperationException. A frase é da própria dupla: está no Concluir da OrdemDeServico, desde a Aula 4. O número 999 também cai no catch, com a mensagem em inglês "Sequence contains no matching element": é o First que não achou. Só Enter derruba o programa (FormatException): peça para digitarem 0.');

  s = novo('ATIVIDADE', ON);
  s.addText('Parte D: o arquivo com erro', { placeholder: 'title' });
  passos(s, ['Pessoa 2: git pull. Guardem uma cópia do ordens.json na área de trabalho', 'Apaguem a vírgula depois de "Numero": 104. Executem', 'Que exceção apareceu?', 'A lista nasce vazia. O try carrega. O catch avisa a linha e guarda a cópia'], 0.6, 1.35, 12.1, 0.8, 0.95, 22);
  codigo(s, ['arquivo.GuardarCopia();   // já está pronto'], 0.6, 5.25, 12.1, 0.7, 20, 'middle');
  destaqueFinal(s, 'É a AT04 de novo. Deixem o projeto aberto ao lado.', 6.15, 0.72, 27);
  s.addNotes('Parte D, 16 min com o próximo slide. Digita a Pessoa 2. RESPOSTAS (não projetar): JsonException. List<OrdemDeServico> ordens = new List<OrdemDeServico>(); try { ordens = arquivo.Carregar(equipamentos); } catch (JsonException erro) { a mensagem com erro.LineNumber + 1; arquivo.GuardarCopia(); } No alto, using System.Text.Json; Quem esquecer o GuardarCopia perde o arquivo: a cópia da área de trabalho salva o dia.');

  s = novo('ATIVIDADE', ON);
  s.addText('T4: caiu? Perdeu?', { placeholder: 'title' });
  consoleTela(s, [TELA('Turno_X', 'arquivo com erro').find((x) => x.startsWith('O ordens.json parou')), '...', '0 ordens gravadas.'], 0.6, 1.35, 12.1, 1.45, 17);
  tabela(s, [['', 'A nossa resposta'], ['O programa caiu?', ''], ['As ordens se perderam?', ''], ['Onde elas estão?', '']], 0.6, 3.05, 12.1, [4.6, 7.5], { tam: 23, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Consertem a cópia e colem de volta: 10 ordens gravadas.', 5.65, 0.72, 27);
  txt(s, 'Commit: “Arquivo com erro não derruba o programa”. git push.', { x: 0.6, y: 6.47, w: 12.1, h: 0.45, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('RESPOSTAS (não projetar): não caiu; não se perderam; estão no ordens_com_erro.json. A linha 44 é onde o programa percebeu; a vírgula falta na 43. Podem apagar a cópia com erro antes do commit. O git pull da Pessoa 1 foi recusado, falando do ordens.json? O programa gravou o arquivo de novo no computador dela: git restore ordens.json, e depois git pull. O restore JOGA FORA o que mudou naquele arquivo: diga isso em voz alta.');

  s = novo('ATIVIDADE', ON);
  s.addText('Confiram antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['', 'A gente conferiu'],
    ['V1', 'ordens.json com as dez ordens, um dado por linha e acentos'],
    ['V2', 'O Program.cs não cria mais as ordens uma a uma'],
    ['V3', 'T1: a mesma tela; mudou só a última linha'],
    ['V4', 'T2: a 108 continua concluída depois de abrir de novo'],
    ['V5', 'T3: a 105 é recusada, e o programa não cai'],
    ['V6', 'T4: o aviso diz a linha, e a cópia fica guardada'],
    ['V7', 'Só a ArquivoDeOrdens lê e grava'],
    ['V8', 'Quatro commits de hoje, e as duas pessoas digitaram']], 0.6, 1.35, 12.1, [1.1, 11.0], { tam: 21, rowH: 0.57, negritoCol0: true });
  txt(s, 'Quem não digitou explica por que existe a ficha.', { x: 0.6, y: 6.55, w: 12.1, h: 0.42, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Comece aos 45 min, pela dupla mais adiantada; cerca de 4 min por dupla. Pergunte a quem não digitou aquela parte. Lista formativa, sem nota: "sim" ou "ainda não" (critério dicotômico, MSEP p. 129-133). É a primeira verificação do BE-SA2-CR02. Casos de dúvida nos Critérios, seção 5.');

  s = novo('ATIVIDADE', ON);
  s.addText('Terminou ou travou?', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.95, 1.4, 1.75, 1.55, [['Terminou: a 107', 'concluam. Que respostas mudam na próxima abertura?', 'FaStar', C.accent2], ['Depois: AT06', 'a tabela que veio de outro programa, sozinho', 'FaTrophy', C.accent3], ['Travou: AT07', 'o mesmo desafio, com o código para completar', 'FaLifeRing', C.accent1]], 20);
  rotulo(s, 'AT06: você só recebeu o arquivo', 6.8, 1.35, 5.9);
  consoleTela(s, TELA('AT06_TabelaDoCampeonato_solucao'), 6.8, 1.85, 5.9, 2.65, 16);
  codigo(s, ['.ThenByDescending(...)', '// empatou? O saldo decide'], 6.8, 4.7, 5.9, 1.15, 17, 'middle');
  txt(s, 'Que classe combina com esse JSON?', { x: 6.8, y: 5.95, w: 5.9, h: 0.6, fontSize: 23, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('RESPOSTAS (não projetar): concluir a 107 muda as respostas 1, 2 e 3; a 4 e a 5 continuam. AT06, 15 min, individual: a classe TimeNaTabela, com Nome, Pontos, Vitorias e Saldo; para gravar o lideres.json, nenhuma classe: um tipo anônimo. A AT07 é indicada pelo docente e substitui o enunciado da AT05; os testes e a conferência são os mesmos.');

  // ===== E6 (48 a 52)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('ATIVIDADE', FE);
  s.addText('Passa ou não passa?', { placeholder: 'title' });
  tabela(s, [['', 'O JSON'],
    ['1', '{ "Time": "Azul", "Gols": 3 }'],
    ['2', '{ "Time": Azul, "Gols": 3 }'],
    ['3', '[ 7, 8, 10 ]'],
    ['4', "{ 'Time': 'Azul' }"],
    ['5', '{ "Nota": 8,5 }'],
    ['6', '{ "Zerado": False }']], 0.6, 1.35, 12.1, [0.9, 11.2], { tam: 24, rowH: 0.62, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Polegar para cima ou para baixo. Depois: que regra?', 5.85, 0.95, 30);
  s.addNotes('E6 · 22 min · slides 48 a 52. 5 min. Um por vez: conte 5 segundos e diga "já!". RESPOSTAS (não projetar): 1 passa; 2 não: texto vai entre aspas; 3 passa: uma lista de números também é JSON; 4 não: as aspas são duplas; 5 não: número quebrado usa ponto; 6 não: é false, com minúscula. Os seis foram testados. Conte os polegares errados: é o termômetro da turma, sem registro por aluno.');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.4, 0.92, 1.07, [['{ } e [ ]', 'Um objeto e uma lista. O último não leva vírgula', C.accent1], ['Gravar', 'Serialize e WriteAllText', C.accent2], ['Carregar', 'ReadAllText e Deserialize', C.accent3], ['Volta do arquivo…', '… o que o construtor recebe', C.accent4], ['Arquivo com erro', 'Avise, diga a linha e guarde uma cópia', C.accent1]], { tam: 23, tamT: 24, wT: 3.4 });
  s.addNotes('4 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com: "fechei o programa. Onde estão as ordens?". No ordens.json.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula e da dupla', { placeholder: 'title' });
  tabela(s, [['A aula: verde, amarelo ou vermelho', 'A dupla: sempre, às vezes ou ainda não'],
    ['1. Sei ler um JSON e achar o que está fora da regra', '4. Digitei a minha parte e expliquei o que fazia'],
    ['2. Sei gravar uma lista de objetos num arquivo e carregar de volta', '5. Li e perguntei, sem tomar o teclado'],
    ['3. Sei explicar por que um dado não voltou, e tratar um arquivo com erro', '6. Quando a gente discordou, os dois falaram antes de decidir']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 22, rowH: 0.98 });
  destaqueFinal(s, 'E uma coisa que a outra pessoa fez hoje e que ajudou.', 5.75, 1.0, 29);
  s.addNotes('6 min, individual, em silêncio. As frases da dupla são as mesmas das últimas aulas. Recolha as folhas viradas para baixo. Autoavaliação (MSEP p. 129), sem nota. Depois da aula, junte as cinco folhas da mesma pessoa (Aulas 7 a 11): a inteligência emocional recebe nível na Aula 12.');

  s = novo('ESCURO', FE);
  secao(s, 'Vem aí: a entrega', 'Aula 12: chega um equipamento surpresa, e cada dupla apresenta a oficina. Tragam o repositório com os quatro commits de hoje.', 'FaGift', '4 min. É a entrega da SA2. O equipamento surpresa tem que entrar sem mexer no que já funciona. O diagrama recebe as duas classes de hoje. Quem ficou com algum "ainda não" tem um tempo para recuperar. NÃO CONTE qual é o equipamento. Diga a cada dupla o que falta, por escrito. Não prometa datas (PEN-01).');

  s = novo('CONTEUDO', FE);
  s.addText('Antes de sair', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.1, [['Projeto', 'git status diz nothing to commit?', 'FaCheckDouble', C.accent3], ['GitHub', 'saia da conta no navegador e no Windows', 'FaSignOutAlt', C.accent4], ['Papel', 'a folha do semáforo entregue', 'FaFileAlt', C.accent1]], 20);
  destaqueFinal(s, 'As duas pessoas saem, cada uma da sua conta.', 4.1, 1.2, 33);
  destaqueFinal(s, 'O ordens.json foi junto no último commit?', 5.6, 1.0, 28);
  s.addNotes('3 min. Guia do Git, seção 27: sair no site e tirar a conta guardada no Windows. Confira computador por computador. Depois da aula: registro da dupla e da BE-NP1b (Critérios, seção 9).');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
