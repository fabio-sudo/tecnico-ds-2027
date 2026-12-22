// Gera a apresentação da Aula 6 de LOG (LOG-A006): Aula_006/Apresentacao.pptx
// Uso: node slides_log_a006.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código lido dos Program.cs testados (codigo_a006.py,
// .NET 10, 22/12/2026); fluxogramas reais do draw.io (capturas_a006.py); telas reais do Terminal e do Visual Studio (telas_a006.py).
// As respostas das rodadas da AT01 e da correção da AT05 ficam só nas anotações (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_006');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a006_slides');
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
pres.title = 'LOG — Aula 6: decisões com if/else, operadores lógicos e tabela-verdade';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A006';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 6 — Decisões: if/else e operadores lógicos · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
    'FaShapes', 'FaFlag', 'FaBook', 'FaMicrophone', 'FaLanguage', 'FaTerminal', 'FaPlay',
    'FaHeart', 'FaCoins', 'FaStopwatch', 'FaPercentage', 'FaCodeBranch', 'FaBoxOpen', 'FaLock', 'FaTag', 'FaHashtag', 'FaUserCheck', 'FaInbox', 'FaFont',
    'FaGitAlt', 'FaHistory', 'FaThermometerHalf', 'FaWaveSquare', 'FaBatteryQuarter', 'FaTrafficLight', 'FaServer', 'FaCopy',
    'FaNetworkWired', 'FaCamera', 'FaEye', 'FaFolder', 'FaUserEdit', 'FaExchangeAlt', 'FaCheckCircle', 'FaLinux', 'FaFileCode', 'FaBan',
    'FaTrophy', 'FaLayerGroup', 'FaSitemap', 'FaToggleOn', 'FaBalanceScale', 'FaBasketballBall', 'FaStar', 'FaQuestionCircle', 'FaCheckDouble'];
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
const VS = { controle: 'D8A0DF', fundo: '1E1E1E', comentario: '57A64A', texto: 'D69D85', tipo: '4EC9B0', metodo: 'DCDCAA', normal: 'DCDCDC', palavra: '569CD6', numero: 'B5CEA8', variavel: '9CDCFE' };
function trechosCs(linha) {
  if (linha.trim() === '') return [{ text: ' ', options: { color: VS.normal } }];
  const runs = [];
  const re = /(\/\/.*$)|(\$?"[^"]*"?)|\b(int|double|string|const|bool|true|false)\b|\b(Console|Convert)\b|\b(WriteLine|Write|ReadLine|ToInt32|ToDouble)\b|\b(\d+(?:\.\d+)?)\b|\b(if|else)\b|\b([a-z][A-Za-z0-9]*)\b/g;
  let i = 0;
  let m;
  while ((m = re.exec(linha))) {
    if (m.index > i) runs.push({ text: linha.slice(i, m.index), options: { color: VS.normal } });
    const cor = m[1] ? VS.comentario : m[2] ? VS.texto : m[3] ? VS.palavra : m[4] ? VS.tipo : m[5] ? VS.metodo : m[6] ? VS.numero : m[7] ? VS.controle : VS.variavel;
    runs.push({ text: m[0], options: { color: cor } });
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


// ---------- tabelas ----------
function tabela(s, linhas, x, y, w, colW, o = {}) {
  const tam = o.tam || 15;
  s.addTable(linhas.map((l, i) => l.map((c, j) => ({ text: c, options: {
    bold: i === 0 || (o.negritoCol0 && j === 0), fontFace: (o.monoCol !== undefined && j === o.monoCol && i > 0) ? 'Courier New' : 'Calibri',
    color: i === 0 ? 'FFFFFF' : '1B2430', fill: { color: i === 0 ? '0B4F9C' : (o.destaque && o.destaque.includes(i) ? 'FDEBD9' : (i % 2 ? 'FFFFFF' : 'F5F8FC')) } } }))),
  { x, y, w, colW, fontSize: tam, border: { type: 'solid', pt: 0.75, color: 'D0D5DD' }, rowH: o.rowH || 0.5, valign: 'middle', margin: [0.04, 0.1, 0.04, 0.1] });
}

// ---------- slides ----------
const T = (n) => path.join(FERR, n);
const AI = (n) => path.join(AULA, 'img', n);

function terminal(s, linhas, x, y, w, h, tam = 14) {
  // Trecho de Terminal (PowerShell no Terminal do Windows): fundo preto, prompt cinza e comando em branco.
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: '0C0C0C' }, line: { color: '5B6B7F', width: 1 }, objectName: 'Terminal' });
  const runs = [];
  linhas.forEach((l, k) => {
    const fim = k < linhas.length - 1;
    const m = l.match(/^(PS [^>]*> )(.*)$/);
    if (m) {
      runs.push({ text: m[1], options: { color: 'CCCCCC' } });
      runs.push({ text: m[2] || ' ', options: { color: 'FFFFFF', bold: true, breakLine: fim } });
    } else {
      runs.push({ text: l === '' ? ' ' : l, options: { color: /^\s*(new file|modified)/.test(l) ? '16C60C' : 'CCCCCC', breakLine: fim } });
    }
  });
  s.addText(runs, { x: x + 0.2, y: y + 0.15, w: w - 0.4, h: h - 0.3, fontFace: 'Courier New', fontSize: tam, valign: 'top', margin: 0, isTextBox: true, paraSpaceAfter: 2 });
}

function faixa(s, x, y, w, h, nome, regra, cor, fundo) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.1, fill: { color: fundo }, line: { color: cor, width: 2 }, objectName: 'Faixa ' + nome });
  txt(s, nome, { x: x + 0.3, y, w: 2.6, h, fontSize: 24, bold: true, color: cor, valign: 'middle' });
  txt(s, regra, { x: x + 3.0, y, w: w - 3.3, h, fontSize: 19, valign: 'middle' });
}

