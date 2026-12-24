// Gera a apresentação da Aula 13 de LOG (LOG-A013): Aula_013/Apresentacao.pptx
// Uso: node slides_log_a013.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código e saídas lidos dos programas testados (codigo_a013.py,
// .NET 10, 23/12/2026); fluxogramas reais do draw.io (capturas_a013.py); tela do Visual Studio (telas_a013.py).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_013');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a013_slides');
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
pres.title = 'LOG — Aula 13: lendo o arquivo do coletor';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A013';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 13 — Lendo o arquivo do coletor (CSV) · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
    'FaStepForward', 'FaStop', 'FaDotCircle', 'FaTable', 'FaMedal', 'FaBatteryFull', 'FaPen', 'FaFilter', 'FaRoute', 'FaSortAmountDown', 'FaHandPointUp', 'FaLevelDownAlt', 'FaFlagCheckered', 'FaCar', 'FaGasPump', 'FaComments', 'FaUserSecret', 'FaClipboardCheck', 'FaRedo', 'FaPaperPlane', 'FaTshirt', 'FaInfinity', 'FaSyncAlt', 'FaColumns', 'FaStickyNote', 'FaRoad', 'FaStopCircle', 'FaKey', 'FaUser', 'FaHandRock', 'FaPlusCircle', 'FaMinusCircle', 'FaCrown', 'FaBullhorn', 'FaWalking', 'FaSnowboarding', 'FaChartBar', 'FaEraser', 'FaFileCsv', 'FaFileExcel', 'FaCut', 'FaGlobeAmericas', 'FaDownload', 'FaShieldAlt', 'FaBalanceScale', 'FaTrashAlt', 'FaPuzzlePiece', 'FaUserShield', 'FaDatabase', 'FaTicketAlt', 'FaHeadset', 'FaSuitcase'];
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
  const re = /(\/\/.*$)|(\$?"[^"]*"?|'[^']*')|\b(int|double|string|const|bool|true|false|new|using)\b|\b(Console|Convert|File|CultureInfo|JsonConvert)\b|\b(WriteLine|Write|ReadLine|ToInt32|ToDouble|ReadAllLines|Exists|Split|SerializeObject)\b|\b(\d+(?:\.\d+)?)\b|\b(if|else|while|for)\b|\b([a-z][A-Za-z0-9]*)\b/g;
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

// ---------- Aula 13: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a013', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a013_telas', n);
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

const GABC = (p) => semTopo(ler(path.join(AULA, 'Material_do_Docente', 'Gabaritos', 'Codigo', p, 'Program.cs')));
const DOCC = (p) => semTopo(ler(path.join(AULA, 'Material_do_Docente', p, 'Program.cs')));
const CSVA = (...p) => ler(path.join(AULA, 'Codigo_Fonte', ...p));
const semNota = (l) => l.replace(/\s+\/\/.*$/, '');

// O conteúdo de um arquivo de texto: folha branca, número da linha (laranja) e o texto da linha.
function arquivoTexto(s, nome, linhas, x, y, w, hLinha, o = {}) {
  const tam = o.tam || 18, topo = 0.48;
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h: topo + linhas.length * hLinha + 0.12, fill: { color: 'FFFFFF' }, line: { color: C.accent5, width: 1.25 }, objectName: 'Arquivo ' + nome });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h: topo, fill: { color: C.accent5 }, line: { type: 'none' }, objectName: 'Nome do arquivo' });
  txt(s, nome, { x: x + 0.2, y, w: w - 0.4, h: topo, fontSize: 15, bold: true, color: C.background1, valign: 'middle' });
  linhas.forEach((l, i) => {
    const yy = y + topo + 0.06 + i * hLinha;
    if ((o.realce || []).includes(i)) s.addShape(pres.shapes.RECTANGLE, { x: x + 0.05, y: yy, w: w - 0.1, h: hLinha, fill: { color: LAR }, line: { type: 'none' }, objectName: 'Linha em destaque' });
    if (o.numeros !== false) txt(s, String(i), { x: x + 0.12, y: yy, w: 0.4, h: hLinha, fontSize: tam - 1, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
    txt(s, l, { x: x + (o.numeros === false ? 0.25 : 0.68), y: yy, w: w - (o.numeros === false ? 0.4 : 0.8), h: hLinha, fontFace: 'Courier New', fontSize: tam, bold: i === 0, color: i === 0 ? C.accent5 : C.text1, valign: 'middle' });
  });
}

// Animação "Aparecer", uma por clique, nas formas com estes nomes (o pptxgenjs não cria animações).
async function aparecerAoClicar(arquivo, nSlide, nomes) {
  const JSZip = require('jszip');
  const zip = await JSZip.loadAsync(fs.readFileSync(arquivo));
  const parteXml = `ppt/slides/slide${nSlide}.xml`;
  let xml = await zip.file(parteXml).async('string');
  const ids = nomes.map((n) => { const m = xml.match(new RegExp(`<p:cNvPr id="(\\d+)" name="${n}"`)); if (!m) throw new Error('Forma não encontrada: ' + n); return m[1]; });
  let k = 2;
  const passo = (id) => `<p:par><p:cTn id="${++k}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="${++k}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="${++k}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="${++k}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="${id}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>`;
  const cond = (evt) => `<p:cond evt="${evt}" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>`;
  const timing = `<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>${ids.map(passo).join('')}</p:childTnLst></p:cTn><p:prevCondLst>${cond('onPrev')}</p:prevCondLst><p:nextCondLst>${cond('onNext')}</p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>${ids.map((i) => `<p:bldP spid="${i}" grpId="0" animBg="1"/>`).join('')}</p:bldLst></p:timing>`;
  if (!xml.includes('</p:clrMapOvr>')) throw new Error('Slide sem clrMapOvr');
  xml = xml.replace('</p:clrMapOvr>', '</p:clrMapOvr>' + timing);
  zip.file(parteXml, xml);
  Object.keys(zip.files).filter((n) => zip.files[n].dir).forEach((n) => delete zip.files[n]);   // sem entradas de pasta
  fs.writeFileSync(arquivo, await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
}

// O fluxograma do Exemplo_LerPassos.drawio, desenhado no slide para a letra ficar legível no projetor.
function caminhoDoArquivo(s) {
  const c1 = 2.25, c2 = 6.35, S = pres.shapes;
  const no = (forma, t, cx, cy, w, h, fundo, linha) => s.addText(t, { shape: forma, x: cx - w / 2, y: cy - h / 2, w, h, fill: { color: fundo }, line: { color: linha, width: 1.25 }, fontSize: 14, color: C.text1, align: 'center', valign: 'middle', margin: 0, objectName: 'Fluxograma: ' + t });
  const reta = (x1, y1, x2, y2, ponta) => s.addShape(S.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), flipH: x2 < x1, flipV: y2 < y1, line: { color: C.accent5, width: 1.75, endArrowType: ponta ? 'triangle' : 'none' }, objectName: 'Seta do fluxograma' });
  const rot = (t, x, y) => txt(s, t, { x, y, w: 0.55, h: 0.28, fontSize: 14, bold: true, color: C.accent2, valign: 'middle' });
  const V = ['DDF0DF', C.accent3], P = ['DCE8F8', C.accent1], D = [LAR, C.accent2], E = ['FFF2C9', 'B78900'];
  no(S.FLOWCHART_TERMINATOR || S.ROUNDED_RECTANGLE, 'Início', c1, 1.55, 1.5, 0.4, ...V);
  no(S.DIAMOND, 'O arquivo existe?', c1, 2.45, 3.3, 0.95, ...D);
  no(S.PARALLELOGRAM, 'Mostrar: não encontrado', c2, 2.45, 3.3, 0.5, ...E);
  no(S.RECTANGLE, 'Ler todas as linhas.  i = 1', c1, 3.37, 3.0, 0.46, ...P);
  no(S.DIAMOND, 'i < quantidade\nde linhas?', c1, 4.5, 3.3, 1.05, ...D);
  no(S.PARALLELOGRAM, 'Mostrar a tabela', c1, 5.6, 2.6, 0.46, ...E);
  no(S.FLOWCHART_TERMINATOR || S.ROUNDED_RECTANGLE, 'Fim', c1, 6.6, 1.5, 0.4, ...V);
  const L = ['Cortar a linha no ;', 'Converter o dia e os passos', 'Achar a pessoa e guardar', 'i = i + 1'];
  L.forEach((t, i) => { no(S.RECTANGLE, t, c2, 4.5 + i * 0.56, 3.1, 0.4, ...P); if (i) reta(c2, 4.7 + (i - 1) * 0.56, c2, 4.3 + i * 0.56, true); });
  reta(c1, 1.75, c1, 1.975, true); reta(c1, 2.925, c1, 3.14, true); reta(c1, 3.6, c1, 3.975, true);
  reta(c1 + 1.65, 2.45, c2 - 1.6, 2.45, true); reta(c1 + 1.65, 4.5, c2 - 1.55, 4.5, true);
  reta(c1, 5.025, c1, 5.37, true); reta(c1, 5.83, c1, 6.4, true);
  reta(c2 + 1.55, 6.18, 8.15, 6.18); reta(8.15, 6.18, 8.15, 3.79); reta(8.15, 3.79, c1, 3.79, true);   // volta do laço
  reta(c2 + 1.6, 2.45, 8.42, 2.45); reta(8.42, 2.45, 8.42, 6.6); reta(8.42, 6.6, c1 + 0.75, 6.6, true);     // aviso até o fim
  rot('Não', 4.0, 2.14); rot('Sim', c1 + 0.12, 2.88); rot('Sim', 4.0, 4.19); rot('Não', c1 + 0.12, 5.04);
}

