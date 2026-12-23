// Gera a apresentação da Aula 11 de LOG (LOG-A011): Aula_011/Apresentacao.pptx
// Uso: node slides_log_a011.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código e saídas lidos dos programas testados (codigo_a011.py,
// .NET 10, 23/12/2026); fluxogramas reais do draw.io (capturas_a011.py); tela do Visual Studio (telas_a011.py).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_011');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a011_slides');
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
pres.title = 'LOG — Aula 11: vetores, as leituras do turno';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A011';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 11 — Vetores: as leituras do turno · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
    'FaTrophy', 'FaLayerGroup', 'FaSitemap', 'FaToggleOn', 'FaBalanceScale', 'FaBasketballBall', 'FaStar', 'FaQuestionCircle', 'FaCheckDouble',
    'FaStepForward', 'FaStop', 'FaDotCircle', 'FaTable', 'FaMedal', 'FaBatteryFull', 'FaPen', 'FaFilter', 'FaRoute', 'FaSortAmountDown', 'FaHandPointUp', 'FaLevelDownAlt', 'FaFlagCheckered', 'FaCar', 'FaGasPump', 'FaComments', 'FaUserSecret', 'FaClipboardCheck', 'FaRedo', 'FaPaperPlane', 'FaTshirt', 'FaInfinity', 'FaSyncAlt', 'FaColumns', 'FaStickyNote', 'FaRoad', 'FaStopCircle', 'FaKey', 'FaUser', 'FaHandRock', 'FaPlusCircle', 'FaMinusCircle', 'FaCrown', 'FaBullhorn', 'FaWalking', 'FaSnowboarding', 'FaChartBar', 'FaEraser'];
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
    ['FaLightbulb', d.avaliacao ? 'O que vai ser avaliado' : 'O que vai ser ensinado', d.ensinado, C.accent1],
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
  const re = /(\/\/.*$)|(\$?"[^"]*"?)|\b(int|double|string|const|bool|true|false|new)\b|\b(Console|Convert)\b|\b(WriteLine|Write|ReadLine|ToInt32|ToDouble)\b|\b(\d+(?:\.\d+)?)\b|\b(if|else|while|for)\b|\b([a-z][A-Za-z0-9]*)\b/g;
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

// ---------- Aula 11: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a011', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a011_telas', n);
const LAR = 'FDEBD9';

// Trecho de uma lista de linhas: da linha que começa com "de" até a que começa com "ate" (inclusive).
function trecho(linhas, de, ate) {
  const a = linhas.findIndex((l) => l.startsWith(de));
  const b = linhas.findIndex((l, i) => i >= a && l.startsWith(ate));
  if (a < 0 || b < 0) throw new Error(`Trecho não encontrado: ${de} ... ${ate}`);
  return linhas.slice(a, b + 1);
}

function quadro(s, x, y, w, h, cartoes) {
  // O quadro de papel: três colunas e post-its. cartoes: [[...textos], [...], [...]]
  const cw = w / 3;
  ['A fazer', 'Fazendo', 'Feito'].forEach((t, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x: x + i * cw, y, w: cw, h, fill: { color: 'FFFFFF' }, line: { color: '5B6B7F', width: 1.5 }, objectName: 'Coluna ' + t });
    txt(s, t, { x: x + i * cw, y: y + 0.1, w: cw, h: 0.45, fontSize: 19, bold: true, align: 'center', color: [C.accent1, C.accent2, C.accent3][i], valign: 'middle' });
    (cartoes[i] || []).forEach((c, k) => {
      const yy = y + 0.7 + k * 0.98;
      s.addShape(pres.shapes.RECTANGLE, { x: x + i * cw + 0.2, y: yy, w: cw - 0.4, h: 0.84, fill: { color: 'FFF3B0' }, line: { type: 'none' }, shadow: sombra(), objectName: 'Cartão' });
      txt(s, c, { x: x + i * cw + 0.28, y: yy, w: cw - 0.56, h: 0.84, fontSize: 14, valign: 'middle' });
    });
  });
}

function destaqueFinal(s, texto, y = 5.6, h = 1.1, tam = 20) {
  const azul = s._slideLayout._name === 'ATIVIDADE';   // no fundo azul-claro, a faixa precisa ser branca
  cartao(s, 0.6, y, 12.1, h, azul ? {} : { fill: C.background2, sombra: false });
  txt(s, texto, { x: 0.9, y, w: 11.5, h, fontSize: tam, bold: typeof texto === 'string', color: typeof texto === 'string' ? C.text2 : C.text1, valign: 'middle' });
}

