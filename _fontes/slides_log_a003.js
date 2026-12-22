// Gera a apresentação da Aula 3 de LOG (LOG-A003): Aula_003/Apresentacao.pptx
// Uso: node slides_log_a003.js
// Empresa e dados fictícios (Metalúrgica Horizonte). Telas reais do Visual Studio: telas_vs_a003.py e telas_docente_a003.py. Código: codigo_a003.py.
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_003');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a003');
const FERR = path.resolve(AULA, '..', 'Ferramentas', 'img');
fs.mkdirSync(BUILD, { recursive: true });

const THEME = {
  name: 'LOG Industrial',
  headFontFace: 'Arial',
  bodyFontFace: 'Calibri',
  colors: {
    dk1: '1B2430', lt1: 'FFFFFF', dk2: '0B3C73', lt2: 'EEF3F9',
    accent1: '0B4F9C', accent2: 'E8771E', accent3: '2E8B57', accent4: 'C0392B', accent5: '5B6B7F', accent6: 'F2B705',
    hlink: '0B4F9C', folHlink: '6B4C9A',
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE'; // 13.333 x 7.5
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = 'LOG — Aula 3: do algoritmo ao programa';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A003';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 3 — Do algoritmo ao programa · Metalúrgica Horizonte é uma empresa fictícia';
pres.defineSlideMaster({
  title: 'CONTEUDO',
  background: { color: 'FFFFFF' },
  margin: [0.5, 0.6, 0.6, 0.6],
  objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.35, w: 12.1, h: 0.85, fontSize: 30, bold: true,
      color: C.text2, valign: 'middle', margin: 0 }, text: '' } },
    { text: { text: RODAPE, options: { x: 0.6, y: 7.02, w: 10, h: 0.3, fontSize: 10, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 12.25, y: 7.02, w: 0.5, h: 0.3, fontSize: 10, color: '5B6B7F', align: 'right' },
});
pres.defineSlideMaster({
  title: 'ATIVIDADE',
  background: { color: 'EEF3F9' },
  margin: [0.5, 0.6, 0.6, 0.6],
  objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.35, w: 12.1, h: 0.85, fontSize: 30, bold: true,
      color: C.text2, valign: 'middle', margin: 0 }, text: '' } },
    { text: { text: RODAPE, options: { x: 0.6, y: 7.02, w: 10, h: 0.3, fontSize: 10, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 12.25, y: 7.02, w: 0.5, h: 0.3, fontSize: 10, color: '5B6B7F', align: 'right' },
});
pres.defineSlideMaster({
  title: 'ESCURO',
  background: { color: '0B3C73' },
  objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: 0.8, y: 2.3, w: 8.2, h: 1.9, fontSize: 44, bold: true,
      color: C.background1, valign: 'top', align: 'left', margin: 0 }, text: '' } },
    { placeholder: { options: { name: 'subtitulo', type: 'body', x: 0.8, y: 4.35, w: 8.2, h: 1.1, fontSize: 20,
      color: 'CFE0F5', valign: 'top', align: 'left', margin: 0 }, text: '' } },
  ],
});

// ---------- ícones ----------
async function icone(nome, cor = '#FFFFFF', tam = 256) {
  const Comp = fa[nome];
  if (!Comp) throw new Error('Ícone inexistente: ' + nome);
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: cor, size: tam }));
  const buf = await sharp(Buffer.from(svg)).resize(tam, tam).png().toBuffer();
  return 'image/png;base64,' + buf.toString('base64');
}
const ICONES = {};
async function carregarIcones() {
  const lista = ['FaClock', 'FaFolderOpen', 'FaMobileAlt', 'FaHandsHelping', 'FaQuestion', 'FaRobot', 'FaUtensils',
    'FaClipboardList', 'FaMapMarkedAlt', 'FaFlagCheckered', 'FaBullseye', 'FaSortNumericDown', 'FaSignInAlt',
    'FaSignOutAlt', 'FaCogs', 'FaIndustry', 'FaUsers', 'FaCheck', 'FaExclamationTriangle', 'FaCoffee', 'FaLightbulb',
    'FaPencilAlt', 'FaCalculator', 'FaLaptopCode', 'FaTools', 'FaChartLine', 'FaTractor', 'FaUserTie', 'FaTimes',
    'FaArrowRight', 'FaEyeSlash', 'FaPuzzlePiece', 'FaRandom', 'FaSearch', 'FaClipboardCheck', 'FaProjectDiagram',
    'FaSave', 'FaMousePointer', 'FaArrowDown', 'FaHandPaper', 'FaBrush', 'FaHome', 'FaFutbol', 'FaGamepad',
    'FaRunning', 'FaListOl', 'FaKeyboard', 'FaTv', 'FaMicrochip', 'FaFileAlt', 'FaBug', 'FaCode',
    'FaShapes', 'FaFlag', 'FaBook', 'FaMicrophone', 'FaLanguage', 'FaTerminal', 'FaPlay'];
  for (const n of lista) ICONES[n] = await icone(n);
}

// ---------- componentes ----------
const sombra = () => ({ type: 'outer', color: '1B2430', opacity: 0.12, blur: 6, offset: 2, angle: 90 });

function cartao(s, x, y, w, h, opt = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h, rectRadius: 0.12, fill: { color: opt.fill || C.background1 },
    line: opt.line ? { color: opt.line, width: 1.25 } : { type: 'none' },
    shadow: opt.sombra === false ? undefined : sombra(), objectName: opt.nome || 'Cartão',
  });
}

function circuloIcone(s, nome, x, y, d, cor) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: cor }, line: { type: 'none' }, objectName: 'Círculo do ícone' });
  const m = d * 0.24;
  s.addImage({ data: ICONES[nome], x: x + m, y: y + m, w: d - 2 * m, h: d - 2 * m, altText: 'Ícone ilustrativo' });
}

function selo(s, n, x, y, d, cor, corTexto) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: cor }, line: { type: 'none' }, objectName: `Selo ${n}` });
  s.addText(String(n), { x, y, w: d, h: d, align: 'center', valign: 'middle', fontSize: Math.round(d * 30), bold: true,
    color: corTexto || C.background1, margin: 0, isTextBox: true });
}

function txt(s, texto, o) {
  s.addText(texto, Object.assign({ isTextBox: true, margin: 0, valign: 'top', color: C.text1, fontSize: 16 }, o));
}

function chip(s, texto, x, y, w, cor, corTexto) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.42, rectRadius: 0.21, fill: { color: cor }, line: { type: 'none' }, objectName: 'Etiqueta' });
  txt(s, texto, { x, y, w, h: 0.42, align: 'center', valign: 'middle', fontSize: 13, bold: true, color: corTexto || C.background1 });
}

function novo(master, secao) {
  return pres.addSlide({ masterName: master, sectionTitle: secao });
}

// Slide de abertura de cada atividade: o que vai ser ensinado, ferramenta, o que esperar do aluno.
function aberturaAtividade(secao, d) {
  const s = novo('CONTEUDO', secao);
  s.addText(`Atividade ${d.n} — ${d.titulo}`, { placeholder: 'title' });
  chip(s, d.formato, 0.6, 1.38, 5.6, C.accent5);
  const cols = [
    ['FaLightbulb', 'O que vai ser ensinado', d.ensinado, C.accent1],
    [d.icone || 'FaTools', 'Ferramenta a ser utilizada', d.ferramenta, C.accent3],
    ['FaClipboardCheck', 'O que esperar do aluno', d.esperado, C.accent2],
  ];
  cols.forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 2.0, 3.85, 3.9);
    circuloIcone(s, c[0], x + 0.3, 2.25, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.25, y: 2.25, w: 2.45, h: 0.8, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[2].map((t, k) => ({ text: t, options: { bullet: true, breakLine: k < c[2].length - 1 } })),
      { x: x + 0.3, y: 3.25, w: 3.3, h: 2.55, fontSize: 15, paraSpaceAfter: 6 });
  });
  cartao(s, 0.6, 6.1, 12.1, 0.68, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Como conduzir: ', options: { bold: true, color: C.text2 } }, { text: d.conduzir }],
    { x: 0.85, y: 6.1, w: 11.6, h: 0.68, fontSize: 14, valign: 'middle' });
  s.addNotes(d.notas);
  return s;
}

