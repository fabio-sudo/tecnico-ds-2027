// Gera a apresentação da Aula 9 de LOG (LOG-A009): Aula_009/Apresentacao.pptx
// Uso: node slides_log_a009.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código e saídas lidos dos programas testados (codigo_a009.py,
// .NET 10, 22/12/2026); fluxogramas reais do draw.io (capturas_a009.py); telas do Terminal e do Visual Studio (telas_a009.py).
// As respostas da AT01 e da AT02 e o código pronto do menu ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_009');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a009_slides');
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
pres.title = 'LOG — Aula 9: o laço while e o projeto Monitor de Turno';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A009';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 9 — O laço while e o Monitor de Turno · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
    'FaStepForward', 'FaStop', 'FaDotCircle', 'FaTable', 'FaMedal', 'FaBatteryFull', 'FaPen', 'FaFilter', 'FaRoute', 'FaSortAmountDown', 'FaHandPointUp', 'FaLevelDownAlt', 'FaFlagCheckered', 'FaCar', 'FaGasPump', 'FaComments', 'FaUserSecret', 'FaClipboardCheck', 'FaRedo', 'FaPaperPlane', 'FaTshirt', 'FaInfinity', 'FaSyncAlt', 'FaColumns', 'FaStickyNote', 'FaRoad', 'FaStopCircle', 'FaKey', 'FaUser', 'FaHandRock', 'FaPlusCircle'];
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
  const re = /(\/\/.*$)|(\$?"[^"]*"?)|\b(int|double|string|const|bool|true|false)\b|\b(Console|Convert)\b|\b(WriteLine|Write|ReadLine|ToInt32|ToDouble)\b|\b(\d+(?:\.\d+)?)\b|\b(if|else|while)\b|\b([a-z][A-Za-z0-9]*)\b/g;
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

