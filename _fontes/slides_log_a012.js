// Gera a apresentação da Aula 12 de LOG (LOG-A012): Aula_012/Apresentacao.pptx
// Uso: node slides_log_a012.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código e saídas lidos dos programas testados (codigo_a012.py,
// .NET 10, 23/12/2026); fluxogramas reais do draw.io (capturas_a012.py); tela do Visual Studio (telas_a012.py).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_012');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a012_slides');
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
pres.title = 'LOG — Aula 12: matrizes, máquinas × horas';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A012';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 12 — Matrizes: máquinas × horas · Metalúrgica Horizonte, pessoas e dados são fictícios';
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

// ---------- Aula 12: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a012', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a012_telas', n);
const LAR = 'FDEBD9';
const semVazias = (l) => l.filter((x) => x.trim() !== '');

// Trecho de uma lista de linhas: da linha que começa com "de" até a que começa com "ate" (inclusive).
function trecho(linhas, de, ate) {
  const a = linhas.findIndex((l) => l.startsWith(de));
  const b = linhas.findIndex((l, i) => i >= a && l.startsWith(ate));
  if (a < 0 || b < 0) throw new Error(`Trecho não encontrado: ${de} ... ${ate}`);
  return linhas.slice(a, b + 1);
}

// Os valores da matriz escrita no código: lidos do próprio programa, para o desenho nunca ficar diferente.
function valoresDaMatriz(linhas) {
  return linhas.filter((l) => /^\s+\{[^}]*\},?$/.test(l)).map((l) => l.replace(/[{}\s]/g, '').split(',').filter((v) => v !== ''));
}