// O vetor desenhado: a posição em cima, em azul; o valor embaixo. o.realce: posições com borda laranja.
function fileira(s, valores, x, y, larg, alt, o = {}) {
  const topo = alt * 0.32;
  valores.forEach((v, i) => {
    const xx = x + i * (larg + (o.vao === undefined ? 0.12 : o.vao));
    const r = (o.realce || []).includes(i);
    s.addShape(pres.shapes.RECTANGLE, { x: xx, y, w: larg, h: alt, fill: { color: 'FFFFFF' }, line: { color: r ? C.accent2 : C.accent1, width: r ? 3 : 1.5 }, objectName: `Posição ${i}` });
    s.addShape(pres.shapes.RECTANGLE, { x: xx, y, w: larg, h: topo, fill: { color: r ? C.accent2 : C.accent1 }, line: { type: 'none' }, objectName: `Número da posição ${i}` });
    txt(s, String(i), { x: xx, y, w: larg, h: topo, fontSize: o.tamPos || 18, bold: true, color: C.background1, align: 'center', valign: 'middle' });
    txt(s, String(v), { x: xx, y: y + topo, w: larg, h: alt - topo, fontSize: o.tamVal || 30, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  });
}

const JOGO = 'Jogo: o vetor humano';
function rodada(n, dica, linhas, tam, notas) {
  const s = novo('ATIVIDADE', JOGO);
  s.addText(n === 1 ? 'Rodada 1: treino, sem pontos' : `Rodada ${n} de 5: vale 2 pontos`, { placeholder: 'title' });
  fileira(s, [30, 10, 40, 20], 0.6, 1.4, 2.93, 1.75, { tamPos: 22, tamVal: 42 });
  chip(s, dica, 0.6, 3.35, 7.9, n === 1 ? C.accent3 : C.accent2);
  codigo(s, linhas, 0.6, 3.92, 7.9, 2.85, tam, 'middle');
  [['Quem levanta o cartão?', 'FaHandPaper', C.accent1], ['O que aparece na tela?', 'FaTv', C.accent2]].forEach((b, i) => {
    const y = 3.35 + i * 1.78;
    cartao(s, 8.8, y, 3.9, 1.64, { line: b[2] });
    circuloIcone(s, b[1], 9.0, y + 0.42, 0.8, b[2]);
    txt(s, b[0], { x: 9.98, y, w: 1.85, h: 1.64, fontSize: 18.5, bold: true, color: C.text2, valign: 'middle' });
    txt(s, '?', { x: 11.85, y, w: 0.75, h: 1.64, fontSize: 40, bold: true, align: 'center', valign: 'middle', color: b[2] });
  });
  s.addNotes(notas);
}

function parte(s, x, rotulo, titulo, itens, cor, w = 5.95, tam = 18) {
  cartao(s, x, 1.45, w, 5.3);
  chip(s, rotulo, x + 0.3, 1.7, 2.0, cor);
  txt(s, titulo, { x: x + 2.45, y: 1.7, w: w - 2.6, h: 0.42, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(itens), { x: x + 0.3, y: 2.35, w: w - 0.55, h: 4.3, fontSize: tam, paraSpaceAfter: 9 });
}

function tresCartoes(s, x, w, y, passo, h, itens, tam = 16) {
  itens.forEach((b, i) => {
    const yy = y + i * passo;
    cartao(s, x, yy, w, h);
    const d = Math.min(0.74, h - 0.26);
    circuloIcone(s, b[2], x + 0.2, yy + (h - d) / 2, d, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: tam + 2, breakLine: !!b[1] } }].concat(b[1] ? [{ text: b[1] }] : []),
      { x: x + 1.12, y: yy, w: w - 1.25, h, fontSize: tam, valign: 'middle', paraSpaceAfter: 2 });
  });
}

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Abertura (1 a 7)
  const AB = 'Abertura';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 11', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Vetores: as leituras do turno', { placeholder: 'title' });
  s.addText('O programa agora se lembra de cada leitura', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Guardar vários valores', 'Achar pela posição', 'Listar o turno'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 4: 5 min. Formato autorizado pelo docente responsável em 23/12/2026: armários numerados no papel; jogo com cartões; treino com esporte e videogame; a posição que não existe, de propósito; as leituras da P-07. As contas ficam direto no programa: os métodos são da Aula 14. As respostas das atividades e o código pronto da AT05 ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomar', '15 min', 'A devolutiva e o quadro', C.accent1, 'FaRedo'],
    ['O vetor', '30 min', 'Armários numerados', C.accent3, 'FaTable'],
    ['Jogo', '20 min', 'O vetor humano', C.accent3, 'FaUsers'],
    ['Gols', '40 min', 'Guardar, mostrar e consultar', C.accent3, 'FaFutbol'],
    ['Ranking', '25 min', 'O maior e a posição dele', C.accent3, 'FaGamepad'],
    ['Leituras', '80 min', 'O Monitor de Turno', C.accent2, 'FaIndustry'],
    ['Fechar', '15 min', 'Explicar e semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 1.75;
    cartao(s, x, 1.6, 1.62, 3.6, { line: i === 5 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.46, 1.82, 0.7, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.65, w: 1.52, h: 0.45, fontSize: 16, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.1, w: 1.52, h: 0.4, fontSize: 15, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.1, y: 3.6, w: 1.42, h: 1.45, fontSize: 15, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois dos gols (não conta na carga horária)', 2.7, 5.6, 7.9, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('E1 15 + E2 30 + E3 20 + E4 40 + E5 25 + E6 80 + E7 15 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Os baús do jogo', 'Papel, individual', '12 min', 'FaBoxOpen', C.accent3],
    ['O vetor humano', 'Equipes, cartões', '20 min', 'FaUsers', C.accent1],
    ['Os gols jogo a jogo', 'Visual Studio, junto', '40 min', 'FaFutbol', C.accent3],
    ['O ranking da rodada', 'Papel e código, junto', '25 min', 'FaGamepad', C.accent3],
    ['As leituras do turno', 'Individual', '70 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'Um assunto novo só: o vetor. O for você já conhece.', 5.5, 0.95);
  s.addNotes('Quem terminar a AT05 antes faz a AT06 (o artilheiro do time). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. A avaliação de hoje é formativa.');

  s = novo('CONTEUDO', AB);
  s.addText('A sua devolutiva da Etapa 1', { placeholder: 'title' });
  [['Leia em silêncio', 'A folha é só sua: um ponto forte e um ajuste.', 'FaEye', C.accent1], ['Marque o ajuste', 'O que você vai mudar no programa hoje?', 'FaPencilAlt', C.accent2], ['Guarde a folha', 'O ajuste é a primeira parte da Atividade 5. Mostre pronto e receba o visto.', 'FaCheckCircle', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.2);
    circuloIcone(s, b[2], 0.9, y + 0.17, 0.86, b[3]);
    txt(s, b[0], { x: 2.1, y, w: 3.7, h: 1.2, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 5.9, y, w: 6.6, h: 1.2, fontSize: 19, valign: 'middle' });
  });
  destaqueFinal(s, 'Quem programa melhora o que já fez antes de começar o que é novo.', 5.8, 0.95, 21);
  s.addNotes('E1, 5 min com os slides 1 a 3. Devolva a folha do portfólio (MSEP p. 128). A devolutiva é individual: não leia em voz alta. LOG-CS04: observe quem consegue planejar o ajuste sozinho.');

  s = novo('CONTEUDO', AB);
  s.addText('Quais foram as leituras, uma por uma?', { placeholder: 'title' });
  const RES10 = ['RESUMO DO TURNO - Prensa P-07', 'Leituras: 2', 'Média: 68,0 °C', 'Máxima: 71,5 °C', 'Mínima: 64,5 °C'];
  const real10 = TELA('PontoDePartida_Etapa1');
  if (!RES10.every((l) => real10.includes(l))) throw new Error('A tela da Etapa 1 mudou: ' + real10.join(' | '));
  consoleTela(s, RES10, 0.6, 1.5, 6.6, 2.6, 19);
  tresCartoes(s, 7.5, 5.2, 1.5, 1.33, 1.2, [['Quantas leituras foram?', 'O programa sabe.', 'FaCheck', C.accent3], ['Qual foi a maior?', 'O programa sabe.', 'FaCheck', C.accent3], ['Qual foi a primeira?', 'O programa não sabe.', 'FaTimes', C.accent4]], 17);
  cartao(s, 0.6, 4.35, 6.6, 1.05, { fill: LAR, sombra: false });
  txt(s, 'A cada volta, a leitura nova apagava a anterior.', { x: 0.9, y: 4.35, w: 6.0, h: 1.05, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'Hoje: um lugar para cada leitura, com um nome só para todas.', 5.7, 1.0, 22);
  s.addNotes('E1, 3 min, com a frase do semáforo da Aula 10 que teve mais vermelhos. Tela real da Etapa 1, com 71,5 e 64,5. Faça as três perguntas antes de mostrar as respostas. A variável temperatura nasce dentro do for: a cada volta, é nova.');

  s = novo('CONTEUDO', AB);
  s.addText('O quadro: o que falta para a Etapa 2?', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.9, 3.75, [['Guardar as leituras', '?', '?'], [], ['Mostrar o menu', 'Registrar e resumir', 'Commit da Etapa 1']]);
  passos(s, ['A Etapa 1 está pronta? Passe os cartões para Feito', 'Escreva de 3 a 5 cartões para hoje', 'Cada um com verbo e “Pronto quando...”'], 8.8, 1.5, 3.9, 1.12, 1.31, 15.5);
  destaqueFinal(s, [{ text: 'Hoje: ', options: { bold: true, color: C.accent2 } }, { text: 'guardar as leituras da P-07, mostrar uma por uma e contar os alertas. A Etapa 2 termina na próxima aula.' }], 5.6, 1.1, 18.5);
  s.addNotes('E1, 4 min. Exemplos de cartões, se o grupo travar: Fazer o ajuste da Etapa 1; Guardar as leituras no vetor; Mostrar uma por uma; Contar os alertas; Gravar o commit. A lista com "Pronto quando" está no Guia do Docente, seção 3, E1.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta da aula', { placeholder: 'title' });
  passos(s, ['Crie a pasta LOG\\Aula11', 'Copie para ela os arquivos do .zip da aula', 'Abra o seu SA3_MonitorDeTurno: registra e resume?'], 0.6, 1.6, 6.6, 1.05, 1.3, 19);
  cartao(s, 7.6, 1.6, 5.1, 3.65);
  circuloIcone(s, 'FaFolderOpen', 7.9, 1.85, 0.8, C.accent1);
  txt(s, 'LOG', { x: 8.9, y: 1.85, w: 3.5, h: 0.8, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: '├── Aula11', options: { bold: true, color: C.accent1, breakLine: true } }, { text: '│     os treinos de hoje', options: { breakLine: true } }, { text: '│', options: { breakLine: true } },
    { text: '└── SA3_MonitorDeTurno', options: { bold: true, color: C.accent2, breakLine: true } }, { text: '      o projeto continua aqui' }], { x: 7.95, y: 2.85, w: 4.6, h: 2.2, fontFace: 'Courier New', fontSize: 15, paraSpaceAfter: 3 });
  destaqueFinal(s, 'A Etapa 1 não está pronta? Avise agora. O docente tem um ponto de partida para você.');
  s.addNotes('E1, 3 min. Projetos do .zip: 5 exemplos e os pontos de partida da AT03 e da AT04. Fluxograma: Exemplo_PercorrerVetor. Sem a Etapa 1: copie o Program.cs de Material_do_Docente/PontoDePartida_Etapa1 para o projeto do aluno e grave um commit.');

  // ===== E2 — O vetor (8 a 17)
  const VET = 'O vetor';
  pres.addSection({ title: VET });
  s = novo('CONTEUDO', VET);
  s.addText('E se fossem 24 armários?', { placeholder: 'title' });
  codigo(s, CF('Exemplo_CamisasSemVetor'), 0.6, 1.5, 7.6, 3.85, 15, 'middle');
  [['5', 'armários', '10 linhas', C.accent1], ['24', 'armários', '48 linhas', C.accent4]].forEach((b, i) => {
    const y = 1.5 + i * 1.98;
    cartao(s, 8.5, y, 4.2, 1.87, { line: b[3] });
    txt(s, b[0], { x: 8.7, y, w: 1.35, h: 1.87, fontSize: 48, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, [{ text: b[1], options: { fontSize: 18, breakLine: true } }, { text: b[2], options: { fontSize: 24, bold: true, color: C.text2 } }], { x: 10.2, y, w: 2.4, h: 1.87, valign: 'middle' });
  });
  destaqueFinal(s, 'O for não ajuda aqui: o número está no nome da variável.', 5.65, 1.05, 23);
  s.addNotes('E2, 3 min. Programa real: Exemplo_CamisasSemVetor, com 5 variáveis e 5 mensagens. Pergunte antes de mostrar o 48: quantas linhas para 24 armários? O for repete a mesma linha; ele não consegue trocar o nome da variável.');

  s = novo('CONTEUDO', VET);
  s.addText('O vetor: uma fileira de armários numerados', { placeholder: 'title' });
  txt(s, 'camisas', { x: 0.6, y: 1.95, w: 2.0, h: 1.2, fontFace: 'Courier New', fontSize: 24, bold: true, color: C.accent1, valign: 'middle' });
  fileira(s, [10, 7, 9, 23, 5], 2.7, 1.45, 1.88, 2.0, { tamPos: 24, tamVal: 44, realce: [2] });
  [['Posição', 'O número da porta. A primeira é a 0.', 'FaHashtag', C.accent1], ['Valor', 'O que está guardado. Na posição 2, é o 9.', 'FaTshirt', C.accent2], ['Tamanho', 'Quantos lugares há: 5. A última posição é a 4.', 'FaTable', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 3.8, 3.85, 1.75, { line: b[3] });
    circuloIcone(s, b[2], x + 0.2, 4.27, 0.8, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.15, y: 3.8, w: 2.6, h: 1.75, fontSize: 16.5, valign: 'middle' });
  });
  codigo(s, ['camisas[2]        // 9', 'camisas.Length    // 5'], 0.6, 5.8, 12.1, 1.0, 19, 'middle');
  s.addNotes('E2, 5 min com o próximo slide. Desenhe a fileira no quadro e deixe lá o dia todo. Três palavras, sempre com o dedo no desenho: posição, valor e tamanho. Pergunte: se a primeira é a 0 e são 5 armários, por que a última não é a 5?');

  s = novo('CONTEUDO', VET);
  s.addText('Posição não é valor', { placeholder: 'title' });
  fileira(s, [10, 7, 9, 23, 5], 3.45, 1.35, 1.2, 1.3, { tamPos: 17, tamVal: 28 });
  [['camisas[2] + 1', 'Pega o 9 do armário 2 e soma 1.', '10', [2], C.accent1], ['camisas[2 + 1]', 'Faz a conta antes: abre o armário 3.', '23', [3], C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 2.95, 5.95, 2.5, { line: b[4] });
    codigo(s, [b[0]], x + 0.3, 3.15, 5.35, 0.8, 24, 'middle');
    txt(s, b[1], { x: x + 0.3, y: 4.1, w: 3.9, h: 1.2, fontSize: 19, valign: 'middle' });
    txt(s, b[2], { x: x + 4.3, y: 4.1, w: 1.4, h: 1.2, fontSize: 44, bold: true, color: b[4], align: 'center', valign: 'middle' });
  });
  destaqueFinal(s, [{ text: 'Dentro dos colchetes: posição. ', options: { bold: true, color: C.accent1 } }, { text: 'Fora dos colchetes: valor.', options: { bold: true, color: C.accent2 } }], 5.75, 1.0, 24);
  s.addNotes('Leia em voz alta: "camisas, na posição 2, mais 1" e "camisas, na posição 2 mais 1". Este é o ponto da rodada 4 do jogo e da Parte A da AT01.');

  aberturaAtividade(VET, { n: 1, titulo: 'Os baús do jogo', formato: 'AT01 · individual, no papel · 12 min', icone: 'FaPencilAlt',
    ensinado: ['Separar posição de valor', 'Mudar o que há em um lugar', 'Acompanhar o laço que percorre o vetor'],
    ferramenta: ['Papel e lápis', 'O desenho dos baús, no caderno', 'Sem computador'],
    esperado: ['A primeira posição é a 0', 'A última posição e o tamanho não são trocados', 'A tabela completa'],
    conduzir: 'Parte A, onde e quanto (6 min); Parte B, mudar os baús (3); Parte C, percorrer (3). Corrija no desenho.',
    notas: 'E2, 12 min. Respostas: Parte A, 15; 30; 6; 31; 8. Há 8 moedas nas posições 1 e 3. A última posição é a 5; moedas[6] não existe. Parte B: 20, 50, 30, 8, 15, 20. Parte C: bausCheios 1, 1, 2, 2, 3, 4; o laço para com i valendo 6.' });

  s = novo('ATIVIDADE', VET);
  s.addText('Parte A: onde e quanto?', { placeholder: 'title' });
  fileira(s, [15, 8, 30, 8, 12, 20], 0.6, 1.4, 1.92, 1.6, { tamPos: 20, tamVal: 36 });
  tabela(s, [['O programa', 'O que aparece'], ['Console.WriteLine(moedas[0]);', ''], ['Console.WriteLine(moedas[2]);', ''], ['Console.WriteLine(moedas.Length);', ''], ['Console.WriteLine(moedas[2] + 1);', ''], ['Console.WriteLine(moedas[2 + 1]);', '']], 0.6, 3.25, 7.9, [5.6, 2.3], { tam: 17, rowH: 0.57, monoCol: 0 });
  tresCartoes(s, 8.8, 3.9, 3.25, 1.2, 1.08, [['Em quais posições há 8?', '', 'FaSearch', C.accent1], ['Qual é a última posição?', '', 'FaFlagCheckered', C.accent2], ['moedas[6] existe?', '', 'FaQuestion', C.accent4]], 16);
  s.addNotes('6 min. Respostas: 15, 30, 6, 31, 8. Posições 1 e 3. Última: 5. moedas[6] não existe. Quem responde 8 para moedas[2] contou a partir do 1: peça que leia o número de cima.');

  s = novo('ATIVIDADE', VET);
  s.addText('Parte B: três mudanças, na ordem', { placeholder: 'title' });
  codigo(s, ['moedas[1] = 50;', 'moedas[4] = moedas[4] + 3;', 'moedas[0] = moedas[5];'], 0.6, 1.5, 7.0, 1.95, 21, 'middle');
  cartao(s, 7.9, 1.5, 4.8, 1.95, { fill: LAR, sombra: false });
  txt(s, 'Leia da direita para a esquerda: primeiro pega o valor, depois guarda na posição.', { x: 8.2, y: 1.5, w: 4.2, h: 1.95, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, 'Como ficam os baús depois das três linhas?', { x: 0.6, y: 3.65, w: 12.1, h: 0.5, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  fileira(s, ['', '', '', '', '', ''], 0.6, 4.25, 1.92, 1.6, { tamPos: 20 });
  txt(s, 'Para pensar: na última linha, o baú da posição 5 ficou vazio?', { x: 0.6, y: 6.05, w: 12.1, h: 0.65, fontSize: 20, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  s.addNotes('3 min. Respostas: 20, 50, 30, 8, 15, 20. O baú 5 continua com 20: o programa copia o valor, não tira. A imagem está em Gabaritos/img/at01_baus_depois.png.');

  s = novo('ATIVIDADE', VET);
  s.addText('Parte C: percorrer e contar', { placeholder: 'title' });
  codigo(s, ['for (int i = 0; i < moedas.Length; i++)', '{', '    if (moedas[i] > 10)', '    {', '        bausCheios = bausCheios + 1;', '    }', '}'], 0.6, 1.5, 6.3, 3.0, 16, 'middle');
  tabela(s, [['i', 'moedas[i]', 'Mais de 10?', 'bausCheios'], ['antes', '—', '—', '0'], ['0', '15', 'Sim', '1'], ['1', '', '', ''], ['2', '', '', ''], ['3', '', '', ''], ['4', '', '', ''], ['5', '', '', '']], 7.2, 1.5, 5.5, [1.0, 1.4, 1.6, 1.5], { tam: 17, rowH: 0.52, negritoCol0: true });
  cartao(s, 0.6, 4.75, 6.3, 0.92, { fill: LAR, sombra: false });
  txt(s, 'Valores do começo: 15, 8, 30, 8, 12, 20', { x: 0.9, y: 4.75, w: 5.8, h: 0.92, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'Com qual valor de i o laço para?', 5.95, 0.85, 22);
  s.addNotes('3 min. Respostas: 8, Não, 1; 30, Sim, 2; 8, Não, 2; 12, Sim, 3; 20, Sim, 4. O laço para com i valendo 6: 6 < 6 é Não. Volte aos valores do começo, sem as mudanças da Parte B.');

  s = novo('CONTEUDO', VET);
  s.addText('Em C#: um nome só para todos', { placeholder: 'title' });
  codigo(s, ['int[] camisas = { 10, 7, 9, 23, 5 };'], 0.6, 1.5, 12.1, 0.95, 26, 'middle');
  [['int[]', 'Números inteiros, vários.', C.accent1], ['camisas', 'O nome do vetor.', C.accent2], ['{ ... }', 'Os valores, em ordem.', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 2.7, 3.85, 1.0, { line: b[2] });
    txt(s, [{ text: b[0], options: { fontFace: 'Courier New', bold: true, color: b[2], fontSize: 19 } }, { text: '   ' + b[1] }], { x: x + 0.2, y: 2.7, w: 3.55, h: 1.0, fontSize: 16, valign: 'middle' });
  });
  codigo(s, CF('Exemplo_CamisasComVetor').slice(2), 0.6, 3.95, 7.6, 1.75, 14, 'middle');
  consoleTela(s, TELA('Exemplo_CamisasComVetor'), 8.5, 3.95, 4.2, 1.75, 14);
  destaqueFinal(s, 'O número saiu do nome e foi para dentro dos colchetes. Agora o for alcança todos.', 5.95, 0.85, 20);
  s.addNotes('Demonstração, 10 min com os slides 15 a 17. Abra Material_do_Docente/Demonstracao_Camisas e execute. Apague as cinco variáveis e escreva o vetor; apague as cinco mensagens e escreva o for. Depois acrescente ", 11, 8" dentro das chaves: aparecem 7 armários, sem mexer no for. A tela é a execução real.');

  s = novo('CONTEUDO', VET);
  s.addText('Percorrer: do primeiro ao último lugar', { placeholder: 'title' });
  await imagem(s, BLD('percorrer_slide.png'), 0.6, 1.4, 7.0, 5.4, 'Fluxograma que percorre o vetor: i começa em 0, pergunta se é menor que o tamanho, mostra o valor da posição i, soma 1 e volta para a pergunta');
  tresCartoes(s, 7.9, 4.8, 1.4, 1.38, 1.24, [['Começa em 0', 'A primeira posição.', 'FaFlag', C.accent1], ['Pergunta: i < tamanho?', 'Menor, e não menor ou igual.', 'FaQuestion', C.accent2], ['Soma 1', 'Vai para o próximo lugar.', 'FaPlusCircle', C.accent3]], 17);
  cartao(s, 7.9, 5.55, 4.8, 1.25, { fill: LAR, sombra: false });
  txt(s, 'Com 5 lugares, a última posição é a 4.', { x: 8.15, y: 5.55, w: 4.35, h: 1.25, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Fluxograma real do draw.io (Atividades/drawio/Exemplo_PercorrerVetor.drawio). Siga o caminho com o dedo: i vale 0; 0 é menor que 5? Sim; mostra; soma 1. São as três peças da Aula 10. Se alguém perguntar do <=: vamos fazer isso de propósito daqui a pouco.');

  s = novo('CONTEUDO', VET);
  s.addText('Dois jeitos de criar um vetor', { placeholder: 'title' });
  [['Já sei os valores', 'Eles vão entre as chaves.', ['int[] gols = { 2, 0, 3, 1 };'], [2, 0, 3, 1], C.accent1], ['Só sei quantos são', 'Os valores vêm depois, do teclado.', ['int[] gols = new int[4];'], [0, 0, 0, 0], C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.45, 5.95, 4.15, { line: b[4] });
    txt(s, b[0], { x: x + 0.3, y: 1.6, w: 5.4, h: 0.5, fontSize: 23, bold: true, color: b[4], valign: 'middle' });
    txt(s, b[1], { x: x + 0.3, y: 2.1, w: 5.4, h: 0.45, fontSize: 18, valign: 'middle' });
    codigo(s, b[2], x + 0.3, 2.7, 5.35, 0.8, 18, 'middle');
    fileira(s, b[3], x + 0.5, 3.8, 1.15, 1.5, { tamPos: 18, tamVal: 30 });
  });
  destaqueFinal(s, [{ text: 'new int[4]: ', options: { bold: true, color: C.accent2, fontFace: 'Courier New' } }, { text: 'uma fileira nova, com 4 lugares. Todos começam com 0.' }], 5.85, 0.95, 21);
  s.addNotes('Fim da demonstração, 2 min. O segundo jeito é o da AT03 e o do Monitor de Turno. Todo lugar de um vetor de números começa com 0. O tamanho não muda depois: para ter outro tamanho, cria-se outro vetor.');

  // ===== E3 — Jogo (18 a 25)
  pres.addSection({ title: JOGO });
  aberturaAtividade(JOGO, { n: 2, titulo: 'O vetor humano', formato: 'AT02 · equipes de 4 · 20 min', icone: 'FaStickyNote',
    ensinado: ['Achar a posição que o programa chama', 'Dizer o que aparece na tela', 'Separar posição de valor'],
    ferramenta: ['Uma folha de cartões por equipe', 'Lápis e borracha', 'Sem computador'],
    esperado: ['A pessoa certa levanta o cartão', 'Pelo menos 5 dos 8 pontos', 'Explicar a resposta'],
    conduzir: 'a rodada 1 é treino, com todos juntos; nas rodadas 2 a 5, todos levantam ao mesmo tempo, ao sinal.',
    notas: 'E3, 20 min: 3 de abertura e regras, 5 rodadas de 3 min e 2 de fechamento. Respostas (posições; tela): 0; 30 · 3; 20 · 1 e 2; 65 · 1; 12 · 1, 2 e 3; 70. O placar não vira nota. Quem não puder ficar em pé ou levantar o cartão joga com os cartões sobre a mesa, apontando ou falando; dê o sinal com a voz e com a mão.' });

  s = novo('ATIVIDADE', JOGO);
  s.addText('Cada pessoa é uma posição', { placeholder: 'title' });
  fileira(s, [30, 10, 40, 20], 0.6, 1.4, 2.93, 1.75, { tamPos: 22, tamVal: 42 });
  codigo(s, ['int[] pontos = { 30, 10, 40, 20 };'], 0.6, 3.35, 12.1, 0.75, 20, 'middle');
  txt(s, lista(['Fiquem lado a lado: a posição 0 fica à esquerda de quem olha.', 'Leiam o programa do slide. Ao sinal, levanta o cartão azul quem foi chamado, para mostrar ou para mudar.', 'Escrevam o que aparece na tela no cartão “nossa resposta”.', 'Vale 1 ponto pelas pessoas certas e 1 ponto pela resposta da tela.', 'Em toda rodada, os valores voltam para 30, 10, 40 e 20. Troquem de posição.']), { x: 0.9, y: 4.35, w: 11.6, h: 2.5, fontSize: 18.5, paraSpaceAfter: 6 });
  s.addNotes('Em equipe de 3, uma pessoa cuida de duas posições. Mostre os cartões: azul é a posição, branco é o valor. Na rodada 1, faça junto, com a turma toda.');

  rodada(1, 'Quem é a posição 0?', ['Console.WriteLine(pontos[0]);'], 21, 'Rodada 1, treino. Resposta: levanta a posição 0; na tela, 30. Só passe para a rodada 2 quando todas as equipes acertarem.');
  rodada(2, 'Faça primeiro a conta de dentro dos colchetes', ['Console.WriteLine(', '    pontos[pontos.Length - 1]);'], 20, 'Rodada 2. Resposta: posição 3; na tela, 20. pontos.Length é 4, e 4 - 1 é 3: a última posição é sempre o tamanho menos 1. Quem procura a posição 4 não encontra ninguém: é a exceção da próxima atividade.');
  rodada(3, 'A primeira linha muda um valor', ['pontos[1] = 25;', '', 'Console.WriteLine(pontos[1] + pontos[2]);'], 17.5, 'Rodada 3. Resposta: posições 1 e 2; na tela, 65. A posição 1 troca o cartão 10 pelo 25; 25 + 40 = 65. Quem responde 50 somou o 10 antigo.');
  rodada(4, 'O + 2 está dentro ou fora dos colchetes?', ['Console.WriteLine(pontos[1] + 2);'], 20, 'Rodada 4. Resposta: posição 1; na tela, 12. É 10 + 2. Quem levanta a posição 3 e responde 20 leu pontos[1 + 2] (teste real: aparece 20).');
  rodada(5, 'Onde o for começa? Onde ele para?', ['int total = 0;', '', 'for (int i = 1; i < 4; i++)', '{', '    total = total + pontos[i];', '}', '', 'Console.WriteLine(total);'], 16, 'Rodada 5. Resposta: posições 1, 2 e 3; na tela, 70. Começa em 1: a posição 0 fica fora. 10 + 40 + 20. Quem responde 100 somou todos.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('O que o jogo mostrou', { placeholder: 'title' });
  [['A última posição', 'É o tamanho menos 1.', 'FaFlagCheckered', C.accent1], ['Guardar', 'O valor novo apaga o que havia no lugar.', 'FaSave', C.accent2], ['Posição e valor', 'Dentro dos colchetes é posição. Fora, é valor.', 'FaHashtag', C.accent3], ['O for', 'Onde ele começa e termina decide quem participa.', 'FaSyncAlt', C.accent4]].forEach((b, i) => {
    const x = 0.6 + (i % 2) * 6.15, y = 1.5 + Math.floor(i / 2) * 1.75;
    cartao(s, x, y, 5.95, 1.55);
    circuloIcone(s, b[2], x + 0.3, y + 0.32, 0.9, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.5, y, w: 4.3, h: 1.55, fontSize: 18, valign: 'middle' });
  });
  destaqueFinal(s, [{ text: 'Desempate: ', options: { bold: true, color: C.accent2 } }, { text: 'o que acontece com Console.WriteLine(pontos[4]);?' }], 5.3, 1.3, 22);
  s.addNotes('E3, 2 min. Pergunte: em qual rodada cada ideia apareceu? Última posição, 2; guardar, 3; posição e valor, 4; for, 5. Desempate, só se houver empate: a posição 4 não existe, e o programa para no meio (teste real: IndexOutOfRangeException). Se não houver empate, deixe a pergunta no ar: ela é respondida na Atividade 3.');

  // ===== E4 — Os gols (26 a 33)
  const GOL = 'Os gols jogo a jogo';
  pres.addSection({ title: GOL });
  aberturaAtividade(GOL, { n: 3, titulo: 'Os gols jogo a jogo', formato: 'AT03 · individual, junto com o docente · 40 min', icone: 'FaLaptopCode',
    ensinado: ['Guardar no vetor o que é digitado', 'Mostrar e consultar sem digitar de novo', 'Ler a mensagem da posição que não existe'],
    ferramenta: ['Visual Studio', 'Projeto AT03_GolsJogoAJogo', 'Guia do Visual Studio, seção 16'],
    esperado: ['A lista certa: 2, 0, 3 e 1', 'A consulta de um jogo', 'Um jogo que não existe é recusado'],
    conduzir: 'o programa que esquece (4), o vetor (12), um por um (8), consultar (6), o erro de propósito (10).',
    notas: 'E4, 40 min. Respostas: total 6; o for começa em 0 e vai enquanto i < gols.Length; o jogo 5 procura a posição 4, que não existe; a recusa usa numero < 1 || numero > gols.Length. Código no Gabarito, seção 3.' });

  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 1: o programa que esquece', { placeholder: 'title' });
  codigo(s, CF('AT03_GolsJogoAJogo'), 0.6, 1.5, 7.5, 3.8, 15.5, 'middle');
  tresCartoes(s, 8.4, 4.3, 1.5, 1.3, 1.2, [['Execute com 2, 0, 3 e 1', '', 'FaPlay', C.accent3], ['Qual é o total?', '', 'FaCalculator', C.accent1], ['Sem subir a tela: quantos gols no jogo 3?', '', 'FaQuestion', C.accent2]], 16.5);
  destaqueFinal(s, 'Em qual variável esse número está guardado?', 5.6, 1.1, 24);
  s.addNotes('4 min. O total é 6. Em nenhuma: a variável gols nasce dentro do laço e recebe um valor novo a cada volta. O número 3 aparece na tela, mas o programa não se lembra dele.');

  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 2: o vetor guarda', { placeholder: 'title' });
  codigo(s, ['int[] gols = new int[4];', '', '...', 'gols[i] = Convert.ToInt32(Console.ReadLine());'], 0.6, 1.45, 7.0, 1.95, 15.5, 'middle');
  await imagem(s, AI('vetor_vazio.png'), 7.9, 1.45, 4.8, 1.95, 'O vetor gols com 4 lugares, todos com zero', { moldura: false });
  passos(s, ['Crie o vetor na primeira linha', 'Mude o for: em que número começa? Até onde vai?', 'Guarde a leitura no lugar i. O int do começo da linha sai', 'Na mensagem, {i + 1}. Na soma, gols[i]'], 0.6, 3.6, 12.1, 0.62, 0.7, 18);
  destaqueFinal(s, 'Execute com os mesmos gols. O total continua igual?', 6.42, 0.5, 18);
  s.addNotes('12 min. Faça junto, uma linha por vez. for (int i = 0; i < gols.Length; i++). O total continua 6. Se sobrar o int na leitura, o Visual Studio reclama. Sem o [i]: CS0029, não é possível converter int em int[].');

  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 3: mostre um por um', { placeholder: 'title' });
  consoleTela(s, trecho(TELA('AT03_passo3_lista'), 'Total de gols', 'Jogo 4'), 0.6, 1.5, 5.6, 2.8, 20);
  await imagem(s, AI('vetor_gols.png'), 6.5, 1.5, 6.2, 2.8, 'O vetor gols com 2, 0, 3 e 1 nas posições 0 a 3', { moldura: false });
  passos(s, ['Depois do total, escreva outro for', 'Ele percorre o mesmo vetor e mostra cada valor'], 0.6, 4.5, 12.1, 0.62, 0.7, 19);
  destaqueFinal(s, 'O programa precisou perguntar os gols de novo? Por quê?', 6.0, 0.8, 21);
  s.addNotes('8 min. Tela real, com 2, 0, 3 e 1. Não precisou: os gols estão guardados no vetor. O segundo for também usa i; pode, porque cada i só existe dentro do seu laço (Aula 10). Se a lista mostrar Jogo 0, faltou o + 1.');

  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 4: consulte um jogo', { placeholder: 'title' });
  codigo(s, ['Console.Write("Qual jogo você quer ver? ");', 'int numero = Convert.ToInt32(Console.ReadLine());', '', 'Console.WriteLine($"Gols no jogo {numero}: {gols[numero - 1]}");'], 0.6, 1.5, 12.1, 1.85, 17, 'middle');
  [['As pessoas', 'Jogo 1, jogo 2, jogo 3, jogo 4', 'FaUser', C.accent2], ['O vetor', 'Posição 0, posição 1, posição 2, posição 3', 'FaTable', C.accent1]].forEach((b, i) => {
    const y = 3.6 + i * 1.12;
    cartao(s, 0.6, y, 12.1, 0.98, { line: b[3] });
    circuloIcone(s, b[2], 0.85, y + 0.15, 0.68, b[3]);
    txt(s, b[0], { x: 1.8, y, w: 2.7, h: 0.98, fontSize: 21, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[1], { x: 4.6, y, w: 7.9, h: 0.98, fontSize: 20, valign: 'middle' });
  });
  destaqueFinal(s, 'Teste com o jogo 3. Por que está escrito numero - 1?', 5.9, 0.9, 22);
  s.addNotes('6 min. A pessoa conta a partir do 1; o vetor, a partir do 0. O jogo 3 está na posição 2. Sem o - 1, o jogo 2 mostraria os gols do jogo 3 (teste real).');

  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 5: peça um jogo que não existe', { placeholder: 'title' });
  passos(s, ['Execute com o botão verde e peça o jogo 5', 'Copie o nome da exceção', 'Que posição o programa procurou? Quais existem?', 'Pare a depuração: Shift + F5', 'Escreva a recusa com while, como na Aula 10', 'Teste com 5, depois 0, depois 3'], 0.6, 1.45, 7.7, 0.66, 0.76, 17.5);
  cartao(s, 8.6, 1.45, 4.1, 4.46, { line: C.accent4 });
  circuloIcone(s, 'FaBug', 10.05, 1.75, 1.2, C.accent4);
  txt(s, [{ text: 'O programa vai parar.', options: { bold: true, color: C.accent4, fontSize: 21, breakLine: true } }, { text: 'É de propósito. Leia a mensagem antes de mexer no código.' }], { x: 8.9, y: 3.15, w: 3.5, h: 2.6, fontSize: 19, align: 'center', paraSpaceAfter: 6 });
  destaqueFinal(s, 'O while pergunta de novo enquanto o número for menor que ___ ou maior que ___', 6.1, 0.72, 19);
  s.addNotes('10 min com o próximo slide. Respostas: System.IndexOutOfRangeException; procurou a posição 4 (5 - 1); existem 0, 1, 2 e 3; menor que 1 || maior que gols.Length. numero nasce antes do while, com 0. Aceite o 4 no lugar de gols.Length, mas pergunte: e se o campeonato tiver 5 jogos?');

  s = novo('CONTEUDO', GOL);
  s.addText('A mensagem diz o que aconteceu', { placeholder: 'title' });
  await imagem(s, T('vs_19_posicao_que_nao_existe.png'), 0.6, 1.4, 7.9, 4.85, 'O Visual Studio parado na linha 8, com a mensagem IndexOutOfRangeException e a janela Locais');
  [['1', 'A linha onde parou', 'Qual vetor? O que está nos colchetes?', C.accent1], ['2', 'O nome da exceção', 'Index out of range: posição fora do vetor.', C.accent2], ['3', 'A janela Locais', 'i vale 4. O vetor tem 4 lugares: de 0 a 3.', C.accent3]].forEach((b, i) => {
    const y = 1.4 + i * 1.65;
    cartao(s, 8.8, y, 3.9, 1.5);
    selo(s, b[0], 8.98, y + 0.45, 0.6, b[3]);
    txt(s, [{ text: b[1], options: { bold: true, color: b[3], fontSize: 17.5, breakLine: true } }, { text: b[2] }], { x: 9.75, y, w: 2.85, h: 1.5, fontSize: 15.5, valign: 'middle' });
  });
  txt(s, 'Tela do Exemplo_PosicaoQueNaoExiste, que usa i <= gols.Length. Na sua atividade, a linha é outra; a mensagem é a mesma.', { x: 0.6, y: 6.38, w: 12.1, h: 0.45, fontSize: 14.5, color: C.accent5, valign: 'middle' });
  s.addNotes('Captura real do Visual Studio 2026 (Enterprise), de 23/12/2026. Leia com a turma: o nome, a linha, o valor da posição. A mensagem está em inglês: Index was outside the bounds of the array, o índice estava fora dos limites do vetor. Este exemplo mostra a outra causa comum: <= no for. Guia do Visual Studio, seção 16.');

  s = novo('ESCURO', GOL);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta: em qual partida foi o recorde?', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo de 15 min, não letivo. Confira se todos salvaram o AT03_GolsJogoAJogo com a recusa.');

  // ===== E5 — O ranking (34 a 37)
  const RAN = 'O ranking';
  pres.addSection({ title: RAN });
  s = novo('CONTEUDO', RAN);
  s.addText('O maior valor e o lugar dele', { placeholder: 'title' });
  [['Na Aula 10', 'Qual foi o melhor salto?', ['if (distancia > melhor)', '{', '    melhor = distancia;', '}'], 'FaRunning', C.accent1], ['Hoje', 'Qual foi e em qual tentativa?', ['if (saltos[i] > melhor)', '{', '    melhor = saltos[i];', '    tentativa = i + 1;', '}'], 'FaMedal', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 4.0, { line: b[4] });
    circuloIcone(s, b[3], x + 0.3, 1.72, 0.9, b[4]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[4], fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.4, y: 1.65, w: 4.4, h: 1.05, fontSize: 18, valign: 'middle' });
    codigo(s, b[2], x + 0.3, 2.95, 5.35, 2.3, 17, 'middle');
  });
  destaqueFinal(s, 'A melhor marca mudou? Guarde também onde foi, com o número que a pessoa entende.', 5.75, 1.0, 20.5);
  s.addNotes('E5, parte dos 7 min do papel. O salto em distância da Aula 10, agora com as marcas num vetor (teste real: 4,82, 5,31 e 5,10 dão 5,31 m, na tentativa 2). As duas linhas ficam no mesmo if: quando a marca muda, a tentativa muda junto. Na AT04, a mesma ideia com os pontos: não escreva o código dela aqui.');

  aberturaAtividade(RAN, { n: 4, titulo: 'O ranking da rodada', formato: 'AT04 · individual, junto com o docente · 25 min', icone: 'FaGamepad',
    ensinado: ['Guardar o maior e a posição dele', 'Contar os valores que passam de um limite', 'Usar o tamanho do vetor no for'],
    ferramenta: ['Papel, para a tabela', 'Visual Studio', 'Projeto AT04_RankingDaRodada'],
    esperado: ['Recorde, partida e contagem certos', 'Os três testes sem mexer no for'],
    conduzir: 'papel (7), executar (3), código (9), testes (4), para pensar (2).',
    notas: 'E5, 25 min. Respostas dos testes: 1) 2500, partida 3, 2 boas; 2) 3000, partida 1, 1 boa; 3) 2000, partida 2, 2 boas. Código no Gabarito, seção 4.' });

  s = novo('ATIVIDADE', RAN);
  s.addText('No papel: duas perguntas em cada partida', { placeholder: 'title' });
  tabela(s, [['i', 'pontos[i]', '> recorde?', 'recorde', 'melhorPartida', '>= 2000?', 'partidasBoas'], ['antes', '—', '—', '0', '1', '—', '0'], ['0', '1200', '', '', '', '', ''], ['1', '900', '', '', '', '', ''], ['2', '2500', '', '', '', '', ''], ['3', '1800', '', '', '', '', ''], ['4', '2100', '', '', '', '', '']],
    0.6, 1.5, 12.1, [1.0, 1.6, 1.75, 1.6, 2.25, 1.75, 2.15], { tam: 18, rowH: 0.56, negritoCol0: true });
  [['Partida boa', '2000 pontos ou mais.', 'FaStar', C.accent3], ['Quando i vale 2', 'Que número vai para melhorPartida?', 'FaQuestion', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 5.65, 5.95, 1.1);
    circuloIcone(s, b[2], x + 0.22, 5.86, 0.68, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 19, breakLine: true } }, { text: b[1] }], { x: x + 1.1, y: 5.65, w: 4.7, h: 1.1, fontSize: 17, valign: 'middle' });
  });
  s.addNotes('7 min com o slide 34. Respostas: 0: Sim, 1200, 1, Não, 0. 1: Não, 1200, 1, Não, 0. 2: Sim, 2500, 3, Sim, 1. 3: Não, 2500, 3, Não, 1. 4: Não, 2500, 3, Sim, 2. Quando i vale 2, vai o 3. A partida de 2100 não é recorde, mas é boa: por isso são dois if separados, e não else if.');

  s = novo('ATIVIDADE', RAN);
  s.addText('No Visual Studio: o ranking', { placeholder: 'title' });
  passos(s, ['Execute: o que falta no fim?', 'Antes do laço: crie as três variáveis', 'No laço: o if do recorde, com duas linhas', 'No laço: o if das partidas boas', 'Depois do laço: mostre as duas mensagens'], 0.6, 1.5, 5.9, 0.78, 0.92, 17);
  tabela(s, [['Teste', 'Entre as chaves', 'Recorde', 'Partida', 'Boas'], ['1', '1200, 900, 2500, 1800, 2100', '', '', ''], ['2', '3000, 100, 200', '', '', ''], ['3', '1999, 2000, 500, 2000, 700, 100', '', '', '']], 6.8, 1.5, 5.9, [0.75, 2.45, 1.0, 0.95, 0.75], { tam: 15.5, rowH: 0.74 });
  consoleTela(s, trecho(TELA('AT04_RankingDaRodada_solucao'), 'Recorde', 'Partidas com'), 6.8, 4.75, 5.9, 1.2, 15);
  destaqueFinal(s, 'Os testes têm 5, 3 e 6 partidas. Por que o for funcionou sem mudar?', 6.15, 0.68, 19);
  s.addNotes('18 min: executar 3, código 9, testes 4, para pensar 2. A tela é a do teste 1, real, a mesma do caderno. Teste 2: 3000, na partida 1; 1 boa. Teste 3: 2000, na partida 2; 2 boas. Com >= no recorde, o teste 3 diria partida 4. O for não mudou porque usa pontos.Length.');

  // ===== E6 — Desafio (38 a 46)
  const DES = 'Desafio da SA3';
  pres.addSection({ title: DES });
  s = novo('CONTEUDO', DES);
  s.addText('Hoje, o Monitor se lembra', { placeholder: 'title' });
  const SOL = TELA('SA3_MonitorDeTurno_aula11', 1);
  consoleTela(s, ['Opção: 3'].concat(trecho(SOL, 'LEITURAS DO TURNO', 'Leitura 4')), 0.6, 1.4, 6.9, 2.45, 16.5);
  consoleTela(s, ['Opção: 2'].concat(trecho(SOL, 'RESUMO DO TURNO', 'Alertas')), 0.6, 4.0, 6.9, 2.8, 16.5);
  tresCartoes(s, 7.8, 4.9, 1.4, 1.12, 0.98, [['Mostra uma por uma', '', 'FaListOl', C.accent1], ['Marca o alerta: 70 °C ou mais', '', 'FaExclamationTriangle', C.accent4], ['Diz em que leitura foi a máxima', '', 'FaSearch', C.accent3]], 15.5);
  cartao(s, 7.8, 4.9, 4.9, 1.9, { fill: LAR, sombra: false });
  txt(s, 'Dois turnos com a mesma média podem ser diferentes?', { x: 8.1, y: 4.9, w: 4.4, h: 1.9, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('E6, 3 min. Telas reais da solução, com 68; 72,5; 91; 64,5. Podem: quatro leituras de 74 °C também dão média 74,0, mas sem o pico de 91 °C (Raciocínio Lógico e Análise de Dados, PC p. 28). O limite de 70 °C é o começo da faixa ATENÇÃO da P-07, regra fictícia da SA2. Não mostre o código pronto.');

  const VOL = CF('Exemplo_VoltasDaCorrida');
  s = novo('CONTEUDO', DES);
  s.addText('A corrida: o tamanho vem do teclado', { placeholder: 'title' });
  codigo(s, trecho(VOL, 'Console.Write("Quantas voltas', 'double[] tempos'), 0.6, 1.5, 12.1, 1.75, 17, 'middle');
  [['Pergunta', 'Quantas voltas? 3', 'FaKeyboard', C.accent1], ['Cria a fileira', 'Uma nova, com 3 lugares.', 'FaTable', C.accent2], ['Tudo com 0', 'Ainda não há nenhum tempo.', 'FaInbox', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 3.5, 3.85, 1.25);
    circuloIcone(s, b[2], x + 0.2, 3.75, 0.76, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 19, breakLine: true } }, { text: b[1] }], { x: x + 1.1, y: 3.5, w: 2.65, h: 1.25, fontSize: 16, valign: 'middle' });
  });
  txt(s, 'tempos', { x: 1.5, y: 5.05, w: 2.0, h: 1.5, fontFace: 'Courier New', fontSize: 24, bold: true, color: C.accent1, valign: 'middle' });
  fileira(s, [0, 0, 0], 3.7, 5.05, 2.0, 1.55, { tamPos: 20, tamVal: 34 });
  txt(s, 'A última posição é a 2.', { x: 10.2, y: 5.05, w: 2.5, h: 1.5, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('E6, 7 min com os slides 40 a 42. Execute o Exemplo_VoltasDaCorrida com 3 voltas: 95,2; 88,7; 91,4. A ordem importa: primeiro a pergunta, depois o new. Com 5 voltas, a fileira teria 5 lugares.');

  s = novo('CONTEUDO', DES);
  s.addText('Primeiro laço: guardar', { placeholder: 'title' });
  codigo(s, VOL.slice(VOL.findIndex((l) => l.startsWith('for (')), VOL.findIndex((l) => l === '}') + 1), 0.6, 1.5, 12.1, 2.05, 18, 'middle');
  fileira(s, ['95,2', '88,7', '91,4'], 0.6, 3.85, 2.2, 1.65, { tamPos: 20, tamVal: 32 });
  tresCartoes(s, 7.9, 4.8, 3.85, 0.86, 0.79, [['A pessoa lê: volta i + 1', '', 'FaUser', C.accent2], ['O valor vai para a posição i', '', 'FaSave', C.accent1]], 15.5);
  destaqueFinal(s, 'Depois deste laço, os três tempos continuam guardados. Dá para usar quantas vezes quiser.', 5.8, 1.0, 20);
  s.addNotes('A volta 1 fica na posição 0; a volta 2, na 1; a volta 3, na 2. Pergunte: onde está o tempo da volta 2? Na posição 1. No Monitor, antes de guardar há a recusa da Etapa 1.');

  s = novo('CONTEUDO', DES);
  s.addText('Segundo laço: mostrar e procurar', { placeholder: 'title' });
  const seg = VOL.slice(VOL.findIndex((l) => l.startsWith('double melhor')), VOL.lastIndexOf('}') + 1).filter((l) => l !== 'Console.WriteLine();');
  codigo(s, seg.filter((l, i) => !(l === '' && seg[i - 1] === '')), 0.6, 1.35, 7.9, 5.5, 12.5, 'middle');
  consoleTela(s, trecho(TELA('Exemplo_VoltasDaCorrida'), 'Volta 1', 'Melhor volta'), 8.8, 1.35, 3.9, 1.65, 14);
  tresCartoes(s, 8.8, 3.9, 3.2, 1.23, 1.12, [['Mostra', 'com META até 90 s', 'FaTv', C.accent1], ['Compara', 'guarda a melhor', 'FaBalanceScale', C.accent2], ['Lembra onde', 'a volta da melhor', 'FaMapMarkedAlt', C.accent3]], 15);
  s.addNotes('Tela real, com 95,2; 88,7; 91,4. São dois if independentes, como na Atividade 4. Aqui ganha o menor tempo: por isso começa com 999 e usa <. Pergunte: na máxima da temperatura, com quanto começa e qual é o sinal?');

  s = novo('CONTEUDO', DES);
  s.addText('Da corrida para a prensa P-07', { placeholder: 'title' });
  tabela(s, [['Na corrida', 'No Monitor de Turno'], ['voltas', 'quantidade'], ['tempos', 'temperaturas'], ['META: 90 s ou menos', 'ALERTA: 70 °C ou mais'], ['a volta do melhor tempo', 'a leitura da máxima']], 0.6, 1.5, 12.1, [5.5, 6.6], { tam: 23, rowH: 0.76 });
  destaqueFinal(s, [{ text: 'O problema é parecido. ', options: { bold: true, color: C.accent2 } }, { text: 'Deixe o Exemplo_VoltasDaCorrida aberto e troque uma coisa por vez.' }], 5.65, 1.1, 20);
  s.addNotes('A diferença: na corrida, tudo acontece em seguida; no Monitor, guardar fica na opção 1 e usar fica nas opções 2 e 3. Por isso o vetor nasce antes do menu, vazio, e ganha o tamanho certo na opção 1. Não escreva o código do Monitor.');

  aberturaAtividade(DES, { n: 5, titulo: 'As leituras do turno', formato: 'AT05 · individual · 70 min', icone: 'FaIndustry',
    ensinado: ['Guardar numa opção do menu e usar em outras', 'Listar as leituras com os alertas', 'Fazer as contas a partir do vetor'],
    ferramenta: ['Visual Studio', 'Terminal, com o Git', 'Exemplo_VoltasDaCorrida, aberto ao lado'],
    esperado: ['Os quatro testes certos', 'O terceiro commit da SA3', 'O registro de decisões'],
    conduzir: 'A ajuste (6), B guardar (20), C a lista (14), D o resumo (17), E testes e commit (8), conferência (5).',
    notas: 'E6, 70 min. Quando alguém chamar, pergunte primeiro: o que a mensagem diz? Onde você já procurou? (LOG-CS04). A AT07 é para quem não terminou a Parte B em 26 min, ou desde o começo, para quem combinou essa adequação. Conferência V1 a V6: Critérios, seção 2.' });

  s = novo('ATIVIDADE', DES);
  s.addText('Partes A e B: ajustar e guardar', { placeholder: 'title' });
  parte(s, 0.6, 'Parte A · 6 min', 'O ajuste', ['Faça o ajuste do seu portfólio', 'Mostre ao docente e receba o visto', 'Com 71,5 e 64,5, a média é 68,0?', 'No Terminal, git status. Mudou? Grave o commit do ajuste'], C.accent1, 4.7, 19);
  parte(s, 5.55, 'Parte B · 20 min', 'O vetor', ['Antes do menu: o vetor vazio, com new double[0]', 'No começo da opção 1: quantidade volta para 0', 'Recuse a quantidade fora de 1 a 8', 'Depois da recusa: crie a fileira do tamanho certo', 'Mude o for para começar em 0 e use {i + 1} na mensagem', 'Guarde só a temperatura aceita', 'Teste: 68; 72,5; 91; 64,5. A média ainda é 74,0?'], C.accent2, 7.15, 19);
  s.addNotes('Na Parte A, veja o ajuste e dê o visto na folha. Na Parte B: temperaturas = new double[quantidade]; sem double[] na frente, porque o vetor já tem nome; e temperaturas[i] = temperatura; depois da chave que fecha a recusa. Não pergunta nenhuma temperatura? Faltou o new do tamanho certo. Na segunda vez não pergunta a quantidade? Faltou voltar para 0.');

  s = novo('ATIVIDADE', DES);
  s.addText('Partes C e D: listar e resumir', { placeholder: 'title' });
  parte(s, 0.6, 'Parte C · 14 min', 'A opção 3', ['No menu: “3 - Ver leituras do turno”', 'Inválida agora diz “Escolha 1, 2, 3 ou 0.”', 'Sem leituras: o aviso da opção 2', 'Com leituras: o título e a lista', '70 °C ou mais: “ - ALERTA” no fim', 'Teste com as mesmas 4 leituras'], C.accent1, 5.6, 19);
  parte(s, 6.45, 'Parte D · 17 min', 'As contas na opção 2', ['Recorte da opção 1 a soma e os dois if', 'Na opção 2: crie soma, maxima e minima', 'Percorra o vetor e cole as contas dentro do for', 'Execute: a média ainda é 74,0? Só então continue', 'Conte os alertas', 'Guarde a leitura da máxima', 'Mostre os dois no resumo'], C.accent2, 6.25, 19);
  s.addNotes('ALERTA nas leituras 2 e 3. Na Parte D, temperatura vira temperaturas[i]. leituraDaMaxima muda no if da máxima e recebe i + 1. Média dobrada na segunda consulta: a soma nasceu fora da opção 2. As partes A a C já são uma entrega que funciona: quem parar aqui grava o commit e faz a D no início da Aula 12.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte E: teste, grave e confira', { placeholder: 'title' });
  tabela(s, [['', 'Sem fechar o programa', 'Opção 3', 'Opção 2'], ['1', 'Nada registrado', 'O aviso', 'O aviso'], ['2', '68; 72,5; 91; 64,5', 'ALERTA na 2 e na 3', 'Média 74,0 · Máx. 91,0, na 3 · Mín. 64,5 · 2 alertas'], ['3', 'Quantas? 0, 9, 2. Leituras: 200; -5; 69; 70', 'ALERTA só na 2', 'Média 69,5 · Máx. 70,0, na 2 · Mín. 69,0 · 1 alerta'], ['4', '1 leitura: 50', 'Sem ALERTA', '50,0 nas três · 0 alertas']],
    0.6, 1.35, 7.9, [0.4, 2.6, 1.75, 3.15], { tam: 14.5, rowH: 0.6, negritoCol0: true });
  cartao(s, 8.75, 1.35, 3.95, 3.4);
  txt(s, 'Confira antes de chamar', { x: 8.95, y: 1.42, w: 3.6, h: 0.42, fontSize: 17, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, ['Um for guarda todas', 'A lista e o aviso', 'Os alertas, também com 70', 'As contas na opção 2', 'Sei explicar o i + 1', '3 commits, tudo gravado'].flatMap((t, i, a) => [{ text: `V${i + 1}  `, options: { bold: true, color: C.accent1 } }, { text: t, options: { breakLine: i < a.length - 1 } }]), { x: 8.95, y: 1.9, w: 3.65, h: 2.85, fontSize: 16, paraSpaceAfter: 5, valign: 'middle' });
  terminal(s, ['PS LOG\\SA3_MonitorDeTurno> git status', 'PS LOG\\SA3_MonitorDeTurno> git add .', 'PS LOG\\SA3_MonitorDeTurno> git commit -m "Leituras do turno em vetor, com lista e alertas"', 'PS LOG\\SA3_MonitorDeTurno> git log --oneline'], 0.6, 4.93, 12.1, 1.32, 14);
  cartao(s, 0.6, 6.35, 12.1, 0.5);
  txt(s, [{ text: 'Terminou antes? ', options: { bold: true, color: C.accent1 } }, { text: 'Atividade 6: o artilheiro do time, em LOG\\Aula11.' }], { x: 0.9, y: 6.35, w: 11.5, h: 0.5, fontSize: 17, valign: 'middle' });
  s.addNotes('8 min de testes e commit e 5 de conferência. Deixe este slide na tela durante a AT05. Tempos: 0 a 6 Parte A; 6 a 26 B; 26 a 40 C; 40 a 57 D; 57 a 65 E; 65 a 70 conferência. Resultados reais da solução. O teste 3 mostra três erros: quantidade sem recusa, recusa com if e alerta com >. O texto completo de V1 a V6 está no caderno. AT06, 15 min: Bia, com 7 gols; a posição fica sem o + 1, porque é usada dentro dos colchetes; com >=, seria o Davi.');

  // ===== E7 — Fechamento (47 a 50)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Mostre o seu programa a um colega', { placeholder: 'title' });
  [['O colega registra', 'Três leituras, com pelo menos um alerta.', 'FaKeyboard', C.accent1], ['Você escolhe a opção 3', 'E mostra a posição e o valor da leitura 2.', 'FaListOl', C.accent2], ['Troquem', 'Agora no computador do colega.', 'FaExchangeAlt', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.2);
    circuloIcone(s, b[2], 0.9, y + 0.17, 0.86, b[3]);
    txt(s, b[0], { x: 2.1, y, w: 4.4, h: 1.2, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 6.6, y, w: 5.9, h: 1.2, fontSize: 20, valign: 'middle' });
  });
  destaqueFinal(s, 'Explicar o que o programa faz também é trabalho de quem programa.', 5.8, 0.95, 21);
  s.addNotes('E7, 4 min. Relações Socioprofissionais (PC p. 28). Resposta: a leitura 2 está na posição 1; o valor é a temperatura digitada. Quem não terminou mostra a parte que já funciona. Não há folha nova do portfólio hoje: a Etapa 2 é preenchida na Aula 12.');

  s = novo('CONTEUDO', FE);
  s.addText('O quadro: o que falta para a Etapa 2?', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.4, 3.75, [['A tabela das máquinas'], [], ['Guardar as leituras', 'Mostrar uma por uma', 'Contar os alertas']]);
  cartao(s, 8.3, 1.5, 4.4, 3.75);
  txt(s, 'O que a gente aprendeu', { x: 8.6, y: 1.65, w: 3.9, h: 0.5, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['O vetor guarda vários valores com um nome só.', 'A primeira posição é a 0; a última é o tamanho menos 1.', 'Dentro dos colchetes é posição.', 'Posição que não existe: o programa para.']), { x: 8.6, y: 2.25, w: 3.9, h: 2.9, fontSize: 17, paraSpaceAfter: 6 });
  destaqueFinal(s, 'O que ficou em Fazendo é a primeira tarefa da Aula 12.', 5.6, 1.0, 22);
  s.addNotes('E7, 4 min. Cada grupo move os cartões: só vai para Feito o que todos terminaram e testaram. Recolha os quadros ou prenda na parede.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei achar um valor pela posição e sei que a primeira é a 0.', '', '', ''], ['2. Sei percorrer um vetor com for, do começo ao fim.', '', '', ''], ['3. Sei o que fazer quando aparece IndexOutOfRangeException.', '', '', ''], ['4. Sei achar o maior valor e dizer em que posição ele está.', '', '', ''], ['5. Meu Monitor guarda, lista e conta os alertas, com o commit.', '', '', '']],
    0.6, 1.5, 12.1, [7.6, 1.5, 1.5, 1.5], { tam: 19, rowH: 0.68 });
  [['Verde: sei fazer sozinho', C.accent3], ['Amarelo: sei com ajuda', 'B78900'], ['Vermelho: ainda não sei', C.accent4]].forEach((b, i) => chip(s, b[0], 0.6 + i * 4.1, 6.05, 3.85, b[1]));
  s.addNotes('E7, 4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha, junto com as folhas do portfólio. A Aula 12 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: várias prensas, várias horas', { placeholder: 'title' });
  s.addText('A matriz: uma tabela com linhas e colunas.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaTable', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Para pensar: com três prensas e quatro leituras de cada uma, quantos vetores você criaria? E com dez prensas?', { x: 0.8, y: 5.55, w: 9, h: 0.9, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 3 min. Aula 12 (plano de ensino, linha LOG-A012): matrizes, máquinas × horas, com a entrega da Etapa 2. Três vetores resolvem; dez já repetem o problema das camisas de hoje. Peça que guardem a pasta LOG inteira.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
