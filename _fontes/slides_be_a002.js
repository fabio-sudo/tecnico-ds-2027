// Gera a apresentação da Aula 2 de BE (BE-A002): 07_Programacao_Backend/Aula_002/Apresentacao.pptx
// Uso: node slides_be_a002.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). As telas do console e do Git são das execuções reais (codigo_be_a002.py, 25/12/2026).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_002');
const EXECUCOES = path.join(__dirname, 'build', 'be_a002', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a002_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 2: métodos e construtor', assunto: 'Programação Back-End — BE-A002',
  rodape: 'BE · Aula 2 — Métodos e construtor: o objeto que sabe fazer · Empresa, pessoas e dados são fictícios',
  tipos: ['Jogador', 'Jogadora', 'Personagem', 'Maquina', 'Mochila'],
});
const { pres, C, novo, txt, chip, cartao, circuloIcone, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, parte, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI, FOLHA, CF, GABC, TELA, trecho } = b;
const GIT = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8')).roteiro;
const semMargem = (l) => { const n = Math.min(...l.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return l.map((x) => x.slice(n)); };
// Um método (ou o construtor) de um programa: da assinatura até a chave que fecha, sem o recuo da classe.
const metodo = (prog, assinatura) => { const a = prog.findIndex((l) => l.includes(assinatura)); const f = prog.findIndex((l, i) => i > a && l === '    }'); if (a < 0 || f < 0) throw new Error('Método não encontrado: ' + assinatura); return semMargem(prog.slice(a, f + 1)); };

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;
  const T3 = GABC('AT03_FichaQueSabeFazer_solucao'), T4 = GABC('AT04_BatalhaDoCastelo_solucao');

  // ===== E1 (1 a 5)
  const AB = 'Quem muda o status?';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 2', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O objeto que sabe fazer', { placeholder: 'title' });
  s.addText('A ficha já guarda os dados. Hoje ela ganha ações e nasce completa.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Da planilha ao objeto: o cadastro da oficina', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  circuloIcone(s, 'FaCogs', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 12 min · slides 1 a 5. Boas-vindas. Na aula passada, a turma terminou com uma pergunta: quem muda o status da máquina quando ela vai para a manutenção? Hoje vem a resposta.');

  s = novo('CONTEUDO', AB);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'O método longe da ficha: o que ficou da Aula 1?', 'Papel e Visual Studio'],
    ['2', 'A ficha que responde', 'Fichas e chamadas, em grupo'],
    ['3', 'A ficha que sabe fazer', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'A batalha do castelo', 'Visual Studio'],
    ['5', 'A máquina que sabe fazer', 'Visual Studio e Terminal'],
    ['', 'Conversa, semáforo e próxima aula', '']], 0.6, 1.45, 12.1, [0.8, 7.2, 4.1], { tam: 20, rowH: 0.6, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, junto com a capa. Leitura rápida. O desafio do dia é o 5. Aproveite e retome, em um minuto, a frase do semáforo da Aula 1 que teve mais vermelhos.');

  s = novo('CONTEUDO', AB);
  s.addText('O cadastro ficou certo', { placeholder: 'title' });
  consoleTela(s, TELA('SA1_CadastroDaOficina'), 0.6, 1.45, 8.0, 2.6, 19);
  tresCartoes(s, 8.9, 3.8, 1.45, 1.35, 1.2, [['Limites certos', 'os das placas', 'FaThermometerHalf', C.accent3], ['Dados juntos', 'uma ficha por máquina', 'FaIdCard', C.accent1]], 19);
  txt(s, 'Mas olhe esta linha do programa:', { x: 0.6, y: 4.3, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['prensa05.Status = "Em manutenção";'], 0.6, 4.85, 12.1, 0.75, 21, 'middle');
  destaqueFinal(s, 'Quem pode escrever uma linha assim? E escrever o quê?', 5.85, 0.95, 27);
  s.addNotes('2 min. É a tela da Aula 1. Resposta da pergunta: qualquer pessoa, em qualquer lugar do programa, e escrevendo qualquer texto. Não explique ainda: o próximo slide mostra o que acontece.');

  s = novo('CONTEUDO', AB);
  s.addText('Um dia, alguém escreveu sem o ç e o til', { placeholder: 'title' });
  codigo(s, ['prensa05.Status = "Em manutencao";'], 0.6, 1.45, 12.1, 0.8, 22, 'middle');
  consoleTela(s, TELA('Historia_status_sem_acento'), 0.6, 2.5, 8.0, 2.6, 19);
  tresCartoes(s, 8.9, 3.8, 2.5, 1.35, 1.2, [['A prensa está parada', 'mas a contagem deu 0', 'FaExclamationTriangle', C.accent4], ['Ninguém avisou', 'o programa executou', 'FaEyeSlash', C.accent5]], 19);
  destaqueFinal(s, 'Quem deveria mudar o status da máquina?', 5.5, 1.2, 32);
  s.addNotes('2 min. Tela real: o if compara com "Em manutenção", letra por letra, e a contagem dá 0. Anote as respostas da turma no quadro. Volte a elas na E7. A resposta de hoje: a própria máquina.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta de hoje', { placeholder: 'title' });
  terminal(s, ['BE', '├── Aula01', '├── Aula02                     os treinos de hoje', '│   ├── AT01_MetodoLongeDaFicha', '│   ├── AT03_FichaQueSabeFazer', '│   ├── AT04_BatalhaDoCastelo', '│   └── ...', '└── SA1_CadastroDaOficina      a oficina (AT05)'], 0.6, 1.5, 7.6, 3.4, 17);
  passos(s, ['Dentro da BE, crie a Aula02', 'Copie os arquivos da aula', 'Não mexa na pasta da oficina'], 8.5, 1.5, 4.2, 1.05, 1.17, 18);
  destaqueFinal(s, 'A oficina é a mesma da Aula 1. Hoje ela melhora.', 5.4, 1.1, 27);
  s.addNotes('6 min. O .zip traz só a pasta Codigo_Fonte. O projeto SA1_CadastroDaOficina não é copiado de novo: é o do aluno, com o histórico do Git. Quem não tem o projeto recebe o ponto de partida (Material_do_Docente/PontoDePartida_Aula1).');

  // ===== E2 (6 a 10)
  const DI = 'O que ficou da Aula 1';
  pres.addSection({ title: DI });
  aberturaAtividade(DI, { n: 1, titulo: 'O método longe da ficha', formato: 'AT01 · individual, no papel e depois na tela · 15 min', icone: 'FaPencilAlt', avaliacao: true,
    ensinado: ['Classe e objeto, da Aula 1', 'Método com retorno, de Lógica', 'Ler um programa que usa os dois', 'Sem nota: é para saber por onde começar'], ferramenta: ['Papel e lápis, por 9 minutos', 'Depois, o Visual Studio, para conferir'],
    esperado: ['Responder antes de executar', 'Corrigir com outra cor', 'Perceber que o método não sabe de quem é o gol'], conduzir: 'silêncio nos 9 minutos. Não corrija nas mesas: a tela corrige.',
    notas: 'E2 · 23 min · slides 6 a 10: AT01 15 min e ajuste da Aula 1 8 min. Avaliação diagnóstica (MSEP p. 125 e 152). Diga que não vale nota.' });

  s = novo('ATIVIDADE', DI);
  s.addText('Leia sem executar', { placeholder: 'title' });
  const A1 = CF('AT01_MetodoLongeDaFicha'), meio = A1.findIndex((l) => l.startsWith('int SomarGol'));
  const topo1 = A1.slice(0, meio); while (topo1[topo1.length - 1].trim() === '') topo1.pop();
  codigo(s, topo1, 0.6, 1.4, 8.05, 5.4, 13.5, 'middle');
  codigo(s, A1.slice(meio), 8.8, 1.4, 3.9, 5.4, 13.5, 'middle');
  s.addNotes('Deixe este slide na tela durante os 9 minutos. À esquerda, o programa; à direita, o resto do mesmo arquivo: o método e a classe.');

  s = novo('ATIVIDADE', DI);
  s.addText('Responda no caderno', { placeholder: 'title' });
  tabela(s, [['', 'A pergunta'], ['1', 'Qual é a classe? Quais são os objetos?'], ['2', 'O método SomarGol recebe o quê? Devolve o quê?'], ['3', 'Quantos gols a Ana tem no fim? E a Bia?'], ['4', 'Alguém escreveu bia.Gols = SomarGol(ana.Gols); Com quantos gols a Bia fica?'], ['5', 'O programa avisa que há um engano?'], ['6', 'O método sabe de quem é o gol?']], 0.6, 1.45, 12.1, [0.9, 11.2], { tam: 22, rowH: 0.74, negritoCol0: true });
  s.addNotes('RESPOSTAS (não projetar). 1: classe Jogador; objetos ana e bia. 2: recebe um número de gols e devolve esse número mais 1. 3: Ana 9, Bia 4. 4: 10, porque pega os 9 da Ana e soma 1 (quem responde 8 usou os gols do começo). 5: não avisa. 6: não sabe; ele só recebe um número.');

  s = novo('ATIVIDADE', DI);
  s.addText('Agora confira na tela', { placeholder: 'title' });
  passos(s, ['Abra o projeto AT01_MetodoLongeDaFicha e execute', 'Corrija a sua folha com outra cor. Não apague', 'Troque a terceira chamada pela linha da pergunta 4', 'Execute de novo. Alguém avisou do engano?'], 0.6, 1.5, 12.1, 0.9, 1.05, 22);
  destaqueFinal(s, 'E se o método morasse dentro da ficha?', 5.85, 0.95, 30);
  s.addNotes('6 min. Telas reais: ' + TELA('AT01_MetodoLongeDaFicha').join(' · ') + '. Com o engano: ' + TELA('AT01_engano_na_terceira').join(' · ') + '. Conte as mãos em cada pergunta e use a tabela da seção 2 dos Critérios. A pergunta do rodapé é a ponte para a dinâmica: não responda ainda.');

  s = novo('ATIVIDADE', DI);
  s.addText('O seu ajuste da Aula 1', { placeholder: 'title' });
  tresAoLado(s, 1.5, 1.9, [['Um ajuste', 'o que o docente anotou no seu cadastro', 'FaPencilAlt', C.accent2], ['Execute', 'a tela é a da Aula 1', 'FaPlay', C.accent3], ['Grave', 'git add . e git commit', 'FaCheck', C.accent1]], 19);
  consoleTela(s, TELA('SA1_CadastroDaOficina'), 0.6, 3.65, 7.6, 2.15, 15.5);
  tresCartoes(s, 8.5, 4.2, 3.7, 2.1, 2.1, [['Sem o projeto?', 'Peça o ponto de partida ao docente', 'FaLifeRing', C.accent5]], 19);
  destaqueFinal(s, 'Oito minutos. O cadastro precisa executar: ele volta no desafio.', 6.0, 0.8, 23);
  s.addNotes('8 min, cronometrados. Quem não terminou as Partes D e E da Aula 1 termina agora. Quem já está com a tela certa revisa os nomes ou ajuda quem está ao lado. Aos 8 minutos, para: quem não chegou lá usa o ponto de partida no desafio.');

  // ===== E3 (11 a 15)
  const DN = 'A ficha que responde';
  pres.addSection({ title: DN });
  aberturaAtividade(DN, { n: 2, titulo: 'A ficha que responde', formato: 'AT02 · dinâmica, em grupos de quatro · 15 min', icone: 'FaIdCard',
    ensinado: ['Quem trabalha quando alguém chama', 'A diferença entre fazer e responder', 'O que entra pelos parênteses'], ferramenta: ['Quatro fichas por grupo', 'Dez chamadas numeradas', 'Sem computador'],
    esperado: ['Só se mexer quando ouvir o próprio nome', 'Achar as três chamadas que não funcionam', 'Dizer o que falta nelas'], conduzir: 'demonstre só a chamada 1. Não diga quais não funcionam: diga só que são três.',
    notas: 'E3 · 25 min · slides 11 a 15: dinâmica 15 min e nomes 10 min. Dinâmica de grupo (MSEP p. 121). As chamadas vão empilhadas na ordem, com a 1 em cima.' });

  s = novo('ATIVIDADE', DN);
  s.addText('Você é um objeto', { placeholder: 'title' });
  destaqueFinal(s, 'Você só se mexe quando chamarem o seu nome.', 1.4, 1.0, 30);
  tabela(s, [['A chamada', 'O que você faz', 'Como'], ['MarcarGol()', 'Some 1 nos gols da sua ficha', 'Em silêncio'], ['TrocarCamisa(9)', 'Escreva o número dos parênteses na camisa da sua ficha', 'Em silêncio'], ['Apresentar()', 'Fale a camisa, o nome e os gols. Não mude nada', 'Em voz alta']], 0.6, 2.7, 12.1, [3.4, 6.5, 2.2], { tam: 21, rowH: 0.78, monoCol: 0 });
  cartao(s, 0.6, 6.0, 12.1, 0.8); circuloIcone(s, 'FaIdCard', 0.8, 6.1, 0.6, C.accent2);
  txt(s, 'Cada um pega uma ficha: ana, bia, caio ou duda.', { x: 1.65, y: 6.0, w: 10.8, h: 0.8, fontSize: 21, valign: 'middle' });
  s.addNotes('2 min para combinar. Cada um lê em voz alta o que a ficha sabe fazer. Em trio, alguém segura duas. Demonstre com a chamada 1, bia.MarcarGol(): só a Bia se mexe, calada, e escreve 4 no quadrinho dos gols.');

  s = novo('ATIVIDADE', DN);
  s.addText('As dez chamadas', { placeholder: 'title' });
  passos(s, ['Virem uma chamada por vez, na ordem', 'Um lê em voz alta. O dono da ficha faz', 'Todos anotam na tabela do caderno'], 0.6, 1.5, 12.1, 0.8, 0.95, 22);
  tabela(s, [['Nº', 'Quem trabalha?', 'Faz ou responde?', 'O que mudou, o que foi dito ou o que falta'], ['1', 'bia', 'faz', 'os gols foram para 4'], ['2', '?', '?', '?']], 0.6, 4.45, 12.1, [0.9, 2.6, 2.8, 5.8], { tam: 20, rowH: 0.42, negritoCol0: true });
  destaqueFinal(s, 'Três chamadas não funcionam. Escrevam o que falta nelas.', 5.95, 0.85, 26);
  s.addNotes('9 min nas chamadas e 4 min de conversa no grupo. RESPOSTAS (não projetar). Não funcionam: a 6, MarcarGol(); falta dizer de quem; a 8, Jogador.MarcarGol(); Jogador é o modelo, e o modelo não joga; a 10, duda.TrocarCamisa(); falta o número. No fim: ana camisa 10 e 8 gols; bia 4 e 4; caio 9 e 5; duda 11 e 10. As duas frases: quem trabalha é quem está antes do ponto; o número novo a ficha não tem como adivinhar.');

  s = novo('CONTEUDO', DN);
  s.addText('A ficha ganha uma segunda parte', { placeholder: 'title' });
  await imagem(s, AI('ficha_que_sabe_fazer.png'), 0.6, 1.4, 7.6, 4.25, 'À esquerda, a ficha da Aula 1, só com os dados. À direita, a ficha de hoje, com os dados e o que ela sabe fazer', { moldura: false });
  tresCartoes(s, 8.5, 4.2, 1.55, 2.0, 1.8, [['Atributos', 'O que ela é: nomes de coisas', 'FaIdCard', C.accent1], ['Métodos', 'O que ela sabe fazer: verbos', 'FaCogs', C.accent2]], 20);
  destaqueFinal(s, 'Um objeto tem dados e ações. Juntos.', 5.85, 0.95, 28);
  s.addNotes('4 min. Segure uma ficha da dinâmica: "em cima, o que ela é; embaixo, o que ela sabe fazer". Pergunte: "no jogo de vocês, o personagem é só nome e vida?". Ele também ataca, pula, recebe dano.');

  s = novo('CONTEUDO', DN);
  s.addText('Faz ou responde?', { placeholder: 'title' });
  await imagem(s, AI('faz_ou_responde.png'), 0.6, 1.4, 12.1, 3.75, 'Faz: ana.MarcarGol muda os gols de 7 para 8 e não devolve nada. Responde: ana.Apresentar devolve um texto e não muda a ficha', { moldura: false });
  destaqueFinal(s, 'Na dinâmica: quem ficou em silêncio? Quem falou?', 5.4, 1.2, 28);
  s.addNotes('6 min. Quem ficou em silêncio fez: mudou a ficha e não devolveu nada (void, como em Lógica). Quem falou respondeu: não mudou nada e entregou um valor (return). Volte a duas chamadas da dinâmica e peça à turma que classifique.');

  // ===== E4 (16 a 24)
  const FI = 'O método dentro da classe';
  pres.addSection({ title: FI });
  s = novo('CONTEUDO', FI);
  s.addText('As partes do método', { placeholder: 'title' });
  await imagem(s, AI('partes_do_metodo.png'), 0.6, 1.35, 12.1, 4.4, 'A classe Jogador com o atributo Gols e o método MarcarGol, que soma 1 nos gols desta ficha', { moldura: false });
  destaqueFinal(s, 'O método é o de Lógica. O que mudou foi o lugar: agora ele mora na ficha.', 5.9, 0.9, 24);
  s.addNotes('E4 · 40 min · slides 16 a 24: exposição 10 min e AT03 30 min. 6 min aqui. Leia de cima para baixo. Destaque que Gols aparece sem o ponto: dentro da ficha, não é preciso dizer de quem é.');

  s = novo('CONTEUDO', FI);
  s.addText('Quem está antes do ponto trabalha', { placeholder: 'title' });
  await imagem(s, AI('quem_esta_antes_do_ponto.png'), 0.6, 1.35, 12.1, 4.3, 'bia.MarcarGol muda a ficha da Bia de 3 para 4 gols. A ficha da Ana não muda', { moldura: false });
  destaqueFinal(s, 'Leia em voz alta: “ficha bia, marque um gol”.', 5.85, 0.95, 28);
  s.addNotes('4 min. É a frase do dia: repita até a E7. O método foi escrito uma vez; cada ficha usa com os próprios dados. Pergunte: "e se eu escrever ana.MarcarGol(), o que muda no desenho?".');

  aberturaAtividade(FI, { n: 3, titulo: 'A ficha que sabe fazer', formato: 'AT03 · individual, junto com o docente · 30 min', icone: 'FaLaptopCode',
    ensinado: ['Escrever um método que faz', 'Escrever um método que responde', 'Escrever um método que recebe'], ferramenta: ['Visual Studio', 'O projeto AT03_FichaQueSabeFazer'],
    esperado: ['Executar a cada passo', 'Prever a tela antes de executar', 'Mudar o formato em um lugar só'], conduzir: 'escreva junto, no projetor. Só avance quando a maioria tiver a tela do passo.',
    notas: 'AT03 · 30 min · slides 18 a 24. Tempo dos passos: 7, 5, 8, 6 e 4. Solução: AT03_FichaQueSabeFazer_solucao.' });

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 1 — O primeiro método', { placeholder: 'title' });
  codigo(s, ['class Jogador', '{', '    public string Nome = "";', '    public int Camisa;', '    public int Gols;', ''].concat(metodo(T3, 'void MarcarGol').map((l) => '    ' + l), ['}']), 0.6, 1.5, 7.3, 4.0, 18, 'middle');
  tresCartoes(s, 8.2, 4.5, 1.5, 1.36, 1.2, [['O lugar', 'antes da última chave', 'FaMapMarkerAlt', C.accent4], ['A chamada', 'ana.MarcarGol();', 'FaBullhorn', C.accent2], ['A tela', 'é a mesma', 'FaEquals', C.accent3]], 19);
  destaqueFinal(s, 'A tela não mudou. O que mudou?', 5.75, 1.0, 28);
  s.addNotes('7 min. Resposta: quem faz a conta. Antes era o programa; agora é a ficha. A chamada entra no lugar da linha ana.Gols = ana.Gols + 1. Digite "ana." devagar: a lista mostra MarcarGol com um desenho diferente do dos atributos. Se aparecer CS0106 ou CS8803, o método ficou depois da última chave.');

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 2 — Mais gols', { placeholder: 'title' });
  parte(s, 0.6, 'Escreva', 'Duas chamadas', ['Mais um gol da Ana', 'Um gol da Bia'], C.accent1, 5.95, 26, 3.7);
  parte(s, 6.75, 'Antes de executar', 'Que números?', ['Quantos gols a Ana terá?', 'E a Bia?', 'Escreva no caderno'], C.accent2, 5.95, 26, 3.7);
  destaqueFinal(s, 'Quantas vezes você escreveu o método? Quantas vezes chamou?', 5.5, 1.2, 26);
  s.addNotes('5 min. RESPOSTAS (não projetar): Ana 9, Bia 4. Tela real: ' + TELA('AT03_passo2').join(' · ') + '. O método foi escrito uma vez e chamado três. Peça os números antes de executar, conte quantos acertaram e anote.');

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 3 — A ficha se apresenta', { placeholder: 'title' });
  codigo(s, ['public string Apresentar()', '{', '    return $"{Camisa} - {Nome}: {Gols} gols";', '}'], 0.6, 1.5, 12.1, 1.95, 20, 'middle');
  txt(s, 'No programa, no lugar das duas linhas que mostram:', { x: 0.6, y: 3.65, w: 12.1, h: 0.45, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['Console.WriteLine(ana.Apresentar());', 'Console.WriteLine(bia.Apresentar());'], 0.6, 4.2, 12.1, 1.15, 20, 'middle');
  destaqueFinal(s, 'Por que este método tem string no lugar de void?', 5.65, 1.1, 28);
  s.addNotes('8 min. Porque ele responde, e a resposta é um texto. Quem escrever só ana.Apresentar(); não vê nada na tela e não recebe erro: "a ficha respondeu; quem mostrou?". A ficha responde, e o programa mostra.');

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 4 — Um método que recebe', { placeholder: 'title' });
  codigo(s, metodo(T3, 'void TrocarCamisa'), 0.6, 1.5, 6.9, 2.0, 20, 'middle');
  tresCartoes(s, 7.8, 4.9, 1.5, 2.0, 2.0, [['A Bia vai jogar com a 7', 'A chamada é você quem escreve', 'FaTshirt', C.accent2]], 21);
  tabela(s, [['A ficha já sabe', 'A ficha não tem como adivinhar'], ['Os gols dela: MarcarGol()', 'O número novo: TrocarCamisa(...)']], 0.6, 3.85, 12.1, [6.05, 6.05], { tam: 22, rowH: 0.65 });
  destaqueFinal(s, 'O que a ficha já sabe não entra pelos parênteses.', 5.65, 1.1, 28);
  s.addNotes('6 min. RESPOSTA (não projetar): bia.TrocarCamisa(7); antes das linhas que mostram. Tela real: ' + TELA('AT03_passo4').join(' · ') + '. Compare com a chamada 10 da dinâmica: sem o número, a Duda não tinha como trocar.');

  s = novo('ATIVIDADE', FI);
  s.addText('Passo 5 — Um lugar só para mudar', { placeholder: 'title' });
  txt(s, 'O técnico quer outro formato. Mude só a linha do return:', { x: 0.6, y: 1.4, w: 12.1, h: 0.5, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, metodo(T3, 'string Apresentar').filter((l) => l.includes('return')).map((l) => l.trim()), 0.6, 2.05, 12.1, 0.85, 21, 'middle');
  consoleTela(s, TELA('AT03_FichaQueSabeFazer_solucao'), 0.6, 3.2, 6.6, 1.3, 21);
  tresCartoes(s, 7.5, 5.2, 3.2, 1.3, 1.3, [['Código limpo', 'sem repetição', 'FaBroom', C.accent3]], 21);
  destaqueFinal(s, 'Em quantos lugares você mexeu? Quantas linhas da tela mudaram?', 5.0, 1.3, 27);
  s.addNotes('4 min. Um lugar; duas linhas. É a regra "sem repetição", de Lógica (BE-CT03). Na primeira aula, mudar o formato exigia mexer em todas as linhas que mostravam um jogador.');

  s = novo('CONTEUDO', FI);
  s.addText('Leia o erro antes de chamar', { placeholder: 'title' });
  tabela(s, [['O que você escreveu', 'O que o Visual Studio diz', 'O que falta'], ['MarcarGol();', 'O nome "MarcarGol" não existe no contexto atual', 'dizer de quem é: ana.'], ['ana.MarcarGol;', 'Somente as expressões de atribuição, chamada...', 'os parênteses'], ['void MarcarGol()', 'é inacessível devido ao seu nível de proteção', 'a palavra public'], ['método depois da chave', 'O modificador "public" não é válido para este item', 'levar para dentro da classe']], 0.6, 1.45, 12.1, [3.7, 5.2, 3.2], { tam: 18, rowH: 0.78 });
  destaqueFinal(s, 'E se não aparecer nada na tela? A ficha respondeu, mas ninguém mostrou.', 5.7, 1.05, 24);
  s.addNotes('Slide de consulta durante a AT03. Todas as mensagens são reais (testadas): CS0103, CS0201, CS0122 e CS0106. A lista completa está no Material Teórico, seção 15, e no Gabarito, seção 8.');

  s = novo('ESCURO', FI);
  secao(s, 'Intervalo', '15 minutos. Na volta: o Kai entrou na batalha sem vida.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Veja quem não terminou o passo 4 e deixe o AT04_BatalhaDoCastelo aberto no projetor.');

  // ===== E5 (26 a 34)
  const CO = 'A ficha nasce completa';
  pres.addSection({ title: CO });
  s = novo('CONTEUDO', CO);
  s.addText('Nenhuma ficha nasce em branco', { placeholder: 'title' });
  await imagem(s, AI('construtor_preenche.png'), 0.6, 1.35, 12.1, 4.3, 'Os valores do new entram, na ordem, em nome, camisa e gols, e vão para os campos da ficha', { moldura: false });
  destaqueFinal(s, 'Quem cria a ficha entrega os dados na hora.', 5.85, 0.95, 28);
  s.addNotes('E5 · 40 min · slides 26 a 34: construtor 7 min, AT04 28 min, demonstração 5 min. 3 min aqui. Volte à pergunta da Aula 1: "o 0 é de verdade ou alguém esqueceu?". Agora não dá para esquecer. Siga as setas com o dedo: cada valor entra na ordem e vai para o seu campo.');

  s = novo('CONTEUDO', CO);
  s.addText('Escrever o construtor', { placeholder: 'title' });
  await imagem(s, AI('partes_do_construtor.png'), 0.6, 1.35, 12.1, 4.3, 'O construtor tem o mesmo nome da classe, sem void. Nome com maiúscula é o campo; nome com minúscula é o que chegou', { moldura: false });
  destaqueFinal(s, 'Leia: “o campo Nome recebe o nome que chegou”.', 5.85, 0.95, 28);
  s.addNotes('4 min. Três coisas: mesmo nome da classe, sem void, e o campo sempre à esquerda. Maiúscula é o campo; minúscula é o que chegou. Ele roda uma vez, no new.');

  aberturaAtividade(CO, { n: 4, titulo: 'A batalha do castelo', formato: 'AT04 · individual, junto com o docente · 28 min', icone: 'FaGamepad',
    ensinado: ['Escrever o construtor', 'Ler o erro do dado que falta', 'Guardar uma regra dentro da ficha'], ferramenta: ['Visual Studio', 'O projeto AT04_BatalhaDoCastelo'],
    esperado: ['Achar o que falta no Kai', 'Provocar o erro de propósito', 'Escrever um método com if sem ajuda'], conduzir: 'avise antes: quando o construtor fica pronto, o programa enche de erros. É o que a gente quer.',
    notas: 'AT04 · 28 min: Parte A 5, Parte B 12, Parte C 11. Solução: AT04_BatalhaDoCastelo_solucao. A Parte C é o ensaio da oficina: anote quem escreveu CalcularSituacao sem ajuda.' });

  s = novo('ATIVIDADE', CO);
  s.addText('Parte A — O que faltou?', { placeholder: 'title' });
  txt(s, 'Na tela do jogo', { x: 0.6, y: 1.4, w: 5.8, h: 0.45, fontSize: 20, bold: true, color: C.accent3, valign: 'middle' });
  tabela(s, [['Personagem', 'Nível', 'Vida'], ['Lia', '5', '80'], ['Theo', '12', '60'], ['Kai', '9', '100']], 0.6, 1.95, 5.8, [2.8, 1.5, 1.5], { tam: 22, rowH: 0.62, negritoCol0: true });
  txt(s, 'No programa', { x: 6.9, y: 1.4, w: 5.8, h: 0.45, fontSize: 20, bold: true, color: C.accent4, valign: 'middle' });
  consoleTela(s, TELA('AT04_BatalhaDoCastelo'), 6.9, 1.95, 5.8, 2.48, 21);
  destaqueFinal(s, 'Que linha falta? Com três dá para achar. E com trezentos?', 5.1, 1.3, 28);
  s.addNotes('5 min. RESPOSTA (não projetar): falta kai.Vida = 100;. O Visual Studio não avisou: para ele, 0 é um número como outro qualquer. Com trezentos personagens, ninguém acha olhando.');

  s = novo('ATIVIDADE', CO);
  s.addText('Parte B — A ficha nasce completa', { placeholder: 'title' });
  codigo(s, metodo(T4, 'public Personagem('), 0.6, 1.45, 7.9, 2.45, 16, 'middle');
  tresCartoes(s, 8.8, 3.9, 1.45, 2.45, 2.45, [['Encheu de erros?', 'É esperado: a ficha não aceita mais nascer em branco', 'FaExclamationTriangle', C.accent4]], 18);
  codigo(s, ['Personagem lia = new Personagem("Lia", 5, 80);'], 0.6, 4.1, 12.1, 0.75, 20, 'middle');
  passos(s, ['Apague as linhas antigas dos três e escreva a lia', 'Faça o theo. Depois faça o kai sem a vida, de propósito'], 0.6, 5.05, 12.1, 0.8, 0.93, 21);
  s.addNotes('12 min, com o slide seguinte. Escreva o construtor junto. Onze linhas viram três. Quem apagar uma por vez e executar no fim erra menos. O kai sem a vida é de propósito: cada um precisa ver o erro na própria tela.');

  s = novo('ATIVIDADE', CO);
  s.addText('Faltou um dado? Ele avisa antes', { placeholder: 'title' });
  await imagem(s, AI('vs_faltou_um_dado.png'), 0.6, 1.4, 12.1, 2.95, 'Visual Studio: a linha 5 cria o Kai com dois valores, e a Lista de Erros mostra o CS7036, que cita o parâmetro vida');
  tresAoLado(s, 4.6, 1.15, [['1. A linha', 'com um dado a menos', 'FaHandPointUp', C.accent1], ['2. A mensagem', 'diz o nome: vida', 'FaSearch', C.accent2], ['3. Complete', 'e execute', 'FaPlay', C.accent3]], 17);
  destaqueFinal(s, 'Na Parte A, ninguém avisou. Agora o programa nem executa.', 5.95, 0.85, 25);
  s.addNotes('Tela real do Visual Studio 2026 (25/12/2026). O código é CS7036. A palavra que importa é vida, entre aspas: é o nome do parâmetro. Aviso honesto: se alguém trocar dois números de lugar, o programa executa. O construtor garante que o dado veio, não que está certo. Tela depois de completar: ' + TELA('AT04_parteB').join(' · ') + '.');

  s = novo('ATIVIDADE', CO);
  s.addText('Parte C — A batalha', { placeholder: 'title' });
  codigo(s, metodo(T4, 'void ReceberDano'), 0.6, 1.45, 6.0, 3.3, 18, 'middle');
  tresCartoes(s, 6.9, 5.8, 1.45, 1.72, 1.55, [['A regra mora na ficha', 'a vida não fica negativa', 'FaShieldAlt', C.accent3], ['Agora é com você', 'CalcularSituacao responde "em combate" ou "fora de combate"', 'FaPencilAlt', C.accent2]], 18);
  consoleTela(s, TELA('AT04_BatalhaDoCastelo_solucao'), 0.6, 4.95, 7.6, 1.85, 17);
  txt(s, 'Lia recebe 30.\nTheo recebe 80.', { x: 8.5, y: 4.95, w: 4.2, h: 1.85, fontSize: 26, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('11 min. RESPOSTA (não projetar): public string CalcularSituacao(), com if (Vida > 0) return "em combate"; else return "fora de combate". O tipo é string porque a resposta é um texto. É o mesmo desenho do método da oficina: passe pelas mesas e anote quem fez sem ajuda. O Theo tinha 60 e recebeu 80: sem a regra, ficaria com −20.');

  s = novo('CONTEUDO', CO);
  s.addText('Demonstração — Quem está trabalhando?', { placeholder: 'title' });
  codigo(s, trecho(b.DOCC('Demonstracao_QuemTrabalha'), 'Jogadora ana', '}'), 0.6, 1.4, 12.1, 3.2, 15.5, 'middle');
  codigo(s, metodo(b.DOCC('Demonstracao_QuemTrabalha'), 'int CalcularMedia'), 0.6, 4.75, 5.9, 1.3, 16, 'middle');
  txt(s, 'De quem são estes pontos e estes jogos?', { x: 6.9, y: 4.75, w: 5.8, h: 1.3, fontSize: 26, bold: true, color: C.accent4, valign: 'middle' });
  destaqueFinal(s, 'O método não diz. O depurador mostra.', 6.22, 0.68, 23);
  s.addNotes('5 min, com o slide seguinte. Só o docente faz: projeto Demonstracao_QuemTrabalha, com F5. O programa mostra a Ana e a Bia e para na linha do return: divisão por zero. Antes de abrir a janela Locais, pergunte: "é a vez de quem?".');

  s = novo('CONTEUDO', CO);
  s.addText('this: a ficha que está trabalhando agora', { placeholder: 'title' });
  await imagem(s, AI('vs_quem_trabalha.png'), 0.6, 1.4, 8.0, 4.3, 'Visual Studio parado na linha 29, dentro do método CalcularMedia. Na janela Locais, this é a ficha da Eva, com 0 jogos', { esquerda: true, topo: true });
  tresCartoes(s, 8.95, 3.75, 1.4, 1.43, 1.28, [['1. Onde parou', 'dentro do método', 'FaHandPointUp', C.accent1], ['2. this', 'esta ficha', 'FaIdCard', C.accent2], ['3. Eva', 'chegou hoje: 0 jogos', 'FaUser', C.accent3]], 17);
  destaqueFinal(s, 'Dentro do método, this é quem estava antes do ponto.', 5.9, 0.9, 26);
  s.addNotes('Tela real do Visual Studio 2026 (25/12/2026). A mensagem está em inglês: tentativa de dividir por zero. Clique na setinha ao lado de this para abrir a ficha. Ninguém precisa escrever this hoje: basta saber ler. A correção está em Gabaritos/Codigo/Demonstracao_QuemTrabalha_pronta. Se sobrar tempo: F11 entra no método; F10 executa a linha inteira.');

  // ===== E6 (35 a 46)
  const OF = 'A máquina que sabe fazer';
  pres.addSection({ title: OF });
  s = novo('CONTEUDO', OF);
  s.addText('A tela que o supervisor quer', { placeholder: 'title' });
  consoleTela(s, TELA('SA1_CadastroDaOficina_aula02'), 0.6, 1.5, 12.1, 2.6, 18.5);
  tresAoLado(s, 4.45, 1.35, [['A leitura', 'o que o sensor mediu', 'FaThermometerHalf', C.accent4], ['A situação', 'a máquina responde', 'FaComment', C.accent3], ['O status', 'a máquina muda', 'FaCogs', C.accent2]], 18);
  destaqueFinal(s, '“Quero que a própria máquina cuide disso.”', 6.0, 0.85, 28);
  s.addNotes('E6 · 70 min · slides 35 a 46: introdução 6 min e AT05 64 min. 1 min aqui. Pergunte: "quais colunas são novas?". Leitura e Situação. E a linha da PRENSA-08: passou do limite e foi para a manutenção.');

  s = novo('CONTEUDO', OF);
  s.addText('Guardar ou calcular?', { placeholder: 'title' });
  await imagem(s, AI('guardar_ou_calcular.png'), 0.6, 1.4, 12.1, 3.95, 'Com o aviso guardado, o peso muda para 27 e o aviso continua tudo certo. Com o aviso calculado, a resposta é pesada demais', { moldura: false });
  destaqueFinal(s, 'O que dá para calcular não se guarda. Pergunte à ficha na hora.', 5.55, 1.15, 27);
  s.addNotes('4 min. Uma mochila aguenta 20 kg. Se o aviso é guardado, alguém precisa lembrar de mudar o aviso toda vez que o peso muda. Projetos: Exemplo_GuardarOuCalcular. Não use a oficina como exemplo: é o que a turma decide na Parte A. (Situação se calcula; status se guarda, porque é a decisão de uma pessoa.)');

  s = novo('CONTEUDO', OF);
  s.addText('É o mesmo caminho do treino', { placeholder: 'title' });
  tabela(s, [['No treino', 'Na oficina'], ['new Jogador("Ana", 10, 7)', 'new Maquina(...), com nome, limite e ano'], ['TrocarCamisa(nova): guarda o que chegou', 'RegistrarLeitura(temperatura)'], ['CalcularAviso(): compara e responde', 'CalcularSituacao()'], ['A vida não fica negativa: a regra mora na ficha', 'O status só muda dentro da máquina']], 0.6, 1.45, 12.1, [6.3, 5.8], { tam: 21, rowH: 0.78 });
  destaqueFinal(s, 'Se travar, abra o Exemplo_TimeQueSabeFazer ao lado.', 5.65, 1.0, 26);
  s.addNotes('1 min. Deixe o Exemplo_TimeQueSabeFazer aberto no projetor durante o desafio. A forma é igual; só muda o assunto.');

  aberturaAtividade(OF, { n: 5, titulo: 'A máquina que sabe fazer', formato: 'AT05 · desafio da SA1, individual · 64 min', icone: 'FaIndustry',
    ensinado: ['Transformar um pedido em método', 'Usar o construtor no próprio projeto', 'Testar no limite', 'Melhorar o código sem mudar a tela'], ferramenta: ['O seu SA1_CadastroDaOficina', 'Visual Studio', 'Terminal, para o Git'],
    esperado: ['Um construtor e quatro métodos', 'Nenhuma linha de fora mudando o Status', 'Dois commits novos'], conduzir: 'uma parte de cada vez. Quem ainda está na Parte B aos 24 minutos vai para a AT07.',
    notas: 'AT05 · 64 min: A 8, B 16, C 17, D 13, E 10. Confira V1 a V6 no computador do aluno (Critérios, seção 3). Solução: SA1_CadastroDaOficina_aula02.' });

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A — Os pedidos do supervisor', { placeholder: 'title' });
  tabela(s, [['O pedido', 'O nome do método', 'Faz ou responde?', 'O que entra?'], ['“O sensor mediu. Guarde a temperatura.”', 'RegistrarLeitura', '?', '?'], ['“Você está dentro do seu limite?”', 'CalcularSituacao', '?', '?'], ['“Você vai para a oficina.”', 'EnviarParaManutencao', '?', '?'], ['“O conserto terminou. Pode trabalhar.”', 'você escolhe', '?', '?']], 0.6, 1.45, 12.1, [4.9, 3.3, 2.1, 1.8], { tam: 19, rowH: 0.76 });
  destaqueFinal(s, 'Por que CalcularSituacao não precisa receber o limite?', 5.5, 1.2, 28);
  s.addNotes('8 min, no papel. RESPOSTAS (não projetar). RegistrarLeitura: faz, recebe a temperatura, void. CalcularSituacao: responde, não recebe nada, string. EnviarParaManutencao: faz, não recebe nada, void. O último: faz, não recebe nada, void; VoltarAOperar é uma sugestão, e vale qualquer verbo claro. Não recebe o limite porque a máquina já sabe o próprio limite.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B — Nenhuma ficha nasce em branco', { placeholder: 'title' });
  passos(s, ['O construtor da Maquina recebe nome, limite e ano', 'Dentro dele: Status = "Operando";', 'Cada prensa nasce em uma linha, com os dados da placa', 'Deixe a linha antiga do status da prensa05', 'A tela é igual à da Aula 1? Grave o commit'], 0.6, 1.45, 8.0, 0.78, 0.9, 19);
  tabela(s, [['Placa', 'Limite', 'Ano'], ['PRENSA-02', '80', '2015'], ['PRENSA-05', '95', '2019'], ['PRENSA-08', '70', '2012']], 8.9, 1.45, 3.8, [1.8, 1.0, 1.0], { tam: 18, rowH: 0.6, negritoCol0: true });
  tresCartoes(s, 8.9, 3.8, 4.1, 1.7, 1.7, [['Refatorar', 'melhorar o código sem mudar a tela', 'FaBroom', C.accent3]], 18);
  destaqueFinal(s, 'Por que o status não entra pelos parênteses?', 6.05, 0.8, 26);
  s.addNotes('16 min. Resposta: toda máquina nova começa trabalhando; o status não é um dado da placa. Se o limite aparecer 2012 °C, a ordem dos números foi trocada: os dois são int, e o programa não avisa. Se o status sumir da tela, faltou a linha dentro do construtor. O commit: "Construtor da classe Maquina: nenhuma ficha nasce em branco".');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C — A leitura e a situação', { placeholder: 'title' });
  linhas(s, 1.45, 1.2, 1.38, [['UltimaLeitura', 'Um atributo novo: número inteiro, em °C', C.accent1], ['RegistrarLeitura', 'Recebe a temperatura e guarda em UltimaLeitura', C.accent2], ['CalcularSituacao', 'Responde "ACIMA DO LIMITE" ou "Dentro do limite"', C.accent3]], { tam: 23, tamT: 23 });
  destaqueFinal(s, 'Qual destes se parece com o TrocarCamisa? E com o da batalha?', 5.75, 1.0, 25);
  s.addNotes('17 min, com o slide seguinte. RegistrarLeitura é igual ao TrocarCamisa: guarda o que chegou. CalcularSituacao é igual ao da AT04: if e else, com um return em cada. Se aparecer CS0161, falta um return em algum caminho. Código pronto só no Gabarito, seção 5.');

  s = novo('ATIVIDADE', OF);
  s.addText('Teste no limite antes da tabela', { placeholder: 'title' });
  consoleTela(s, TELA('AT05_teste_da_fronteira').slice(0, 3), 0.6, 1.5, 5.6, 1.75, 22);
  txt(s, 'Na PRENSA-02, o limite é 80. Um antes, o próprio limite e um depois.', { x: 6.6, y: 1.5, w: 6.1, h: 1.75, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  tabela(s, [['', 'PRENSA-02', 'PRENSA-05', 'PRENSA-08'], ['Leitura de hoje', '76 °C', '31 °C', '90 °C']], 0.6, 3.6, 12.1, [3.1, 3.0, 3.0, 3.0], { tam: 21, rowH: 0.55, negritoCol0: true });
  passos(s, ['Deu certo? Apague o teste e registre as leituras de hoje', 'Na tabela, depois do ano: a leitura e a situação'], 0.6, 5.0, 12.1, 0.78, 0.92, 21);
  s.addNotes('80 não passou de 80: ainda está dentro. Quem usou >= vê 80 como acima. As três leituras da tabela não mostrariam esse engano: por isso o teste vem antes. O código da coluna está no caderno, Parte C, item 6. Se a leitura aparecer 0, ela foi registrada depois da tabela.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D — A máquina muda o próprio status', { placeholder: 'title' });
  passos(s, ['Escreva EnviarParaManutencao e o método que você batizou', 'Troque a linha antiga da prensa05 pela chamada'], 0.6, 1.45, 12.1, 0.8, 0.93, 21);
  txt(s, 'As notícias do dia, depois das leituras:', { x: 0.6, y: 3.4, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  cartao(s, 0.6, 3.95, 5.95, 1.35, { line: C.accent4 }); circuloIcone(s, 'FaTools', 0.85, 4.23, 0.8, C.accent4);
  txt(s, 'A PRENSA-08 passou do limite e foi para a oficina.', { x: 1.9, y: 3.95, w: 4.5, h: 1.35, fontSize: 21, valign: 'middle' });
  cartao(s, 6.75, 3.95, 5.95, 1.35, { line: C.accent3 }); circuloIcone(s, 'FaCheck', 7.0, 4.23, 0.8, C.accent3);
  txt(s, 'O conserto da PRENSA-05 terminou. Ela voltou a operar.', { x: 8.05, y: 3.95, w: 4.5, h: 1.35, fontSize: 21, valign: 'middle' });
  destaqueFinal(s, 'Procure .Status = fora da classe. Não pode sobrar nenhum.', 5.65, 1.1, 27);
  s.addNotes('13 min. RESPOSTAS (não projetar): prensa08.EnviarParaManutencao(); prensa05.VoltarAOperar();. A contagem continua 1, mas a máquina é outra: pergunte se alguém percebeu. Se der 2, falta a segunda notícia. Ctrl + F ajuda a procurar. O if da tabela tem .Status ==, com dois iguais: esse só pergunta e fica.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte E — O segundo commit', { placeholder: 'title' });
  const PSB = (c) => `PS BE\\SA1_CadastroDaOficina> ${c}`;
  const cm = GIT.map((g, i) => [g, i]).filter(([g]) => g.comando.startsWith('git commit')).map(([, i]) => i);
  const log = GIT.filter((g) => g.comando.startsWith('git log --oneline')).pop();
  terminal(s, [PSB('git add .'), PSB('git commit -m "Maquina registra leitura, calcula a situação e muda o status"')].concat(GIT[cm[cm.length - 1]].saida.split('\n'), [PSB('git log --oneline')], log.saida.split('\n')), 0.6, 1.5, 12.1, 3.9, 15);
  destaqueFinal(s, 'Quatro linhas: a história do cadastro, da planilha até a máquina que sabe fazer.', 5.65, 1.1, 24);
  s.addNotes('10 min, com a conferência. Antes, o git status mostra Program.cs modificado. Resposta real (Git 2.51.2). Os códigos mudam em cada computador. Quem gravou o ajuste da Aula 1 tem uma linha a mais. Quem usou o ponto de partida tem menos linhas: está certo. O repositório continua local; o GitHub chega na Aula 15 de Lógica.');

  s = novo('ATIVIDADE', OF);
  s.addText('Confira antes de chamar', { placeholder: 'title' });
  tabela(s, [['', 'Eu tenho...'], ['V1', 'a tabela da Parte A, e sei por que a situação não recebe o limite'], ['V2', 'um construtor, e cada prensa nasce em uma linha'], ['V3', 'quatro métodos na classe. Fora dela, nada muda o Status'], ['V4', 'o teste: 79 dentro, 80 dentro, 81 acima. A tela é igual à esperada'], ['V5', 'como explicar o que faz e o que responde, com o meu programa'], ['V6', 'os dois commits de hoje e o git status limpo']], 0.6, 1.4, 12.1, [1.0, 11.1], { tam: 20, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Terminou antes? Atividade 6: a máquina que ninguém mediu.', 5.95, 0.85, 23);
  s.addNotes('Cerca de 2 min por aluno; comece por quem terminou antes. Pergunta do V5: "qual método do seu programa muda a máquina? Qual só responde?". Quem parou na Parte C já mostrou o principal; a Parte D é a primeira coisa da Aula 3. Observe também o código limpo (Critérios, seção 5), sem nível.');

  s = novo('ATIVIDADE', OF);
  s.addText('Travou? Olhe aqui primeiro', { placeholder: 'title' });
  tabela(s, [['O que aparece', 'O que olhar'], ['Tudo ficou vermelho depois do construtor', 'Alguma prensa ainda nasce com new Maquina() vazio'], ['O status sumiu da tabela', 'A linha do Status dentro do construtor'], ['O limite apareceu 2012 °C', 'A ordem dos números no new'], ['“nem todos os caminhos de código retornam um valor”', 'O return de cada lado do if'], ['A leitura apareceu 0', 'O registro vem antes da tabela?']], 0.6, 1.45, 12.1, [6.0, 6.1], { tam: 20, rowH: 0.68 });
  destaqueFinal(s, 'Leia a mensagem. Procure no material. Pergunte a um colega. Chame o docente.', 5.85, 0.95, 23);
  s.addNotes('Slide de consulta: deixe na tela durante o desafio, alternando com a tela esperada. As situações foram testadas. A tabela completa de perguntas para ajudar sem dar a resposta está no Guia do Docente, E6.');

  // ===== E7 (47 a 50)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Quem faz o quê na oficina?', { placeholder: 'title' });
  destaqueFinal(s, 'É trabalho do programa ou de uma pessoa?', 1.4, 0.95, 28);
  emLinha(s, 2.65, 2.6, [['Registrar a leitura', ' ', 'FaThermometerHalf', C.accent1], ['Avisar que passou do limite', ' ', 'FaBell', C.accent1], ['Parar a produção', ' ', 'FaHandPaper', C.accent1], ['Consertar a prensa', ' ', 'FaTools', C.accent1], ['Liberar a prensa', ' ', 'FaCheckCircle', C.accent1]], { tam: 16, tamT: 19 });
  destaqueFinal(s, 'No código e na equipe: cada um precisa saber qual é a sua parte.', 5.65, 1.1, 26);
  s.addNotes('E7 · 15 min · slides 47 a 50. Conversa de 4 min (Educação para o Trabalho: Relações Socioprofissionais, PC p. 28). Mãos levantadas em cada tarefa. Do programa: registrar e avisar. De pessoas: decidir parar, consertar e liberar; elas respondem pela decisão. Pergunte: "no trabalho em grupo da escola, o que acontece quando ninguém sabe quem faz o quê?". Volte às respostas do quadro (slide 4): o programa anota o status, mas só quando uma pessoa decide.');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.45, 0.92, 1.06, [['O objeto', 'Tem dados e ações, no mesmo lugar', C.accent1], ['O ponto', 'Quem está antes dele trabalha', C.accent2], ['O método', 'Ou faz (void) ou responde (return)', C.accent3], ['O construtor', 'Nenhuma ficha nasce em branco', C.accent2], ['A conta', 'O que dá para calcular não se guarda', C.accent1]], { tam: 22, tamT: 23 });
  s.addNotes('4 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com a pergunta do começo: "quem muda o status da máquina?". A própria máquina, quando alguém pede.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei dizer quem trabalha numa chamada como bia.MarcarGol();', '', '', ''], ['2. Sei a diferença entre o método que faz e o que responde.', '', '', ''], ['3. Sei escrever um método dentro da classe.', '', '', ''], ['4. Sei escrever um construtor e criar o objeto com todos os dados.', '', '', ''], ['5. Minha Maquina registra a leitura, calcula a situação e muda o status, com os commits gravados.', '', '', '']], 0.6, 1.45, 12.1, [8.2, 1.3, 1.3, 1.3], { tam: 19, rowH: 0.7 });
  destaqueFinal(s, 'Verde: faço sozinho. Amarelo: com ajuda. Vermelho: ainda não.', 6.0, 0.8, 22);
  s.addNotes('4 min, individual, no caderno. Recolha as folhas e conte os vermelhos de cada frase. A Aula 3 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  secao(s, 'E se alguém escrever isto?', 'Aula 3: a ficha aprende a se proteger.', 'FaShieldAlt', '3 min. O limite de 300 graus negativos não existe, mas hoje a ficha aceita: testado, compila e mostra −300 °C. Pergunte: "a máquina deveria aceitar?". Na Aula 3 (encapsulamento), ela confere antes de guardar. Peça que guardem o projeto SA1_CadastroDaOficina.');
  codigo(s, ['prensa02.LimiteDeTemperatura = -300;'], 0.8, 3.2, 8.2, 0.85, 22, 'middle');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