function quadro(s, x, y, w, h, cartoes) {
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

// A matriz desenhada. (gx, gy) é o canto da primeira célula; os números das linhas ficam à esquerda (laranja) e os das colunas, em cima (azul).
// o.pintar: células com fundo laranja; o.realce: células com borda laranja; o.nomesL / o.nomesC: nomes ao lado dos números.
function matriz(s, v, gx, gy, cw, ch, o = {}) {
  const tem = (lista, i, j) => (lista || []).some(([a, b]) => (a === i || a === '*') && (b === j || b === '*'));
  const tn = o.tamPos || 20, tv = o.tamVal || 24, larg = v[0].length * cw;
  if (o.rotulos !== false) {
    txt(s, 'coluna', { x: gx, y: gy - 0.86, w: larg, h: 0.36, fontSize: 15, bold: true, color: C.accent1, align: 'center', valign: 'middle' });
    txt(s, 'linha', { x: gx - 1.0, y: gy - 0.5, w: 0.9, h: 0.46, fontSize: 15, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  }
  v[0].forEach((_, j) => txt(s, String(j), { x: gx + j * cw, y: gy - 0.5, w: cw, h: 0.46, fontSize: tn, bold: true, color: C.accent1, align: 'center', valign: 'middle' }));
  (o.nomesC || []).forEach((n, j) => txt(s, n, { x: gx + j * cw, y: gy - 0.86, w: cw, h: 0.36, fontSize: 14, color: C.accent5, align: 'center', valign: 'middle' }));
  v.forEach((l, i) => {
    const y = gy + i * ch;
    txt(s, String(i), { x: gx - 0.8, y, w: 0.5, h: ch, fontSize: tn, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
    if (o.nomesL) txt(s, o.nomesL[i], { x: gx - 1.75, y, w: 0.95, h: ch, fontSize: 17, color: C.accent5, align: 'right', valign: 'middle' });
    l.forEach((c, j) => {
      s.addShape(pres.shapes.RECTANGLE, { x: gx + j * cw, y, w: cw, h: ch, fill: { color: tem(o.pintar, i, j) || tem(o.realce, i, j) ? LAR : 'FFFFFF' }, line: { color: C.accent1, width: 1.5 }, objectName: `Lugar ${i}, ${j}` });
      txt(s, String(c), { x: gx + j * cw, y, w: cw, h: ch, fontSize: tv, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    });
  });
  (o.realce || []).forEach(([i, j]) => s.addShape(pres.shapes.RECTANGLE, { x: gx + j * cw, y: gy + i * ch, w: cw, h: ch, fill: { color: 'FFFFFF', transparency: 100 }, line: { color: C.accent2, width: 4 }, objectName: `Realce ${i}, ${j}` }));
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

// Três cartões lado a lado, com ícone: título e uma frase.
function tresAoLado(s, y, h, itens, tam = 16.5) {
  itens.forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, y, 3.85, h, { line: b[3] });
    circuloIcone(s, b[2], x + 0.2, y + (h - 0.8) / 2, 0.8, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: tam + 3.5, breakLine: true } }, { text: b[1] }], { x: x + 1.15, y, w: 2.6, h, fontSize: tam, valign: 'middle' });
  });
}

async function montar() {
  await carregarIcones();
  let s;
  const CESTAS = valoresDaMatriz(CF('Exemplo_CestasComMatriz'));
  const MAPA = [[5, 0, 8, 2], [1, 9, 6, 4], [7, 3, 12, 0]];   // o mapa da AT01 (caderno)
  const TREINO = valoresDaMatriz(ler(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', 'AT06_BatalhaNaval_solucao', 'Program.cs')));
  if (CESTAS.length !== 3 || CESTAS[1][2] !== '8' || TREINO.length !== 4 || TREINO[1][3] !== '1') throw new Error('Matriz lida errada');

  // ===== E1 — Abertura (1 a 7)
  const AB = 'Abertura';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 12', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Matrizes: máquinas × horas', { placeholder: 'title' });
  s.addText('Uma tabela inteira dentro do programa', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Achar pela linha e pela coluna', 'Mostrar a tabela', 'Somar dos dois lados'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 4: 4 min. Aula no mesmo molde das anteriores, por orientação do docente responsável em 23/12/2026: a tabela no papel; batalha naval; treino com esporte e videogame; a linha trocada com a coluna, de propósito; as três prensas. As contas ficam direto no programa: os métodos são da Aula 14. As respostas das atividades e o código pronto da AT05 ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomar', '15 min', 'A pergunta e o quadro', C.accent1, 'FaRedo'],
    ['A matriz', '30 min', 'Linhas e colunas', C.accent3, 'FaTable'],
    ['Jogo', '20 min', 'Batalha naval', C.accent3, 'FaBullseye'],
    ['Futsal', '40 min', 'A tabela com os totais', C.accent3, 'FaFutbol'],
    ['Fases', '25 min', 'O total da coluna', C.accent3, 'FaGamepad'],
    ['Prensas', '80 min', 'A entrega da Etapa 2', C.accent2, 'FaIndustry'],
    ['Fechar', '15 min', 'Explicar e semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 1.75;
    cartao(s, x, 1.6, 1.62, 3.6, { line: i === 5 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.46, 1.82, 0.7, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.65, w: 1.52, h: 0.45, fontSize: 16, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.1, w: 1.52, h: 0.4, fontSize: 15, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.1, y: 3.6, w: 1.42, h: 1.45, fontSize: 15, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois do futsal (não conta na carga horária)', 2.7, 5.6, 7.9, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('E1 15 + E2 30 + E3 20 + E4 40 + E5 25 + E6 80 + E7 15 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['O mapa do jogo', 'Papel, individual', '12 min', 'FaMapMarkedAlt', C.accent3],
    ['Batalha naval', 'Dupla contra dupla', '20 min', 'FaBullseye', C.accent1],
    ['A tabela do campeonato', 'Visual Studio, junto', '40 min', 'FaFutbol', C.accent3],
    ['O placar das fases', 'Papel e código, junto', '25 min', 'FaGamepad', C.accent3],
    ['A tabela das prensas', 'Individual', '70 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'Um assunto novo só: a matriz. O for e o vetor você já conhece.', 5.5, 0.95);
  s.addNotes('Quem terminar a AT05 antes faz a AT06 (a batalha naval no computador). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. A avaliação de hoje é formativa, no portfólio: a Etapa 2.');

  s = novo('CONTEUDO', AB);
  s.addText('O que o semáforo da Aula 11 mostrou', { placeholder: 'title' });
  tabela(s, [['A frase', 'Para lembrar'], ['1. Achar um valor pela posição', 'camisas[0] é o primeiro lugar'], ['2. Percorrer o vetor com for', 'De i = 0 até i < camisas.Length'], ['3. IndexOutOfRangeException', 'A posição não existe: olhe os colchetes'], ['4. O maior valor e a posição dele', 'Guarde os dois no mesmo if'], ['5. O Monitor guarda, lista e conta', 'As opções 1, 2 e 3 funcionam']],
    0.6, 1.5, 12.1, [5.6, 6.5], { tam: 20, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'Vamos rever a frase que teve mais vermelhos.', 5.85, 0.95, 22);
  s.addNotes('E1, 4 min com os slides 1 a 3. Reveja só a frase com mais vermelhos, com um exemplo curto no quadro. Se for a 2, escreva com a turma um for de três lugares. Não reveja as cinco.');

  s = novo('CONTEUDO', AB);
  s.addText('E se forem três prensas?', { placeholder: 'title' });
  const P7 = ['68,0', '72,5', '91,0', '64,5'];
  ['Hora 1', 'Hora 2', 'Hora 3', 'Hora 4'].forEach((t, j) => txt(s, t, { x: 1.75 + j * 1.45, y: 1.4, w: 1.45, h: 0.42, fontSize: 15, bold: true, color: C.accent1, align: 'center', valign: 'middle' }));
  [['P-03', ['?', '?', '?', '?']], ['P-07', P7], ['P-09', ['?', '?', '?', '?']]].forEach(([n, v], i) => {
    const y = 1.9 + i * 1.12;
    txt(s, n, { x: 0.6, y, w: 1.05, h: 1.0, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
    v.forEach((c, j) => {
      s.addShape(pres.shapes.RECTANGLE, { x: 1.75 + j * 1.45, y, w: 1.35, h: 1.0, fill: { color: i === 1 ? LAR : 'FFFFFF' }, line: { color: i === 1 ? C.accent2 : C.accent1, width: 1.75 }, objectName: `${n}, hora ${j + 1}` });
      txt(s, c, { x: 1.75 + j * 1.45, y, w: 1.35, h: 1.0, fontSize: 23, bold: true, color: i === 1 ? C.text2 : C.accent5, align: 'center', valign: 'middle' });
    });
  });
  tresCartoes(s, 8.0, 4.7, 1.4, 1.3, 1.18, [['Três vetores?', '', 'FaListOl', C.accent1], ['Um vetor com 12 lugares?', '', 'FaColumns', C.accent5], ['Uma tabela?', '', 'FaTable', C.accent3]], 18);
  destaqueFinal(s, 'As três ideias funcionam. E se forem dez prensas?', 5.65, 1.05, 24);
  s.addNotes('E1, 4 min. É a pergunta que ficou no fim da Aula 11. A linha do meio são as leituras da P-07, já conhecidas. Deixe a turma defender cada ideia. Três vetores: com dez prensas, dez vetores e dez laços. Um vetor de 12: em que posição está a hora 3 da P-09? Dá para calcular, mas ninguém lê. A tabela diz a linha e a coluna.');

  s = novo('CONTEUDO', AB);
  s.addText('O quadro: hoje fecha a Etapa 2', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.9, 3.75, [['A tabela das máquinas', '?', '?'], [], ['Guardar as leituras', 'Mostrar uma por uma', 'Contar os alertas']]);
  passos(s, ['O que ficou em Fazendo na última aula?', 'Escreva de 3 a 5 cartões', 'Cada um com verbo e “Pronto quando...”'], 8.8, 1.5, 3.9, 1.12, 1.31, 15.5);
  destaqueFinal(s, [{ text: 'Entrega de hoje: ', options: { bold: true, color: C.accent2 } }, { text: 'a tabela das três prensas gravada no Git e a folha do portfólio preenchida.' }], 5.6, 1.1, 18.5);
  s.addNotes('E1, 4 min. Exemplos de cartões, se o grupo travar: Terminar o resumo a partir do vetor; Mostrar a tabela das prensas; Calcular a média de cada prensa; Contar os alertas de cada hora; Entregar a Etapa 2. A lista com "Pronto quando" está no Guia do Docente, seção 3, E1.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta da aula', { placeholder: 'title' });
  passos(s, ['Crie a pasta LOG\\Aula12', 'Copie para ela os arquivos do .zip da aula', 'Abra o seu SA3_MonitorDeTurno: tudo funciona?'], 0.6, 1.6, 6.6, 1.05, 1.3, 19);
  cartao(s, 7.6, 1.6, 5.1, 3.65);
  circuloIcone(s, 'FaFolderOpen', 7.9, 1.85, 0.8, C.accent1);
  txt(s, 'LOG', { x: 8.9, y: 1.85, w: 3.5, h: 0.8, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: '├── Aula12', options: { bold: true, color: C.accent1, breakLine: true } }, { text: '│     os treinos de hoje', options: { breakLine: true } }, { text: '│', options: { breakLine: true } },
    { text: '└── SA3_MonitorDeTurno', options: { bold: true, color: C.accent2, breakLine: true } }, { text: '      o projeto continua aqui' }], { x: 7.95, y: 2.85, w: 4.6, h: 2.2, fontFace: 'Courier New', fontSize: 15, paraSpaceAfter: 3 });
  destaqueFinal(s, 'As leituras no vetor não estão prontas? Avise agora. O docente tem um ponto de partida.');
  s.addNotes('E1, 3 min. Projetos do .zip: 5 exemplos e os pontos de partida da AT03 e da AT04. Fluxograma: Exemplo_PercorrerMatriz. Quem não terminou a Parte D da Aula 11: copie o Program.cs de Material_do_Docente/PontoDePartida_Aula11 para o projeto do aluno e grave um commit.');

  // ===== E2 — A matriz (8 a 17)
  const MTZ = 'A matriz';
  pres.addSection({ title: MTZ });
  const VET = CF('Exemplo_CestasComVetores');
  s = novo('CONTEUDO', MTZ);
  s.addText('E se fossem 10 jogadoras?', { placeholder: 'title' });
  const v1 = VET.slice(0, VET.indexOf('}') + 1);
  codigo(s, v1.concat(['', '// e mais dois laços iguais: bia e lia']), 0.6, 1.5, 7.6, 3.85, 17, 'middle');
  [['3', 'jogadoras', '3 laços', C.accent1], ['10', 'jogadoras', '10 laços', C.accent4]].forEach((b, i) => {
    const y = 1.5 + i * 1.98;
    cartao(s, 8.5, y, 4.2, 1.87, { line: b[3] });
    txt(s, b[0], { x: 8.7, y, w: 1.35, h: 1.87, fontSize: 48, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, [{ text: b[1], options: { fontSize: 18, breakLine: true } }, { text: b[2], options: { fontSize: 24, bold: true, color: C.text2 } }], { x: 10.2, y, w: 2.4, h: 1.87, valign: 'middle' });
  });
  destaqueFinal(s, 'De um laço para o outro, só muda o nome do vetor. E nome não é número.', 5.65, 1.05, 23);
  s.addNotes('E2, 3 min. Programa real: Exemplo_CestasComVetores, com 3 vetores e 3 laços. Pergunte: o que muda de um laço para o outro? É o mesmo problema das camisas na Aula 11: o computador não consegue passar da ana para a bia sozinho, porque o nome não é um número.');

  s = novo('CONTEUDO', MTZ);
  s.addText('A matriz: uma tabela com linhas e colunas', { placeholder: 'title' });
  txt(s, 'cestas', { x: 0.6, y: 1.4, w: 1.8, h: 0.5, fontFace: 'Courier New', fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  matriz(s, CESTAS, 2.75, 2.25, 1.35, 0.95, { nomesL: ['Ana', 'Bia', 'Lia'], realce: [[1, 2]], tamPos: 24, tamVal: 30 });
  tresCartoes(s, 8.6, 4.1, 1.4, 1.28, 1.14, [['Linha', 'De lado. Cada jogadora.', 'FaExchangeAlt', C.accent2], ['Coluna', 'De cima para baixo. Cada jogo.', 'FaArrowDown', C.accent1], ['Valor', 'O que está guardado no lugar.', 'FaBasketballBall', C.accent3]], 16);
  codigo(s, ['cestas[1, 2]      // 8: linha 1, coluna 2'], 0.6, 5.55, 12.1, 0.95, 24, 'middle');
  s.addNotes('E2, 5 min com o próximo slide. Desenhe a tabela no quadro e deixe lá o dia todo. Passe a mão de lado e diga linha; passe de cima para baixo e diga coluna; peça que a turma faça o gesto junto. As duas contagens começam em 0. São 3 linhas, de 0 a 2, e 4 colunas, de 0 a 3.');

  s = novo('CONTEUDO', MTZ);
  s.addText('Primeiro a linha, depois a coluna', { placeholder: 'title' });
  [['cestas[1, 2]', [1, 2], 'Linha 1, coluna 2', C.accent2], ['cestas[2, 1]', [2, 1], 'Linha 2, coluna 1', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.4, 5.95, 4.1, { line: b[3] });
    codigo(s, [b[0]], x + 0.3, 1.6, 3.0, 0.75, 21, 'middle');
    txt(s, b[2], { x: x + 3.45, y: 1.6, w: 2.4, h: 0.75, fontSize: 18, bold: true, color: b[3], valign: 'middle' });
    matriz(s, CESTAS, x + 1.35, 3.15, 1.05, 0.72, { realce: [b[1]], tamPos: 19, tamVal: 23, rotulos: false });
  });
  destaqueFinal(s, 'Os mesmos números, em outra ordem, dão outro lugar.', 5.75, 1.0, 24);
  s.addNotes('Leia em voz alta: cestas, na linha 1, coluna 2: é o 8. cestas, na linha 2, coluna 1: é o 10. Quem vem da planilha ou da batalha naval de tabuleiro costuma falar a coluna primeiro. A frase do dia: primeiro a linha, depois a coluna.');

  aberturaAtividade(MTZ, { n: 1, titulo: 'O mapa do jogo', formato: 'AT01 · individual, no papel · 12 min', icone: 'FaPencilAlt',
    ensinado: ['Achar um valor pela linha e pela coluna', 'Mudar o que há em um lugar', 'Acompanhar um laço dentro do outro'],
    ferramenta: ['Papel e lápis', 'O desenho do mapa, no caderno', 'Sem computador'],
    esperado: ['A linha vem primeiro', 'As duas contagens começam em 0', 'O total de cada linha'],
    conduzir: 'Parte A, onde e quanto (6 min); Parte B, mudar o mapa (3); Parte C, somar cada linha (3). Corrija no desenho.',
    notas: 'E2, 12 min. Respostas: Parte A, 8; 7; 4; 10; 6. O 12 está em mapa[2, 2]. O último quadrado é mapa[2, 3]; mapa[3, 0] não existe. Parte B: linha 0: 5, 10, 8, 2; linha 1: 2, 9, 6, 4; linha 2: 7, 3, 13, 0. Parte C: 15, 20 e 22; a soma acontece 12 vezes, e a mensagem, 3.' });

  s = novo('ATIVIDADE', MTZ);
  s.addText('Parte A: onde e quanto?', { placeholder: 'title' });
  matriz(s, MAPA, 1.6, 2.35, 0.98, 0.85, { tamPos: 21, tamVal: 25 });
  tabela(s, [['O programa', 'O que aparece'], ['Console.WriteLine(mapa[0, 2]);', ''], ['Console.WriteLine(mapa[2, 0]);', ''], ['Console.WriteLine(mapa[1, 3]);', ''], ['Console.WriteLine(mapa[1, 1] + 1);', ''], ['Console.WriteLine(mapa[1, 1 + 1]);', '']], 6.0, 1.5, 6.7, [4.95, 1.75], { tam: 16, rowH: 0.57, monoCol: 0 });
  [['Onde está o 12?', 'FaSearch', C.accent1], ['Qual é o último quadrado?', 'FaFlagCheckered', C.accent2], ['mapa[3, 0] existe?', 'FaQuestion', C.accent4]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.4, 3.85, 1.2);
    circuloIcone(s, b[1], x + 0.22, 5.65, 0.7, b[2]);
    txt(s, b[0], { x: x + 1.1, y: 5.4, w: 2.65, h: 1.2, fontSize: 18, bold: true, color: b[2], valign: 'middle' });
  });
  s.addNotes('6 min. Respostas: 8, 7, 4, 10, 6. O 12 está em mapa[2, 2]. O último é mapa[2, 3], que vale 0. mapa[3, 0] não existe: as linhas vão de 0 a 2. Quem responde 7 e 8 nas duas primeiras leu a coluna antes da linha: volte ao gesto.');

  s = novo('ATIVIDADE', MTZ);
  s.addText('Parte B: três mudanças, na ordem', { placeholder: 'title' });
  codigo(s, ['mapa[0, 1] = 10;', 'mapa[2, 2] = mapa[2, 2] + 1;', 'mapa[1, 0] = mapa[0, 3];'], 0.6, 1.5, 6.4, 1.95, 20, 'middle');
  cartao(s, 0.6, 3.7, 6.4, 1.75, { fill: LAR, sombra: false });
  txt(s, 'Leia da direita para a esquerda: primeiro pega o valor, depois guarda no lugar.', { x: 0.9, y: 3.7, w: 5.8, h: 1.75, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  matriz(s, [['', '', '', ''], ['', '', '', ''], ['', '', '', '']], 8.5, 2.35, 1.02, 1.03, { tamPos: 22 });
  destaqueFinal(s, 'Na última linha, o quadrado mapa[0, 3] ficou vazio?', 5.75, 1.0, 23);
  s.addNotes('3 min. Respostas: linha 0: 5, 10, 8, 2; linha 1: 2, 9, 6, 4; linha 2: 7, 3, 13, 0. O quadrado mapa[0, 3] continua com 2: o programa copia o valor, não tira. A imagem está em Gabaritos/img/at01_mapa_depois.png.');

  s = novo('ATIVIDADE', MTZ);
  s.addText('Parte C: somar cada linha', { placeholder: 'title' });
  codigo(s, ['for (int linha = 0; linha < 3; linha++)', '{', '    int total = 0;', '', '    for (int coluna = 0; coluna < 4; coluna++)', '    {', '        total = total + mapa[linha, coluna];', '    }', '', '    Console.WriteLine($"Linha {linha}: {total} moedas");', '}'], 0.6, 1.45, 7.4, 3.75, 14, 'middle');
  tabela(s, [['Linha', 'Os quatro valores', 'Total'], ['0', '5 + 0 + 8 + 2', ''], ['1', '', ''], ['2', '', '']], 8.3, 1.45, 4.4, [0.85, 2.45, 1.1], { tam: 18, rowH: 0.68, negritoCol0: true });
  cartao(s, 8.3, 4.35, 4.4, 0.85, { fill: LAR, sombra: false });
  txt(s, 'Use os valores do começo.', { x: 8.55, y: 4.35, w: 4.0, h: 0.85, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  [['Quantas vezes o programa soma?', 'FaPlusCircle', C.accent1], ['Quantas vezes a mensagem aparece?', 'FaTv', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 5.5, 5.95, 1.15);
    circuloIcone(s, b[1], x + 0.25, 5.72, 0.7, b[2]);
    txt(s, b[0], { x: x + 1.2, y: 5.5, w: 4.6, h: 1.15, fontSize: 19, bold: true, color: b[2], valign: 'middle' });
  });
  s.addNotes('3 min. Respostas: 15, 20 e 22. A soma acontece 12 vezes (3 linhas de 4). A mensagem aparece 3 vezes. Siga com o dedo no desenho: a linha fica parada, e a coluna anda até o fim. Só então a linha muda.');

  s = novo('CONTEUDO', MTZ);
  s.addText('De três vetores para uma matriz', { placeholder: 'title' });
  codigo(s, VET.slice(0, 3), 0.6, 1.5, 5.3, 2.55, 16, 'middle');
  s.addShape(pres.shapes.RIGHT_ARROW, { x: 6.1, y: 2.4, w: 0.9, h: 0.75, fill: { color: C.accent2 }, line: { type: 'none' }, objectName: 'Seta: vira uma matriz' });
  codigo(s, trecho(CF('Exemplo_CestasComMatriz'), 'int[,]', '};'), 7.2, 1.5, 5.5, 2.55, 18, 'middle');
  tresAoLado(s, 4.3, 1.35, [['int[,]', 'A vírgula avisa: são dois números.', 'FaHashtag', C.accent1], ['Uma linha', 'Fica entre as próprias chaves.', 'FaExchangeAlt', C.accent2], ['A vírgula', 'Separa uma linha da outra.', 'FaListOl', C.accent3]]);
  destaqueFinal(s, 'O que era o nome do vetor virou o número da linha. Agora um laço alcança todas.', 5.9, 0.9, 21);
  s.addNotes('Demonstração, 10 min com os slides 15 a 17. Abra Material_do_Docente/Demonstracao_Cestas e execute: três linhas. Apague os três vetores e escreva a matriz. Apague os três laços e comece pelo laço de dentro, com a linha fixa: cestas[0, coluna]. Execute: aparece só a Ana. Depois coloque o laço da linha em volta.');

  s = novo('CONTEUDO', MTZ);
  s.addText('Um laço dentro do outro', { placeholder: 'title' });
  await imagem(s, BLD('percorrer_slide.png'), 0.6, 1.4, 7.7, 5.4, 'Fluxograma de dois laços: para cada linha menor que 3, a coluna vai de 0 a 3, mostra o valor e soma 1; depois muda de linha na tela e a linha soma 1');
  tresCartoes(s, 8.6, 4.1, 1.4, 1.38, 1.24, [['O de fora', 'Escolhe a linha.', 'FaExchangeAlt', C.accent2], ['O de dentro', 'Passa por todas as colunas.', 'FaSyncAlt', C.accent1], ['A linha só muda', 'quando o de dentro termina.', 'FaLevelDownAlt', C.accent3]], 17);
  cartao(s, 8.6, 5.55, 4.1, 1.25, { fill: LAR, sombra: false });
  txt(s, '3 linhas de 4 colunas: 12 voltas no laço de dentro.', { x: 8.85, y: 5.55, w: 3.65, h: 1.25, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Fluxograma real do draw.io (Atividades/drawio/Exemplo_PercorrerMatriz.drawio). Siga com o dedo: linha 0; coluna 0, 1, 2, 3; muda de linha na tela; linha 1; a coluna volta para 0. É como o relógio: o ponteiro dos minutos dá a volta completa, e só então a hora muda.');

  s = novo('CONTEUDO', MTZ);
  s.addText('Em forma de tabela', { placeholder: 'title' });
  const CM = CF('Exemplo_CestasComMatriz');
  codigo(s, CM.slice(CM.findIndex((l) => l.startsWith('for ('))), 0.6, 1.45, 7.6, 3.2, 15, 'middle');
  consoleTela(s, TELA('Exemplo_CestasComMatriz'), 8.5, 1.45, 4.2, 1.75, 23);
  cartao(s, 8.5, 3.4, 4.2, 1.25, { fill: LAR, sombra: false });
  txt(s, 'A mesma tela de antes, com um par de laços só.', { x: 8.75, y: 3.4, w: 3.75, h: 1.25, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  tresAoLado(s, 4.85, 1.25, [['Write', 'Mostra e fica na mesma linha.', 'FaPen', C.accent1], [',4', 'Reserva 4 espaços.', 'FaColumns', C.accent2], ['WriteLine();', 'Só muda de linha.', 'FaLevelDownAlt', C.accent3]]);
  destaqueFinal(s, 'E com mais uma jogadora? Uma linha na matriz e o 3 vira 4. Nenhum laço novo.', 6.25, 0.6, 18.5);
  s.addNotes('Fim da demonstração. A tela é a execução real, igual à dos três vetores. Mostre o lugar do Console.WriteLine();: dentro do laço de fora e depois do laço de dentro. Por último, acrescente a linha { 11, 2, 5, 3 } e troque o 3 por 4 (teste real: quatro linhas).');

  // ===== E3 — Jogo (18 a 23)
  const JOGO = 'Jogo: batalha naval';
  pres.addSection({ title: JOGO });
  aberturaAtividade(JOGO, { n: 2, titulo: 'Batalha naval', formato: 'AT02 · dupla contra dupla · 20 min', icone: 'FaStickyNote',
    ensinado: ['Falar o lugar do jeito do programa', 'Usar a linha primeiro, depois a coluna', 'Saber quais lugares existem'],
    ferramenta: ['Uma folha do jogo por dupla', 'Lápis e borracha', 'Sem computador'],
    esperado: ['Os tiros escritos como mapa[2, 3]', 'Nenhum tiro fora do mapa', 'A resposta anotada no lugar certo'],
    conduzir: 'regras e mapa (3 min); treino com o mapa do slide (3); jogo, 8 tiros por dupla (12); fechamento (2).',
    notas: 'E3, 20 min. Gameficação (MSEP p. 123). O placar não vira nota. Treino: 1; 0; não existe; 1. Passe pelos grupos e olhe só o registro dos tiros: a ordem está certa? Quem não puder falar mostra o tiro escrito; quem não puder escrever dita para o colega da dupla. Com falta de gente, um trio joga como dupla.' });

  s = novo('ATIVIDADE', JOGO);
  s.addText('As regras', { placeholder: 'title' });
  passos(s, ['Escreva o tiro como código: mapa[2, 3]. Só depois fale: “mapa, dois, três”', 'A outra dupla responde com o valor: 1 é navio, 0 é água', 'Anote a resposta no quadro MEUS TIROS', 'Tiro em lugar que não existe: perde a vez', 'São 8 tiros para cada dupla, alternados. Vence quem acertar mais navios'], 0.6, 1.45, 12.1, 0.8, 0.92, 19.5);
  destaqueFinal(s, 'Num programa, o tiro fora do mapa seria a IndexOutOfRangeException.', 6.1, 0.72, 20);
  s.addNotes('3 min com o slide 20. O tiro é escrito antes de ser falado: é assim que a ordem linha e coluna fica registrada. Se a dupla falar "coluna 3, linha 2", quem responde diz: escreva como código.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('Prepare o seu mapa', { placeholder: 'title' });
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'folha_batalha_naval.png'), 0.6, 1.45, 6.9, 5.2, 'A folha do jogo: o quadro MEU MAPA, o quadro MEUS TIROS e o registro de 8 tiros');
  passos(s, ['Duas duplas, frente a frente', 'Não mostrem a folha', 'Em MEU MAPA, escrevam 1 em 6 quadrados', 'Cada navio ocupa um quadrado só'], 7.8, 1.45, 4.9, 0.88, 1.03, 17.5);
  cartao(s, 7.8, 5.65, 4.9, 1.0, { fill: LAR, sombra: false });
  txt(s, 'Linhas de 0 a 3. Colunas de 0 a 4.', { x: 8.05, y: 5.65, w: 4.5, h: 1.0, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Folha: Atividades/Folha_BatalhaNaval_AT02.pdf, A4 deitado, uma por dupla. O mapa é uma matriz de 4 linhas e 5 colunas. Os quadrados sem navio valem 0. Confira se todas as duplas têm 6 navios.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('Treino: o que o mapa responde?', { placeholder: 'title' });
  txt(s, 'mapa', { x: 0.6, y: 1.42, w: 1.2, h: 0.45, fontFace: 'Courier New', fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  matriz(s, TREINO, 1.75, 2.35, 1.0, 0.9, { tamPos: 22, tamVal: 26 });
  tabela(s, [['Tiro', 'Resposta'], ['mapa[1, 3]', ''], ['mapa[3, 1]', ''], ['mapa[4, 2]', ''], ['mapa[3, 4]', '']], 7.4, 1.55, 5.3, [2.8, 2.5], { tam: 21, rowH: 0.87, monoCol: 0 });
  destaqueFinal(s, 'Os dois primeiros tiros usam os mesmos números. A resposta é a mesma?', 6.15, 0.68, 20);
  s.addNotes('3 min, com a turma toda. Respostas: mapa[1, 3] é 1, navio; mapa[3, 1] é 0, água; mapa[4, 2] não existe, porque as linhas vão de 0 a 3: perde a vez; mapa[3, 4] é 1, navio, o último lugar. A imagem com os tiros marcados está em Gabaritos/img/at02_mapa_de_treino.png.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('Jogo: 8 tiros para cada dupla', { placeholder: 'title' });
  tresAoLado(s, 1.5, 1.75, [['Escreva', 'O tiro vai para o registro, como código.', 'FaPencilAlt', C.accent1], ['Fale', 'Primeiro a linha, depois a coluna.', 'FaBullhorn', C.accent2], ['Anote', '1 ou 0, no lugar certo de MEUS TIROS.', 'FaCheck', C.accent3]], 18);
  codigo(s, ['mapa[linha, coluna]'], 0.6, 3.6, 12.1, 1.3, 40, 'middle');
  cartao(s, 0.6, 5.2, 12.1, 1.35);
  circuloIcone(s, 'FaStopwatch', 0.9, 5.45, 0.86, C.accent2);
  txt(s, [{ text: '12 minutos. ', options: { bold: true, color: C.accent2 } }, { text: 'Terminou antes? Conte os navios de cada linha e de cada coluna. As duas somas dão 6?' }], { x: 2.1, y: 5.2, w: 10.3, h: 1.35, fontSize: 21, valign: 'middle' });
  s.addNotes('12 min. Deixe este slide na tela. Avise quando faltarem 3 minutos. Anote quantas duplas precisaram ser lembradas da ordem: se forem mais da metade, repita o desenho da tabela antes da AT03.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('Depois do jogo', { placeholder: 'title' });
  matriz(s, TREINO, 1.75, 2.35, 1.0, 0.9, { tamPos: 22, tamVal: 26, pintar: [[0, '*']] });
  tresCartoes(s, 7.4, 5.3, 1.5, 1.5, 1.32, [['No seu mapa', 'Quantos navios há na linha 0?', 'FaExchangeAlt', C.accent2], ['Agora a coluna', 'Quantos navios há na coluna 0?', 'FaArrowDown', C.accent1], ['No programa', 'Para contar a linha 0, o que muda a cada volta?', 'FaQuestion', C.accent3]], 18);
  destaqueFinal(s, 'Somar uma linha é andar pelas colunas.', 6.15, 0.68, 22);
  s.addNotes('E3, 2 min. No mapa de treino, a linha 0 tem 1 navio e a coluna 0 também tem 1. Para contar a linha 0, a linha fica parada e a coluna muda, de 0 a 4. É o total por linha da próxima atividade.');

  // ===== E4 — O campeonato (24 a 32)
  const GOL = 'A tabela do campeonato';
  pres.addSection({ title: GOL });
  aberturaAtividade(GOL, { n: 3, titulo: 'A tabela do campeonato', formato: 'AT03 · individual, junto com o docente · 40 min', icone: 'FaLaptopCode',
    ensinado: ['Trocar vários vetores por uma matriz', 'Mostrar a tabela e somar cada linha', 'Ler o erro da linha trocada com a coluna'],
    ferramenta: ['Visual Studio', 'Projeto AT03_TabelaDoCampeonato', 'Guia do Visual Studio, seção 17'],
    esperado: ['A tabela alinhada', 'O total de cada turma', 'Mais uma turma, sem laço novo'],
    conduzir: 'executar (4), a matriz (10), a tabela (8), o total (8), o erro de propósito e a turma nova (10).',
    notas: 'E4, 40 min. Respostas: 3 vetores e 3 laços; com 10 turmas, 10 de cada; no passo 2 aparecem 12 linhas; totais 6, 4 e 7; na troca aparecem 3 valores, time vale 0 e rodada vale 3: gols[3, 0], e a linha 3 não existe; total da 1D: 7. Código no Gabarito, seção 3.' });

  const AT3 = CF('AT03_TabelaDoCampeonato');
  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 1: um laço para cada turma', { placeholder: 'title' });
  codigo(s, AT3.slice(0, 3).concat([''], semVazias(AT3.slice(3, AT3.findIndex((l) => l.startsWith('Console.WriteLine($"1A')) + 1)), ['// e mais dois iguais: 1B e 1C']), 0.6, 1.5, 7.5, 3.95, 16, 'middle');
  tresCartoes(s, 8.4, 4.3, 1.5, 1.34, 1.24, [['Execute', '', 'FaPlay', C.accent3], ['Quantos vetores? Quantos laços?', '', 'FaQuestion', C.accent1], ['E com 10 turmas?', '', 'FaUsers', C.accent2]], 16.5);
  destaqueFinal(s, 'O que poderia mudar sozinho, de uma turma para a outra?', 5.75, 0.95, 23);
  s.addNotes('4 min. São 3 vetores e 3 laços; com 10 turmas, 10 de cada. O número da linha pode mudar sozinho: é o que o laço de fora vai fazer.');

  const SOL3 = semTopo(ler(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', 'AT03_TabelaDoCampeonato_solucao', 'Program.cs')));
  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 2: a matriz e os dois laços', { placeholder: 'title' });
  codigo(s, semVazias(trecho(SOL3, 'string[] nomes', 'int rodadas')), 0.6, 1.35, 5.3, 2.72, 14, 'middle');
  tresCartoes(s, 6.2, 6.5, 1.35, 0.93, 0.86, [['nomes: um vetor de textos', '', 'FaFont', C.accent3], ['gols: a tabela de números', '', 'FaTable', C.accent1], ['nomes[1] e a linha 1 são da 1B', '', 'FaUsers', C.accent2]], 16.5);
  const DOIS = ['for (int time = 0; time < times; time++)', '{', '    for (int rodada = 0; rodada < rodadas; rodada++)', '    {', '        Console.WriteLine($"{nomes[time]}, rodada {rodada + 1}: {gols[time, rodada]}");', '    }', '}'];
  codigo(s, DOIS, 0.6, 4.2, 12.1, 2.1, 14.5, 'middle');
  destaqueFinal(s, 'Execute: quantas linhas aparecem? Quando o nome da turma muda?', 6.4, 0.5, 18.5);
  s.addNotes('10 min. Faça junto, uma linha por vez. Aparecem 12 linhas. O nome muda depois das 4 rodadas: o laço de dentro precisa terminar.');

  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 3: em forma de tabela', { placeholder: 'title' });
  consoleTela(s, TELA('AT03_passo3_tabela'), 0.6, 1.5, 5.6, 2.6, 23);
  passos(s, ['Antes dos laços: a linha do título', 'Antes do laço de dentro: o nome, com Write', 'No laço de dentro: o valor, com Write e ,5', 'Depois do laço de dentro: WriteLine();'], 6.5, 1.5, 6.2, 0.85, 0.98, 18);
  cartao(s, 0.6, 4.35, 5.6, 1.0, { fill: LAR, sombra: false });
  txt(s, 'Execute depois de cada mudança.', { x: 0.9, y: 4.35, w: 5.0, h: 1.0, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'O que o ,5 faz com os números?', 5.75, 0.95, 24);
  s.addNotes('8 min. Tela real. O ,5 reserva 5 espaços e encosta o número à direita: as colunas ficam alinhadas. Tudo numa linha só? Faltou o WriteLine(); depois do laço de dentro. Um valor embaixo do outro? Ficou WriteLine no lugar do Write.');

  const TOT = CF('Exemplo_CestasComTotais');
  const iTot = TOT.findIndex((l) => l.startsWith('for ('));
  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 4: o total da linha', { placeholder: 'title' });
  codigo(s, TOT.slice(iTot, TOT.indexOf('}', iTot) + 1).map((l) => l.replace(/\s+\/\/.*$/, '')), 0.6, 1.45, 7.9, 3.95, 14.5, 'middle');
  tresCartoes(s, 8.8, 3.9, 1.45, 1.36, 1.23, [['Nasce', 'em cada jogadora, com 0', 'FaPlusCircle', C.accent1], ['Soma', 'em cada jogo', 'FaCalculator', C.accent2], ['Aparece', 'depois do laço de dentro', 'FaTv', C.accent3]], 16);
  destaqueFinal(s, 'Este é o exemplo das cestas. Na sua tabela: e se o total nascesse antes dos dois laços?', 5.7, 1.0, 20.5);
  s.addNotes('8 min. O código é do Exemplo_CestasComTotais, com 22, 22 e 23 (real). A turma faz o mesmo com os gols: total dentro do laço de fora; soma no de dentro; Console.WriteLine($"{total,8}"); no lugar do WriteLine();. Totais 6, 4 e 7. Se o total nascer antes dos dois laços: 6, 10 e 17 (teste real), porque uma turma soma com a outra.');

  s = novo('ATIVIDADE', GOL);
  s.addText('Passo 5: troque a linha com a coluna', { placeholder: 'title' });
  codigo(s, ['Console.Write($"{gols[rodada, time],5}");'], 0.6, 1.45, 7.7, 0.95, 20, 'middle');
  passos(s, ['Troque a ordem e execute com o botão verde', 'Quantos valores apareceram antes de parar?', 'Na janela Locais: quanto valem time e rodada?', 'Que lugar o programa procurou? Ele existe?', 'Pare a depuração (Shift + F5) e desfaça a troca'], 0.6, 2.6, 7.7, 0.66, 0.77, 18);
  cartao(s, 8.6, 1.45, 4.1, 4.89, { line: C.accent4 });
  circuloIcone(s, 'FaBug', 10.05, 1.8, 1.2, C.accent4);
  txt(s, [{ text: 'O programa vai parar.', options: { bold: true, color: C.accent4, fontSize: 21, breakLine: true } }, { text: 'É de propósito. Leia a mensagem antes de mexer no código.' }], { x: 8.9, y: 3.3, w: 3.5, h: 2.6, fontSize: 19, align: 'center', paraSpaceAfter: 6 });
  s.addNotes('6 min com o próximo slide. Aparecem 3 valores: 2, 1 e 0. time vale 0 e rodada vale 3: o programa procurou gols[3, 0]. A linha 3 não existe: as linhas vão de 0 a 2. Desfaça com Ctrl + Z e execute: a tabela volta.');

  s = novo('CONTEUDO', GOL);
  s.addText('A exceção, agora com dois números', { placeholder: 'title' });
  await imagem(s, T('vs_20_linha_trocada_com_coluna.png'), 0.6, 1.4, 7.9, 4.85, 'O Visual Studio parado na linha da troca, com a mensagem IndexOutOfRangeException e a janela Locais, com time 0 e rodada 3');
  [['1', 'A linha onde parou', 'O que está antes da vírgula? E depois?', C.accent1], ['2', 'O nome da exceção', 'Index out of range: um lugar fora da tabela.', C.accent2], ['3', 'A janela Locais', 'Troque os nomes pelos números.', C.accent3]].forEach((b, i) => {
    const y = 1.4 + i * 1.65;
    cartao(s, 8.8, y, 3.9, 1.5);
    selo(s, b[0], 8.98, y + 0.45, 0.6, b[3]);
    txt(s, [{ text: b[1], options: { bold: true, color: b[3], fontSize: 17.5, breakLine: true } }, { text: b[2] }], { x: 9.75, y, w: 2.85, h: 1.5, fontSize: 15.5, valign: 'middle' });
  });
  txt(s, 'Tela do Exemplo_LinhaTrocada. Na sua atividade, a linha é outra; a mensagem é a mesma.', { x: 0.6, y: 6.38, w: 12.1, h: 0.45, fontSize: 14.5, color: C.accent5, valign: 'middle' });
  s.addNotes('Captura real do Visual Studio 2026 (Enterprise), de 23/12/2026. A mensagem em inglês: Index was outside the bounds of the array, o índice estava fora dos limites da matriz. Cuidado com a tabela quadrada: com 3 turmas e 3 rodadas, a troca não pararia o programa; os números sairiam no lugar errado, sem aviso (teste real). Por isso, sempre confira um valor. Guia do Visual Studio, seção 17.');

  s = novo('ATIVIDADE', GOL);
  s.addText('Entrou a turma 1D: o que muda?', { placeholder: 'title' });
  txt(s, '1D', { x: 0.6, y: 1.5, w: 1.3, h: 1.1, fontSize: 34, bold: true, color: C.accent2, valign: 'middle', align: 'center' });
  [3, 3, 0, 1].forEach((v, j) => {
    s.addShape(pres.shapes.RECTANGLE, { x: 2.0 + j * 1.5, y: 1.5, w: 1.4, h: 1.1, fill: { color: 'FFFFFF' }, line: { color: C.accent1, width: 1.75 }, objectName: `1D, rodada ${j + 1}` });
    txt(s, String(v), { x: 2.0 + j * 1.5, y: 1.5, w: 1.4, h: 1.1, fontSize: 30, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  });
  txt(s, 'gols nas quatro rodadas', { x: 8.2, y: 1.5, w: 4.5, h: 1.1, fontSize: 20, color: C.accent5, valign: 'middle' });
  [['O vetor nomes', 'O que entra?', 'FaFont', C.accent3], ['A matriz gols', 'O que entra?', 'FaTable', C.accent1], ['Uma variável', 'Qual vai de 3 para 4?', 'FaHashtag', C.accent2], ['Os laços', 'Mudam?', 'FaSyncAlt', C.accent4]].forEach((b, i) => {
    const x = 0.6 + (i % 2) * 6.15, y = 2.9 + Math.floor(i / 2) * 1.4;
    cartao(s, x, y, 5.95, 1.22);
    circuloIcone(s, b[2], x + 0.3, y + 0.2, 0.82, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.4, y, w: 4.4, h: 1.22, fontSize: 18, valign: 'middle' });
  });
  destaqueFinal(s, 'Teste: qual é o total da 1D? Salve o projeto.', 5.85, 0.9, 22);
  s.addNotes('4 min. Nos nomes, mais um: "1D". Na matriz, uma vírgula depois da última linha e a linha nova { 3, 3, 0, 1 }. A variável é times. Os laços não mudam. O total da 1D é 7 (teste real). Se esquecer a linha na matriz, o programa para na quarta turma.');

  s = novo('ESCURO', GOL);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta: em qual fase os dois fizeram mais pontos?', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo de 15 min, não letivo. Confira se todos salvaram o AT03_TabelaDoCampeonato com a turma 1D.');

  // ===== E5 — O placar (33 a 36)
  const PLA = 'O placar das fases';
  pres.addSection({ title: PLA });
  aberturaAtividade(PLA, { n: 4, titulo: 'O placar das fases', formato: 'AT04 · individual, junto com o docente · 25 min', icone: 'FaGamepad',
    ensinado: ['Somar cada coluna da tabela', 'Trocar os laços de lugar', 'Conferir o total pelos dois lados'],
    ferramenta: ['Papel, para as somas', 'Visual Studio', 'Projeto AT04_PlacarDasFases'],
    esperado: ['Um total por fase', 'O mesmo total geral pelos dois lados'],
    conduzir: 'papel (6), executar (3), código (10), testes (4), para pensar (2).',
    notas: 'E5, 25 min. Respostas: teste 1) 550, 950 e 600, total 2100; teste 2) 100, 100 e 100, total 300. O laço de fora é o da fase. Dentro dos colchetes nada muda: pontos[jogador, fase]. Código no Gabarito, seção 4.' });

  s = novo('CONTEUDO', PLA);
  s.addText('O total da coluna: os laços trocam de lugar', { placeholder: 'title' });
  [['Um total por jogadora', [[1, '*']], ['for: cada jogadora', '    for: cada jogo', '        cestas[jogadora, jogo]'], C.accent2], ['Um total por jogo', [['*', 2]], ['for: cada jogo', '    for: cada jogadora', '        cestas[jogadora, jogo]'], C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.4, 5.95, 4.55, { line: b[3] });
    txt(s, b[0], { x: x + 0.3, y: 1.5, w: 5.35, h: 0.5, fontSize: 21, bold: true, color: b[3], valign: 'middle' });
    matriz(s, CESTAS, x + 1.35, 2.5, 1.0, 0.56, { pintar: b[1], tamPos: 17, tamVal: 19, rotulos: false });
    codigo(s, b[2], x + 0.3, 4.4, 5.35, 1.35, 16.5, 'middle');
  });
  destaqueFinal(s, 'O que você quer um por um fica no laço de fora. Dentro dos colchetes, nada muda.', 6.1, 0.75, 20.5);
  s.addNotes('Parte dos 6 min do papel. Exemplo real, Exemplo_CestasComTotais: por jogadora, 22, 22 e 23; por jogo, 11, 22, 10 e 24. As duas somas dão 67. O quadro escuro é um resumo em palavras, e não C#. Pergunte: para somar a coluna 2, quem fica parado? O jogo.');

  s = novo('ATIVIDADE', PLA);
  s.addText('No papel: some as linhas e as colunas', { placeholder: 'title' });
  tabela(s, [['', 'Fase 1', 'Fase 2', 'Fase 3', 'Total do jogador'], ['Bia', '300', '450', '200', ''], ['Leo', '250', '500', '400', ''], ['Soma da fase', '', '', '', '']], 0.6, 1.5, 12.1, [2.9, 2.1, 2.1, 2.1, 2.9], { tam: 23, rowH: 0.76, negritoCol0: true, destaque: [3] });
  [['Para somar a fase 1', 'Quem fica parado: o jogador ou a fase?', 'FaHandPaper', C.accent1], ['O canto de baixo', 'Dá o mesmo resultado pelos dois lados?', 'FaCheckDouble', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.9, 5.95, 1.5);
    circuloIcone(s, b[2], x + 0.3, 5.2, 0.9, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.45, y: 4.9, w: 4.35, h: 1.5, fontSize: 18, valign: 'middle' });
  });
  s.addNotes('6 min com o slide 34. Respostas: Bia 950; Leo 1150; fases 550, 950 e 600; canto 2100. Fica parada a fase, que é a coluna. Sim: 950 + 1150 e 550 + 950 + 600 dão 2100. Conferir pelos dois lados é um teste que o aluno vai usar na AT05.');

  s = novo('ATIVIDADE', PLA);
  s.addText('No Visual Studio: a linha Soma', { placeholder: 'title' });
  codigo(s, ['int[,] pontos = new int[jogadores, fases];'], 0.6, 1.45, 6.6, 0.8, 15.5, 'middle');
  passos(s, ['Execute: com qual valor a matriz começa?', 'Crie totalGeral e mostre “Soma”', 'Você quer um total por fase: qual é o laço de fora?', 'Laço de dentro: some em totalDaFase', 'Mostre o da fase; no fim, o geral'], 0.6, 2.4, 6.6, 0.64, 0.74, 16.5);
  consoleTela(s, trecho(TELA('AT04_PlacarDasFases_solucao'), '        F1', 'Soma'), 7.5, 1.45, 5.2, 1.75, 16.5);
  tabela(s, [['Teste', 'Bia', 'Leo', 'Soma por fase', 'Geral'], ['1', '300, 450, 200', '250, 500, 400', '', ''], ['2', '100, 100, 100', '0, 0, 0', '', '']], 7.5, 3.4, 5.2, [0.7, 1.25, 1.25, 1.15, 0.85], { tam: 14.5, rowH: 0.76 });
  destaqueFinal(s, 'Nos dois pares de laços está escrito [jogador, fase]. O que mudou, então?', 6.2, 0.65, 20);
  s.addNotes('19 min: executar 3, código 10, testes 4, para pensar 2. new int[jogadores, fases] cria 6 lugares com 0: é o segundo jeito de criar uma matriz. A tela é a do teste 1, real, a mesma do caderno. Teste 2: 100, 100 e 100; geral 300. O laço de fora é o da fase. Mudou só a ordem dos laços. Apareceram só dois números na linha Soma? Os laços não foram trocados.');

  // ===== E6 — Desafio (37 a 46)
  const DES = 'Desafio da SA3';
  pres.addSection({ title: DES });
  s = novo('CONTEUDO', DES);
  s.addText('A tela que a supervisão quer ver', { placeholder: 'title' });
  consoleTela(s, ['Opção: 4'].concat(trecho(TELA('SA3_MonitorDeTurno_etapa2').map((l) => l.replace(/^Opção: (?=TABELA)/, '')), 'TABELA DO TURNO', 'Alertas')), 0.6, 1.4, 12.1, 2.95, 18.5);
  tresAoLado(s, 4.55, 1.15, [['Leia a linha', 'Uma prensa, em quatro horas.', 'FaExchangeAlt', C.accent2], ['Leia a coluna', 'Uma hora, em três prensas.', 'FaArrowDown', C.accent1], ['Alerta', '70 °C ou mais.', 'FaExclamationTriangle', C.accent4]]);
  destaqueFinal(s, 'O problema é da prensa ou da hora?', 5.9, 0.9, 26);
  s.addNotes('E6, 3 min. Tela real da solução. A linha: a P-09 tem mais alertas, 3. A coluna: nas horas 2 e 3, duas prensas passaram do limite. A P-03 não chegou a 70 °C em nenhuma hora. Com quatro horas de dados, a conclusão é verificar a P-09 primeiro, e não que ela está com defeito (Raciocínio Lógico e Análise de Dados, PC p. 28). Dados fictícios. Não mostre o código pronto.');

  const PAS = CF('Exemplo_PassosDoGrupo');
  s = novo('CONTEUDO', DES);
  s.addText('Um exemplo parecido: os passos do grupo', { placeholder: 'title' });
  consoleTela(s, TELA('Exemplo_PassosDoGrupo'), 0.6, 1.45, 12.1, 2.55, 22);
  tresAoLado(s, 4.25, 1.4, [['Cada linha', 'Uma pessoa: os dias, a média e os dias na meta.', 'FaUser', C.accent2], ['A última linha', 'Quantas pessoas na meta em cada dia.', 'FaUsers', C.accent1], ['A meta', '8000 passos ou mais.', 'FaWalking', C.accent3]], 15.5);
  destaqueFinal(s, 'Confira o total pelos dois lados: 2 + 3 + 1 e 1 + 1 + 3 + 1.', 5.9, 0.9, 22);
  s.addNotes('E6, 7 min com os slides 38 a 42. Execute o Exemplo_PassosDoGrupo: nada é digitado. A tela é real. Compare com a tela da supervisão: a forma é a mesma. Os dois lados dão 6.');

  s = novo('CONTEUDO', DES);
  s.addText('A linha de cada pessoa', { placeholder: 'title' });
  const i1 = PAS.findIndex((l) => l.startsWith('for ('));
  codigo(s, semVazias(PAS.slice(i1, PAS.indexOf('}', i1) + 1)).map((l) => l.replace(/\s+\/\/.*$/, '')), 0.6, 1.35, 7.9, 5.5, 14, 'middle');
  tresCartoes(s, 8.8, 3.9, 1.35, 1.38, 1.24, [['Antes do de dentro', 'soma e contador em 0', 'FaPlusCircle', C.accent1], ['No de dentro', 'mostra, soma e conta', 'FaSyncAlt', C.accent2], ['Depois dele', 'calcula e mostra a média', 'FaCalculator', C.accent3]], 15.5);
  cartao(s, 8.8, 5.5, 3.9, 1.35, { fill: LAR, sombra: false });
  txt(s, 'soma é double: a média não perde as casas.', { x: 9.05, y: 5.5, w: 3.45, h: 1.35, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Código real do exemplo, sem os comentários. Faça a pergunta: por que soma e diasNaMeta nascem dentro do laço de fora? Para começar de novo a cada pessoa. A média divide pela quantidade de dias, porque cada pessoa tem 4 dias. Com int soma, a divisão jogaria fora as casas decimais (teste real).');

  s = novo('CONTEUDO', DES);
  s.addText('A última linha: um número por dia', { placeholder: 'title' });
  codigo(s, semVazias(PAS.slice(PAS.findIndex((l) => l.startsWith('int total')))).map((l) => l.replace(/\s+\/\/.*$/, '')), 0.6, 1.35, 7.9, 5.5, 14.5, 'middle');
  tresCartoes(s, 8.8, 3.9, 1.35, 1.38, 1.24, [['Por fora: o dia', 'um número para cada dia', 'FaArrowDown', C.accent1], ['Por dentro: a pessoa', 'conta quem chegou à meta', 'FaUsers', C.accent2], ['O total', 'soma os números da linha', 'FaCalculator', C.accent3]], 15.5);
  cartao(s, 8.8, 5.5, 3.9, 1.35, { fill: LAR, sombra: false });
  txt(s, [{ text: 'Nos colchetes, nada muda:', options: { breakLine: true } }, { text: '[pessoa, dia]' }], { x: 9.05, y: 5.5, w: 3.45, h: 1.35, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Código real do exemplo. Os laços trocaram de lugar, como no placar das fases. Sem trocar os laços, sairiam só 3 números, um por pessoa: é o erro mais comum da Parte D.');

  s = novo('CONTEUDO', DES);
  s.addText('Dos passos para as prensas', { placeholder: 'title' });
  tabela(s, [['No exemplo dos passos', 'No Monitor de Turno'], ['nomes', 'prensas'], ['passos: int[,]', 'tabela: qual tipo guarda 72,5?'], ['pessoas e pessoa', 'maquinas e maquina'], ['dias e dia', 'Cada coluna é o quê?'], ['Na meta: 8000 ou mais', 'Alerta: 70 °C ou mais']], 0.6, 1.5, 12.1, [5.5, 6.6], { tam: 22, rowH: 0.68 });
  destaqueFinal(s, [{ text: 'O problema tem a mesma forma. ', options: { bold: true, color: C.accent2 } }, { text: 'Deixe o Exemplo_PassosDoGrupo aberto e troque uma coisa por vez.' }], 5.85, 0.95, 18.5);
  s.addNotes('Respostas, que ficam para o caderno: double[,]; horas e hora. Não escreva o código do Monitor. A diferença: os passos são inteiros, e a temperatura tem casa decimal: por isso, F1 no lugar do número simples.');

  s = novo('CONTEUDO', DES);
  s.addText('Ponto no código, vírgula no teclado', { placeholder: 'title' });
  [['No código', ['double[,] tabela =', '{', '    { 61.0, 63.5, 66.0, 64.0 },', '    ...', '};'], 'Ponto: a vírgula já separa um valor do outro.', 'FaCode', C.accent1], ['No teclado', null, 'Vírgula: é assim que o Windows em português lê.', 'FaKeyboard', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.45, 5.95, 4.2, { line: b[4] });
    circuloIcone(s, b[3], x + 0.3, 1.65, 0.8, b[4]);
    txt(s, b[0], { x: x + 1.3, y: 1.65, w: 4.4, h: 0.8, fontSize: 23, bold: true, color: b[4], valign: 'middle' });
    if (b[1]) codigo(s, b[1], x + 0.3, 2.65, 5.35, 1.85, 16, 'middle');
    else consoleTela(s, ['Temperatura 1, de 0 a 150 °C: 68', 'Temperatura 2, de 0 a 150 °C: 72,5'], x + 0.3, 2.65, 5.35, 1.85, 16);
    txt(s, b[2], { x: x + 0.3, y: 4.6, w: 5.35, h: 0.95, fontSize: 18, valign: 'middle' });
  });
  destaqueFinal(s, 'Escreveu 61,0 na tabela? O computador entende dois números: 61 e 0.', 5.9, 0.9, 21);
  s.addNotes('É o erro mais comum da Parte B. Com vírgula, a mensagem fala em inicializador de comprimento 8 e aponta as OUTRAS linhas, as que estão certas (teste real, CS0847). Pergunte: quantos valores o computador contou nesta linha?');

  aberturaAtividade(DES, { n: 5, titulo: 'A tabela das prensas', formato: 'AT05 · individual · 70 min · entrega da Etapa 2', icone: 'FaIndustry',
    ensinado: ['Usar a matriz num projeto real', 'Calcular por prensa e por hora', 'Entregar uma etapa completa'],
    ferramenta: ['Visual Studio', 'Terminal, com o Git', 'Exemplo_PassosDoGrupo, aberto ao lado'],
    esperado: ['Os quatro testes certos', 'O quarto commit da SA3', 'A folha do portfólio preenchida'],
    conduzir: 'A começo (8), B tabela (16), C média e alertas (16), D por hora (14), E testes (8), conferência (8).',
    notas: 'E6, 70 min. Quando alguém chamar, pergunte primeiro: o que a mensagem diz? Onde você já procurou? (LOG-CS04). A AT07 é para quem não terminou a Parte B em 24 min, ou desde o começo, para quem combinou essa adequação. Conferência V1 a V6: Critérios, seção 2. CR02 atende quando V1 a V4 estão em sim.' });

  s = novo('ATIVIDADE', DES);
  s.addText('Partes A e B: o começo e a tabela', { placeholder: 'title' });
  parte(s, 0.6, 'Parte A · 8 min', 'O começo', ['Execute com 68; 72,5; 91; 64,5', 'Média 74,0 e 2 alertas?', 'Faça o ajuste pedido na Aula 11', 'No Terminal, git status. Mudou? Grave o commit do ajuste'], C.accent1, 4.7, 19);
  parte(s, 5.55, 'Parte B · 16 min', 'A tabela na tela', ['Antes do menu: os nomes, a matriz e os dois tamanhos', 'Atenção ao ponto nas casas decimais', 'No menu: “4 - Ver tabela das prensas”', 'Inválida agora diz “Escolha 1, 2, 3, 4 ou 0.”', 'Na opção 4: o título, as horas e os dois laços', 'O nome da prensa e três espaços; cada valor com ,8:F1', 'Execute: 12 temperaturas alinhadas?'], C.accent2, 7.15, 19);
  s.addNotes('Na Parte A, quem não vê 74,0 e 2 alertas recebe o PontoDePartida_Aula11. Na Parte B, passe olhando os pontos da tabela. Respostas do quadro do caderno: double[,]; horas e hora. Tudo numa linha só? Faltou o WriteLine(); depois do laço de dentro.');

  s = novo('ATIVIDADE', DES);
  s.addText('Partes C e D: por prensa e por hora', { placeholder: 'title' });
  parte(s, 0.6, 'Parte C · 16 min', 'Cada prensa', ['Crie soma e alertas dentro do laço de fora', 'No laço de dentro: some e conte, 70 ou mais', 'Depois dele: a média. Dividir por qual?', 'Mostre a média (,8:F1) e os alertas (,9)', 'Confira a P-07 na calculadora'], C.accent1, 5.95, 19);
  parte(s, 6.75, 'Parte D · 14 min', 'Cada hora', ['No papel: conte os alertas da hora 1', 'Um número por hora: qual é o laço de fora?', 'O contador alertasDaHora nasce em cada hora', 'Mostre com ,8 e some no total', 'O total confere pelos dois lados?'], C.accent2, 5.95, 19);
  s.addNotes('Parte C: divide por horas, porque cada prensa tem 4 leituras; 296 dividido por 4 dá 74. Média maior que qualquer leitura? Dividiu por maquinas. Parte D: hora 1 tem 1 alerta, a P-09 com 70,0; o laço de fora é o da hora. Só três números na linha Alertas? Os laços não foram trocados. As partes A a C já são uma entrega que funciona: quem parar aqui grava o commit e faz a D no início da Aula 13.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte E: teste, grave e entregue', { placeholder: 'title' });
  tabela(s, [['', 'O que fazer', 'O que precisa aparecer'], ['1', 'Opção 4', 'A tela esperada, com o total 5'], ['2', 'Opção 1: 68; 72,5; 91; 64,5. Depois 2 e 7', 'Os números da P-07. Com 7, a mensagem'], ['3', 'Opção 4 duas vezes', 'A mesma tabela. Nada se acumula'], ['4', 'O turno B, no código. Opção 4', 'Alertas 4, 2 e 0. Por hora 1, 1, 2 e 2. Total 6']],
    0.6, 1.35, 7.9, [0.4, 3.75, 3.75], { tam: 14.5, rowH: 0.6, negritoCol0: true });
  cartao(s, 8.75, 1.35, 3.95, 3.4);
  txt(s, 'Confira antes de chamar', { x: 8.95, y: 1.42, w: 3.6, h: 0.42, fontSize: 17, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, ['O vetor e o resumo', 'A matriz, alinhada', 'Média e alertas por prensa', 'Alertas por hora e total', 'Sei explicar linha e coluna', '4 commits, tudo gravado'].flatMap((t, i, a) => [{ text: `V${i + 1}  `, options: { bold: true, color: C.accent1 } }, { text: t, options: { breakLine: i < a.length - 1 } }]), { x: 8.95, y: 1.9, w: 3.65, h: 2.85, fontSize: 16, paraSpaceAfter: 5, valign: 'middle' });
  terminal(s, ['PS LOG\\SA3_MonitorDeTurno> git status', 'PS LOG\\SA3_MonitorDeTurno> git add .', 'PS LOG\\SA3_MonitorDeTurno> git commit -m "Etapa 2: tabela das prensas com média e alertas"', 'PS LOG\\SA3_MonitorDeTurno> git log --oneline'], 0.6, 4.88, 12.1, 1.3, 14);
  cartao(s, 0.6, 6.28, 12.1, 0.57);
  txt(s, [{ text: 'Portfólio: ', options: { bold: true, color: C.accent2 } }, { text: 'preencha a Etapa 2 e entregue a folha.   ' }, { text: 'Terminou antes? ', options: { bold: true, color: C.accent1 } }, { text: 'Atividade 6: a batalha naval no computador.' }], { x: 0.9, y: 6.28, w: 11.6, h: 0.57, fontSize: 16.5, valign: 'middle' });
  s.addNotes('8 min de testes e commit e 8 de conferência e portfólio. Deixe este slide na tela durante a AT05. Tempos: 0 a 8 Parte A; 8 a 24 B; 24 a 40 C; 40 a 54 D; 54 a 62 E; 62 a 70 conferência. Turno B: médias 70,0, 65,0 e 69,5. Depois do teste 4, voltar os valores do primeiro turno antes do commit. O texto completo de V1 a V6 está no caderno. AT06, 15 min, em LOG\\Aula12: 3 acertos em 5 tiros; o tiro repetido dá água porque o 1 virou 0.');

  // ===== E7 — Fechamento (47 a 50)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Mostre a sua tabela a um colega', { placeholder: 'title' });
  [['Explique uma linha', '“Esta linha é a prensa...”', 'FaExchangeAlt', C.accent2], ['Explique uma coluna', '“Esta coluna é a hora...”', 'FaArrowDown', C.accent1], ['O colega aponta um número', 'Onde ele está no código? Depois, troquem.', 'FaHandPointUp', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.2);
    circuloIcone(s, b[2], 0.9, y + 0.17, 0.86, b[3]);
    txt(s, b[0], { x: 2.1, y, w: 4.7, h: 1.2, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 6.9, y, w: 5.6, h: 1.2, fontSize: 20, valign: 'middle' });
  });
  destaqueFinal(s, 'Uma boa tabela responde à pergunta de quem lê, sem ninguém explicar.', 5.8, 0.95, 21);
  s.addNotes('E7, 4 min. Relações Socioprofissionais (PC p. 28). Exemplo: o 91,0 está em tabela[1, 2]: linha 1, a P-07; coluna 2, a hora 3. Quem não terminou mostra a parte que já funciona.');

  s = novo('CONTEUDO', FE);
  s.addText('O quadro: a Etapa 2 está pronta?', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.4, 3.75, [['Ler o arquivo do coletor'], [], ['A tabela das prensas', 'Média e alertas', 'Commit da Etapa 2']]);
  cartao(s, 8.3, 1.5, 4.4, 3.75);
  txt(s, 'O que a gente aprendeu', { x: 8.6, y: 1.65, w: 3.9, h: 0.5, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['A matriz é uma tabela: linha, coluna e valor.', 'Primeiro a linha, depois a coluna.', 'O laço de dentro dá a volta completa.', 'Um por um? Fica no laço de fora.']), { x: 8.6, y: 2.25, w: 3.9, h: 2.9, fontSize: 17, paraSpaceAfter: 6 });
  destaqueFinal(s, 'O que ficou em Fazendo é a primeira tarefa da Aula 13.', 5.6, 1.0, 22);
  s.addNotes('E7, 4 min. Cada grupo move os cartões: só vai para Feito o que todos terminaram e testaram. Confira se todas as folhas do portfólio foram entregues. Recolha os quadros ou prenda na parede.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei achar um valor na tabela: primeiro a linha, depois a coluna.', '', '', ''], ['2. Sei mostrar uma matriz inteira, com um laço dentro do outro.', '', '', ''], ['3. Sei calcular o total de cada linha.', '', '', ''], ['4. Sei calcular o total de cada coluna, trocando os laços de lugar.', '', '', ''], ['5. Meu Monitor mostra a tabela das prensas, com a Etapa 2 no Git.', '', '', '']],
    0.6, 1.5, 12.1, [7.9, 1.4, 1.4, 1.4], { tam: 19, rowH: 0.68 });
  [['Verde: sei fazer sozinho', C.accent3], ['Amarelo: sei com ajuda', 'B78900'], ['Vermelho: ainda não sei', C.accent4]].forEach((b, i) => chip(s, b[0], 0.6 + i * 4.1, 6.05, 3.85, b[1]));
  s.addNotes('E7, 4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha, junto com as folhas do portfólio. A Aula 13 começa pela frase com mais vermelhos. A devolutiva da Etapa 2 é entregue no início da Aula 13.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: os dados vêm de um arquivo', { placeholder: 'title' });
  s.addText('O Monitor lê o que o coletor da fábrica gravou.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaFileAlt', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Para pensar: hoje os dados estão escritos no código. E se o turno mudar?', { x: 0.8, y: 5.55, w: 9, h: 0.9, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 3 min. Aula 13 (plano de ensino, linha LOG-A013): ler o arquivo leituras_turno.csv. Hoje, para outro turno, é preciso abrir o programa e trocar os números, como no teste 4. Peça que guardem a pasta LOG inteira.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
