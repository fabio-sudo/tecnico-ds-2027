// Gera a apresentação da Aula 3 de BE (BE-A003): 07_Programacao_Backend/Aula_003/Apresentacao.pptx
// Uso: node slides_be_a003.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). As telas do console e do Git são das execuções reais (codigo_be_a003.py, 25/12/2026).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_003');
const EXECUCOES = path.join(__dirname, 'build', 'be_a003', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a003_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 3: encapsulamento', assunto: 'Programação Back-End — BE-A003',
  rodape: 'BE · Aula 3 — Encapsulamento: o dado protegido · Empresa, pessoas e dados são fictícios',
  tipos: ['Jogador', 'Personagem', 'Maquina', 'Bau', 'Filme', 'Amigo', 'ArgumentException'],
});
const { pres, C, novo, txt, chip, cartao, circuloIcone, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, parte, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, AI, FOLHA, CF, GABC, DOCC, EXEC, TELA, trecho } = b;
const GIT = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8')).roteiro;
const semMargem = (l) => { const n = Math.min(...l.filter((x) => x.trim()).map((x) => x.match(/^ */)[0].length)); return l.map((x) => x.slice(n)); };
// A mensagem com que o programa parou, sem o começo em inglês.
const RECUSA = (nome) => { const m = EXEC[nome].execucoes[0].erro[0].match(/ArgumentException: (.*)$/); if (!m) throw new Error('Sem recusa: ' + nome); return m[1]; };
// O if da recusa, de um método ou do construtor.
const regra = (prog, comeco) => { const a = prog.findIndex((l) => l.trim().startsWith(comeco)); if (a < 0) throw new Error('Regra não encontrada: ' + comeco); return semMargem(prog.slice(a, a + 4)); };

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;
  const T3 = GABC('AT03_FichaQueSeProtege_solucao'), T4 = GABC('AT04_PersonagemImpossivel_solucao');

  // ===== E1 (1 a 5)
  const AB = 'O cadastro que aceita tudo';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 3', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('A ficha que se protege', { placeholder: 'title' });
  s.addText('A ficha já guarda dados e sabe fazer. Hoje ela aprende a dizer não.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Da planilha ao objeto: o cadastro da oficina', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  circuloIcone(s, 'FaShieldAlt', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 12 min · slides 1 a 5. Boas-vindas. A aula passada terminou com uma linha estranha: um limite de 300 graus negativos. Hoje a turma vê o que essa linha faz e aprende a impedir.');

  s = novo('CONTEUDO', AB);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Com o quê'],
    ['1', 'O placar maluco: o que ficou da Aula 2?', 'Papel e Visual Studio'],
    ['2', 'O porteiro da ficha', 'Ficha, regras e pedidos, em grupo'],
    ['3', 'A ficha que se protege', 'Visual Studio'],
    ['', 'Intervalo', ''],
    ['4', 'O personagem impossível', 'Visual Studio'],
    ['5', 'A máquina que se protege', 'Visual Studio, Terminal e GitHub'],
    ['', 'Atividade para casa, conversa e semáforo', '']], 0.6, 1.45, 12.1, [0.8, 6.9, 4.4], { tam: 20, rowH: 0.6, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, junto com a capa. Leitura rápida. O desafio do dia é o 5. Aproveite e retome, em um minuto, a frase do semáforo da Aula 2 que teve mais vermelhos.');

  s = novo('CONTEUDO', AB);
  s.addText('Esta prensa existe?', { placeholder: 'title' });
  codigo(s, ['prensa02.LimiteDeTemperatura = -300;', 'prensa02.Status = "Batata";'], 0.6, 1.45, 12.1, 1.15, 21, 'middle');
  consoleTela(s, TELA('Historia_dois_absurdos'), 0.6, 2.85, 12.1, 2.55, 18.5);
  destaqueFinal(s, 'O programa executou. Não apareceu nenhum aviso.', 5.7, 1.05, 30);
  s.addNotes('2 min. Tela real: as duas linhas foram escritas no cadastro da Aula 2, e ele aceitou. Deixe a turma achar os absurdos na linha da PRENSA-02: o limite, o status e, por causa do limite, a situação errada.');

  s = novo('CONTEUDO', AB);
  s.addText('O que não faz sentido?', { placeholder: 'title' });
  tabela(s, [['O dado', 'Um valor que não existe'], ['O limite de uma prensa', '−300 °C'], ['O status de uma prensa', '“Batata”'], ['A camisa de um jogador', '?'], ['O nível num jogo', '?'], ['A nota de uma prova', '?']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 23, rowH: 0.62 });
  destaqueFinal(s, 'Se o cadastro aceita qualquer coisa, em que linha dá para confiar?', 5.6, 1.15, 28);
  s.addNotes('2 min. Colha exemplos: camisa 0 ou 5000, nível −3, nota 12. Guarde a resposta da pergunta para o fim da aula. O encapsulamento serve para isso: o objeto controla por onde os dados dele mudam.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta de hoje', { placeholder: 'title' });
  terminal(s, ['BE', '├── Aula01', '├── Aula02', '├── Aula03                     os treinos de hoje', '│   ├── AT01_PlacarMaluco', '│   ├── AT03_FichaQueSeProtege', '│   ├── AT04_PersonagemImpossivel', '│   └── ...', '└── SA1_CadastroDaOficina      a oficina (AT05)'], 0.6, 1.5, 7.6, 3.6, 17);
  passos(s, ['Dentro da BE, crie a Aula03', 'Copie os arquivos da aula', 'Não mexa na pasta da oficina'], 8.5, 1.5, 4.2, 1.05, 1.22, 18);
  destaqueFinal(s, 'A oficina é a mesma da Aula 2. Hoje ela fica protegida.', 5.5, 1.1, 27);
  s.addNotes('6 min. O .zip traz só a pasta Codigo_Fonte. O projeto SA1_CadastroDaOficina é o do aluno, com o histórico do Git. Quem não tem o projeto recebe o ponto de partida (Material_do_Docente/PontoDePartida_Aula2).');

  // ===== E2 (6 a 10)
  const DI = 'O que ficou da Aula 2';
  pres.addSection({ title: DI });
  aberturaAtividade(DI, { n: 1, titulo: 'O placar maluco', formato: 'AT01 · individual, no papel e depois na tela · 13 min', icone: 'FaPencilAlt', avaliacao: true,
    ensinado: ['Construtor, da Aula 2', 'Método que faz e que responde', 'Seguir um programa linha por linha', 'Sem nota: é para saber por onde começar'], ferramenta: ['Papel e lápis, por 8 minutos', 'Depois, o Visual Studio, para conferir'],
    esperado: ['Responder antes de executar', 'Achar os dois absurdos', 'Dizer que linha causou cada um'], conduzir: 'silêncio nos 8 minutos. Não corrija nas mesas: a tela corrige.',
    notas: 'E2 · 21 min · slides 6 a 10: AT01 13 min e ajuste da Aula 2 8 min. Avaliação diagnóstica (MSEP p. 125 e 152). Diga que não vale nota.' });

  s = novo('ATIVIDADE', DI);
  s.addText('Leia sem executar', { placeholder: 'title' });
  const A1 = CF('AT01_PlacarMaluco'), meio = A1.findIndex((l) => l.includes('public void MarcarGol'));
  const topo1 = A1.slice(0, meio); while (topo1[topo1.length - 1].trim() === '') topo1.pop();
  codigo(s, topo1, 0.6, 1.2, 6.3, 5.78, 11.8, 'middle');
  codigo(s, A1.slice(meio), 7.1, 1.2, 5.6, 5.78, 11.8, 'middle');
  s.addNotes('Deixe este slide na tela durante os 8 minutos. À esquerda, o programa e o começo da classe; à direita, o resto do mesmo arquivo: os métodos. O aluno tem o programa inteiro no caderno.');

  s = novo('ATIVIDADE', DI);
  s.addText('Responda no caderno', { placeholder: 'title' });
  tabela(s, [['', 'A pergunta'], ['1', 'Qual método responde? Quais fazem?'], ['2', 'Logo depois do gol, quantos gols a Ana tem?'], ['3', 'O que aparece na tela?'], ['4', 'Quais são os dois absurdos?'], ['5', 'Que linha causou cada um?'], ['6', 'Uma linha escreveu direto no campo. A outra usou um método. Qual é qual?']], 0.6, 1.45, 12.1, [0.9, 11.2], { tam: 22, rowH: 0.74, negritoCol0: true });
  s.addNotes('RESPOSTAS (não projetar). 1: Apresentar responde; MarcarGol e TrocarCamisa fazem. 2: 8. 3: ' + TELA('AT01_PlacarMaluco').join(' · ') + '. 4: menos 5 gols e camisa 0. 5: ana.Gols = -5; e bia.TrocarCamisa(0);. 6: a da Ana foi direto; a da Bia usou um método. Quem respondeu 3 gols na pergunta 3 fez 8 menos 5: a linha guarda, não subtrai.');

  s = novo('ATIVIDADE', DI);
  s.addText('Agora confira na tela', { placeholder: 'title' });
  passos(s, ['Abra o projeto AT01_PlacarMaluco e execute', 'Corrija a sua folha com outra cor. Não apague', 'Marque no programa as duas linhas que causaram os absurdos'], 0.6, 1.5, 12.1, 1.05, 1.25, 23);
  destaqueFinal(s, 'Uma entrou direto. A outra passou por um método que não confere.', 5.5, 1.2, 28);
  s.addNotes('5 min. Conte as mãos em cada pergunta e use a tabela da seção 2 dos Critérios. A frase do rodapé é a ponte: são os dois buracos que a turma vai fechar hoje. Não explique ainda.');

  s = novo('ATIVIDADE', DI);
  s.addText('O seu ajuste da Aula 2', { placeholder: 'title' });
  tresAoLado(s, 1.5, 1.7, [['Um ajuste', 'o que o docente anotou no seu cadastro', 'FaPencilAlt', C.accent2], ['Execute', 'a tela é a da Aula 2', 'FaPlay', C.accent3], ['Grave', 'git add . e git commit', 'FaCheck', C.accent1]], 19);
  consoleTela(s, TELA('SA1_CadastroDaOficina'), 0.6, 3.45, 12.1, 2.35, 17);
  destaqueFinal(s, 'Oito minutos. O cadastro precisa executar: ele volta no desafio.', 6.0, 0.8, 23);
  s.addNotes('8 min, cronometrados. Quem não terminou a Parte D da Aula 2 termina agora. Quem já está com a tela certa revisa os nomes ou ajuda quem está ao lado. Quem está sem o projeto recebe o ponto de partida. Aos 8 minutos, para: quem não chegou lá usa o ponto de partida no desafio.');

  // ===== E3 (11 a 15)
  const DN = 'O porteiro da ficha';
  pres.addSection({ title: DN });
  aberturaAtividade(DN, { n: 2, titulo: 'O porteiro da ficha', formato: 'AT02 · dinâmica, em grupos de quatro · 15 min', icone: 'FaUserShield',
    ensinado: ['A diferença entre ler e gravar', 'Quem decide se um dado muda', 'Dois motivos para dizer não'], ferramenta: ['Uma ficha e as regras do porteiro', 'Dez pedidos numerados', 'Sem computador'],
    esperado: ['Seguir a regra, mesmo quando o número é bom', 'Dizer o motivo de cada recusa', 'Separar os dois tipos de recusa'], conduzir: 'demonstre só o pedido 1. Não diga quantos são recusados.',
    notas: 'E3 · 25 min · slides 11 a 15: dinâmica 15 min e nomes 10 min. Dinâmica de grupo (MSEP p. 121). Os pedidos vão empilhados na ordem, com o 1 em cima.' });

  s = novo('ATIVIDADE', DN);
  s.addText('Quem faz o quê no grupo', { placeholder: 'title' });
  tresAoLado(s, 1.45, 1.9, [['A ficha', 'só escreve quando o porteiro deixa', 'FaIdCard', C.accent3], ['O porteiro', 'segura as regras e decide', 'FaUserShield', C.accent2], ['Os pedidos', 'dois leem em voz alta', 'FaBullhorn', C.accent1]], 19);
  tabela(s, [['O pedido quer...', 'O porteiro responde'], ['Ler', '“Pode.” E lê a ficha em voz alta'], ['Gravar direto', '“Recusado. Essa porta não existe.”'], ['Usar uma das portas', 'Confere a regra. Aceita ou recusa, e diz o motivo']], 0.6, 3.6, 12.1, [4.2, 7.9], { tam: 22, rowH: 0.56, negritoCol0: true });
  destaqueFinal(s, 'No pedido 6, os papéis trocam.', 6.05, 0.8, 26);
  s.addNotes('2 min para combinar. O porteiro lê as regras uma vez, em voz alta. Em trio, só um lê os pedidos. Demonstre com o pedido 1, bia.MarcarGol(): "é uma das portas?" É. "Aceito." Quem segura a ficha escreve 4 nos gols.');

  s = novo('ATIVIDADE', DN);
  s.addText('Os dez pedidos', { placeholder: 'title' });
  passos(s, ['Virem um pedido por vez, na ordem', 'O porteiro responde. A ficha escreve ou não', 'Todos anotam na tabela do caderno'], 0.6, 1.5, 12.1, 0.8, 0.95, 22);
  tabela(s, [['Nº', 'O pedido', 'Aceito?', 'O que mudou, o que foi lido ou o motivo'], ['1', 'bia.MarcarGol();', 'aceito', 'os gols foram de 3 para 4'], ['2', 'bia.Gols = 900;', '?', '?']], 0.6, 4.45, 12.1, [0.9, 4.0, 1.8, 5.4], { tam: 20, rowH: 0.42, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Foi recusado? Digam por quê.', 5.95, 0.85, 28);
  s.addNotes('9 min nos pedidos e 4 min de conversa. RESPOSTAS (não projetar). Recusados: 2, 6 e 9, porque ninguém grava direto; 5 e 8, porque o valor não serve (0 e 100). Aceitos: 1, 3, 4, 7 e 10. No fim: Bia, camisa 99, 4 gols. O pedido 6 traz a camisa 10, que é boa: foi recusado porque tentou entrar por onde não há porta. O pedido 3 só quer ler.');

  s = novo('CONTEUDO', DN);
  s.addText('Ler é uma coisa. Gravar é outra', { placeholder: 'title' });
  await imagem(s, AI('ficha_aberta_e_trancada.png'), 0.6, 1.35, 12.1, 4.35, 'À esquerda, a ficha da Aula 2: ana.Gols = -5 entra direto. À direita, a ficha de hoje, com cadeado: a mesma linha é barrada, e ana.MarcarGol passa', { moldura: false });
  destaqueFinal(s, 'Todo mundo lê. Só a ficha grava.', 5.85, 0.95, 32);
  s.addNotes('5 min. É a frase do dia: repita até a E7. Pergunte: "no jogo, quem vê a sua pontuação? E quem pode escrever nela?". Guardar os dados no objeto e controlar por onde eles mudam se chama encapsulamento.');

  s = novo('CONTEUDO', DN);
  s.addText('Dois jeitos de dizer não', { placeholder: 'title' });
  await imagem(s, AI('dois_jeitos_de_dizer_nao.png'), 0.6, 1.35, 12.1, 4.2, 'A porta não existe: bia.Gols = 900, o Visual Studio não deixa executar. O porteiro recusou: bia.TrocarCamisa(0), o programa executa, para ali e mostra o motivo', { moldura: false });
  destaqueFinal(s, 'Na dinâmica: qual pedido foi de cada tipo?', 5.75, 1.0, 28);
  s.addNotes('5 min. Volte aos pedidos 2 e 5 e peça mais um exemplo de cada (6 e 9; 8). Por que o Visual Studio não avisa da camisa 0 antes de executar? Porque o número pode vir do teclado ou de um sensor: só dá para conferir quando ele chega.');

  // ===== E4 (16 a 25)
  const TR = 'Trancar e conferir';
  pres.addSection({ title: TR });
  s = novo('CONTEUDO', TR);
  s.addText('A linha trancada', { placeholder: 'title' });
  txt(s, 'Antes:', { x: 0.6, y: 1.4, w: 1.3, h: 0.7, fontSize: 21, bold: true, color: C.accent4, valign: 'middle' });
  codigo(s, ['public int Gols;'], 1.95, 1.4, 4.6, 0.7, 20, 'middle');
  await imagem(s, AI('partes_da_propriedade.png'), 0.6, 2.2, 12.1, 3.5, 'public: todo mundo enxerga. get: ler, todo mundo pode. private set: gravar, só a própria ficha', { moldura: false });
  destaqueFinal(s, 'get é ler. set é gravar. private: só a própria ficha.', 5.85, 0.95, 28);
  s.addNotes('E4 · 40 min · slides 16 a 25: exposição 10 min e AT03 30 min. 4 min aqui. Leia da esquerda para a direita. Os dois pontos e vírgulas ficam dentro das chaves; fora, nenhum. É onde a turma mais erra. O nome deste atributo com get e set é propriedade; o uso não muda: continua ana.Gols.');

  s = novo('CONTEUDO', TR);
  s.addText('Aberto, trancado ou secreto', { placeholder: 'title' });
  tabela(s, [['Como se escreve', 'Quem lê', 'Quem grava', 'Exemplo'], ['public int Gols;', 'Todo mundo', 'Todo mundo', 'O jeito antigo'], ['public int Gols { get; private set; }', 'Todo mundo', 'Só a ficha', 'O jeito de hoje'], ['private int _segredo;', 'Só a ficha', 'Só a ficha', 'O número que abre o baú']], 0.6, 1.5, 12.1, [6.0, 1.75, 1.75, 2.6], { tam: 18, rowH: 0.85, monoCol: 0, destaque: [2] });
  destaqueFinal(s, 'public e private são os modificadores de acesso.', 5.4, 1.2, 29);
  s.addNotes('2 min. É o nome que está na ementa (4.3.6). O baú do jogo abre com um número: ninguém de fora pode nem perguntar qual é (projeto Exemplo_BauComSegredo). Hoje usamos a linha do meio.');

  s = novo('CONTEUDO', TR);
  s.addText('O porteiro no código', { placeholder: 'title' });
  await imagem(s, AI('partes_da_recusa.png'), 0.6, 1.4, 12.1, 3.95, 'O método TrocarCamisa em três partes: confere o que chegou, recusa com o motivo e só guarda o que passou', { moldura: false });
  destaqueFinal(s, 'A pergunta do if é: “está fora?”', 5.65, 1.1, 30);
  s.addNotes('4 min. Leia: "se a camisa é menor que 1 ou maior que 99, recuse". throw quer dizer recuse e pare: o que vem depois, dentro do método, não executa. A linha que guarda é a última. Se guardar antes de conferir, o valor errado já entrou.');

  aberturaAtividade(TR, { n: 3, titulo: 'A ficha que se protege', formato: 'AT03 · individual, junto com o docente · 30 min', icone: 'FaLaptopCode',
    ensinado: ['Trancar os dados', 'Recusar e dizer o motivo', 'Testar dos dois lados do limite', 'Dar nome ao número da regra'], ferramenta: ['Visual Studio', 'O projeto AT03_FichaQueSeProtege'],
    esperado: ['Executar a cada passo', 'Ler a mensagem do erro', 'Prever o resultado do 1, do 99 e do 100'], conduzir: 'escreva junto, no projetor. Só avance quando a maioria tiver a tela do passo.',
    notas: 'AT03 · 30 min · slides 19 a 25. Tempo dos passos: 4, 9, 8, 5 e 4. Solução: AT03_FichaQueSeProtege_solucao.' });

  s = novo('ATIVIDADE', TR);
  s.addText('Passo 1 — Piore de propósito', { placeholder: 'title' });
  txt(s, 'Depois da linha ana.Gols = -5; escreva:', { x: 0.6, y: 1.4, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['ana.Nome = "";', 'bia.Gols = 900000;'], 0.6, 1.95, 12.1, 1.2, 22, 'middle');
  consoleTela(s, TELA('AT03_passo1'), 0.6, 3.4, 12.1, 1.3, 23);
  destaqueFinal(s, 'O Visual Studio reclamou de alguma linha?', 5.1, 1.4, 32);
  s.addNotes('4 min. Não reclamou de nenhuma. Uma jogadora sem nome, com menos 5 gols; outra com 900 mil. É a última vez que isso funciona.');

  s = novo('ATIVIDADE', TR);
  s.addText('Passo 2 — Tranque os dados', { placeholder: 'title' });
  codigo(s, T3.filter((l) => l.includes('private set')).map((l) => l.trim()), 0.6, 1.4, 7.2, 1.5, 18, 'middle');
  tresCartoes(s, 8.1, 4.6, 1.4, 1.5, 1.5, [['Três erros', 'é o que a gente quer', 'FaLock', C.accent3]], 21);
  await imagem(s, AI('vs_porta_nao_existe.png'), 0.6, 3.1, 7.2, 2.75, 'Visual Studio: a linha ana.Gols = -5 marcada em vermelho e o CS0272 na Lista de Erros: o acessador set é inacessível', { esquerda: true, topo: true });
  tresCartoes(s, 8.1, 4.6, 3.1, 1.3, 1.45, [['1. A linha', 'que tentou gravar direto', 'FaHandPointUp', C.accent1], ['2. O motivo', 'o set é inacessível', 'FaSearch', C.accent2]], 20);
  destaqueFinal(s, 'Apague as três linhas e execute. O 0 da Bia sumiu?', 6.05, 0.82, 26);
  s.addNotes('9 min. Tela real do Visual Studio 2026 (25/12/2026), com um dos três erros. O código é CS0272. Pergunte: "que palavra diz o que está trancado?". set: gravar. Depois de apagar: ' + TELA('AT03_passo2').join(' · ') + '. O 0 continua: ele entrou pelo TrocarCamisa, que não confere. Mostre que "ana." ainda oferece Gols: ler continua permitido.');

  s = novo('ATIVIDADE', TR);
  s.addText('Passo 3 — O porteiro confere', { placeholder: 'title' });
  await imagem(s, AI('vs_porteiro_recusou.png'), 0.6, 1.35, 7.4, 4.6, 'Visual Studio parado na linha do throw, com a janela Exceção Sem Tratamento e o motivo: A camisa vai de 1 a 99. Em Locais, nova vale 0', { esquerda: true, topo: true });
  tresCartoes(s, 8.3, 4.4, 1.35, 1.42, 1.56, [['1. Onde parou', 'na linha do throw', 'FaHandPaper', C.accent1], ['2. O motivo', 'com as suas palavras', 'FaCommentDots', C.accent2], ['3. O que chegou', 'nova é 0', 'FaSearch', C.accent3]], 19);
  destaqueFinal(s, 'Shift + F5 para parar. Troque o pedido para a camisa 7.', 6.1, 0.8, 26);
  s.addNotes('8 min. Escreva o if junto com a turma: é o do slide 18 e está no caderno. Avise antes de executar: "vai parar, e é a nossa mensagem". Tela real do Visual Studio 2026, de um programa menor (Tela_PortaQueConfere), para caber no slide. É uma exceção, como a da posição que não existe, da Aula 11 de Lógica; a diferença é que esta foi escrita por nós. Com 7: ' + TELA('AT03_passo3_certo').join(' · ') + '.');

  s = novo('ATIVIDADE', TR);
  s.addText('Passo 4 — Teste no limite', { placeholder: 'title' });
  tabela(s, [['A camisa', 'Eu acho que...', 'O programa...'], ['1', '?', '?'], ['99', '?', '?'], ['100', '?', '?']], 0.6, 1.5, 12.1, [3.1, 4.5, 4.5], { tam: 26, rowH: 0.78, negritoCol0: true });
  destaqueFinal(s, 'Escreva a previsão antes de executar.', 4.95, 0.8, 26);
  destaqueFinal(s, 'O último que serve e o primeiro que não serve: é ali que o engano mora.', 5.95, 0.9, 25);
  s.addNotes('5 min. RESPOSTAS (não projetar): 1 aceita, 99 aceita, 100 recusa. Testado. Quem escreveu >= vê o 99 ser recusado. Quem escreveu && vê tudo ser aceito: nenhum número é menor que 1 e maior que 99 ao mesmo tempo. Conte quantos acertaram os três e anote. No fim, voltar para a camisa 7.');

  s = novo('ATIVIDADE', TR);
  s.addText('Passo 5 — O número ganha nome', { placeholder: 'title' });
  txt(s, 'Na primeira linha dentro da classe:', { x: 0.6, y: 1.4, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['const int CamisaMaxima = 99;'], 0.6, 1.95, 12.1, 0.8, 22, 'middle');
  txt(s, 'No porteiro, o nome entra no lugar dos dois 99:', { x: 0.6, y: 2.95, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, regra(T3, 'if (nova < 1'), 0.6, 3.5, 12.1, 1.75, 19, 'middle');
  destaqueFinal(s, 'E se o campeonato só aceitar até a camisa 50? Em quantos lugares você mexe?', 5.55, 1.2, 25);
  s.addNotes('4 min. Em um lugar. É a regra "sem número mágico", de Lógica (BE-CT03). A constante fica na classe, e não dentro do método: a regra mora na ficha. A mensagem precisa do cifrão antes das aspas. A tela é a mesma do passo 3.');

  s = novo('CONTEUDO', TR);
  s.addText('Leia o erro antes de chamar', { placeholder: 'title' });
  tabela(s, [['O que você escreveu', 'O que aparece', 'O que falta'], ['Gols; { get; private set; }', '{ esperado', 'apagar o ; depois de Gols'], ['{ get; private set }', '{ ou ; ou => esperado', 'o ; depois do set'], ['{ get; private set; } = ""', '; esperado', 'apagar o = ""'], ['throw ArgumentException(...)', 'O membro não invocável...', 'a palavra new'], ['if (nova < 1 && nova > 99)', 'nada: a camisa 0 entra', 'trocar o "e" por "ou"']], 0.6, 1.45, 12.1, [4.9, 3.8, 3.4], { tam: 18.5, rowH: 0.68, monoCol: 0 });
  destaqueFinal(s, 'A camisa 0 entrou calada? Confira o sinal do meio e a palavra throw.', 5.85, 0.95, 25);
  s.addNotes('Slide de consulta durante a AT03. Todas as situações foram testadas: CS1514, CS8180, CS1002 e CS1955; a última compila e aceita o 0. Outro engano calado: new ArgumentException sem o throw. A lista completa está no Material Teórico, seção 15, e no Gabarito, seção 9.');

  s = novo('ESCURO', TR);
  secao(s, 'Intervalo', '15 minutos. Na volta: alguém entrou no jogo com nível 999.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Veja quem não terminou o passo 3 e deixe o AT03_FichaQueSeProtege aberto no projetor: ele começa a próxima etapa.');

  // ===== E5 (27 a 34)
  const CO = 'O construtor também é uma porta';
  pres.addSection({ title: CO });
  s = novo('CONTEUDO', CO);
  s.addText('A camisa 0 voltou', { placeholder: 'title' });
  codigo(s, ['Jogador bia = new Jogador("Bia", 0, 3);'], 0.6, 1.5, 12.1, 0.95, 24, 'middle');
  consoleTela(s, TELA('AT03_construtor_ainda_aceita'), 0.6, 2.75, 12.1, 1.3, 23);
  tresAoLado(s, 4.35, 1.2, [['Trancado', 'ninguém grava direto', 'FaLock', C.accent3], ['Conferido', 'o TrocarCamisa recusa', 'FaUserShield', C.accent3], ['E mesmo assim...', 'ela joga com a 0', 'FaQuestion', C.accent4]], 18);
  destaqueFinal(s, 'Por onde o 0 entrou?', 5.85, 0.95, 32);
  s.addNotes('E5 · 38 min · slides 27 a 34: duas portas 7 min, AT04 25 min, demonstração 6 min. 3 min aqui. Faça ao vivo no projeto da AT03: a Bia nasce com 0, sem a linha do TrocarCamisa. Resposta: pelo construtor. Ele está dentro da ficha, então pode gravar, e ninguém conferiu.');

  s = novo('CONTEUDO', CO);
  s.addText('Duas portas, uma regra', { placeholder: 'title' });
  await imagem(s, AI('duas_portas_uma_regra.png'), 0.6, 1.3, 12.1, 3.4, 'O construtor e o método TrocarCamisa passam pela mesma regra, de 1 a 99, antes de chegar à ficha trancada', { moldura: false });
  codigo(s, ['TrocarCamisa(camisa);   // no construtor: a mesma porta, a mesma regra'], 0.6, 4.85, 12.1, 0.75, 19, 'middle');
  destaqueFinal(s, 'Regra igual não se copia: o construtor chama o método.', 5.85, 0.95, 27);
  s.addNotes('4 min. Mostre a linha no Exemplo_TimeProtegido. Com a camisa 0 no new, ele recusa (testado). Quando o dado só entra pelo construtor, a regra fica nele, antes de guardar: é o caso do nível do personagem e do limite da máquina.');

  aberturaAtividade(CO, { n: 4, titulo: 'O personagem impossível', formato: 'AT04 · individual, junto com o docente · 25 min', icone: 'FaGamepad',
    ensinado: ['Achar por onde o absurdo entrou', 'Conferir no construtor', 'Escrever uma mensagem que ajuda'], ferramenta: ['Visual Studio', 'O projeto AT04_PersonagemImpossivel'],
    esperado: ['Dizer: construtor ou método', 'Recusar o nível 999', 'Escrever sozinho a recusa do dano negativo'], conduzir: 'os dados já estão trancados. Deixe a turma se espantar com a tela antes de explicar.',
    notas: 'AT04 · 25 min: Parte A 5, Parte B 10, Parte C 10. Solução: AT04_PersonagemImpossivel_solucao. A Parte C é o ensaio da oficina: anote quem escreveu a recusa sem ajuda.' });

  s = novo('ATIVIDADE', CO);
  s.addText('Parte A — Por onde entrou?', { placeholder: 'title' });
  consoleTela(s, TELA('AT04_PersonagemImpossivel'), 0.6, 1.5, 7.3, 1.75, 21);
  tresCartoes(s, 8.2, 4.5, 1.5, 1.75, 1.75, [['As regras do jogo', 'Nível de 1 a 50. A Lia começou com vida 80', 'FaGamepad', C.accent1]], 18.5);
  tabela(s, [['O absurdo', 'Que linha causou?', 'Construtor ou método?'], ['Kai com nível 999', '?', '?'], ['Lia com vida 130, depois de levar um golpe', '?', '?']], 0.6, 3.6, 12.1, [5.7, 3.2, 3.2], { tam: 21, rowH: 0.65 });
  destaqueFinal(s, 'Um golpe que aumenta a vida? Faça a conta no papel.', 5.8, 0.95, 28);
  s.addNotes('5 min. RESPOSTAS (não projetar). Kai: new Personagem("Kai", 999, 100), pelo construtor. Lia: lia.ReceberDano(-50), por um método. A conta: 80 menos (menos 50) é 130. Os dados estão trancados com private set: trancar não basta quando a porta não confere.');

  s = novo('ATIVIDADE', CO);
  s.addText('Parte B — O construtor confere', { placeholder: 'title' });
  txt(s, 'No construtor, antes de guardar:', { x: 0.6, y: 1.4, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, regra(T4, 'if (nivel < 1'), 0.6, 1.95, 12.1, 1.65, 15.5, 'middle');
  txt(s, 'O Kai é recusado:', { x: 0.6, y: 3.8, w: 12.1, h: 0.45, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  consoleTela(s, [RECUSA('AT04_parteB_recusa')], 0.6, 4.3, 12.1, 0.85, 22);
  tresAoLado(s, 5.4, 1.3, [['Nível inválido', 'qual é o dado', 'FaTag', C.accent1], ['999', 'o que chegou', 'FaSearch', C.accent4], ['Use de 1 a 50', 'o que serve', 'FaCheck', C.accent3]], 19);
  s.addNotes('10 min. Escreva junto. A constante NivelMaximo = 50 vai na primeira linha da classe. Uma boa mensagem diz o que chegou e o que serve: quem lê acha o engano depressa. Depois de corrigir o Kai para 9: ' + TELA('AT04_parteB').join(' · ') + '. A Lia continua com 130: é a Parte C.');

  s = novo('ATIVIDADE', CO);
  s.addText('Parte C — Agora é com você', { placeholder: 'title' });
  linhas(s, 1.45, 0.95, 1.08, [['A regra', 'O ReceberDano recusa dano menor que 0', C.accent4], ['A mensagem', 'É sua. Diga o que chegou e o que serve', C.accent2], ['O golpe certo', 'A Lia levou 30, e não −50', C.accent3]], { tam: 23, tamT: 23 });
  consoleTela(s, TELA('AT04_PersonagemImpossivel_solucao'), 0.6, 4.8, 7.6, 1.7, 21);
  txt(s, 'E o dano 0?\nAceita ou recusa?', { x: 8.6, y: 4.8, w: 4.1, h: 1.7, fontSize: 27, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('10 min. RESPOSTA (não projetar): if (dano < 0) { throw new ArgumentException($"Dano inválido: {dano}. Use 0 ou mais."); }, antes da conta. O 0 é aceito: o golpe pode errar. Se alguém escolher dano < 1 e souber explicar, vale. O if (Vida < 0), que já estava lá, é outra coisa: ele ajusta um resultado possível; o novo recusa um pedido errado.');

  s = novo('CONTEUDO', CO);
  s.addText('Demonstração — Quatro pedidos', { placeholder: 'title' });
  codigo(s, trecho(DOCC('Demonstracao_QuatroPedidos'), 'Jogador bia', '}'), 0.6, 1.4, 12.1, 3.1, 18, 'middle');
  consoleTela(s, TELA('Demonstracao_QuatroPedidos').concat(['(o programa parou aqui)']), 0.6, 4.7, 5.9, 1.2, 19);
  txt(s, 'E o 99? E o 100? Alguém leu?', { x: 6.9, y: 4.7, w: 5.8, h: 1.2, fontSize: 28, bold: true, color: C.accent4, valign: 'middle' });
  destaqueFinal(s, 'Na oficina, um valor errado não pode desligar o sistema inteiro.', 6.1, 0.78, 24);
  s.addNotes('6 min, com o slide seguinte. Só o docente faz: projeto Demonstracao_QuatroPedidos, com Ctrl + F5. Aceita o 7 e para no 0, com a mensagem "' + RECUSA('Demonstracao_QuatroPedidos') + '". Os outros dois pedidos ninguém leu. A linha entre parênteses, no slide, é explicação: não faz parte da tela.');

  s = novo('CONTEUDO', CO);
  s.addText('A ficha recusa. O programa decide', { placeholder: 'title' });
  codigo(s, semMargem(trecho(GABC('Demonstracao_QuatroPedidos_pronta'), '    try', '    }').concat(trecho(GABC('Demonstracao_QuatroPedidos_pronta'), '    catch', '    }'))), 0.6, 1.35, 12.1, 2.85, 15.5, 'middle');
  consoleTela(s, TELA('Demonstracao_QuatroPedidos_pronta'), 0.6, 4.33, 7.9, 1.85, 15.5);
  tresCartoes(s, 8.8, 3.9, 4.4, 0.8, 0.94, [['try: tente', '', 'FaPlay', C.accent3], ['catch: se recusarem...', '', 'FaCommentDots', C.accent2]], 18);
  destaqueFinal(s, 'Hoje basta ler. Quem termina antes escreve um, na Atividade 6.', 6.28, 0.66, 21);
  s.addNotes('Coloque as duas linhas do laço dentro do try e escreva o catch, ou abra a versão pronta (Gabaritos/Codigo/Demonstracao_QuatroPedidos_pronta). A classe Jogador não mudou nenhuma linha. Cuidado: um catch vazio esconde a recusa, e ninguém fica sabendo.');

  // ===== E6 (35 a 45)
  const OF = 'A máquina que se protege';
  pres.addSection({ title: OF });
  s = novo('CONTEUDO', OF);
  s.addText('Impossível ou alto?', { placeholder: 'title' });
  parte(s, 0.6, 'Impossível', '900 °C', ['O sensor só mede de 0 a 150 °C', 'É defeito ou erro de digitação', 'A máquina recusa'], C.accent4, 5.95, 25, 3.9);
  parte(s, 6.75, 'Alto', '90 °C, na PRENSA-08', ['O sensor mede, sim', 'Passou do limite dela, que é 70', 'A máquina aceita e avisa'], C.accent2, 5.95, 25, 3.9);
  destaqueFinal(s, 'Se ela recusasse o valor alto, quem ficaria sabendo do problema?', 5.65, 1.1, 27);
  s.addNotes('E6 · 70 min · slides 35 a 45: introdução 5 min e AT05 65 min. 2 min aqui. A faixa de 0 a 150 °C é fictícia, a mesma do Monitor de Turno de Lógica. São duas perguntas: "existe?" (o porteiro) e "passou do limite?" (CalcularSituacao).');

  s = novo('CONTEUDO', OF);
  s.addText('A tabela que prova', { placeholder: 'title' });
  tabela(s, [['O que tentei', 'Esperava', 'Aconteceu'], ['bia.Camisa = 10;', 'Não compila', 'CS0272'], ['bia.TrocarCamisa(0);', 'Recusa', 'A camisa vai de 1 a 99.'], ['bia.TrocarCamisa(1);', 'Aceita', 'Camisa 1'], ['bia.TrocarCamisa(99);', 'Aceita', 'Camisa 99'], ['bia.TrocarCamisa(100);', 'Recusa', 'A camisa vai de 1 a 99.']], 0.6, 1.45, 12.1, [4.6, 2.9, 4.6], { tam: 21, rowH: 0.62, monoCol: 0 });
  destaqueFinal(s, 'Teste também o que deve ser aceito. Um porteiro que recusa todo mundo não serve.', 5.6, 1.15, 25);
  s.addNotes('2 min. Dizer "a minha classe está protegida" não basta: a tabela mostra. No desafio, o aluno faz a da máquina, com nove casos, e ela volta na entrega da Aula 6 (BE-SA1-CR02).');

  s = novo('CONTEUDO', OF);
  s.addText('É o mesmo caminho do treino', { placeholder: 'title' });
  tabela(s, [['No treino', 'Na oficina'], ['Gols { get; private set; }', 'Os cinco dados da máquina'], ['TrocarCamisa(nova): de 1 a 99', 'RegistrarLeitura(temperatura)'], ['O construtor recusa o nível 999', 'O construtor recusa o limite −300'], ['CamisaMaxima', 'O máximo que o sensor mede']], 0.6, 1.45, 12.1, [6.05, 6.05], { tam: 22, rowH: 0.78 });
  destaqueFinal(s, 'Se travar, abra o Exemplo_TimeProtegido ao lado.', 5.65, 1.0, 27);
  s.addNotes('1 min. Deixe o Exemplo_TimeProtegido aberto no projetor durante o desafio. A forma é igual; só muda o assunto.');

  aberturaAtividade(OF, { n: 5, titulo: 'A máquina que se protege', formato: 'AT05 · desafio da SA1, individual · 65 min', icone: 'FaIndustry',
    ensinado: ['Trancar os dados do próprio projeto', 'Conferir nas duas portas', 'Provar com uma tabela de testes'], ferramenta: ['O seu SA1_CadastroDaOficina', 'Visual Studio e Terminal', 'GitHub, só na Parte E'],
    esperado: ['A mesma tela da Aula 2', 'Nove casos anotados', 'Dois commits e o projeto no GitHub'], conduzir: 'uma parte de cada vez. Quem ainda está na Parte B aos 21 minutos vai para a AT07.',
    notas: 'AT05 · 65 min: A 7, B 14, C 16, D 14, E 14. Confira V1 a V6 no computador do aluno (Critérios, seção 3). Solução: SA1_CadastroDaOficina_aula03.' });

  s = novo('ATIVIDADE', OF);
  s.addText('Parte A — Por onde cada dado muda?', { placeholder: 'title' });
  await imagem(s, FOLHA('ficha_da_maquina.png'), 0.6, 1.3, 12.1, 4.0, 'A ficha trancada da máquina, com Nome, Limite, Ano, Status e Última leitura, e as quatro portas: o construtor, RegistrarLeitura, EnviarParaManutencao e VoltarAOperar', { moldura: false });
  destaqueFinal(s, 'Procure na classe: em que linhas o dado aparece à esquerda do sinal de igual?', 5.6, 1.15, 26);
  s.addNotes('7 min, no papel. RESPOSTAS (não projetar). Nome, limite e ano: só no construtor. Status: no construtor, no EnviarParaManutencao e no VoltarAOperar. Última leitura: só no RegistrarLeitura. Limite: de 1 a 150. Leitura: de 0 a 150. O limite não muda depois: está na placa. Por isso não existe um método para mudar o limite.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte B — Tranque os cinco dados', { placeholder: 'title' });
  passos(s, ['Troque os cinco atributos. O = "" sai', 'Execute: a tela é a da Aula 2', 'Ataque com as duas linhas da história: casos 1 e 2', 'Apague as duas linhas, execute e grave o commit'], 0.6, 1.45, 12.1, 0.78, 0.92, 22);
  terminal(s, ['PS BE\\SA1_CadastroDaOficina> git add .', 'PS BE\\SA1_CadastroDaOficina> git commit -m "Maquina: só a própria classe grava os dados"'], 0.6, 5.2, 12.1, 0.85, 15);
  destaqueFinal(s, 'Agora o −300 e a “Batata” nem compilam.', 6.2, 0.68, 24);
  s.addNotes('14 min. O CS0272 aparece com Maquina.LimiteDeTemperatura e com Maquina.Status. Se aparecer CS0200 no RegistrarLeitura, o aluno escreveu só { get; }. O Visual Studio pergunta se quer executar a última compilação: responder Não.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte C — O construtor confere o limite', { placeholder: 'title' });
  linhas(s, 1.45, 0.95, 1.08, [['O número', 'O sensor mede até 150 °C. Dê um nome a ele, na classe', C.accent1], ['A regra', 'Recuse o limite menor que 1 ou maior que o máximo', C.accent4], ['O lugar', 'Dentro do construtor, antes de guardar', C.accent3]], { tam: 22, tamT: 23, wT: 2.6 });
  txt(s, 'A mensagem diz qual máquina, o que chegou e o que serve:', { x: 0.6, y: 4.75, w: 12.1, h: 0.4, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  consoleTela(s, [RECUSA('AT05_caso3_limite_menos_300')], 0.6, 5.2, 12.1, 0.82, 20);
  destaqueFinal(s, 'Teste os casos 3 e 4, um de cada vez. Depois, Ctrl + Z.', 6.2, 0.68, 24);
  s.addNotes('16 min. RESPOSTA só no Gabarito, seção 5. Se "80 deu limite inválido", o aluno conferiu o campo, que ainda está vazio, e não o que chegou. O caso 4 troca o limite e o ano: ' + RECUSA('AT05_caso4_trocados') + ' Na Aula 2, passava sem aviso. Peça para alguém ler a mensagem em voz alta.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte D — A leitura também confere', { placeholder: 'title' });
  tabela(s, [['', 'O limite', 'A leitura'], ['Quem confere', 'O construtor', 'O RegistrarLeitura'], ['O menor que serve', '1', '0'], ['O maior que serve', '150', '150'], ['A mensagem começa com', 'Limite inválido na...', 'Leitura inválida na...']], 0.6, 1.5, 12.1, [4.1, 4.0, 4.0], { tam: 23, rowH: 0.72, negritoCol0: true });
  destaqueFinal(s, 'A regra compara com a faixa do sensor, e não com o limite da máquina.', 5.5, 1.2, 27);
  s.addNotes('14 min, com o slide seguinte. Quem compara com LimiteDeTemperatura vê a PRENSA-08 recusar 90 °C: volte ao slide 35. Uma prensa com limite 0 nunca trabalharia; já uma leitura de 0 o sensor mede. Aqui a mensagem usa Nome, com maiúscula: a máquina já nasceu.');

  s = novo('ATIVIDADE', OF);
  s.addText('A sua tabela de testes', { placeholder: 'title' });
  tabela(s, [['Caso', 'O que tentar', 'Espero', 'Aconteceu'],
    ['1', 'prensa02.LimiteDeTemperatura = -300;', '', ''], ['2', 'prensa02.Status = "Batata";', '', ''],
    ['3', 'new Maquina("PRENSA-02", -300, 2015)', '', ''], ['4', 'new Maquina("PRENSA-08", 2012, 70)', '', ''],
    ['5', 'prensa02.RegistrarLeitura(900);', '', ''], ['6', 'prensa02.RegistrarLeitura(-1);', '', ''], ['7', 'prensa02.RegistrarLeitura(0);', '', ''],
    ['8', 'prensa02.RegistrarLeitura(150);', '', ''], ['9', 'prensa02.RegistrarLeitura(151);', '', '']], 0.6, 1.35, 12.1, [0.9, 5.8, 2.0, 3.4], { tam: 18, rowH: 0.455, negritoCol0: true, monoCol: 1 });
  destaqueFinal(s, 'Primeiro a previsão. Depois o teste. Um caso por vez.', 6.1, 0.8, 26);
  s.addNotes('RESPOSTAS (não projetar). 1 e 2: não compilam (CS0272). 3: ' + RECUSA('AT05_caso3_limite_menos_300') + ' 4: ' + RECUSA('AT05_caso4_trocados') + ' 5: ' + RECUSA('AT05_caso5_leitura_900') + ' 6: recusa. 7: aceita. 8: aceita e mostra ACIMA DO LIMITE. 9: recusa. Quem deixa um caso para trás acha que o próximo não funciona: Ctrl + Z depois de cada um. No fim, a leitura volta para 76. A tabela é guardada para a Aula 6.');

  s = novo('ATIVIDADE', OF);
  s.addText('Parte E — Do computador para o GitHub', { placeholder: 'title' });
  const log = GIT.filter((g) => g.comando.startsWith('git log --oneline')).pop();
  terminal(s, ['PS BE\\SA1_CadastroDaOficina> git log --oneline'].concat(log.saida.split('\n').slice(0, 3), ['...', '', 'PS BE\\SA1_CadastroDaOficina> git branch -M main', 'PS BE\\SA1_CadastroDaOficina> git remote add origin https://github.com/SEU-USUARIO/cadastro-da-oficina.git', 'PS BE\\SA1_CadastroDaOficina> git push -u origin main']), 0.6, 1.4, 12.1, 2.45, 13);
  passos(s, ['Grave o segundo commit: a máquina recusa limite e leitura fora da faixa', 'No GitHub, crie cadastro-da-oficina: privado e vazio', 'Ligue, envie e confira na página: Private'], 0.6, 4.0, 12.1, 0.64, 0.74, 20);
  destaqueFinal(s, 'Sem internet? O commit basta. O envio fica para a próxima aula.', 6.25, 0.62, 20);
  s.addNotes('14 min, com a conferência. Respostas reais do Git 2.51.2; os códigos mudam em cada computador. O passo a passo com telas está no Guia do Git, seções 20 a 22: a turma já fez na Aula 15 de Lógica. O envio deste projeto foi testado com um repositório vazio no próprio computador. Se aparecer "remote origin already exists": git remote -v.');

  s = novo('ATIVIDADE', OF);
  s.addText('Confira antes de chamar', { placeholder: 'title' });
  tabela(s, [['', 'Eu tenho...'], ['V1', 'a tabela da Parte A, e sei por onde cada dado muda'], ['V2', 'cinco dados trancados: todo mundo lê, só a ficha grava'], ['V3', 'o limite de 1 a 150, a leitura de 0 a 150 e mensagens com o motivo'], ['V4', 'os nove casos testados e a tela final igual à da Aula 2'], ['V5', 'como explicar “a porta não existe” e “o porteiro recusou”'], ['V6', 'os dois commits de hoje e o projeto privado no GitHub (ou o envio combinado)']], 0.6, 1.4, 12.1, [1.0, 11.1], { tam: 20, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Terminou antes? Atividade 6: o cofrinho que recusa.', 5.95, 0.85, 23);
  s.addNotes('Cerca de 2 min por aluno; comece por quem terminou antes. Peça um caso ao vivo: o 9, com 151. Quem parou na Parte C já mostrou o principal; a Parte D é a primeira coisa da Aula 4. Observe também o código limpo (Critérios, seção 5), sem nível. Se alguém notar que "Batata" ainda pode ser escrita dentro da classe, elogie: é a Aula 4.');

  // ===== E7 (46 a 50)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Para fazer fora da aula: a minha ficha', { placeholder: 'title' });
  await imagem(s, FOLHA('desenho_np1a.png'), 0.6, 1.35, 6.9, 3.2, 'O desenho do exemplo: a ficha Filme, com Titulo, Minutos e Nota, e a ficha Amigo, com Nome e FilmesEmprestados', { moldura: false });
  consoleTela(s, TELA('NP1a_Exemplo_Filmes'), 0.6, 4.65, 6.9, 1.3, 15.5);
  tresCartoes(s, 7.8, 4.9, 1.4, 1.02, 1.16, [['O tema é seu', 'time, jogo, coleção, banda...', 'FaStar', C.accent2], ['Duas classes protegidas', 'cada uma recusa um valor', 'FaShieldAlt', C.accent1], ['Um desenho', 'no formato da ficha', 'FaPencilAlt', C.accent3], ['Cinco horas', 'até a Aula 5', 'FaClock', C.accent5]], 18);
  destaqueFinal(s, 'Escreva agora, no roteiro: qual é o seu tema?', 6.1, 0.78, 26);
  s.addNotes('E7 · 19 min · slides 46 a 50. 7 min aqui. Entregue o Roteiro_BE-NP1a e execute o NP1a_Exemplo_Filmes. 2 minutos para escrever o tema; ouça três. Quem não tem computador fala com o docente no fim, sem se expor: há horário combinado no laboratório ou na biblioteca. As duas classes não precisam se ligar. O desenho vira o diagrama da Aula 5.');

  s = novo('CONTEUDO', FE);
  s.addText('O que a ficha não consegue saber', { placeholder: 'title' });
  emLinha(s, 1.45, 2.7, [['O sensor mediu 90', 'A PRENSA-08 passou do limite', 'FaThermometerFull', C.accent4], ['Alguém digita 60', '“Para não parar a produção”', 'FaKeyboard', C.accent2], ['A máquina aceita', '60 está entre 0 e 150', 'FaCheck', C.accent5]], { tam: 21, tamT: 24 });
  destaqueFinal(s, 'O valor é possível, mas é falso. Quem está perto da prensa?', 4.4, 1.0, 28);
  destaqueFinal(s, 'O programa barra o impossível. A verdade depende das pessoas.', 5.65, 1.1, 27);
  s.addNotes('Conversa de 4 min (Educação para o Trabalho: Cidadania e Ética; Saúde e Segurança do Trabalho, PC p. 28). Pergunte: "a máquina recusa?" Não. "O que pode acontecer com quem trabalha nela?" "Quem precisa ser avisado?" Não julgue as respostas. Nenhum if descobre um valor possível e falso: dependemos de quem mede, de quem registra e de quem confere.');

  s = novo('CONTEUDO', FE);
  s.addText('O que fica de hoje', { placeholder: 'title' });
  linhas(s, 1.45, 0.92, 1.06, [['A ficha', 'Todo mundo lê. Só ela grava', C.accent1], ['O porteiro', 'Primeiro confere. Depois guarda', C.accent2], ['A recusa', 'Diz o que chegou e o que serve', C.accent4], ['O construtor', 'Também é uma porta', C.accent3], ['A prova', 'É a tabela de testes', C.accent1]], { tam: 22, tamT: 23 });
  s.addNotes('2 min. Diga só a primeira parte de cada linha e peça à turma que complete. Termine com a pergunta do começo: "agora dá para confiar no cadastro?". Contra o impossível, sim.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei a diferença entre ler e gravar um dado.', '', '', ''], ['2. Sei trancar os dados com { get; private set; }.', '', '', ''], ['3. Sei escrever um método que recusa um valor e diz o motivo.', '', '', ''], ['4. Sei por que o construtor também precisa conferir.', '', '', ''], ['5. Minha Maquina passou nos nove casos da tabela de testes, com os commits gravados.', '', '', '']], 0.6, 1.45, 12.1, [8.2, 1.3, 1.3, 1.3], { tam: 19, rowH: 0.7 });
  destaqueFinal(s, 'Verde: faço sozinho. Amarelo: com ajuda. Vermelho: ainda não.', 6.0, 0.8, 22);
  s.addNotes('3 min, individual, no caderno. Recolha as folhas e conte os vermelhos de cada frase. A Aula 4 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  secao(s, 'E se o erro for de quem fez a ficha?', 'Aula 4: uma lista fechada de valores e a ordem de serviço.', 'FaListUl', '3 min. Dentro da classe, o status ainda é um texto livre: quem escreve o método pode esquecer o ç e o til, e nada avisa. Na Aula 4 (enumerações e pacotes), o status ganha uma lista fechada de valores, e chega a classe OrdemDeServico. Peça que guardem o projeto e a tabela de testes. Lembre a atividade para casa.');
  codigo(s, ['Status = "Em manutencao";'], 0.8, 5.35, 8.2, 0.85, 22, 'middle');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
