// Gera a apresentação da Aula 10 de LOG (LOG-A010): Aula_010/Apresentacao.pptx
// Uso: node slides_log_a010.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código e saídas lidos dos programas testados (codigo_a010.py,
// .NET 10, 23/12/2026); fluxogramas reais do draw.io (capturas_a010.py); telas do Terminal e do Visual Studio (telas_a010.py).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_010');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a010_slides');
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
pres.title = 'LOG — Aula 10: o laço for e a Etapa 1 do Monitor de Turno';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A010';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 10 — O laço for e a Etapa 1 do Monitor de Turno · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
  const re = /(\/\/.*$)|(\$?"[^"]*"?)|\b(int|double|string|const|bool|true|false)\b|\b(Console|Convert)\b|\b(WriteLine|Write|ReadLine|ToInt32|ToDouble)\b|\b(\d+(?:\.\d+)?)\b|\b(if|else|while|for)\b|\b([a-z][A-Za-z0-9]*)\b/g;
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

// ---------- Aula 10: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a010', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a010_telas', n);
const LAR = 'FDEBD9';

function codigoNumerado(s, linhas, primeira, x, y, w, h, tam = 12, valign = 'top') {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: VS.fundo }, line: { type: 'none' }, objectName: 'Código C# com números de linha' });
  const runs = [];
  linhas.forEach((l, k) => {
    runs.push({ text: String(primeira + k).padStart(2, ' ') + '  ', options: { color: '858585' } });
    const r = trechosCs(l);
    if (k < linhas.length - 1) r[r.length - 1].options.breakLine = true;
    runs.push(...r);
  });
  s.addText(runs, { x: x + 0.2, y: y + 0.12, w: w - 0.4, h: h - 0.24, fontFace: 'Courier New', fontSize: tam, valign, margin: 0, isTextBox: true, paraSpaceAfter: 3 });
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

function tresPecas(s, y, h, itens) {
  itens.forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, y, 3.85, h);
    selo(s, i + 1, x + 0.25, y + 0.25, 0.7, [C.accent1, C.accent2, C.accent3][i]);
    txt(s, b[0], { x: x + 1.1, y: y + 0.25, w: 2.6, h: 0.7, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: x + 0.25, y: y + 1.1, w: 3.4, h: h - 1.2, fontSize: 16 });
  });
}

function destaqueFinal(s, texto, y = 5.6, h = 1.1, tam = 20) {
  const azul = s._slideLayout._name === 'ATIVIDADE';   // no fundo azul-claro, a faixa precisa ser branca
  cartao(s, 0.6, y, 12.1, h, azul ? {} : { fill: C.background2, sombra: false });
  txt(s, texto, { x: 0.9, y, w: 11.5, h, fontSize: tam, bold: typeof texto === 'string', color: typeof texto === 'string' ? C.text2 : C.text1, valign: 'middle' });
}

const JOGO = 'Jogo: o placar vivo';
function rodada(n, mudou, linhas, gols, notas) {
  const s = novo('ATIVIDADE', JOGO);
  s.addText(n === 1 ? 'Rodada 1: treino, sem pontos' : `Rodada ${n} de 5: vale 2 pontos`, { placeholder: 'title' });
  chip(s, mudou, 0.6, 1.38, 7.6, n === 1 ? C.accent3 : C.accent2);
  codigo(s, linhas, 0.6, 2.0, 7.6, 4.75, 15.5, 'middle');
  cartao(s, 8.5, 1.38, 4.2, 2.6);
  txt(s, 'Os gols, na ordem', { x: 8.75, y: 1.48, w: 3.7, h: 0.4, fontSize: 16, bold: true, color: C.text2 });
  gols.forEach((g, i) => {
    const x = 8.75 + i * 0.95;
    s.addShape(pres.shapes.RECTANGLE, { x, y: 2.35, w: 0.82, h: 1.4, fill: { color: 'EEF3F9' }, line: { color: 'C9D1DC', width: 1 }, objectName: `Jogo ${i + 1}` });
    txt(s, `Jogo ${i + 1}`, { x, y: 2.4, w: 0.82, h: 0.32, fontSize: 12, align: 'center', color: C.accent5 });
    txt(s, String(g), { x, y: 2.75, w: 0.82, h: 0.9, fontSize: 34, bold: true, align: 'center', valign: 'middle', color: C.text2 });
  });
  cartao(s, 8.5, 4.15, 4.2, 2.6, { line: C.accent2 });
  txt(s, 'Mostrem os cartões', { x: 8.75, y: 4.25, w: 3.7, h: 0.4, fontSize: 16, bold: true, color: C.accent2 });
  ['jogosComGol', 'total'].forEach((c, i) => {
    const y = 4.8 + i * 0.95;
    s.addShape(pres.shapes.RECTANGLE, { x: 8.75, y, w: 3.7, h: 0.8, fill: { color: 'FFF3B0' }, line: { type: 'none' }, objectName: 'Cartão ' + c });
    txt(s, c, { x: 8.95, y, w: 2.4, h: 0.8, fontFace: 'Courier New', fontSize: 17, bold: true, valign: 'middle' });
    txt(s, '?', { x: 11.5, y, w: 0.8, h: 0.8, fontSize: 28, bold: true, align: 'center', valign: 'middle', color: C.accent2 });
  });
  s.addNotes(notas);
}
const PROG = (o = {}) => ['int jogosComGol = 0;', o.total || 'int total = 0;', '', o.laco || 'for (int jogo = 1; jogo <= 4; jogo++)', '{', '    // ler os gols do jogo', '',
  ...(o.contador || ['    if (gols > 0)', '    {', '        jogosComGol = jogosComGol + 1;', '    }']), '', o.soma || '    total = total + gols;', '}'];

function tresPecas(s, y, h, itens) {
  itens.forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, y, 3.85, h);
    selo(s, i + 1, x + 0.25, y + 0.25, 0.7, [C.accent1, C.accent2, C.accent3][i]);
    txt(s, b[0], { x: x + 1.1, y: y + 0.25, w: 2.6, h: 0.7, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: x + 0.25, y: y + 1.1, w: 3.4, h: h - 1.2, fontSize: 16 });
  });
}