// ---------- Aula 9: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const CF = (p, de = 1, ate = 999) => ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')).slice(de - 1, ate);
const RD = (n) => { const l = ler(path.join(__dirname, 'build', 'a009', 'programas', 'AT02_rodada' + n, 'Program.cs')); while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const BLD = (n) => path.join(__dirname, 'build', 'a009', n);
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

const JOGO = 'Jogo: quantas vezes?';
function rodada(n, mudou, digitado, mensagem, notas) {
  const s = novo('ATIVIDADE', JOGO);
  s.addText(`Rodada ${n} de 7: quantas vezes aparece?`, { placeholder: 'title' });
  chip(s, mudou, 0.6, 1.38, 8.2, C.accent5);
  codigoNumerado(s, RD(n), 1, 0.6, 2.05, 8.2, 4.7, n === 5 ? 13.5 : 15.5, 'middle');
  cartao(s, 9.05, 1.38, 3.65, 1.75);
  txt(s, 'O jogador digita', { x: 9.3, y: 1.5, w: 3.2, h: 0.35, fontSize: 15, bold: true, color: C.text2 });
  txt(s, digitado, { x: 9.3, y: 1.9, w: 3.2, h: 1.1, fontFace: digitado.length > 12 ? 'Calibri' : 'Courier New', fontSize: digitado.length > 12 ? 19 : 24, bold: true, valign: 'middle' });
  cartao(s, 9.05, 3.3, 3.65, 1.65, { line: C.accent2 });
  txt(s, 'Conte esta mensagem', { x: 9.3, y: 3.42, w: 3.2, h: 0.35, fontSize: 15, bold: true, color: C.accent2 });
  txt(s, mensagem, { x: 9.3, y: 3.8, w: 3.2, h: 1.0, fontFace: 'Courier New', fontSize: 17, bold: true, valign: 'middle' });
  cartao(s, 9.05, 5.12, 3.65, 1.63);
  txt(s, [{ text: '1 a 5: ', options: { bold: true } }, { text: 'os dedos', options: { breakLine: true } }, { text: '0: ', options: { bold: true } }, { text: 'punho fechado', options: { breakLine: true } },
    { text: 'Nunca para: ', options: { bold: true } }, { text: 'dedo girando' }], { x: 9.3, y: 5.12, w: 3.25, h: 1.63, fontSize: 16, valign: 'middle', paraSpaceAfter: 3 });
  s.addNotes(notas);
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

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Abertura e devolutiva (1 a 5)
  pres.addSection({ title: 'Abertura' });
  s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 9', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O laço while e o projeto Monitor de Turno', { placeholder: 'title' });
  s.addText('O programa agora repete: a partida continua enquanto houver vidas', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Repetir com while', 'Planejar em grupo', 'Criar o menu'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 3: 2 min. Formato autorizado pelo docente responsável em 22/12/2026: um comando novo só, o while; papel e fluxograma antes do código; a turma provoca o programa que nunca para; planejamento em grupo e programa individual. O for, os contadores e os totais ficam para a Aula 10. As respostas da AT01 e da AT02 e o código pronto do menu ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Devolutiva', '15 min', 'O resultado da SA2', C.accent1, 'FaInbox'],
    ['Repetir', '40 min', 'Papel, fluxograma e while', C.accent3, 'FaSyncAlt'],
    ['Jogo', '20 min', 'Quantas vezes aparece?', C.accent3, 'FaTrophy'],
    ['Narrador', '30 min', 'O programa que nunca para', C.accent3, 'FaMicrophone'],
    ['Planejar', '30 min', 'O projeto em grupo', C.accent1, 'FaColumns'],
    ['O menu', '70 min', 'O Monitor de Turno começa', C.accent2, 'FaIndustry'],
    ['Fechar', '20 min', 'Quadro e semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 1.75;
    cartao(s, x, 1.6, 1.62, 3.6, { line: i === 5 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.46, 1.82, 0.7, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.65, w: 1.52, h: 0.45, fontSize: 17, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.1, w: 1.52, h: 0.4, fontSize: 15, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.1, y: 3.6, w: 1.42, h: 1.45, fontSize: 15, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois do narrador (não conta na carga horária)', 2.7, 5.6, 7.9, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('E1 15 + E2 40 + E3 20 + E4 30 + E5 30 + E6 70 + E7 20 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['A senha da fase', 'Papel e draw.io', '18 min', 'FaKey', C.accent3],
    ['Quantas vezes?', 'Equipes, dedos', '20 min', 'FaTrophy', C.accent1],
    ['O narrador da partida', 'Visual Studio, junto', '30 min', 'FaMicrophone', C.accent3],
    ['O quadro do projeto', 'Grupo, papel', '22 min', 'FaStickyNote', C.accent1],
    ['O menu que volta', 'Individual', '67 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, 'Um comando novo só: while, que quer dizer “enquanto”.', { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Quem terminar a AT05 antes faz a AT06 (a camisa do craque). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. Toda a avaliação de hoje é formativa.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('A devolutiva da SA2', { placeholder: 'title' });
  [['FaStar', 'Um ponto forte', 'O que ficou bom no seu trabalho.', C.accent3],
    ['FaBullseye', 'Um critério para melhorar', 'E o que fazer para chegar lá.', C.accent2],
    ['FaPen', 'O seu compromisso', 'Complete na folha: “Na SA3 eu vou...”', C.accent1]].forEach((b, i) => {
    const y = 1.55 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.2);
    circuloIcone(s, b[0], 0.9, y + 0.17, 0.86, b[3]);
    txt(s, b[1], { x: 2.1, y, w: 4.2, h: 1.2, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[2], { x: 6.4, y, w: 6.1, h: 1.2, fontSize: 20, valign: 'middle' });
  });
  txt(s, 'O resultado é seu. Leia com calma e pergunte ao docente o que não entendeu.', { x: 0.6, y: 6.0, w: 12.1, h: 0.6, fontSize: 19, italic: true, color: C.accent5, align: 'center' });
  s.addNotes('E1, 8 min. Entregue a folha Devolutiva_SA2, dobrada, com a autoavaliação comentada. Não leia resultados em voz alta nem mostre no projetor. 4 min de leitura e escrita. Passe na mesa de quem vai para a recuperação, sem prometer data (PEN-04). Diga um acerto da turma e uma ideia para melhorar, sem nomes. MSEP p. 157-158.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Prepare a pasta da aula', { placeholder: 'title' });
  passos(s, ['Crie a pasta LOG\\Aula09', 'Copie para ela os arquivos do .zip da aula', 'Confira: 4 projetos e 3 fluxogramas'], 0.6, 1.6, 6.6, 1.05, 1.3, 20);
  cartao(s, 7.6, 1.6, 5.1, 3.65);
  circuloIcone(s, 'FaFolderOpen', 7.9, 1.85, 0.8, C.accent1);
  txt(s, 'LOG', { x: 8.9, y: 1.85, w: 3.5, h: 0.8, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: '├── Aula09', options: { bold: true, color: C.accent1, breakLine: true } }, { text: '│     os treinos de hoje', options: { breakLine: true } }, { text: '│', options: { breakLine: true } },
    { text: '└── SA3_MonitorDeTurno', options: { bold: true, color: C.accent2, breakLine: true } }, { text: '      o projeto (mais tarde)' }], { x: 7.95, y: 2.85, w: 4.6, h: 2.2, fontFace: 'Courier New', fontSize: 15, paraSpaceAfter: 3 });
  cartao(s, 0.6, 5.6, 12.1, 1.1, { fill: C.background2, sombra: false });
  txt(s, 'O projeto da SA3 vai durar 8 aulas. Por isso ele terá uma pasta só dele, fora da Aula09.', { x: 0.9, y: 5.6, w: 11.5, h: 1.1, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E1, 5 min. Projetos do .zip: Exemplo_Vidas, Exemplo_VoltasNaPista, AT01_SenhaDaFase e AT03_NarradorDaPartida. Fluxogramas: Exemplo_Vidas, Exemplo_VoltasNaPista e AT01_SenhaDaFase. A pasta SA3_MonitorDeTurno nasce na AT05, pelo Visual Studio.');

  // ===== E2 — A repetição (6 a 16)
  const REP = 'A repetição';
  pres.addSection({ title: REP });
  s = novo('CONTEUDO', REP);
  s.addText('O jogo não fecha depois de cada fase', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 12.1, 1.9, { fill: 'FDEBD9', sombra: false });
  circuloIcone(s, 'FaGamepad', 0.95, 1.95, 1.1, C.accent2);
  txt(s, [{ text: 'Enquanto ', options: { bold: true, color: C.accent2 } }, { text: 'houver vidas, a partida continua.' }], { x: 2.4, y: 1.55, w: 10, h: 1.9, fontSize: 34, bold: true, color: C.text2, valign: 'middle' });
  [['Uma pergunta', 'Ainda há vidas?', 'FaQuestion', C.accent1], ['O que se repete', 'Jogar a fase e ver quantas vidas restaram', 'FaSyncAlt', C.accent2], ['O que vem depois', 'FIM DE JOGO', 'FaFlagCheckered', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 3.8, 3.85, 2.1);
    circuloIcone(s, b[2], x + 0.25, 4.05, 0.75, b[3]);
    txt(s, b[0], { x: x + 1.15, y: 4.05, w: 2.6, h: 0.75, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: x + 0.25, y: 4.95, w: 3.4, h: 0.85, fontSize: 18 });
  });
  txt(s, 'Onde mais você ouve um “enquanto”? No treino, na fila, no celular...', { x: 0.6, y: 6.2, w: 12.1, h: 0.5, fontSize: 19, bold: true, color: C.accent1, align: 'center' });
  s.addNotes('E2, 5 min. Pergunte: o que acontece no jogo quando você perde uma vida e ainda tem outra? Escreva a frase no quadro. Exemplos: enquanto o juiz não apita, o jogo segue; enquanto a senha estiver errada, o celular pede de novo; enquanto houver ingresso, a fila anda.');

  s = novo('CONTEUDO', REP);
  s.addText('No fluxograma: a seta que volta', { placeholder: 'title' });
  await imagem(s, BLD('vidas_slide.png'), 0.6, 1.4, 7.0, 5.45, 'Fluxograma das vidas do jogo, com a seta que volta do último passo para a pergunta');
  [['Pergunta: vidas > 0?', 'FaQuestion', C.accent1], ['Sim: faz os dois passos', 'FaCheck', C.accent3], ['Volta para a pergunta', 'FaRedo', C.accent2], ['Não: sai e termina', 'FaSignOutAlt', C.accent4]].forEach((b, i) => {
    const y = 1.5 + i * 1.3;
    cartao(s, 8.0, y, 4.7, 1.05, { line: i === 2 ? C.accent2 : undefined });
    circuloIcone(s, b[1], 8.2, y + 0.2, 0.65, b[2]);
    txt(s, b[0], { x: 9.05, y, w: 3.5, h: 1.05, fontSize: 19, valign: 'middle', bold: i === 2 });
  });
  s.addNotes('E2, 4 min com o próximo slide. Siga o caminho com o dedo no draw.io (Atividades/drawio/Exemplo_Vidas.drawio): 3 é maior que 0? Sim. Mostra, lê 2, volta. 2 é maior que 0? Sim... até o 0. Cada passagem pelos passos do Sim é uma volta.');

  s = novo('CONTEUDO', REP);
  s.addText('É um if ou uma repetição? Olhe a seta', { placeholder: 'title' });
  [['if', 'O último passo do Sim segue para o fim.', 'Faz uma vez, ou não faz.', 'FaLevelDownAlt', C.accent1], ['Repetição', 'O último passo do Sim volta para a pergunta.', 'Faz de novo, enquanto a resposta for Sim.', 'FaRedo', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.55, 5.95, 3.9, { line: i ? C.accent2 : undefined });
    circuloIcone(s, b[3], x + 0.35, 1.9, 1.2, b[4]);
    txt(s, b[0], { x: x + 1.85, y: 1.9, w: 3.9, h: 1.2, fontSize: 32, bold: true, color: b[4], valign: 'middle' });
    txt(s, b[1], { x: x + 0.35, y: 3.35, w: 5.3, h: 0.95, fontSize: 21, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.35, y: 4.35, w: 5.3, h: 0.85, fontSize: 19 });
  });
  txt(s, 'O losango é o mesmo. Só a seta muda.', { x: 0.6, y: 5.9, w: 12.1, h: 0.6, fontSize: 24, bold: true, color: C.text2, align: 'center' });
  s.addNotes('Desenhe os dois no quadro, só com o losango, um passo e as setas. A seta que volta sai do ÚLTIMO passo do Sim e chega NA PERGUNTA, não no Início.');

  aberturaAtividade(REP, { n: 1, titulo: 'A senha da fase', formato: 'AT01 · individual · 15 min, e mais 3 depois', icone: 'FaProjectDiagram',
    ensinado: ['Seguir uma repetição no papel', 'Contar perguntas e voltas', 'Desenhar a seta que volta'],
    ferramenta: ['Papel e lápis', 'draw.io, com AT01_SenhaDaFase.drawio', 'Guia do draw.io, seção 14'],
    esperado: ['A tabela das 4 perguntas completa', 'A seta do último passo até a pergunta'],
    conduzir: '5 min no papel; 10 min no draw.io; a parte C fica para depois da demonstração.',
    notas: 'E2, 15 min. Faça a primeira linha da tabela junto: senha vale 0; 0 é diferente de 2027? Sim; lê 1234. O resto é individual.' });

  s = novo('ATIVIDADE', REP);
  s.addText('No papel: a senha é 2027', { placeholder: 'title' });
  cartao(s, 0.6, 1.4, 12.1, 0.95);
  txt(s, [{ text: 'Enquanto ', options: { bold: true, color: C.accent2 } }, { text: 'a senha for diferente de 2027, o jogo pede de novo. O jogador digita ' }, { text: '1234, 2072 e 2027.', options: { bold: true } }],
    { x: 0.9, y: 1.4, w: 11.6, h: 0.95, fontSize: 20, valign: 'middle' });
  tabela(s, [['senha é diferente de 2027?', 'senha agora', 'Sim ou Não?', 'O que o programa faz'], ['1ª pergunta', '0', '', ''], ['2ª pergunta', '', '', ''], ['3ª pergunta', '', '', ''], ['4ª pergunta', '', '', '']],
    0.6, 2.6, 12.1, [3.7, 2.0, 2.2, 4.2], { tam: 19, rowH: 0.62, negritoCol0: true });
  ['Quantas vezes o programa leu a senha?', 'Quantas vezes fez a pergunta?', 'Quantas vezes apareceu “Fase liberada!”?'].forEach((t, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.85, 3.85, 0.95);
    txt(s, t, { x: x + 0.2, y: 5.85, w: 3.5, h: 0.95, fontSize: 17, bold: true, color: C.text2, valign: 'middle', align: 'center' });
  });
  s.addNotes('Respostas: 1ª, 0, Sim, lê 1234; 2ª, 1234, Sim, lê 2072; 3ª, 2072, Sim, lê 2027; 4ª, 2027, Não, mostra Fase liberada! Leu 3 vezes, perguntou 4, liberou 1. Quem responde 3 perguntas esqueceu a que dá Não: é ela que faz parar.');

  s = novo('ATIVIDADE', REP);
  s.addText('No draw.io: ligue as caixas', { placeholder: 'title' });
  await imagem(s, BLD('senha_caixas_slide.png'), 0.6, 1.4, 5.6, 5.4, 'As caixas do fluxograma da senha, sem setas');
  [['Ligue as caixas e escreva Sim e Não', C.accent1], ['Arraste da borda direita da última caixa até o topo do losango', C.accent2], ['No painel, troque Reto por Ortogonal', C.accent2], ['Puxe o ponto azul do trecho em pé para a direita', C.accent2], ['Siga o caminho das três senhas com o dedo', C.accent3]].forEach((b, i) => {
    const y = 1.45 + i * 0.9;
    cartao(s, 6.6, y, 6.1, 0.78);
    selo(s, i + 1, 6.75, y + 0.12, 0.54, b[1]);
    txt(s, b[0], { x: 7.5, y, w: 5.1, h: 0.78, fontSize: 16.5, valign: 'middle' });
  });
  txt(s, 'A seta ficou reta? Está certo: vale de onde ela sai e aonde chega.', { x: 6.6, y: 6.1, w: 6.1, h: 0.6, fontSize: 16, bold: true, color: C.accent5, valign: 'middle' });
  s.addNotes('E2, 10 min. Mostre os três gestos uma vez no projetor (Guia do draw.io, seção 14). Não perca tempo com o desenho. Erros: a seta volta para senha = 0 (pergunte o que acontece com a senha digitada); a seta sai do losango; faltam Sim e Não. Solução: Gabaritos/drawio/AT01_SenhaDaFase_solucao.drawio.');

  s = novo('CONTEUDO', REP);
  s.addText('Em C#: while quer dizer “enquanto”', { placeholder: 'title' });
  codigo(s, ['while (pergunta)', '{', '    // o que se repete', '    // enquanto a resposta for Sim', '}', '// o que vem depois do laço'], 0.6, 1.6, 6.9, 3.3, 20, 'middle');
  [['Entre parênteses, a pergunta', 'Como no if.', C.accent1], ['Entre chaves, o que se repete', 'Cada passagem é uma volta.', C.accent2], ['Na chave }, volta para a pergunta', 'É a seta que volta.', C.accent2]].forEach((b, i) => {
    const y = 1.6 + i * 1.15;
    cartao(s, 7.8, y, 4.9, 1.0);
    selo(s, i + 1, 7.98, y + 0.22, 0.56, b[2]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, breakLine: true } }, { text: b[1], options: { fontSize: 15 } }], { x: 8.75, y, w: 3.85, h: 1.0, fontSize: 16.5, valign: 'middle' });
  });
  cartao(s, 0.6, 5.35, 12.1, 1.3, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Laço de repetição ', options: { bold: true, color: C.accent2 } }, { text: 'é o nome do comando que repete. O while pergunta antes de cada volta.' }], { x: 0.9, y: 5.35, w: 11.5, h: 1.3, fontSize: 21, valign: 'middle' });
  s.addNotes('E2, 3 min. Leia em português: enquanto (pergunta), faça o que está nas chaves. A palavra pergunta não é código: no lugar dela entra uma comparação, como vidas > 0. Material Teórico, seção 4.');

  s = novo('CONTEUDO', REP);
  s.addText('As vidas do jogo: antes e depois do while', { placeholder: 'title' });
  txt(s, 'Pergunta uma vez e termina', { x: 0.6, y: 1.4, w: 5.95, h: 0.45, fontSize: 18, bold: true, color: C.accent5 });
  codigo(s, ['int vidas = 3;', '', 'Console.WriteLine("A partida continua!");', 'Console.Write("Quantas vidas restaram? ");', 'vidas = Convert.ToInt32(', '    Console.ReadLine());', '', 'Console.WriteLine("FIM DE JOGO");'], 0.6, 1.9, 5.95, 3.4, 14, 'middle');
  txt(s, 'Repete enquanto houver vidas', { x: 6.75, y: 1.4, w: 5.95, h: 0.45, fontSize: 18, bold: true, color: C.accent2 });
  codigo(s, ['int vidas = 3;', '', 'while (vidas > 0)', '{', '    Console.WriteLine("A partida continua!");', '    Console.Write("Quantas vidas restaram? ");', '    vidas = Convert.ToInt32(', '        Console.ReadLine());', '}', '', 'Console.WriteLine("FIM DE JOGO");'], 6.75, 1.9, 5.95, 3.4, 13, 'middle');
  cartao(s, 0.6, 5.6, 12.1, 1.1, { fill: C.background2, sombra: false });
  txt(s, 'As linhas são as mesmas. O while e as chaves abraçam o que precisa acontecer de novo.', { x: 0.9, y: 5.6, w: 11.5, h: 1.1, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Demonstração, 10 min com os slides 14 e 15. Abra Material_do_Docente/Demonstracao_Vidas e execute com 2: aparece FIM DE JOGO com 2 vidas sobrando. Pergunte: isso é justo? Escreva o while ao vivo, em volta das três linhas. No slide, a leitura foi quebrada em duas linhas só para caber; no projeto é uma linha.');

  s = novo('CONTEUDO', REP);
  s.addText('Volta por volta: digitados 2, 1 e 0', { placeholder: 'title' });
  consoleTela(s, ['A partida continua!', 'Quantas vidas restaram? 2', 'A partida continua!', 'Quantas vidas restaram? 1', 'A partida continua!', 'Quantas vidas restaram? 0', 'FIM DE JOGO'], 0.6, 1.55, 4.9, 3.6, 17);
  tabela(s, [['vidas > 0?', 'vidas', 'Resposta', 'O que faz'], ['1ª pergunta', '3', 'Sim', 'Mostra e lê 2'], ['2ª pergunta', '2', 'Sim', 'Mostra e lê 1'], ['3ª pergunta', '1', 'Sim', 'Mostra e lê 0'], ['4ª pergunta', '0', 'Não', 'Sai: FIM DE JOGO']],
    5.8, 1.55, 6.9, [1.9, 1.0, 1.4, 2.6], { tam: 18, rowH: 0.72, negritoCol0: true, destaque: [4] });
  cartao(s, 0.6, 5.6, 12.1, 1.1, { fill: C.background2, sombra: false });
  txt(s, [{ text: '4 perguntas, 3 voltas. ', options: { bold: true, color: C.accent2 } }, { text: 'A pergunta que dá Não é a que faz o laço parar.' }], { x: 0.9, y: 5.6, w: 11.5, h: 1.1, fontSize: 22, valign: 'middle' });
  s.addNotes('Saída real do Exemplo_Vidas. Antes de cada Enter na demonstração, pergunte: vai perguntar de novo ou vai acabar?');

  s = novo('CONTEUDO', REP);
  s.addText('As três peças do laço', { placeholder: 'title' });
  tresPecas(s, 1.55, 2.2, [['O valor de antes', 'Escolhido para deixar entrar no laço.'], ['A pergunta', 'Feita antes de cada volta.'], ['A mudança', 'Dentro das chaves. Sem ela, o laço nunca para.']]);
  codigo(s, ['int vidas = 3;', '', 'while (vidas > 0)', '{', '    ...', '    vidas = Convert.ToInt32(Console.ReadLine());', '}'], 0.6, 4.1, 8.3, 2.65, 17, 'middle');
  [['1', 4.2, C.accent1], ['2', 4.85, C.accent2], ['3', 5.75, C.accent3]].forEach((b) => selo(s, b[0], 8.2, b[1], 0.5, b[2]));
  cartao(s, 9.2, 4.1, 3.5, 2.65, { fill: 'FDEBD9', sombra: false });
  txt(s, 'O programa não funcionou? Procure a peça que falta.', { x: 9.45, y: 4.1, w: 3.0, h: 2.65, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Escreva as três peças no quadro e deixe lá até o fim da aula: elas resolvem quase todos os erros de hoje. Outro exemplo: as voltas do treino (Exemplo_VoltasNaPista), em que o valor de antes é 1 para deixar entrar. Material Teórico, seções 4 e 5.');

  s = novo('ATIVIDADE', REP);
  s.addText('Atividade 1, parte C: confira a sua tabela', { placeholder: 'title' });
  codigo(s, CF('AT01_SenhaDaFase', 4), 0.6, 1.55, 7.6, 3.5, 17, 'middle');
  passos(s, ['Abra AT01_SenhaDaFase no Visual Studio', 'Digite 1234, 2072 e 2027', 'Compare com a sua tabela'], 8.5, 1.55, 4.2, 1.0, 1.25, 17);
  cartao(s, 0.6, 5.45, 12.1, 1.3);
  txt(s, [{ text: 'Procure as três peças neste programa. ', options: { bold: true, color: C.accent2 } }, { text: '!= quer dizer “diferente de”: enquanto a senha for diferente de 2027.' }], { x: 0.9, y: 5.45, w: 11.5, h: 1.3, fontSize: 20, valign: 'middle' });
  s.addNotes('E2, 3 min. Peças: int senha = 0; a pergunta senha != 2027; a leitura dentro do laço. Pergunte: por que a senha começa com 0? Porque 0 é diferente de 2027 e deixa entrar.');

  // ===== E3 — Jogo (17 a 26)
  pres.addSection({ title: JOGO });
  aberturaAtividade(JOGO, { n: 2, titulo: 'Quantas vezes?', formato: 'AT02 · equipes de 4 · 20 min', icone: 'FaTrophy',
    ensinado: ['Prever quantas voltas o laço dá', 'Reconhecer o laço que não começa', 'Reconhecer o laço que nunca para'],
    ferramenta: ['Slides e dedos da mão', 'Placar no quadro', 'Sem computador'],
    esperado: ['Acertar pelo menos 5 das 7 rodadas', 'Explicar volta por volta'],
    conduzir: '30 segundos de conversa; ao sinal, todos respondem juntos; uma equipe explica.',
    notas: 'E3, 20 min: 2 de abertura e regras, 7 rodadas de 2 min, 3 do bônus e 1 de fechamento. Respostas: 3, 1, 0, 2, 4, nunca para, 2. O placar não vira nota.' });

  s = novo('ATIVIDADE', JOGO);
  s.addText('Como responder', { placeholder: 'title' });
  [['FaHandPaper', '1 a 5', 'Mostre os dedos', C.accent1], ['FaHandRock', '0', 'Punho fechado: não aparece nenhuma vez', C.accent3], ['FaInfinity', 'Nunca para', 'O dedo girando no ar', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 3.2);
    circuloIcone(s, b[0], x + 1.35, 1.8, 1.15, b[3]);
    txt(s, b[1], { x: x + 0.2, y: 3.05, w: 3.45, h: 0.6, fontSize: 25, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.3, y: 3.7, w: 3.25, h: 0.9, fontSize: 18, align: 'center' });
  });
  txt(s, lista(['A pergunta é sempre a mesma: quantas vezes a mensagem aparece na tela?', '30 segundos para a equipe conversar. Todos respondem ao mesmo tempo.', 'Cada acerto vale 1 ponto. O bônus vale 2.']), { x: 0.9, y: 5.05, w: 11.6, h: 1.7, fontSize: 19, paraSpaceAfter: 7 });
  s.addNotes('Treine os três sinais uma vez com a turma. A equipe levanta uma mão só. Peça a uma equipe diferente que explique em cada rodada.');

  const PC = 'A partida continua!';
  rodada(1, 'O programa das vidas', '3, 1, 0', PC, 'Rodada 1. Resposta: 3 vezes. 3 > 0 Sim; o jogador digita 3 (passou a fase sem perder vida): 3 > 0 Sim; digita 1: 1 > 0 Sim; digita 0: Não. Material: o valor de antes conta para a primeira volta.');
  rodada(2, 'O mesmo programa', '0', PC, 'Rodada 2. Resposta: 1 vez. A primeira pergunta é feita com o valor de antes, 3: Sim. A mensagem aparece antes de o jogador digitar o 0.');
  rodada(3, 'Mudou a linha 1: vidas começa com 0', 'não digita nada', PC, 'Rodada 3. Resposta: 0, punho fechado. A primeira pergunta já dá Não: o laço não começa. A tela mostra só FIM DE JOGO. É o motivo de escolher bem o valor de antes.');
  rodada(4, 'Mudou a linha 3: agora é >= (maior ou igual)', '0, -1', PC, 'Rodada 4. Resposta: 2 vezes. 3 >= 0 Sim; 0 >= 0 Sim, porque o igual entra; -1 >= 0 Não. Com >=, o jogo continua com 0 vidas: um defeito de verdade.');
  rodada(5, 'Outro programa: as voltas do treino', '1, 1, 1, 0', 'Mais uma volta na pista!', 'Rodada 5. Resposta: 4 vezes. A primeira volta acontece antes de digitar, porque resposta começa com 1. Depois, mais três voltas, uma para cada 1. O 0 encerra. Quem responde 3 contou só os números 1.');
  rodada(6, 'Sumiram as linhas da pergunta e da leitura', 'nada: o programa não pergunta', PC, 'Rodada 6. Resposta: nunca para. vidas vale sempre 3, e 3 > 0 é sempre Sim. Falta a peça 3, a mudança. É o que a turma vai provocar na AT03.');
  rodada(7, 'FIM DE JOGO foi para dentro das chaves', '1, 0', 'FIM DE JOGO', 'Rodada 7. Resposta: 2 vezes. O que está dentro das chaves acontece em toda volta: duas voltas, dois FIM DE JOGO. A mensagem que acontece uma vez só fica depois da chave.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('Bônus: exatamente 5 vezes', { placeholder: 'title' });
  codigoNumerado(s, RD(1), 1, 0.6, 1.55, 7.6, 4.0, 14, 'middle');
  cartao(s, 8.5, 1.55, 4.2, 4.0);
  circuloIcone(s, 'FaTrophy', 10.0, 1.85, 1.2, C.accent2);
  txt(s, 'Escreva os valores que o jogador precisa digitar, em ordem.', { x: 8.75, y: 3.25, w: 3.7, h: 2.1, fontSize: 21, bold: true, color: C.text2, align: 'center' });
  cartao(s, 0.6, 5.8, 12.1, 0.95);
  txt(s, 'A mensagem “A partida continua!” tem de aparecer exatamente 5 vezes. Vale 2 pontos.', { x: 0.9, y: 5.8, w: 11.5, h: 0.95, fontSize: 19, valign: 'middle', align: 'center' });
  s.addNotes('Bônus, 3 min, por escrito. Resposta: cinco valores, os quatro primeiros maiores que 0 e o último 0 ou menor. Exemplo testado: 3, 2, 2, 1, 0. Desempate: qual é o menor número de valores para o programa terminar? Um só, o 0. Feche em 1 min: na rodada 6, qual peça faltou? A mudança.');

  // ===== E4 — O narrador (27 a 32)
  const NAR = 'O narrador da partida';
  pres.addSection({ title: NAR });
  aberturaAtividade(NAR, { n: 3, titulo: 'O narrador da partida', formato: 'AT03 · individual, junto com o docente · 30 min', icone: 'FaLaptopCode',
    ensinado: ['Pôr um trecho pronto dentro do while', 'Encerrar um programa que nunca para', 'Achar a peça que falta'],
    ferramenta: ['Visual Studio', 'Projeto AT03_NarradorDaPartida', 'Guia do Visual Studio, seção 15'],
    esperado: ['O narrador repete até o lance 0', 'O laço infinito encerrado e corrigido'],
    conduzir: 'fazer junto: executar (5), escrever o while (10), quebrar e consertar (10), marcar as peças (5).',
    notas: 'E4, 30 min. Não pule o passo do programa que nunca para: quase todos vão criar um laço infinito sem querer na AT05, e quem já encerrou um não trava.' });

  s = novo('ATIVIDADE', NAR);
  s.addText('Passo 1: uma partida com um lance só?', { placeholder: 'title' });
  consoleTela(s, ['Lance (1 = nosso gol, 2 = gol deles, 0 = fim): 1', 'GOOOL do nosso time!', 'Fim da partida.'], 0.6, 1.6, 7.6, 1.9, 15);
  [['1', 'Gol do nosso time', 'FaFutbol', C.accent3], ['2', 'Gol do adversário', 'FaFutbol', C.accent4], ['0', 'Fim da partida', 'FaFlagCheckered', C.accent1]].forEach((b, i) => {
    const y = 1.6 + i * 1.2;
    cartao(s, 8.5, y, 4.2, 1.02);
    selo(s, b[0], 8.7, y + 0.18, 0.66, b[3]);
    txt(s, b[1], { x: 9.6, y, w: 3.0, h: 1.02, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  });
  cartao(s, 0.6, 5.5, 12.1, 1.2);
  txt(s, 'Execute com o lance 1. O programa narra o gol e já termina. O que falta?', { x: 0.9, y: 5.5, w: 11.5, h: 1.2, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, 'A leitura e as decisões já estão escritas. Você só vai fazer o programa voltar.', { x: 0.6, y: 3.8, w: 7.6, h: 1.0, fontSize: 19 });
  s.addNotes('E4, 5 min. Saída real do ponto de partida, Codigo_Fonte/AT03_NarradorDaPartida. Resposta: falta repetir até o 0.');

  s = novo('ATIVIDADE', NAR);
  s.addText('Passo 2: abrace as linhas com o while', { placeholder: 'title' });
  codigo(s, ['int lance = -1;   // ainda não houve nenhum lance', '', 'while (lance != 0)', '{', '    // aqui dentro: ler o lance', '    // e o if / else if', '}', '', 'Console.WriteLine("Fim da partida.");'], 0.6, 1.55, 7.6, 3.6, 16, 'middle');
  tabela(s, [['Teste', 'Digite', 'Gols narrados?'], ['1', '1, 2, 1, 0', ''], ['2', '0', ''], ['3', '7, 1, 0', '']], 8.5, 1.55, 4.2, [0.8, 1.7, 1.7], { tam: 17, rowH: 0.62 });
  txt(s, 'No teste 3, o que acontece depois do 7?', { x: 8.5, y: 4.3, w: 4.2, h: 0.85, fontSize: 18, bold: true, color: C.accent2 });
  [['Por que -1?', 'Não é nenhum lance: quer dizer “ainda não houve lance” e deixa entrar.', C.accent1], ['Onde fica o fim?', '“Fim da partida.” acontece uma vez: fica depois da chave.', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 5.45, 5.95, 1.3);
    txt(s, [{ text: b[0], options: { bold: true, color: b[2], fontSize: 18, breakLine: true } }, { text: b[1] }], { x: x + 0.3, y: 5.45, w: 5.4, h: 1.3, fontSize: 16, valign: 'middle' });
  });
  s.addNotes('E4, 10 min. Escreva while e { antes do Console.Write e } antes do Fim da partida. Ctrl + K e Ctrl + D arrumam o recuo. Resultados reais: teste 1, 3 gols; teste 2, nenhum; teste 3, 1 gol. Depois do 7, o programa só pergunta de novo: 7 não é 1 nem 2 e é diferente de 0. "Fim da partida." aparece 1 vez nos três testes.');

  s = novo('ATIVIDADE', NAR);
  s.addText('Passo 3: agora, quebre de propósito', { placeholder: 'title' });
  codigo(s, ['Console.Write("Lance (1 = nosso gol, 2 = gol deles, 0 = fim): ");', '// lance = Convert.ToInt32(Console.ReadLine());'], 0.6, 1.5, 12.1, 1.15, 17, 'middle');
  await imagem(s, T('vs_18_programa_que_nunca_para.png'), 0.6, 2.9, 12.1, 2.55, 'Console cheio da mesma pergunta, repetida sem parar');
  cartao(s, 0.6, 5.7, 12.1, 1.05, { fill: C.background1 });
  txt(s, [{ text: 'Laço infinito: ', options: { bold: true, color: C.accent2 } }, { text: 'nada muda, então a resposta é sempre Sim. O computador não quebrou: ele faz o que você escreveu.' }], { x: 0.9, y: 5.7, w: 11.5, h: 1.05, fontSize: 18, valign: 'middle' });
  s.addNotes('E4, 10 min com o próximo slide. Avise antes: vamos quebrar de propósito, ninguém vai estragar o computador. Todos põem // na linha da leitura e executam. Tela real. Frase do caderno: a variável lance nunca muda; vale sempre -1; a pergunta dá sempre Sim.');

  s = novo('ATIVIDADE', NAR);
  s.addText('Como encerrar e como corrigir', { placeholder: 'title' });
  await imagem(s, T('vs_14_barra_de_depuracao.png'), 0.6, 1.5, 12.1, 1.15, 'Barra do Visual Studio com os botões Continuar, Parar Depuração e Pular método');
  cartao(s, 0.6, 2.95, 5.95, 3.8);
  circuloIcone(s, 'FaStopCircle', 0.9, 3.2, 0.85, C.accent4);
  txt(s, 'Encerrar', { x: 2.0, y: 3.2, w: 4.3, h: 0.85, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Parar Depuração (2), o quadrado vermelho, ou Shift + F5', 'A janela continua aberta? Feche no X', 'Em qualquer console: Ctrl + C']), { x: 0.9, y: 4.25, w: 5.4, h: 2.35, fontSize: 18, paraSpaceAfter: 8 });
  cartao(s, 6.75, 2.95, 5.95, 3.8);
  circuloIcone(s, 'FaTools', 7.05, 3.2, 0.85, C.accent3);
  txt(s, 'Corrigir', { x: 8.15, y: 3.2, w: 4.3, h: 0.85, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Qual variável está na pergunta?', 'Que linha muda essa variável?', 'Essa linha está dentro das chaves?', 'Agora, apague as duas barras // e teste de novo']), { x: 7.05, y: 4.25, w: 5.4, h: 2.35, fontSize: 18, paraSpaceAfter: 8 });
  s.addNotes('Guia do Visual Studio, seção 15. O botão só aparece quando o programa foi executado com o botão verde (F5). Ctrl + C foi testado com este programa: ele encerra. Teste o botão no laboratório antes da aula (PEN-05).');

  s = novo('ATIVIDADE', NAR);
  s.addText('Passo 4: marque as três peças', { placeholder: 'title' });
  tresPecas(s, 1.6, 2.6, [['O valor de antes', 'Qual linha do seu programa cria a variável?'], ['A pergunta', 'Qual linha decide se há mais uma volta?'], ['A mudança', 'Qual linha, dentro do laço, muda a variável?']]);
  cartao(s, 0.6, 4.6, 12.1, 2.1);
  circuloIcone(s, 'FaPencilAlt', 0.95, 5.1, 1.1, C.accent2);
  txt(s, [{ text: 'Escreva as três linhas no caderno.', options: { bold: true, color: C.text2, fontSize: 24, breakLine: true } }, { text: 'Depois do intervalo, elas vão para o seu projeto.' }], { x: 2.4, y: 4.6, w: 10.0, h: 2.1, fontSize: 20, valign: 'middle', paraSpaceAfter: 6 });
  s.addNotes('E4, 5 min. Respostas: int lance = -1; while (lance != 0); lance = Convert.ToInt32(Console.ReadLine()). Deixe este slide na tela no intervalo e distribua o material dos quadros.');

  // ===== E5 — O projeto em grupo (33 a 38)
  const PRO = 'O projeto em grupo';
  pres.addSection({ title: PRO });
  s = novo('CONTEUDO', PRO);
  s.addText('O pedido do supervisor', { placeholder: 'title' });
  circuloIcone(s, 'FaUserTie', 0.7, 1.7, 1.5, C.accent1);
  cartao(s, 2.6, 1.5, 10.1, 3.0, { fill: C.background2, sombra: false });
  txt(s, '“Quero abrir o programa no fim do turno e escolher num menu. Quero registrar as leituras das prensas, ver um resumo do turno e sair quando terminar. Depois, quero ver as médias por máquina e por hora, ler o arquivo do coletor e gerar um relatório.”',
    { x: 2.95, y: 1.5, w: 9.4, h: 3.0, fontSize: 21, italic: true, valign: 'middle' });
  [['A situação', 'Um coletor grava temperatura e vibração a cada hora. Ninguém consegue analisar os dados.', 'FaThermometerHalf', C.accent2], ['O que você vai fazer', 'O Monitor de Turno: um projeto de 8 aulas, com 4 entregas.', 'FaChartLine', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.85, 5.95, 1.85);
    circuloIcone(s, b[2], x + 0.25, 5.3, 0.9, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, fontSize: 20, breakLine: true } }, { text: b[1] }], { x: x + 1.4, y: 4.85, w: 4.4, h: 1.85, fontSize: 17, valign: 'middle', paraSpaceAfter: 4 });
  });
  s.addNotes('E5, 3 min. Metalúrgica Horizonte, coletor e pedido são fictícios (LOG-SA3, seção 9; a fala foi escrita para esta aula a partir da contextualização e do desafio). Estratégia: projeto (MSEP p. 118).');

  s = novo('CONTEUDO', PRO);
  s.addText('Quatro etapas, quatro entregas', { placeholder: 'title' });
  [['Menu e entrada validada', 'Aula 10', 'O menu começa hoje', C.accent2], ['Estatísticas', 'Aula 12', 'Vetores e a tabela máquina × hora', C.accent1], ['Arquivo e relatório', 'Aula 14', 'Ler o coletor e gravar o relatório', C.accent1], ['Publicar e apresentar', 'Aula 16', 'Código limpo, README e GitHub', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 3.07;
    cartao(s, x, 1.6, 2.88, 3.5, { fill: i === 0 ? LAR : C.background1, line: i === 0 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.25, 1.85, 0.85, b[3]);
    txt(s, b[1], { x: x + 1.25, y: 1.85, w: 1.5, h: 0.85, fontSize: 19, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[0], { x: x + 0.25, y: 2.95, w: 2.45, h: 0.95, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[2], { x: x + 0.25, y: 3.95, w: 2.45, h: 1.0, fontSize: 17 });
  });
  cartao(s, 0.6, 5.5, 12.1, 1.2, { fill: C.background2, sombra: false });
  txt(s, 'Cada etapa entrega uma parte que já funciona. Vetores, arquivos e GitHub você aprende na aula de cada etapa.', { x: 0.9, y: 5.5, w: 11.5, h: 1.2, fontSize: 19, valign: 'middle' });
  s.addNotes('E5, 3 min. Etapas e aulas: LOG-SA3, seções 10 e 13. A etapa 4 usa as Aulas 15 e 16. Quem quiser saber agora sobre vetores ou GitHub anota a dúvida.');

  s = novo('CONTEUDO', PRO);
  s.addText('O quadro: o trabalho à vista', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 8.0, 3.9, [['Mostrar o placar', 'Escolher o time'], ['Desenhar o campo'], ['Criar o projeto']]);
  [['Um cartão, uma tarefa', C.accent1], ['Começa com um verbo', C.accent1], ['Uma tarefa de cada vez', C.accent2], ['Só vai para Feito depois do teste', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.0;
    cartao(s, 8.9, y, 3.8, 0.88);
    selo(s, i + 1, 9.05, y + 0.17, 0.54, b[1]);
    txt(s, b[0], { x: 9.75, y, w: 2.85, h: 0.88, fontSize: 16.5, valign: 'middle' });
  });
  cartao(s, 0.6, 5.7, 12.1, 1.05, { fill: LAR, sombra: false });
  txt(s, 'O quadro é do grupo. O programa é de cada um.', { x: 0.9, y: 5.7, w: 11.5, h: 1.05, fontSize: 25, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  s.addNotes('E5, 2 min. O quadro da tela é de um jogo de futebol, só para mostrar como funciona. É um recurso da SA3 (LOG-SA3, seção 12: "Quadro Kanban simples da turma"). A Metodologia Kanban é estudada em Levantamento de Requisitos (PC p. 33). Combinado: cada aluno escreve o próprio programa, no próprio repositório.');

  aberturaAtividade(PRO, { n: 4, titulo: 'O quadro do Monitor de Turno', formato: 'AT04 · grupos de 4 · 22 min', icone: 'FaStickyNote',
    ensinado: ['Dividir um projeto em etapas', 'Dividir uma etapa em tarefas pequenas', 'Dizer quando está pronto'],
    ferramenta: ['Folha grande', 'Post-its de duas cores e canetão', 'Sem computador'],
    esperado: ['4 etapas em ordem', 'Pelo menos 4 tarefas para hoje, com “Pronto quando...”'],
    conduzir: 'ler (3), etapas (5), tarefas (8), quadro (3) e a regra do andamento (3).',
    notas: 'E5, 22 min. Passe o canetão para outra pessoa a cada passo, para um aluno não escrever tudo sozinho. Conferência Q1 a Q4: Critérios, seção 4.' });

  s = novo('ATIVIDADE', PRO);
  s.addText('Monte o quadro em cinco passos', { placeholder: 'title' });
  [['Leia o pedido', 'Sublinhem os verbos.', '3 min', C.accent1], ['As etapas', '4 cartões de uma cor, com a aula e “Pronto quando...”.', '5 min', C.accent1], ['As tarefas de hoje', 'Pelo menos 4 cartões da outra cor, para o menu.', '8 min', C.accent2], ['O quadro', '3 colunas, tudo em A fazer, nomes no alto.', '3 min', C.accent1], ['O andamento', 'Terminou e testou? Escreva as iniciais no cartão.', '3 min', C.accent3]].forEach((b, i) => {
    const y = 1.45 + i * 1.06;
    cartao(s, 0.6, y, 12.1, 0.92, { line: i === 2 ? C.accent2 : undefined });
    selo(s, i + 1, 0.8, y + 0.15, 0.62, b[3]);
    txt(s, b[0], { x: 1.7, y, w: 3.0, h: 0.92, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 4.75, y, w: 6.3, h: 0.92, fontSize: 18, valign: 'middle' });
    txt(s, b[2], { x: 11.2, y, w: 1.3, h: 0.92, fontSize: 18, bold: true, color: b[3], valign: 'middle', align: 'right' });
  });
  s.addNotes('O pedido completo está no caderno. Não gaste tempo com as etapas 2 a 4: uma frase basta. O cartão vai para Fazendo quando o primeiro começa e para Feito quando as iniciais de todos do grupo estão nele.');

  s = novo('ATIVIDADE', PRO);
  s.addText('Este cartão ajuda o grupo?', { placeholder: 'title' });
  [['Menu', 'Falta o quê?', C.accent4], ['Fazer o programa', 'Cabe num cartão só?', C.accent4], ['Criar o projeto no Visual Studio.\nPronto quando ele abre e executa.', 'Tem verbo e dá para testar', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    s.addShape(pres.shapes.RECTANGLE, { x: x + 0.15, y: 1.65, w: 3.55, h: 2.4, fill: { color: 'FFF3B0' }, line: { type: 'none' }, shadow: sombra(), objectName: 'Cartão de exemplo' });
    txt(s, b[0], { x: x + 0.35, y: 1.65, w: 3.15, h: 2.4, fontSize: i === 2 ? 19 : 24, bold: true, align: 'center', valign: 'middle' });
    circuloIcone(s, i === 2 ? 'FaCheck' : 'FaQuestion', x + 0.2, 4.3, 0.7, b[2]);
    txt(s, b[1], { x: x + 1.05, y: 4.3, w: 2.75, h: 0.7, fontSize: 18, bold: true, color: b[2], valign: 'middle' });
  });
  cartao(s, 0.6, 5.4, 12.1, 1.3);
  txt(s, [{ text: 'Uma boa tarefa ', options: { bold: true, color: C.accent2 } }, { text: 'começa com um verbo, cabe na aula de hoje e tem um jeito de conferir se está pronta.' }], { x: 0.9, y: 5.4, w: 11.5, h: 1.3, fontSize: 21, valign: 'middle' });
  s.addNotes('Deixe na tela durante o passo 3 (8 min). Menu: falta o verbo, fazer o quê? Fazer o programa: grande demais, qual é a primeira parte? O terceiro cartão é o exemplo do caderno. Outros exemplos: Gabarito, seção 4.');

  // ===== E6 — Desafio (39 a 45)
  const DES = 'Desafio da SA3';
  pres.addSection({ title: DES });
  s = novo('CONTEUDO', DES);
  s.addText('Hoje: o menu que volta até Sair', { placeholder: 'title' });
  consoleTela(s, ['==============================================', '  METALÚRGICA HORIZONTE', '  Monitor de Turno - Linha de prensas', '==============================================', '', '1 - Registrar leitura', '2 - Ver resumo do turno', '0 - Sair', 'Opção: 1', 'Registrar leitura: em construção.', '', '1 - Registrar leitura', '2 - Ver resumo do turno', '0 - Sair', 'Opção: 0', 'Turno encerrado. Até logo!'], 0.6, 1.4, 6.3, 5.4, 14.5);
  tabela(s, [['Digitou', 'O programa mostra'], ['1', 'Registrar leitura: em construção.'], ['2', 'Resumo do turno: em construção.'], ['0', 'Turno encerrado. Até logo!'], ['Outro número', 'Opção inválida. Escolha 1, 2 ou 0.']], 7.2, 1.4, 5.5, [1.5, 4.0], { tam: 16, rowH: 0.62, negritoCol0: true, destaque: [3] });
  cartao(s, 7.2, 4.95, 5.5, 1.85, { fill: LAR, sombra: false });
  txt(s, [{ text: 'O que aparece uma vez só?', options: { breakLine: true } }, { text: 'O que aparece de novo?' }], { x: 7.5, y: 4.95, w: 5.0, h: 1.85, fontSize: 23, bold: true, color: C.accent2, valign: 'middle', paraSpaceAfter: 6 });
  s.addNotes('E6, 3 min. Tela real da solução (Gabaritos/Codigo/SA3_MonitorDeTurno_aula9), com 1 e 0. Resposta: o cabeçalho e a despedida aparecem uma vez; o menu, a leitura e a resposta se repetem. Não mostre o código pronto. As opções 1 e 2 ficam em construção: o caminho já existe, o conteúdo entra nas próximas etapas.');

  aberturaAtividade(DES, { n: 5, titulo: 'O menu que volta até Sair', formato: 'AT05 · individual · 67 min', icone: 'FaIndustry',
    ensinado: ['Usar o while num projeto', 'Decidir o que fica dentro e fora do laço', 'Começar o repositório do projeto'],
    ferramenta: ['Visual Studio', 'Terminal, com o Git', 'Guia do Git, seção 19'],
    esperado: ['O menu volta até o 0', 'SA3_MonitorDeTurno com 1 commit', 'O registro de decisões preenchido'],
    conduzir: 'A projeto (10), B menu uma vez (20), C while (17), D commit (15), conferência (5).',
    notas: 'E6, 67 min. Quando alguém chamar, pergunte primeiro: onde você já procurou? (LOG-CS04). A AT07 é para quem não terminou a Parte B em 30 min. Conferência M1 a M6: Critérios, seção 2.' });

  s = novo('ATIVIDADE', DES);
  s.addText('Partes A e B: primeiro, o menu uma vez', { placeholder: 'title' });
  cartao(s, 0.6, 1.45, 5.95, 5.3);
  chip(s, 'Parte A · 10 min', 0.9, 1.7, 2.2, C.accent1);
  txt(s, 'O projeto novo', { x: 3.3, y: 1.7, w: 3.1, h: 0.42, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Aplicativo do Console', 'Nome: SA3_MonitorDeTurno', 'Local: a pasta LOG, e não a Aula09', 'Um comentário com o seu nome', 'O cabeçalho, com 4 linhas', 'Execute']), { x: 0.9, y: 2.4, w: 5.4, h: 4.1, fontSize: 19, paraSpaceAfter: 10 });
  cartao(s, 6.75, 1.45, 5.95, 5.3);
  chip(s, 'Parte B · 20 min', 7.05, 1.7, 2.2, C.accent2);
  txt(s, 'O menu, sem while', { x: 9.45, y: 1.7, w: 3.1, h: 0.42, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['A variável opcao, começando com -1', 'As três opções do menu', 'A leitura da opção', 'if, else if e else para responder', 'Execute quatro vezes: 1, 2, 0 e 7', 'Só avance quando as quatro respostas estiverem certas']), { x: 7.05, y: 2.4, w: 5.4, h: 4.1, fontSize: 19, paraSpaceAfter: 10 });
  s.addNotes('Confira o Local de cada aluno na Parte A: a pasta LOG. Não deixe começar pelo while: primeiro o menu funciona uma vez. O programa da AT03 é o modelo: lance vira opcao.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte C: agora, o menu volta', { placeholder: 'title' });
  tabela(s, [['Linhas do programa', 'Uma vez', 'Toda volta'], ['O cabeçalho', '', ''], ['int opcao = -1;', '', ''], ['Mostrar as opções do menu', '', ''], ['Ler a opção', '', ''], ['O if / else if / else', '', '']], 0.6, 1.5, 6.3, [3.5, 1.4, 1.4], { tam: 17, rowH: 0.6 });
  tabela(s, [['Teste', 'Digite', 'Aconteceu o esperado?'], ['1', '0', ''], ['2', '1, 0', ''], ['3', '1, 2, 0', ''], ['4', '7, 0', ''], ['5', '-1, 0', '']], 7.2, 1.5, 5.5, [0.9, 1.6, 3.0], { tam: 17, rowH: 0.6 });
  [['Marque', 'O que é uma vez e o que é toda volta.', C.accent1], ['Escreva', 'O while, a pergunta e as chaves.', C.accent2], ['Teste', 'Os cinco casos.', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.4, 3.85, 1.35);
    selo(s, i + 1, x + 0.2, 5.75, 0.65, b[2]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, fontSize: 19, breakLine: true } }, { text: b[1] }], { x: x + 1.05, y: 5.4, w: 2.7, h: 1.35, fontSize: 16, valign: 'middle' });
  });
  s.addNotes('Respostas: uma vez, o cabeçalho e int opcao = -1; toda volta, mostrar as opções, ler e o if. Pergunta do laço: while (opcao != 0). Resultados reais dos testes no Gabarito, seção 5. Se não parar: Parar Depuração e procurar a peça que falta. Quem copiou o menu várias vezes: e se ele escolher 1 dez vezes?');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte D: o primeiro commit do projeto', { placeholder: 'title' });
  terminal(s, ['PS LOG\\SA3_MonitorDeTurno> git init', 'PS LOG\\SA3_MonitorDeTurno> dotnet new gitignore', 'PS LOG\\SA3_MonitorDeTurno> git config user.name "Seu Nome"', 'PS LOG\\SA3_MonitorDeTurno> git config user.email "seu-email"', 'PS LOG\\SA3_MonitorDeTurno> git add .', 'PS LOG\\SA3_MonitorDeTurno> git status', 'PS LOG\\SA3_MonitorDeTurno> git commit -m "Menu do Monitor de Turno com while"', 'PS LOG\\SA3_MonitorDeTurno> git log --oneline', 'PS LOG\\SA3_MonitorDeTurno> git status'], 0.6, 1.5, 12.1, 3.1, 15.5);
  [['A pasta certa', 'A de fora, com o arquivo .slnx.', 'FaFolderOpen', C.accent1], ['4 arquivos em verde', 'Antes do commit, no git status.', 'FaCheckDouble', C.accent3], ['Um repositório só dele', 'Separado do repositório da SA1.', 'FaCodeBranch', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 4.95, 3.85, 1.8);
    circuloIcone(s, b[2], x + 0.25, 5.4, 0.85, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, fontSize: 18, breakLine: true } }, { text: b[1] }], { x: x + 1.3, y: 4.95, w: 2.45, h: 1.8, fontSize: 16, valign: 'middle' });
  });
  s.addNotes('As telas reais estão no Guia do Git, seção 19, e na AT07. O .gitignore vem antes do git add, para bin, obj e .vs não entrarem. Os 4 arquivos: .gitignore, SA3_MonitorDeTurno.slnx, Program.cs e SA3_MonitorDeTurno.csproj. git init na pasta errada: não apague nada sem olhar o que há dentro.');

  s = novo('CONTEUDO', DES);
  s.addText('Confira antes de chamar o docente', { placeholder: 'title' });
  tabela(s, [['', 'O que conferir'], ['M1', 'O menu volta depois do 1, do 2 e da opção inválida, e está escrito uma vez só no código.'], ['M2', 'O 0 mostra a despedida, sem “Opção inválida”, e o programa termina.'], ['M3', 'O cabeçalho aparece uma vez só.'], ['M4', 'Sei mostrar o valor de antes, a pergunta e a mudança.'], ['M5', 'O repositório tem 1 commit, e o git status mostra working tree clean.'], ['M6', 'Minhas iniciais estão nos cartões que terminei e testei.']],
    0.6, 1.45, 12.1, [1.0, 11.1], { tam: 18, rowH: 0.56, negritoCol0: true });
  cartao(s, 0.6, 5.65, 12.1, 1.1, { fill: LAR, sombra: false });
  txt(s, [{ text: 'Travou? ', options: { bold: true, color: C.accent2 } }, { text: '1. Leia a mensagem.  2. Procure no material ou no guia.  3. Pergunte a um colega.  4. Chame o docente. Anote o que decidiu.' }], { x: 0.9, y: 5.65, w: 11.5, h: 1.1, fontSize: 18.5, valign: 'middle' });
  s.addNotes('Deixe este slide na tela durante a AT05. Tempos: 0 a 10 Parte A; 10 a 30 Parte B; 30 a 47 Parte C; 47 a 62 Parte D; 62 a 67 conferência e iniciais. A ordem de quem travou é a da observação da autonomia (LOG-SA3-CR06), hoje sem nível.');

  s = novo('ATIVIDADE', DES);
  s.addText('Terminou antes? A camisa do craque', { placeholder: 'title' });
  consoleTela(s, ['Adivinhe a camisa do craque (de 1 a 99).', 'Seu palpite: 50', 'É um número menor.', 'Seu palpite: 5', 'É um número maior.', 'Seu palpite: 12', 'É um número menor.', 'Seu palpite: 10', 'Acertou! É a camisa 10.'], 0.6, 1.5, 6.6, 4.0, 17);
  circuloIcone(s, 'FaTshirt', 9.4, 1.5, 1.4, C.accent1);
  txt(s, lista(['Projeto AT06_CamisaDoCraque, em LOG\\Aula09', 'Duas variáveis: camisa e palpite', 'Enquanto o palpite for diferente da camisa, leia e dê a dica', 'Depois do laço, mostre que acertou']), { x: 7.6, y: 3.15, w: 5.1, h: 2.6, fontSize: 18, paraSpaceAfter: 8 });
  cartao(s, 0.6, 5.85, 12.1, 0.9);
  txt(s, 'Troque o número secreto e chame um colega para jogar.', { x: 0.9, y: 5.85, w: 11.5, h: 0.9, fontSize: 20, bold: true, color: C.accent2, valign: 'middle', align: 'center' });
  s.addNotes('AT06, complementar, 15 min. Saída real. Fora da pasta da SA3. Solução: Gabaritos/Codigo/AT06_CamisaDoCraque_solucao. Quem já terminou também pode ajudar um colega do grupo, com perguntas, sem digitar por ele.');

  // ===== E7 — Fechamento (46 a 49)
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Um programa da turma no projetor', { placeholder: 'title' });
  tresPecas(s, 1.55, 2.0, [['O valor de antes', 'Onde está? Por que esse valor?'], ['A pergunta', 'O que faz o menu parar?'], ['A mudança', 'Qual linha muda a opção?']]);
  cartao(s, 0.6, 3.95, 12.1, 2.6, { fill: C.background2, sombra: false });
  txt(s, 'O que a gente aprendeu', { x: 0.9, y: 4.15, w: 11.5, h: 0.5, fontSize: 20, bold: true, color: C.accent2 });
  txt(s, lista(['while repete um bloco enquanto a resposta for Sim.', 'No fluxograma, é a seta que volta para a pergunta.', 'Sem a mudança dentro do laço, o programa nunca para.']), { x: 0.9, y: 4.75, w: 11.5, h: 1.65, fontSize: 20, paraSpaceAfter: 6 });
  s.addNotes('E7, 5 min. Peça um voluntário; a turma aponta as três peças no código do colega. Se ninguém quiser, abra o gabarito. Respostas: int opcao = -1; opcao != 0; a leitura dentro do laço.');

  s = novo('CONTEUDO', 'Fechamento');
  s.addText('O quadro e o repositório', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 4.6, 3.6, [[], [], []]);
  txt(s, 'Mova os cartões. O que ficou em Fazendo é a primeira tarefa da Aula 10.', { x: 0.6, y: 5.35, w: 4.6, h: 1.0, fontSize: 19, bold: true, color: C.text2 });
  terminal(s, ['PS SA3_MonitorDeTurno> git log --oneline', '4a7f7ac (HEAD -> master) Menu do Monitor de Turno com while', '', 'PS SA3_MonitorDeTurno> git status', 'On branch master', 'nothing to commit, working tree clean'], 5.5, 1.5, 7.2, 3.6, 13);
  txt(s, 'O código do commit é diferente em cada computador. A mensagem descreve o que você fez?', { x: 5.5, y: 5.35, w: 7.2, h: 1.0, fontSize: 18, color: C.accent5 });
  s.addNotes('E7, 7 min: 4 do quadro e 3 do repositório. Recolha os quadros ou prenda na parede. Anote quem não tem o commit. Saída real do Terminal, com a aluna fictícia Ana Souza.');

  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei dizer quantas vezes um laço while repete.', '', '', ''], ['2. Sei desenhar a seta que volta no fluxograma.', '', '', ''], ['3. Sei escrever um while com as três peças.', '', '', ''], ['4. Sei encerrar e corrigir um programa que nunca para.', '', '', ''], ['5. Meu menu volta até Sair, e o repositório tem 1 commit.', '', '', '']],
    0.6, 1.5, 12.1, [7.6, 1.5, 1.5, 1.5], { tam: 19, rowH: 0.68 });
  [['Verde: sei fazer sozinho', C.accent3], ['Amarelo: sei com ajuda', 'B78900'], ['Vermelho: ainda não sei', C.accent4]].forEach((b, i) => chip(s, b[0], 0.6 + i * 4.1, 6.05, 3.85, b[1]));
  s.addNotes('E7, 4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha. A Aula 10 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: contar as voltas', { placeholder: 'title' });
  s.addText('O laço for, contadores e totais. É a entrega da Etapa 1 do Monitor de Turno.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaListOl', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Para pensar: como o narrador faria para mostrar o placar no fim da partida?', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 4 min. Aula 10 (plano de ensino, linha LOG-A010): "Laço for, contadores e acumuladores — Etapa 1". Peça que guardem a pasta LOG inteira. A pergunta do slide abre os contadores: não responda hoje.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