async function montar() {
  await carregarIcones();
  let s;
  const BINGO = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a013', 'bingo.json'), 'utf8')).chamadas;
  const TURNO = CSVA('Arquivos_CSV', 'turno_A', 'leituras_turno.csv');
  const MOCHILA = ['item;quantidade;peso', 'espada;1;4', 'escudo;2;7', 'flecha;30;0', 'pedra;5;3'];   // caderno, AT01
  if (BINGO.length !== 16 || TURNO.length !== 13) throw new Error('Dados lidos errados');

  // ===== E1 — Abertura (1 a 7)
  const AB = 'Abertura';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 13', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Os dados vêm de um arquivo', { placeholder: 'title' });
  s.addText('Ler o que o coletor da fábrica gravou', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Ler as linhas', 'Cortar e converter', 'Avisar se faltar'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 16, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 4: 5 min, com a entrega das folhas do portfólio. Cada um lê a devolutiva da Etapa 2 em silêncio: o ajuste é a primeira coisa do desafio de hoje. Aula no mesmo molde das anteriores: papel, jogo, treino com videogame e corrida e, depois, o coletor. As contas ficam direto no programa: os métodos são da Aula 14. As respostas das atividades e o código pronto da AT05 ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomar', '15 min', 'A devolutiva e o quadro', C.accent1, 'FaRedo'],
    ['O arquivo', '30 min', 'Linhas e campos', C.accent3, 'FaFileAlt'],
    ['Jogo', '20 min', 'Bingo do CSV', C.accent3, 'FaTicketAlt'],
    ['Placar', '40 min', 'Do arquivo para a tabela', C.accent3, 'FaGamepad'],
    ['Corrida', '35 min', 'O ponto, a falta e o pacote', C.accent3, 'FaRunning'],
    ['Coletor', '70 min', 'O Monitor lê o arquivo', C.accent2, 'FaIndustry'],
    ['Fechar', '15 min', 'Os dados e o semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 1.75;
    cartao(s, x, 1.6, 1.62, 3.6, { line: i === 5 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.46, 1.82, 0.7, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.65, w: 1.52, h: 0.45, fontSize: 16, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.1, w: 1.52, h: 0.4, fontSize: 15, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.1, y: 3.6, w: 1.42, h: 1.45, fontSize: 15, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois do placar (não conta na carga horária)', 2.7, 5.6, 7.9, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('E1 15 + E2 30 + E3 20 + E4 40 + E5 35 + E6 70 + E7 15 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['A mochila do jogo', 'Papel, individual', '12 min', 'FaSuitcase', C.accent3],
    ['Bingo do CSV', 'Em dupla', '20 min', 'FaTicketAlt', C.accent1],
    ['O placar que vem do arquivo', 'Visual Studio, junto', '40 min', 'FaGamepad', C.accent3],
    ['O ponto, a falta e o pacote', 'Visual Studio, junto', '35 min', 'FaRunning', C.accent3],
    ['O Monitor lê o arquivo', 'Individual', '60 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'Um assunto novo só: ler um arquivo. O vetor, a matriz e o for você já conhece.', 5.5, 0.95);
  s.addNotes('Quem terminar a AT05 antes faz a AT06 (o placar em JSON, com um pacote). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. A avaliação de hoje é formativa.');

  s = novo('CONTEUDO', AB);
  s.addText('O que o semáforo da Aula 12 mostrou', { placeholder: 'title' });
  tabela(s, [['A frase', 'Para lembrar'], ['1. Achar um valor na tabela', 'Primeiro a linha, depois a coluna'], ['2. Mostrar a matriz inteira', 'Um laço dentro do outro'], ['3. O total de cada linha', 'Nasce no laço de fora'], ['4. O total de cada coluna', 'Os laços trocam de lugar'], ['5. A tabela das prensas', 'Opção 4 do Monitor, com o total 5']],
    0.6, 1.5, 12.1, [5.6, 6.5], { tam: 20, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'Vamos rever a frase que teve mais vermelhos.', 5.85, 0.95, 22);
  s.addNotes('E1, 5 min com os slides 1 a 3 e a devolutiva. Reveja só a frase com mais vermelhos, com um exemplo curto no quadro. Se for a 2, desenhe uma tabela de 2 × 2 e escreva os dois laços com a turma. Não reveja as cinco.');

  s = novo('CONTEUDO', AB);
  s.addText('E se o turno mudar?', { placeholder: 'title' });
  codigo(s, trecho(DOCC('PontoDePartida_Etapa2'), 'double[,] tabela', '};').map(semNota), 0.6, 1.5, 6.6, 2.75, 20, 'middle');
  tresCartoes(s, 7.5, 5.2, 1.5, 1.4, 1.28, [['Abrir o Visual Studio', 'e achar a tabela no código', 'FaCode', C.accent1], ['Trocar 12 números', 'sem errar nenhum', 'FaPen', C.accent2], ['Fazer de novo amanhã', 'e em todos os turnos', 'FaSyncAlt', C.accent4]], 17);
  cartao(s, 0.6, 4.45, 6.6, 1.13, { fill: LAR, sombra: false });
  txt(s, 'E quem é da supervisão não programa.', { x: 0.9, y: 4.45, w: 6.0, h: 1.13, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'O que deveria mudar de um turno para o outro: o programa ou os dados?', 5.85, 0.95, 22);
  s.addNotes('E1, 3 min. É a pergunta que ficou no fim da Aula 12. Foi exatamente o que a turma fez no teste 4: trocar os 12 números do turno B no código. Deixe a turma chegar à ideia: o número tem de vir de fora do programa.');

  s = novo('CONTEUDO', AB);
  s.addText('O quadro: começa a Etapa 3', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.9, 3.75, [['Ler o arquivo do coletor', '?', '?'], [], ['A tabela das prensas', 'Média e alertas', 'Commit da Etapa 2']]);
  passos(s, ['O que ficou em Fazendo na última aula?', 'Escreva de 3 a 5 cartões', 'Cada um com verbo e “Pronto quando...”'], 8.8, 1.5, 3.9, 1.12, 1.31, 15.5);
  destaqueFinal(s, [{ text: 'Etapa 3: ', options: { bold: true, color: C.accent2 } }, { text: 'hoje o Monitor lê o arquivo. Na Aula 14, ele grava o relatório, e a etapa é entregue.' }], 5.6, 1.1, 18.5);
  s.addNotes('E1, 4 min. Exemplos de cartões, se o grupo travar: Fazer os ajustes da Etapa 2; Ler o arquivo do coletor; Mostrar a tabela a partir do arquivo; Avisar quando o arquivo falta; Gravar o relatório (fica para a Aula 14). A lista com "Pronto quando" está no Guia do Docente, seção 3, E1.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta da aula', { placeholder: 'title' });
  passos(s, ['Crie a pasta LOG\\Aula13', 'Copie para ela os arquivos do .zip da aula', 'Abra o seu SA3_MonitorDeTurno: a opção 4 funciona?'], 0.6, 1.6, 6.6, 1.05, 1.3, 19);
  cartao(s, 7.6, 1.6, 5.1, 3.65);
  circuloIcone(s, 'FaFolderOpen', 7.9, 1.85, 0.8, C.accent1);
  txt(s, 'LOG', { x: 8.9, y: 1.85, w: 3.5, h: 0.8, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: '├── Aula13', options: { bold: true, color: C.accent1, breakLine: true } }, { text: '│     os treinos e os CSV', options: { breakLine: true } }, { text: '│', options: { breakLine: true } },
    { text: '└── SA3_MonitorDeTurno', options: { bold: true, color: C.accent2, breakLine: true } }, { text: '      o projeto continua aqui' }], { x: 7.95, y: 2.85, w: 4.6, h: 2.2, fontFace: 'Courier New', fontSize: 15, paraSpaceAfter: 3 });
  destaqueFinal(s, 'A tabela das prensas não está pronta? Avise agora. O docente tem um ponto de partida.');
  s.addNotes('E1, 3 min. No .zip: 6 exemplos, os pontos de partida da AT03 e da AT04 e a pasta Arquivos_CSV, com o placar e os turnos A e B. Quem não terminou a Etapa 2: copie o Program.cs de Material_do_Docente/PontoDePartida_Etapa2 para o projeto do aluno e grave um commit.');

  // ===== E2 — O arquivo (8 a 19)
  const ARQ = 'O arquivo por dentro';
  pres.addSection({ title: ARQ });
  s = novo('CONTEUDO', ARQ);
  s.addText('O jogo salvo', { placeholder: 'title' });
  [['O jogo', 'É o mesmo, hoje e amanhã.', 'FaGamepad', C.accent1], ['O arquivo salvo', 'Muda a cada partida: fase, vidas, moedas.', 'FaSave', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.55, 5.95, 3.7, { line: b[3] });
    circuloIcone(s, b[2], x + 2.2, 1.85, 1.55, b[3]);
    txt(s, b[0], { x: x + 0.3, y: 3.55, w: 5.35, h: 0.6, fontSize: 28, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.3, y: 4.2, w: 5.35, h: 0.8, fontSize: 20, align: 'center', valign: 'top' });
  });
  destaqueFinal(s, 'O programa é um. Os dados são outros.', 5.6, 1.1, 30);
  s.addNotes('E2, 1 min. Pergunte: o jogo muda quando você salva a partida? Não. O que muda é o arquivo salvo. Esta é a frase do dia: o programa é um, os dados são outros.');

  s = novo('CONTEUDO', ARQ);
  s.addText('O arquivo do coletor, por dentro', { placeholder: 'title' });
  await imagem(s, AI('csv_bloco_de_notas.png'), 0.6, 1.4, 6.3, 5.3, 'O arquivo leituras_turno.csv no Bloco de Notas: um cabeçalho e 12 linhas, com campos separados por ponto e vírgula');
  [['Cabeçalho', 'A primeira linha: o nome de cada campo.', 'FaTag', C.accent5], ['Linha', 'Uma leitura completa: P-07;3;91.0;11.6', 'FaExchangeAlt', C.accent2], ['Campo', 'Cada pedaço da linha: P-07', 'FaPuzzlePiece', C.accent1], ['Separador', 'O sinal entre os campos: ;', 'FaCut', C.accent3]].forEach((b, i) => {
    const y = 1.4 + i * 1.09;
    cartao(s, 7.2, y, 5.5, 0.98);
    circuloIcone(s, b[2], 7.4, y + 0.14, 0.7, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 19, breakLine: true } }, { text: b[1] }], { x: 8.3, y, w: 4.3, h: 0.98, fontSize: 16, valign: 'middle' });
  });
  cartao(s, 7.2, 5.82, 5.5, 0.88, { fill: LAR, sombra: false });
  txt(s, 'Repare: a temperatura está com ponto.', { x: 7.45, y: 5.82, w: 5.1, h: 0.88, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('E2, 7 min com os slides 10 e 11. Captura real do Bloco de Notas, 23/12/2026. Antes de nomear as partes, pergunte o que a turma acha que é cada pedaço. CSV vem do inglês comma-separated values, valores separados por vírgula; no Brasil, a vírgula já é usada nas casas decimais, e por isso é comum o ponto e vírgula. Abra também no Excel, por alguns segundos, e feche. A vibração está no arquivo e ainda não vai ser usada.');

  s = novo('CONTEUDO', ARQ);
  s.addText('Ler: cada linha vira um lugar do vetor', { placeholder: 'title' });
  codigo(s, ['string[] linhas = File.ReadAllLines("elenco.csv");'], 0.6, 1.4, 12.1, 0.9, 24, 'middle');
  await imagem(s, AI('arquivo_vira_vetor.png'), 0.6, 2.5, 8.4, 3.15, 'As cinco linhas do arquivo elenco.csv viram os lugares 0 a 4 do vetor linhas', { moldura: false });
  tresCartoes(s, 9.2, 3.5, 2.5, 1.62, 1.48, [['linhas[0]', 'é o cabeçalho', 'FaTag', C.accent5], ['linhas[1]', 'é a primeira pessoa', 'FaUser', C.accent2]], 16);
  destaqueFinal(s, 'São 5 linhas no arquivo. Quantas pessoas há no elenco?', 5.9, 0.9, 23);
  s.addNotes('Fale em português: abra o arquivo e me dê todas as linhas. É o vetor da Aula 11: começa em 0 e tem Length. São 4 pessoas: linhas.Length - 1, porque o cabeçalho também é uma linha. Se quiser mostrar na tela, execute o Exemplo_LerArquivo.');

  s = novo('CONTEUDO', ARQ);
  s.addText('Cortar: cada campo vira um lugar de outro vetor', { placeholder: 'title' });
  codigo(s, ["string[] campos = linhas[1].Split(';');"], 0.6, 1.4, 12.1, 0.9, 24, 'middle');
  await imagem(s, AI('split_campos.png'), 0.6, 2.5, 8.4, 3.15, 'A linha Ana;10;7 cortada nos pontos e vírgulas: Ana, 10 e 7 nos lugares 0, 1 e 2', { moldura: false });
  tresCartoes(s, 9.2, 3.5, 2.5, 1.62, 1.48, [['linhas', 'a folha inteira', 'FaFileAlt', C.accent1], ['campos', 'uma linha dela, cortada', 'FaCut', C.accent2]], 16);
  destaqueFinal(s, 'Os três pedaços são texto. Até o 10 e o 7.', 5.9, 0.9, 23);
  s.addNotes('Faça o gesto: a mão aberta de lado é a linha; a mão cortando o ar é o Split. O sinal do corte fica entre aspas simples. Os campos são texto, como o que se digita no teclado: para fazer conta, é preciso converter.');

  aberturaAtividade(ARQ, { n: 1, titulo: 'A mochila do jogo', formato: 'AT01 · individual, no papel · 12 min', icone: 'FaPencilAlt',
    ensinado: ['Achar uma linha e um campo', 'Separar o que é texto do que é número', 'Acompanhar o laço que lê o arquivo'],
    ferramenta: ['Papel e lápis', 'O arquivo mochila.csv, impresso no caderno', 'Sem computador'],
    esperado: ['A linha 0 é o cabeçalho', 'O campo é texto até ser convertido', 'O total dos itens da mochila'],
    conduzir: 'Parte A, linhas e campos (6 min); Parte B, texto ou número (2); Parte C, o total (4).',
    notas: 'E2, 12 min. Respostas: Parte A, item;quantidade;peso / escudo;2;7 / 5 / flecha / 30 / 3; campos[3] não existe. Parte B, 3030 e 60. Parte C, total 1, 3, 33 e 38. O laço começa na 1 porque a linha 0 é o cabeçalho.' });

  s = novo('ATIVIDADE', ARQ);
  s.addText('Parte A: linhas e campos', { placeholder: 'title' });
  arquivoTexto(s, 'mochila.csv', MOCHILA.map((l) => l), 0.6, 1.5, 4.9, 0.5, { numeros: false, tam: 19 });
  cartao(s, 0.6, 4.85, 4.9, 1.75, { fill: LAR, sombra: false });
  txt(s, 'Primeiro, numere as linhas do arquivo, a partir do 0.', { x: 0.9, y: 4.85, w: 4.3, h: 1.75, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  codigo(s, ['string[] linhas = File.ReadAllLines("mochila.csv");', "string[] campos = linhas[3].Split(';');"], 5.8, 1.5, 6.9, 1.0, 15, 'middle');
  tabela(s, [['O programa', 'O que aparece'], ['Console.WriteLine(linhas[0]);', ''], ['Console.WriteLine(linhas[2]);', ''], ['Console.WriteLine(linhas.Length);', ''], ['Console.WriteLine(campos[0]);', ''], ['Console.WriteLine(campos[1]);', ''], ['Console.WriteLine(campos.Length);', '']], 5.8, 2.7, 6.9, [4.7, 2.2], { tam: 15, rowH: 0.45, monoCol: 0 });
  cartao(s, 5.8, 6.0, 6.9, 0.6);
  txt(s, 'E campos[3]: existe?', { x: 6.1, y: 6.0, w: 6.3, h: 0.6, fontSize: 19, bold: true, color: C.accent1, valign: 'middle' });
  s.addNotes('6 min. Respostas: item;quantidade;peso / escudo;2;7 / 5 / flecha / 30 / 3. campos[3] não existe: os campos vão de 0 a 2 (teste real: IndexOutOfRangeException). Quem responde espada na segunda contou só os itens e esqueceu o cabeçalho.');

  s = novo('ATIVIDADE', ARQ);
  s.addText('Parte B: texto ou número?', { placeholder: 'title' });
  txt(s, 'Em campos[1] está o texto 30.', { x: 0.6, y: 1.4, w: 12.1, h: 0.6, fontSize: 23, color: C.text2, valign: 'middle' });
  codigo(s, ['Console.WriteLine(campos[1] + campos[1]);'], 0.6, 2.15, 12.1, 1.1, 23, 'middle');
  codigo(s, ['Console.WriteLine(Convert.ToInt32(campos[1]) + Convert.ToInt32(campos[1]));'], 0.6, 3.5, 12.1, 1.1, 17, 'middle');
  destaqueFinal(s, 'O que aparece em cada uma? Qual delas fez uma conta?', 5.1, 1.2, 25);
  s.addNotes('2 min. Respostas (execução real): 3030 e 60. Na primeira, são dois textos, um colado no outro. Na segunda, dois números somados. Pergunte: em que aula isso já apareceu? Na Aula 4, ao ler do teclado.');

  s = novo('ATIVIDADE', ARQ);
  s.addText('Parte C: quantos itens há na mochila?', { placeholder: 'title' });
  codigo(s, ['int total = 0;', '', 'for (int i = 1; i < linhas.Length; i++)', '{', "    string[] campos = linhas[i].Split(';');", '    int quantidade = Convert.ToInt32(campos[1]);', '    total = total + quantidade;', '}'], 0.6, 1.5, 6.9, 3.6, 15, 'middle');
  tabela(s, [['i', 'linhas[i]', 'campos[1]', 'total'], ['1', '', '', ''], ['2', '', '', ''], ['3', '', '', ''], ['4', '', '', '']], 7.8, 1.5, 4.9, [0.6, 1.9, 1.35, 1.05], { tam: 18, rowH: 0.72, negritoCol0: true });
  destaqueFinal(s, 'Por que o laço começa na 1, e não na 0?', 5.5, 1.1, 26);
  s.addNotes('4 min. Respostas: total 1, 3, 33 e 38. O laço começa na 1 porque a linha 0 é o cabeçalho: a palavra quantidade não vira número. Não mostre o erro agora: a AT03 provoca esse erro na tela.');

  const DEMO = DOCC('Demonstracao_Elenco');
  s = novo('CONTEUDO', ARQ);
  s.addText('O elenco sai do código', { placeholder: 'title' });
  codigo(s, trecho(DEMO, 'string[] nomes', 'int[] gols'), 0.6, 1.5, 6.75, 1.75, 14, 'middle');
  s.addShape(pres.shapes.RIGHT_ARROW, { x: 7.45, y: 1.95, w: 0.8, h: 0.8, fill: { color: C.accent2 }, line: { type: 'none' }, objectName: 'Seta: vai para o arquivo' });
  arquivoTexto(s, 'elenco.csv', CSVA('Exemplo_SepararCampos', 'elenco.csv'), 8.4, 1.5, 4.3, 0.52, { tam: 19 });
  txt(s, 'No código: três vetores, com os dados presos no programa.', { x: 0.6, y: 3.4, w: 6.2, h: 1.0, fontSize: 19, valign: 'top' });
  tresAoLado(s, 4.95, 1.25, [['O código', 'Fica com o trabalho.', 'FaCogs', C.accent1], ['O arquivo', 'Fica com os dados.', 'FaDatabase', C.accent2], ['Quem usa', 'Troca só o arquivo.', 'FaUserCheck', C.accent3]], 17);
  destaqueFinal(s, 'Um jogador, uma linha.', 6.35, 0.5, 19);
  s.addNotes('Demonstração, 10 min com os slides 16 a 19. Abra Material_do_Docente/Demonstracao_Elenco e execute: 4 pessoas, total 24. O elenco.csv já está no projeto, com Copiar sempre. Apague os três vetores e escreva a linha que lê o arquivo.');

  const SEP = CF('Exemplo_SepararCampos').map(semNota);
  s = novo('CONTEUDO', ARQ);
  s.addText('Ler, cortar, converter, usar', { placeholder: 'title' });
  codigo(s, SEP, 0.6, 1.4, 8.9, 4.35, 14, 'middle');
  tresCartoes(s, 9.7, 3.0, 1.4, 1.49, 1.37, [['i = 1', 'pula o cabeçalho', 'FaStepForward', C.accent2], ['campos[0]', 'é nome: fica como texto', 'FaFont', C.accent1], ['campos[2]', 'entra na conta: vira número', 'FaCalculator', C.accent3]], 16);
  destaqueFinal(s, 'Onde estão os nomes e os gols? Em nenhum lugar do código.', 5.95, 0.85, 22);
  s.addNotes('Código real do Exemplo_SepararCampos. Na demonstração: troque int i = 0 por int i = 1 e nomes.Length por linhas.Length; escreva o Split e a conversão dos gols; troque nomes[i] por campos[0] e camisas[i] por campos[1]. Execute: a tela é a mesma de antes, com o total 24.');

  s = novo('CONTEUDO', ARQ);
  s.addText('O mesmo programa, com outro arquivo', { placeholder: 'title' });
  const NOVO = ['nome;camisa;gols', 'Eva;7;12', 'Rui;9;8'];
  [['elenco.csv', CSVA('Exemplo_SepararCampos', 'elenco.csv'), 0], ['elenco.csv (outro time)', NOVO, 1]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    arquivoTexto(s, b[0], b[1], x, 1.4, 5.95, 0.38, { tam: 16 });
    s.addShape(pres.shapes.DOWN_ARROW, { x: x + 2.6, y: 3.98, w: 0.75, h: 0.42, fill: { color: C.accent2 }, line: { type: 'none' }, objectName: 'Seta: o programa lê' });
    consoleTela(s, TELA('Exemplo_SepararCampos', b[2]), x, 4.5, 5.95, 1.72, 14.5);
  });
  destaqueFinal(s, 'Linhas do programa que mudaram: nenhuma.', 6.35, 0.5, 20);
  s.addNotes('Execuções reais. Abra o elenco.csv no Visual Studio, apague tudo e deixe só o cabeçalho e as duas linhas novas. Salve e execute. Cuidado para não deixar uma linha em branco sobrando no fim: o programa lê essa linha, não acha o campo e para.');

  s = novo('CONTEUDO', ARQ);
  s.addText('As quatro peças, para copiar no caderno', { placeholder: 'title' });
  tabela(s, [['Eu quero...', 'Eu escrevo...'], ['Todas as linhas do arquivo', 'File.ReadAllLines("elenco.csv")'], ['Uma linha, cortada em campos', "linhas[i].Split(';')"], ['Um campo que é nome', 'campos[0]'], ['Um campo que entra em conta', 'Convert.ToInt32(campos[2])']], 0.6, 1.5, 12.1, [5.2, 6.9], { tam: 23, rowH: 0.8, monoCol: 1 });
  destaqueFinal(s, 'São essas quatro peças que voltam em todas as atividades de hoje.', 5.8, 0.95, 22);
  s.addNotes('Fim da demonstração. Dê um minuto para copiar. As linhas inteiras do programa estão no Material Teórico, seções 4 a 6.');

  // ===== E3 — Jogo (20 a 25)
  const JOGO = 'Jogo: bingo do CSV';
  pres.addSection({ title: JOGO });
  aberturaAtividade(JOGO, { n: 2, titulo: 'Bingo do CSV', formato: 'AT02 · em dupla · 20 min', icone: 'FaTicketAlt',
    ensinado: ['Achar um valor pela linha e pelo campo', 'Contar a partir do 0, sem esquecer o cabeçalho', 'Perceber o lugar que não existe'],
    ferramenta: ['Uma cartela por dupla', 'Lápis', 'Sem computador'],
    esperado: ['O valor escrito antes de marcar', 'As 16 chamadas registradas', 'PARE quando o lugar não existe'],
    conduzir: 'regras (3 min); treino (2); as 16 chamadas, uma por clique (12); fechamento (3).',
    notas: 'E3, 20 min. Gameficação (MSEP p. 123). O resultado é só do jogo: não vira nota. Cartelas: Atividades/Cartelas_Bingo_AT02.pdf, duas por página, uma por dupla. Com menos de 16 duplas, entregue as primeiras; a cartela 3 precisa estar entre elas. Passe pelas mesas e olhe o registro. Quem não ouve bem acompanha pelo slide.' });

  s = novo('ATIVIDADE', JOGO);
  s.addText('As regras', { placeholder: 'title' });
  passos(s, ['O docente mostra a chamada: linhas[4], campos[2]. Leia: “linha 4 cortada, campo 2”', 'Primeiro, escrevam o valor no registro', 'Depois, se ele estiver na cartela, marquem', 'O lugar não existe? Escrevam PARE', 'Três em linha, deitada, em pé ou na diagonal: gritem “CSV!”'], 0.6, 1.45, 12.1, 0.8, 0.92, 19.5);
  destaqueFinal(s, 'Num programa, o PARE seria a IndexOutOfRangeException.', 6.1, 0.72, 20);
  s.addNotes('3 min com o slide 22. O valor é escrito no registro antes de procurar na cartela: assim todas as duplas treinam todas as chamadas, mesmo as que não têm o valor. O jogo continua até a chamada 16, para todas as duplas.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('A sua cartela', { placeholder: 'title' });
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'cartela_bingo.png'), 0.6, 1.4, 7.4, 5.35, 'Uma cartela do bingo: o arquivo jogadores.csv, os nove valores e o registro das 16 chamadas');
  tresCartoes(s, 8.3, 4.4, 1.4, 1.42, 1.28, [['O arquivo', 'jogadores.csv, com 9 linhas', 'FaFileAlt', C.accent5], ['Os 9 valores', 'cada dupla tem os seus', 'FaTicketAlt', C.accent1], ['O registro', 'as 16 chamadas', 'FaClipboardList', C.accent2]], 16.5);
  cartao(s, 8.3, 5.7, 4.4, 1.05, { fill: LAR, sombra: false });
  txt(s, 'Quantos campos há em cada linha?', { x: 8.55, y: 5.7, w: 4.0, h: 1.05, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('A imagem é de uma cartela de verdade. São 4 campos: nome, camisa, gols e altura, de 0 a 3. As linhas vão de 0 a 8. Se a turma tiver dificuldade, deixe que numerem as linhas na cartela, a partir do 0.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('Treino, com o arquivo da mochila', { placeholder: 'title' });
  arquivoTexto(s, 'mochila.csv', MOCHILA, 0.6, 1.5, 5.5, 0.66, { numeros: false, tam: 23 });
  tabela(s, [['Chamada', 'Valor, ou PARE'], ['linhas[2], campos[0]', ''], ['linhas[4], campos[1]', ''], ['linhas[1], campos[3]', '']], 6.4, 1.5, 6.3, [3.9, 2.4], { tam: 21, rowH: 0.98, monoCol: 0 });
  destaqueFinal(s, 'Em voz alta: qual é a linha? Qual é o campo?', 5.8, 0.95, 24);
  s.addNotes('2 min, com a turma toda. Respostas: escudo; 5; PARE, porque os campos vão de 0 a 2.');

  s = novo('ATIVIDADE', JOGO);
  s.addText('As 16 chamadas', { placeholder: 'title' });
  const NOMES_CH = [];
  BINGO.forEach(([l, c], i) => {
    const x = 0.6 + (i % 4) * 3.07, y = 1.4 + Math.floor(i / 4) * 1.36;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 2.9, h: 1.2, rectRadius: 0.1, fill: { color: 'FFFFFF' }, line: { color: 'C9D1DC', width: 1 }, objectName: `Lugar da chamada ${i + 1}` });
    txt(s, String(i + 1), { x, y, w: 2.9, h: 1.2, fontSize: 26, bold: true, color: 'C9D1DC', align: 'center', valign: 'middle' });
    s.addText([{ text: `${i + 1}`, options: { bold: true, color: 'F6A65B', fontSize: 15, fontFace: 'Calibri', breakLine: true } }, { text: `${l},`, options: { breakLine: true } }, { text: c }],
      { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.1, x, y, w: 2.9, h: 1.2, fill: { color: C.text2 }, line: { type: 'none' }, color: C.background1, fontFace: 'Courier New', fontSize: 20, bold: true, align: 'center', valign: 'middle', margin: 0.04, objectName: `Chamada ${i + 1}.` });
    NOMES_CH.push(`Chamada ${i + 1}.`);
  });
  s.addNotes(`12 min. Cada clique mostra uma chamada: cerca de 40 segundos para cada uma. Leia em voz alta. Respostas: ${BINGO.map(([, , v], i) => `${i + 1}) ${v === null ? 'PARE' : v}`).join('; ')}. A chamada 5 cai no cabeçalho. Na 8, a linha 9 não existe; na 11, o campo 4 não existe. Com as 16 cartelas, a primeira a fechar é a 3, na chamada 9; depois, a 12, na 10; a 2 e a 11, na 13; a 5 e a 7, na 14; a 6, na 15; a 4, na 16. Quando alguém gritar "CSV!", confira as três chamadas no arquivo e continue até a 16. Se as chamadas aparecerem todas de uma vez (em outro programa ou no PDF), escreva uma por vez no quadro.`);

  s = novo('ATIVIDADE', JOGO);
  s.addText('Depois do jogo', { placeholder: 'title' });
  [['Uma chamada caiu no cabeçalho.', 'Qual foi o número da linha?', 'FaTag', C.accent5], ['Duas chamadas não existiam.', 'Uma errou a linha ou o campo? E a outra?', 'FaBan', C.accent4], ['Nas alturas, como 1.65,', 'há ponto ou vírgula?', 'FaDotCircle', C.accent2]].forEach((b, i) => {
    const y = 1.5 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.2);
    circuloIcone(s, b[2], 0.9, y + 0.17, 0.86, b[3]);
    txt(s, b[0], { x: 2.1, y, w: 5.3, h: 1.2, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 7.5, y, w: 5.0, h: 1.2, fontSize: 20, valign: 'middle' });
  });
  destaqueFinal(s, 'Guarde essa última resposta. Ela vai dar trabalho depois do intervalo.', 5.8, 0.95, 22);
  s.addNotes('3 min. Respostas: linha 0; na chamada 8 foi a linha (9), na 11 foi o campo (4); com ponto. A última pergunta prepara a AT04. Se mais da metade das duplas errou a chamada 5, numere as linhas do arquivo no quadro, a partir do 0, antes da AT03.');

  // ===== E4 — O placar (26 a 35)
  const PLA = 'O placar que vem do arquivo';
  pres.addSection({ title: PLA });
  aberturaAtividade(PLA, { n: 3, titulo: 'O placar que vem do arquivo', formato: 'AT03 · individual, junto com o docente · 40 min', icone: 'FaLaptopCode',
    ensinado: ['Colocar um arquivo dentro do projeto', 'Ler, cortar e converter', 'Guardar cada valor no lugar certo da matriz'],
    ferramenta: ['Visual Studio', 'Projeto AT03_PlacarDoArquivo e pontos_fases.csv', 'Guia do Visual Studio, seção 18'],
    esperado: ['O placar igual ao da Aula 12', 'O placar muda quando só o arquivo muda', 'A leitura da FormatException'],
    conduzir: 'executar (4), o arquivo no projeto (10), cortar (8), a matriz (10), outro arquivo e o erro de propósito (8).',
    notas: 'E4, 40 min. Respostas: totais 950 e 1150; para mudar, é preciso abrir o código; 3 campos, separador ponto e vírgula; 7 linhas, 6 pontos; "Bia fez 300 na fase 1"; os pontos estão em campos[2] e são texto; a fase 3 vai para a coluna 2; com o arquivo trocado, o Leo passa a 1450, e nenhuma linha do programa muda; FormatException, com a palavra fase, do cabeçalho. Código no Gabarito, seção 3.' });

  const AT3 = CF('AT03_PlacarDoArquivo');
  s = novo('ATIVIDADE', PLA);
  s.addText('Passo 1: os pontos no código', { placeholder: 'title' });
  codigo(s, trecho(AT3, 'int[,] pontos', '};').map(semNota), 0.6, 1.5, 6.6, 2.5, 22, 'middle');
  consoleTela(s, TELA('AT03_PlacarDoArquivo'), 7.5, 1.5, 5.2, 2.5, 18);
  tresAoLado(s, 4.3, 1.35, [['Execute', 'Anote os dois totais.', 'FaPlay', C.accent3], ['O placar', 'É o mesmo da Aula 12.', 'FaGamepad', C.accent1], ['Leo joga de novo', 'O que você abre para mudar?', 'FaQuestion', C.accent2]], 16.5);
  destaqueFinal(s, 'Hoje, o jogo salva os pontos num arquivo: pontos_fases.csv.', 5.95, 0.85, 22);
  s.addNotes('4 min. 950 e 1150 (execução real). Para mudar os pontos, hoje, é preciso abrir o código do programa.');

  s = novo('ATIVIDADE', PLA);
  s.addText('Passo 2: o arquivo dentro do projeto', { placeholder: 'title' });
  passos(s, ['Copie o pontos_fases.csv para a pasta do projeto, ao lado do Program.cs', 'No Gerenciador de Soluções, clique uma vez no arquivo', 'Abra as Propriedades: F4', 'Em Copiar para Diretório de Saída, escolha Copiar sempre'], 0.6, 1.45, 5.9, 1.12, 1.27, 17.5);
  await imagem(s, T('vs_22_csv_no_projeto.png'), 6.8, 1.45, 5.9, 1.75, 'Um arquivo CSV no Gerenciador de Soluções do Visual Studio');
  await imagem(s, T('desenho_vs_propriedades_copiar.png'), 6.8, 3.35, 5.9, 2.5, 'Desenho da janela Propriedades, com Copiar para Diretório de Saída em Copiar sempre');
  txt(s, 'Exemplo com o elenco.csv. A janela Propriedades é um desenho: a sua pode ter mais linhas.', { x: 6.8, y: 5.92, w: 5.9, h: 0.6, fontSize: 14, color: C.accent5, valign: 'middle' });
  s.addNotes('10 min com os slides 29 e 30. É a parte mais mecânica e a que mais trava: faça junto, sem pressa, e espere a turma em cada item. Copiar sempre, e não Copiar se for mais novo: um arquivo com data mais antiga não substituiria o outro. Se o CSV não aparecer: Projeto, Adicionar Item Existente. Guia do Visual Studio, seção 18. A captura do Gerenciador de Soluções é real; a janela Propriedades é um desenho.');

  s = novo('CONTEUDO', PLA);
  s.addText('Onde o programa procura o arquivo?', { placeholder: 'title' });
  await imagem(s, AI('onde_fica_o_arquivo.png'), 0.6, 1.45, 12.1, 3.7, 'A pasta do projeto, com o Program.cs e o arquivo, e a pasta bin, Debug, net10.0, com o programa pronto e a cópia do arquivo', { moldura: false });
  destaqueFinal(s, [{ text: 'O programa pronto mora em outra pasta. ', options: { bold: true, color: C.accent2 } }, { text: 'Ele procura o arquivo onde ele mora. Por isso, a cópia.' }], 5.5, 1.1, 21);
  s.addNotes('Pergunte: se o arquivo está ao lado do Program.cs, por que o programa não acharia? Porque o programa pronto não fica ali. Copiar sempre leva a versão mais nova a cada execução.');

  s = novo('ATIVIDADE', PLA);
  s.addText('Passo 2: ler e conferir', { placeholder: 'title' });
  txt(s, 'Depois da matriz e antes do título:', { x: 0.6, y: 1.35, w: 12.1, h: 0.5, fontSize: 19, color: C.text2, valign: 'middle' });
  codigo(s, ['string[] linhas = File.ReadAllLines("pontos_fases.csv");', '', 'Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");', 'Console.WriteLine(linhas[0]);'], 0.6, 1.95, 12.1, 2.2, 20, 'middle');
  [['Quantas linhas?', 'E quantos pontos o arquivo guarda?', 'FaListOl', C.accent1], ['Quantos campos?', 'Qual é o separador?', 'FaCut', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.45, 5.95, 1.3);
    circuloIcone(s, b[2], x + 0.3, 4.68, 0.85, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.4, y: 4.45, w: 4.4, h: 1.3, fontSize: 18, valign: 'middle' });
  });
  destaqueFinal(s, 'Parou com FileNotFoundException? Confira o nome e o Copiar sempre.', 6.0, 0.8, 20);
  s.addNotes('Respostas: 7 linhas; 6 pontos, porque uma linha é o cabeçalho; 3 campos; ponto e vírgula. O placar antigo continua aparecendo embaixo: a matriz ainda está no código.');

  s = novo('ATIVIDADE', PLA);
  s.addText('Passo 3: cortar as linhas', { placeholder: 'title' });
  codigo(s, ['for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho', '{', "    string[] campos = linhas[i].Split(';');", '    Console.WriteLine($"{campos[0]} fez {campos[2]} na fase {campos[1]}");', '}'], 0.6, 1.5, 12.1, 2.5, 18, 'middle');
  tresAoLado(s, 4.3, 1.35, [['Troque', 'os dois WriteLine do passo 2 por este laço.', 'FaExchangeAlt', C.accent1], ['Execute', 'Qual é a primeira mensagem?', 'FaPlay', C.accent3], ['Os pontos', 'Em qual campo? Texto ou número?', 'FaQuestion', C.accent2]], 16);
  destaqueFinal(s, 'O arquivo virou frases. Agora ele precisa virar tabela.', 5.95, 0.85, 23);
  s.addNotes('8 min. Aparecem seis frases; a primeira é: Bia fez 300 na fase 1 (execução real). Os pontos estão em campos[2] e são texto. Pare aqui um instante: a turma viu o arquivo virar informação.');

  s = novo('ATIVIDADE', PLA);
  s.addText('Passo 4: de quem é esta linha?', { placeholder: 'title' });
  codigo(s, ['Leo;2;500'], 0.6, 1.4, 3.6, 0.85, 26, 'middle');
  txt(s, 'uma linha do arquivo', { x: 4.4, y: 1.4, w: 4, h: 0.85, fontSize: 18, color: C.accent5, valign: 'middle' });
  [['Leo', 'De quem é? Procure o nome.', 'É a linha 1 da matriz.', C.accent2], ['2', 'Qual fase? Tire 1.', 'É a coluna 1 da matriz.', C.accent1], ['500', 'O valor.', 'Vai para esse lugar.', C.accent3]].forEach((b, i) => {
    const y = 2.5 + i * 1.12;
    cartao(s, 0.6, y, 6.2, 1.0);
    txt(s, b[0], { x: 0.75, y, w: 1.15, h: 1.0, fontFace: 'Courier New', fontSize: 24, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, [{ text: b[1], options: { bold: true, breakLine: true } }, { text: b[2], options: { color: b[3], bold: true } }], { x: 2.05, y, w: 4.65, h: 1.0, fontSize: 18, valign: 'middle' });
  });
  matriz(s, [['', '', ''], ['', '500', '']], 8.95, 2.75, 1.2, 1.15, { nomesL: ['Bia', 'Leo'], nomesC: ['Fase 1', 'Fase 2', 'Fase 3'], rotulos: false, realce: [[1, 1]], tamPos: 24, tamVal: 28 });
  destaqueFinal(s, 'E a linha Bia;3;200? Para que lugar ela vai?', 6.0, 0.8, 23);
  s.addNotes('10 min com o próximo slide. Ande com o dedo pelo vetor nomes: Bia, não; Leo, sim. Onde achar, é a linha. A linha Bia;3;200 vai para pontos[0, 2]: a fase 3 fica na coluna 2, porque as colunas começam em 0.');

  s = novo('ATIVIDADE', PLA);
  s.addText('Passo 4: converter e guardar', { placeholder: 'title' });
  const SOL3 = GABC('AT03_PlacarDoArquivo_solucao');
  txt(s, 'Lá em cima, a matriz começa vazia:', { x: 0.6, y: 1.35, w: 5.0, h: 0.6, fontSize: 18, color: C.text2, valign: 'middle' });
  codigo(s, [semNota(SOL3.find((l) => l.startsWith('int[,] pontos')))], 5.6, 1.35, 7.1, 0.65, 17, 'middle');
  const a4 = SOL3.findIndex((l) => l.includes('int fase = Convert')), b4 = SOL3.findIndex((l, i) => i > a4 && l === '    }');
  codigo(s, SOL3.slice(a4, b4 + 1).map((l) => semNota(l).replace(/^ {4}/, '')), 0.6, 2.15, 7.4, 3.85, 15, 'middle');
  tresCartoes(s, 8.3, 4.4, 2.15, 1.32, 1.2, [['Converta', 'a fase e o valor', 'FaCalculator', C.accent1], ['Procure', 'o nome no vetor', 'FaSearch', C.accent2], ['Guarde', 'na linha e na coluna dele', 'FaInbox', C.accent3]], 17);
  destaqueFinal(s, 'Execute: o placar está igual ao do passo 1?', 6.2, 0.62, 21);
  s.addNotes('Este trecho entra dentro do laço, no lugar da mensagem. É o mesmo código do caderno. Sim: o placar é igual, com 950 e 1150. Quem esqueceu de apagar os pontos do código também vê o placar certo: o passo 5 revela. Por que procurar o nome, se o arquivo está em ordem? Porque a ordem pode mudar: contando as linhas, com duas linhas trocadas, os totais viram 900 e 1200, sem aviso (teste real).');

  s = novo('ATIVIDADE', PLA);
  s.addText('Passo 5: outro arquivo e um erro de propósito', { placeholder: 'title' });
  cartao(s, 0.6, 1.45, 5.95, 4.35, { line: C.accent3 });
  circuloIcone(s, 'FaFileAlt', 0.9, 1.7, 0.8, C.accent3);
  txt(s, 'Mude só o arquivo', { x: 1.9, y: 1.7, w: 4.4, h: 0.8, fontSize: 22, bold: true, color: C.accent3, valign: 'middle' });
  codigo(s, ['Leo;3;400', 'Leo;3;700'], 0.9, 2.7, 5.35, 1.1, 20, 'middle');
  txt(s, lista(['Troque 400 por 700 no CSV e salve', 'Execute: qual é o total do Leo?', 'Quantas linhas do programa mudaram?']), { x: 0.9, y: 3.95, w: 5.4, h: 1.75, fontSize: 18, paraSpaceAfter: 5 });
  cartao(s, 6.75, 1.45, 5.95, 4.35, { line: C.accent4 });
  circuloIcone(s, 'FaBug', 7.05, 1.7, 0.8, C.accent4);
  txt(s, 'O programa vai parar', { x: 8.05, y: 1.7, w: 4.4, h: 0.8, fontSize: 22, bold: true, color: C.accent4, valign: 'middle' });
  codigo(s, ['for (int i = 0; i < linhas.Length; i++)'], 7.05, 2.7, 5.35, 1.1, 14, 'middle');
  txt(s, lista(['Comece na 0 e execute com o botão verde', 'Qual é o nome da exceção?', 'Que palavra aparece entre aspas? De onde ela veio?']), { x: 7.05, y: 3.95, w: 5.4, h: 1.75, fontSize: 18, paraSpaceAfter: 5 });
  destaqueFinal(s, 'Pare a depuração (Shift + F5), volte para int i = 1; e salve.', 6.05, 0.75, 20);
  s.addNotes("8 min: 3 para o arquivo e 5 para o erro. O Leo passa a 1450, e nenhuma linha do programa muda. A exceção é a FormatException: The input string 'fase' was not in a correct format, o texto 'fase' não está no formato certo (teste real). A palavra veio do cabeçalho, a linha 0.");

  s = novo('ESCURO', PLA);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta: o cronômetro da pista está com um problema.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo de 15 min, não letivo. Confira se todos voltaram o laço para int i = 1; e salvaram.');

  // ===== E5 — O ponto, a falta e o pacote (36 a 44)
  const COR = 'O ponto, a falta e o pacote';
  pres.addSection({ title: COR });
  aberturaAtividade(COR, { n: 4, titulo: 'O ponto, o arquivo que falta e o pacote', formato: 'AT04 · individual, junto com o docente · 35 min', icone: 'FaLaptopCode',
    ensinado: ['Converter um número que está com ponto', 'Avisar quando o arquivo falta', 'O que é uma dependência'],
    ferramenta: ['Visual Studio', 'Projeto AT04_TemposDaCorrida', 'Guia do Visual Studio, seções 18 e 19'],
    esperado: ['Os tempos com a vírgula no lugar certo', 'O aviso, no lugar da exceção', 'A tabela do pacote preenchida'],
    conduzir: 'o que há de errado (5), o ponto (6), o arquivo que falta (5), perguntar antes (9), o pacote (10).',
    notas: 'E5, 35 min. Respostas: na tela, 134,0 e 129,0; o programa não avisou; ele ignorou o ponto. Depois da correção, 13,4 s e média 13,4 s. FileNotFoundException, na pasta bin, Debug, net10.0. Com o if: Arquivo tempo.csv não encontrado. Confira o nome e a pasta. Pacote: Newtonsoft.Json; transforma dados em JSON; James Newton-King; 13.0.4; MIT; registrado no .csproj. Código no Gabarito, seção 4.' });

  s = novo('ATIVIDADE', COR);
  s.addText('Parte A: o que há de errado?', { placeholder: 'title' });
  arquivoTexto(s, 'tempos.csv', CSVA('AT04_TemposDaCorrida', 'tempos.csv'), 0.6, 1.5, 4.9, 0.6, { tam: 22, numeros: false });
  tabela(s, [['Quem correu', 'No arquivo', 'Na tela'], ['Nina', '', ''], ['Theo', '', '']], 5.8, 1.5, 6.9, [2.5, 2.2, 2.2], { tam: 21, rowH: 0.78, negritoCol0: true });
  cartao(s, 5.8, 4.1, 6.9, 1.0, { fill: LAR, sombra: false });
  txt(s, 'São os tempos dos 100 metros, em segundos.', { x: 6.1, y: 4.1, w: 6.4, h: 1.0, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'Execute. Esses tempos são possíveis? O programa avisou de algum problema?', 5.55, 1.1, 23);
  s.addNotes('5 min. Não conte antes. Na tela aparecem 134,0 s e 129,0 s (execução real). Pergunte: alguém corre 100 metros em 134 segundos? É mais devagar que andar. O programa não avisou nada: erro que não para é o mais perigoso. O que aconteceu com o ponto? O programa ignorou.');

  const PV = TELA('Exemplo_PontoOuVirgula')[0];
  if (!PV.includes('52,0') || !PV.includes('5,2 km')) throw new Error('Saída do ponto mudou');
  s = novo('CONTEUDO', COR);
  s.addText('O mesmo número, com duas regras', { placeholder: 'title' });
  [['Do teclado', 'Digitado por uma pessoa, no Brasil.', '72,5', 'vírgula', 'FaKeyboard', C.accent1], ['Do arquivo', 'Gravado por uma máquina.', '72.5', 'ponto', 'FaMicrochip', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.4, 5.95, 2.45, { line: b[5] });
    circuloIcone(s, b[4], x + 0.3, 1.62, 0.8, b[5]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[5], fontSize: 22, breakLine: true } }, { text: b[1] }], { x: x + 1.3, y: 1.55, w: 4.5, h: 0.95, fontSize: 16.5, valign: 'middle' });
    txt(s, [{ text: b[2], options: { fontFace: 'Courier New', bold: true, fontSize: 40, color: C.text2 } }, { text: '   ' + b[3], options: { fontSize: 22, color: b[5], bold: true } }], { x: x + 0.3, y: 2.65, w: 5.35, h: 1.05, align: 'center', valign: 'middle' });
  });
  tabela(s, [['O relógio gravou', 'Sem avisar do ponto', 'Avisando do ponto'], ['5.2', '52,0 km', '5,2 km']], 0.6, 4.1, 12.1, [4.0, 4.1, 4.0], { tam: 22, rowH: 0.62, destaque: [] });
  destaqueFinal(s, 'No Brasil, o ponto separa os milhares, como em 1.500. O programa ignora o ponto.', 5.75, 1.0, 21);
  s.addNotes('Parte dos 6 min da Parte B. Os números são da execução real do Exemplo_PontoOuVirgula, com o relógio de quem corre. O programa não para e não avisa: ele só faz a conta errada. Se no laboratório o resultado já sair certo, o Windows está em outro idioma: mostre no computador do projetor.');

  s = novo('ATIVIDADE', COR);
  s.addText('Parte B: avise que o número tem ponto', { placeholder: 'title' });
  [['1', 'No começo do programa, depois dos comentários', ['using System.Globalization;'], C.accent1], ['2', 'Na conversão, a segunda parte', ['double segundos = Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);'], C.accent2]].forEach((b, i) => {
    const y = 1.45 + i * 1.95;
    selo(s, b[0], 0.6, y, 0.6, b[3]);
    txt(s, b[1], { x: 1.4, y, w: 11, h: 0.6, fontSize: 21, bold: true, color: b[3], valign: 'middle' });
    codigo(s, b[2], 0.6, y + 0.72, 12.1, 0.95, 17, 'middle');
  });
  destaqueFinal(s, [{ text: 'CultureInfo.InvariantCulture: ', options: { bold: true, color: C.accent2 } }, { text: '“leia com a regra que não muda de país: a casa decimal é o ponto”.' }], 5.4, 0.9, 19);
  txt(s, 'Execute: em quantos segundos a Nina correu? E a média?', { x: 0.6, y: 6.4, w: 12.1, h: 0.45, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('6 min com o slide anterior. Respostas: 13,4 s e média 13,4 s. Sem o using: CS0103, o nome CultureInfo não existe no contexto atual. Com o using depois de um comando: CS1529. Na tela, o número continua com vírgula: só a leitura do arquivo muda.');

  s = novo('ATIVIDADE', COR);
  s.addText('Parte C: e se o arquivo faltar?', { placeholder: 'title' });
  await imagem(s, T('vs_21_arquivo_nao_encontrado.png'), 0.6, 1.4, 12.1, 2.85, 'O Visual Studio parado na linha 4, com a FileNotFoundException, e o arquivo elenco.csv no Gerenciador de Soluções');
  [['1', 'A linha onde parou', 'O nome que está no código', C.accent1], ['2', 'A mensagem', 'A pasta e o nome procurados', C.accent2], ['3', 'O arquivo no projeto', 'O nome verdadeiro', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 4.45, 3.85, 1.0);
    selo(s, b[0], x + 0.18, 4.66, 0.58, b[3]);
    txt(s, [{ text: b[1], options: { bold: true, color: b[3], fontSize: 17.5, breakLine: true } }, { text: b[2] }], { x: x + 0.95, y: 4.45, w: 2.8, h: 1.0, fontSize: 15, valign: 'middle' });
  });
  destaqueFinal(s, 'No seu programa, troque para "tempo.csv" e execute. Em que pasta ele procurou?', 5.65, 0.75, 20);
  txt(s, 'Tela do Exemplo_NomeErrado. Na sua atividade, a linha e o nome são outros; a mensagem é a mesma.', { x: 0.6, y: 6.48, w: 12.1, h: 0.4, fontSize: 14, color: C.accent5, valign: 'middle' });
  s.addNotes('5 min. Captura real do Visual Studio 2026 (Enterprise), 23/12/2026. FileNotFoundException: arquivo não encontrado. No exemplo, o código diz elenco.cvs, e o arquivo se chama elenco.csv. A pasta é bin, Debug, net10.0: é a figura do slide 29. Quem usa o programa não entenderia essa mensagem. Todos deixam o nome errado para a Parte D.');

  s = novo('ATIVIDADE', COR);
  s.addText('Parte D: pergunte antes de ler', { placeholder: 'title' });
  codigo(s, ['if (File.Exists(arquivo))', '{', '    // tudo o que já existe: a leitura, o laço e a média', '}', 'else', '{', '    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira o nome e a pasta.");', '}'], 0.6, 1.4, 12.1, 3.1, 15, 'middle');
  passos(s, ['Arrume a margem: Ctrl + K e, em seguida, Ctrl + D', 'Execute com o nome errado', 'Volte para "tempos.csv" e execute de novo'], 0.6, 4.7, 7.4, 0.62, 0.7, 17.5);
  cartao(s, 8.3, 4.7, 4.4, 2.02, { fill: LAR, sombra: false });
  txt(s, 'A mensagem diz o que aconteceu e o que fazer.', { x: 8.6, y: 4.7, w: 3.85, h: 2.02, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('9 min. A chave abre antes da leitura e fecha no fim do programa. Com o nome errado: Arquivo tempo.csv não encontrado. Confira o nome e a pasta (execução real). Com o certo, os tempos voltam. Se a pergunta ficar depois do ReadAllLines, a exceção continua. Sobrou uma chave? Clique ao lado de cada uma: o Visual Studio destaca o par.');

  s = novo('CONTEUDO', COR);
  s.addText('O pacote: uma peça feita por outra pessoa', { placeholder: 'title' });
  txt(s, 'O site do campeonato pede o placar em um formato chamado JSON:', { x: 0.6, y: 1.35, w: 12.1, h: 0.5, fontSize: 20, valign: 'middle' });
  consoleTela(s, ['[[300,450,200],[250,500,400]]'], 0.6, 1.95, 12.1, 0.95, 26);
  [['Escrever tudo à mão', 'Dá, com Write. E com 100 jogadores?', 'FaPencilAlt', C.accent5], ['Usar uma peça pronta', 'Alguém já fez, testou e distribui.', 'FaPuzzlePiece', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 3.2, 5.95, 1.35);
    circuloIcone(s, b[2], x + 0.3, 3.45, 0.85, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, color: b[3], fontSize: 21, breakLine: true } }, { text: b[1] }], { x: x + 1.4, y: 3.2, w: 4.4, h: 1.35, fontSize: 18, valign: 'middle' });
  });
  tabela(s, [['Palavra', 'O que é'], ['Pacote', 'O jeito de distribuir a peça. No .NET, pelo NuGet'], ['Dependência', 'Uma peça da qual o seu programa precisa para funcionar']], 0.6, 4.85, 12.1, [2.9, 9.2], { tam: 20, rowH: 0.6, negritoCol0: true });
  s.addNotes('Demonstração do docente, 10 min com os slides 43 e 44. A turma preenche a tabela da Parte E. Compare com um acessório de videogame de outra empresa: instala, usa e precisa saber qual versão serve. Abra o projeto Demonstracao_Pacote.');

  s = novo('CONTEUDO', COR);
  s.addText('Instalar, usar e registrar', { placeholder: 'title' });
  passos(s, ['Projeto > Gerenciar Pacotes do NuGet...', 'Guia Procurar: o nome do pacote', 'Leia o autor, a versão e a licença', 'Instalar'], 0.6, 1.45, 5.4, 0.74, 0.88, 17);
  await imagem(s, AI('vs_pacote_codigo.png'), 6.3, 1.45, 6.4, 2.2, 'O programa com using Newtonsoft.Json e duas linhas com JsonConvert.SerializeObject');
  await imagem(s, T('vs_24_pacote_no_csproj.png'), 6.3, 3.85, 6.4, 2.85, 'O arquivo do projeto, com a linha PackageReference marcada');
  cartao(s, 0.6, 5.1, 5.4, 1.6, { fill: LAR, sombra: false });
  txt(s, 'O .csproj guarda o nome e a versão. Outro computador lê essa linha e baixa a mesma peça.', { x: 0.9, y: 5.1, w: 4.8, h: 1.6, fontSize: 18.5, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('Capturas reais do código e do .csproj (24/12/2026). No NuGet: Newtonsoft.Json, versão 13.0.4. Antes de clicar em Instalar, mostre o autor, a versão e a licença: são as respostas da tabela. A janela do NuGet segue a documentação da Microsoft e precisa ser conferida no laboratório (PEN-05). Sem internet: Terminal, na pasta do projeto, dotnet add package Newtonsoft.Json --version 13.0.4 --source C:\\LOG\\Pacotes (testado).');

  s = novo('ATIVIDADE', COR);
  s.addText('Parte E: antes de usar um pacote', { placeholder: 'title' });
  tabela(s, [['Pergunta', 'Onde olhar'], ['O que ele faz?', 'Na descrição'], ['Quem fez?', 'No autor'], ['Qual é a versão?', 'Na versão'], ['Qual é a licença? Posso usar?', 'Na licença'], ['Onde ele fica registrado?', 'No arquivo do projeto']], 0.6, 1.5, 7.6, [4.5, 3.1], { tam: 20, rowH: 0.67, negritoCol0: true });
  tresCartoes(s, 8.5, 4.2, 1.5, 1.4, 1.26, [['Confira o nome', 'letra por letra', 'FaSearch', C.accent1], ['Só o indicado', 'pelo docente ou pela empresa', 'FaShieldAlt', C.accent4], ['Respeite o autor', 'usar não é dizer que fez', 'FaUserCheck', C.accent3]], 16);
  destaqueFinal(s, 'Se der para fazer com três linhas suas, vale a pena depender de um pacote?', 5.85, 0.95, 21.5);
  s.addNotes('Respostas: Newtonsoft.Json; transforma dados em texto JSON; James Newton-King; 13.0.4; MIT; no .csproj, na linha PackageReference. Para três linhas, não vale: cada dependência precisa ser baixada, atualizada e conferida. Vale para algo grande e bem testado. O Monitor de Turno não usa pacote. Para o docente: o .NET tem o System.Text.Json, sem pacote.');

  // ===== E6 — Desafio (45 a 54)
  const DES = 'Desafio da SA3';
  pres.addSection({ title: DES });
  const SA3 = TELA('SA3_MonitorDeTurno_aula13'), SEMARQ = TELA('SA3_MonitorDeTurno_aula13', 2);
  s = novo('CONTEUDO', DES);
  s.addText('A tela que a supervisão quer ver', { placeholder: 'title' });
  txt(s, 'Com o arquivo do turno', { x: 0.6, y: 1.3, w: 8, h: 0.42, fontSize: 18, bold: true, color: C.accent3, valign: 'middle' });
  consoleTela(s, trecho(SA3, 'Opção: 4', 'Alertas'), 0.6, 1.75, 12.1, 2.75, 16);
  txt(s, 'Sem o arquivo', { x: 0.6, y: 4.65, w: 8, h: 0.42, fontSize: 18, bold: true, color: C.accent4, valign: 'middle' });
  const iq = SEMARQ.findIndex((l) => l.startsWith('Opção: 4'));
  consoleTela(s, SEMARQ.slice(iq, iq + 2).concat(['', '1 - Registrar leituras', '...']), 0.6, 5.08, 12.1, 1.75, 14.5);
  s.addNotes('E6, 3 min. Telas reais da solução. Pergunte: o que muda para quem é da supervisão, em relação à Aula 12? A tabela é a mesma. Agora dá para trocar o turno sem chamar ninguém. Sem o arquivo, o programa avisa e volta ao menu: não fecha. Dados fictícios. Não mostre o código pronto.');

  const PAS = CSVA('Exemplo_PassosDoArquivo', 'passos.csv');
  s = novo('CONTEUDO', DES);
  s.addText('Um exemplo parecido: os passos do grupo', { placeholder: 'title' });
  arquivoTexto(s, 'passos.csv', PAS.slice(0, 6).concat(['...']), 0.6, 1.45, 4.1, 0.46, { tam: 17, numeros: false });
  s.addShape(pres.shapes.RIGHT_ARROW, { x: 4.85, y: 2.85, w: 0.7, h: 0.7, fill: { color: C.accent2 }, line: { type: 'none' }, objectName: 'Seta: vira a tabela' });
  consoleTela(s, TELA('Exemplo_PassosDoArquivo'), 5.7, 1.45, 7.0, 1.95, 15.5);
  tresCartoes(s, 5.7, 7.0, 3.6, 0.88, 0.78, [['A tabela é a da Aula 12', '', 'FaTable', C.accent1], ['Os números agora vêm do arquivo', '', 'FaFileAlt', C.accent2]], 17);
  destaqueFinal(s, 'Cada linha do arquivo precisa achar o seu lugar na tabela.', 5.75, 1.0, 24);
  s.addNotes('E6, 7 min com os slides 46 a 49. Execute o Exemplo_PassosDoArquivo. O arquivo tem 13 linhas: o cabeçalho e 12 leituras. A tela é real.');

  s = novo('CONTEUDO', DES);
  s.addText('Duas perguntas para cada linha', { placeholder: 'title' });
  await imagem(s, AI('de_quem_e_a_linha.png'), 0.6, 1.4, 12.1, 4.3, 'A linha Bia;2;7800 do arquivo: o nome Bia está no lugar 1 do vetor nomes; o dia 2 fica na coluna 1; o valor vai para passos, linha 1, coluna 1', { moldura: false });
  destaqueFinal(s, [{ text: 'De quem é? ', options: { bold: true, color: C.accent2 } }, { text: 'Procure o nome no vetor.    ' }, { text: 'Qual coluna? ', options: { bold: true, color: C.accent1 } }, { text: 'O dia menos 1.' }], 5.95, 0.85, 22);
  s.addNotes('É a mesma ideia do passo 4 da AT03. A linha 5 do arquivo, Bia;2;7800, vai para passos[1, 1]. Peça que um aluno faça o caminho com outra linha.');

  s = novo('CONTEUDO', DES);
  s.addText('O caminho inteiro', { placeholder: 'title' });
  caminhoDoArquivo(s);
  tresCartoes(s, 8.8, 3.9, 1.35, 1.42, 1.28, [['Pergunta', 'O arquivo existe?', 'FaQuestion', C.accent2], ['Lê e guarda', 'Uma volta por linha', 'FaSyncAlt', C.accent1], ['Mostra', 'A tabela da Aula 12', 'FaTable', C.accent3]], 17);
  cartao(s, 8.8, 5.65, 3.9, 1.2, { fill: LAR, sombra: false });
  txt(s, 'A tabela não sabe de onde vieram os números.', { x: 9.05, y: 5.65, w: 3.45, h: 1.2, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('É o fluxograma do arquivo Atividades/drawio/Exemplo_LerPassos.drawio, resumido para caber no slide. Siga com o dedo uma volta do laço. O exemplo dos passos ainda não tem a pergunta do arquivo no código: ela é a Parte D do desafio. A imagem com a resposta do Monitor está em Gabaritos/img/at05_ler_coletor.png.');

  s = novo('CONTEUDO', DES);
  s.addText('Dos passos para as prensas', { placeholder: 'title' });
  tabela(s, [['No exemplo dos passos', 'No Monitor de Turno'], ['nomes', 'prensas'], ['passos: int[,]', 'tabela: qual tipo guarda 72,5?'], ['pessoas e pessoa', 'Quem são as linhas da tabela?'], ['dia', 'Cada coluna é o quê?'], ['valor, com Convert.ToInt32', 'temperatura: ela vem com ponto']], 0.6, 1.5, 12.1, [5.5, 6.6], { tam: 22, rowH: 0.68 });
  destaqueFinal(s, [{ text: 'O problema tem a mesma forma. ', options: { bold: true, color: C.accent2 } }, { text: 'Deixe o Exemplo_PassosDoArquivo aberto e troque uma coisa por vez.' }], 5.85, 0.95, 18.5);
  s.addNotes('Respostas, que ficam para o caderno: double[,]; maquinas e maquina; hora; Convert.ToDouble, com CultureInfo.InvariantCulture. Não escreva o código do Monitor.');

  aberturaAtividade(DES, { n: 5, titulo: 'O Monitor lê o arquivo do coletor', formato: 'AT05 · individual · 60 min', icone: 'FaIndustry',
    ensinado: ['Usar um arquivo num projeto real', 'Trocar os dados sem mudar o programa', 'Preparar o programa para a falta do arquivo'],
    ferramenta: ['Visual Studio', 'Terminal, com o Git', 'Exemplo_PassosDoArquivo, aberto ao lado'],
    esperado: ['Os dois turnos certos', 'O aviso e o menu de volta, sem o arquivo', 'O quinto commit da SA3'],
    conduzir: 'A começo e arquivo (10), B ler (14), C matriz (16), D arquivo ausente (10), E testes e commit (10).',
    notas: 'E6, 60 min. Quando alguém chamar, pergunte primeiro: o que a mensagem diz? Onde você já procurou? (LOG-CS04). Todas as exceções de hoje estão no Material Teórico, seção 14. A AT07 é para quem não terminou a Parte B em 24 min, ou desde o começo, para quem combinou essa adequação. Conferência V1 a V6: Critérios, seção 2.' });

  s = novo('ATIVIDADE', DES);
  s.addText('Partes A e B: o arquivo e a leitura', { placeholder: 'title' });
  parte(s, 0.6, 'Parte A · 10 min', 'O começo', ['Opção 4: o total é 5?', 'Faça o ajuste da Etapa 2 e grave um commit', 'Copie o CSV do turno A para a pasta do projeto', 'Propriedades: Copiar sempre', 'Em que campo estão a prensa, a hora e a temperatura?'], C.accent1, 5.95, 19);
  parte(s, 6.75, 'Parte B · 14 min', 'Ler e mostrar', ['O nome do arquivo numa variável, depois de horas', 'No começo da opção 4: leia as linhas', 'Mostre quantas leituras há, sem o cabeçalho', 'No laço: corte a linha e mostre, por exemplo, “P-03, hora 1: 61.0”', 'Execute: 12 mensagens e a tabela antiga?'], C.accent2, 5.95, 19);
  s.addNotes('Parte A: 13 linhas; prensa em campos[0], hora em campos[1], temperatura em campos[2]. Quem não vê o total 5 recebe o PontoDePartida_Etapa2. Se o ajuste da Etapa 2 passar de 5 min, fica para o fim. Passe olhando o Copiar sempre. Parte B: o laço começa na 1; a matriz do código continua lá, por enquanto.');

  s = novo('ATIVIDADE', DES);
  s.addText('Partes C e D: a matriz e o aviso', { placeholder: 'title' });
  parte(s, 0.6, 'Parte C · 16 min', 'Do arquivo para a matriz', ['using System.Globalization; no começo', 'Apague a tabela escrita no código', 'Na opção 4, crie a tabela vazia', 'Converta a hora e a temperatura, que tem ponto', 'Procure a prensa e guarde o valor', 'Apareceu 610,0? Olhe a conversão'], C.accent1, 5.95, 19);
  parte(s, 6.75, 'Parte D · 10 min', 'Se o arquivo faltar', ['No papel: a pergunta vem antes ou depois da leitura?', 'O if abraça a opção 4 inteira', 'No else, o aviso para a supervisão', 'Ctrl + K e Ctrl + D: a margem mostra se as chaves estão certas', 'Execute: a tabela continua certa?'], C.accent2, 5.95, 19);
  s.addNotes('Parte C: 610,0 e 12 alertas é a falta do CultureInfo.InvariantCulture (teste real). Uma prensa toda com 0,0: o nome do arquivo está diferente do vetor. Fora dos limites: faltou o hora - 1. Parte D: a pergunta vem antes. Mensagem: Arquivo leituras_turno.csv não encontrado. Confira se o coletor gravou o arquivo. As partes A a C já formam um programa que lê o arquivo: quem parar aqui grava o commit e faz a D no início da Aula 14.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte E: quatro testes', { placeholder: 'title' });
  tabela(s, [['', 'O que fazer', 'O que precisa aparecer'], ['1', 'Turno A: opção 4, duas vezes', 'A tela esperada, com o total 5, nas duas'], ['2', 'Turno B: troque só o arquivo. Opção 4', 'Médias 70,0, 65,0 e 69,5. Total 6'], ['3', 'Outro nome na variável: leituras_manha.csv', 'O aviso e, embaixo, o menu'], ['4', 'Sem o arquivo: opção 1, com 68; 72,5; 91; 64,5. Depois 2', 'Média 74,0 e 2 alertas']],
    0.6, 1.5, 12.1, [0.5, 6.9, 4.7], { tam: 18, rowH: 0.78, negritoCol0: true });
  destaqueFinal(s, [{ text: 'Terminou? ', options: { bold: true, color: C.accent2 } }, { text: 'Volte o nome certo, copie de novo o arquivo do turno A e execute mais uma vez.' }], 5.75, 1.0, 20);
  s.addNotes('10 min com o próximo slide. No teste 2, os alertas são 4, 2 e 0; por hora, 1, 1, 2 e 2 (execução real). Se o turno B não aparecer, o aluno trocou outro arquivo ou falta o Copiar sempre. O teste 4 mostra que as outras opções não dependem do arquivo.');

  s = novo('ATIVIDADE', DES);
  s.addText('Grave e confira', { placeholder: 'title' });
  terminal(s, ['PS LOG\\SA3_MonitorDeTurno> git status', 'PS LOG\\SA3_MonitorDeTurno> git add .', 'PS LOG\\SA3_MonitorDeTurno> git commit -m "Leitura do arquivo do coletor"', 'PS LOG\\SA3_MonitorDeTurno> git log --oneline'], 0.6, 1.45, 12.1, 1.55, 16);
  cartao(s, 0.6, 3.2, 7.4, 3.5);
  txt(s, 'Confira antes de chamar', { x: 0.9, y: 3.32, w: 6.8, h: 0.45, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, ['O arquivo no projeto, com Copiar sempre', 'A opção 4 lê e diz quantas leituras há', 'Os dois turnos certos, só trocando o arquivo', 'Sem o arquivo: aviso e menu', 'Sei explicar linhas, campos, hora - 1 e o ponto', '5 commits, tudo gravado'].flatMap((t, i, a) => [{ text: `V${i + 1}  `, options: { bold: true, color: C.accent1 } }, { text: t, options: { breakLine: i < a.length - 1 } }]), { x: 0.9, y: 3.82, w: 6.9, h: 2.8, fontSize: 18, paraSpaceAfter: 5, valign: 'middle' });
  cartao(s, 8.3, 3.2, 4.4, 1.65);
  txt(s, [{ text: 'O que entra no commit', options: { bold: true, color: C.accent1, fontSize: 18, breakLine: true } }, { text: 'O programa, o .csproj e o arquivo CSV.' }], { x: 8.6, y: 3.2, w: 3.85, h: 1.65, fontSize: 17, valign: 'middle', paraSpaceAfter: 3 });
  cartao(s, 8.3, 5.05, 4.4, 1.65, { line: C.accent3 });
  txt(s, [{ text: 'Terminou antes?', options: { bold: true, color: C.accent3, fontSize: 18, breakLine: true } }, { text: 'Atividade 6: o placar em JSON, com um pacote.' }], { x: 8.6, y: 5.05, w: 3.85, h: 1.65, fontSize: 17, valign: 'middle', paraSpaceAfter: 3 });
  s.addNotes('Deixe este slide na tela no fim da AT05. O git status mostra modified no Program.cs e no .csproj, que guarda o Copiar sempre, e o CSV em Untracked files. O commit responde 3 files changed. Quem gravou o ajuste da Etapa 2 em separado tem mais de 5 commits. O texto completo de V1 a V6 está no caderno. AT06, 15 min, em LOG\\Aula13, fora da pasta da SA3; precisa de internet ou do plano B do pacote.');

  // ===== E7 — Fechamento (55 a 58)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('“Apaga essa linha?”', { placeholder: 'title' });
  codigo(s, ['P-07;3;91.0;11.6'], 0.6, 1.45, 5.6, 1.0, 26, 'middle');
  cartao(s, 0.6, 2.7, 12.1, 1.5, { fill: LAR, sombra: false });
  txt(s, '“Essa leitura assustou todo mundo. Apaga essa linha do arquivo, para o relatório ficar bonito.”', { x: 0.95, y: 2.7, w: 11.4, h: 1.5, fontSize: 23, italic: true, color: C.text2, valign: 'middle' });
  tresAoLado(s, 4.5, 1.3, [['Quem usa', 'este arquivo para decidir?', 'FaUsers', C.accent1], ['Se for verdade', 'o que a linha está avisando?', 'FaExclamationTriangle', C.accent4], ['Se for erro', 'o que fazer com ela?', 'FaSearch', C.accent2]], 16.5);
  destaqueFinal(s, 'O que você responde?', 6.05, 0.75, 25);
  s.addNotes('E7, 4 min. Cidadania e Ética (PC p. 28). Um minuto em dupla e duas ou três respostas. Ponto de chegada: o arquivo é o registro do turno; não se apaga nem se muda. Se a leitura parece errada, avisa-se e pede-se a verificação do sensor e da prensa. Se for verdadeira, apagar esconde um risco para quem trabalha na máquina. Para testar, usa-se uma cópia. Situação fictícia.');

  s = novo('CONTEUDO', FE);
  s.addText('O quadro: o que já lê o arquivo?', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.4, 3.75, [['Gravar o relatório', 'Linha com defeito no arquivo'], [], ['Ler o arquivo do coletor', 'Avisar se o arquivo faltar', 'Commit de hoje']]);
  cartao(s, 8.3, 1.5, 4.4, 3.75);
  txt(s, 'O que a gente aprendeu', { x: 8.6, y: 1.65, w: 3.9, h: 0.5, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['O programa é um. Os dados são outros.', 'A linha 0 é o cabeçalho.', 'O campo é texto até ser convertido.', 'Do arquivo, o número vem com ponto.', 'Pergunte antes de ler.']), { x: 8.6, y: 2.25, w: 3.9, h: 2.9, fontSize: 17, paraSpaceAfter: 5 });
  destaqueFinal(s, 'O que ficou em Fazendo é a primeira tarefa da Aula 14.', 5.6, 1.0, 22);
  s.addNotes('E7, 4 min. Cada grupo move os cartões: só vai para Feito o que todos terminaram e testaram. Recolha os quadros ou prenda na parede.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei achar uma linha e um campo de um arquivo CSV.', '', '', ''], ['2. Sei ler um arquivo e cortar cada linha em campos.', '', '', ''], ['3. Sei converter um número que está com ponto.', '', '', ''], ['4. Sei perguntar se o arquivo existe antes de ler.', '', '', ''], ['5. Meu Monitor mostra a tabela do arquivo do coletor, com o commit gravado.', '', '', '']],
    0.6, 1.5, 12.1, [7.9, 1.4, 1.4, 1.4], { tam: 19, rowH: 0.68 });
  [['Verde: sei fazer sozinho', C.accent3], ['Amarelo: sei com ajuda', 'B78900'], ['Vermelho: ainda não sei', C.accent4]].forEach((b, i) => chip(s, b[0], 0.6 + i * 4.1, 6.05, 3.85, b[1]));
  s.addNotes('E7, 4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha, junto com as folhas do portfólio. A Aula 14 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: o relatório do turno', { placeholder: 'title' });
  s.addText('O Monitor grava um arquivo, e o código é organizado em métodos.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaClipboardList', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Para pensar: a tabela aparece na tela. E se a supervisão quiser guardar?', { x: 0.8, y: 5.55, w: 9, h: 0.9, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 3 min. Aula 14 (plano de ensino, linha LOG-A014): gravar o relatório, tratar a linha com defeito e organizar o programa em métodos. É a entrega da Etapa 3. Peça que guardem a pasta LOG inteira.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  await aparecerAoClicar(SAIDA, 24, NOMES_CH);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
