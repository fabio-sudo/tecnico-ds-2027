// Gera a apresentação da Aula 8 de LOG (LOG-A008): Aula_008/Apresentacao.pptx
// Uso: node slides_log_a008.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código e saídas lidos dos programas testados (codigo_a008.py,
// .NET 10, 22/12/2026); fluxograma real do draw.io (capturas_a008.py); telas do Terminal e do Visual Studio da Aula 7.
// As respostas da AT02, da AT03 e o código da P-07 ficam só nas anotações (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_008');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a008_slides');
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
pres.title = 'LOG — Aula 8: entrega da SA2, o classificador da P-07';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A008';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 8 — Entrega da SA2: o classificador da P-07 · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
    'FaStepForward', 'FaStop', 'FaDotCircle', 'FaTable', 'FaMedal', 'FaBatteryFull', 'FaPen', 'FaFilter', 'FaRoute', 'FaSortAmountDown', 'FaHandPointUp', 'FaLevelDownAlt', 'FaFlagCheckered', 'FaCar', 'FaGasPump', 'FaComments', 'FaUserSecret', 'FaClipboardCheck', 'FaRedo', 'FaPaperPlane'];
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

// ---------- Aula 8: utilidades ----------
const CF = (p, de = 1, ate = 999) => fs.readFileSync(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs'), 'utf8')
  .replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n').slice(de - 1, ate);
const CF7 = (p, de = 1, ate = 999) => fs.readFileSync(path.join(AULA, '..', 'Aula_007', 'Codigo_Fonte', p, 'Program.cs'), 'utf8')
  .replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n').slice(de - 1, ate);
const RODADAS = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a008_rodadas.json'), 'utf8'));
const BLD = (n) => path.join(__dirname, 'build', 'a008', n);
const OPCOES = [['1', 'Ordem trocada'], ['2', '&& no lugar de ||'], ['3', 'Faltou o igual'], ['4', 'Recusa no lugar errado'], ['5', 'Não há defeito']];

function codigoNumerado(s, linhas, primeira, x, y, w, h, tam = 12) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: VS.fundo }, line: { type: 'none' }, objectName: 'Código C# com números de linha' });
  const runs = [];
  linhas.forEach((l, k) => {
    runs.push({ text: String(primeira + k).padStart(2, ' ') + '  ', options: { color: '858585' } });
    const r = trechosCs(l);
    if (k < linhas.length - 1) r[r.length - 1].options.breakLine = true;
    runs.push(...r);
  });
  s.addText(runs, { x: x + 0.2, y: y + 0.12, w: w - 0.4, h: h - 0.24, fontFace: 'Courier New', fontSize: tam, valign: 'top', margin: 0, isTextBox: true, paraSpaceAfter: 3 });
}

function rodada(n, notas) {
  const r = RODADAS[n];
  const s = novo('ATIVIDADE', 'Revisão com jogos');
  s.addText(`Rodada ${n} de 7: qual é o defeito?`, { placeholder: 'title' });
  chip(s, '30 segundos para ler — ao sinal, todos levantam de 1 a 5 dedos', 0.6, 1.38, 7.2, C.accent5);
  codigoNumerado(s, r.linhas, 10, 0.6, 2.05, 8.2, 4.75, 13);
  cartao(s, 9.05, 1.38, 3.65, 2.75);
  txt(s, 'Digitado', { x: 9.3, y: 1.52, w: 3.2, h: 0.35, fontSize: 14, bold: true, color: C.text2 });
  txt(s, [{ text: `Bateria: ${r.bateria}`, options: { breakLine: true } }, { text: `Sinal: ${r.sinal}` }],
    { x: 9.3, y: 1.87, w: 3.2, h: 0.85, fontFace: 'Courier New', fontSize: 20, bold: true });
  txt(s, 'Apareceu', { x: 9.3, y: 2.8, w: 3.2, h: 0.35, fontSize: 14, bold: true, color: C.text2 });
  txt(s, r.tela, { x: 9.3, y: 3.15, w: 3.2, h: 0.9, fontFace: 'Courier New', fontSize: 15, bold: true, color: C.accent2 });
  cartao(s, 9.05, 4.3, 3.65, 2.5);
  OPCOES.forEach((o, i) => {
    const y = 4.42 + i * 0.46;
    selo(s, o[0], 9.25, y, 0.38, C.accent1);
    txt(s, o[1], { x: 9.78, y, w: 2.8, h: 0.38, fontSize: 14.5, valign: 'middle' });
  });
  s.addNotes(notas);
}

