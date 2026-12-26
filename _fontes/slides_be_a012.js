// Gera a apresentação da Aula 12 de BE (BE-A012): 07_Programacao_Backend/Aula_012/Apresentacao.pptx
// Uso: node slides_be_a012.js
// Empresa, pessoas, clube e dados fictícios. As telas do draw.io são reais (26/12/2026); as do console e do Git são das execuções (codigo_be_a012.py).
// Os slides 37 a 44 são a correção da prova: o PDF vai para os alunos só depois da aula.
const path = require('path');
const fs = require('fs');
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/Aula_012');
const EXECUCOES = path.join(__dirname, 'build', 'be_a012', 'execucoes.json');
const b = require('./slides_base')({
  aula: AULA, build: 'be_a012_slides', exec: EXECUCOES,
  titulo: 'BE — Aula 12: entrega da SA2', assunto: 'Programação Back-End — BE-A012',
  rodape: 'BE · Aula 12 — Entrega da SA2 · Empresa, pessoas, clube e dados são fictícios',
  tipos: ['List', 'Personagem', 'Ninja', 'Guerreiro', 'Mago', 'Equipamento', 'PonteRolante', 'SerraDeFita', 'IInspecionavel'],
});
const { pres, C, novo, txt, imagem, codigo, consoleTela, terminal, tabela, passos, destaqueFinal, tresCartoes, tresAoLado, emLinha, linhas,
  aberturaAtividade, secao, trecho, AI } = b;
const DADOS = JSON.parse(fs.readFileSync(EXECUCOES, 'utf8'));
const TELA = (nome, caso) => {   // a tela de um programa, pelo nome do caso
  const e = DADOS.programas[nome].execucoes.find((x) => !caso || x.caso === caso);
  if (!e) throw new Error(`Sem execução: ${nome}, ${caso}`);
  return e.tela.replace(/\n+$/, '').split('\n');
};
const so = (linhasDaTela, ...partes) => partes.map((p) => {   // só as linhas que interessam, na ordem pedida
  const l = linhasDaTela.find((x) => x.includes(p));
  if (!l) throw new Error(`Linha não encontrada na tela: ${p}`);
  return l;
});
const passoGit = (quem, comando) => {
  const p = DADOS.roteiro.find((x) => x.quem === quem && x.comando.startsWith(comando));
  if (!p) throw new Error(`Sem o passo: ${quem}, ${comando}`);
  return p.saida.replace(/\n+$/, '').split('\n').filter((l) => l.trim());
};
const G = (...p) => path.join(AULA, 'Material_do_Docente', 'Gabaritos', ...p);
const rotulo = (s, t, x, y, w, cor) => txt(s, t, { x, y, w, h: 0.42, fontSize: 19, bold: true, color: cor || C.text2, valign: 'middle' });
const frase = (s, t, y, cor, tam = 23) => txt(s, t, { x: 0.6, y, w: 12.1, h: 0.5, fontSize: tam, bold: true, color: cor || C.accent2, valign: 'middle' });