// ---------- Aula 6: utilidades ----------
const CF = (p, de = 1, ate = 999) => fs.readFileSync(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs'), 'utf8')
  .replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n').slice(de - 1, ate);
const DOC = (n) => path.join(AULA, 'Material_do_Docente', 'img', n);
const BLD = (n) => path.join(__dirname, 'build', 'a006', n);
const semComentarios = (ls) => ls.filter((l) => !l.trim().startsWith('//')).filter((l, i, a) => !(l.trim() === '' && (i === 0 || a[i - 1].trim() === '')));
async function recortePx(origem, nome, left, top, width, height) {
  const destino = path.join(BUILD, nome);
  fs.mkdirSync(BUILD, { recursive: true });
  await sharp(origem).extract({ left, top, width, height }).png().toFile(destino);
  return destino;
}

function tamanhoLinha(texto, largura, max = 30) {
  // Courier New: cada caractere ocupa cerca de 0,6 do tamanho da fonte.
  return Math.max(16, Math.min(max, Math.floor(largura / (texto.length * 0.6 / 72))));
}

function rodada(n, valores, condicao, notas) {
  const s = novo('ATIVIDADE', 'Verdadeiro ou falso');
  s.addText(`Rodada ${n} de 10`, { placeholder: 'title' });
  chip(s, '30 segundos para a equipe · ao sinal, todos levantam V ou F', 0.6, 1.38, 6.4, C.accent5);
  cartao(s, 0.6, 2.1, 4.3, 4.0);
  circuloIcone(s, 'FaTag', 0.9, 2.35, 0.7, C.accent1);
  txt(s, 'Os valores', { x: 1.75, y: 2.35, w: 3, h: 0.7, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  txt(s, valores.map((v, k) => ({ text: v, options: { breakLine: k < valores.length - 1 } })),
    { x: 0.9, y: 3.35, w: 3.8, h: 2.5, fontFace: 'Courier New', fontSize: tamanhoLinha(valores.reduce((a, b) => (a.length > b.length ? a : b)), 3.6, 24), paraSpaceAfter: 10 });
  cartao(s, 5.2, 2.1, 7.5, 4.0);
  circuloIcone(s, 'FaQuestion', 5.5, 2.35, 0.7, C.accent2);
  txt(s, 'A condição', { x: 6.35, y: 2.35, w: 4, h: 0.7, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, [condicao], 5.5, 3.3, 6.9, 1.2, tamanhoLinha(condicao, 6.3), 'middle');
  txt(s, 'Verdadeira (V) ou falsa (F)?', { x: 5.5, y: 4.85, w: 6.9, h: 0.8, fontSize: 26, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  s.addNotes(notas);
  return s;
}

function tabelaVazia(cab, linhas, larg) {
  return [cab, ...linhas.map((l) => l.concat(Array(cab.length - l.length).fill('')))];
}

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Abertura e devolutiva (slides 1 a 5)
  pres.addSection({ title: 'Abertura' });
  s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 6', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Decisões: if/else e operadores lógicos', { placeholder: 'title' });
  s.addText('Verdadeiro ou falso, E e OU, a tabela-verdade, o losango e a faixa CRÍTICO da prensa P-07', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Alerta de condição da prensa P-07', { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Verdadeiro ou falso', 'if/else em C#', 'A SA2: CRÍTICO ou não'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 3: 3 min. Recorte definido pelo docente responsável em 22/12/2026: só CRÍTICO ou não (if/else com ||; a faixa ATENÇÃO e o else if, conhecimento 3.4.3, ficam para a Aula 7); gameficação com cartões V/F por equipe, sem aplicativo; a recusa de leituras inválidas fica para a Aula 7; o código da SA2 entra no repositório da SA1, como projeto novo na mesma solução. Avaliação formativa (plano de ensino, linha LOG-A006: evidência "Fluxograma com decisões").');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomada', '20 min', 'A tabela das faixas e o seu repositório', C.accent1, 'FaHistory'],
    ['V ou F?', '35 min', 'E, OU, NÃO e o jogo dos cartões', C.accent3, 'FaToggleOn'],
    ['if/else', '50 min', 'O programa escolhe o caminho', C.accent3, 'FaCode'],
    ['O losango', '45 min', 'A decisão no fluxograma', C.accent3, 'FaProjectDiagram'],
    ['A SA2', '50 min', 'A prensa P-07: CRÍTICO ou não', C.accent2, 'FaIndustry'],
    ['Fechamento', '25 min', 'Correção, histórico e semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 2.05;
    cartao(s, x, 1.6, 1.9, 3.7, { line: i === 4 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.2, 1.85, 0.7, b[3]);
    txt(s, b[1], { x: x + 0.95, y: 1.9, w: 0.9, h: 0.6, fontSize: 15, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[0], { x: x + 0.2, y: 2.75, w: 1.55, h: 0.85, fontSize: 17, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.2, y: 3.65, w: 1.55, h: 1.5, fontSize: 14 });
  });
  chip(s, 'Intervalo de 15 min depois do if/else (não conta na carga horária)', 2.6, 5.65, 8.1, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.3, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Blocos: E1 retomada (20 min); E2 condições, tabela-verdade e AT01 (35 min); E3 if e if/else, demonstração e AT02 (50 min); intervalo de 15 min; E4 losango, AT03 e AT04 (45 min); E5 SA2 e AT05 (50 min); E6 fechamento (25 min). 20 + 35 + 50 + 45 + 50 + 25 = 225 min letivos.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Jogo: verdadeiro ou falso?', 'Equipes, cartões', '18 min', 'FaTrophy', C.accent1],
    ['O bônus do artilheiro', 'Visual Studio, junto', '25 min', 'FaFutbol', C.accent3],
    ['O fluxograma do bônus', 'draw.io', '20 min', 'FaProjectDiagram', C.accent3],
    ['Caça aos erros no basquete 3x3', 'Em dupla', '18 min', 'FaBasketballBall', C.accent1],
    ['A P-07: CRÍTICO ou não', 'SA2, individual', '53 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 13, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 17, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 13, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Cada atividade começa com um slide que diz ' }, { text: 'o que vai ser ensinado', options: { bold: true, color: C.accent1 } }, { text: ', ' }, { text: 'a ferramenta', options: { bold: true, color: C.accent3 } }, { text: ' e ' }, { text: 'o que esperamos de você', options: { bold: true, color: C.accent2 } }, { text: '.' }],
    { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 17, valign: 'middle' });
  s.addNotes('AT06 (quando a prensa está NORMAL?) é a complementar, para quem terminar a AT05 antes. AT07 (roteiro da AT05 com as telas esperadas) é a de apoio, por indicação do docente. O semáforo e os cartões da AT01 estão no fim do caderno.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Retomada: a tabela das faixas da P-07', { placeholder: 'title' });
  faixa(s, 0.6, 1.55, 7.4, 1.05, 'CRÍTICO', 'temperatura ≥ 85 °C\nou vibração ≥ 11 mm/s', C.accent4, 'FBEAEA');
  faixa(s, 0.6, 2.75, 7.4, 1.05, 'ATENÇÃO', 'temperatura ≥ 70 °C\nou vibração ≥ 7 mm/s', 'B9770E', 'FEF5E0');
  faixa(s, 0.6, 3.95, 7.4, 1.05, 'NORMAL', 'nos demais casos', C.accent3, 'E8F4EC');
  txt(s, 'Limites didáticos da SA2 (LOG-SA2, seção 9): não são norma técnica.', { x: 0.6, y: 5.2, w: 7.4, h: 0.4, fontSize: 14, italic: true, color: C.accent5 });
  cartao(s, 8.4, 1.55, 4.3, 2.35);
  circuloIcone(s, 'FaSearch', 8.65, 1.75, 0.7, C.accent2);
  txt(s, 'As leituras com mais erros na turma', { x: 9.5, y: 1.7, w: 3.05, h: 0.8, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Leitura ___ · Leitura ___ · Leitura ___', { x: 8.65, y: 2.75, w: 3.9, h: 0.9, fontSize: 16, valign: 'middle' });
  cartao(s, 8.4, 4.1, 4.3, 2.35);
  circuloIcone(s, 'FaTrafficLight', 8.65, 4.3, 0.7, C.accent4);
  txt(s, 'O semáforo da Aula 5', { x: 9.5, y: 4.25, w: 3.05, h: 0.8, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'A frase com mais vermelhos: ________________', { x: 8.65, y: 5.25, w: 3.9, h: 0.9, fontSize: 15, valign: 'middle' });
  txt(s, 'Hoje, essas perguntas de sim ou não viram código C#.', { x: 0.6, y: 5.8, w: 7.4, h: 0.6, fontSize: 18, bold: true, color: C.accent1 });
  s.addNotes('E1, 8 min. Devolva as fichas da AT05 da Aula 5 (5 min) e escreva no quadro as leituras com mais erros, sem dizer quem errou. Elas voltam na Parte A da AT05 de hoje. Depois, a frase do semáforo da Aula 5 com mais vermelhos (3 min): se for sobre o Git, repita no projetor o ciclo git status, git add, git commit, git log. (Critérios da Aula 6, seção 6.)');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Confira o seu repositório da SA1', { placeholder: 'title' });
  terminal(s, ['PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git log --oneline', 'PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git status'], 0.6, 1.5, 12.1, 0.95, 15);
  await imagem(s, T('git_13_sa1_antes_da_sa2.png'), 0.6, 2.7, 7.6, 2.6, 'Tela real: git log com 3 commits e git status com working tree clean', { esquerda: true, topo: true });
  cartao(s, 8.6, 2.7, 4.1, 3.6);
  txt(s, 'Está pronto quando...', { x: 8.85, y: 2.85, w: 3.6, h: 0.5, fontSize: 17, bold: true, color: C.text2 });
  txt(s, lista(['o git log mostra os 3 commits da Aula 5', 'o git status diz working tree clean', 'a pasta LOG\\Aula06 está criada, com os arquivos da aula']), { x: 8.85, y: 3.45, w: 3.6, h: 2.7, fontSize: 15, paraSpaceAfter: 8 });
  txt(s, 'Os códigos dos commits são diferentes em cada computador.', { x: 0.6, y: 5.6, w: 7.6, h: 0.5, fontSize: 14, italic: true, color: C.accent5 });
  s.addNotes('E1, 9 min. Todos abrem o Terminal na pasta da solução da SA1 e digitam os dois comandos. Confira a lista R1 a R6 (Critérios da Aula 5, seção 2) de quem não foi conferido na Aula 5. Quem estiver sem os 3 commits: anote o nome; esse aluno faz a AT07 da Aula 5 no começo da E5, antes da Parte B da AT05 de hoje. Peça que todos criem LOG\\Aula06 e descompactem o .zip da aula nela.');

  // ===== E2 — Verdadeiro ou falso (slides 6 a 24)
  pres.addSection({ title: 'Verdadeiro ou falso' });
  s = novo('CONTEUDO', 'Verdadeiro ou falso');
  s.addText('Perguntas que o computador responde', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 4.6, 4.9, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaGamepad', 0.9, 1.8, 0.8, C.accent1);
  txt(s, 'Uma condição é uma pergunta de sim ou não.', { x: 0.9, y: 2.8, w: 4.0, h: 1.0, fontSize: 20, bold: true, color: C.text2 });
  txt(s, [{ text: 'A resposta é ' }, { text: 'true', options: { bold: true, fontFace: 'Courier New', color: C.accent3 } }, { text: ' (verdadeiro) ou ' }, { text: 'false', options: { bold: true, fontFace: 'Courier New', color: C.accent4 } }, { text: ' (falso).' }], { x: 0.9, y: 3.9, w: 4.0, h: 0.9, fontSize: 17 });
  txt(s, [{ text: 'Em C#, esse tipo de valor é o ' }, { text: 'bool', options: { bold: true, fontFace: 'Courier New' } }, { text: '.' }], { x: 0.9, y: 4.9, w: 4.0, h: 0.6, fontSize: 17 });
  txt(s, 'Exemplo: as vidas do jogador valem 3', { x: 5.6, y: 1.55, w: 7.1, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  tabela(s, [['Operador', 'Pergunta', 'Exemplo', 'Com vidas = 3'],
    ['>', 'é maior que?', 'vidas > 0', 'true'],
    ['>=', 'é maior ou igual a?', 'vidas >= 3', 'true'],
    ['<', 'é menor que?', 'vidas < 3', 'false'],
    ['<=', 'é menor ou igual a?', 'vidas <= 1', 'false'],
    ['==', 'é igual a?', 'vidas == 0', 'false'],
    ['!=', 'é diferente de?', 'vidas != 0', 'true']], 5.6, 2.05, 7.1, [1.3, 2.3, 1.9, 1.6], { tam: 16, rowH: 0.6, monoCol: 2 });
  s.addNotes('E2, 3 min. Pergunte: "o que o jogo precisa saber para mostrar GAME OVER?" (se as vidas acabaram). Leia a tabela com vidas = 3 (Material Teórico, seção 2). Os operadores relacionais não aparecem nominalmente no item 3.3 da ementa: são conhecimento instrumental para 3.4 Condicionais (LOG-SA2, seção 17).');

  s = novo('CONTEUDO', 'Verdadeiro ou falso');
  s.addText('Dois cuidados', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.9, 4.1);
  selo(s, 1, 0.85, 1.8, 0.7, C.accent1);
  txt(s, 'O = guarda, o == pergunta', { x: 1.75, y: 1.8, w: 4.6, h: 0.7, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['vidas = 3;     // guarda 3 na variável', 'vidas == 3     // pergunta: vale 3?'], 0.85, 2.8, 5.4, 1.1, 15, 'middle');
  txt(s, 'No if, a pergunta usa ==. Com um = só, o programa não compila (erro CS0029).', { x: 0.85, y: 4.15, w: 5.4, h: 1.2, fontSize: 16 });
  cartao(s, 6.8, 1.55, 5.9, 4.1);
  selo(s, 2, 7.05, 1.8, 0.7, C.accent2);
  txt(s, 'No limite: >= inclui, > não inclui', { x: 7.95, y: 1.8, w: 4.6, h: 0.7, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  tabela(s, [['Energia', 'energia <= 25', 'energia < 25'], ['25', 'true', 'false'], ['26', 'false', 'false']], 7.05, 2.8, 5.4, [1.4, 2.0, 2.0], { tam: 16, rowH: 0.55 });
  txt(s, 'É no valor exato do limite que mais acontecem erros.', { x: 7.05, y: 4.65, w: 5.4, h: 0.9, fontSize: 16, bold: true, color: C.accent2 });
  cartao(s, 0.6, 5.9, 12.1, 0.8, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 0.8, 5.98, 0.64, C.accent6);
  txt(s, 'Leia em voz alta: == é "é igual a?", >= é "é maior ou igual a?".', { x: 1.65, y: 5.9, w: 10.9, h: 0.8, fontSize: 17, valign: 'middle' });
  s.addNotes('E2, 3 min. Escreva no quadro vidas = 3; e vidas == 3 e pergunte qual dos dois pergunta. O erro CS0029 ("Não é possível converter implicitamente tipo int em bool") foi testado: _fontes/erros_a006.py. No limite, retome a barra de energia da Aula 5: 25 é "menor ou igual a 25".');

  s = novo('CONTEUDO', 'Verdadeiro ou falso');
  s.addText('Juntando perguntas: E, OU, NÃO', { placeholder: 'title' });
  [['&&', 'E', 'as duas condições são verdadeiras', ['moedas >= 100', '&& energia > 0'], 'Passa de fase', C.accent1],
    ['||', 'OU', 'pelo menos uma é verdadeira', ['amarelos >= 2', '|| vermelhos >= 1'], 'É expulso', C.accent2],
    ['!', 'NÃO', 'a condição é falsa (inverte)', ['!(vidas == 0)'], 'Ainda tem vidas', C.accent3]].forEach((o, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 4.9);
    txt(s, o[0], { x: x + 0.3, y: 1.75, w: 1.6, h: 1.1, fontFace: 'Courier New', fontSize: 48, bold: true, color: o[5], valign: 'middle' });
    txt(s, o[1], { x: x + 1.9, y: 1.75, w: 1.7, h: 1.1, fontSize: 30, bold: true, color: C.text2, valign: 'middle' });
    txt(s, [{ text: 'É verdadeiro quando ' }, { text: o[2], options: { bold: true } }], { x: x + 0.3, y: 3.0, w: 3.3, h: 1.0, fontSize: 16 });
    codigo(s, o[3], x + 0.3, 4.0, 3.25, 1.0, 16, 'middle');
    txt(s, o[4], { x: x + 0.3, y: 5.2, w: 3.3, h: 0.5, fontSize: 15, italic: true, color: C.accent5 });
  });
  s.addNotes('E2, 3 min. Leia os três operadores com os exemplos (Material Teórico, seção 3). Mostre no teclado onde fica a barra vertical: nos teclados ABNT2, na tecla à esquerda do Z, com Shift. São duas barras: ||.');

  s = novo('CONTEUDO', 'Verdadeiro ou falso');
  s.addText('E ou OU? Leia a regra em voz alta', { placeholder: 'title' });
  [['FaCoins', 'Passa de fase quem juntou 100 moedas E ainda tem energia.', 'As duas precisam acontecer', '&&', C.accent1],
    ['FaFutbol', 'É expulso quem recebeu 2 cartões amarelos OU 1 vermelho.', 'Basta uma', '||', C.accent2]].forEach((r, i) => {
    const y = 1.6 + i * 2.25;
    cartao(s, 0.6, y, 12.1, 2.0);
    circuloIcone(s, r[0], 0.9, y + 0.55, 0.9, r[4]);
    txt(s, r[1], { x: 2.1, y: y + 0.2, w: 6.6, h: 1.6, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
    txt(s, r[2], { x: 8.9, y: y + 0.2, w: 2.3, h: 1.6, fontSize: 17, valign: 'middle' });
    txt(s, r[3], { x: 11.2, y: y + 0.2, w: 1.3, h: 1.6, fontFace: 'Courier New', fontSize: 40, bold: true, color: r[4], valign: 'middle', align: 'center' });
  });
  cartao(s, 0.6, 6.15, 12.1, 0.62, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaKeyboard', 0.75, 6.2, 0.52, C.accent5);
  txt(s, 'A barra vertical | fica, nos teclados ABNT2, na tecla à esquerda do Z, com Shift. O OU tem duas: ||', { x: 1.45, y: 6.15, w: 11.1, h: 0.62, fontSize: 15, valign: 'middle' });
  s.addNotes('E2, 3 min. Leia cada regra e peça que a turma responda junto: "as duas" ou "basta uma". Confira a tecla nos teclados do laboratório (Guia do docente, seção 2).');

  s = novo('CONTEUDO', 'Verdadeiro ou falso');
  s.addText('A tabela-verdade', { placeholder: 'title' });
  tabela(s, [['A', 'B', 'A && B (E)', 'A || B (OU)'], ['V', 'V', 'V', 'V'], ['V', 'F', 'F', 'V'], ['F', 'V', 'F', 'V'], ['F', 'F', 'F', 'F']],
    0.6, 1.6, 7.4, [1.3, 1.3, 2.4, 2.4], { tam: 22, rowH: 0.78 });
  tabela(s, [['A', '!A (NÃO)'], ['V', 'F'], ['F', 'V']], 8.5, 1.6, 4.2, [1.6, 2.6], { tam: 22, rowH: 0.78 });
  chip(s, 'E: só dá V quando as duas são V', 0.6, 5.85, 5.9, C.accent1);
  chip(s, 'OU: só dá F quando as duas são F', 6.8, 5.85, 5.9, C.accent2);
  txt(s, 'Com duas condições, são 4 combinações.', { x: 8.5, y: 4.25, w: 4.2, h: 1.0, fontSize: 16, italic: true, color: C.accent5 });
  s.addNotes('E2, 3 min. Monte a tabela no quadro com a turma antes de mostrar este slide, linha por linha. Deixe a tabela do quadro até o fim da aula: ela é usada na conferência das rodadas da AT01 (Material Teórico, seção 4).');

  s = novo('CONTEUDO', 'Verdadeiro ou falso');
  s.addText('Exemplo: o jogador é expulso?', { placeholder: 'title' });
  txt(s, 'Regra simplificada do exemplo: expulso com 2 amarelos OU 1 vermelho.', { x: 0.6, y: 1.5, w: 12.1, h: 0.5, fontSize: 17, color: C.accent5 });
  tabela(s, [['Amarelos ≥ 2?', 'Vermelhos ≥ 1?', 'Expulso? (OU)', 'Um jogador assim'],
    ['V', 'V', 'V', '2 amarelos e 1 vermelho'],
    ['V', 'F', 'V', '2 amarelos, nenhum vermelho'],
    ['F', 'V', 'V', '0 amarelos e 1 vermelho'],
    ['F', 'F', 'F', '1 amarelo, nenhum vermelho']], 0.6, 2.15, 12.1, [2.6, 2.6, 2.4, 4.5], { tam: 19, rowH: 0.72 });
  circuloIcone(s, 'FaFutbol', 0.6, 5.95, 0.65, C.accent3);
  txt(s, 'Cada linha da tabela é um jogador diferente. Só o último continua em quadra.', { x: 1.45, y: 5.95, w: 11.2, h: 0.65, fontSize: 17, valign: 'middle' });
  s.addNotes('E2, 2 min. Para cada linha, peça um exemplo de jogador antes de mostrar a última coluna (Material Teórico, seção 4).');

  aberturaAtividade('Verdadeiro ou falso', { n: 1, titulo: 'Jogo: verdadeiro ou falso?', formato: 'Equipes de 4 · cartões V, F, E e OU · 18 min',
    ensinado: ['O resultado de condições com >, >=, ==, != e !', 'O E e o OU na tabela-verdade', 'Escolher E ou OU lendo a regra'],
    ferramenta: ['Os cartões da equipe (fim do caderno)', 'As rodadas nos slides', 'O placar no quadro'], icone: 'FaTrophy',
    esperado: ['A equipe acerta 8 das 10 rodadas', 'Explica a resposta quando é chamada'],
    conduzir: '30 segundos por rodada; ao sinal, todas as equipes levantam o cartão juntas; uma equipe explica a resposta.',
    notas: 'AT01, 18 min (formativa; gameficação, MSEP p. 123). O placar é só do jogo: não vira nota nem menção. As respostas estão nas anotações de cada rodada e no Gabarito, seção 1. Anote as rodadas com mais erros (Critérios, seção 3).' });

  s = novo('ATIVIDADE', 'Verdadeiro ou falso');
  s.addText('As regras do jogo', { placeholder: 'title' });
  passos(s, ['Formem equipes de 4. Cada equipe recorta um jogo de cartões: V, F, E e OU.',
    'Em cada rodada, o slide mostra os valores e uma condição em C#.',
    'A equipe tem 30 segundos para conversar.',
    'Ao sinal "3, 2, 1, já!", todas as equipes levantam V ou F ao mesmo tempo.',
    'Cada acerto vale 1 ponto. Uma equipe é chamada para explicar a resposta.',
    'Na rodada bônus, a equipe levanta E ou OU.'], 0.6, 1.5, 8.6, 0.72, 0.84, 16);
  cartao(s, 9.5, 1.5, 3.2, 4.9, { fill: C.background1 });
  circuloIcone(s, 'FaTrophy', 10.55, 1.8, 1.1, C.accent6);
  txt(s, 'O placar é só do jogo: não vale nota.', { x: 9.75, y: 3.15, w: 2.7, h: 1.3, fontSize: 17, bold: true, color: C.text2, align: 'center' });
  txt(s, 'Empate: pergunta de desempate do docente.', { x: 9.75, y: 4.6, w: 2.7, h: 1.2, fontSize: 15, align: 'center', color: C.accent5 });
  s.addNotes('AT01, 2 min. Combine o sinal antes da primeira rodada. Pergunta de desempate (Gabarito, seção 1): com gols = 3, qual é o resultado de gols >= 3 && gols <= 3? Resposta: V.');

  const RODADAS = [
    [['vidas = 3'], 'vidas > 0', 'V', '3 é maior que 0.'],
    [['pontos = 21'], 'pontos >= 21', 'V', '"Maior ou igual": 21 é igual a 21.'],
    [['pontos = 21'], 'pontos > 21', 'F', '21 não é maior que 21. É a pegadinha do limite: compare com a rodada 2.'],
    [['gols = 2'], 'gols == 3', 'F', '2 não é igual a 3.'],
    [['energia = 0'], 'energia != 0', 'F', 'A energia é 0, então "é diferente de 0?" é falso.'],
    [['moedas = 120', 'energia = 0'], 'moedas >= 100 && energia > 0', 'F', 'V E F = F. É o exemplo do "Passa de fase?".'],
    [['amarelos = 1', 'vermelhos = 1'], 'amarelos >= 2 || vermelhos >= 1', 'V', 'F OU V = V: o vermelho basta.'],
    [['minutos = 10', 'pontos = 15'], 'minutos >= 10 && pontos >= 21', 'F', 'V E F = F. Prepara o erro da AT04.'],
    [['nivel = 5'], '!(nivel == 5)', 'F', 'nivel == 5 é V; o ! inverte para F.'],
    [['temperatura = 85.0', 'vibracao = 2.0'], 'temperatura >= 85 || vibracao >= 11', 'V', 'V OU F = V. É a leitura 5 da P-07: CRÍTICO.'],
  ];
  RODADAS.forEach((r, i) => rodada(i + 1, r[0], r[1],
    `AT01, rodada ${i + 1} (cerca de 1 min). RESPOSTA: ${r[2]}. Por quê: ${r[3]} Leia o slide, dê 30 segundos, dê o sinal, diga a resposta, marque o placar e peça a uma equipe que explique (varie a equipe). Quando travar, aponte a linha da tabela-verdade no quadro.`));

  s = novo('ATIVIDADE', 'Verdadeiro ou falso');
  s.addText('Rodada bônus: E ou OU?', { placeholder: 'title' });
  chip(s, 'Levante o cartão E ou OU para cada regra', 0.6, 1.38, 5.6, C.accent5);
  [['A', 'Para entrar no time da escola, o aluno precisa estar matriculado ___ ter a autorização dos responsáveis.', 'FaUsers'],
    ['B', 'A partida de basquete 3x3 termina quando o tempo chega a 10 minutos ___ quando um time chega a 21 pontos.', 'FaBasketballBall'],
    ['C', 'A prensa P-07 está NORMAL quando a temperatura é menor que 70 °C ___ a vibração é menor que 7 mm/s.', 'FaIndustry']].forEach((r, i) => {
    const y = 2.0 + i * 1.6;
    cartao(s, 0.6, y, 12.1, 1.4);
    selo(s, r[0], 0.85, y + 0.3, 0.8, C.accent2);
    circuloIcone(s, r[2], 1.85, y + 0.35, 0.7, C.accent1);
    txt(s, r[1], { x: 2.8, y: y + 0.1, w: 9.7, h: 1.2, fontSize: 20, valign: 'middle' });
  });
  s.addNotes('AT01, rodada bônus, 3 min. RESPOSTAS: A = E (as duas coisas são exigidas); B = OU (basta uma; é a regra da AT04); C = E (os dois sensores precisam estar abaixo; é a AT06, não explique a fundo agora). Depois, 3 min de fechamento: anuncie a equipe vencedora e pergunte qual rodada foi a mais difícil e por quê.');

  // ===== E3 — if e if/else (slides 25 a 34)
  pres.addSection({ title: 'if e if/else' });
  s = novo('CONTEUDO', 'if e if/else');
  s.addText('if: fazer algo só quando a condição é verdadeira', { placeholder: 'title' });
  codigo(s, CF('Exemplo_BarraDeEnergia', 9, 12), 0.6, 1.6, 8.0, 2.2, 15, 'middle');
  [['1', 'A condição fica entre parênteses, logo depois do if.'], ['2', 'Os comandos que dependem dela ficam entre chaves { }.'], ['3', 'Não tem ponto e vírgula depois do ) do if.']].forEach((c, i) => {
    const y = 1.6 + i * 0.95;
    selo(s, c[0], 8.9, y + 0.14, 0.6, C.accent2);
    txt(s, c[1], { x: 9.7, y, w: 3.0, h: 0.88, fontSize: 15, valign: 'middle' });
  });
  cartao(s, 0.6, 4.6, 12.1, 1.8, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaBatteryQuarter', 0.9, 5.05, 0.9, C.accent4);
  txt(s, [{ text: 'Decisão simples. ', options: { bold: true, color: C.text2 } }, { text: 'Com energia 25, o aviso aparece. Com energia 80, a condição é falsa: o programa pula o bloco e segue em frente.' }],
    { x: 2.1, y: 4.65, w: 10.3, h: 1.7, fontSize: 18, valign: 'middle' });
  s.addNotes('E3, 4 min. Este é o if do Exemplo_BarraDeEnergia (Material Teórico, seção 5), conhecimento 3.4.1 Simples. Destaque os três detalhes. O ; depois do ) foi testado: num if sem else, compila com o aviso CS0642 e o bloco roda sempre.');

  s = novo('CONTEUDO', 'if e if/else');
  s.addText('if/else: um entre dois caminhos', { placeholder: 'title' });
  codigo(s, CF('Exemplo_BarraDeEnergia', 15, 22), 0.6, 1.6, 7.3, 3.4, 16, 'middle');
  cartao(s, 8.2, 1.6, 4.5, 3.4);
  circuloIcone(s, 'FaRandom', 8.45, 1.85, 0.8, C.accent1);
  txt(s, 'O else é o caminho do "não".', { x: 9.4, y: 1.85, w: 3.1, h: 0.8, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'O programa executa um dos dois blocos. Nunca os dois.', { x: 8.45, y: 2.95, w: 4.0, h: 1.8, fontSize: 18 });
  chip(s, 'Decisão composta: if com else', 0.6, 5.4, 5.6, C.accent1);
  txt(s, 'Pergunta: o programa pode mostrar PERIGO e OK ao mesmo tempo?', { x: 0.6, y: 6.0, w: 12.1, h: 0.6, fontSize: 17, italic: true, color: C.accent5 });
  s.addNotes('E3, 3 min. Conhecimento 3.4.2 Composta (Material Teórico, seção 6). Resposta da pergunta: não, só uma das duas mensagens aparece.');

  s = novo('CONTEUDO', 'if e if/else');
  s.addText('Exemplo: a barra de energia', { placeholder: 'title' });
  codigo(s, semComentarios(CF('Exemplo_BarraDeEnergia', 5, 24)), 0.6, 1.45, 7.0, 5.4, 13);
  txt(s, 'Duas execuções reais', { x: 7.9, y: 1.45, w: 4.8, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  consoleTela(s, ['Energia do personagem (0 a 100): 80', 'Barra: OK (verde)', 'Fim da verificação.'], 7.9, 2.0, 4.8, 1.55, 13);
  consoleTela(s, ['Energia do personagem (0 a 100): 25', 'Aviso: procure um item de cura!', 'Barra: PERIGO (vermelha)', 'Fim da verificação.'], 7.9, 3.8, 4.8, 1.85, 13);
  txt(s, 'Por que "Fim da verificação." aparece nas duas?', { x: 7.9, y: 5.9, w: 4.8, h: 0.8, fontSize: 15, italic: true, color: C.accent5 });
  s.addNotes('E3, 4 min. Projeto Codigo_Fonte/Exemplo_BarraDeEnergia (código lido do Program.cs testado, sem as linhas de comentário; saídas reais de 22/12/2026). Resposta: a última linha está fora dos dois if e roda sempre. Com 26, a barra fica verde. A terceira situação da Aula 5 (FIM DE JOGO) pede o else if, da Aula 7.');

  s = novo('CONTEUDO', 'if e if/else');
  s.addText('Demonstração: passa de fase?', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 4.2, 4.9, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaGamepad', 0.9, 1.8, 0.8, C.accent1);
  txt(s, 'A regra do jogo', { x: 1.85, y: 1.8, w: 2.8, h: 0.8, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Passa de fase quem juntou pelo menos 100 moedas e ainda tem energia.', { x: 0.9, y: 2.85, w: 3.7, h: 1.6, fontSize: 18 });
  txt(s, 'E ou OU?', { x: 0.9, y: 4.7, w: 3.7, h: 0.8, fontSize: 26, bold: true, color: C.accent2 });
  const demo = fs.readFileSync(path.join(AULA, 'Material_do_Docente', 'Demonstracao_PassaDeFase', 'Program.cs'), 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n').slice(4);
  codigo(s, demo.concat(['', '// a decisão: escrita agora, com a turma']), 5.1, 1.55, 7.6, 3.3, 15);
  cartao(s, 5.1, 5.1, 7.6, 1.35);
  circuloIcone(s, 'FaPlay', 5.35, 5.35, 0.8, C.accent3);
  txt(s, 'No Visual Studio, ao vivo. Antes de cada execução, a turma diz o que vai aparecer.', { x: 6.35, y: 5.1, w: 6.2, h: 1.35, fontSize: 16, valign: 'middle' });
  s.addNotes('Demonstração, 10 min com o slide 29 (Guia do docente, seção 3, E3). Projeto Material_do_Docente/Demonstracao_PassaDeFase copiado para LOG\\Demonstracao. 1) Execute com 120 e 50: só as duas perguntas aparecem. 2) Pergunte E ou OU (E). 3) Escreva, falando cada parte: if (moedas >= 100 && energia > 0) { Console.WriteLine("PASSOU DE FASE!"); } else { Console.WriteLine("Ainda não: tente de novo."); }. 4) Execute os 4 casos do próximo slide. Se der tempo: um ; depois do ) faz o programa não compilar, com o erro CS8641 "else não pode iniciar uma instrução" (teste real).');

  s = novo('CONTEUDO', 'if e if/else');
  s.addText('Passa de fase? O que vai aparecer?', { placeholder: 'title' });
  tabela(s, [['Moedas', 'Energia', 'moedas >= 100', 'energia > 0', 'O que aparece?'],
    ['120', '50', '', '', ''], ['100', '1', '', '', ''], ['99', '80', '', '', ''], ['150', '0', '', '', '']],
  0.6, 1.6, 12.1, [1.7, 1.7, 2.6, 2.4, 3.7], { tam: 20, rowH: 0.78 });
  circuloIcone(s, 'FaLightbulb', 0.6, 5.75, 0.7, C.accent6);
  txt(s, 'Preveja primeiro. Depois, o Visual Studio confere.', { x: 1.5, y: 5.75, w: 11, h: 0.7, fontSize: 18, valign: 'middle' });
  s.addNotes('Saídas reais (Exemplo_PassaDeFase, 22/12/2026): 120 e 50 → V, V, PASSOU DE FASE!; 100 e 1 → V, V, PASSOU DE FASE! (os dois limites); 99 e 80 → F, V, Ainda não: tente de novo.; 150 e 0 → V, F, Ainda não: tente de novo. Preencha a tabela no quadro, junto com a turma, a cada execução.');

  s = novo('CONTEUDO', 'if e if/else');
  s.addText('Exemplo: o jogador é expulso? (||)', { placeholder: 'title' });
  codigo(s, CF('Exemplo_CartoesFutsal', 5, 17), 0.6, 1.5, 7.4, 4.4, 13);
  txt(s, 'Duas execuções reais', { x: 8.4, y: 1.5, w: 4.3, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  consoleTela(s, ['Cartões amarelos: 0', 'Cartões vermelhos: 1', 'EXPULSO: o jogador sai da quadra.'], 8.4, 2.05, 4.3, 1.6, 13);
  consoleTela(s, ['Cartões amarelos: 1', 'Cartões vermelhos: 0', 'O jogador continua em quadra.'], 8.4, 3.9, 4.3, 1.6, 13);
  txt(s, 'No OU, basta uma condição verdadeira: 1 vermelho já expulsa.', { x: 0.6, y: 6.1, w: 12.1, h: 0.6, fontSize: 17, bold: true, color: C.accent2 });
  s.addNotes('E3, 4 min. Projeto Codigo_Fonte/Exemplo_CartoesFutsal (Material Teórico, seção 8). Pergunte antes de mostrar as telas: "0 amarelos e 1 vermelho: expulso?" (sim). Saídas reais de 22/12/2026.');

  aberturaAtividade('if e if/else', { n: 2, titulo: 'Prática guiada: o bônus do artilheiro', formato: 'Individual · no Visual Studio, junto com o docente · 25 min',
    ensinado: ['Escrever um if simples', 'Juntar a segunda condição com ||', 'Completar com o else e testar'],
    ferramenta: ['Visual Studio', 'Projeto AT02_BonusArtilheiro', 'Guia do Visual Studio, seção 10'], icone: 'FaLaptopCode',
    esperado: ['O programa compila', 'O resultado certo nos 5 casos da tabela'],
    conduzir: 'Um passo de cada vez, no projetor; execute depois de cada passo; só avance quando a maioria tiver executado.',
    notas: 'AT02, 25 min. Respostas no Gabarito, seção 2. Erros que vão aparecer: | com uma barra só (compila; peça a troca por ||); chave } faltando antes do else (CS1513 no fim do arquivo e CS8641 no else, teste real); "Fim da partida." dentro do else.' });

  s = novo('ATIVIDADE', 'if e if/else');
  s.addText('AT02 · Passo 1: a decisão simples', { placeholder: 'title' });
  txt(s, 'Regra do campeonato da escola (fictícia): ganha +10 pontos no ranking quem fez pelo menos 3 gols OU deu pelo menos 2 assistências.', { x: 0.6, y: 1.45, w: 12.1, h: 0.8, fontSize: 17, color: C.accent5 });
  txt(s, 'No lugar do comentário "// Escreva a decisão aqui", escreva:', { x: 0.6, y: 2.35, w: 12.1, h: 0.45, fontSize: 16, bold: true, color: C.text2 });
  codigo(s, ['if (gols >= 3)', '{', '    Console.WriteLine("Bônus do artilheiro: +10 pontos no ranking!");', '}'], 0.6, 2.9, 12.1, 1.75, 16, 'middle');
  cartao(s, 0.6, 4.95, 12.1, 1.5);
  circuloIcone(s, 'FaPlay', 0.85, 5.3, 0.8, C.accent3);
  txt(s, 'Execute e anote', { x: 1.85, y: 4.95, w: 2.4, h: 1.5, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['3 gols e 0 assistências: apareceu o bônus?', '1 gol e 2 assistências: apareceu? Pela regra, deveria?']), { x: 4.3, y: 4.95, w: 8.2, h: 1.5, fontSize: 17, valign: 'middle', paraSpaceAfter: 6 });
  s.addNotes('AT02, passo 1, 6 min (antes: 3 min para abrir o projeto e executar com 3 e 0, quando aparece só "Fim da partida."). Saídas reais: 3 e 0 → o bônus; 1 e 2 → só "Fim da partida.". Pergunte: pela regra, deveria haver bônus? Sim: falta a segunda condição.');

  s = novo('ATIVIDADE', 'if e if/else');
  s.addText('AT02 · Passos 2 e 3: o OU e o else', { placeholder: 'title' });
  selo(s, 2, 0.6, 1.55, 0.6, C.accent1);
  txt(s, 'Troque a primeira linha:', { x: 1.35, y: 1.55, w: 3.6, h: 0.6, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Execute com 1 e 2 (bônus?) e com 2 e 1 (o que aparece sobre o bônus?).', { x: 1.35, y: 2.2, w: 3.6, h: 1.0, fontSize: 15 });
  codigo(s, ['if (gols >= 3 || assistencias >= 2)'], 5.2, 1.55, 7.5, 0.8, 17, 'middle');
  selo(s, 3, 0.6, 3.35, 0.6, C.accent1);
  txt(s, 'Depois da } do if, escreva:', { x: 1.35, y: 3.35, w: 3.6, h: 0.6, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['else', '{', '    Console.WriteLine("Sem bônus nesta partida.");', '}'], 5.2, 2.6, 7.5, 1.85, 16, 'middle');
  cartao(s, 0.6, 4.8, 12.1, 1.6, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaExclamationTriangle', 0.9, 5.15, 0.9, C.accent2);
  txt(s, 'O else vem logo depois da chave } do if. A linha "Fim da partida." continua fora dos dois blocos.', { x: 2.1, y: 4.8, w: 10.3, h: 1.6, fontSize: 18, valign: 'middle' });
  s.addNotes('AT02, passos 2 (6 min) e 3 (5 min). Saídas reais: passo 2 com 1 e 2 → bônus; com 2 e 1 → só "Fim da partida." (não aparece nada sobre o bônus: falta o caminho do não). Passo 3: com 2 e 1 → "Sem bônus nesta partida." e "Fim da partida.".');

  s = novo('ATIVIDADE', 'if e if/else');
  s.addText('AT02 · A tabela de testes', { placeholder: 'title' });
  tabela(s, tabelaVazia(['Caso', 'Gols', 'Assistências', 'gols >= 3', 'assistencias >= 2', 'Mensagem que apareceu'],
    [['1', '3', '0'], ['2', '1', '2'], ['3', '2', '1'], ['4', '0', '0'], ['5', '4', '3']]), 0.6, 1.55, 12.1, [0.9, 1.0, 1.7, 1.7, 2.4, 4.4], { tam: 17, rowH: 0.66 });
  txt(s, 'Pergunta: em qual caso a mensagem "Fim da partida." não aparece? Por quê?', { x: 0.6, y: 5.75, w: 12.1, h: 0.7, fontSize: 17, italic: true, color: C.accent5 });
  s.addNotes('AT02, 5 min. Respostas no Gabarito, seção 2 (saídas reais): casos 1, 2 e 5 → bônus; casos 3 e 4 → "Sem bônus nesta partida.". Pergunta: "Fim da partida." aparece em todos os casos; aceite "nenhum caso". Durante o intervalo, deixe este slide na tela.');

  // ===== E4 — O losango (slides 35 a 41)
  pres.addSection({ title: 'O losango' });
  s = novo('CONTEUDO', 'O losango');
  s.addText('A decisão no fluxograma: o losango', { placeholder: 'title' });
  await imagem(s, AI('legenda_com_decisao.png'), 0.6, 1.45, 3.9, 5.3, 'Legenda dos símbolos do fluxograma, com o losango da decisão');
  passos(s, ['Dentro do losango vai a pergunta, terminada com ?', 'Do losango saem duas setas: Sim e Não.', 'As duas setas têm sempre rótulo.', 'Os dois caminhos se juntam no passo seguinte.'], 5.0, 1.6, 7.7, 0.95, 1.2, 18);
  s.addNotes('E4, 2 min. O losango completa os símbolos das Aulas 1 e 2 (oval, paralelogramo, retângulo). Conhecimento 1.3 Fluxogramas. A legenda está em Atividades/drawio/Legenda_Simbolos_com_Decisao.drawio, para copiar e colar.');

  s = novo('CONTEUDO', 'O losango');
  s.addText('Do código ao fluxograma', { placeholder: 'title' });
  codigo(s, CF('Exemplo_PassaDeFase', 10, 17), 0.6, 1.55, 6.2, 2.9, 13, 'middle');
  [['O losango é o if', 'A pergunta do losango é a condição.', C.accent2], ['A seta Sim é o bloco do if', 'PASSOU DE FASE!', C.accent3], ['A seta Não é o bloco do else', 'Ainda não: tente de novo.', C.accent4]].forEach((c, i) => {
    const y = 4.7 + i * 0.72;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y, w: 6.2, h: 0.6, rectRadius: 0.1, fill: { color: 'FFFFFF' }, line: { color: c[2], width: 1.5 }, objectName: 'Correspondência' });
    txt(s, [{ text: c[0] + ': ', options: { bold: true, color: c[2] } }, { text: c[1] }], { x: 0.8, y, w: 5.9, h: 0.6, fontSize: 14, valign: 'middle' });
  });
  await imagem(s, BLD('passa_slide.png'), 7.1, 1.45, 5.6, 5.35, 'Fluxograma do exemplo Passa de fase: losango com as saídas Sim e Não');
  s.addNotes('E4, 2 min. Aponte, no código e no desenho, as três correspondências. O ponto onde os caminhos se juntam é o que vem depois do if/else (aqui, o Fim). Fluxograma real: Atividades/drawio/Exemplo_PassaDeFase.drawio.');

  s = novo('CONTEUDO', 'O losango');
  s.addText('No draw.io: o losango, a pergunta e as setas', { placeholder: 'title' });
  const r16 = await recortePx(T('drawio_16_losango_inserido.png'), 'drawio_16_recorte.png', 16, 496, 1104, 288);
  const r17 = await recortePx(T('drawio_17_seta_com_sim.png'), 'drawio_17_recorte.png', 416, 480, 992, 208);
  const r18 = await recortePx(T('drawio_18_saidas_e_juncao.png'), 'drawio_18_recorte.png', 408, 264, 1008, 760);
  selo(s, 1, 0.6, 1.45, 0.55, C.accent2);
  txt(s, 'Geral > losango (1); F2 e escreva a pergunta (2)', { x: 1.3, y: 1.45, w: 5.4, h: 0.55, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  await imagem(s, r16, 0.6, 2.1, 6.1, 1.6, 'Tela real do draw.io: o losango escolhido em Geral e a pergunta escrita nele', { esquerda: true, topo: true });
  selo(s, 2, 0.6, 3.95, 0.55, C.accent2);
  txt(s, 'Ligue a seta; dois cliques nela e escreva Sim (1)', { x: 1.3, y: 3.95, w: 5.4, h: 0.55, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  await imagem(s, r17, 0.6, 4.6, 6.1, 1.3, 'Tela real do draw.io: a seta que sai do losango com o rótulo Sim', { esquerda: true, topo: true });
  selo(s, 3, 7.0, 1.45, 0.55, C.accent2);
  txt(s, 'As saídas Sim e Não e o ponto de encontro', { x: 7.7, y: 1.45, w: 5.0, h: 0.55, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  await imagem(s, r18, 7.0, 2.1, 5.7, 3.8, 'Tela real do draw.io: o fluxograma Passa de fase com as saídas Sim e Não e o Fim', { esquerda: true, topo: true });
  cartao(s, 0.6, 6.1, 12.1, 0.7, { fill: C.background2, sombra: false });
  txt(s, 'Passo a passo com as telas inteiras: Guia do draw.io, seção 12. O aviso "Adicione o draw.io ao seu assistente de IA" fecha no X.', { x: 0.85, y: 6.1, w: 11.6, h: 0.7, fontSize: 15, valign: 'middle' });
  s.addNotes('E4, 3 min. No projetor, com Atividades/drawio/Exemplo_PassaDeFase.drawio aberto, mostre os três passos. Recortes das telas reais do app.diagrams.net capturadas em 22/12/2026 (as telas inteiras estão no Guia); a interface mudou um pouco desde as telas das Aulas 1 e 2 (seção Recentes, botão Mais formas).');

  aberturaAtividade('O losango', { n: 3, titulo: 'O fluxograma do bônus do artilheiro', formato: 'Individual · no draw.io · 20 min',
    ensinado: ['Desenhar a decisão com o losango', 'Rotular as saídas Sim e Não', 'Seguir a mesma ordem do código'],
    ferramenta: ['draw.io no navegador', 'AT03_BonusArtilheiro_inicio.drawio', 'O código da AT02 aberto ao lado'], icone: 'FaProjectDiagram',
    esperado: ['O arquivo AT03_BonusArtilheiro.drawio salvo', 'A lista F1 a F4 atendida'],
    conduzir: 'Circule com a lista F1 a F4; pergunte "qual linha do código é este símbolo?" em vez de corrigir o desenho.',
    notas: 'AT03, 20 min. Solução no Gabarito, seção 3, e em Material_do_Docente/img/tutorial_03_at03_solucao.png. Se menos da metade terminar, mostre a solução no fim da E4: ela é o modelo da AT05, Parte B.' });

  s = novo('ATIVIDADE', 'O losango');
  s.addText('AT03 · O fluxograma do bônus', { placeholder: 'title' });
  await imagem(s, DOC('tutorial_02_at03_inicio.png'), 0.6, 1.45, 5.9, 3.5, 'Tela real: o arquivo inicial da AT03 aberto no draw.io', { esquerda: true, topo: true });
  txt(s, lista(['Copie o arquivo inicial para LOG\\Aula06 e abra no draw.io.', 'Desenhe na ordem do código da AT02, com Sim e Não nas setas.', 'Salve como AT03_BonusArtilheiro.drawio.']), { x: 0.6, y: 5.15, w: 5.9, h: 1.55, fontSize: 15, paraSpaceAfter: 4 });
  txt(s, 'Antes de chamar o docente, confira:', { x: 6.9, y: 1.45, w: 5.8, h: 0.45, fontSize: 17, bold: true, color: C.text2 });
  tabela(s, [['Item', 'Confira'], ['F1', 'Início e Fim no oval'], ['F2', 'Leituras e mensagens no paralelogramo'], ['F3', 'O losango com a pergunta e as saídas Sim e Não'], ['F4', 'A ordem do código; os dois caminhos chegam a "Fim da partida."']], 6.9, 2.0, 5.8, [0.9, 4.9], { tam: 16, rowH: 0.72, negritoCol0: true });
  s.addNotes('AT03. Os símbolos para copiar estão à direita do arquivo inicial (Ctrl+C, Ctrl+V). Quem salvar com outro nome ou em outra pasta: Guia do draw.io, seção 7. Lista F1 a F4: Atividades, AT03.');

  aberturaAtividade('O losango', { n: 4, titulo: 'Caça aos erros no basquete 3x3', formato: 'Em dupla · no Visual Studio · 18 min',
    ensinado: ['Encontrar erros de && e de > numa condição', 'Testar nos valores-limite'],
    ferramenta: ['Visual Studio', 'Projeto AT04_FimDePartida', 'A tabela do caderno'], icone: 'FaBug',
    esperado: ['Os 2 erros encontrados e corrigidos', 'Os 5 casos certos', 'Dizer qual caso mostrou cada erro'],
    conduzir: 'Primeiro a coluna "Deveria aparecer", só pela regra; depois executar; só então mexer no código.',
    notas: 'AT04, 18 min: 3 para prever, 5 para executar, 5 para corrigir e 5 de correção coletiva (Gabarito, seção 4). Se a dupla travar: "a regra diz E ou OU?"; depois: "chegar a 21 inclui o 21?".' });

  s = novo('ATIVIDADE', 'O losango');
  s.addText('AT04 · O placar não avisa o fim do jogo', { placeholder: 'title' });
  txt(s, 'Regra do exercício (simplificada): a partida termina quando o tempo chega a 10 minutos OU quando um time chega a 21 pontos.', { x: 0.6, y: 1.45, w: 12.1, h: 0.8, fontSize: 17, color: C.accent5 });
  codigo(s, CF('AT04_FimDePartida', 11, 18), 0.6, 2.4, 6.0, 3.0, 14, 'middle');
  txt(s, 'A condição do if tem 2 erros.', { x: 0.6, y: 5.6, w: 6.0, h: 0.6, fontSize: 18, bold: true, color: C.accent4 });
  tabela(s, tabelaVazia(['Caso', 'Minutos', 'Pontos', 'Deveria aparecer', 'Apareceu'],
    [['1', '10', '15'], ['2', '7', '21'], ['3', '10', '21'], ['4', '5', '12'], ['5', '10', '22']]), 6.9, 2.4, 5.8, [0.8, 1.05, 0.95, 1.5, 1.5], { tam: 15, rowH: 0.6 });
  s.addNotes('AT04. Saídas reais (Gabarito, seção 4): o programa errado mostra "A partida continua." nos casos 1 a 4 e FIM DE JOGO! só no 5. Erros: && no lugar de ||; > 21 no lugar de >= 21. Correção: if (minutos >= 10 || pontos >= 21). Teste real: corrigindo só o &&, o caso 2 (7 e 21) ainda falha. O caso 5 "parece normal" e não mostra erro nenhum: por isso se testa no limite.');

  // ===== E5 — A SA2 (slides 42 a 49)
  pres.addSection({ title: 'A SA2' });
  s = novo('CONTEUDO', 'A SA2');
  s.addText('A SA2 hoje: CRÍTICO ou não', { placeholder: 'title' });
  faixa(s, 0.6, 1.55, 7.6, 1.15, 'CRÍTICO', 'temperatura ≥ 85 °C\nOU vibração ≥ 11 mm/s', C.accent4, 'FBEAEA');
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 2.9, w: 7.6, h: 1.0, rectRadius: 0.1, fill: { color: 'F2F4F7' }, line: { color: 'C9D1DC', width: 1, dashType: 'dash' }, objectName: 'Faixas da Aula 7' });
  txt(s, 'ATENÇÃO e NORMAL: na Aula 7, com o else if', { x: 0.9, y: 2.9, w: 7.1, h: 1.0, fontSize: 17, color: C.accent5, valign: 'middle' });
  txt(s, 'Limites didáticos (LOG-SA2, seção 9): não são norma técnica.', { x: 0.6, y: 4.05, w: 7.6, h: 0.45, fontSize: 14, italic: true, color: C.accent5 });
  txt(s, 'Hoje, três etapas da SA2', { x: 8.6, y: 1.55, w: 4.1, h: 0.5, fontSize: 17, bold: true, color: C.text2 });
  [['2', 'A tabela-verdade', 'No caderno'], ['3', 'O fluxograma', 'No repositório, com commit'], ['4', 'O if/else em C#', 'No repositório, com commit']].forEach((e, i) => {
    const y = 2.15 + i * 1.05;
    cartao(s, 8.6, y, 4.1, 0.9);
    selo(s, e[0], 8.75, y + 0.15, 0.6, C.accent2);
    txt(s, [{ text: e[1], options: { bold: true, breakLine: true } }, { text: e[2], options: { color: C.accent5, fontSize: 13 } }], { x: 9.5, y, w: 3.1, h: 0.9, fontSize: 15, valign: 'middle' });
  });
  cartao(s, 0.6, 5.4, 12.1, 1.0, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaGitAlt', 0.8, 5.55, 0.7, C.accent3);
  txt(s, 'No fim, o repositório da SA1 terá 5 commits: os 3 da Aula 5 e os 2 de hoje.', { x: 1.7, y: 5.4, w: 10.8, h: 1.0, fontSize: 17, valign: 'middle' });
  s.addNotes('E5, 2 min. Recorte aprovado em 22/12/2026: hoje só a faixa CRÍTICO. As etapas são as da LOG-SA2, seção 13. O critério LOG-SA2-CR05 pede pelo menos 4 commits no fim da SA2 (Aula 8).');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('Números com vírgula: Convert.ToDouble', { placeholder: 'title' });
  codigo(s, ['Console.Write("Temperatura do óleo (°C): ");', 'double temperatura = Convert.ToDouble(Console.ReadLine());'], 0.6, 1.55, 12.1, 1.15, 17, 'middle');
  tabela(s, [['Onde', 'Como se escreve 84,9'], ['No código C#', '84.9 (com ponto)'], ['Digitando no console', '84,9 (com vírgula)'], ['Na tela, quando o programa mostra', '84,9 (com vírgula)']], 0.6, 3.0, 7.2, [4.0, 3.2], { tam: 17, rowH: 0.62 });
  cartao(s, 8.2, 3.0, 4.5, 3.3, { line: C.accent4 });
  circuloIcone(s, 'FaExclamationTriangle', 8.45, 3.2, 0.8, C.accent4);
  txt(s, 'Teste real', { x: 9.4, y: 3.2, w: 3.1, h: 0.8, fontSize: 18, bold: true, color: C.accent4, valign: 'middle' });
  txt(s, 'Digitando 84.9 com ponto, o programa entende 849. A leitura 4 sai CRÍTICO, e o certo é NÃO CRÍTICO.', { x: 8.45, y: 4.15, w: 4.05, h: 2.0, fontSize: 16 });
  s.addNotes('E5, 2 min. Material Teórico, seção 10. Teste real com o programa da SA2 (codigo_a006.py testar): 84.9 com ponto → Faixa: CRÍTICO. O Convert.ToDouble é recurso de apoio: o mesmo uso do Convert.ToInt32 da Aula 4, com o double escolhido na Aula 5.');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('Dois projetos na mesma solução', { placeholder: 'title' });
  terminal(s, ['PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> dotnet new console -n SA2_AlertaP07', 'PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> dotnet sln add SA2_AlertaP07'], 0.6, 1.5, 12.1, 0.95, 15);
  await imagem(s, T('vs_12_projeto_de_inicializacao.png'), 0.6, 2.75, 6.6, 2.8, 'Tela real do Visual Studio: SA2_AlertaP07 como projeto de inicialização', { esquerda: true, topo: true });
  cartao(s, 7.6, 2.75, 5.1, 3.6);
  txt(s, lista(['O projeto da SA2 entra na solução da SA1.', 'O projeto em negrito é o que roda no botão verde.', 'Para rodar a SA2: escolha SA2_AlertaP07 na lista da barra.']), { x: 7.85, y: 2.95, w: 4.6, h: 3.2, fontSize: 16, paraSpaceAfter: 10 });
  txt(s, 'Feche o Visual Studio antes dos dois comandos.', { x: 0.6, y: 5.8, w: 6.6, h: 0.5, fontSize: 15, bold: true, color: C.accent2 });
  s.addNotes('E5, 1 min. Material Teórico, seção 12; Guia do Git, seção 17; Guia do Visual Studio, seção 13. Com a solução fechada, o Visual Studio não fica com uma versão antiga do arquivo .slnx aberta.');

  aberturaAtividade('A SA2', { n: 5, titulo: 'Desafio da SA2: CRÍTICO ou não', formato: 'Individual · 45 min + 8 min de correção',
    ensinado: ['Decompor a regra em duas condições', 'A tabela-verdade, o fluxograma e o if/else', 'Um commit por etapa'],
    ferramenta: ['Caderno (Parte A)', 'draw.io (Parte B)', 'Terminal e Visual Studio (Parte C)'], icone: 'FaIndustry',
    esperado: ['A lista S1 a S6 atendida', 'CRÍTICO nas leituras 5 e 7', '5 commits no git log'],
    conduzir: 'Parte A 10 min, B 15 min, C 20 min; chame o docente para conferir; quem travar recebe a AT07 (roteiro com telas).',
    notas: 'AT05, 45 min na E5 e 8 de correção na E6. Conferência S1 a S6 e casos de dúvida: Critérios, seção 2. Respostas: Gabarito, seção 5. Não aponte a linha do erro: peça a leitura que denuncia o erro (5 e 7 para && ou >; a 4 para o ponto no lugar da vírgula).' });

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Parte A: a tabela-verdade (10 min)', { placeholder: 'title' });
  chip(s, 'A = temperatura ≥ 85', 0.6, 1.45, 4.0, C.accent1);
  chip(s, 'B = vibração ≥ 11', 4.85, 1.45, 4.0, C.accent1);
  tabela(s, tabelaVazia(['A (temp. ≥ 85)', 'B (vibr. ≥ 11)', 'A OU B', 'Faixa', 'Leitura da Aula 5'], [['V', 'V'], ['V', 'F'], ['F', 'V'], ['F', 'F']]), 0.6, 2.1, 12.1, [2.4, 2.4, 2.0, 2.4, 2.9], { tam: 18, rowH: 0.62 });
  txt(s, ['1. Qual operador liga A e B: E ou OU? Por quê?', '2. Complete a tabela; na última coluna, uma leitura da Aula 5 (a tabela está no caderno).', '3. Com E no lugar do OU, quais leituras deixariam de ser CRÍTICAS? Isso seria bom ou ruim para a prensa?'].map((t, k, a) => ({ text: t, options: { breakLine: k < a.length - 1 } })), { x: 0.6, y: 5.3, w: 12.1, h: 1.5, fontSize: 16, paraSpaceAfter: 4 });
  s.addNotes('Parte A, 10 min, no caderno. Circule e pergunte, nas leituras 5 e 7: "qual sensor acionou?". As respostas ficam para a correção da E6 (slide 50) e estão no Gabarito, seção 5.');

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Parte B: o fluxograma, no repositório (15 min)', { placeholder: 'title' });
  await imagem(s, DOC('tutorial_04_at05_inicio.png'), 0.6, 1.45, 5.6, 3.5, 'Tela real: o arquivo inicial da AT05 aberto no draw.io', { esquerda: true, topo: true });
  passos(s, ['Abra AT05_P07_inicio.drawio e desenhe na ordem: cabeçalho, as 2 leituras, o losango, as 2 mensagens, Fim.', 'Salve como SA2_Fluxograma_P07.drawio na pasta da solução (a do .slnx).', 'No Terminal, nessa pasta, grave a versão (abaixo).'], 6.5, 1.45, 6.2, 1.0, 1.15, 15);
  terminal(s, ['PS ...> git status', 'PS ...> git add SA2_Fluxograma_P07.drawio', 'PS ...> git commit -m "Fluxograma da faixa CRÍTICO da P-07"'], 0.6, 5.25, 12.1, 1.3, 15);
  s.addNotes('Parte B, 15 min. Solução: Material_do_Docente/img/tutorial_05_at05_solucao.png e Gabarito, seção 5. Se o git status não mostrar o arquivo, ele foi salvo em outra pasta (Critérios, seção 2, casos de dúvida). Tela esperada do commit: Guia do Git, seção 17 (git_14).');

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Parte C: o programa, no repositório (20 min)', { placeholder: 'title' });
  terminal(s, ['PS ...> dotnet new console -n SA2_AlertaP07', 'PS ...> dotnet sln add SA2_AlertaP07', 'PS ...> git status'], 0.6, 1.45, 6.2, 1.2, 14);
  passos(s, ['Abra a solução; em SA2_AlertaP07 > Program.cs, cole o ponto de partida.', 'Escreva o if/else no lugar do comentário.', 'Escolha SA2_AlertaP07 na lista da barra e teste as leituras.'], 0.6, 2.8, 6.2, 0.7, 0.8, 14);
  tabela(s, tabelaVazia(['Leitura', 'Temp.', 'Vibr.', 'Esperada', 'Apareceu'], [['4', '84,9', '6,5'], ['5', '85,0', '2,0'], ['6', '60,0', '7,0'], ['7', '72,0', '11,0'], ['8', '90,0', '12,5']]), 7.1, 1.45, 5.6, [1.0, 1.0, 1.0, 1.3, 1.3], { tam: 14, rowH: 0.47 });
  cartao(s, 7.1, 4.45, 5.6, 0.85, { line: C.accent2, sombra: false });
  circuloIcone(s, 'FaKeyboard', 7.25, 4.55, 0.65, C.accent2);
  txt(s, 'Digite com vírgula: 85,0. Feche o Visual Studio antes do dotnet new.', { x: 8.05, y: 4.45, w: 4.55, h: 0.85, fontSize: 14, valign: 'middle' });
  terminal(s, ['PS ...> git add .', 'PS ...> git status', 'PS ...> git commit -m "Classifica a leitura da P-07 em CRÍTICO ou não"', 'PS ...> git log --oneline'], 0.6, 5.5, 12.1, 1.35, 14);
  s.addNotes('Parte C, 20 min. Sem a resposta no slide: o if/else é o que o aluno escreve. Conferência: leitura 5 (85,0 e 2,0) e 7 (72,0 e 11,0) dão CRÍTICO; a 4 dá NÃO CRÍTICO (saídas reais no Gabarito, seção 5). Alternativa sem o botão verde: dotnet run --project SA2_AlertaP07, na pasta da solução. O git log --oneline deve mostrar 5 commits.');

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['Item', 'Está certo quando...'],
    ['S1', 'A tabela-verdade tem as 4 linhas certas'],
    ['S2', 'O fluxograma tem o losango com a pergunta e as saídas Sim e Não, na ordem do código'],
    ['S3', 'O fluxograma está no repositório, com um commit'],
    ['S4', 'O projeto SA2_AlertaP07 está na solução e compila'],
    ['S5', 'O if/else usa || e >= e classifica certo as leituras de teste'],
    ['S6', 'O git log --oneline mostra 5 commits com mensagens que dizem o que mudou, e o git status, working tree clean']], 0.6, 1.5, 12.1, [1.2, 10.9], { tam: 17, rowH: 0.66, negritoCol0: true });
  s.addNotes('E5. Confira S1 a S6 quando o aluno chamar (cerca de 2 min por aluno; Critérios, seção 2). Formativa: nada é registrado como atende ou não atende na SA2 hoje.');

  // ===== E6 — Fechamento (slides 50 a 54)
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Correção: a tabela-verdade da faixa CRÍTICO', { placeholder: 'title' });
  tabela(s, tabelaVazia(['A (temp. ≥ 85)', 'B (vibr. ≥ 11)', 'A OU B', 'Faixa', 'Leitura da Aula 5'], [['V', 'V'], ['V', 'F'], ['F', 'V'], ['F', 'F']]), 0.6, 1.55, 12.1, [2.4, 2.4, 2.0, 2.4, 2.9], { tam: 18, rowH: 0.65 });
  cartao(s, 0.6, 5.0, 12.1, 1.4, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaQuestionCircle', 0.85, 5.25, 0.9, C.accent2);
  txt(s, 'E com E no lugar do OU: quais leituras deixariam de ser CRÍTICAS? E a prensa?', { x: 2.0, y: 5.0, w: 10.5, h: 1.4, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E6, 8 min. Preencha no quadro com a turma ditando. RESPOSTAS (Gabarito, seção 5): A OU B = V, V, V, F; faixas CRÍTICO, CRÍTICO, CRÍTICO, NÃO CRÍTICO; leituras: V V → 8; V F → 5 ou 10; F V → 7; F F → 1, 2, 3, 4, 6 ou 9. Item 1: OU, porque basta um sensor. Item 3: com E, só a 8 continuaria CRÍTICA; 5, 7 e 10 deixariam de ser, o que é ruim: a prensa crítica passaria sem alerta (teste real com &&: 5 e 7 deram NÃO CRÍTICO).');

  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Confira o histórico: 5 commits', { placeholder: 'title' });
  terminal(s, ['PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git log --oneline', 'PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git status'], 0.6, 1.5, 12.1, 0.95, 15);
  await imagem(s, T('git_16_commit_do_codigo_sa2.png'), 0.6, 2.7, 8.0, 3.7, 'Tela real: o commit do código da SA2 e o histórico com 5 commits', { esquerda: true, topo: true });
  cartao(s, 8.9, 2.7, 3.8, 3.7);
  circuloIcone(s, 'FaGitAlt', 9.15, 2.9, 0.8, C.accent3);
  txt(s, 'Na Aula 8 (LOG-SA2-CR05): pelo menos 4 commits com mensagens que dizem o que mudou.', { x: 9.15, y: 3.85, w: 3.35, h: 2.4, fontSize: 16 });
  s.addNotes('E6, 6 min. Todos digitam git log --oneline. Peça que levante a mão quem tem 5 commits. Confira S6 de quem ainda não foi visto. Quem não chegou: termina no início da Aula 7. Os códigos dos commits são diferentes em cada computador.');

  s = novo('CONTEUDO', 'Fechamento');
  s.addText('O que o programa ainda não faz', { placeholder: 'title' });
  [['60,0', '7,0', 'Faixa: NÃO CRÍTICO', 'Na regra completa, é ATENÇÃO (7,0 ≥ 7).', 'B9770E'],
    ['-300', '2,0', 'Faixa: NÃO CRÍTICO', 'Temperatura impossível, e o programa aceita.', C.accent4],
    ['500', '-4', 'Faixa: CRÍTICO', 'Vibração negativa, e o programa aceita.', C.accent4]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    consoleTela(s, ['Temperatura do óleo (°C): ' + c[0], 'Vibração (mm/s): ' + c[1], c[2]], x, 1.55, 3.85, 1.55, 13);
    txt(s, c[3], { x, y: 3.3, w: 3.85, h: 1.0, fontSize: 16, bold: true, color: c[4] });
  });
  cartao(s, 0.6, 4.6, 12.1, 1.8, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLayerGroup', 0.9, 4.95, 0.9, C.accent1);
  txt(s, [{ text: 'Na Aula 7: ', options: { bold: true, color: C.text2 } }, { text: 'a terceira faixa com o else if (decisão encadeada) e a recusa de leituras inválidas.' }], { x: 2.1, y: 4.6, w: 10.3, h: 1.8, fontSize: 19, valign: 'middle' });
  s.addNotes('E6, 4 min. As três telas são saídas reais do programa da SA2 (codigo_a006.py testar, 22/12/2026), sem o cabeçalho. Pergunte "o que falta?" antes de mostrar o quadro de baixo.');

  s = novo('ATIVIDADE', 'Fechamento');
  s.addText('O semáforo da aula', { placeholder: 'title' });
  [['FaCheckCircle', 'Verde', 'Sei fazer sozinho(a)', '2E8B57'], ['FaBook', 'Amarelo', 'Sei com ajuda', 'B9770E'], ['FaHandPaper', 'Vermelho', 'Ainda não sei', 'C0392B']].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 1.6);
    circuloIcone(s, c[0], x + 0.25, 1.75, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.2, y: 1.7, w: 2.5, h: 0.55, fontSize: 19, bold: true, color: c[3] });
    txt(s, c[2], { x: x + 1.2, y: 2.25, w: 2.5, h: 0.7, fontSize: 15 });
  });
  txt(s, lista(['Sei escrever uma condição com >=, <=, == e !=', 'Sei escolher entre && (E) e || (OU) lendo a regra', 'Sei escrever um if/else, com as chaves no lugar certo', 'Sei desenhar a decisão no fluxograma, com Sim e Não', 'Meu repositório tem 5 commits, e o programa da P-07 diz CRÍTICO ou NÃO CRÍTICO']), { x: 0.9, y: 3.5, w: 11.6, h: 2.9, fontSize: 18, paraSpaceAfter: 8 });
  s.addNotes('E6, 4 min: 3 para marcar e 1 para recolher. Página "Semáforo da aula" do caderno (autoavaliação, MSEP p. 129). Conte os vermelhos de cada frase: a Aula 7 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: decisões encadeadas', { placeholder: 'title' });
  s.addText('else if, a faixa ATENÇÃO, o teste de mesa e o depurador.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaSitemap', 10.2, 2.4, 2.0, C.accent3);
  txt(s, 'O programa da P-07 ganha a terceira faixa. E aprende a recusar leituras impossíveis.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E6, 3 min. Aula 7 (plano de ensino, linha LOG-A007): "Decisões encadeadas, teste de mesa e depuração", conhecimentos 3.4.3 e 4.3. Peça que guardem a pasta LOG como foi combinado: o repositório continua.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