function quatroPerguntas(s, linhas, y, opt = {}) {
  // Regra em ordem: selo com o número da pergunta, condição e mensagem.
  linhas.forEach((l, i) => {
    const yy = y + i * (opt.passo || 1.0);
    const h = opt.h || 0.85;
    cartao(s, 0.6, yy, 12.1, h);
    if (l[0]) selo(s, l[0], 0.8, yy + (h - 0.55) / 2, 0.55, l[3]);
    txt(s, l[1], { x: opt.semNumero ? 0.95 : 1.6, y: yy, w: 6.0, h, fontSize: 18, valign: 'middle' });
    txt(s, l[2], { x: 7.7, y: yy, w: 4.85, h, fontFace: 'Courier New', fontSize: 14, bold: true, color: l[3], valign: 'middle' });
  });
}

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Devolutiva e prova (1 a 6)
  pres.addSection({ title: 'Abertura' });
  s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 8', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('A entrega da SA2: o classificador da P-07', { placeholder: 'title' });
  s.addText('Revisão com jogos, prova prática com bateria de casos e autoavaliação', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Alerta de condição da prensa P-07', { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Revisar jogando', 'Conferir e entregar', 'Fechar a SA2'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 1 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 3: 3 min. Formato definido pelo docente responsável em 22/12/2026: devolver as folhas da Aula 7 e revisar com um exemplo de jogo; prova individual com bateria de casos; conversa rápida com cada aluno; o fluxograma e o relato do defeito da Aula 7 valem como evidência; autoavaliação e recuperação. Avaliação somativa da SA2 (plano de ensino, linha LOG-A008). Não há comando novo hoje. As respostas da AT02, da AT03 e o código da P-07 ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Devolutiva', '15 min', 'As folhas da Aula 7 e como vai ser a prova', C.accent1, 'FaInbox'],
    ['Revisão', '35 min', 'Videogame, corrida e o detetive do código', C.accent3, 'FaGamepad'],
    ['Preparar', '30 min', 'Corrigir em dupla e conferir o que falta', C.accent3, 'FaClipboardCheck'],
    ['A prova', '105 min', 'Terminar, testar, explicar e entregar a P-07', C.accent2, 'FaIndustry'],
    ['Fechamento', '40 min', 'Correção, autoavaliação e a próxima SA', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 3 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.2, 1.82, 0.7, b[3]);
    txt(s, b[1], { x: x + 1.05, y: 1.82, w: 1.2, h: 0.7, fontSize: 16, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[0], { x: x + 0.2, y: 2.75, w: 1.95, h: 0.5, fontSize: 19, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.2, y: 3.35, w: 1.95, h: 1.6, fontSize: 16 });
  });
  chip(s, 'Intervalo de 15 min antes da prova (não conta na carga horária)', 2.9, 5.6, 7.5, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Blocos: E1 devolutiva (15 min); E2 revisão, AT01 e AT02 (35 min); E3 AT03 e AT04 (30 min); intervalo de 15 min; E4 prova prática, AT05 (105 min); E5 fechamento (40 min). 15 + 35 + 30 + 105 + 40 = 225 min letivos.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['A parada nos boxes', 'Visual Studio, junto', '12 min', 'FaCar', C.accent3],
    ['Detetive do código', 'Equipes, dedos', '18 min', 'FaUserSecret', C.accent1],
    ['Correção do teste de mesa', 'Dupla, no papel', '17 min', 'FaPencilAlt', C.accent3],
    ['O que falta no meu trabalho?', 'Terminal, individual', '13 min', 'FaClipboardList', C.accent1],
    ['Prova prática da SA2', 'Individual', '100 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 17, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, 'Hoje não há comando novo. Você revisa, confere o seu trabalho e entrega.', { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Quem entregar a prova antes do tempo faz a AT06 (complementar). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. No fim, cada aluno preenche a autoavaliação da SA2.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('A devolutiva da Aula 7', { placeholder: 'title' });
  codigoNumerado(s, CF7('Exemplo_BarraCompleta', 7), 7, 0.6, 1.5, 6.6, 3.65, 13);
  [['FaTrafficLight', 'O semáforo', 'A frase com mais vermelhos: vamos retomar com este programa.', C.accent2],
    ['FaTable', 'O teste de mesa', 'As linhas erradas estão marcadas. Você corrige em dupla, daqui a pouco.', C.accent1],
    ['FaBug', 'O relato do defeito', 'Está completo? Então já vale para a entrega de hoje.', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.25;
    cartao(s, 7.4, y, 5.3, 1.12);
    circuloIcone(s, b[0], 7.6, y + 0.18, 0.76, b[3]);
    txt(s, [{ text: b[1], options: { bold: true, color: C.text2, fontSize: 18, breakLine: true } }, { text: b[2] }], { x: 8.55, y, w: 4.05, h: 1.12, fontSize: 15, valign: 'middle' });
  });
  cartao(s, 0.6, 5.45, 12.1, 1.25, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Agora: ', options: { bold: true, color: C.accent2 } }, { text: 'crie a pasta LOG\\Aula08 e copie para ela os arquivos da aula. Guarde as folhas devolvidas: elas fazem parte da entrega.' }],
    { x: 0.9, y: 5.45, w: 11.5, h: 1.25, fontSize: 19, valign: 'middle' });
  s.addNotes('E1, 6 min. Comece pela frase do semáforo da Aula 7 com mais vermelhos (2 min) e use o programa do slide (Exemplo_BarraCompleta, da Aula 7): frase 1, "com energia 80, em que linha o programa para?" (no else, linha 15); frase 2, "e se a pergunta do 25 viesse primeiro, com energia 0?" (apareceria PERIGO); frase 3, teste de mesa com energia 25 (linha 7 Não, linha 11 Sim: PERIGO); frase 4, ponto de interrupção na linha 7; frase 5 fica para a AT04. Depois devolva a folha da Parte B e o relato. As linhas erradas estão marcadas sem a resposta: a correção é feita na AT03, em dupla.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('A SA2 em 7 etapas: hoje é a última', { placeholder: 'title' });
  [['Projeto no Git', 'Aula 5'], ['Tabela das condições', 'Aula 5'], ['Fluxograma', 'Aulas 6 e 7'], ['Programa das faixas', 'Aulas 6 e 7'], ['Teste de mesa', 'Aula 7'], ['Defeito da versão antiga', 'Aula 7'], ['Entregar com o histórico', 'Hoje']].forEach((e, i) => {
    const x = 0.6 + i * 1.75;
    const h7 = i === 6;
    cartao(s, x, 2.0, 1.62, 2.9, { fill: h7 ? 'FDEBD9' : C.background1, line: h7 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.46, 2.2, 0.7, h7 ? C.accent2 : C.accent3);
    txt(s, e[0], { x: x + 0.1, y: 3.1, w: 1.42, h: 1.05, fontSize: 15, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, e[1], { x: x + 0.1, y: 4.25, w: 1.42, h: 0.45, fontSize: 14, color: h7 ? C.accent2 : C.accent5, bold: h7, align: 'center' });
  });
  txt(s, 'Falta alguma etapa? A prova começa por ela. O que já está pronto não se refaz.', { x: 0.6, y: 5.5, w: 12.1, h: 0.6, fontSize: 20, bold: true, color: C.accent2, align: 'center' });
  s.addNotes('E1, 6 min com o slide 6. As 7 etapas são as da LOG-SA2, seção 13. Etapa 7: "Entregar com o histórico de commits".');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('O que vai ser conferido na entrega', { placeholder: 'title' });
  tabela(s, [['', 'O que o docente confere', 'Onde está', 'Quando você fez'],
    ['CR01', 'O programa acerta todos os casos da bateria, inclusive os limites', 'Program.cs da SA2', 'Hoje'],
    ['CR02', 'Um sensor sozinho aciona a faixa: operador certo', 'Program.cs da SA2', 'Aulas 6 e 7'],
    ['CR03', 'O fluxograma segue a ordem do código, com Sim e Não', 'SA2_Fluxograma_P07', 'Aula 7: já vale'],
    ['CR04', 'O defeito achado com o depurador: linha e causa', 'Relato do defeito', 'Aula 7: já vale'],
    ['CR05', 'Pelo menos 4 commits que dizem o que mudou', 'git log --oneline', 'Aulas 5 a 8'],
    ['CR06', 'Você explica as perguntas e a ordem delas', 'Parte C e conversa', 'Hoje']],
  0.6, 1.55, 12.1, [1.1, 6.0, 2.6, 2.4], { tam: 16, rowH: 0.62, negritoCol0: true, destaque: [1, 6] });
  txt(s, 'CR01 a CR05: atende ou não atende. CR06: quatro níveis.', { x: 0.6, y: 6.25, w: 12, h: 0.45, fontSize: 16, color: C.accent5 });
  s.addNotes('Critérios da LOG-SA2, seção 14, em linguagem de aluno. Os textos completos estão no caderno (AT05). O fluxograma e o relato da Aula 7 valem como evidência; só refaz quem não terminou. A conversão em menção depende do Regimento da unidade (PEN-04): não prometa nota.');

  // ===== E2 — Revisão (7 a 24)
  pres.addSection({ title: 'Revisão com jogos' });
  s = novo('CONTEUDO', 'Revisão com jogos');
  s.addText('A revisão em quatro ideias', { placeholder: 'title' });
  [['FaBan', 'Recuse primeiro', 'O valor que o sensor não mede não pode ser classificado.', C.accent4],
    ['FaSortAmountDown', 'Do mais grave para o mais leve', 'O programa para na primeira resposta Sim.', C.accent2],
    ['FaCodeBranch', 'Um basta: use || (OU)', 'Com && (E), os dois teriam de estar ruins ao mesmo tempo.', C.accent1],
    ['FaBullseye', 'O limite entra na faixa', 'Maior ou igual é >=. Menor ou igual é <=.', C.accent3]].forEach((b, i) => {
    const x = 0.6 + (i % 2) * 6.15;
    const y = 1.6 + Math.floor(i / 2) * 2.6;
    cartao(s, x, y, 5.95, 2.35);
    circuloIcone(s, b[0], x + 0.3, y + 0.35, 1.0, b[3]);
    txt(s, b[1], { x: x + 1.55, y: y + 0.35, w: 4.2, h: 0.75, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[2], { x: x + 1.55, y: y + 1.15, w: 4.2, h: 1.05, fontSize: 18 });
  });
  s.addNotes('E2, revisão: 5 min para os slides 7 a 11. As quatro ideias são as que a bateria da prova testa. Material Teórico, seção 2.');

  s = novo('CONTEUDO', 'Revisão com jogos');
  s.addText('O controle do videogame: a regra', { placeholder: 'title' });
  txt(s, 'O console mede a bateria e o sinal do controle, de 0 a 100. Regra fictícia:', { x: 0.6, y: 1.35, w: 12, h: 0.45, fontSize: 18 });
  quatroPerguntas(s, [['1', 'bateria ou sinal fora de 0 a 100', 'Leitura inválida: confira o controle.', C.accent4],
    ['2', 'bateria ≤ 5  OU  sinal ≤ 10', 'SEM JOGO: carregue ou chegue mais perto.', C.accent2],
    ['3', 'bateria ≤ 20  OU  sinal ≤ 40', 'ALERTA: salve o jogo.', C.accent1],
    ['', 'nenhuma das anteriores', 'PRONTO: pode jogar.', C.accent3]], 1.95, { passo: 1.0 });
  txt(s, 'Com qual trabalho de vocês esta regra se parece?', { x: 0.6, y: 6.1, w: 12.1, h: 0.6, fontSize: 20, bold: true, color: C.accent2, align: 'center' });
  s.addNotes('Resposta: a P-07. São duas leituras, uma recusa e três situações. A diferença é o sentido: no controle, o perigo é o número baixo (<=); na P-07, o número alto (>=).');

  s = novo('CONTEUDO', 'Revisão com jogos');
  s.addText('O controle do videogame: o código', { placeholder: 'title' });
  codigoNumerado(s, CF('Exemplo_ControleDoVideogame', 10), 10, 0.6, 1.5, 8.3, 4.95, 13);
  [['A recusa vem primeiro', C.accent4], ['Depois, a situação mais grave', C.accent2], ['Depois, a mais leve', C.accent1], ['Sobrou: está tudo bem', C.accent3]].forEach((b, i) => {
    const y = 1.6 + i * 1.3;
    cartao(s, 9.2, y, 3.5, 1.05);
    selo(s, i + 1, 9.4, y + 0.22, 0.6, b[1]);
    txt(s, b[0], { x: 10.2, y, w: 2.4, h: 1.05, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  });
  s.addNotes('Código real: Codigo_Fonte/Exemplo_ControleDoVideogame/Program.cs, linhas 10 a 25. Aponte uma pergunta por vez e peça à turma que diga quando o programa chega nela.');

  s = novo('CONTEUDO', 'Revisão com jogos');
  s.addText('A mesma ordem no fluxograma', { placeholder: 'title' });
  await imagem(s, BLD('controle_slide.png'), 0.6, 1.45, 7.4, 5.4, 'Fluxograma do controle do videogame, com três losangos em cascata');
  [['Um losango para cada pergunta', 'FaSitemap', C.accent1], ['A seta Não leva à próxima pergunta', 'FaArrowDown', C.accent2], ['Sim e Não escritos em todas as saídas', 'FaTag', C.accent3], ['A ordem é a mesma do código', 'FaCheckDouble', C.accent1]].forEach((b, i) => {
    const y = 1.55 + i * 1.3;
    cartao(s, 8.4, y, 4.3, 1.05);
    circuloIcone(s, b[1], 8.6, y + 0.2, 0.65, b[2]);
    txt(s, b[0], { x: 9.45, y, w: 3.1, h: 1.05, fontSize: 17, valign: 'middle' });
  });
  s.addNotes('Arquivo Atividades/drawio/Exemplo_ControleDoVideogame.drawio. Os quatro pontos do lado são os que o docente confere no fluxograma da P-07 (CR03).');

  s = novo('CONTEUDO', 'Revisão com jogos');
  s.addText('O que aparece? Diga antes de executar', { placeholder: 'title' });
  tabela(s, [['Bateria', 'Sinal', 'Qual pergunta dá o primeiro Sim?', 'O que aparece?'], ['20', '90', '', ''], ['60', '10', '', ''], ['100', '101', '', '']],
    0.6, 1.7, 12.1, [1.7, 1.7, 4.4, 4.3], { tam: 22, rowH: 0.95 });
  cartao(s, 0.6, 5.85, 12.1, 0.9, { fill: C.background2, sombra: false });
  txt(s, 'Primeiro a regra, depois a execução. É assim que se testa um programa.', { x: 0.9, y: 5.85, w: 11.5, h: 0.9, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Respostas (saídas reais): 20 e 90 = ALERTA, pergunta 3, o limite 20 entra. 60 e 10 = SEM JOGO, pergunta 2, basta o sinal. 100 e 101 = leitura inválida, pergunta 1. Execute o Exemplo_ControleDoVideogame depois de cada resposta da turma.');

  aberturaAtividade('Revisão com jogos', { n: 1, titulo: 'A parada nos boxes', formato: 'AT01 · individual, junto com o docente · 12 min', icone: 'FaLaptopCode',
    ensinado: ['Escolher a ordem das perguntas', 'Usar || quando um basta', 'Escolher entre >= e <='],
    ferramenta: ['Visual Studio', 'Projeto AT01_ParadaNosBoxes, em LOG\\Aula08'],
    esperado: ['Dois else if no lugar do comentário', 'Os 7 casos da tabela certos'],
    conduzir: 'executar com 95 e 3; votar a ordem; cada um escreve; testar, com a regra escrita antes.',
    notas: 'E2, 12 min: 2 executando com 95 e 3 (aparece SIGA NA PISTA, porque faltam as perguntas), 2 votando a ordem, 4 escrevendo e 4 testando. Erros comuns: <= também no desgaste; else if depois do else (não compila); chave faltando.' });

  s = novo('ATIVIDADE', 'Revisão com jogos');
  s.addText('A regra do jogo de corrida', { placeholder: 'title' });
  quatroPerguntas(s, [['', 'desgaste ou combustível fora de 0 a 100', 'Leitura inválida: confira o painel.', C.accent4],
    ['', 'desgaste ≥ 90  OU  combustível ≤ 5', 'BOX AGORA', C.accent2],
    ['', 'desgaste ≥ 70  OU  combustível ≤ 20', 'PREPARE A PARADA', C.accent1],
    ['', 'nos outros casos', 'SIGA NA PISTA', C.accent3]], 1.5, { passo: 0.92, h: 0.78, semNumero: true });
  cartao(s, 0.6, 5.35, 12.1, 1.4);
  circuloIcone(s, 'FaCar', 0.9, 5.65, 0.8, C.accent1);
  txt(s, [{ text: 'Já está pronto: ', options: { bold: true, color: C.accent3 } }, { text: 'as duas leituras, a recusa e o else.', options: { breakLine: true } },
    { text: 'Falta: ', options: { bold: true, color: C.accent2 } }, { text: 'os dois else if. Qual deles vem primeiro? Por quê?' }], { x: 2.0, y: 5.35, w: 10.5, h: 1.4, fontSize: 19, valign: 'middle', paraSpaceAfter: 4 });
  s.addNotes('Votação: qual vem primeiro? BOX AGORA, porque 95 de desgaste também é maior que 70: se PREPARE A PARADA viesse antes, o BOX AGORA nunca apareceria para o desgaste. Solução em Gabaritos/Codigo/AT01_ParadaNosBoxes_solucao.');

  s = novo('ATIVIDADE', 'Revisão com jogos');
  s.addText('Teste os 7 casos', { placeholder: 'title' });
  tabela(s, [['Caso', 'Desgaste', 'Combustível', 'Pela regra', 'Apareceu'], ...[[69, 21], [70, 50], [40, 20], [89, 6], [90, 50], [40, 5], [101, 50]].map((v, i) => [String(i + 1), String(v[0]), String(v[1]), '', ''])],
    0.6, 1.5, 8.2, [0.9, 1.5, 1.7, 2.05, 2.05], { tam: 18, rowH: 0.6 });
  cartao(s, 9.1, 1.5, 3.6, 4.8);
  circuloIcone(s, 'FaPencilAlt', 9.35, 1.75, 0.7, C.accent2);
  txt(s, 'Primeiro, a regra', { x: 10.2, y: 1.75, w: 2.4, h: 0.7, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Escreva o aviso certo antes de executar.', { x: 9.35, y: 2.6, w: 3.1, h: 0.9, fontSize: 17 });
  circuloIcone(s, 'FaQuestion', 9.35, 3.75, 0.7, C.accent1);
  txt(s, 'Para pensar', { x: 10.2, y: 3.75, w: 2.4, h: 0.7, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Por que o desgaste usa >= e o combustível usa <= ?', { x: 9.35, y: 4.6, w: 3.1, h: 1.4, fontSize: 17 });
  s.addNotes('Respostas (saídas reais): 1 SIGA NA PISTA; 2 PREPARE A PARADA; 3 PREPARE A PARADA; 4 PREPARE A PARADA; 5 BOX AGORA; 6 BOX AGORA; 7 leitura inválida. No desgaste o perigo é o número alto; no combustível, o número baixo.');

  aberturaAtividade('Revisão com jogos', { n: 2, titulo: 'Detetive do código', formato: 'AT02 · equipes de 4 · 18 min', icone: 'FaUserSecret',
    ensinado: ['Ler um programa procurando o defeito', 'Reconhecer quatro defeitos comuns', 'Dizer quando está certo'],
    ferramenta: ['Slides e dedos da mão', 'Placar no quadro', 'Sem computador'],
    esperado: ['Acertar pelo menos 5 das 7 rodadas', 'Apontar a linha do defeito'],
    conduzir: '30 segundos para ler; ao sinal, todos levantam os dedos juntos; uma equipe aponta a linha.',
    notas: 'E2, 18 min: 2 de regras, 7 rodadas de cerca de 1 min e meio e 5 para o bônus e o fechamento. Respostas: 1, 2, 3, 4, 5, 2, 3. O placar não vira nota.' });

  s = novo('ATIVIDADE', 'Revisão com jogos');
  s.addText('Cinco respostas possíveis', { placeholder: 'title' });
  OPCOES.forEach((o, i) => {
    const y = 1.5 + i * 0.86;
    cartao(s, 0.6, y, 6.6, 0.74);
    selo(s, o[0], 0.8, y + 0.09, 0.56, i === 4 ? C.accent3 : C.accent1);
    txt(s, ['As perguntas estão na ordem trocada', 'Tem && no lugar de ||', 'Faltou o igual (< no lugar de <=)', 'A recusa está no lugar errado', 'Não há defeito'][i], { x: 1.6, y, w: 5.4, h: 0.74, fontSize: 18, valign: 'middle' });
  });
  cartao(s, 7.5, 1.5, 5.2, 4.18, { fill: C.background1 });
  txt(s, 'A regra certa do controle', { x: 7.8, y: 1.65, w: 4.7, h: 0.5, fontSize: 19, bold: true, color: C.text2 });
  txt(s, [['1. Fora de 0 a 100', 'inválida'], ['2. bateria ≤ 5 OU sinal ≤ 10', 'SEM JOGO'], ['3. bateria ≤ 20 OU sinal ≤ 40', 'ALERTA'], ['4. Nos outros casos', 'PRONTO']].flatMap((l, k) => [{ text: l[0], options: { breakLine: true } }, { text: '    ' + l[1], options: { bold: true, color: C.accent2, breakLine: k < 3 } }]),
    { x: 7.8, y: 2.25, w: 4.7, h: 3.3, fontSize: 17, paraSpaceAfter: 3 });
  txt(s, 'Cada acerto vale 1 ponto. O bônus vale 2.', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 18, bold: true, color: C.accent5, align: 'center' });
  s.addNotes('Deixe a regra certa também no quadro, porque este slide sai da tela nas rodadas. Todos levantam os dedos ao mesmo tempo, para uma equipe não copiar a outra.');

  rodada(1, 'Rodada 1. Resposta: 1 dedo (ordem trocada). A pergunta do ALERTA (linha 14) vem antes da do SEM JOGO (linha 18): 3 é menor que 20, e o programa para ali. O certo seria SEM JOGO.');
  rodada(2, 'Rodada 2. Resposta: 2 dedos (&& no lugar de ||), linha 14. Só a bateria está ruim. A tela é igual à da rodada 1, mas a causa é outra. O certo seria SEM JOGO.');
  rodada(3, 'Rodada 3. Resposta: 3 dedos (faltou o igual), linha 18: bateria < 20 deixa o 20 de fora. O certo seria ALERTA.');
  rodada(4, 'Rodada 4. Resposta: 4 dedos (recusa no lugar errado), linha 18. O -5 já deu Sim em bateria <= 5. O certo seria leitura inválida.');
  rodada(5, 'Rodada 5. Resposta: 5 dedos (não há defeito). O sinal 10 é o limite, e o limite entra: SEM JOGO é o certo. Muitas equipes vão procurar um defeito: conferir também é saber dizer que está certo.');
  rodada(6, 'Rodada 6. Resposta: 2 dedos (&& no lugar de ||), linha 10, na recusa. Nenhum número é menor que 0 e maior que 100 ao mesmo tempo: a recusa nunca acontece. O certo seria leitura inválida. Aceite também a explicação de quem disser que a recusa não funciona, mas a resposta do jogo é 2, porque a posição dela está certa.');
  rodada(7, 'Rodada 7. Resposta: 3 dedos (faltou o igual), linha 14: sinal < 10 deixa o 10 de fora. O certo seria SEM JOGO.');

  s = novo('ATIVIDADE', 'Revisão com jogos');
  s.addText('Bônus: o mesmo sintoma, duas causas', { placeholder: 'title' });
  [['Rodada 1', 1, 'ALERTA', 'SEM JOGO'], ['Rodada 2', 2, 'SEM JOGO', 'ALERTA']].forEach((p, i) => {
    const x = 0.6 + i * 6.15;
    txt(s, p[0], { x, y: 1.4, w: 5.95, h: 0.45, fontSize: 19, bold: true, color: C.accent1 });
    codigo(s, ['// linha 14: ' + p[2], RODADAS[p[1]].linhas[4], '', '// linha 18: ' + p[3], RODADAS[p[1]].linhas[8]], x, 1.9, 5.95, 2.45, 16, 'middle');
  });
  cartao(s, 0.6, 4.65, 12.1, 2.1);
  circuloIcone(s, 'FaTrophy', 0.9, 5.15, 1.1, C.accent2);
  txt(s, [{ text: 'Com bateria 3 e sinal 80, os dois programas mostram ALERTA.', options: { breakLine: true } },
    { text: 'Escreva outra leitura em que um acerta e o outro erra.', options: { bold: true, color: C.accent2 } }], { x: 2.3, y: 4.65, w: 10.2, h: 2.1, fontSize: 22, valign: 'middle', paraSpaceAfter: 8 });
  s.addNotes('Bônus, 2 pontos, por escrito. Resposta: qualquer leitura com os DOIS ruins, por exemplo bateria 3 e sinal 5 (testado): a rodada 1 mostra ALERTA e a rodada 2 mostra SEM JOGO, que é o certo. Feche: o mesmo sintoma pode ter causas diferentes; por isso lemos o código.');

  // ===== E3 — Preparar a entrega (25 a 28)
  pres.addSection({ title: 'Preparar a entrega' });
  aberturaAtividade('Preparar a entrega', { n: 3, titulo: 'Correção do teste de mesa', formato: 'AT03 · dupla · 17 min', icone: 'FaPencilAlt',
    ensinado: ['Explicar qual pergunta decide a leitura', 'Corrigir o próprio erro'],
    ferramenta: ['A folha da Aula 7, devolvida', 'Papel e lápis, sem computador'],
    esperado: ['A folha da Aula 7 corrigida', '4 das 5 leituras novas certas', 'Dizer que sensor decidiu'],
    conduzir: '6 min na folha devolvida, 8 min nas leituras novas e 3 min de conferência.',
    notas: 'E3, 17 min. Forme as duplas com quem teve 8 linhas ou mais certas e quem teve menos. Quem acertou explica; o dono da folha corrige. É a recuperação contínua da SA2 (LOG-SA2, seção 18). Anote quem ainda erra.' });

  s = novo('ATIVIDADE', 'Preparar a entrega');
  s.addText('Cinco leituras novas da P-07', { placeholder: 'title' });
  tabela(s, [['', 'Temperatura', 'Vibração', 'Inválida?', 'CRÍTICO?', 'ATENÇÃO?', 'Faixa', 'Que sensor decidiu?'],
    ['D1', '70,0', '6,9', '', '', '', '', ''], ['D2', '84,9', '11,0', '', '', '', '', ''], ['D3', '0,0', '0,1', '', '', '', '', ''], ['D4', '150,1', '3,0', '', '', '', '', ''], ['D5', '69,9', '10,9', '', '', '', '', '']],
  0.6, 1.5, 12.1, [0.7, 1.6, 1.4, 1.4, 1.4, 1.5, 1.6, 2.5], { tam: 17, rowH: 0.66, negritoCol0: true });
  cartao(s, 0.6, 5.75, 12.1, 1.0, { fill: C.background1 });
  txt(s, 'Um de cada vez, em voz alta: “Inválida? Não. CRÍTICO? ...”. Depois do primeiro Sim, escreva —.', { x: 0.9, y: 5.75, w: 11.6, h: 1.0, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Respostas: D1 Não, Não, Sim: ATENÇÃO (temperatura, no limite). D2 Não, Sim: CRÍTICO (vibração, no limite). D3 Não, Não, Não: NORMAL (0 é válido). D4 Sim: inválida (temperatura). D5 Não, Não, Sim: ATENÇÃO (vibração). Demore na D2: 84,9 está abaixo de 85, mas 11,0 sozinho já é CRÍTICO.');

  aberturaAtividade('Preparar a entrega', { n: 4, titulo: 'O que falta no meu trabalho?', formato: 'AT04 · individual · 13 min', icone: 'FaTerminal',
    ensinado: ['Conferir o trabalho antes de entregar', 'Ler o git status e o git log'],
    ferramenta: ['Terminal', 'draw.io e Visual Studio', 'O seu repositório da SA1'],
    esperado: ['A lista preenchida: é o seu plano para a prova', 'Nada mudado no repositório'],
    conduzir: 'fazer junto os dois comandos; depois, cada um confere a sua lista.',
    notas: 'E3, 13 min. Anote quem ainda não tem as três faixas no programa: esse aluno começa a prova com a AT07. Repositório com problema: não apague histórico; decida com o aluno o próximo commit.' });

  s = novo('ATIVIDADE', 'Preparar a entrega');
  s.addText('Confira, sem mudar nada', { placeholder: 'title' });
  [['As três faixas', 'Execute 72,0 e 3,0', 'FaIndustry'], ['A recusa', 'Execute 200 e 3,0', 'FaBan'], ['O fluxograma', 'Três losangos, na ordem do código', 'FaSitemap'],
    ['O relato do defeito', 'A folha da Aula 7, completa', 'FaBug'], ['Tudo gravado', 'git status', 'FaSave'], ['O histórico', 'git log --oneline', 'FaHistory']].forEach((b, i) => {
    const x = 0.6 + (i % 3) * 4.1;
    const y = 1.5 + Math.floor(i / 3) * 1.95;
    cartao(s, x, y, 3.85, 1.75);
    circuloIcone(s, b[2], x + 0.25, y + 0.4, 0.9, i > 3 ? C.accent1 : C.accent3);
    txt(s, b[0], { x: x + 1.4, y: y + 0.25, w: 2.35, h: 0.5, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: x + 1.4, y: y + 0.78, w: 2.35, h: 0.8, fontSize: 16, fontFace: i > 3 ? 'Courier New' : 'Calibri' });
  });
  cartao(s, 0.6, 5.55, 12.1, 1.2, { fill: C.background1 });
  txt(s, [{ text: 'Escreva o que falta. ', options: { bold: true, color: C.accent2 } }, { text: 'Você termina na prova, depois do intervalo. Não apague commits antigos: em caso de dúvida, chame o docente.' }],
    { x: 0.9, y: 5.55, w: 11.6, h: 1.2, fontSize: 18, valign: 'middle' });
  s.addNotes('Quem terminou a Aula 7 vê: 72,0 e 3,0 = ATENÇÃO; 200 e 3,0 = leitura inválida; working tree clean; 8 commits. Este slide fica na tela durante o intervalo.');

  // ===== E4 — Prova (29 a 37)
  pres.addSection({ title: 'Prova prática da SA2' });
  aberturaAtividade('Prova prática da SA2', { n: 5, titulo: 'Prova prática da SA2', formato: 'AT05 · individual · 100 min', icone: 'FaIndustry',
    avaliacao: true, ensinado: ['Classificar a leitura da P-07', 'Combinar os dois sensores', 'Explicar a ordem das perguntas', 'Gravar o trabalho no Git'],
    ferramenta: ['O seu repositório', 'Visual Studio, draw.io e Terminal', 'Caderno, material teórico e guias'],
    esperado: ['O programa certo em todos os casos', 'A explicação da ordem das perguntas', 'O commit “Versão entregue da SA2”'],
    conduzir: 'ler as partes e as regras (5 min); depois, bateria e conversa com cada aluno, cerca de 4 min.',
    notas: 'E4: 5 min de orientação (slides 29 a 35) e 100 min de prova. Comece a rota por quem já tinha tudo pronto na AT04. Bateria, lista de verificação e rubrica: Avaliacao/Criterios_e_Instrumentos_Aula_008.md. Rota e conversa: Guia do Docente, seção 3, E4.' });

  s = novo('ATIVIDADE', 'Prova prática da SA2');
  s.addText('A prova em quatro partes', { placeholder: 'title' });
  [['A', 'Termine', 'O que falta no programa, no fluxograma e no relato', '45 min', C.accent1], ['B', 'Teste', '8 casos: primeiro a regra, depois a execução', '20 min', C.accent3], ['C', 'Explique', 'As perguntas do programa e a ordem delas', '20 min', C.accent2], ['D', 'Entregue', 'Seu nome no código e o último commit', '15 min', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 3.07;
    cartao(s, x, 1.5, 2.88, 3.0);
    selo(s, b[0], x + 0.2, 1.7, 0.75, b[4]);
    txt(s, b[3], { x: x + 1.1, y: 1.7, w: 1.65, h: 0.75, fontSize: 17, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, b[1], { x: x + 0.2, y: 2.65, w: 2.5, h: 0.5, fontSize: 21, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.2, y: 3.2, w: 2.5, h: 1.2, fontSize: 17 });
  });
  cartao(s, 0.6, 4.8, 5.95, 1.95);
  txt(s, 'Pode consultar', { x: 0.9, y: 4.92, w: 5.4, h: 0.45, fontSize: 18, bold: true, color: C.accent3 });
  txt(s, 'O seu repositório, o caderno, o material teórico, os exemplos e os guias.', { x: 0.9, y: 5.4, w: 5.4, h: 1.2, fontSize: 17 });
  cartao(s, 6.75, 4.8, 5.95, 1.95);
  txt(s, 'Não pode', { x: 7.05, y: 4.92, w: 5.4, h: 0.45, fontSize: 18, bold: true, color: C.accent4 });
  txt(s, 'Consultar colegas, conversar por mensagem ou pedir o código a um assistente de inteligência artificial.', { x: 7.05, y: 5.4, w: 5.4, h: 1.2, fontSize: 17 });
  s.addNotes('Diga: o que está pronto não se refaz; vale o que está no último commit. Se um caso falhar na conferência, o aluno pode corrigir e chamar de novo até o fim do tempo. Escreva os tempos no quadro.');

  s = novo('ATIVIDADE', 'Prova prática da SA2');
  s.addText('A regra da prensa P-07', { placeholder: 'title' });
  quatroPerguntas(s, [['1', 'temperatura fora de 0 a 150 °C  OU\nvibração fora de 0 a 50 mm/s', 'Leitura inválida: confira o sensor.', C.accent4],
    ['2', 'temperatura ≥ 85 °C  OU  vibração ≥ 11 mm/s', 'Faixa: CRÍTICO', C.accent2],
    ['3', 'temperatura ≥ 70 °C  OU  vibração ≥ 7 mm/s', 'Faixa: ATENÇÃO', C.accent1],
    ['', 'nos outros casos', 'Faixa: NORMAL', C.accent3]], 1.6, { passo: 1.1, h: 0.95 });
  txt(s, 'Limites didáticos, criados para a aula. Não são norma técnica.', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 16, color: C.accent5, italic: true });
  s.addNotes('A regra está no caderno, com a mesma ordem. Os limites são didáticos (LOG-SA2, seção 17); a faixa do sensor é a ficha fictícia da Aula 7. O código não aparece nos slides: a solução está em Gabaritos/Codigo/SA2_AlertaP07_entrega.');

  s = novo('ATIVIDADE', 'Prova prática da SA2');
  s.addText('Parte B: teste antes de entregar', { placeholder: 'title' });
  tabela(s, [['Caso', 'Temperatura', 'Vibração', 'Pela regra', 'Apareceu', 'Confere?'], ...[['30,0', '1,5'], ['69,5', '6,5'], ['70,0', '4,0'], ['50,0', '7,0'], ['85,0', '5,0'], ['58,0', '11,0'], ['-1,0', '3,0'], ['90,0', '51,0']].map((v, i) => ['P' + (i + 1), v[0], v[1], '', '', ''])],
    0.6, 1.5, 8.6, [0.9, 1.7, 1.4, 1.7, 1.7, 1.2], { tam: 17, rowH: 0.55, negritoCol0: true });
  [['Escreva pela regra', 'Antes de executar.', C.accent1], ['Execute e compare', 'Digite com vírgula.', C.accent3], ['Não conferiu?', 'Corrija e execute todos de novo.', C.accent2]].forEach((b, i) => {
    const y = 1.5 + i * 1.7;
    cartao(s, 9.45, y, 3.25, 1.5);
    selo(s, i + 1, 9.62, y + 0.2, 0.55, b[2]);
    txt(s, b[0], { x: 10.3, y: y + 0.15, w: 2.3, h: 0.65, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 9.65, y: y + 0.85, w: 2.95, h: 0.6, fontSize: 15 });
  });
  s.addNotes('Respostas (saídas reais): P1 e P2 NORMAL; P3 e P4 ATENÇÃO; P5 e P6 CRÍTICO; P7 e P8 inválida. O docente aplica outra bateria, com 12 casos, que não está neste material do aluno (Critérios, seção 2).');

  s = novo('ATIVIDADE', 'Prova prática da SA2');
  s.addText('Parte C: explique o seu programa', { placeholder: 'title' });
  [['Separe a regra', 'Que perguntas o programa faz, em ordem? Quantas comparações tem cada uma?', 'FaListOl', C.accent1],
    ['A ordem', 'Com 90,0 °C e 12,5 mm/s, o que apareceria se a ATENÇÃO viesse primeiro? Por que isso é um problema na fábrica?', 'FaSortAmountDown', C.accent2],
    ['A recusa', 'Por que a leitura inválida é a primeira pergunta? Use o caso P8.', 'FaBan', C.accent4]].forEach((b, i) => {
    const y = 1.5 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.22);
    circuloIcone(s, b[2], 0.85, y + 0.2, 0.82, b[3]);
    txt(s, b[0], { x: 1.95, y, w: 2.4, h: 1.22, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 4.4, y, w: 8.1, h: 1.22, fontSize: 18, valign: 'middle' });
  });
  cartao(s, 0.6, 5.8, 12.1, 0.95);
  circuloIcone(s, 'FaComments', 0.85, 5.92, 0.7, C.accent3);
  txt(s, 'O docente vai conversar com você sobre estas respostas. O texto e a conversa contam juntos.', { x: 1.95, y: 5.8, w: 10.6, h: 0.95, fontSize: 18, valign: 'middle' });
  s.addNotes('Evidência do CR06 (LOG-CS02). Respostas: (1) três perguntas: inválida com 4 comparações, CRÍTICO com 2 e ATENÇÃO com 2. (2) Apareceria ATENÇÃO: o programa para no primeiro Sim, e o operador trataria um estado crítico como atenção. (3) Sem a recusa primeiro, P8 daria CRÍTICO: um alarme com um valor que o sensor não mede. Na conversa: em que lugar entraria uma faixa PARADA IMEDIATA, a partir de 95 °C? Depois da recusa e antes do CRÍTICO.');

  s = novo('ATIVIDADE', 'Prova prática da SA2');
  s.addText('Parte D: entregue', { placeholder: 'title' });
  terminal(s, ['> git status', '> git add .', '> git commit -m "Versão entregue da SA2"', '> git log --oneline', '> git status', 'On branch master', 'nothing to commit, working tree clean'], 0.6, 1.5, 7.3, 3.5, 17);
  [['Seu nome', 'Uma linha de comentário no topo do Program.cs', C.accent1], ['Salve e execute', 'Ctrl + S e o caso P5, pela última vez', C.accent3], ['Grave', 'O commit “Versão entregue da SA2”', C.accent2], ['Confira', 'working tree clean, e chame o docente', C.accent1]].forEach((b, i) => {
    const y = 1.5 + i * 1.32;
    cartao(s, 8.2, y, 4.5, 1.15);
    selo(s, i + 1, 8.4, y + 0.27, 0.6, b[2]);
    txt(s, [{ text: b[0], options: { bold: true, color: C.text2, breakLine: true } }, { text: b[1], options: { fontSize: 15 } }], { x: 9.2, y, w: 3.4, h: 1.15, fontSize: 17, valign: 'middle' });
  });
  cartao(s, 0.6, 5.3, 7.3, 1.33);
  txt(s, 'O que não foi gravado com commit não faz parte da entrega.', { x: 0.9, y: 5.3, w: 6.8, h: 1.33, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Saída real do último git status (codigo_a008.py, Git 2.51.2). Quem fez todas as etapas chega a 9 commits. O CR05 pede pelo menos 4 com mensagens que descrevem a mudança.');

  s = novo('ATIVIDADE', 'Prova prática da SA2');
  s.addText('Quando cada critério é atendido', { placeholder: 'title' });
  tabela(s, [['', 'Atende quando...'],
    ['CR01', 'Classifica corretamente todos os casos da bateria, inclusive os limites 70 °C, 85 °C, 7 mm/s e 11 mm/s.'],
    ['CR02', 'Combina as condições de temperatura e vibração com o operador lógico adequado.'],
    ['CR03', 'O fluxograma usa o símbolo de decisão com saídas rotuladas e corresponde à ordem dos testes no código.'],
    ['CR04', 'Usa ponto de interrupção e inspeção de variáveis para localizar o defeito e registra a linha e a causa.'],
    ['CR05', 'O repositório local tem pelo menos quatro commits cujas mensagens descrevem a mudança feita.'],
    ['CR06', 'Decompõe a regra em condições e justifica a ordem dos testes (4 níveis).']],
  0.6, 1.5, 12.1, [1.1, 11.0], { tam: 17, rowH: 0.7, negritoCol0: true });
  s.addNotes('Critérios da LOG-SA2, seção 14. O docente registra atende ou não atende em CR01 a CR05 e o nível em CR06. Tire as dúvidas agora, antes de começar.');

  s = novo('CONTEUDO', 'Prova prática da SA2');
  s.addText('Prova em andamento', { placeholder: 'title' });
  [['A', 'Termine', '45 min', C.accent1], ['B', 'Teste', '20 min', C.accent3], ['C', 'Explique', '20 min', C.accent2], ['D', 'Entregue', '15 min', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 3.07;
    cartao(s, x, 1.6, 2.88, 2.3);
    selo(s, b[0], x + 0.25, 1.85, 0.9, b[3]);
    txt(s, b[2], { x: x + 1.3, y: 1.85, w: 1.5, h: 0.9, fontSize: 21, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[1], { x: x + 0.25, y: 2.95, w: 2.4, h: 0.7, fontSize: 24, bold: true, color: C.text2 });
  });
  txt(s, lista(['Trabalho individual. Dúvida sobre o enunciado: levante a mão.', 'Digite as leituras com vírgula: 84,9.', 'Terminou o programa? Chame o docente para a bateria e a conversa.', 'Terminou tudo? Faça a AT06, sem mexer no repositório.']),
    { x: 0.9, y: 4.3, w: 11.6, h: 2.4, fontSize: 21, paraSpaceAfter: 10 });
  s.addNotes('Fica na tela durante os 100 min. Avise a turma a cada troca de parte. Rota: 0 a 10 min, indicar a AT07; 10 a 45, quem já tinha tudo pronto; 45 a 85, os demais; 85 a 100, só entregas e recontagem.');

  s = novo('ATIVIDADE', 'Prova prática da SA2');
  s.addText('Terminou antes? A parada diz o que fazer', { placeholder: 'title' });
  txt(s, 'O piloto quer saber o que fazer nos boxes. Troque a pergunta do BOX AGORA por três:', { x: 0.6, y: 1.4, w: 12.1, h: 0.5, fontSize: 19 });
  [['Os dois estão ruins', 'BOX AGORA: trocar os pneus e abastecer', 'FaTools', C.accent2], ['Só o desgaste está ruim', 'BOX AGORA: trocar os pneus', 'FaCar', C.accent1], ['Só o combustível está ruim', 'BOX AGORA: abastecer', 'FaGasPump', C.accent3]].forEach((b, i) => {
    const y = 2.1 + i * 1.15;
    cartao(s, 0.6, y, 12.1, 0.98);
    circuloIcone(s, b[2], 0.85, y + 0.14, 0.7, b[3]);
    txt(s, b[0], { x: 1.8, y, w: 4.4, h: 0.98, fontSize: 19, valign: 'middle' });
    txt(s, b[1], { x: 6.2, y, w: 6.3, h: 0.98, fontFace: 'Courier New', fontSize: 16, bold: true, color: b[3], valign: 'middle' });
  });
  cartao(s, 0.6, 5.75, 12.1, 1.0);
  txt(s, [{ text: 'Projeto novo: ', options: { bold: true, color: C.accent2 } }, { text: 'AT06_ParadaComMotivo, em LOG\\Aula08. Qual das três perguntas precisa vir primeiro?' }], { x: 0.9, y: 5.75, w: 11.6, h: 1.0, fontSize: 18, valign: 'middle' });
  s.addNotes('AT06, complementar, 15 min. A pergunta com && é a mais restrita: vem primeiro. Se ficar por último, 95 e 3 mostra só "trocar os pneus" (teste real), e o piloto não abastece. Solução: Gabaritos/Codigo/AT06_ParadaComMotivo_solucao.');

  // ===== E5 — Fechamento (38 a 44)
  pres.addSection({ title: 'Fechamento da SA2' });
  s = novo('CONTEUDO', 'Fechamento da SA2');
  s.addText('Fim da prova: o que fica com o docente', { placeholder: 'title' });
  [['FaFileAlt', 'As folhas das Partes B e C', 'Com o seu nome.', C.accent1], ['FaBug', 'O relato do defeito', 'Se você fez hoje, ou a folha da Aula 7.', C.accent2], ['FaFolder', 'O repositório', 'A pasta SA1_FechamentoTurno inteira, se o docente ainda não conferiu.', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.6, 3.85, 3.5);
    circuloIcone(s, b[0], x + 1.42, 1.9, 1.0, b[3]);
    txt(s, b[1], { x: x + 0.25, y: 3.05, w: 3.35, h: 0.7, fontSize: 19, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.3, y: 3.8, w: 3.25, h: 1.2, fontSize: 17, align: 'center' });
  });
  txt(s, 'Guarde a sua cópia da pasta LOG: as próximas aulas continuam dela.', { x: 0.6, y: 5.6, w: 12.1, h: 0.6, fontSize: 20, bold: true, color: C.accent2, align: 'center' });
  s.addNotes('E5, 5 min. A cópia da pasta inclui a pasta oculta .git: copie a pasta inteira, não só os arquivos visíveis. Aplique a bateria depois da aula a quem não foi conferido.');

  s = novo('CONTEUDO', 'Fechamento da SA2');
  s.addText('Correção: a turma dita, o programa responde', { placeholder: 'title' });
  [['1', 'Escolha um caso da Parte B', C.accent1], ['2', 'Diga qual pergunta dá o primeiro Sim', C.accent2], ['3', 'Diga a faixa', C.accent1], ['4', 'O docente executa: confere?', C.accent3]].forEach((b, i) => {
    const y = 1.55 + i * 1.25;
    cartao(s, 0.6, y, 6.4, 1.05);
    selo(s, b[0], 0.85, y + 0.2, 0.65, b[2]);
    txt(s, b[1], { x: 1.8, y, w: 5.0, h: 1.05, fontSize: 19, valign: 'middle' });
  });
  consoleTela(s, ['='.repeat(46), '  METALÚRGICA HORIZONTE', '  Alerta de condição - Prensa P-07', '='.repeat(46), 'Temperatura do óleo (°C):'], 7.4, 1.55, 5.3, 2.4, 12);
  txt(s, 'Não corrija a sua folha: ela já é a evidência da prova.', { x: 7.4, y: 4.4, w: 5.3, h: 1.0, fontSize: 18, color: C.accent5, italic: true });
  s.addNotes('E5, 12 min com o próximo slide. Use Gabaritos/Codigo/SA2_AlertaP07_entrega. As folhas já foram recolhidas; se algum aluno ainda estiver com a dele, peça que não altere. Casos que valem a pena: P2, P3, P6 e P8. A tela mostra o começo real da execução, antes de digitar.');

  s = novo('CONTEUDO', 'Fechamento da SA2');
  s.addText('Dois defeitos, a mesma tela', { placeholder: 'title' });
  [['Programa X', 'As perguntas do CRÍTICO e da ATENÇÃO estão trocadas', 'FaRandom', C.accent2], ['Programa Y', 'A pergunta do CRÍTICO usa && no lugar de ||', 'FaCodeBranch', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.55, 5.95, 2.5);
    circuloIcone(s, b[2], x + 0.3, 1.85, 0.9, b[3]);
    txt(s, b[0], { x: x + 1.45, y: 1.85, w: 4.2, h: 0.9, fontSize: 22, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[1], { x: x + 0.3, y: 2.9, w: 5.4, h: 1.0, fontSize: 19 });
  });
  cartao(s, 0.6, 4.35, 12.1, 2.35, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Com 85,0 °C e 3,0 mm/s, os dois mostram ATENÇÃO.', options: { breakLine: true } }, { text: 'Que leitura mostra a diferença entre eles?', options: { bold: true, color: C.accent2, breakLine: true } }, { text: 'Lembre do bônus do jogo: o que acontece quando os dois sensores estão ruins?', options: { fontSize: 18, color: C.accent5 } }],
    { x: 0.9, y: 4.35, w: 11.5, h: 2.35, fontSize: 23, valign: 'middle', paraSpaceAfter: 8 });
  s.addNotes('Faça ao vivo e desfaça com Ctrl + Z, sem salvar. Resposta: uma leitura com os dois sensores críticos, como 90,0 e 12,5. No programa X (ordem trocada) aparece ATENÇÃO; no Y (&&) aparece CRÍTICO (testes reais). Ligue com o bônus da AT02. Ideia final: testar mostra que há um defeito; ler o código mostra qual é.');

  s = novo('CONTEUDO', 'Fechamento da SA2');
  s.addText('Autoavaliação da SA2', { placeholder: 'title' });
  circuloIcone(s, 'FaUserCheck', 0.8, 1.6, 1.3, C.accent1);
  txt(s, '10 minutos, individual, no papel. Não vale nota.', { x: 2.4, y: 1.6, w: 10, h: 1.3, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  [['O que eu sei fazer', 'Sozinho, com ajuda ou ainda não', 'FaCheckCircle', C.accent3], ['Como eu pensei', 'Separei a regra? Testei pela regra? Procurei a causa?', 'FaLightbulb', C.accent2], ['Para pensar', 'O mais difícil, um defeito seu e o que mudar', 'FaPen', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 3.3, 3.85, 2.6);
    circuloIcone(s, b[2], x + 0.25, 3.55, 0.8, b[3]);
    txt(s, b[0], { x: x + 1.2, y: 3.55, w: 2.5, h: 0.8, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: x + 0.25, y: 4.55, w: 3.4, h: 1.2, fontSize: 17 });
  });
  txt(s, 'Responda com sinceridade: o docente usa a folha para ajudar você na Aula 9.', { x: 0.6, y: 6.2, w: 12.1, h: 0.5, fontSize: 18, italic: true, color: C.accent5, align: 'center' });
  s.addNotes('E5, 12 min com a entrega das folhas. Atividades/Autoavaliacao_SA2.pdf (MSEP p. 129). Não entra no resultado da SA2. Depois da aula, compare com o registro.');

  s = novo('CONTEUDO', 'Fechamento da SA2');
  s.addText('A SA2 em quatro aulas', { placeholder: 'title' });
  [['5', 'Gravar versões', 'git add, git commit e a tabela das condições', C.accent1], ['6', 'Decidir', 'if, else, || e o losango no fluxograma', C.accent3], ['7', 'Decidir em ordem', 'else if, a recusa, o teste de mesa e o depurador', C.accent3], ['8', 'Entregar', 'Testar com uma bateria, explicar e entregar', C.accent2]].forEach((b, i) => {
    const y = 1.5 + i * 1.12;
    cartao(s, 0.6, y, 12.1, 0.96);
    chip(s, 'Aula ' + b[0], 0.85, y + 0.27, 1.2, b[3]);
    txt(s, b[1], { x: 2.35, y, w: 3.4, h: 0.96, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[2], { x: 5.8, y, w: 6.7, h: 0.96, fontSize: 18, valign: 'middle' });
  });
  txt(s, 'Agora o seu programa toma decisões, e você sabe provar que elas estão certas.', { x: 0.6, y: 6.1, w: 12.1, h: 0.6, fontSize: 20, bold: true, color: C.accent2, align: 'center' });
  s.addNotes('E5, 6 min com o próximo slide. Peça a dois alunos que digam o que fazem hoje que não faziam na Aula 5.');

  s = novo('CONTEUDO', 'Fechamento da SA2');
  s.addText('A devolutiva e a recuperação', { placeholder: 'title' });
  [['FaInbox', 'Na Aula 9', 'Você recebe a lista dos critérios, com um comentário: um ponto forte e o que melhorar.', C.accent1],
    ['FaRedo', 'Se faltar algum critério', 'Um caso novo, o compressor de ar, só com as partes que você precisa refazer.', C.accent2],
    ['FaHandsHelping', 'Antes de refazer', 'Um roteiro de estudo e um atendimento com o docente.', C.accent3]].forEach((b, i) => {
    const y = 1.55 + i * 1.6;
    cartao(s, 0.6, y, 12.1, 1.38);
    circuloIcone(s, b[0], 0.9, y + 0.24, 0.9, b[3]);
    txt(s, b[1], { x: 2.1, y, w: 3.4, h: 1.38, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[2], { x: 5.6, y, w: 6.9, h: 1.38, fontSize: 19, valign: 'middle' });
  });
  s.addNotes('A data e a forma da recuperação seguem o Regimento da unidade e o calendário da escola (PEN-04): não prometa um dia. Material: Avaliacao/Recuperacao_SA2_Compressor.md, entregue só a quem precisa (LOG-SA2, seção 18; MSEP p. 157-158).');

  s = novo('ESCURO', 'Fechamento da SA2');
  s.addText('Próxima aula: o Monitor de Turno', { placeholder: 'title' });
  s.addText('Começa a SA3. O programa vai repetir uma tarefa até você mandar parar.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaRedo', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Para pensar: num jogo, o que se repete até a partida acabar?', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E5, 5 min. Aula 9 (plano de ensino, linha LOG-A009): "Projeto Monitor de Turno: planejamento e laço while". Peça que guardem a pasta LOG como foi combinado.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