// ---------- imagens ----------
async function recorte(origem, nome, x, y, w, h, escala = 1.5) {
  // Recorta uma área (em px CSS da captura) de uma tela do draw.io capturada com escala 1.5.
  const destino = path.join(BUILD, nome);
  await sharp(origem).extract({ left: Math.round(x * escala), top: Math.round(y * escala), width: Math.round(w * escala), height: Math.round(h * escala) }).png().toFile(destino);
  return destino;
}

async function imagem(s, arq, x, y, w, h, alt, opt = {}) {
  const m = await sharp(arq).metadata();
  const r = Math.min(w / m.width, h / m.height);
  const ww = m.width * r, hh = m.height * r;
  const xx = opt.esquerda ? x : x + (w - ww) / 2;
  const yy = opt.topo ? y : y + (h - hh) / 2;
  s.addImage({ path: arq, x: xx, y: yy, w: ww, h: hh, altText: alt });
  if (opt.moldura !== false) {
    s.addShape(pres.shapes.RECTANGLE, { x: xx, y: yy, w: ww, h: hh, fill: { color: 'FFFFFF', transparency: 100 }, line: { color: 'C9D1DC', width: 1 }, objectName: 'Moldura' });
  }
  return { x: xx, y: yy, w: ww, h: hh };
}


// ---------- blocos de código ----------
function bloco(s, linhas, x, y, w, h, tam = 15, valign = 'top') {
  // Quadro escuro no estilo de editor de texto, para mostrar pseudocódigo (igual à Aula 2).
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: '1B2430' }, line: { type: 'none' }, objectName: 'Pseudocódigo' });
  const cor = (l) => (l.trim().startsWith('//') ? '8B9BB0' : /^(algoritmo|inicio|fim)/.test(l.trim()) ? 'F6A65B' : 'E6EDF3');
  s.addText(linhas.map((l, i) => ({ text: l === '' ? ' ' : l, options: { color: cor(l), breakLine: i < linhas.length - 1 } })),
    { x: x + 0.25, y: y + 0.12, w: w - 0.5, h: h - 0.24, fontFace: 'Courier New', fontSize: tam, valign, margin: 0, isTextBox: true, paraSpaceAfter: 3 });
}

// Código C# com as cores do tema escuro do Visual Studio (o mesmo das capturas).
const VS = { fundo: '1E1E1E', comentario: '57A64A', texto: 'D69D85', tipo: '4EC9B0', metodo: 'DCDCAA', normal: 'DCDCDC' };
function trechosCs(linha) {
  if (linha.trim() === '') return [{ text: ' ', options: { color: VS.normal } }];
  if (linha.trim().startsWith('//')) return [{ text: linha, options: { color: VS.comentario } }];
  const runs = [];
  const re = /("[^"]*"?)|\b(Console)\b|\b(WriteLine)\b/g;
  let i = 0;
  let m;
  while ((m = re.exec(linha))) {
    if (m.index > i) runs.push({ text: linha.slice(i, m.index), options: { color: VS.normal } });
    runs.push({ text: m[0], options: { color: m[1] ? VS.texto : m[2] ? VS.tipo : VS.metodo } });
    i = m.index + m[0].length;
  }
  if (i < linha.length) runs.push({ text: linha.slice(i), options: { color: VS.normal } });
  return runs;
}
function codigo(s, linhas, x, y, w, h, tam = 15, valign = 'top') {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: VS.fundo }, line: { type: 'none' }, objectName: 'Código C#' });
  const runs = [];
  linhas.forEach((l, k) => {
    const r = trechosCs(l);
    if (k < linhas.length - 1) r[r.length - 1].options.breakLine = true;
    runs.push(...r);
  });
  s.addText(runs, { x: x + 0.25, y: y + 0.12, w: w - 0.5, h: h - 0.24, fontFace: 'Courier New', fontSize: tam, valign, margin: 0, isTextBox: true, paraSpaceAfter: 3 });
}
function consoleTela(s, linhas, x, y, w, h, tam = 15) {
  // A janela do console: fundo preto, texto cinza-claro.
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: '0C0C0C' }, line: { color: '5B6B7F', width: 1 }, objectName: 'Console' });
  s.addText(linhas.map((l, k) => ({ text: l === '' ? ' ' : l, options: { breakLine: k < linhas.length - 1 } })),
    { x: x + 0.25, y: y + 0.2, w: w - 0.5, h: h - 0.4, fontFace: 'Courier New', fontSize: tam, color: 'CCCCCC', valign: 'top', margin: 0, isTextBox: true, paraSpaceAfter: 3 });
}
function passos(s, itens, x, y, w, hLinha, passo, tam = 16) {
  itens.forEach((t, i) => {
    const yy = y + i * passo;
    cartao(s, x, yy, w, hLinha);
    const d = Math.min(0.6, hLinha - 0.24);
    selo(s, i + 1, x + 0.18, yy + (hLinha - d) / 2, d, C.accent1);
    txt(s, t, { x: x + d + 0.42, y: yy, w: w - d - 0.6, h: hLinha, fontSize: tam, valign: 'middle' });
  });
}
const lista = (itens) => itens.map((t, k) => ({ text: t, options: { bullet: true, breakLine: k < itens.length - 1 } }));