function parte(s, x, rotulo, titulo, itens, cor, w = 5.95) {
  cartao(s, x, 1.45, w, 5.3);
  chip(s, rotulo, x + 0.3, 1.7, 2.2, cor);
  txt(s, titulo, { x: x + 2.65, y: 1.7, w: w - 2.8, h: 0.42, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(itens), { x: x + 0.3, y: 2.4, w: w - 0.55, h: 4.25, fontSize: 20, paraSpaceAfter: 12 });
}

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Abertura (1 a 6)
  const AB = 'Abertura';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 10', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O laço for e a Etapa 1 do Monitor de Turno', { placeholder: 'title' });
  s.addText('O programa agora conta, soma e guarda o recorde', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Repetir com for', 'Contar e somar', 'Entregar a Etapa 1'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 4: 5 min. Formato autorizado pelo docente responsável em 22/12/2026: o for nasce do while, com as mesmas três peças; contador e acumulador num jogo com cartões; treino com esporte e videogame; a Etapa 1 é individual e entra no portfólio. As respostas das atividades e o código pronto da AT05 ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomar', '15 min', 'As três peças e o quadro', C.accent1, 'FaRedo'],
    ['O for', '40 min', 'Papel, fluxograma e código', C.accent3, 'FaSyncAlt'],
    ['Jogo', '20 min', 'O placar vivo', C.accent3, 'FaTrophy'],
    ['Campeonato', '30 min', 'Contar, somar e média', C.accent3, 'FaFutbol'],
    ['Recorde', '25 min', 'O maior valor', C.accent3, 'FaGamepad'],
    ['Etapa 1', '80 min', 'O Monitor registra e resume', C.accent2, 'FaIndustry'],
    ['Fechar', '15 min', 'Portfólio e semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 1.75;
    cartao(s, x, 1.6, 1.62, 3.6, { line: i === 5 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.46, 1.82, 0.7, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.65, w: 1.52, h: 0.45, fontSize: 16, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.1, w: 1.52, h: 0.4, fontSize: 15, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.1, y: 3.6, w: 1.42, h: 1.45, fontSize: 15, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois do campeonato (não conta na carga horária)', 2.7, 5.6, 7.9, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('E1 15 + E2 40 + E3 20 + E4 30 + E5 25 + E6 80 + E7 15 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['A contagem da largada', 'Papel, draw.io e código', '20 min', 'FaFlagCheckered', C.accent3],
    ['O placar vivo', 'Equipes, cartões', '20 min', 'FaTrophy', C.accent1],
    ['O campeonato', 'Visual Studio, junto', '30 min', 'FaFutbol', C.accent3],
    ['O recorde do videogame', 'Papel e código, junto', '25 min', 'FaGamepad', C.accent3],
    ['A Etapa 1 do Monitor', 'Individual', '70 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'Um comando novo só: for. Você já conhece as três peças dele.', 5.5, 0.95);
  s.addNotes('Quem terminar a AT05 antes faz a AT06 (a disputa de pênaltis). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. A avaliação de hoje é formativa, no portfólio.');

  s = novo('CONTEUDO', AB);
  s.addText('Da última aula: as três peças do laço', { placeholder: 'title' });
  tresPecas(s, 1.5, 2.0, [['O valor de antes', 'Escolhido para deixar entrar.'], ['A pergunta', 'Feita antes de cada volta.'], ['A mudança', 'Dentro das chaves. Sem ela, o laço nunca para.']]);
  codigo(s, ['int vidas = 3;', '', 'while (vidas > 0)', '{', '    ...', '    vidas = Convert.ToInt32(Console.ReadLine());', '}'], 0.6, 3.8, 8.3, 2.9, 17, 'middle');
  [['1', 4.02, C.accent1], ['2', 4.68, C.accent2], ['3', 5.65, C.accent3]].forEach((b) => selo(s, b[0], 8.2, b[1], 0.5, b[2]));
  cartao(s, 9.2, 3.8, 3.5, 2.9, { fill: LAR, sombra: false });
  txt(s, 'Hoje as três peças vão morar na mesma linha.', { x: 9.45, y: 3.8, w: 3.0, h: 2.9, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('E1. Retome a frase do semáforo da Aula 9 com mais vermelhos usando este programa. Escreva as três peças no quadro e deixe lá o dia todo. Se a turma perguntou como o narrador mostraria o placar no fim da partida: é o que o acumulador faz, na segunda atividade.');

  s = novo('CONTEUDO', AB);
  s.addText('O quadro: o que falta para a Etapa 1?', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.9, 3.75, [['Registrar as leituras', '?', '?'], [], ['Mostrar o menu', 'Repetir até Sair', 'Primeiro commit']]);
  passos(s, ['O menu já funciona? Passe os cartões para Feito', 'Escreva de 3 a 5 cartões para hoje', 'Cada um com verbo e “Pronto quando...”'], 8.8, 1.5, 3.9, 1.12, 1.31, 15.5);
  destaqueFinal(s, [{ text: 'Hoje: ', options: { bold: true, color: C.accent2 } }, { text: 'registrar as leituras da prensa P-07, recusar valor impossível e mostrar média, máxima e mínima.' }], 5.6, 1.1, 18.5);
  s.addNotes('E1, 6 min. Exemplos de cartões, se o grupo travar: Registrar as leituras; Recusar valor fora da faixa; Mostrar a média; Mostrar a máxima e a mínima; Gravar o commit. A lista com "Pronto quando" está no Guia do Docente, seção 3, E1.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta da aula', { placeholder: 'title' });
  passos(s, ['Crie a pasta LOG\\Aula10', 'Copie para ela os arquivos do .zip da aula', 'Abra o seu SA3_MonitorDeTurno: o menu funciona?'], 0.6, 1.6, 6.6, 1.05, 1.3, 19);
  cartao(s, 7.6, 1.6, 5.1, 3.65);
  circuloIcone(s, 'FaFolderOpen', 7.9, 1.85, 0.8, C.accent1);
  txt(s, 'LOG', { x: 8.9, y: 1.85, w: 3.5, h: 0.8, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: '├── Aula10', options: { bold: true, color: C.accent1, breakLine: true } }, { text: '│     os treinos de hoje', options: { breakLine: true } }, { text: '│', options: { breakLine: true } },
    { text: '└── SA3_MonitorDeTurno', options: { bold: true, color: C.accent2, breakLine: true } }, { text: '      o projeto continua aqui' }], { x: 7.95, y: 2.85, w: 4.6, h: 2.2, fontFace: 'Courier New', fontSize: 15, paraSpaceAfter: 3 });
  destaqueFinal(s, 'O menu não está pronto? Avise agora. O docente tem um ponto de partida para você.');
  s.addNotes('E1, 4 min. Projetos do .zip: 5 exemplos e os pontos de partida da AT01, da AT03 e da AT04. Fluxogramas: Exemplo_Aquecimento, Exemplo_GolsDoCraque e AT01_ContagemDaLargada. Sem menu: copie o Program.cs de Material_do_Docente/PontoDePartida_Menu para o projeto do aluno e grave um commit.');

  // ===== E2 — O for (7 a 17)
  const FOR = 'O laço for';
  pres.addSection({ title: FOR });
  s = novo('CONTEUDO', FOR);
  s.addText('Sei antes quantas vezes?', { placeholder: 'title' });
  [['Não', 'while', 'Jogar enquanto houver vidas', 'Ninguém sabe quantas fases vêm.', 'FaHeart', C.accent1], ['Sim', 'for', 'Dar 5 voltas de aquecimento', 'São 5, e eu sei antes de começar.', 'FaRunning', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.55, 5.95, 3.85, { line: b[5] });
    circuloIcone(s, b[4], x + 0.35, 1.85, 1.2, b[5]);
    txt(s, [{ text: b[0] + ': ', options: { color: C.text2 } }, { text: b[1], options: { fontFace: 'Courier New', color: b[5] } }], { x: x + 1.85, y: 1.85, w: 3.9, h: 1.2, fontSize: 34, bold: true, valign: 'middle' });
    txt(s, b[2], { x: x + 0.35, y: 3.3, w: 5.3, h: 0.9, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[3], { x: x + 0.35, y: 4.25, w: 5.3, h: 0.85, fontSize: 19 });
  });
  destaqueFinal(s, 'Antes de começar, eu já sei quantas vezes vai repetir?', 5.75, 1.0, 24);
  s.addNotes('E2, 4 min com o próximo slide. O número não precisa estar escrito no programa: se o usuário digita quantas leituras vai fazer, o programa também sabe antes de começar.');

  s = novo('ATIVIDADE', FOR);
  s.addText('for ou while? Responda em voz alta', { placeholder: 'title' });
  [['5 voltas de aquecimento', 'FaRunning'], ['A senha, até acertar', 'FaKey'], ['As notas de 3 juízes', 'FaStar'], ['A partida, enquanto houver vidas', 'FaHeart'], ['Os gols dos 4 jogos do campeonato', 'FaFutbol'], ['O menu, até escolher Sair', 'FaListOl']].forEach((b, i) => {
    const x = 0.6 + (i % 2) * 6.15, y = 1.5 + Math.floor(i / 2) * 1.5;
    cartao(s, x, y, 5.95, 1.3);
    circuloIcone(s, b[1], x + 0.25, y + 0.22, 0.86, C.accent1);
    txt(s, b[0], { x: x + 1.35, y, w: 4.4, h: 1.3, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  });
  txt(s, 'Sei antes quantas vezes? Sim: for. Não: while.', { x: 0.6, y: 6.1, w: 12.1, h: 0.6, fontSize: 22, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  s.addNotes('Respostas, por linha: for (5) e while; for (3) e while; for (4) e while. Aponte um cartão por vez; a turma responde junta. Se alguém disser for para o menu, pergunte: quantas vezes o usuário vai escolher?');

  s = novo('CONTEUDO', FOR);
  s.addText('No fluxograma: a caixa que soma 1', { placeholder: 'title' });
  await imagem(s, BLD('aquecimento_slide.png'), 0.6, 1.4, 6.9, 5.45, 'Fluxograma do aquecimento: volta começa em 1, pergunta se é menor ou igual a 5, mostra a volta, soma 1 e volta para a pergunta');
  [['Pergunta: volta ≤ 5?', 'FaQuestion', C.accent1], ['Sim: mostra a volta', 'FaCheck', C.accent3], ['Soma 1', 'FaPlusCircle', C.accent2], ['Volta para a pergunta', 'FaRedo', C.accent2]].forEach((b, i) => {
    const y = 1.5 + i * 1.3;
    cartao(s, 8.0, y, 4.7, 1.05, { line: i === 2 ? C.accent2 : undefined });
    circuloIcone(s, b[1], 8.2, y + 0.2, 0.65, b[2]);
    txt(s, b[0], { x: 9.05, y, w: 3.5, h: 1.05, fontSize: 19, valign: 'middle', bold: i === 2 });
  });
  s.addNotes('E2, 3 min. Siga o caminho com o dedo no draw.io (Atividades/drawio/Exemplo_Aquecimento.drawio): 1 é menor ou igual a 5? Sim. Mostra, soma 1, volta. Pergunte: quando aparece Aquecimento completo, quanto vale volta? Resposta: 6.');

  aberturaAtividade(FOR, { n: 1, titulo: 'A contagem da largada', formato: 'AT01 · individual · 13 min, e mais 7 depois', icone: 'FaProjectDiagram',
    ensinado: ['Seguir uma contagem no papel', 'Desenhar a seta que volta', 'Trocar o while pelo for'],
    ferramenta: ['Papel e lápis', 'draw.io, com AT01_ContagemDaLargada.drawio', 'Visual Studio, na parte C'],
    esperado: ['A tabela completa', 'A seta que sai da última caixa', 'A mesma tela com while e com for'],
    conduzir: '5 min no papel; 8 min no draw.io; a parte C fica para depois da demonstração.',
    notas: 'E2, 13 min. A primeira linha da tabela já vem pronta. O resto é individual.' });

  s = novo('ATIVIDADE', FOR);
  s.addText('No papel: 5, 4, 3, 2, 1... LARGOU!', { placeholder: 'title' });
  tabela(s, [['segundo >= 1?', 'segundo agora', 'Sim ou Não?', 'O que aparece', 'segundo depois'], ['1ª pergunta', '5', 'Sim', '5', '4'], ['2ª pergunta', '', '', '', ''], ['3ª pergunta', '', '', '', ''], ['4ª pergunta', '', '', '', ''], ['5ª pergunta', '', '', '', ''], ['6ª pergunta', '', '', '', '']],
    0.6, 1.45, 12.1, [2.9, 2.3, 2.3, 2.3, 2.3], { tam: 18, rowH: 0.56, negritoCol0: true });
  ['Quantos números aparecem?', 'Quantas vezes fez a pergunta?', 'Quanto vale segundo no LARGOU!?'].forEach((t, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.75, 3.85, 1.0);
    txt(s, t, { x: x + 0.2, y: 5.75, w: 3.5, h: 1.0, fontSize: 18, bold: true, color: C.text2, valign: 'middle', align: 'center' });
  });
  s.addNotes('Respostas: segundo vale 5, 4, 3, 2, 1 e 0; cinco Sim e um Não; aparecem 5 números; foram 6 perguntas; no LARGOU! segundo vale 0. Quem responde 1 na última pergunta esqueceu que o programa tira 1 antes de perguntar de novo.');

  s = novo('ATIVIDADE', FOR);
  s.addText('No draw.io: ligue as caixas', { placeholder: 'title' });
  await imagem(s, BLD('largada_caixas_slide.png'), 0.6, 1.4, 5.9, 5.4, 'As caixas do fluxograma da largada, sem setas');
  [['Copie o arquivo para LOG\\Aula10 e abra no draw.io', C.accent1], ['Ligue as caixas e escreva Sim e Não', C.accent1], ['Desenhe a seta que volta: ela sai da última caixa do Sim', C.accent2], ['Siga o caminho com o dedo, até LARGOU!', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.12;
    cartao(s, 6.9, y, 5.8, 0.96);
    selo(s, i + 1, 7.08, y + 0.18, 0.6, b[1]);
    txt(s, b[0], { x: 7.9, y, w: 4.7, h: 0.96, fontSize: 17.5, valign: 'middle' });
  });
  txt(s, 'A seta ficou reta? Está certo: vale de onde ela sai e aonde chega.', { x: 6.9, y: 6.05, w: 5.8, h: 0.65, fontSize: 16, bold: true, color: C.accent5, valign: 'middle' });
  s.addNotes('E2, 8 min. Passo a passo da seta: Guia do draw.io, seção 14. Erro mais comum: a seta sai de Mostrar o segundo. Pergunte: e quem tira 1? Solução: Gabaritos/drawio/AT01_ContagemDaLargada_solucao.drawio.');

  s = novo('CONTEUDO', FOR);
  s.addText('Em C#: as três peças na mesma linha', { placeholder: 'title' });
  codigo(s, ['for (int volta = 1; volta <= 5; volta++)'], 1.9, 1.55, 9.5, 1.05, 26, 'middle');
  [[4.64, C.accent1], [7.57, C.accent2], [9.84, C.accent3]].forEach((b, i) => selo(s, i + 1, b[0] - 0.3, 2.75, 0.6, b[1]));
  tresPecas(s, 3.6, 1.85, [['O valor de antes', 'Acontece uma vez só, no começo.'], ['A pergunta', 'Antes de cada volta.'], ['A mudança', 'Depois de cada volta. volta++ quer dizer: some 1.']]);
  [['Entre as peças', 'Ponto e vírgula, e não vírgula.', 'FaCheck', C.accent3], ['Depois do parêntese', 'Nada. O ponto e vírgula ali estraga o laço.', 'FaTimes', C.accent4]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 5.7, 5.95, 1.05, { fill: C.background2, sombra: false });
    circuloIcone(s, b[2], x + 0.22, 5.9, 0.65, b[3]);
    txt(s, [{ text: b[0] + ': ', options: { bold: true, color: C.text2 } }, { text: b[1] }], { x: x + 1.05, y: 5.7, w: 4.75, h: 1.05, fontSize: 16.5, valign: 'middle' });
  });
  s.addNotes('E2, 3 min. Leia em voz alta: para a volta começando em 1, enquanto for até 5, somando 1 a cada vez. Aponte as peças no quadro e depois na linha. Com vírgulas: CS1002, "; esperado". Com ; depois do parêntese: CS0103 e o aviso CS0642 (testes reais; Gabarito, seção 8).');

  s = novo('CONTEUDO', FOR);
  s.addText('O aquecimento: do while para o for', { placeholder: 'title' });
  txt(s, 'As peças em três lugares', { x: 0.6, y: 1.4, w: 5.95, h: 0.45, fontSize: 18, bold: true, color: C.accent1 });
  codigo(s, CF('Exemplo_AquecimentoComWhile'), 0.6, 1.9, 5.95, 3.4, 14, 'middle');
  txt(s, 'As peças na mesma linha', { x: 6.75, y: 1.4, w: 5.95, h: 0.45, fontSize: 18, bold: true, color: C.accent2 });
  codigo(s, CF('Exemplo_AquecimentoComFor'), 6.75, 1.9, 5.95, 3.4, 14, 'middle');
  destaqueFinal(s, 'O que se repete é igual. Só as três peças mudaram de lugar.');
  s.addNotes('Demonstração, 10 min com os slides 14 a 16. Abra Material_do_Docente/Demonstracao_Aquecimento e execute. Escreva o for ao vivo: o valor de antes dentro do parêntese; ponto e vírgula; a pergunta; ponto e vírgula; volta++. Depois apague a linha volta = volta + 1. Se ela ficar, o programa soma duas vezes e mostra 1, 3 e 5.');

  s = novo('CONTEUDO', FOR);
  s.addText('A mesma tela, na mesma ordem', { placeholder: 'title' });
  consoleTela(s, TELA('Exemplo_AquecimentoComFor'), 0.6, 1.5, 4.6, 3.8, 18);
  tabela(s, [['volta <= 5?', 'volta', 'Resposta', 'O que faz'], ['1ª', '1', 'Sim', 'Mostra e soma 1'], ['2ª', '2', 'Sim', 'Mostra e soma 1'], ['3ª', '3', 'Sim', 'Mostra e soma 1'], ['4ª', '4', 'Sim', 'Mostra e soma 1'], ['5ª', '5', 'Sim', 'Mostra e soma 1'], ['6ª', '6', 'Não', 'Sai: Aquecimento completo!']],
    5.5, 1.5, 7.2, [1.7, 1.0, 1.4, 3.1], { tam: 17, rowH: 0.543, negritoCol0: true, destaque: [6] });
  destaqueFinal(s, [{ text: '6 perguntas, 5 voltas. ', options: { bold: true, color: C.accent2 } }, { text: 'Primeiro mostra, depois soma 1. Por isso a última volta é a 5.' }], 5.6, 1.1, 21);
  s.addNotes('Saída real do Exemplo_AquecimentoComFor, igual à do while. Pergunte: o que mudou para quem usa o programa? Nada. Mudou para quem lê o código.');

  s = novo('CONTEUDO', FOR);
  s.addText('Contar para a frente e para trás', { placeholder: 'title' });
  tabela(s, [['', 'Valor de antes', 'Pergunta', 'Mudança'], ['Para a frente: 1 até 5', '1', 'volta <= 5', 'volta++'], ['Para trás: 5 até 1', '5', 'volta >= 1', 'volta--']], 0.6, 1.5, 12.1, [4.3, 2.4, 2.7, 2.7], { tam: 21, rowH: 0.75, negritoCol0: true });
  [['volta++', 'soma 1', 'FaPlusCircle', C.accent3], ['volta--', 'tira 1', 'FaMinusCircle', C.accent4]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.1, 5.95, 1.35);
    circuloIcone(s, b[2], x + 0.3, 4.33, 0.9, b[3]);
    txt(s, [{ text: b[0], options: { fontFace: 'Courier New', bold: true, color: b[3] } }, { text: '   ' + b[1] }], { x: x + 1.5, y: 4.1, w: 4.3, h: 1.35, fontSize: 25, valign: 'middle' });
  });
  destaqueFinal(s, [{ text: 'Mudou o lado? ', options: { bold: true, color: C.accent2 } }, { text: 'Mude as três peças. Com uma só, o laço não começa ou não para.' }], 5.75, 1.0, 21);
  s.addNotes('Dois erros para mostrar ao vivo no aquecimento (testes reais): volta >= 5 mostra só Aquecimento completo!; volta-- nunca para: 1, 0, -1, -2. Encerre com Parar Depuração.');

  s = novo('ATIVIDADE', FOR);
  s.addText('Atividade 1, parte C: agora com for', { placeholder: 'title' });
  codigo(s, CF('AT01_ContagemDaLargada'), 0.6, 1.5, 6.6, 3.7, 17, 'middle');
  passos(s, ['Execute o AT01_ContagemDaLargada', 'Copie as três peças para o caderno', 'Reescreva com for, numa linha', 'A tela ficou igual?'], 7.5, 1.5, 5.2, 0.82, 0.96, 18);
  destaqueFinal(s, 'A contagem é para trás. Qual é a mudança: segundo++ ou segundo--?', 5.6, 1.1, 22);
  s.addNotes('E2, 7 min. Solução: for (int segundo = 5; segundo >= 1; segundo--), com o Console.WriteLine(segundo) nas chaves. Erros: segundo++ (nunca para); <= no lugar de >= (nenhum número aparece); a linha segundo = segundo - 1 esquecida dentro do laço (pula números).');

  // ===== E3 — Jogo (18 a 26)
  pres.addSection({ title: JOGO });
  s = novo('CONTEUDO', JOGO);
  s.addText('Contar ou somar?', { placeholder: 'title' });
  [['Contador', 'Em quantos jogos ele fez gol?', 'Soma sempre 1.', 'jogosComGol = jogosComGol + 1;', 'FaListOl', C.accent1], ['Acumulador', 'Quantos gols ele fez?', 'Soma o valor da vez.', 'total = total + gols;', 'FaCoins', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 3.95, { line: b[5] });
    circuloIcone(s, b[4], x + 0.3, 1.75, 1.0, b[5]);
    txt(s, b[0], { x: x + 1.55, y: 1.75, w: 4.2, h: 1.0, fontSize: 28, bold: true, color: b[5], valign: 'middle' });
    txt(s, b[1], { x: x + 0.3, y: 2.95, w: 5.4, h: 0.6, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[2], { x: x + 0.3, y: 3.55, w: 5.4, h: 0.5, fontSize: 19, valign: 'middle' });
    codigo(s, [b[3]], x + 0.3, 4.3, 5.35, 0.85, 16, 'middle');
  });
  destaqueFinal(s, [{ text: 'Leia da direita para a esquerda: ', options: { bold: true, color: C.accent2 } }, { text: 'pegue o total de agora, some os gols deste jogo e guarde de volta no total.' }], 5.7, 1.05, 18.5);
  s.addNotes('E3, 2 min. Exemplo do craque: gols 2, 0, 3 e 1. Fez gol em 3 jogos; fez 6 gols. São perguntas diferentes, com contas diferentes. Material Teórico, seção 5.');

  aberturaAtividade(JOGO, { n: 2, titulo: 'O placar vivo', formato: 'AT02 · equipes de 4 · 20 min', icone: 'FaStickyNote',
    ensinado: ['A diferença entre contar e somar', 'O valor de antes', 'O lugar de cada linha'],
    ferramenta: ['3 cartões por equipe', 'Lápis e borracha, ou post-its', 'Sem computador'],
    esperado: ['Seguir a linha do programa', 'Pelo menos 5 dos 8 pontos', 'Explicar a conta'],
    conduzir: 'a rodada 1 é treino, com todos juntos; nas rodadas 2 a 5, todos mostram os cartões ao mesmo tempo.',
    notas: 'E3, 20 min: 3 de abertura e regras, 5 rodadas de 3 min e 2 de fechamento. Respostas (jogosComGol e total): 3 e 6; 2 e 13; 4 e 1; 3 e 6; 3 e 2. O placar não vira nota. Quem não puder levantar o cartão responde com ele na mesa ou falando; dê o sinal com a voz e com a mão.' });

  s = novo('ATIVIDADE', JOGO);
  s.addText('A equipe é o computador', { placeholder: 'title' });
  [['Locutor', 'Lê os gols de cada jogo', 'FaBullhorn', C.accent5], ['Laço', 'Cuida do cartão jogo e pergunta: ainda repete?', 'FaSyncAlt', C.accent1], ['Contador', 'Cuida do cartão jogosComGol', 'FaListOl', C.accent3], ['Acumulador', 'Cuida do cartão total', 'FaCoins', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 3.07;
    cartao(s, x, 1.5, 2.88, 2.75);
    circuloIcone(s, b[2], x + 0.99, 1.7, 0.9, b[3]);
    txt(s, b[0], { x: x + 0.1, y: 2.7, w: 2.68, h: 0.5, fontSize: 21, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.2, y: 3.22, w: 2.48, h: 0.95, fontSize: 16, align: 'center' });
  });
  txt(s, lista(['Escreva nos cartões o valor de antes. Um jogo de cada vez, troque os números.', 'Faça o que a linha do programa manda, e não o que “parece certo”.', 'Ao sinal, mostrem jogosComGol e total. Cada cartão certo vale 1 ponto.', 'Troquem de papel a cada rodada. A rodada 1 é treino.']), { x: 0.9, y: 4.55, w: 11.6, h: 2.2, fontSize: 19, paraSpaceAfter: 7 });
  s.addNotes('Em equipe de 3, o Locutor também é o Laço. Mostre os três cartões. Na rodada 1, faça junto, um jogo de cada vez, com a turma toda.');

  rodada(1, 'O programa dos gols do craque', PROG(), [2, 0, 3, 1], 'Rodada 1, treino. Resposta: 3 e 6. Depois de cada jogo (jogosComGol e total): 1 e 2; 1 e 2; 2 e 5; 3 e 6. Só passe para a rodada 2 quando todas as equipes chegarem a 3 e 6.');
  rodada(2, 'Mudou o valor de antes do total', PROG({ total: 'int total = 10;   // mudou' }), [1, 0, 0, 2], 'Rodada 2. Resposta: 2 e 13. Depois de cada jogo: 1 e 11; 1 e 11; 1 e 11; 2 e 13. O valor de antes conta: quem responde 3 no total não olhou a linha do começo.');
  rodada(3, 'O contador saiu do if', PROG({ contador: ['    jogosComGol = jogosComGol + 1;   // mudou'] }), [0, 0, 1, 0], 'Rodada 3. Resposta: 4 e 1. Depois de cada jogo: 1 e 0; 2 e 0; 3 e 1; 4 e 1. Fora do if, o contador conta os jogos, e não os jogos com gol. O lugar da linha muda o resultado.');
  rodada(4, 'Mudou a pergunta do laço', PROG({ laco: 'for (int jogo = 1; jogo < 4; jogo++)   // mudou' }), [2, 2, 2, 2], 'Rodada 4. Resposta: 3 e 6. Depois de cada jogo: 1 e 2; 2 e 4; 3 e 6; o quarto jogo não acontece, porque 4 < 4 é Não. Quem responde 4 e 8 leu <=.');
  rodada(5, 'Mudou a linha do total', PROG({ soma: '    total = gols;   // mudou' }), [3, 1, 0, 2], 'Rodada 5. Resposta: 3 e 2. Depois de cada jogo: 1 e 3; 2 e 1; 2 e 0; 3 e 2. Sem o total +, cada jogo apaga o anterior: sobra o último. Guardar não é somar.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('Uma linha muda, e o placar muda', { placeholder: 'title' });
  [['O valor de antes', 'Com quanto a variável começa?', 'FaFlag', C.accent1], ['A pergunta', 'O último jogo entra ou fica fora?', 'FaQuestion', C.accent2], ['O lugar da linha', 'Está dentro do if ou fora?', 'FaRoute', C.accent3], ['A conta', 'Soma no total ou apaga o que havia?', 'FaCalculator', C.accent4]].forEach((b, i) => {
    const x = 0.6 + (i % 2) * 6.15, y = 1.5 + Math.floor(i / 2) * 1.75;
    cartao(s, x, y, 5.95, 1.55);
    circuloIcone(s, b[2], x + 0.3, y + 0.32, 0.9, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.5, y, w: 4.3, h: 1.55, fontSize: 18, valign: 'middle' });
  });
  destaqueFinal(s, [{ text: 'Desempate: ', options: { bold: true, color: C.accent2 } }, { text: 'no programa da rodada 1, que gols dão 1 jogo com gol e 5 gols no total?' }], 5.3, 1.3, 21);
  s.addNotes('E3, 2 min. Pergunte: em qual rodada cada coisa mudou? Valor de antes, 2; pergunta, 4; lugar da linha, 3; conta, 5. Desempate, só se houver empate: um jogo com 5 gols e os outros com 0, em qualquer ordem. Exemplo testado: 0, 5, 0, 0.');

  // ===== E4 — O campeonato (27 a 33)
  const CAM = 'O campeonato';
  pres.addSection({ title: CAM });
  aberturaAtividade(CAM, { n: 3, titulo: 'O campeonato', formato: 'AT03 · individual, junto com o docente · 30 min', icone: 'FaLaptopCode',
    ensinado: ['Pôr um trecho pronto dentro do for', 'Criar um contador e um acumulador', 'Calcular a média depois do laço'],
    ferramenta: ['Visual Studio', 'Projeto AT03_Campeonato', 'Material Teórico, seções 5 a 7'],
    esperado: ['Vitórias, gols e média iguais à conta de cabeça', 'Explicar o erro de propósito'],
    conduzir: 'um jogo (4), o for (8), contar e somar (8), a média (5), o erro de propósito (5).',
    notas: 'E4, 30 min. Antes de abrir o Visual Studio, todos fazem a conta de cabeça no caderno. Resposta: 2 vitórias, 10 gols, média 2,5.' });

  s = novo('ATIVIDADE', CAM);
  s.addText('Passos 1 e 2: de um jogo para quatro', { placeholder: 'title' });
  tabela(s, [['Jogo', 'Nossos gols', 'Gols deles'], ['1', '3', '1'], ['2', '0', '0'], ['3', '2', '4'], ['4', '5', '2']], 0.6, 1.5, 4.6, [1.2, 1.8, 1.6], { tam: 19, rowH: 0.6 });
  txt(s, 'De cabeça: quantas vitórias? Quantos gols nossos? Qual a média?', { x: 0.6, y: 4.65, w: 4.6, h: 0.85, fontSize: 17, bold: true, color: C.accent2 });
  codigo(s, ['for (int jogo = 1; jogo <= 4; jogo++)', '{', '    Console.WriteLine($"--- Jogo {jogo} ---");', '', '    // aqui: as linhas que leem os gols', '    // e o if da vitória', '}'], 5.5, 1.5, 7.2, 4.0, 16, 'middle');
  destaqueFinal(s, 'As leituras e o if já estão escritos. Abrace essas linhas com o for.', 5.75, 1.0, 21);
  s.addNotes('E4, 12 min: 4 do passo 1 e 8 do passo 2. Execute o ponto de partida com 3 e 1: Vitória! e termina. Escreva o for e { antes das leituras e } depois do if. Ctrl + K e Ctrl + D arrumam o recuo. Com os quatro jogos, "Vitória!" aparece 2 vezes: o empate não é vitória, porque a pergunta é nossos > deles.');

  s = novo('ATIVIDADE', CAM);
  s.addText('Passo 3: contar e somar', { placeholder: 'title' });
  [['Antes do laço', 'Crie vitorias e total, com 0.', 'O que precisa ser lembrado.', C.accent1], ['Dentro do laço', 'No if: conte a vitória. Depois do if: some nossos ao total.', 'O que acontece em todo jogo.', C.accent2], ['Depois do laço', 'Mostre vitorias e total.', 'O que aparece uma vez só.', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.22, { line: b[3] });
    txt(s, b[0], { x: 0.9, y, w: 3.1, h: 1.22, fontSize: 24, bold: true, color: b[3], valign: 'middle' });
    txt(s, [{ text: b[1], options: { bold: true, color: C.text2, fontSize: 19, breakLine: true } }, { text: b[2], options: { fontSize: 16 } }], { x: 4.1, y, w: 8.4, h: 1.22, valign: 'middle' });
  });
  destaqueFinal(s, 'Execute com os quatro jogos. O resultado é igual à sua conta de cabeça?', 5.8, 0.95, 21);
  s.addNotes('E4, 8 min. Pergunte antes de cada linha: antes, dentro ou depois? Solução: vitorias = vitorias + 1 no if; total = total + nossos depois do if. Resultado real: Vitórias: 2; Gols do nosso time: 10. Contador: vitorias. Acumulador: total. Contador fora do if dá 4 vitórias, como na rodada 3 do jogo.');

  s = novo('ATIVIDADE', CAM);
  s.addText('Passo 4: a média, depois do laço', { placeholder: 'title' });
  [['Primeiro, assim', 'double media = total / 4;', C.accent1], ['Depois, assim', 'double media = total / 4.0;', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 3.4, { line: b[2] });
    txt(s, b[0], { x: x + 0.3, y: 1.65, w: 5.3, h: 0.55, fontSize: 21, bold: true, color: b[2], valign: 'middle' });
    codigo(s, [b[1]], x + 0.3, 2.35, 5.35, 0.9, 18, 'middle');
    txt(s, 'Qual média aparece?', { x: x + 0.3, y: 3.5, w: 3.6, h: 1.1, fontSize: 20, valign: 'middle' });
    s.addShape(pres.shapes.RECTANGLE, { x: x + 4.0, y: 3.55, w: 1.65, h: 1.05, fill: { color: 'FFFFFF' }, line: { color: '5B6B7F', width: 1.5, dashType: 'dash' }, objectName: 'Espaço da resposta' });
  });
  destaqueFinal(s, [{ text: 'Por que a média fica fora do laço? ', options: { bold: true, color: C.accent2 } }, { text: 'Porque só no fim o total está completo.' }], 5.25, 1.3, 22);
  s.addNotes('E4, 5 min. Resultados reais: com / 4, 2,0; com / 4.0, 2,5. total e 4 são inteiros, e a divisão de inteiros joga fora a parte depois da vírgula (Aula 4), mesmo guardando num double. Mostrar com {media:F1}.');

  s = novo('ATIVIDADE', CAM);
  s.addText('Passo 5: agora, erre de propósito', { placeholder: 'title' });
  codigo(s, ['for (int jogo = 1; jogo <= 4; jogo++)', '{', '    total = 0;   // de propósito', '', '    // o resto do laço, igual', '    ...', '    total = total + nossos;', '}'], 0.6, 1.5, 7.4, 3.8, 17, 'middle');
  [['Qual total aparece?', 'FaTv', C.accent2], ['De onde veio esse número?', 'FaSearch', C.accent1], ['Apague a linha e teste de novo', 'FaEraser', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.3;
    cartao(s, 8.3, y, 4.4, 1.2);
    circuloIcone(s, b[1], 8.5, y + 0.22, 0.76, b[2]);
    txt(s, b[0], { x: 9.45, y, w: 3.15, h: 1.2, fontSize: 18.5, bold: true, color: C.text2, valign: 'middle' });
  });
  destaqueFinal(s, 'Quantas vezes a linha total = 0; acontece?', 5.6, 1.1, 24);
  s.addNotes('E4, 5 min com o próximo slide. Resultado real: Gols do nosso time: 5, os gols do último jogo. A linha acontece 4 vezes: a cada jogo, o total é apagado antes de somar. A média mostra 1,2 (5 dividido por 4 é 1,25): pergunte só sobre o total.');

  s = novo('CONTEUDO', CAM);
  s.addText('Onde a variável nasce?', { placeholder: 'title' });
  [['Precisa ser lembrada', 'Nasce antes do laço', 'int total = 0;', 'O total, o contador, o recorde', 'FaSave', C.accent1], ['É nova em cada volta', 'Nasce dentro do laço', 'int nossos = ...', 'Os gols deste jogo, a nota deste juiz', 'FaSyncAlt', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 3.9, { line: b[5] });
    circuloIcone(s, b[4], x + 0.3, 1.75, 0.95, b[5]);
    txt(s, b[0], { x: x + 1.5, y: 1.75, w: 4.3, h: 0.95, fontSize: 23, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: x + 0.3, y: 2.85, w: 5.4, h: 0.55, fontSize: 21, bold: true, color: b[5], valign: 'middle' });
    codigo(s, [b[2]], x + 0.3, 3.5, 5.35, 0.75, 18, 'middle');
    txt(s, b[3], { x: x + 0.3, y: 4.45, w: 5.4, h: 0.7, fontSize: 18, valign: 'middle' });
  });
  destaqueFinal(s, 'Esta regra resolve quase todos os erros da Etapa 1. Copie no caderno.', 5.7, 1.0, 21);
  s.addNotes('Material Teórico, seção 7. Se o int total = 0; for criado dentro do laço, o programa nem compila: CS0103, O nome "total" não existe no contexto atual, nas linhas depois da chave.');

  s = novo('ESCURO', CAM);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta: o recorde do videogame.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo de 15 min, não letivo. Confira se todos salvaram o AT03_Campeonato certo, sem a linha total = 0; dentro do laço.');

  // ===== E5 — O recorde (34 a 38)
  const REC = 'O recorde';
  pres.addSection({ title: REC });
  s = novo('CONTEUDO', REC);
  s.addText('A melhor marca: guarda, compara, troca', { placeholder: 'title' });
  [['1ª tentativa', '4,82 m', 'Maior que 0? Sim.', 'melhor = 4,82', C.accent3], ['2ª tentativa', '5,31 m', 'Maior que 4,82? Sim.', 'melhor = 5,31', C.accent3], ['3ª tentativa', '5,10 m', 'Maior que 5,31? Não.', 'melhor continua 5,31', C.accent4]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.5, 3.85, 2.75);
    txt(s, b[0], { x: x + 0.25, y: 1.6, w: 3.35, h: 0.42, fontSize: 16, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, b[1], { x: x + 0.25, y: 2.0, w: 3.35, h: 0.75, fontSize: 32, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[2], { x: x + 0.25, y: 2.8, w: 3.35, h: 0.5, fontSize: 18, bold: true, color: b[4], valign: 'middle' });
    txt(s, b[3], { x: x + 0.25, y: 3.35, w: 3.45, h: 0.6, fontFace: 'Courier New', fontSize: 15, bold: true, valign: 'middle' });
  });
  codigo(s, ['double melhor = 0;', '...', '    if (distancia > melhor)', '    {', '        melhor = distancia;', '    }'], 0.6, 4.5, 6.6, 2.25, 16, 'middle');
  cartao(s, 7.5, 4.5, 5.2, 2.25, { fill: LAR, sombra: false });
  txt(s, [{ text: 'Por que começa com 0?', options: { bold: true, color: C.accent2, fontSize: 21, breakLine: true } }, { text: 'É o menor valor possível: o primeiro salto sempre ganha dele.' }], { x: 7.8, y: 4.5, w: 4.7, h: 2.25, fontSize: 18.5, valign: 'middle', paraSpaceAfter: 5 });
  s.addNotes('E5, parte dos 6 min do papel. Salto em distância (Exemplo_SaltoEmDistancia, execução real: 4,82; 5,31; 5,1; Melhor marca: 5,31 m). Pergunte em cada salto: troca ou não troca? E se melhor começasse com 10? Mostraria 10 metros, uma marca que ninguém fez.');

  aberturaAtividade(REC, { n: 4, titulo: 'O recorde do videogame', formato: 'AT04 · individual, junto com o docente · 25 min', icone: 'FaGamepad',
    ensinado: ['Comparar um valor de cada vez', 'Guardar o maior', 'Escolher o valor de antes'],
    ferramenta: ['Papel, para a tabela', 'Visual Studio', 'Projeto AT04_RecordeDoVideogame'],
    esperado: ['O recorde certo nos dois testes', 'A resposta sobre a pior partida'],
    conduzir: 'papel (6), executar (4), código (8), testes (4), a pior partida (3).',
    notas: 'E5, 25 min. A pergunta final é a chave da mínima, na AT05: peça que escrevam, mas não corrija nem dê a resposta.' });

  s = novo('ATIVIDADE', REC);
  s.addText('No papel: quando o recorde muda?', { placeholder: 'title' });
  tabela(s, [['Partida', 'Pontos', 'pontos > recorde?', 'recorde depois'], ['antes', '—', '—', '0'], ['1', '1200', '', ''], ['2', '900', '', ''], ['3', '2500', '', ''], ['4', '1800', '', ''], ['5', '2100', '', '']], 0.6, 1.5, 8.3, [1.7, 1.9, 2.6, 2.1], { tam: 20, rowH: 0.6, negritoCol0: true });
  cartao(s, 9.2, 1.5, 3.5, 4.2, { fill: LAR, sombra: false });
  circuloIcone(s, 'FaCrown', 10.4, 1.8, 1.1, C.accent2);
  txt(s, 'Compare sempre com o recorde, e não com a partida anterior.', { x: 9.45, y: 3.15, w: 3.0, h: 2.3, fontSize: 20, bold: true, color: C.text2, align: 'center' });
  txt(s, 'Quantas vezes o recorde foi batido?', { x: 0.6, y: 6.0, w: 12.1, h: 0.7, fontSize: 23, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  s.addNotes('E5, 6 min com o slide do salto. Respostas: 1200, Sim, 1200; 900, Não, 1200; 2500, Sim, 2500; 1800, Não, 2500; 2100, Não, 2500. Batido 2 vezes. Pegadinha: 2100 é maior que 1800, mas não é maior que o recorde.');

  s = novo('ATIVIDADE', REC);
  s.addText('No Visual Studio: guarde o recorde', { placeholder: 'title' });
  passos(s, ['Execute com os mesmos pontos: o que falta no fim?', 'Antes do laço: crie recorde, com 0', 'Dentro do laço: transforme a coluna do meio num if', 'No if: guarde os pontos e mostre “Novo recorde!”', 'Depois do laço: mostre “Recorde da rodada:”'], 0.6, 1.5, 6.6, 0.82, 0.96, 17);
  tabela(s, [['Teste', 'Digite', 'Recorde?'], ['1', '1200, 900, 2500, 1800, 2100', ''], ['2', '3000, 100, 200, 300, 400', '']], 7.5, 1.5, 5.2, [0.9, 3.1, 1.2], { tam: 17, rowH: 0.85 });
  cartao(s, 7.5, 4.35, 5.2, 1.85);
  txt(s, [{ text: 'E “Novo recorde!”?', options: { bold: true, color: C.accent2, fontSize: 20, breakLine: true } }, { text: 'Conte quantas vezes aparece em cada teste.' }], { x: 7.8, y: 4.35, w: 4.7, h: 1.85, fontSize: 18, valign: 'middle', paraSpaceAfter: 5 });
  s.addNotes('E5, 16 min: executar 4, código 8, testes 4. Resultados reais: teste 1, 2500, "Novo recorde!" 2 vezes; teste 2, 3000, 1 vez. O teste 2 mostra que o recorde não é o último valor. Quem travar no if lê em voz alta: os pontos são maiores que o recorde? Código no Gabarito, seção 4.');

  s = novo('ATIVIDADE', REC);
  s.addText('Para pensar: e a pior partida?', { placeholder: 'title' });
  circuloIcone(s, 'FaLightbulb', 0.9, 1.9, 1.6, C.accent2);
  txt(s, 'E se o jogo guardasse a menor pontuação da rodada?', { x: 3.0, y: 1.6, w: 9.6, h: 2.2, fontSize: 30, bold: true, color: C.text2, valign: 'middle' });
  [['O que muda na pergunta do if?', C.accent1], ['Com que valor a variável começa?', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.1, 5.95, 1.3, { line: b[1] });
    txt(s, b[0], { x: x + 0.3, y: 4.1, w: 5.4, h: 1.3, fontSize: 22, bold: true, color: b[1], valign: 'middle', align: 'center' });
  });
  destaqueFinal(s, 'Escreva a sua resposta no caderno e guarde. Você vai precisar dela daqui a pouco.', 5.75, 1.0, 21);
  s.addNotes('E5, 3 min. NÃO corrija e não dê a resposta. Só para o docente: pontos < pior, começando com um valor alto, maior que qualquer pontuação. Se começar com 0, nenhuma partida é menor, e o programa mostra 0. No Monitor, a mínima começa com 150, o topo do sensor.');

  // ===== E6 — Desafio (39 a 47)
  const DES = 'Desafio da SA3';
  pres.addSection({ title: DES });
  s = novo('CONTEUDO', DES);
  s.addText('Hoje, o Monitor registra e resume', { placeholder: 'title' });
  const T3 = TELA('SA3_MonitorDeTurno_aula10', 2).slice(5);
  const p2 = T3.lastIndexOf('1 - Registrar leituras');
  consoleTela(s, T3.slice(0, p2 - 1), 0.6, 1.4, 6.9, 5.4, 12.5);
  [['Pergunta quantas leituras são', 'FaListOl', C.accent1], ['Recusa o que está fora de 0 a 150 °C', 'FaBan', C.accent4], ['Mostra média, máxima e mínima', 'FaChartBar', C.accent3]].forEach((b, i) => {
    const y = 1.4 + i * 1.12;
    cartao(s, 7.8, y, 4.9, 0.98);
    circuloIcone(s, b[1], 8.0, y + 0.17, 0.64, b[2]);
    txt(s, b[0], { x: 8.85, y, w: 3.75, h: 0.98, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  });
  cartao(s, 7.8, 4.9, 4.9, 1.9, { fill: LAR, sombra: false });
  txt(s, 'E se a média for boa, mas a máxima passar do limite? A prensa está bem?', { x: 8.1, y: 4.9, w: 4.4, h: 1.9, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('E6, 3 min. Tela real da solução, com 200, -5, 71,5 e 64,5. A média esconde o pico: por isso o resumo mostra a máxima e a mínima (Raciocínio Lógico e Análise de Dados, PC p. 28). A faixa de 0 a 150 °C é fictícia, a mesma da Aula 7. Não mostre o código pronto.');

  s = novo('CONTEUDO', DES);
  s.addText('A leitura que insiste: as notas do skate', { placeholder: 'title' });
  codigo(s, CF('Exemplo_NotasDoSkate'), 0.6, 1.4, 7.9, 5.4, 14.5, 'middle');
  [['O for conta os juízes', 'Sei antes: são 3.', 'FaListOl', C.accent1], ['O while insiste na nota', 'Não sei quantas vezes a pessoa vai errar.', 'FaRedo', C.accent2], ['A soma vem depois', 'Só entra a nota que foi aceita.', 'FaCoins', C.accent3]].forEach((b, i) => {
    const y = 1.4 + i * 1.85;
    cartao(s, 8.8, y, 3.9, 1.7);
    circuloIcone(s, b[2], 9.0, y + 0.47, 0.76, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 18, breakLine: true } }, { text: b[1] }], { x: 9.95, y, w: 2.65, h: 1.7, fontSize: 16, valign: 'middle', paraSpaceAfter: 3 });
  });
  s.addNotes('E6, 7 min com os slides 41 e 42. Execute o Exemplo_NotasDoSkate com 8,5; 12; 9; 6,5. Dois laços, um dentro do outro. Digite com vírgula.');

  s = novo('CONTEUDO', DES);
  s.addText('O juiz 2 deu nota 12. E agora?', { placeholder: 'title' });
  consoleTela(s, TELA('Exemplo_NotasDoSkate'), 0.6, 1.5, 6.6, 2.9, 18);
  cartao(s, 0.6, 4.65, 6.6, 2.1, { fill: LAR, sombra: false });
  txt(s, 'O programa pergunta de novo ao mesmo juiz. O 12 não entra na média.', { x: 0.9, y: 4.65, w: 6.0, h: 2.1, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  [['Por que nota começa com -1?', 'Não é nota: serve para entrar no while.', C.accent1], ['Por que || e não &&?', 'Basta estar errada de um lado: menor que 0 ou maior que 10.', C.accent2], ['Por que nota nasce no for?', 'Cada juiz começa sem nota.', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.79;
    cartao(s, 7.5, y, 5.2, 1.65);
    selo(s, i + 1, 7.7, y + 0.5, 0.65, b[2]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, fontSize: 19, breakLine: true } }, { text: b[1] }], { x: 8.6, y, w: 3.95, h: 1.65, fontSize: 16.5, valign: 'middle', paraSpaceAfter: 3 });
  });
  s.addNotes('Saída real. Faça as três perguntas antes de mostrar as respostas do slide. Com &&, nenhum número é menor que 0 e maior que 10 ao mesmo tempo: o programa não perguntaria nada. Se nota nascesse fora do for, o juiz 2 herdaria a nota do juiz 1 e não seria perguntado.');

  s = novo('CONTEUDO', DES);
  s.addText('Do skate para a prensa P-07', { placeholder: 'title' });
  tabela(s, [['No skate', 'No Monitor de Turno'], ['juiz, de 1 a 3', 'leitura, de 1 até quantidade'], ['nota', 'temperatura'], ['de 0 a 10', 'de 0 a 150'], ['soma das notas', 'soma das temperaturas']], 0.6, 1.5, 12.1, [5.5, 6.6], { tam: 23, rowH: 0.76 });
  destaqueFinal(s, [{ text: 'O problema é parecido. ', options: { bold: true, color: C.accent2 } }, { text: 'Deixe o Exemplo_NotasDoSkate aberto e troque uma coisa por vez.' }], 5.65, 1.1, 20);
  s.addNotes('A diferença: no skate são sempre 3 juízes; no Monitor, o operador digita quantas leituras. O programa sabe antes de começar o laço, então continua sendo for. Não escreva o código do Monitor.');

  aberturaAtividade(DES, { n: 5, titulo: 'A Etapa 1 do Monitor de Turno', formato: 'AT05 · individual · 70 min', icone: 'FaIndustry',
    ensinado: ['Recusar um valor impossível', 'Resumir as leituras do turno', 'Entregar uma etapa do projeto'],
    ferramenta: ['Visual Studio', 'Terminal, com o Git', 'Guia do Git, seção 20'],
    esperado: ['Os cinco testes certos', 'O commit da Etapa 1', 'O registro de decisões'],
    conduzir: 'A começo (8), B recusa (20), C média (15), D máxima e mínima (14), E testes e commit (8), conferência (5).',
    notas: 'E6, 70 min. Quando alguém chamar, pergunte primeiro: onde você já procurou? (LOG-CS04). A AT07 é para quem não terminou a Parte B em 28 min, ou desde o começo, para quem combinou essa adequação. Conferência P1 a P6: Critérios, seção 2.' });

  s = novo('ATIVIDADE', DES);
  s.addText('Partes A e B: ler, com recusa', { placeholder: 'title' });
  parte(s, 0.6, 'Parte A · 8 min', 'O ponto de partida', ['Execute com 1, 2 e 0: o menu volta?', 'No Terminal, git status: working tree clean', 'No menu, troque o texto para “1 - Registrar leituras”'], C.accent1, 5.0);
  parte(s, 5.85, 'Parte B · 20 min', 'As temperaturas', ['Antes do while do menu: crie quantidade, com 0', 'Na opção 1: pergunte “Quantas leituras?”', 'Repita a leitura: qual laço usar?', 'Recuse o que estiver fora de 0 a 150, como no skate', 'Depois do laço: “Leituras registradas.”', 'Teste com 2 leituras: 200, -5, 71,5 e 64,5'], C.accent2, 6.85);
  s.addNotes('Na Parte A, veja o git status de cada um; mudança sem commit é gravada agora. Na Parte B, o laço é o for. O 200 e o -5 seguidos mostram a recusa feita com if, que só pergunta de novo uma vez. Ele não pergunta nenhuma temperatura? Ou usou &&, ou começou com um valor possível. Só pergunta a primeira? temperatura nasceu fora do for.');

  s = novo('ATIVIDADE', DES);
  s.addText('Partes C e D: resumir o turno', { placeholder: 'title' });
  parte(s, 0.6, 'Parte C · 15 min', 'A soma e a média', ['soma nasce antes ou dentro do while do menu?', 'No começo da opção 1, soma volta para 0', 'Some só a temperatura aceita', 'Na opção 2, sem leituras: “Nenhuma leitura registrada.”', 'Com leituras: título, quantidade e média'], C.accent1);
  parte(s, 6.75, 'Parte D · 14 min', 'A máxima e a mínima', ['A máxima é o recorde da Atividade 4', 'A mínima é com você: volte à sua resposta da pior partida', 'O sensor vai de 0 a 150: com que valor cada uma começa?', 'No começo da opção 1, as duas voltam ao início', 'Mostre as duas na opção 2'], C.accent2);
  s.addNotes('Respostas, só para o docente: soma nasce antes do while do menu; a linha da soma fica depois da chave que fecha a recusa, dentro do for; máxima começa com 0; mínima começa com 150, com temperatura < minima. Média 165,5 no teste: o 200 e o -5 entraram na soma. Mínima 0,0: começou com 0. NaN: dividiu 0 por 0, falta o aviso. As partes A a C já são uma entrega que funciona.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte E: teste tudo e grave a etapa', { placeholder: 'title' });
  tabela(s, [['Teste', 'Sem fechar o programa', 'Na opção 2'], ['1', 'Escolher 2', 'Nenhuma leitura registrada.'], ['2', '3 leituras: 60, 75, 90', 'Média 75,0 · Máx. 90,0 · Mín. 60,0'], ['3', '2 leituras: 200, -5, 71,5 e 64,5', 'Média 68,0 · Máx. 71,5 · Mín. 64,5'], ['4', '1 leitura: 50', 'Média 50,0 · Máx. 50,0 · Mín. 50,0'], ['5', '0 leituras', 'Nenhuma leitura registrada.']], 0.6, 1.45, 12.1, [1.1, 5.0, 6.0], { tam: 17.5, rowH: 0.5 });
  terminal(s, ['PS LOG\\SA3_MonitorDeTurno> git status', 'PS LOG\\SA3_MonitorDeTurno> git add .', 'PS LOG\\SA3_MonitorDeTurno> git commit -m "Etapa 1: leituras com recusa e resumo do turno"', 'PS LOG\\SA3_MonitorDeTurno> git log --oneline', 'PS LOG\\SA3_MonitorDeTurno> git status'], 0.6, 4.75, 12.1, 2.0, 15.5);
  s.addNotes('8 min. Resultados reais da solução. O teste 4 mostra quem não voltou as contas para o começo: média 275,0 e máxima 90,0 com uma leitura só. O commit só depois dos testes. Respostas esperadas do Git: modified Program.cs; 1 file changed; 2 commits no log; working tree clean (Guia do Git, seção 20).');

  s = novo('CONTEUDO', DES);
  s.addText('Confira antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['', 'O que conferir'], ['P1', 'O menu volta até o 0, e a opção 1 lê tudo com um for só, sem copiar a leitura.'], ['P2', 'O valor impossível é recusado: pergunta a mesma leitura de novo e fica fora da conta.'], ['P3', 'A média está certa, e sem leituras aparece o aviso.'], ['P4', 'A máxima e a mínima estão certas nos testes.'], ['P5', 'Sei apontar o contador, o acumulador e a comparação, e com que valor cada um começa.'], ['P6', 'O git log mostra 2 commits, e o git status mostra working tree clean.']],
    0.6, 1.4, 12.1, [1.0, 11.1], { tam: 17.5, rowH: 0.52, negritoCol0: true });
  cartao(s, 0.6, 5.28, 12.1, 0.72, { fill: LAR, sombra: false });
  txt(s, [{ text: 'Travou? ', options: { bold: true, color: C.accent2 } }, { text: '1. Leia a mensagem.  2. Procure no material ou no guia.  3. Pergunte a um colega.  4. Chame o docente.' }], { x: 0.9, y: 5.28, w: 11.5, h: 0.72, fontSize: 17.5, valign: 'middle' });
  cartao(s, 0.6, 6.1, 12.1, 0.72, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Terminou antes? ', options: { bold: true, color: C.accent1 } }, { text: 'Atividade 6: a disputa de pênaltis, em LOG\\Aula10.' }], { x: 0.9, y: 6.1, w: 11.5, h: 0.72, fontSize: 17.5, valign: 'middle' });
  s.addNotes('Deixe este slide na tela durante a AT05. Tempos: 0 a 8 Parte A; 8 a 28 Parte B; 28 a 43 Parte C; 43 a 57 Parte D; 57 a 65 Parte E; 65 a 70 conferência. AT06, 15 min: 5 cobranças; só aceita 1 e 0, com && na recusa; teste 1, 0, 7, 1, 1, 0 dá 3 de 5 e 60,0 %. Fora da pasta da SA3.');

  // ===== E7 — Fechamento (48 a 51)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('O seu portfólio: a Etapa 1', { placeholder: 'title' });
  [['A mensagem do commit', 'Copie do git log --oneline.', 'FaCodeBranch', C.accent1], ['O que já funciona', 'Escreva o que o seu programa faz hoje.', 'FaCheckCircle', C.accent3], ['O que eu aprendi', 'Uma coisa que você não sabia antes desta aula.', 'FaLightbulb', C.accent2]].forEach((b, i) => {
    const y = 1.5 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.2);
    circuloIcone(s, b[2], 0.9, y + 0.17, 0.86, b[3]);
    txt(s, b[0], { x: 2.1, y, w: 4.4, h: 1.2, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 6.6, y, w: 5.9, h: 1.2, fontSize: 20, valign: 'middle' });
  });
  destaqueFinal(s, 'Uma folha por aluno, para as quatro etapas. A devolutiva volta na próxima aula.', 5.8, 0.95, 20);
  s.addNotes('E7, 5 min. Instrumento: Avaliacao/Portfolio_SA3 (MSEP p. 128). Recolha as folhas. Depois da aula, escreva a devolutiva: um ponto forte e um ajuste. O LOG-SA3-CR01 aparece como atende quando P1 e P2 estão em sim. Resultado final só na Aula 16.');

  s = novo('CONTEUDO', FE);
  s.addText('O quadro: a Etapa 1 está em Feito?', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.4, 3.75, [[], [], ['Registrar as leituras', 'Recusar valor fora da faixa', 'Mostrar o resumo']]);
  cartao(s, 8.3, 1.5, 4.4, 3.75);
  txt(s, 'O que a gente aprendeu', { x: 8.6, y: 1.65, w: 3.9, h: 0.5, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['Sei antes quantas vezes? for.', 'Contar é somar 1. Acumular é somar o valor.', 'O que precisa ser lembrado nasce antes do laço.', 'Valor impossível: pergunte de novo.']), { x: 8.6, y: 2.25, w: 3.9, h: 2.9, fontSize: 17, paraSpaceAfter: 6 });
  destaqueFinal(s, 'O que ficou em Fazendo é a primeira tarefa da Aula 11.', 5.6, 1.0, 22);
  s.addNotes('E7, 3 min. Cada grupo move os cartões: só vai para Feito o que todos terminaram e testaram. Recolha os quadros ou prenda na parede.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei escolher entre for e while.', '', '', ''], ['2. Sei escrever um for com as três peças na mesma linha.', '', '', ''], ['3. Sei a diferença entre um contador e um acumulador.', '', '', ''], ['4. Sei achar o maior e o menor valor de uma sequência.', '', '', ''], ['5. Meu Monitor registra e resume, com o commit da Etapa 1.', '', '', '']],
    0.6, 1.5, 12.1, [7.6, 1.5, 1.5, 1.5], { tam: 19, rowH: 0.68 });
  [['Verde: sei fazer sozinho', C.accent3], ['Amarelo: sei com ajuda', 'B78900'], ['Vermelho: ainda não sei', C.accent4]].forEach((b, i) => chip(s, b[0], 0.6 + i * 4.1, 6.05, 3.85, b[1]));
  s.addNotes('E7, 4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha. A Aula 11 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: guardar todas as leituras', { placeholder: 'title' });
  s.addText('O vetor: uma variável com vários lugares, um para cada leitura.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaTable', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Para pensar: qual foi a segunda leitura do turno? O seu programa sabe responder?', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 3 min. Aula 11 (plano de ensino, linha LOG-A011): vetores. A resposta da pergunta é não: o programa guardou só a quantidade, a soma, a maior e a menor. Peça que guardem a pasta LOG inteira.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