async function montar() {
  const fonte = fs.readFileSync(__filename, 'utf8');
  await b.carregarIcones(['FaLightbulb', 'FaTools', 'FaClipboardCheck'].concat([...fonte.matchAll(/'(Fa[A-Z][A-Za-z]+)'/g)].map((m) => m[1])));
  let s;
  const ninja = b.ler(path.join(AULA, 'Codigo_Fonte', 'Exemplo_ChegouONinja', 'Personagens', 'Ninja.cs')).map((l) => l.replace(/^\uFEFF/, '').replace(/^ {4}/, ''));
  const ponte = b.ler(G('Codigo', 'Turno_X', 'SA1_CadastroDaOficina', 'Maquinas', 'PonteRolante.cs')).map((l) => l.replace(/^\uFEFF/, '').replace(/^ {4}/, ''));
  const serra = b.ler(G('Codigo', 'Turno_Y', 'SA1_CadastroDaOficina', 'Maquinas', 'SerraDeFita.cs')).map((l) => l.replace(/^\uFEFF/, '').replace(/^ {4}/, ''));
  const metodo = (arq, de) => { const i = arq.findIndex((l) => l.includes(de)); const f = arq.findIndex((l, k) => k > i && l === '    }'); return arq.slice(i, f + 1).map((l) => l.replace(/^ {4}/, '')); };

  // ===== E1 (1 a 4)
  const DE = 'O dia da entrega';
  pres.addSection({ title: DE });
  s = novo('ESCURO', DE);
  txt(s, 'PROGRAMAÇÃO BACK-END · AULA 12', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O dia da entrega', { placeholder: 'title' });
  s.addText('A oficina de vocês vai receber uma novidade. Um programa bem dividido aguenta.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Uma oficina, muitos equipamentos', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  b.circuloIcone(s, 'FaFlagCheckered', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('E1 · 12 min · slides 1 a 4. Última aula do semestre e da SA2. Duas frases para repetir o dia todo: "que arquivo você NÃO abriu?" e "me mostra a linha que prova". Não conte qual é o equipamento surpresa.');

  s = novo('CONTEUDO', DE);
  s.addText('O caminho de hoje', { placeholder: 'title' });
  tabela(s, [['', 'O que vamos fazer', 'Como'],
    ['1', 'Quantos arquivos mudam?', 'Jogo em dupla, no papel'],
    ['2', 'Prova prática: o equipamento surpresa', 'Em dupla, com uma parte individual'],
    ['3', 'Dois minutos de oficina', 'Cada dupla mostra o que fez'],
    ['', 'Intervalo', ''],
    ['4', 'O meu roteiro', 'Cada um cuida do que ficou aberto'],
    ['5', 'A vitrine do projeto', 'Para quem não tem nada aberto'],
    ['', 'Correção e fechamento do semestre', 'Todos']], 0.6, 1.4, 12.1, [0.8, 6.1, 5.2], { tam: 21, rowH: 0.62, negritoCol0: true, destaque: [4] });
  s.addNotes('2 min, com a capa. E1 12 + E2 18 + E3 60 + E4 28 + E5 77 + E6 30 = 225 min letivos. O intervalo de 15 min fica fora da soma. Diga o que muita gente quer saber: a prova vai até perto do intervalo; depois, cada um trabalha no que precisa.');

  s = novo('CONTEUDO', DE);
  s.addText('O semáforo da última aula', { placeholder: 'title' });
  codigo(s, ['{ "Fase": 3 "Zerado": false }'], 0.6, 1.4, 12.1, 0.95, 26, 'middle');
  linhas(s, 2.65, 0.95, 1.12, [['O fiscal', 'O que falta nesta linha?', C.accent1], ['As duas viagens', 'O que acontece quando o programa abre? E quando fecha?', C.accent2], ['As moedas', 'Elas estavam no arquivo e não voltaram. Quem não sabia delas?', C.accent3]], { tam: 22, tamT: 24, wT: 3.2 });
  destaqueFinal(s, 'Hoje, esse arquivo ganha mais uma ordem.', 6.1, 0.8, 27);
  s.addNotes('3 min. Faça só a pergunta da frase que teve mais vermelhos na Aula 11. RESPOSTAS (não projetar): a vírgula depois do 3; ao abrir, o texto vira objetos (carrega), e ao fechar, os objetos viram texto (grava); o construtor, que não recebia as moedas.');

  s = novo('ATIVIDADE', DE);
  s.addText('A oficina abre nos dois computadores?', { placeholder: 'title' });
  passos(s, ['As duas pessoas: git pull', 'Abram o projeto e executem. Digitem 0 no fim', 'A tela diz 10 ordens gravadas?', 'git status: nothing to commit?'], 0.6, 1.45, 7.0, 0.9, 1.06, 22);
  terminal(s, ['> git pull', 'Already up to date.', '> git status', 'nothing to commit, working tree clean'], 7.85, 1.45, 4.85, 1.75, 14);
  tresCartoes(s, 7.85, 4.85, 3.4, 1.16, 1.03, [['Recusou?', 'git restore ordens.json', 'FaUndo', C.accent2], ['Outro problema?', 'levante a mão agora', 'FaHandPaper', C.accent4]], 18);
  destaqueFinal(s, 'Marquem a lista do caderno. Depois, fechem o computador.', 5.95, 0.95, 28);
  s.addNotes('5 min. O git pull recusado por causa do ordens.json quer dizer que alguém executou o programa em casa e ele gravou de novo. Se era só teste: git restore ordens.json. As duplas que não têm a Parte D da Aula 11 (try e catch) fazem isso no lugar do jogo, com a AT07 daquela aula, e voltam para a demonstração. Dupla sem projeto: PontoDePartida_Aula11.');

  // ===== E2 (5 a 13)
  const QA = 'Quantos arquivos mudam?';
  pres.addSection({ title: QA });
  aberturaAtividade(QA, { n: 1, titulo: 'Quantos arquivos mudam?', formato: 'AT01 · jogo, em dupla, no papel · 10 min', icone: 'FaCubes',
    ensinado: ['Prever o que uma novidade muda', 'Dizer o arquivo antes de abrir', 'Comparar dois jeitos de dividir'], ferramenta: ['Papel e lápis', 'Computador fechado', 'Caderno, AT01'],
    esperado: ['O nome dos arquivos, e não só a conta', 'Uma razão para cada resposta', 'Conferir com o Git depois'], conduzir: 'quem escreveu só um número ouve: “quais?”. Não corrija antes da hora.',
    notas: 'E2 · 18 min · slides 5 a 13: jogo 10, demonstração 8. AT01: projeto 1, jogo 6, conferência 3. Gameficação (MSEP p. 123): o objetivo é um só, prever o que muda. É o ensaio da Parte A da prova. NÃO entregue ainda o Material Teórico nem o Exemplo_ChegouONinja: a resposta está neles.' });

  s = novo('CONTEUDO', QA);
  s.addText('O projeto do time', { placeholder: 'title' });
  tabela(s, [['Arquivo', 'O que tem dentro'],
    ['Program.cs', 'cria os quatro, põe na lista e manda todos atacarem'],
    ['Personagem.cs', 'a base: Nome, Vida (começa em 100) e o Atacar, abstract'],
    ['Guerreiro.cs', 'o ataque dele'],
    ['Mago.cs', 'o ataque dele, que gasta mana'],
    ['Arqueiro.cs', 'o ataque dele, que gasta flechas'],
    ['Curandeiro.cs', 'o ataque dele']], 0.6, 1.4, 12.1, [3.7, 8.4], { tam: 22, rowH: 0.62, monoCol: 0 });
  destaqueFinal(s, 'Seis arquivos. A cada semana, o jogo muda alguma coisa.', 5.95, 0.95, 28);
  s.addNotes('1 min. É o time da Aula 9. Leia a lista em voz alta. A turma tem a mesma lista no caderno.');

  s = novo('ATIVIDADE', QA);
  s.addText('Cinco novidades', { placeholder: 'title' });
  linhas(s, 1.35, 0.82, 0.94, [['Mais um mago', 'Entra o Theo no time', C.accent1], ['Golpe mais forte', 'O guerreiro passa a dar 40 de dano', C.accent1], ['Mais vida', 'Todo mundo começa com 120', C.accent1], ['Um tipo novo', 'Chega o ninja, com bombas de fumaça', C.accent2], ['O projeto antigo', 'O ninja chega àquele que tem if (Tipo == "guerreiro")', C.accent4]], { tam: 21, tamT: 23, wT: 3.4 });
  destaqueFinal(s, 'Que arquivos vocês abrem? Escrevam os nomes.', 6.15, 0.8, 30);
  s.addNotes('6 min, sem computador. Passe pelas mesas. Quem escreveu só "2" ouve: "quais?". RESPOSTAS (não projetar): 1. Program.cs; 2. Guerreiro.cs; 3. Personagem.cs; 4. Ninja.cs, novo, e Program.cs; 5. Personagem.cs, em todos os métodos que têm a fila, e Program.cs.');

  s = novo('CONTEUDO', QA);
  s.addText('As três primeiras', { placeholder: 'title' });
  tabela(s, [['A novidade', 'O que muda', 'Quantos', 'Por quê'],
    ['Mais um mago', 'Program.cs', '1', 'o molde é o mesmo; saiu mais uma peça'],
    ['Golpe mais forte', 'Guerreiro.cs', '1', 'o golpe é só dele'],
    ['Mais vida', 'Personagem.cs', '1', 'o 100 está escrito num lugar só: a base']], 0.6, 1.45, 12.1, [2.8, 2.9, 1.5, 4.9], { tam: 21, rowH: 0.82, monoCol: 1, negritoCol0: true });
  destaqueFinal(s, 'E a quarta? Quem escreveu só um arquivo?', 5.35, 1.2, 33);
  s.addNotes('1 min. Uma linha por vez, com a turma dizendo antes. O erro mais comum na primeira é "Mago.cs": o molde mudou, ou saiu mais uma peça dele? Na terceira, muita gente escreve "os quatro": onde está escrito o 100? Quantas vezes?');

  s = novo('CONTEUDO', QA);
  s.addText('Chegou o ninja', { placeholder: 'title' });
  await imagem(s, AI('chegou_um_tipo_novo.png'), 0.6, 1.2, 12.1, 4.75, 'À esquerda, a fila de if: um arquivo que muda em todos os métodos. À direita, Ninja.cs novo e Program.cs com duas linhas, e os outros fechados com cadeado', { moldura: false });
  destaqueFinal(s, 'Os dois lados mudam dois arquivos. Então é igual?', 6.1, 0.8, 29);
  s.addNotes('2 min. RESPOSTA (não projetar): não é igual. À esquerda, o arquivo que muda já funcionava, e todos dependem dele: um erro ali estraga o guerreiro e o mago. À direita, um arquivo é novo, e o outro só ganhou duas linhas. Depois deste slide, entregue o Material Teórico e o Exemplo_ChegouONinja.');

  s = novo('CONTEUDO', QA);
  s.addText('Ao vivo: a classe Ninja', { placeholder: 'title' });
  const ni = ninja.findIndex((l) => l.startsWith('public class Ninja'));
  codigo(s, ninja.slice(ni, ninja.indexOf('}', ni) + 1), 0.6, 1.25, 7.6, 4.65, 14, 'middle');
  tresCartoes(s, 8.45, 4.25, 1.3, 1.56, 1.42, [['É um', 'personagem: herda', 'FaUserNinja', C.accent1], ['Só dele', 'as bombas de fumaça', 'FaBomb', C.accent2], ['Responde', 'com override', 'FaComment', C.accent3]], 19);
  destaqueFinal(s, 'Quem está cobrando o método Atacar?', 6.05, 0.85, 30);
  s.addNotes('Demonstração, 3 min, no Demonstracao_TodosAtacam. Crie o arquivo na pasta Personagens. Escreva só ": Personagem" e PARE: aparece o CS0534, porque falta o Atacar. Leia em voz alta. RESPOSTA (não projetar): a base, com o abstract. Depois, complete a classe.');

  s = novo('CONTEUDO', QA);
  s.addText('Duas linhas no programa', { placeholder: 'title' });
  codigo(s, ['Ninja kai = new Ninja("Kai");', 'grupo.Add(kai);'], 0.6, 1.35, 12.1, 1.15, 21, 'middle');
  consoleTela(s, TELA('Exemplo_ChegouONinja').slice(0, 6), 0.6, 2.7, 12.1, 2.7, 20);
  destaqueFinal(s, 'E o foreach, mudou?', 5.65, 1.15, 38);
  s.addNotes('2 min. Tela real. Execute. RESPOSTA (não projetar): não. Ele só pede "ataque"; quem sabe atacar é cada classe. Esta é a pergunta 1 da parte individual da prova, com a inspeção no lugar do ataque: não conte isso à turma.');

  s = novo('CONTEUDO', QA);
  s.addText('O Git conta o que mudou', { placeholder: 'title' });
  terminal(s, ['> git status --short'].concat(passoGit('Docente', 'git status --short')), 0.6, 1.4, 12.1, 1.75, 24);
  tresAoLado(s, 3.45, 1.7, [['M', 'já existia e mudou', 'FaPencilAlt', C.accent2], ['??', 'é novo', 'FaPlus', C.accent3], ['Não aparece', 'está igual', 'FaLock', C.accent1]], 22);
  destaqueFinal(s, 'Cadê o guerreiro?', 5.45, 1.2, 36);
  s.addNotes('2 min. Resposta real do Git. É o git status de sempre, em uma linha por arquivo; digite ANTES do git add. RESPOSTA (não projetar): não aparece, porque ninguém mexeu nele. O silêncio também informa. Os alunos copiam as duas linhas no caderno. Na prova, este comando mostra que nenhuma classe antiga mudou.');

  s = novo('CONTEUDO', QA);
  s.addText('Quatro perguntas para um tipo novo', { placeholder: 'title' });
  linhas(s, 1.4, 0.95, 1.1, [['É um?', 'Se é, herda. Se não é, procure outra ligação', C.accent1], ['O que já vem?', 'Os dados e a promessa que estão na base', C.accent2], ['O que é só dele?', 'O dado e a regra que os outros não têm', C.accent3], ['Como responde?', 'O override do método que a base prometeu', C.accent4]], { tam: 23, tamT: 24, wT: 3.5 });
  destaqueFinal(s, 'Depois: criar e pôr na lista.', 6.0, 0.9, 32);
  s.addNotes('1 min. É o roteiro da Parte A da prova. Está também no Material Teórico, seção 3. Pergunte: "drone que filma o treino é um personagem?". Não: ele não herda.');

  // ===== E3 (14 a 21)
  const PR = 'Prova prática da SA2';
  pres.addSection({ title: PR });
  aberturaAtividade(PR, { n: 2, titulo: 'Prova prática da SA2', formato: 'AT02 · em dupla, com uma parte individual · 55 min', icone: 'FaClipboardCheck', avaliacao: true,
    ensinado: ['Incluir um tipo sem mudar o resto', 'Ligar código, arquivo e diagrama', 'Explicar o que a dupla fez'], ferramenta: ['O repositório da dupla', 'O cartão, X ou Y', 'Visual Studio, draw.io, Terminal'],
    esperado: ['O equipamento novo na tela', 'Três versões no GitHub', 'Uma explicação de cada pessoa'], conduzir: 'diga só o que apareceu, sem a causa. A correção é da dupla, até o fim do tempo.',
    notas: 'E3 · 60 min · slides 14 a 21: orientação 5, prova 55. Prova prática (MSEP p. 128). Vizinhos recebem cartões diferentes. Entregue só agora as folhas (páginas 4 a 9 do caderno, com uma página 9 a mais) e os cartões. Critérios, seções 3 a 6.' });

  s = novo('ATIVIDADE', PR);
  s.addText('A prova em quatro partes', { placeholder: 'title' });
  await imagem(s, AI('prova_em_partes.png'), 0.6, 1.35, 12.1, 4.3, 'Parte A, o equipamento, 20 minutos, digita a Pessoa 2; B, a ordem 111, 13 minutos, digita a Pessoa 1; C, o diagrama, 14 minutos, desenha a Pessoa 2; D, a explicação, 8 minutos, cada um a sua', { moldura: false });
  destaqueFinal(s, 'Decidam agora: quem é a Pessoa 1 e quem é a Pessoa 2?', 5.9, 0.95, 28);
  s.addNotes('1 min. 20 + 13 + 14 + 8 = 55 min. Quem não digita trabalha igual: lê o cartão, confere e pergunta. Trio: a terceira pessoa faz a Parte C. Pessoa sem dupla hoje: faz A, B e D, e a C até onde der.');

  s = novo('ATIVIDADE', PR);
  s.addText('O que pode e o que não pode', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.4, 1.12, 0.98, [['Pode', 'o projeto de vocês e os cadernos', 'FaCheck', C.accent3], ['Pode', 'os materiais, os exemplos e os guias', 'FaCheck', C.accent3], ['Pode', 'corrigir até o fim do tempo', 'FaCheck', C.accent3]], 19);
  tresCartoes(s, 6.8, 5.9, 1.4, 1.12, 0.98, [['Não pode', 'perguntar a outra dupla', 'FaTimes', C.accent4], ['Não pode', 'pedir a um assistente de IA', 'FaTimes', C.accent4], ['Pode, e deve', 'conversar baixo com a sua dupla', 'FaComments', C.accent1]], 19);
  destaqueFinal(s, 'O docente passa uma vez e pergunta a cada um sobre a parte que o outro digitou.', 5.05, 1.0, 25);
  destaqueFinal(s, 'Então acompanhem tudo, o tempo todo.', 6.25, 0.65, 24);
  s.addNotes('1 min. Diga: "se um teste falhar, eu digo qual, e vocês podem corrigir". Ninguém recebe menção hoje: a devolutiva individual é na Aula 13.');

  s = novo('ATIVIDADE', PR);
  s.addText('Os cinco critérios', { placeholder: 'title' });
  linhas(s, 1.35, 0.88, 1.0, [['CR01 · Tipo novo', 'O equipamento entra sem mudar as classes que já existiam', C.accent1], ['CR02 · Arquivo', 'As ordens voltam iguais. O arquivo com erro não derruba o programa', C.accent2], ['CR03 · Diagrama', 'Herança, agregação e composição, iguais ao código', C.accent3], ['CR04 · Código limpo', 'Sem repetição, sem if por tipo, com nomes que explicam', C.accent1], ['CR05 · Dupla', 'Ouve, divide e resolve as divergências com respeito', C.accent2]], { tam: 20, tamT: 21, wT: 3.6 });
  destaqueFinal(s, 'O programa é da dupla. O critério é de cada um.', 6.4, 0.6, 26);
  s.addNotes('1 min. São os critérios da BE-SA2, seção 14, em palavras curtas; o texto oficial está na primeira folha da prova. O CR05 junta o que você anotou desde a Aula 7: não depende só de hoje.');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte C: pegar as peças', { placeholder: 'title' });
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'tela_01_escolher_pecas.png'), 0.6, 1.3, 7.9, 3.75, 'O arquivo AT02_Pecas_v5 aberto no draw.io, com a peça escolhida e copiada');
  passos(s, ['Abram o AT02_Pecas_v5', 'Desenhem um retângulo em volta das duas caixas', 'Ctrl + C'], 8.75, 1.35, 3.95, 1.12, 1.26, 18);
  destaqueFinal(s, 'As classes da Aula 11 já vêm prontas. O equipamento, não.', 5.35, 0.95, 28);
  frase(s, 'As ligações soltas também estão lá. Só duas servem.', 6.4);
  s.addNotes('20 segundos. Tela real do draw.io. O equipamento novo a dupla preenche: traz a caixa NomeDaClasse, do mesmo jeito, e escreve os dados e os métodos, com + ou -. As três ligações soltas são herança, agregação e composição; a dupla escolhe duas, pelo código.');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte C: colar e afastar', { placeholder: 'title' });
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'tela_02_colar.png'), 0.6, 1.25, 6.0, 3.8, 'As peças coladas por cima do diagrama: 1, diminuir o zoom; 2, segurar pelo nome e arrastar');
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'tela_03_afastar.png'), 6.75, 1.25, 6.0, 3.8, 'As peças depois de arrastadas para um lugar vazio, à direita do diagrama');
  destaqueFinal(s, 'Colou por cima? É assim mesmo. Não clique em outro lugar: arraste.', 5.3, 0.95, 27);
  frase(s, 'Clicou fora e soltou? Ctrl + Z e cole de novo.', 6.4, C.accent4);
  s.addNotes('20 segundos. Telas reais. As peças chegam selecionadas, por cima das outras. Segurar pelo nome da caixa e arrastar para o vazio. São 40 segundos, nos dois slides, que poupam 5 minutos na Parte C.');

  s = novo('ATIVIDADE', PR);
  s.addText('Prova em andamento', { placeholder: 'title' });
  tabela(s, [['Parte', 'O que fazer', 'Quem digita', 'Até', 'A mensagem do commit'],
    ['A', 'O equipamento', 'Pessoa 2', '20 min', 'Equipamento surpresa na oficina'],
    ['B', 'A ordem 111', 'Pessoa 1', '33 min', 'Ordem 111 no arquivo'],
    ['C', 'O diagrama', 'Pessoa 2', '47 min', 'Versão entregue da SA2'],
    ['D', 'A explicação', 'Cada um a sua', '55 min', '']], 0.6, 1.4, 12.1, [1.0, 2.8, 2.4, 1.4, 4.5], { tam: 20, rowH: 0.8, negritoCol0: true });
  destaqueFinal(s, 'Trocou de pessoa? Quem fez envia. Quem entra puxa.', 5.75, 1.0, 31);
  s.addNotes('Deixe na tela e avise em voz alta aos 20 e aos 33 min: "troca de teclado". ROTA: 0 a 12, só observe (CR05) e indique a AT07 a quem não começou aos 8; 12 a 47, cerca de 3 min por dupla: a tela, o git status e uma pergunta a cada pessoa sobre a parte da OUTRA; 47 a 55, silêncio. Resultados esperados: X, 390 min de trabalho que falta; Y, 375.');

  s = novo('ATIVIDADE', PR);
  s.addText('Parte D: agora, sozinho', { placeholder: 'title' });
  emLinha(s, 1.45, 3.1, [['Individual', 'cada um na sua folha, em silêncio', 'FaUser', C.accent1], ['Com as suas palavras', 'conte como se fosse para um colega que faltou', 'FaPencilAlt', C.accent2], ['Três perguntas', 'uma resposta curta em cada', 'FaListOl', C.accent3]], { tam: 21, tamT: 24 });
  destaqueFinal(s, 'Pode olhar o código. Não pode olhar a folha do lado.', 4.85, 1.0, 30);
  frase(s, 'Prefere explicar falando? Levante a mão.', 6.15, C.accent2, 25);
  s.addNotes('8 min. Avise dois minutos antes. Quem não terminou a Parte C para e responde do mesmo jeito. Quem escreve com dificuldade responde falando, baixinho, para você. RESPOSTAS nos Critérios, seção 3, e no Gabarito, seção 2. No fim, recolha as folhas e os cartões.');

  // ===== E4 (22 a 26)
  const DM = 'Dois minutos de oficina';
  pres.addSection({ title: DM });
  aberturaAtividade(DM, { n: 3, titulo: 'Dois minutos de oficina', formato: 'AT03 · em dupla, para a turma · 28 min', icone: 'FaMicrophone',
    ensinado: ['Mostrar um resultado em pouco tempo', 'Provar o que se diz', 'Ouvir com atenção'], ferramenta: ['O projeto da dupla, aberto', 'O Terminal, com o git log', 'Caderno, AT03'],
    esperado: ['As duas pessoas falam', 'O programa aberto, e não o código', 'Um fato anotado sobre três duplas'], conduzir: 'cronômetro na tela. Aos dois minutos, palmas, mesmo no meio da frase.',
    notas: 'E4 · 28 min · slides 22 a 26: preparar 4, apresentar 24 (até 12 duplas). Mais de 12 duplas: duas rodas ao mesmo tempo. A apresentação não vale nota: é evidência do CR05. Preencha a ficha dos Critérios, seção 10.' });

  s = novo('CONTEUDO', DM);
  s.addText('Mostre, prove, conte', { placeholder: 'title' });
  await imagem(s, AI('dois_minutos.png'), 0.6, 1.35, 12.1, 4.3, 'Mostre, 40 segundos: o programa aberto. Prove, 40 segundos: que arquivo é novo. Conte, 40 segundos: uma divergência e como resolveram', { moldura: false });
  destaqueFinal(s, 'Quem não estava aqui precisa entender.', 5.9, 0.95, 30);
  s.addNotes('Leia os três cartões. "A oficina recebeu uma ponte rolante" é melhor do que "o override do método". Quem nunca discordou conta uma decisão: quem propôs, o que a outra pessoa perguntou.');

  s = novo('ATIVIDADE', DM);
  s.addText('Preparem: quatro minutos', { placeholder: 'title' });
  passos(s, ['Quem fala o quê? As duas pessoas falam', 'Escrevam só o começo de cada frase', 'Deixem o programa aberto na inspeção', 'Ensaiem uma vez, baixinho'], 0.6, 1.45, 7.2, 0.92, 1.08, 22);
  tresCartoes(s, 8.05, 4.65, 1.45, 1.43, 1.3, [['“Chegou na oficina...”', 'mostre', 'FaDesktop', C.accent1], ['“O único que mudou foi...”', 'prove', 'FaCheckDouble', C.accent3], ['“A gente discordou quando...”', 'conte', 'FaComments', C.accent2]], 18);
  destaqueFinal(s, 'Quem escreve o texto inteiro acaba lendo.', 6.0, 0.9, 29);
  s.addNotes('4 min. Se for usar o seu computador para executar, faça agora o git clone dos repositórios. Quem trava para falar em público pode mostrar a tela enquanto a outra pessoa fala, ou apresentar só para você.');

  s = novo('ATIVIDADE', DM);
  s.addText('Quem ouve também trabalha', { placeholder: 'title' });
  tabela(s, [['Elogio que não ajuda', 'Fato que ajuda'], ['“Foi legal”', '“Mostraram o arquivo novo antes de eu perguntar”'], ['“Vocês são bons”', '“Testaram as duas ideias antes de decidir”'], ['“Ficou bonito”', '“O diagrama tem o equipamento novo, com a seta certa”']], 0.6, 1.45, 12.1, [4.1, 8.0], { tam: 22, rowH: 0.85 });
  destaqueFinal(s, 'Anotem uma coisa boa de três duplas. Um fato.', 5.2, 1.0, 31);
  frase(s, 'Depois, a folha volta para quem apresentou.', 6.4);
  s.addNotes('30 segundos. Mostre a diferença: o elogio fala da pessoa; o fato, do que ela fez. É o mesmo cuidado da avaliação da dupla, daqui a pouco. Educação para o Trabalho: Leitura e Comunicação (PC p. 28).');

  s = novo('ATIVIDADE', DM);
  s.addText('Agora é com vocês', { placeholder: 'title' });
  tresAoLado(s, 1.5, 2.3, [['Mostre', 'o equipamento novo na tela', 'FaDesktop', C.accent1], ['Prove', 'que arquivo é novo e quais não mudaram', 'FaCheckDouble', C.accent3], ['Conte', 'uma divergência e como resolveram', 'FaComments', C.accent2]], 23);
  destaqueFinal(s, 'Dois minutos. As duas pessoas falam.', 4.25, 1.3, 40);
  destaqueFinal(s, 'A próxima dupla já se prepara.', 5.95, 0.85, 27);
  s.addNotes('24 min, 2 por dupla. Deixe na tela com o cronômetro. Comece por quem se voluntariar. Na terceira fala, anote as palavras: "a gente resolveu" ou "eu deixei para lá" dizem muito sobre o CR05. Se alguém expuser a outra pessoa, corte com calma: "conte o que vocês combinaram depois".');

  s = novo('ESCURO', DM);
  secao(s, 'Intervalo', 'Quinze minutos. A prova acabou.', 'FaCoffee', 'Intervalo de 15 min, fora da carga horária. Separe os roteiros individuais, as folhas da autoavaliação e só as partes marcadas da recuperação. Entregue às duplas as anotações dos colegas.');

  // ===== E5 (28 a 36)
  const FA = 'O que ficou aberto';
  pres.addSection({ title: FA });
  s = novo('ATIVIDADE', FA);
  s.addText('O que eu sei, e como a gente trabalhou', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.45, 1.2, 1.05, [['O que eu sei fazer', 'oito frases da SA2 e a linha do código que prova', 'FaTasks', C.accent1], ['O meu lado da dupla', 'eu ouvi? Eu dividi? O que eu fiz quando discordei?', 'FaUser', C.accent2], ['A outra pessoa', 'conte o que ela fez, e não o que ela é', 'FaUserFriends', C.accent3]], 22);
  destaqueFinal(s, 'Dez minutos, em silêncio. Só o docente lê. Não vale nota.', 5.25, 0.95, 28);
  frase(s, 'Prefere contar pessoalmente? Há um lugar para marcar isso.', 6.4);
  s.addNotes('E5 · 77 min · slides 28 a 36: autoavaliação 10, quem faz o quê 5, atividades 62. Folha Autoavaliacao_SA2 (MSEP p. 129). Diga duas vezes que ninguém mostra a folha ao colega. ENQUANTO ELES ESCREVEM: leia a Parte D de quem ficou em dúvida e marque os roteiros. O que você ainda não sabe fica para a Aula 13.');

  aberturaAtividade(FA, { n: 4, titulo: 'O meu roteiro', formato: 'AT04 · individual, com o docente · 62 min', icone: 'FaRedo',
    ensinado: ['Voltar a uma ideia que faltou', 'Refazer com outro tema', 'Explicar o que mudou'], ferramenta: ['O roteiro individual', 'A loja de jogos ou o clube do bairro', 'Visual Studio ou draw.io'],
    esperado: ['Uma parte refeita', 'Uma explicação de um minuto', 'O que falta, com data combinada'], conduzir: 'entregue os roteiros em mãos, sem ler nomes. Atenda por critério, em grupos pequenos.',
    notas: 'Recuperação dos critérios em aberto das SAs 1 e 2 (BE-SA2, seção 18; MSEP p. 157). Primeiro os da SA1, que são a base. Nos 12 primeiros minutos, 5 com cada grupo; até o 45, circule só entre quem recupera; no fim, ouça as explicações, uma por uma. Uma parte bem feita vale mais do que três pela metade.' });

  s = novo('ATIVIDADE', FA);
  s.addText('Um critério de cada vez', { placeholder: 'title' });
  await imagem(s, AI('caminho_da_recuperacao.png'), 0.6, 1.4, 12.1, 3.8, 'Ache o critério aberto; releia só a parte indicada; refaça em outro tema; explique o que mudou', { moldura: false });
  destaqueFinal(s, 'No jogo, você volta à fase que perdeu. E não ao começo.', 5.6, 1.1, 31);
  s.addNotes('Uma frase para a turma inteira: "todo mundo tem trabalho agora, e ninguém tem o mesmo". Recuperar é mostrar que agora sabe: o resultado novo vale no lugar do antigo. As datas do que não couber hoje dependem da escola (PEN-04): não prometa.');

  s = novo('ATIVIDADE', FA);
  s.addText('Dez minutos que rendem', { placeholder: 'title' });
  linhas(s, 1.4, 1.0, 1.16, [['Leia', 'só a seção que o roteiro indica', C.accent1], ['Feche', 'o material. Escreva com as suas palavras', C.accent2], ['Travou?', 'É aí que falta estudar. Abra e leia de novo', C.accent4], ['Pergunte', 'diga o que já tentou e o que apareceu', C.accent3]], { tam: 23, tamT: 26, wT: 2.6 });
  destaqueFinal(s, 'Reler sem fechar engana: parece que a gente já sabe.', 6.1, 0.85, 28);
  s.addNotes('Para quem recupera. A autoexplicação já apareceu nas aulas anteriores. No atendimento, uma pergunta por vez: "26 na piscina e 12 na quadra querem dizer a mesma coisa?"; "quem monta o objeto?"; "onde está o new?"; "quantas vezes essa conta aparece?".');

  aberturaAtividade(FA, { n: 5, titulo: 'A vitrine do projeto', formato: 'AT05 · individual ou em dupla · 35 min', icone: 'FaStore',
    ensinado: ['Contar o projeto a quem não programa', 'Pôr o diagrama na página', 'Cuidar do que se publica'], ferramenta: ['AT05_Modelo_README', 'Visual Studio', 'A página do repositório no GitHub'],
    esperado: ['Cinco perguntas respondidas', 'O diagrama aparecendo no site', 'Um comentário de outra dupla'], conduzir: 'esta turma trabalha sozinha. A sua atenção é de quem recupera.',
    notas: 'Para quem não tem critério aberto. Não muda nenhum critério: é trabalho de verdade, e deixa você livre para a recuperação. O teste da porta: "leia a primeira frase para alguém que passou no corredor. Entendeu?". Guia do Visual Studio, seção 22.' });

  s = novo('ATIVIDADE', FA);
  s.addText('Cinco perguntas que o README responde', { placeholder: 'title' });
  linhas(s, 1.35, 0.85, 0.97, [['O que é?', 'Uma frase, para quem não programa', C.accent1], ['O que faz?', 'Três ou quatro linhas, com verbos', C.accent2], ['Como executo?', 'Os passos, um embaixo do outro', C.accent3], ['Como é por dentro?', 'O diagrama de classes', C.accent1], ['Quem fez?', 'O primeiro nome de cada pessoa', C.accent2]], { tam: 22, tamT: 23, wT: 3.6 });
  destaqueFinal(s, 'Em um minuto, a pessoa sabe se quer ficar.', 6.25, 0.75, 28);
  s.addNotes('Vocês já escreveram um README na SA3 de Lógica. A diferença: agora há um diagrama e um projeto maior. Proibido na primeira frase: "classe", "herança", "polimorfismo".');

  s = novo('ATIVIDADE', FA);
  s.addText('A linha do diagrama', { placeholder: 'title' });
  codigo(s, ['![Diagrama de classes da oficina](Diagramas/Diagrama_de_Classes.png)'], 0.6, 1.4, 12.1, 0.95, 18.5, 'middle');
  tresAoLado(s, 2.65, 1.75, [['Colchetes', 'o que dizer a quem não vê a imagem', 'FaCommentDots', C.accent1], ['Parênteses', 'o caminho, a partir do README', 'FaFolderOpen', C.accent3], ['Não apareceu?', 'maiúscula e minúscula contam', 'FaSearch', C.accent2]], 20);
  destaqueFinal(s, 'Nunca no README: telefone, endereço, senha.', 4.75, 1.0, 32);
  frase(s, 'Terminou? Troque com outra dupla: o que faltou?', 6.1, C.accent2, 25);
  s.addNotes('O README é a parte mais lida do projeto: fica no repositório para quem tiver acesso. Quem lê a página de outra dupla responde: o que o programa faz? O que faltou? A mensagem do commit é "README da oficina".');

  s = novo('ATIVIDADE', FA);
  s.addText('Sobrou tempo? O painel da oficina', { placeholder: 'title' });
  consoleTela(s, TELA('AT06_PainelDaOficina'), 0.6, 1.35, 12.1, 0.8, 20);
  tresAoLado(s, 2.5, 1.85, [['Outro programa', 'ele só recebe o ordens.json', 'FaDesktop', C.accent1], ['Três perguntas', 'quantas, quantas pendentes, quantos minutos', 'FaFilter', C.accent3], ['painel.json', 'a resposta vai para outro arquivo', 'FaSave', C.accent2]], 20);
  destaqueFinal(s, 'A gerência quer três números na parede.', 4.7, 1.0, 32);
  frase(s, 'E se o painel estivesse em outra cidade?', 6.05, C.accent2, 26);
  s.addNotes('AT06, complementar, 25 min. Projeto AT06_PainelDaOficina: entregue só agora, porque o arquivo dele traz a ordem 111 de um dos cartões. RESPOSTAS (não projetar): Where, Count e Sum com um tipo anônimo; o desafio é o PorTecnico, com GroupBy. A pergunta final é o gancho da Aula 13.');

  s = novo('ATIVIDADE', FA);
  s.addText('Cada um no seu trabalho', { placeholder: 'title' });
  tabela(s, [['Se você...', 'Faça', 'Com o quê'], ['tem critério aberto', 'AT04: ache, releia, refaça, explique', 'o seu roteiro'], ['não terminou a prova', 'termine a parte que falta', 'as folhas da prova'], ['não tem nada aberto', 'AT05: a vitrine do projeto', 'o modelo do README'], ['terminou a AT05', 'AT06: o painel da oficina', 'AT06_PainelDaOficina']], 0.6, 1.45, 12.1, [3.8, 4.9, 3.4], { tam: 21, rowH: 0.78, negritoCol0: true });
  destaqueFinal(s, 'Terminou uma parte do roteiro? Chame: é hora de explicar.', 5.75, 1.0, 29);
  s.addNotes('Deixe na tela durante os 62 minutos. A conversa que fecha um critério: a pessoa executa ou mostra; explica com as palavras dela; responde à pergunta da parte. Conseguiu? "Agora atende", com a data. Avise aos 45 min: "última parte, comecem a preparar a explicação".');

  // ===== E6 (37 a 49)
  const CO = 'Correção e fechamento do semestre';
  pres.addSection({ title: CO });
  s = novo('CONTEUDO', CO);
  s.addText('O equipamento: a ponte rolante', { placeholder: 'title' });
  const pi = ponte.findIndex((l) => l.startsWith('public class')), pf = ponte.findIndex((l) => l.includes('public void RegistrarCarga'));
  codigo(s, ponte.slice(pi, pf - 1).map((l) => l.replace(/ {3}\/\/ em kg: o que a balança consegue medir/, '   // em kg')).flatMap((l) => (l.includes('throw new') ? l.replace('ArgumentException(', 'ArgumentException(\n                ').split('\n') : [l])), 0.6, 1.2, 12.1, 4.75, 14, 'middle');
  destaqueFinal(s, 'O que este código tem igual ao do torno?', 6.1, 0.8, 30);
  s.addNotes('E6 · 30 min · slides 37 a 49: correção 12, semestre 5, devolutiva 4, SA3 3, fechar 4, sair 2. Abra o Turno_X. RESPOSTA: herda de Equipamento, entrega nome e ano à base, recusa no construtor e tem um dado só dela. O número da regra tem nome: CargaMaxima.');

  s = novo('CONTEUDO', CO);
  s.addText('A resposta dela', { placeholder: 'title' });
  codigo(s, metodo(ponte, 'public override string Inspecionar'), 0.6, 1.2, 12.1, 3.9, 14, 'middle');
  consoleTela(s, so(TELA('Turno_X', 'com a 111'), 'PONTE-01    Dentro', 'PONTE-02    ACIMA'), 0.6, 5.2, 12.1, 0.9, 17);
  destaqueFinal(s, '5000 de 5000. Passou do limite?', 6.2, 0.75, 28);
  s.addNotes('Tela real. RESPOSTA: não passou. Igual ao limite ainda está dentro: por isso é > e não >=. Os outros métodos, RegistrarCarga com a recusa, estão no arquivo.');

  s = novo('CONTEUDO', CO);
  s.addText('Dois cartões, a mesma prova', { placeholder: 'title' });
  const curto = (arq) => metodo(arq, 'public override string Inspecionar').filter((l) => /if \(|return/.test(l)).map((l) => l.trim());
  rotulo(s, 'Cartão X', 0.6, 1.25, 12.1, C.accent1);
  codigo(s, curto(ponte), 0.6, 1.7, 12.1, 1.35, 16, 'middle');
  rotulo(s, 'Cartão Y', 0.6, 3.2, 12.1, C.accent3);
  codigo(s, curto(serra), 0.6, 3.65, 12.1, 1.35, 16, 'middle');
  destaqueFinal(s, 'Muda a medida. O lugar de cada coisa é o mesmo.', 5.3, 1.0, 31);
  frase(s, 'Por que esse if não é uma “fila de if”?', 6.45);
  s.addNotes('RESPOSTA: ele pergunta pela medida, e não pelo tipo. "Passou do limite?" é uma regra; "você é um torno?" é uma fila. As chaves e o else foram tirados do slide para caber; estão no Turno_X e no Turno_Y.');

  s = novo('CONTEUDO', CO);
  s.addText('Um sinal a mais', { placeholder: 'title' });
  codigo(s, ['if (UltimaCarga >= LimiteDeCarga)'], 0.6, 1.4, 12.1, 0.95, 24, 'middle');
  consoleTela(s, so(TELA('erro_maior_ou_igual', 'com a 111'), 'PONTE-01    ACIMA', 'PONTE-02    ACIMA'), 0.6, 2.6, 12.1, 1.15, 20);
  destaqueFinal(s, 'O programa não reclama. Quem percebe?', 4.05, 1.2, 36);
  destaqueFinal(s, 'Teste sempre o valor que é igual ao limite.', 5.6, 0.95, 28);
  s.addNotes('Ao vivo: troque > por >= no Turno_X e execute. A PONTE-01 fica acima do limite sem estar. RESPOSTA: só quem conferiu o cartão. É por isso que o primeiro equipamento veio com a medida igual ao limite. Desfaça com Ctrl + Z.');

  s = novo('CONTEUDO', CO);
  s.addText('O equipamento que não entrou na lista', { placeholder: 'title' });
  codigo(s, ['PonteRolante ponte02 = new PonteRolante("PONTE-02", 3200, 2022);', 'ponte02.RegistrarCarga(3500);', '// faltou: equipamentos.Add(ponte02);'], 0.6, 1.35, 12.1, 1.55, 18, 'middle');
  consoleTela(s, DADOS.programas.erro_esqueceu_o_add.execucoes[0].erro[0].replace('Unhandled exception. System.', '').split(': '), 0.6, 3.1, 12.1, 1.15, 20);
  destaqueFinal(s, 'A mensagem nem fala da ponte. Quem procurou por ela?', 4.55, 1.1, 32);
  destaqueFinal(s, 'Leia o nome do método onde o programa parou.', 6.0, 0.85, 27);
  s.addNotes('Ao vivo: apague a linha do Add e execute. RESPOSTA: a ordem 111. O Carregar procura, com First, o equipamento chamado PONTE-02, e ele não está na lista. A mesma mensagem aparece quando o nome no arquivo está escrito diferente. Desfaça e feche SEM SALVAR.');

  s = novo('CONTEUDO', CO);
  s.addText('O diagrama, versão 5', { placeholder: 'title' });
  await imagem(s, G('drawio', 'AT02_Oficina_v5_X.png'), 0.6, 1.15, 8.1, 5.0, 'O diagrama da oficina com a PonteRolante, a OrdemGravada e a ArquivoDeOrdens, e todas as ligações');
  tresCartoes(s, 8.95, 3.75, 1.15, 1.7, 1.58, [['Triângulo', 'quem é um equipamento?', 'FaSitemap', C.accent2], ['Losango vazio', 'quem recebe o que já existe?', 'FaUsers', C.accent1], ['Losango cheio', 'quem cria as suas partes?', 'FaPuzzlePiece', C.accent3]], 19);
  destaqueFinal(s, 'Ache as três peças novas.', 6.25, 0.72, 27);
  s.addNotes('Cartão X; o Y só troca o nome e os dados da classe nova. RESPOSTA: PonteRolante, embaixo, com herança; OrdemGravada e ArquivoDeOrdens, na direita. Entre a OrdemGravada e o Servico, losango vazio: ela recebe a lista de serviços pronta no construtor.');

  s = novo('CONTEUDO', CO);
  s.addText('Os sinais, um por um', { placeholder: 'title' });
  await imagem(s, AI('seis_sinais.png'), 0.6, 1.2, 12.1, 4.75, 'Herança, contrato, associação, agregação, composição e uso, cada um com o seu desenho e um exemplo da oficina', { moldura: false });
  destaqueFinal(s, 'Entre os losangos: quem fez o new?', 6.1, 0.8, 31);
  s.addNotes('Das três ligações soltas, sobrou a composição. Por quê? Porque a OrdemGravada não cria os serviços: recebe a lista pronta. Já a OrdemDeServico cria os seus, no AdicionarServico: cheio. A linha «usa» é só para ler; não contou na prova.');

  s = novo('CONTEUDO', CO);
  s.addText('A pergunta do foreach', { placeholder: 'title' });
  codigo(s, ['foreach (IInspecionavel item in inspecoes)', '{', '    Console.WriteLine($"{item.Nome,-12}{item.Inspecionar()}");', '}'], 0.6, 1.4, 12.1, 2.0, 19, 'middle');
  destaqueFinal(s, 'Ele não mudou. Como o equipamento novo apareceu?', 3.75, 1.2, 33);
  linhas(s, 5.25, 0.72, 0.84, [['Ele pede', '“inspecione-se”, a quem estiver na lista', C.accent1], ['Cada um responde', 'com o Inspecionar da própria classe', C.accent3]], { tam: 21, tamT: 21, wT: 3.4 });
  s.addNotes('2 min. Antes de ler as duas linhas de baixo, leia em voz alta uma resposta boa da turma, SEM DIZER DE QUEM É. A palavra polimorfismo não é obrigatória; a ideia é. Nove equipamentos e um quadro de ferramentas passam pelo mesmo laço.');

  s = novo('CONTEUDO', CO);
  s.addText('Doze aulas', { placeholder: 'title' });
  await imagem(s, AI('semestre.png'), 0.6, 1.15, 12.1, 4.95, 'As doze aulas do semestre: SA1, cadastro da oficina, aulas 1 a 6; SA2, uma oficina, muitos equipamentos, aulas 7 a 12', { moldura: false });
  destaqueFinal(s, 'Em que aula a ficha caiu para você?', 6.25, 0.72, 28);
  s.addNotes('2 min. Deixe três ou quatro pessoas falarem. Quem diz "nenhuma" também informa: anote.');

  s = novo('CONTEUDO', CO);
  s.addText('A oficina, antes e depois', { placeholder: 'title' });
  tabela(s, [['', 'Aula 1', 'Hoje'], ['Uma máquina nova', 'mexe em todos os vetores', 'é um objeto a mais'], ['Um tipo novo', 'só havia prensas', 'um arquivo novo e poucas linhas'], ['As ordens', 'somem quando fecha', 'voltam do arquivo'], ['Uma pergunta', 'ler a tela inteira', 'uma linha de consulta'], ['O trabalho', 'sozinho', 'em dupla, com histórico']], 0.6, 1.45, 12.1, [3.3, 4.2, 4.6], { tam: 21, rowH: 0.7, negritoCol0: true });
  destaqueFinal(s, 'O que você faz hoje que não fazia na Aula 1?', 6.0, 0.9, 31);
  s.addNotes('3 min. A turma completa a coluna "Hoje" antes de você ler. Três ou quatro vozes na pergunta final.');

  s = novo('CONTEUDO', CO);
  s.addText('E o resultado?', { placeholder: 'title' });
  passos(s, ['Hoje: um ponto forte da turma e um ponto a treinar', 'Na próxima aula: a sua devolutiva, por critério, em particular', 'Ficou algo aberto? O roteiro diz o quê e com que material', 'Dúvida sobre a sua avaliação? Pergunte ao docente'], 0.6, 1.45, 12.1, 0.85, 1.0, 24);
  destaqueFinal(s, 'Critério aberto não é o fim. É o próximo passo.', 5.7, 1.05, 33);
  s.addNotes('4 min. Dê a devolutiva coletiva, sem nomes. Sugestões de ponto a treinar: o valor igual ao limite; o losango pelo construtor; dizer a razão quando discorda. Não fale de nota: a menção segue o Regimento (PEN-04).');

  s = novo('ESCURO', CO);
  secao(s, 'Digitei um endereço e apertei Enter', 'O que acontece até a página aparecer? No segundo semestre, a oficina sai da tela preta.', 'FaGlobe', '3 min. Abre a SA3. "Digitei um endereço e apertei Enter. O que aconteceu até a página aparecer?" Ouça duas ou três ideias e não responda: é a Aula 13. O JSON que vocês gravaram é o mesmo formato que os programas usam para conversar pela internet.');

  s = novo('ATIVIDADE', CO);
  s.addText('Para levar, e sair', { placeholder: 'title' });
  tresCartoes(s, 0.6, 5.9, 1.45, 1.22, 1.08, [['Página de fechamento', 'quatro linhas; entregue na porta', 'FaPencilAlt', C.accent1], ['Os três commits', 'estão no site?', 'FaGithub', C.accent3], ['A sua conta', 'feche no navegador e no Windows', 'FaSignOutAlt', C.accent4]], 19);
  b.cartao(s, 6.8, 1.45, 5.9, 3.52, {});
  txt(s, [{ text: 'Diga à sua dupla:', options: { bold: true, color: C.text2, breakLine: true } }, { text: 'uma coisa que ela fez nestas seis aulas e que ajudou você.', options: { color: C.text1 } }], { x: 7.1, y: 1.45, w: 5.3, h: 3.52, fontSize: 28, valign: 'middle' });
  destaqueFinal(s, 'A SA2 está entregue. Bom descanso!', 5.35, 1.3, 38);
  s.addNotes('6 min: fechamento 4, sair 2. Recolha a página de fechamento e os roteiros. Confira se todos saíram da conta do GitHub, no navegador e no Gerenciador de Credenciais (Guia do Git, seção 27). Depois da aula: Guia do Docente, seção 6.');

  await b.salvar();
}

montar().catch((e) => { console.error(e); process.exit(1); });