// ---------- slides ----------
async function montar() {
  await carregarIcones();
  const FI = (n) => path.join(FERR, n);
  const AI = (n) => path.join(AULA, 'Atividades', 'img', n);
  const img = {
    inicial: await recorte(FI('vs_00_janela_inicial_recorte.png'), 'vs00.png', 690, 35, 336, 190, 1),
    modelo: await recorte(FI('vs_02_criar_projeto_console_recorte.png'), 'vs02.png', 420, 0, 1340, 330, 1),
    nome: FI('vs_03_configurar_projeto_recorte.png'),
    info: FI('vs_04_informacoes_adicionais_recorte.png'),
    tela: FI('vs_05_editor_hello_world.png'),
    hello: FI('vs_06_execucao_hello_recorte.png'),
    editado: FI('vs_07_editor_mensagem_recorte.png'),
    mensagem: FI('vs_08_execucao_mensagem_recorte.png'),
    erroCodigo: await recorte(FI('vs_09_lista_de_erros.png'), 'vs09_codigo.png', 40, 143, 800, 75, 1),
    erroLista: await recorte(FI('vs_09_lista_de_erros.png'), 'vs09_lista.png', 40, 712, 1340, 200, 1),
    terminal: FI('vs_10_terminal_dotnet.png'),
    jogoCod: path.join(AULA, 'img', 'exemplo_jogo_codigo.png'),
    jogoExe: path.join(AULA, 'img', 'exemplo_jogo_execucao.png'),
    at03: AI('AT03_tela_esperada.png'),
    at04: AI('AT04_codigo_com_erros.png'),
    at05: AI('AT05_tela_esperada.png'),
  };
  const TREINO = ['// Exemplo resolvido: a ficha do treino de futsal', '// Console.WriteLine() sem texto deixa uma linha em branco.',
    'Console.WriteLine("TREINO DE FUTSAL - QUARTA-FEIRA");', 'Console.WriteLine();', 'Console.WriteLine("1. Aquecimento: 10 minutos");',
    'Console.WriteLine("2. Passes em dupla: 15 minutos");', 'Console.WriteLine("3. Chutes ao gol: 15 minutos");',
    'Console.WriteLine("4. Jogo-treino: 20 minutos");', 'Console.WriteLine();', 'Console.WriteLine("Leve água e chegue 10 minutos antes!");'];
  const TREINO_SAIDA = ['TREINO DE FUTSAL - QUARTA-FEIRA', '', '1. Aquecimento: 10 minutos', '2. Passes em dupla: 15 minutos',
    '3. Chutes ao gol: 15 minutos', '4. Jogo-treino: 20 minutos', '', 'Leve água e chegue 10 minutos antes!'];

  // 1 — Capa
  pres.addSection({ title: 'Abertura' });
  let s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 3', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Do algoritmo ao programa', { placeholder: 'title' });
  s.addText('Linguagens de programação, .NET e o primeiro programa no Visual Studio', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Fechamento do turno na linha de estampagem', { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Linguagens', 'Visual Studio', 'Primeiro programa'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('Hoje o pseudocódigo começa a virar programa. Três ideias: o que é uma linguagem de programação (e por que o C# é compilado), a IDE Visual Studio e o primeiro programa, que só mostra mensagens. Ler números e fazer contas fica para a Aula 4.');

  // 2 — Agenda
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomada', '20 min', 'Devolutiva da Aula 2 e as atividades de hoje', C.accent1, 'FaUsers'],
    ['Linguagem e IDE', '70 min', 'Compilada ou interpretada; criar e executar no Visual Studio', C.accent3, 'FaLaptopCode'],
    ['Primeiro programa', '55 min', 'Console.WriteLine e os erros de compilação', C.accent1, 'FaCode'],
    ['Desafio', '80 min', 'A tela de boas-vindas do turno e a conferência', C.accent2, 'FaIndustry']].forEach((b, i) => {
    const x = 0.6 + i * 3.1;
    cartao(s, x, 1.65, 2.85, 3.75);
    circuloIcone(s, b[4], x + 0.3, 1.95, 0.85, b[3]);
    txt(s, b[1], { x: x + 1.3, y: 2.05, w: 1.5, h: 0.6, fontSize: 24, bold: true, color: b[3] });
    txt(s, b[0], { x: x + 0.3, y: 3.0, w: 2.3, h: 0.85, fontSize: 19, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.3, y: 3.95, w: 2.3, h: 1.3, fontSize: 15 });
  });
  chip(s, 'Intervalo de 15 min depois do Visual Studio (não conta na carga horária)', 2.9, 5.7, 7.5, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.3, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Blocos: E1 (20 min); E2 e E3 (70 min); intervalo; E4 e E5 (55 min); E6 e E7 (80 min).');

  // 3 — As cinco atividades
  s = novo('CONTEUDO', 'Abertura');
  s.addText('As cinco atividades de hoje', { placeholder: 'title' });
  [['Compilada ou interpretada?', 'Caderno', '8 min', 'FaPencilAlt', C.accent1],
    ['Meu primeiro projeto', 'Visual Studio', '20 min', 'FaLaptopCode', C.accent3],
    ['O placar do jogo', 'Visual Studio', '15 min', 'FaLaptopCode', C.accent3],
    ['Caça aos erros', 'Em dupla, no Visual Studio', '15 min', 'FaBug', C.accent1],
    ['Boas-vindas do turno', 'Visual Studio', '40 min', 'FaLaptopCode', C.accent3]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: a[4] === C.accent3 ? C.accent3 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 13, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 17, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 13, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Cada atividade começa com um slide que diz: ' }, { text: 'o que vai ser ensinado', options: { bold: true, color: C.accent1 } }, { text: ' · ' }, { text: 'a ferramenta', options: { bold: true, color: C.accent3 } }, { text: ' · ' }, { text: 'o que esperamos de você', options: { bold: true, color: C.accent2 } }, { text: '.' }],
    { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 17, valign: 'middle' });
  s.addNotes('Sequência: entender como o computador traduz o código, criar o projeto, escrever mensagens, achar erros e juntar tudo no problema da fábrica. AT06 (terminal) e AT07 (lacunas) são a complementar e a de apoio.');

  // 4 — Retomando a Aula 2
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Retomando a Aula 2', { placeholder: 'title' });
  cartao(s, 0.6, 1.6, 5.9, 3.5);
  circuloIcone(s, 'FaCheck', 0.9, 1.85, 0.8, C.accent3);
  txt(s, 'Você já sabe', { x: 1.9, y: 1.85, w: 4.3, h: 0.8, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Desenhar um fluxograma com os três símbolos', 'Escrever pseudocódigo com leia, <- e escreva', 'O fechamento do turno em fluxograma e pseudocódigo']),
    { x: 0.95, y: 2.85, w: 5.3, h: 2.1, fontSize: 17, paraSpaceAfter: 6 });
  cartao(s, 6.8, 1.6, 5.9, 3.5);
  circuloIcone(s, 'FaArrowRight', 7.1, 1.85, 0.8, C.accent2);
  txt(s, 'Hoje', { x: 8.1, y: 1.85, w: 4.3, h: 0.8, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['O pseudocódigo começa a virar programa, em C#', 'O escreva vira Console.WriteLine', 'Criar, compilar e executar no Visual Studio']),
    { x: 7.15, y: 2.85, w: 5.3, h: 2.1, fontSize: 17, paraSpaceAfter: 6 });
  cartao(s, 0.6, 5.4, 12.1, 0.9, { fill: C.background2, sombra: false });
  txt(s, 'Leia o feedback do seu fechamento do turno e corrija o seu AT05_fechamento.txt: ele entra no programa de hoje.', { x: 0.9, y: 5.4, w: 11.6, h: 0.9, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Devolutiva (10 min): entregue o feedback escrito da AT05/AT07 da Aula 2, um comentário por critério "não atende". Se algum item do semáforo da Aula 2 teve mais de 5 vermelhos, retome-o em 3 min. Cada aluno corrige o seu AT05_fechamento.txt com o feedback (recuperação contínua, MSEP p. 157-158). Peça que criem a pasta LOG\\Aula03.');

  // 5 — Seção linguagem
  pres.addSection({ title: 'Linguagem' });
  s = novo('ESCURO', 'Linguagem');
  s.addText('Linguagem de programação', { placeholder: 'title' });
  s.addText('Como o computador entende o que você escreve', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaLanguage', 10.2, 2.4, 2.0, C.accent3);
  s.addNotes('E2 (30 min): slides 5 a 11. 22 min de explicação e 8 min de AT01.');

  // 6 — O que é uma linguagem de programação
  s = novo('CONTEUDO', 'Linguagem');
  s.addText('O que é uma linguagem de programação', { placeholder: 'title' });
  [['FaFileAlt', 'O pseudocódigo não basta', 'O computador não entende leia e escreva. Ele precisa de uma linguagem de programação.', C.accent5],
    ['FaBullseye', 'Instruções precisas', 'Cada comando faz uma coisa só, sempre do mesmo jeito. O computador não adivinha.', C.accent1],
    ['FaGamepad', 'Regras de escrita rígidas', 'Como o golpe especial do videogame: um botão trocado e o golpe não sai.', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.6, 3.85, 3.6);
    circuloIcone(s, c[0], x + 0.3, 1.85, 1.0, c[3]);
    txt(s, c[1], { x: x + 0.3, y: 3.05, w: 3.3, h: 0.6, fontSize: 20, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 0.3, y: 3.7, w: 3.3, h: 1.4, fontSize: 16 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Linguagem de programação: ', options: { bold: true, color: C.text2 } }, { text: 'um jeito combinado de escrever instruções que o computador executa. As regras de escrita se chamam ' }, { text: 'sintaxe', options: { bold: true, color: C.accent2 } }, { text: '.' }],
    { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 18, valign: 'middle' });
  s.addNotes('Pergunte: "o que acontece no jogo se você erra a sequência do golpe?". No programa é igual: um sinal fora do lugar e ele não roda. Material Teórico, seções 1 e 2.');

  // 7 — Características
  s = novo('CONTEUDO', 'Linguagem');
  s.addText('Características de uma linguagem', { placeholder: 'title' });
  [['Vocabulário pequeno', 'Poucos comandos, cada um com um sentido só', 'Console.WriteLine'],
    ['Sintaxe rígida', 'Texto entre aspas; a instrução termina com ;', 'Console.WriteLine("Olá");'],
    ['Maiúsculas fazem diferença', 'A e a são letras diferentes para o computador', 'Console certo · console erro'],
    ['Feita para pessoas lerem', 'Outros programadores leem o seu código', '// comentário para quem lê']].forEach((c, i) => {
    const y = 1.55 + i * 1.18;
    cartao(s, 0.6, y, 12.1, 1.0);
    selo(s, i + 1, 0.82, y + 0.2, 0.6, C.accent1);
    txt(s, c[0], { x: 1.65, y, w: 3.2, h: 1.0, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[1], { x: 4.9, y, w: 4.3, h: 1.0, fontSize: 15, valign: 'middle' });
    txt(s, c[2], { x: 9.3, y, w: 3.3, h: 1.0, fontFace: 'Courier New', fontSize: 13, bold: true, color: C.accent2, valign: 'middle' });
  });
  txt(s, 'Os exemplos à direita são do C#, a linguagem do curso.', { x: 0.6, y: 6.35, w: 12.1, h: 0.4, fontSize: 14, color: C.accent5 });
  s.addNotes('Material Teórico, seção 3. Escreva no quadro Console e console e pergunte se é a mesma palavra para o computador.');

  // 8 — Compilada ou interpretada
  s = novo('CONTEUDO', 'Linguagem');
  s.addText('Compilada ou interpretada?', { placeholder: 'title' });
  [['FaBook', 'Compilada', C.accent1, ['O compilador confere e traduz o código todo, antes de rodar.', 'Como um livro traduzido inteiro antes de ir para a gráfica.', 'Erro de escrita: aparece antes, e o programa nem é gerado.'], 'C# · C · C++'],
    ['FaMicrophone', 'Interpretada', C.accent5, ['O interpretador traduz e executa aos poucos, enquanto roda.', 'Como o intérprete na entrevista do jogador, frase por frase.', 'Erro de escrita: só aparece quando chega naquela linha.'], 'Python · JavaScript']].forEach((c, i) => {
    const x = 0.6 + i * 6.2;
    cartao(s, x, 1.55, 5.9, 4.0, { line: i === 0 ? C.accent1 : undefined });
    circuloIcone(s, c[0], x + 0.3, 1.8, 0.85, c[2]);
    txt(s, c[1], { x: x + 1.35, y: 1.8, w: 3.0, h: 0.85, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
    txt(s, lista(c[3]), { x: x + 0.35, y: 2.9, w: 5.2, h: 1.95, fontSize: 16, paraSpaceAfter: 8 });
    chip(s, c[4], x + 0.35, 4.92, 3.0, c[2]);
  });
  cartao(s, 0.6, 5.8, 12.1, 0.85, { fill: C.background2, sombra: false });
  txt(s, 'O C# é compilado: o erro de escrita aparece para você, antes de o programa chegar à fábrica.', { x: 0.9, y: 5.8, w: 11.6, h: 0.85, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Material Teórico, seção 4. Só se perguntarem: no .NET a tradução tem duas etapas (o compilador gera um código intermediário e o .NET termina a tradução na execução). Para a aula basta: o código C# é conferido inteiro antes de rodar.');

  // 9 — C#, .NET e Visual Studio
  s = novo('CONTEUDO', 'Linguagem');
  s.addText('C#, .NET e Visual Studio', { placeholder: 'title' });
  [['FaCode', 'C#', 'A linguagem', 'O que você escreve. Lê-se “cê-xarpe”.', C.accent2],
    ['FaCogs', '.NET', 'A plataforma', 'Compila e executa o programa. No laboratório: .NET 10.', C.accent1],
    ['FaLaptopCode', 'Visual Studio', 'A IDE', 'Onde você escreve, compila e executa. Edição Community, gratuita.', C.accent3]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.6, 3.85, 3.7);
    circuloIcone(s, c[0], x + 0.3, 1.85, 1.0, c[4]);
    txt(s, c[1], { x: x + 1.5, y: 1.85, w: 2.2, h: 0.55, fontSize: 24, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 1.5, y: 2.4, w: 2.2, h: 0.45, fontSize: 16, bold: true, color: c[4] });
    txt(s, c[3], { x: x + 0.3, y: 3.2, w: 3.3, h: 1.9, fontSize: 17 });
  });
  cartao(s, 0.6, 5.6, 12.1, 0.9, { fill: C.background2, sombra: false });
  txt(s, 'O C# é a língua. O .NET traduz e executa. O Visual Studio é o caderno com corretor.', { x: 0.9, y: 5.6, w: 11.6, h: 0.9, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Erro comum na AT01: achar que o Visual Studio é a linguagem. IDE = ambiente integrado de desenvolvimento. Material Teórico, seções 5 e 6.');

  // 10 — Abertura da Atividade 1
  aberturaAtividade('Linguagem', { n: 1, titulo: 'Compilada ou interpretada?', formato: '8 min · individual · no caderno', icone: 'FaPencilAlt',
    ensinado: ['A diferença entre compilada e interpretada', 'O papel do C#, do .NET e do Visual Studio'],
    ferramenta: ['Caderno e caneta', 'Os 8 itens do próximo slide'],
    esperado: ['Acertar pelo menos 6 dos 8 itens'],
    conduzir: '5 min para responder; correção oral de 3 min, pedindo o porquê de cada resposta.',
    notas: 'O item 6 (o Visual Studio é uma linguagem?) costuma confundir: é falso, o Visual Studio é a IDE.' });

  // 11 — AT01
  s = novo('ATIVIDADE', 'Linguagem');
  s.addText('AT01 — Compilada ou interpretada?', { placeholder: 'title' });
  txt(s, 'Parte A — escreva C (compilada) ou I (interpretada)', { x: 0.6, y: 1.4, w: 5.95, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  txt(s, 'Parte B — escreva V (verdadeiro) ou F (falso)', { x: 6.75, y: 1.4, w: 5.95, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  ['Livro de jogo traduzido inteiro antes de ir para a gráfica', 'Intérprete traduzindo a entrevista do jogador, frase por frase',
    'O código todo é conferido antes; com erro, o jogo não é gerado', 'O programa é lido e executado aos poucos, enquanto roda',
    'Um sinal faltando já é um erro de escrita', 'O Visual Studio é uma linguagem de programação',
    'O C# é compilado: o código é conferido antes de rodar', 'O .NET compila e executa os programas em C#'].forEach((t, i) => {
    const col = Math.floor(i / 4), lin = i % 4;
    const x = 0.6 + col * 6.15, y = 1.95 + lin * 1.15;
    cartao(s, x, y, 5.95, 0.98);
    selo(s, i + 1, x + 0.2, y + 0.2, 0.58, C.accent1);
    txt(s, t, { x: x + 0.95, y, w: 4.1, h: 0.98, fontSize: 15, valign: 'middle' });
    txt(s, col === 0 ? 'C · I' : 'V · F', { x: x + 5.0, y, w: 0.8, h: 0.98, fontSize: 14, bold: true, color: C.accent5, valign: 'middle', align: 'right' });
  });
  s.addNotes('Respostas: 1 C; 2 I; 3 C; 4 I; 5 V; 6 F; 7 V; 8 V.');

  // 12 — Seção Visual Studio
  pres.addSection({ title: 'Visual Studio' });
  s = novo('ESCURO', 'Visual Studio');
  s.addText('O Visual Studio', { placeholder: 'title' });
  s.addText('A IDE: editor, compilador e execução num só programa.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaLaptopCode', 10.2, 2.4, 2.0, C.accent3);
  s.addNotes('E3 (40 min): 15 min de demonstração ao vivo (slides 12 a 15), 20 min de AT02 (slides 16 e 17) e 5 min de terminal (slide 18). Tutorial com as telas: Guia do docente, E3.');

  // 13 — Criar o projeto
  s = novo('CONTEUDO', 'Visual Studio');
  s.addText('Criar o projeto em quatro telas', { placeholder: 'title' });
  const telas = [[img.inicial, 'Criar um projeto (janela inicial)', 'Janela inicial do Visual Studio com Criar um projeto destacado'],
    [img.modelo, 'Modelo: Aplicativo do Console, em C#', 'Lista de modelos com o filtro Console e o Aplicativo do Console em C# destacados'],
    [img.nome, 'Nome do projeto e Local: a pasta LOG\\Aula03', 'Tela Configurar seu novo projeto, com Nome do projeto e Local destacados'],
    [img.info, 'Estrutura .NET 10.0 e Criar', 'Tela Informações adicionais, com a Estrutura .NET 10.0 destacada']];
  for (let i = 0; i < 4; i++) {
    const x = 0.6 + (i % 2) * 6.15, y = 1.45 + Math.floor(i / 2) * 2.75;
    cartao(s, x, y, 5.95, 2.58);
    selo(s, i + 1, x + 0.18, y + 0.14, 0.46, C.accent2);
    txt(s, telas[i][1], { x: x + 0.78, y: y + 0.1, w: 5.0, h: 0.55, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
    await imagem(s, telas[i][0], x + 0.15, y + 0.72, 5.65, 1.74, telas[i][2]);
  }
  s.addNotes('Faça ao vivo, devagar, no projetor. Guia do Visual Studio, seções 2 a 5. Atenção ao Local: o padrão é source\\repos; troque para LOG\\Aula03. Na tela 4, deixe desmarcada a opção "Não use instruções de nível superior".');

  // 14 — Conhecendo a tela
  s = novo('CONTEUDO', 'Visual Studio');
  s.addText('Conhecendo a tela', { placeholder: 'title' });
  await imagem(s, img.tela, 0.6, 1.45, 8.3, 5.3, 'Visual Studio com o Program.cs aberto e cinco áreas numeradas', { esquerda: true });
  [['Editor de código', 'onde você escreve'], ['Gerenciador de Soluções', 'o projeto e o Program.cs'], ['Executar (seta verde)', 'compila e executa; atalho F5'], ['Indicador de problemas', 'há erros ou não?'], ['Saída e Lista de Erros', 'as mensagens e os erros']].forEach((a, i) => {
    const y = 1.45 + i * 1.04;
    cartao(s, 9.15, y, 3.55, 0.9);
    selo(s, i + 1, 9.3, y + 0.2, 0.5, C.accent2);
    txt(s, [{ text: a[0], options: { bold: true, color: C.text2, breakLine: true } }, { text: a[1], options: { fontSize: 13 } }], { x: 9.95, y, w: 2.7, h: 0.9, fontSize: 14, valign: 'middle' });
  });
  s.addNotes('Guia do Visual Studio, seção 6. Mostre cada área na tela real. Se o Program.cs não aparecer aberto, dê dois cliques nele no Gerenciador de Soluções.');

  // 15 — Executar e trocar a mensagem
  s = novo('CONTEUDO', 'Visual Studio');
  s.addText('Executar e trocar a mensagem', { placeholder: 'title' });
  const etapas = [[img.hello, 'Executar: seta verde ou F5', 'Aparece Hello, World! no console.', 'Console com Hello, World!'],
    [img.editado, 'Trocar o texto entre as aspas', 'Salve com Ctrl + S.', 'Editor com duas linhas novas de Console.WriteLine'],
    [img.mensagem, 'Executar de novo', 'Aparecem as linhas novas.', 'Console com as duas mensagens novas']];
  for (let i = 0; i < etapas.length; i++) {
    const p = etapas[i];
    const y = 1.45 + i * 1.78;
    cartao(s, 0.6, y, 3.9, 1.6);
    selo(s, i + 1, 0.8, y + 0.2, 0.55, C.accent1);
    txt(s, [{ text: p[1], options: { bold: true, color: C.text2, breakLine: true } }, { text: p[2] }], { x: 1.5, y: y + 0.12, w: 2.9, h: 1.36, fontSize: 15, valign: 'middle' });
    await imagem(s, p[0], 4.75, y, 7.95, 1.6, p[3], { esquerda: true });
  }
  s.addNotes('Guia do Visual Studio, seções 7 e 8. A janela do console fecha com qualquer tecla. Projeto da demonstração: Material_do_Docente/Demonstracao_BoasVindas.');

  // 16 — Abertura da Atividade 2
  aberturaAtividade('Visual Studio', { n: 2, titulo: 'Meu primeiro projeto', formato: '20 min · individual · no Visual Studio', icone: 'FaLaptopCode',
    ensinado: ['Criar um projeto de console', 'Executar e trocar a mensagem'],
    ferramenta: ['Visual Studio Community', 'Guia do Visual Studio, seções 2 a 8'],
    esperado: ['Projeto BoasVindas em LOG\\Aula03', 'O console com as duas linhas novas'],
    conduzir: 'façam juntos, tela por tela; espere todos verem o Hello, World! antes de trocar a mensagem.',
    notas: 'Erros comuns: projeto salvo em source\\repos; modelo de outra linguagem (Visual Basic ou F#) ou (.NET Framework); executar sem salvar. Guia do docente, Atividade 2.' });

  // 17 — AT02
  s = novo('ATIVIDADE', 'Visual Studio');
  s.addText('AT02 — Meu primeiro projeto', { placeholder: 'title' });
  passos(s, ['Crie o projeto BoasVindas em LOG\\Aula03, com .NET 10.0.', 'Execute: deve aparecer Hello, World!', 'Troque a linha do modelo pelas duas linhas abaixo e complete a segunda.', 'Salve (Ctrl + S), execute de novo e mostre o console ao docente.'], 0.6, 1.45, 12.1, 0.78, 0.92, 17);
  codigo(s, ['Console.WriteLine("Olá, turma de Desenvolvimento de Sistemas!");', 'Console.WriteLine("Meu esporte ou jogo favorito é: ____");'], 0.6, 5.25, 12.1, 1.25, 17, 'middle');
  s.addNotes('Cada um completa com o seu esporte ou jogo. Solução: Gabarito, seção 2.');

  // 18 — Pelo terminal
  s = novo('CONTEUDO', 'Visual Studio');
  s.addText('O mesmo, pelo terminal', { placeholder: 'title' });
  await imagem(s, img.terminal, 0.6, 1.4, 12.1, 2.75, 'Terminal com dotnet --version, dotnet new console -n PlacarCLI, cd PlacarCLI e dotnet run mostrando Hello, World!');
  [['dotnet --version', 'mostra a versão do .NET'], ['dotnet new console -n PlacarCLI', 'cria o projeto'], ['cd PlacarCLI', 'entra na pasta do projeto'], ['dotnet run', 'compila e executa']].forEach((c, i) => {
    const x = 0.6 + i * 3.075;
    cartao(s, x, 4.4, 2.9, 1.2);
    txt(s, [{ text: c[0], options: { fontFace: 'Courier New', bold: true, color: C.accent2, breakLine: true } }, { text: c[1] }], { x: x + 0.2, y: 4.4, w: 2.55, h: 1.2, fontSize: 14, valign: 'middle' });
  });
  cartao(s, 0.6, 5.85, 12.1, 0.8, { fill: C.background2, sombra: false });
  txt(s, 'O dotnet run faz o mesmo que a seta verde: primeiro compila, depois executa.', { x: 0.9, y: 5.85, w: 11.6, h: 0.8, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Demonstração de 5 min. Quem terminar a AT05 repete na AT06. Guia do Visual Studio, seção 11. A pasta L:\\LOG\\Aula03 da imagem é a da captura; no laboratório, use a pasta LOG\\Aula03 de cada aluno.');

  // 19 — Intervalo
  s = novo('ESCURO', 'Visual Studio');
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta: o primeiro programa por dentro.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo não letivo, fora da carga horária.');

  // 20 — Seção primeiro programa
  pres.addSection({ title: 'Primeiro programa' });
  s = novo('ESCURO', 'Primeiro programa');
  s.addText('O primeiro programa por dentro', { placeholder: 'title' });
  s.addText('Console.WriteLine mostra uma linha na tela.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCode', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('E4 (30 min): 15 min de explicação (slides 20 a 24) e 15 min de AT03 (slides 25 e 26).');

  // 21 — Uma linha por dentro
  s = novo('CONTEUDO', 'Primeiro programa');
  s.addText('Uma linha por dentro', { placeholder: 'title' });
  const LINHA = 'Console.WriteLine("Hello, World!");';
  const tamL = 32;
  const cw = (tamL * 0.6) / 72; // Courier New: cada caractere ocupa 0,6 em
  const x0 = 0.6 + (12.1 - LINHA.length * cw) / 2;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 2.05, w: 12.1, h: 1.1, rectRadius: 0.08, fill: { color: VS.fundo }, line: { type: 'none' }, objectName: 'Código C#' });
  s.addText(trechosCs(LINHA), { x: x0, y: 2.05, w: LINHA.length * cw + 0.3, h: 1.1, fontFace: 'Courier New', fontSize: tamL, valign: 'middle', margin: 0, isTextBox: true });
  const pecas = [[0, 7, 'Console', 'a janela de texto do programa'], [8, 17, 'WriteLine', 'escreve uma linha e pula para a de baixo'],
    [17, 34, '( )', 'dentro deles, o que vai ser escrito'], [18, 33, '"texto"', 'entre aspas: sai igual na tela'], [34, 35, ';', 'fim da instrução']];
  pecas.forEach((p, i) => {
    const cx = x0 + ((p[0] + p[1]) / 2) * cw;
    const ySelo = i === 2 ? 3.25 : 1.5; // o selo dos parênteses fica embaixo, para não cobrir o do texto
    selo(s, i + 1, cx - 0.22, ySelo, 0.44, C.accent2);
    const x = 0.6 + i * 2.45;
    cartao(s, x, 3.95, 2.3, 1.55);
    selo(s, i + 1, x + 0.15, 4.08, 0.44, C.accent2);
    txt(s, p[2], { x: x + 0.7, y: 4.08, w: 1.5, h: 0.44, fontFace: 'Courier New', fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
    txt(s, p[3], { x: x + 0.15, y: 4.6, w: 2.05, h: 0.85, fontSize: 14 });
  });
  cartao(s, 0.6, 5.8, 12.1, 0.85, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'As linhas rodam de cima para baixo. ', options: { bold: true, color: C.text2 } }, { text: 'Console.WriteLine(); sem texto deixa uma linha em branco. // começa um comentário.' }],
    { x: 0.9, y: 5.8, w: 11.6, h: 0.85, fontSize: 16, valign: 'middle' });
  s.addNotes('Material Teórico, seção 7. Escreva a linha no quadro e peça que a turma diga o nome de cada pedaço. O programa começa direto pelas instruções, sem nada em volta: são as instruções de nível superior, padrão do modelo de console desde o .NET 6.');

  // 22 — Do pseudocódigo ao C#
  s = novo('CONTEUDO', 'Primeiro programa');
  s.addText('Do pseudocódigo ao C#', { placeholder: 'title' });
  txt(s, 'Pseudocódigo (Aula 2)', { x: 0.6, y: 1.45, w: 5.4, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  txt(s, 'C# (hoje)', { x: 6.9, y: 1.45, w: 5.8, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  [[['escreva "Bem-vindo(a)"'], ['Console.WriteLine("Bem-vindo(a)");']], [['// comentário'], ['// comentário']], [['leia pecas_produzidas'], null]].forEach((r, i) => {
    const y = 1.95 + i * 1.12;
    bloco(s, r[0], 0.6, y, 5.4, 0.9, 17, 'middle');
    circuloIcone(s, 'FaArrowRight', 6.18, y + 0.17, 0.56, i === 2 ? C.accent5 : C.accent2);
    if (r[1]) {
      codigo(s, r[1], 6.9, y, 5.8, 0.9, 17, 'middle');
    } else {
      cartao(s, 6.9, y, 5.8, 0.9, { fill: C.background2, sombra: false });
      txt(s, 'leia e as contas (<-): na Aula 4', { x: 7.15, y, w: 5.4, h: 0.9, fontSize: 17, bold: true, color: C.accent5, valign: 'middle' });
    }
  });
  cartao(s, 0.6, 5.4, 12.1, 1.2, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 0.85, 5.6, 0.8, C.accent6);
  txt(s, 'No desafio de hoje, o seu pseudocódigo da Aula 2 entra no programa como comentário, com // no começo de cada linha. Ele é o plano da Aula 4.', { x: 1.9, y: 5.4, w: 10.6, h: 1.2, fontSize: 17, valign: 'middle' });
  s.addNotes('Material Teórico, seção 9. Pergunte: "o computador entende português? Como avisar que uma linha é só para pessoas?".');

  // 23 — Exemplo: tela inicial do jogo
  s = novo('CONTEUDO', 'Primeiro programa');
  s.addText('Exemplo resolvido: a tela inicial do jogo', { placeholder: 'title' });
  await imagem(s, img.jogoCod, 0.6, 1.45, 8.0, 2.3, 'Código da tela inicial do jogo Corrida na Pista 3 no Visual Studio', { esquerda: true, topo: true });
  await imagem(s, img.jogoExe, 0.6, 4.05, 6.0, 2.6, 'Console com a tela inicial do jogo: menu Jogar, Opções e Sair', { esquerda: true, topo: true });
  ['Cada Console.WriteLine vira uma linha da tela.', 'As linhas saem na ordem do código.', 'Os espaços dentro das aspas também aparecem.', 'Console.WriteLine(); deixa uma linha em branco.'].forEach((t, i) => {
    const y = 1.45 + i * 1.32;
    cartao(s, 8.9, y, 3.8, 1.15);
    selo(s, i + 1, 9.05, y + 0.3, 0.55, C.accent1);
    txt(s, t, { x: 9.75, y, w: 2.85, h: 1.15, fontSize: 15, valign: 'middle' });
  });
  s.addNotes('Projeto Codigo_Fonte/Exemplo_TelaInicialJogo. Abra e execute no projetor. Antes de executar, peça que a turma diga como a tela vai ficar.');

  // 24 — Exemplo: ficha do treino
  s = novo('CONTEUDO', 'Primeiro programa');
  s.addText('Exemplo resolvido: a ficha do treino', { placeholder: 'title' });
  txt(s, 'O código', { x: 0.6, y: 1.4, w: 7.1, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  codigo(s, TREINO, 0.6, 1.85, 7.1, 4.2, 13);
  txt(s, 'A tela', { x: 8.0, y: 1.4, w: 4.7, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  consoleTela(s, TREINO_SAIDA, 8.0, 1.85, 4.7, 3.5, 13);
  txt(s, 'Saída real do programa, executado em 18/12/2026.', { x: 8.0, y: 5.45, w: 4.7, h: 0.6, fontSize: 13, color: C.accent5 });
  cartao(s, 0.6, 6.2, 12.1, 0.6, { fill: C.background2, sombra: false });
  txt(s, 'Repare nas duas linhas em branco: são os Console.WriteLine(); sem texto.', { x: 0.9, y: 6.2, w: 11.6, h: 0.6, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Projeto Codigo_Fonte/Exemplo_FichaTreino. Pergunte: "como eu faço a ficha do treino de sexta-feira?".');

  // 25 — Abertura da Atividade 3
  aberturaAtividade('Primeiro programa', { n: 3, titulo: 'O placar do jogo', formato: '15 min · individual · no Visual Studio', icone: 'FaLaptopCode',
    ensinado: ['Escrever várias linhas com Console.WriteLine', 'Deixar a tela igual à pedida'],
    ferramenta: ['Visual Studio: novo projeto AT03_Placar', 'O exemplo da tela inicial do jogo, como modelo'],
    esperado: ['Compila sem erros', 'A tela igual à esperada, com os acentos'],
    conduzir: 'deixe o exemplo do jogo aberto no projetor; circule conferindo os acentos e a ordem das linhas.',
    notas: 'Solução: Gabaritos/Codigo/AT03_Placar. Quem terminar troca pelo placar do último jogo que assistiu ou jogou.' });

  // 26 — AT03
  s = novo('ATIVIDADE', 'Primeiro programa');
  s.addText('AT03 — O placar do jogo', { placeholder: 'title' });
  passos(s, ['Crie o projeto AT03_Placar em LOG\\Aula03.', 'Apague o Hello, World! e escreva um Console.WriteLine para cada linha da tela.', 'Execute e compare com a tela esperada, linha por linha.'], 0.6, 1.45, 12.1, 0.78, 0.92, 17);
  txt(s, 'Tela esperada', { x: 2.3, y: 4.3, w: 8.7, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  await imagem(s, img.at03, 2.3, 4.75, 8.7, 1.9, 'Tela esperada da AT03: Final de jogo, Time Azul 2 x 1 Time Verde, melhor jogador camisa 10, próximo jogo sábado às 10h', { esquerda: true, topo: true });
  s.addNotes('Erros típicos: sem acento em Próximo e sábado; linhas fora de ordem; texto sem aspas.');

  // 27 — Quando o código tem um erro
  pres.addSection({ title: 'Erros' });
  s = novo('CONTEUDO', 'Erros');
  s.addText('Quando o código tem um erro', { placeholder: 'title' });
  await imagem(s, img.erroCodigo, 0.6, 1.45, 7.8, 0.88, 'Editor com a linha 2 sem ponto e vírgula, destacada', { esquerda: true, topo: true });
  cartao(s, 8.7, 1.45, 4.0, 0.88);
  txt(s, [{ text: '1  ', options: { bold: true, color: C.accent2 } }, { text: 'A linha com erro, marcada no editor' }], { x: 8.9, y: 1.45, w: 3.7, h: 0.88, fontSize: 15, valign: 'middle' });
  await imagem(s, img.erroLista, 0.6, 2.55, 12.1, 1.81, 'Indicador com 1 erro e Lista de Erros com o erro CS1002, ponto e vírgula esperado, na linha 2', { esquerda: true, topo: true });
  [['2  ', 'Indicador: quantos erros há'], ['3  ', 'Lista de Erros: código, mensagem e linha']].forEach((c, i) => {
    cartao(s, 0.6 + i * 6.15, 4.55, 5.95, 0.75);
    txt(s, [{ text: c[0], options: { bold: true, color: C.accent2 } }, { text: c[1] }], { x: 0.85 + i * 6.15, y: 4.55, w: 5.5, h: 0.75, fontSize: 15, valign: 'middle' });
  });
  cartao(s, 0.6, 5.55, 12.1, 1.1, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Como corrigir: ', options: { bold: true, color: C.text2 } }, { text: 'leia a mensagem e a linha → dê dois cliques no erro → corrija um erro por vez e salve → com a lista vazia, execute.' }],
    { x: 0.9, y: 5.55, w: 11.6, h: 1.1, fontSize: 17, valign: 'middle' });
  s.addNotes('E5 (25 min): 5 min de explicação (slides 27 e 28), 15 min de AT04 em dupla e 5 min de correção. Guia do Visual Studio, seção 9.');

  // 28 — Erros mais comuns
  s = novo('CONTEUDO', 'Erros');
  s.addText('Os erros mais comuns', { placeholder: 'title' });
  const erros = [['Código', 'Mensagem do Visual Studio', 'O que aconteceu'],
    ['CS1002', '; esperado', 'Faltou o ponto e vírgula'],
    ['CS1026', ') esperado', 'Faltou fechar o parêntese'],
    ['CS1010', 'Newline em constante', 'Faltou fechar as aspas'],
    ['CS0117', '"Console" não contém uma definição para "Writeline"', 'Maiúscula ou minúscula errada no comando'],
    ['CS0103', 'O nome "console" não existe no contexto atual', 'console com c minúsculo, ou texto sem aspas']];
  s.addTable(erros.map((l, i) => l.map((c, j) => ({ text: c, options: { bold: i === 0 || j === 0, fontFace: (j === 0 && i > 0) ? 'Courier New' : 'Calibri', color: i === 0 ? 'FFFFFF' : '1B2430', fill: { color: i === 0 ? '0B4F9C' : (i % 2 ? 'FFFFFF' : 'F5F8FC') } } }))),
    { x: 0.6, y: 1.5, w: 12.1, colW: [1.6, 6.0, 4.5], fontSize: 15, border: { type: 'solid', pt: 0.75, color: 'D0D5DD' }, rowH: 0.62, valign: 'middle' });
  cartao(s, 0.6, 5.55, 12.1, 0.95, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 0.85, 5.7, 0.65, C.accent6);
  txt(s, 'Às vezes um erro só gera várias mensagens. Corrija o primeiro, salve e veja a lista de novo.', { x: 1.75, y: 5.55, w: 10.8, h: 0.95, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Mensagens reais do compilador do .NET 10 em português, conferidas em 18/12/2026. Material Teórico, seção 10.');

  // 29 — Abertura da Atividade 4
  aberturaAtividade('Erros', { n: 4, titulo: 'Caça aos erros', formato: '15 min · em dupla · no Visual Studio', icone: 'FaBug',
    ensinado: ['Ler a Lista de Erros: código, mensagem e linha', 'Corrigir um erro por vez'],
    ferramenta: ['Visual Studio: projeto AT04_CacaAosErros', 'Guia do Visual Studio, seções 9 e 10'],
    esperado: ['Encontrar e corrigir os 3 erros', 'O aviso de 4 linhas executando', 'A tabela preenchida no caderno'],
    conduzir: 'avise que são 3 erros; um da dupla lê a Lista de Erros, o outro corrige, e eles trocam a cada erro. 5 min finais de correção.',
    notas: 'Erros: linha 3 sem ; (CS1002); linha 5 Writeline (CS0117); linha 6 sem ) (CS1026). No Visual Studio os 3 aparecem juntos; pelo terminal (dotnet build) aparecem primeiro só os 2 de pontuação.' });

  // 30 — AT04
  s = novo('ATIVIDADE', 'Erros');
  s.addText('AT04 — Caça aos erros: o aviso da estampagem', { placeholder: 'title' });
  txt(s, 'Um colega escreveu o aviso do início do turno, mas o programa não compila. São 3 erros.', { x: 0.6, y: 1.4, w: 12.1, h: 0.45, fontSize: 16, color: C.accent5 });
  await imagem(s, img.at04, 0.6, 1.95, 9.3, 2.0, 'Código da AT04 com três erros sublinhados', { esquerda: true, topo: true });
  cartao(s, 10.2, 1.95, 2.5, 2.0, { fill: C.text2, sombra: false });
  txt(s, 'Abra a Lista de Erros e corrija um por vez.', { x: 10.4, y: 1.95, w: 2.1, h: 2.0, fontSize: 16, bold: true, color: C.background1, valign: 'middle' });
  const tabela = [['Linha', 'Código do erro', 'O que estava errado', 'Como corrigimos'], ['', '', '', ''], ['', '', '', ''], ['', '', '', '']];
  s.addTable(tabela.map((l, i) => l.map((c) => ({ text: c, options: { bold: i === 0, color: i === 0 ? 'FFFFFF' : '1B2430', fill: { color: i === 0 ? '0B4F9C' : 'FFFFFF' } } }))),
    { x: 0.6, y: 4.25, w: 12.1, colW: [1.3, 2.4, 4.2, 4.2], fontSize: 15, border: { type: 'solid', pt: 0.75, color: 'D0D5DD' }, rowH: 0.55 });
  s.addNotes('Respostas no Gabarito, seção 4. Correção: cada dupla explica um erro.');

  // 31 — Abertura da Atividade 5
  pres.addSection({ title: 'Desafio' });
  aberturaAtividade('Desafio', { n: 5, titulo: 'Boas-vindas do fechamento do turno', formato: '40 min · individual · no Visual Studio', icone: 'FaLaptopCode',
    ensinado: ['Criar, compilar e executar um programa da fábrica', 'Deixar a tela igual à pedida', 'Guardar o pseudocódigo como comentário'],
    ferramenta: ['Visual Studio: projeto AT05_BoasVindasTurno', 'O seu AT05_fechamento.txt da Aula 2', 'A tela esperada (slide 33)'],
    esperado: ['Lista de Erros vazia e o programa executando', 'A tela igual, com acentos e espaços', 'O pseudocódigo no fim, com //'],
    conduzir: 'AT07 (lacunas) para quem precisa de apoio; AT06 (terminal) para quem termina antes. Pergunte, sem dar a resposta.',
    notas: 'Tutorial com as telas: Guia do docente, Atividade 5. Nos últimos 5 min, confira se todos salvaram em LOG\\Aula03.' });

  // 32 — AT05
  s = novo('ATIVIDADE', 'Desafio');
  s.addText('AT05 — Desafio: a tela de boas-vindas do turno', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.3, 4.65, { fill: C.text2, sombra: false });
  circuloIcone(s, 'FaLaptopCode', 0.9, 1.85, 0.9, C.accent2);
  txt(s, '40 min · Visual Studio', { x: 2.0, y: 1.95, w: 3.8, h: 0.7, fontSize: 15, bold: true, color: 'F6A65B', valign: 'middle' });
  txt(s, 'O líder do turno A vai fechar o turno com um programa. O supervisor pediu primeiro a tela de boas-vindas. Na Aula 4, o programa vai ler a ficha e fazer as contas.', { x: 0.9, y: 3.0, w: 4.7, h: 3.0, fontSize: 18, color: C.background1 });
  passos(s, ['Crie o projeto AT05_BoasVindasTurno em LOG\\Aula03.', 'Na primeira linha, um comentário com o nome do programa.', 'Um Console.WriteLine para cada linha da tela esperada.', 'No fim, o seu pseudocódigo da Aula 2, com // em cada linha.', 'Compile e execute: a Lista de Erros deve ficar vazia.'], 6.3, 1.55, 6.4, 0.82, 0.95, 15.5);
  chip(s, 'Precisa de apoio? AT07', 6.3, 6.4, 3.1, C.accent5);
  chip(s, 'Terminou? AT06', 9.6, 6.4, 3.1, C.accent3);
  s.addNotes('Não dite o código. Pergunte: "qual é a próxima linha da tela?". Solução: Gabaritos/Codigo/AT05_BoasVindasTurno.');

  // 33 — A tela esperada
  s = novo('CONTEUDO', 'Desafio');
  s.addText('A tela que o supervisor pediu', { placeholder: 'title' });
  await imagem(s, img.at05, 1.6, 1.45, 10.1, 3.85, 'Tela esperada da AT05: cabeçalho da Metalúrgica Horizonte, boas-vindas, o que o programa vai calcular e o aviso Em breve');
  cartao(s, 0.6, 5.55, 12.1, 1.05, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 0.85, 5.75, 0.65, C.accent6);
  txt(s, 'A linha em branco antes de "Em breve" é um Console.WriteLine(); sem texto. Os espaços no começo das linhas ficam dentro das aspas.', { x: 1.75, y: 5.55, w: 10.8, h: 1.05, fontSize: 16, valign: 'middle' });
  s.addNotes('Deixe este slide no projetor durante a AT05. A imagem é a saída real do programa de referência.');

  // 34 — Critérios
  s = novo('CONTEUDO', 'Desafio');
  s.addText('Como o desafio será conferido', { placeholder: 'title' });
  [['C1', 'O projeto AT05_BoasVindasTurno está em LOG\\Aula03 e abre no Visual Studio', 'LOG-CB13'], ['C2', 'Compila sem erros: Lista de Erros vazia e o programa executa', 'LOG-CB13'], ['C3', 'A tela é igual à esperada: mesmas linhas, mesma ordem, com os acentos', 'LOG-CB09'], ['C4', 'Comentário com o nome do programa e o pseudocódigo da Aula 2 no fim', 'LOG-CB09']].forEach((c, i) => {
    const y = 1.55 + i * 1.1;
    cartao(s, 0.6, y, 12.1, 0.9);
    circuloIcone(s, 'FaCheck', 0.85, y + 0.14, 0.62, C.accent3);
    txt(s, c[0], { x: 1.7, y, w: 0.8, h: 0.9, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[1], { x: 2.5, y, w: 8.4, h: 0.9, fontSize: 17, valign: 'middle' });
    txt(s, c[2], { x: 10.9, y, w: 1.6, h: 0.9, fontSize: 13, color: C.accent5, valign: 'middle', align: 'right' });
  });
  txt(s, 'Avaliação formativa: não vale nota hoje. Na Aula 4, este programa ganha a leitura da ficha e as contas.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 16, bold: true, color: C.accent2 });
  s.addNotes('Lista de verificação: Avaliacao/Criterios_e_Instrumentos_Aula_003.md. Na AT07, C1 e C4 não se aplicam. O C2 treina o critério LOG-SA1-CR05, cobrado na Aula 4.');

  // 35 — Conferir juntos
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Vamos conferir juntos', { placeholder: 'title' });
  ['A Lista de Erros está vazia?', 'Cada linha da tela tem o seu Console.WriteLine, na ordem?', 'Os acentos e os espaços estão iguais aos da tela esperada?', 'O pseudocódigo da Aula 2 está no fim, com //?'].forEach((t, i) => {
    const y = 1.55 + i * 1.12;
    cartao(s, 0.6, y, 8.0, 0.92);
    circuloIcone(s, 'FaCheck', 0.82, y + 0.15, 0.62, C.accent3);
    txt(s, t, { x: 1.65, y, w: 6.8, h: 0.92, fontSize: 17, valign: 'middle' });
  });
  cartao(s, 9.0, 1.55, 3.7, 4.28, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaSearch', 9.3, 1.8, 0.8, C.accent2);
  txt(s, 'Confira', { x: 10.3, y: 1.8, w: 2.2, h: 0.8, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Compare a sua tela com a do projetor, linha por linha. Qual erro deu mais trabalho hoje?', { x: 9.3, y: 2.85, w: 3.2, h: 2.8, fontSize: 16 });
  s.addNotes('Abra Material_do_Docente/Gabaritos/Codigo/AT05_BoasVindasTurno no Visual Studio e execute no projetor. Peça a dois alunos que contem o erro que mais deu trabalho e como resolveram, sem expor quem não terminou.');

  // 36 — Semáforo
  s = novo('ATIVIDADE', 'Fechamento');
  s.addText('Autoavaliação: como você está?', { placeholder: 'title' });
  [['Sei sozinho', C.accent3], ['Sei com ajuda', C.accent6], ['Ainda não sei', C.accent4]].forEach((c, j) => {
    txt(s, c[0], { x: 7.75 + j * 1.7, y: 1.45, w: 1.6, h: 0.5, fontSize: 14, bold: true, align: 'center', color: C.text2 });
  });
  ['Explicar a diferença entre compilada e interpretada', 'Criar e executar um projeto no Visual Studio', 'Escrever mensagens com Console.WriteLine', 'Corrigir um erro com a Lista de Erros'].forEach((o, i) => {
    const y = 2.05 + i * 1.0;
    cartao(s, 0.6, y, 12.1, 0.85);
    txt(s, o, { x: 0.9, y, w: 6.6, h: 0.85, fontSize: 18, valign: 'middle' });
    [C.accent3, C.accent6, C.accent4].forEach((cor, j) => {
      s.addShape(pres.shapes.OVAL, { x: 8.3 + j * 1.7, y: y + 0.17, w: 0.5, h: 0.5, fill: { color: cor }, line: { type: 'none' }, objectName: 'Semáforo' });
    });
  });
  txt(s, 'Levante a mão na cor que representa você em cada item.', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 15, color: C.accent5 });
  s.addNotes('Conte as mãos por cor e anote. Item com mais de 5 vermelhos é retomado no início da Aula 4.');

  // 37 — Próxima aula
  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: o programa lê a ficha e faz as contas', { placeholder: 'title' });
  s.addText('Variáveis, tipos de dados e os cálculos do turno: é a entrega da SA1. Guarde o projeto AT05_BoasVindasTurno.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCalculator', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Hoje o programa fala. Na próxima aula, ele calcula.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('A Aula 4 tem a avaliação somativa da SA1 (prova prática), conforme o plano de ensino aprovado. Confira nas pastas LOG\\Aula03 os projetos da AT05 ou da AT07.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
