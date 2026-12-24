// Gera a apresentação da Aula 16 de LOG (LOG-A016): Aula_016/Apresentacao.pptx
// Uso: node slides_log_a016.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código, telas e respostas do Git lidos das execuções reais (codigo_a016.py, 24/12/2026);
// a imagem do Visual Studio é captura real de 24/12/2026 (figuras_a016.py).
// Os níveis das cartas, os achados dos turnos e as respostas da prova ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_016');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a016_slides');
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
pres.title = 'LOG — Aula 16: entrega e apresentação';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A016';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 16 — Entrega e apresentação · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
  const lista = ['FaCloud', 'FaCloudUploadAlt', 'FaCloudDownloadAlt', 'FaGlobe', 'FaUserPlus', 'FaUsb', 'FaEnvelope', 'FaDesktop', 'FaImage', 'FaIdCard', 'FaHandshake', 'FaQuoteRight', 'FaLink', 'FaBookOpen', 'FaDoorOpen', 'FaWifi', 'FaClock', 'FaFolderOpen', 'FaMobileAlt', 'FaHandsHelping', 'FaQuestion', 'FaRobot', 'FaUtensils',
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
    'FaStepForward', 'FaStop', 'FaDotCircle', 'FaTable', 'FaMedal', 'FaBatteryFull', 'FaPen', 'FaFilter', 'FaRoute', 'FaSortAmountDown', 'FaHandPointUp', 'FaLevelDownAlt', 'FaFlagCheckered', 'FaCar', 'FaGasPump', 'FaComments', 'FaUserSecret', 'FaClipboardCheck', 'FaRedo', 'FaPaperPlane', 'FaTshirt', 'FaInfinity', 'FaSyncAlt', 'FaColumns', 'FaStickyNote', 'FaRoad', 'FaStopCircle', 'FaKey', 'FaUser', 'FaHandRock', 'FaPlusCircle', 'FaMinusCircle', 'FaCrown', 'FaBullhorn', 'FaWalking', 'FaSnowboarding', 'FaChartBar', 'FaEraser', 'FaFileCsv', 'FaFileExcel', 'FaCut', 'FaGlobeAmericas', 'FaDownload', 'FaShieldAlt', 'FaBalanceScale', 'FaTrashAlt', 'FaPuzzlePiece', 'FaUserShield', 'FaDatabase', 'FaTicketAlt', 'FaHeadset', 'FaSuitcase', 'FaBroom', 'FaMagic', 'FaBox', 'FaPrint', 'FaSignature', 'FaBlender', 'FaVolleyballBall', 'FaUserFriends', 'FaCommentDots', 'FaGithub', 'FaRulerCombined', 'FaSpellCheck'];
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
  const re = /(\/\/.*$)|(\$?"[^"]*"?|'[^']*')|\b(int|double|string|const|bool|void|out|true|false|new|using)\b|\b(Console|Convert|File|CultureInfo)\b|\b([A-Z][A-Za-z0-9]*)(?=\()|\b(\d+(?:\.\d+)?)\b|\b(if|else|while|for|return)\b|\b([A-Za-z][A-Za-z0-9]*)\b/g;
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

// ---------- Aula 16: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a016', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a016_telas', n);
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


// Várias linhas de "texto do problema" com um valor grande: usado nas caixas do jogo.
function maquina(s, x, y, w, h, nome, entra, sai) {
  const q = w * 0.36, xm = x + (w - q) / 2;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: xm, y, w: q, h, rectRadius: 0.15, fill: { color: C.accent1 }, line: { type: 'none' }, objectName: 'Caixa ' + nome });
  txt(s, nome, { x: xm, y, w: q, h, fontSize: 24, bold: true, color: C.background1, align: 'center', valign: 'middle' });
  [[x, entra, C.accent2], [xm + q, sai, C.accent3]].forEach((b, i) => {
    const l = (w - q) / 2;
    txt(s, b[1], { x: b[0], y, w: l - 0.55, h, fontSize: 26, bold: true, color: b[2], align: i ? 'right' : 'center', valign: 'middle' });
    s.addShape(pres.shapes.RIGHT_ARROW, { x: i ? b[0] + 0.1 : b[0] + l - 0.6, y: y + h / 2 - 0.22, w: 0.5, h: 0.44, fill: { color: b[2] }, line: { type: 'none' }, objectName: i ? 'Seta: sai' : 'Seta: entra' });
  });
}

// O fluxograma do Exemplo_LinhaComDefeito.drawio, desenhado no slide para a letra ficar legível no projetor.
function caminhoDaLinha(s) {
  const c1 = 2.1, c2 = 5.75, c3 = 9.35, S = pres.shapes;
  const no = (forma, t, cx, cy, w, h, fundo, linha) => s.addText(t, { shape: forma, x: cx - w / 2, y: cy - h / 2, w, h, fill: { color: fundo }, line: { color: linha, width: 1.25 }, fontSize: 14, color: C.text1, align: 'center', valign: 'middle', margin: 0, objectName: 'Fluxograma: ' + t });
  const reta = (x1, y1, x2, y2, ponta) => s.addShape(S.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), flipH: x2 < x1, flipV: y2 < y1, line: { color: C.accent5, width: 1.75, endArrowType: ponta ? 'triangle' : 'none' }, objectName: 'Seta do fluxograma' });
  const rot = (t, x, y) => txt(s, t, { x, y, w: 0.55, h: 0.28, fontSize: 14, bold: true, color: C.accent2, valign: 'middle' });
  const V = ['DDF0DF', C.accent3], P = ['DCE8F8', C.accent1], D = [LAR, C.accent2], E = ['FFF2C9', 'B78900'];
  no(S.FLOWCHART_TERMINATOR || S.ROUNDED_RECTANGLE, 'Início', c1, 1.55, 1.5, 0.4, ...V);
  no(S.RECTANGLE, 'Ler as linhas.  i = 1', c1, 2.25, 2.7, 0.46, ...P);
  no(S.DIAMOND, 'i < quantidade\nde linhas?', c1, 3.35, 3.0, 1.05, ...D);
  no(S.RECTANGLE, 'Montar o relatório', c1, 4.45, 2.7, 0.46, ...P);
  no(S.PARALLELOGRAM, 'Mostrar o relatório', c1, 5.2, 2.7, 0.46, ...E);
  no(S.PARALLELOGRAM, 'Gravar o relatório', c1, 5.95, 2.7, 0.46, ...E);
  no(S.FLOWCHART_TERMINATOR || S.ROUNDED_RECTANGLE, 'Fim', c1, 6.62, 1.5, 0.4, ...V);
  no(S.RECTANGLE, 'Cortar a linha no ;', c2, 3.35, 2.7, 0.46, ...P);
  no(S.DIAMOND, 'O valor vira\nnúmero?', c2, 4.4, 2.9, 1.05, ...D);
  no(S.RECTANGLE, 'Achar a pessoa e guardar', c2, 5.4, 2.7, 0.46, ...P);
  no(S.RECTANGLE, 'i = i + 1', c2, 6.12, 2.7, 0.42, ...P);
  no(S.PARALLELOGRAM, 'Mostrar: linha ignorada', c3, 4.4, 2.8, 0.5, ...E);
  no(S.RECTANGLE, 'ignoradas = ignoradas + 1', c3, 5.4, 2.7, 0.46, ...P);
  reta(c1, 1.75, c1, 2.02, true); reta(c1, 2.48, c1, 2.825, true); reta(c1, 3.875, c1, 4.22, true); reta(c1, 4.68, c1, 4.97, true); reta(c1, 5.43, c1, 5.72, true); reta(c1, 6.18, c1, 6.42, true);
  reta(c1 + 1.5, 3.35, c2 - 1.35, 3.35, true); reta(c2, 3.58, c2, 3.875, true); reta(c2, 4.925, c2, 5.17, true); reta(c2, 5.63, c2, 5.91, true);
  reta(c2 + 1.45, 4.4, c3 - 1.35, 4.4, true); reta(c3, 4.65, c3, 5.17, true); reta(c3, 5.63, c3, 6.12); reta(c3, 6.12, c2 + 1.35, 6.12, true);
  reta(c2, 6.33, c2, 6.68); reta(c2, 6.68, 10.95, 6.68); reta(10.95, 6.68, 10.95, 2.65); reta(10.95, 2.65, c1, 2.65, true);   // volta do laço
  rot('Sim', 3.75, 3.04); rot('Não', c1 + 0.12, 3.88); rot('Sim', c2 + 0.12, 4.9); rot('Não', 7.35, 4.09);
}
const GIT = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a016', 'execucoes.json'), 'utf8')).git;
const saidaDe = (passos, comeco, qual = 0) => passos.filter((p) => p.comando.startsWith(comeco))[qual].saida.replace(/\t/g, '        ').replace(/\s+$/, '').split('\n');
const NIV = ['C0392B', 'B78900', '0B4F9C', '2E8B57'];

// Cartões lado a lado, com ícone (ou número) em cima.
function emLinha(s, y, h, itens, o = {}) {
  const n = itens.length, vao = 0.2, w = (12.1 - vao * (n - 1)) / n;
  itens.forEach((b, i) => {
    const x = 0.6 + i * (w + vao);
    cartao(s, x, y, w, h, { line: b[3] });
    if (o.numeros) selo(s, i + 1, x + w / 2 - 0.45, y + 0.25, 0.9, b[3]); else circuloIcone(s, b[2], x + w / 2 - 0.45, y + 0.25, 0.9, b[3]);
    txt(s, b[0], { x: x + 0.12, y: y + 1.25, w: w - 0.24, h: 0.75, fontSize: o.tamT || 19, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.15, y: y + 2.05, w: w - 0.3, h: h - 2.2, fontSize: o.tam || 16.5, align: 'center' });
  });
}
function secao(s, titulo, sub, ic, notas) {
  s.addText(titulo, { placeholder: 'title' });
  s.addText(sub, { placeholder: 'subtitulo' });
  circuloIcone(s, ic, 10.0, 2.45, 2.3, C.accent2);
  s.addNotes(notas);
}
// Linhas com número, título e texto, uma embaixo da outra.
function linhas(s, y, h, passo, itens, o = {}) {
  itens.forEach((b, i) => {
    const yy = y + i * passo, cor = b[2] || C.accent1;
    cartao(s, 0.6, yy, 12.1, h, { line: b[2] });
    selo(s, b[3] || i + 1, 0.85, yy + (h - 0.62) / 2, 0.62, cor);
    txt(s, b[0], { x: 1.75, y: yy, w: o.wT || 3.4, h, fontSize: o.tamT || 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, b[1], { x: 1.75 + (o.wT || 3.4) + 0.1, y: yy, w: 10.7 - (o.wT || 3.4), h, fontSize: o.tam || 18, valign: 'middle' });
  });
}

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Abertura (1 a 6)
  const AB = 'O dia da entrega';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 16', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Hoje você mostra o que fez', { placeholder: 'title' });
  s.addText('Entrega e apresentação do Monitor de Turno', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Mostrar', 'Provar', 'Entregar'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 18, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, 15 min com os slides 1 a 6. Aula de fechamento da SA3, com a avaliação somativa. Não há conteúdo novo de programação. Os níveis das cartas, os achados dos turnos e as respostas da prova ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', AB);
  s.addText('O que o semáforo da Aula 15 mostrou', { placeholder: 'title' });
  tabela(s, [['A frase', 'Para lembrar'], ['1. Commit e push', 'O commit guarda aqui. O push envia para lá'], ['2. Criar o repositório e enviar', 'Primeira vez: remote, branch e push -u. Depois, só git push'], ['3. O README', 'O que faz, como executar, o que digitar, o que aparece, quem fez'], ['4. O que não vai para a nuvem', 'Senha e dado pessoal. Apagar depois não resolve'], ['5. O Monitor no GitHub', 'O site mostra o README e as quatro etapas']],
    0.6, 1.5, 12.1, [4.4, 7.7], { tam: 19, rowH: 0.66, negritoCol0: true });
  destaqueFinal(s, 'Agora leia a sua folha: qual é o ajuste para fazer hoje?', 5.85, 0.95, 22);
  s.addNotes('E1, 7 min com a devolutiva. Devolva as folhas da Etapa 4: dois minutos de leitura em silêncio, e cada um marca com um círculo o ajuste de hoje. Reveja só a frase com mais vermelhos. Se for a 1: "se eu apagar este computador agora, o que sobra do seu projeto?".');

  s = novo('CONTEUDO', AB);
  s.addText('O Monitor em oito aulas', { placeholder: 'title' });
  [['9', 'O menu repete', 'while'], ['10', 'Recusa leitura errada', 'for'], ['11', 'Guarda as leituras', 'vetor'], ['12', 'Mostra a tabela', 'matriz'], ['13', 'Lê o arquivo', 'CSV'], ['14', 'Grava o relatório', 'métodos'], ['15', 'Vai para a nuvem', 'README'], ['16', 'É entregue', 'hoje']].forEach((b, i) => {
    const x = 0.6 + i * 1.525, cor = i === 7 ? C.accent2 : C.accent1, h = 1.55 + i * 0.33, y = 5.45 - h;
    s.addShape(pres.shapes.RECTANGLE, { x, y, w: 1.42, h, fill: { color: i === 7 ? 'FDEBD9' : 'EEF3F9' }, line: { color: cor, width: 1.5 }, objectName: 'Degrau da aula ' + b[0] });
    txt(s, 'Aula ' + b[0], { x, y: y + 0.08, w: 1.42, h: 0.36, fontSize: 15, bold: true, color: cor, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.06, y: y + 0.46, w: 1.3, h: 0.68, fontSize: 14, align: 'center', valign: 'middle' });
    txt(s, b[2], { x, y: 5.08, w: 1.42, h: 0.34, fontSize: 14, bold: true, color: C.accent5, align: 'center', valign: 'middle' });
  });
  destaqueFinal(s, 'O que o programa não fazia antes de cada aula?', 5.75, 0.95, 23);
  s.addNotes('E1, 2 min. Aponte cada degrau e deixe a turma responder. Hoje não entra nada novo no programa. A tabela completa está no Material Teórico, seção 1.');

  s = novo('CONTEUDO', AB);
  s.addText('Quando um programa está pronto para entregar?', { placeholder: 'title' });
  tresAoLado(s, 1.65, 2.1, [['Dados novos', 'Funciona com um turno que eu nunca vi?', 'FaDatabase', C.accent1], ['Outra pessoa', 'Alguém consegue usar sem me perguntar?', 'FaUsers', C.accent3], ['Explicação', 'Eu sei dizer o que cada parte faz?', 'FaComments', C.accent2]], 18);
  cartao(s, 0.6, 4.1, 12.1, 1.2, { fill: C.background2, sombra: false });
  txt(s, '“No meu computador funciona.”', { x: 0.9, y: 4.1, w: 11.5, h: 1.2, fontSize: 28, italic: true, bold: true, color: C.accent5, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Hoje você responde às três: na apresentação e na prova.', 5.65, 1.05, 23);
  s.addNotes('E1, 1 min. "No meu computador funciona" responde só um pedaço da primeira pergunta. A apresentação trabalha a segunda e a terceira; a prova, a primeira e a terceira.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Que nível é este código?', 'Jogo, equipes de quatro', '15 min', 'FaGamepad', C.accent3],
    ['O último ajuste', 'No seu código', '15 min', 'FaBroom', C.accent1],
    ['O meu roteiro', 'Com um turno novo', '13 min', 'FaRoute', C.accent1],
    ['A apresentação', 'Em bancas de quatro', '35 min', 'FaMicrophone', C.accent3],
    ['A prova prática', 'Individual', '80 min', 'FaClipboardCheck', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.7, w: 1.4, h: 0.85, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'A prova não pede código novo: ela usa o programa que você já fez.', 5.5, 0.95, 22);
  s.addNotes('E1, 2 min. Diga logo que a prova não pede código novo: isso baixa a ansiedade. Quem terminar a AT05 antes faz a AT06 (quem é o cestinha?). Quem tem o Monitor incompleto usa a AT07, por indicação do docente.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Abrir', '15 min', 'A sua folha e o ajuste', C.accent1, 'FaRedo'],
    ['Preparar', '30 min', 'A rubrica e o último ajuste', C.accent3, 'FaGamepad'],
    ['Apresentar', '55 min', 'Cinco minutos para cada um', C.accent3, 'FaMicrophone'],
    ['Prova', '85 min', 'O turno novo e a entrega', C.accent2, 'FaClipboardCheck'],
    ['Fechar', '40 min', 'Correção e autoavaliação', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.5, { line: i === 3 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.75, 1.85, 0.8, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.75, w: 2.2, h: 0.5, fontSize: 20, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.25, w: 2.2, h: 0.42, fontSize: 18, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.12, y: 3.8, w: 2.06, h: 1.15, fontSize: 17, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois da apresentação (não conta na carga horária)', 2.5, 5.45, 8.3, C.accent5);
  destaqueFinal(s, 'Crie a pasta LOG\\Aula16. Ainda não enviou o projeto? git push agora.', 6.02, 0.8, 19);
  s.addNotes('E1, 3 min. E1 15 + E2 30 + E3 55 + E4 85 + E5 40 = 225 min letivos. O intervalo de 15 min fica entre a E3 e a E4. Enquanto a turma copia a pasta, veja quem não enviou o projeto na Aula 15.');

  // ===== E2 — A rubrica (7 a 16)
  const RU = 'Que nível é este código?';
  pres.addSection({ title: RU });
  s = novo('ESCURO', RU);
  secao(s, 'Que nível é este código?', 'Quatro pessoas fizeram o mesmo programa', 'FaGamepad', 'E2, 30 min com os slides 7 a 16. Primeiro a rubrica no código dos outros, num jogo; depois, no próprio código.');

  s = novo('CONTEUDO', RU);
  s.addText('Quatro programas, a mesma tela', { placeholder: 'title' });
  consoleTela(s, TELA('AT01_Carta_B'), 0.6, 1.55, 7.2, 2.3, 21);
  [['A', C.accent1], ['B', C.accent1], ['C', C.accent1], ['D', C.accent1]].forEach((b, i) => selo(s, b[0], 8.35 + (i % 2) * 2.2, 1.6 + Math.floor(i / 2) * 1.2, 1.0, b[1]));
  cartao(s, 0.6, 4.25, 12.1, 1.15, { fill: LAR, sombra: false });
  txt(s, 'Se os quatro funcionam, por que um é melhor que o outro?', { x: 0.9, y: 4.25, w: 11.5, h: 1.15, fontSize: 26, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Porque alguém vai ler e mudar esse código depois. Talvez você.', 5.75, 0.95, 22);
  s.addNotes('E2, 1 min. A tela é a da execução real: os quatro programas das cartas foram compilados e mostram exatamente isso. Deixe a turma responder antes de ler a última frase.');

  s = novo('CONTEUDO', RU);
  s.addText('A rubrica: três regras, quatro níveis', { placeholder: 'title' });
  [['O nome diz o que é', 'FaFont'], ['Sem número mágico', 'FaHashtag'], ['Método curto, sem bloco repetido', 'FaCut']].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.35, 3.85, 0.95, { fill: C.background2, sombra: false });
    circuloIcone(s, b[1], x + 0.18, 1.52, 0.6, C.accent1);
    txt(s, b[0], { x: x + 0.95, y: 1.35, w: 2.8, h: 0.95, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  });
  [['4', 'Plenamente desenvolvida', 'As três regras valem no programa inteiro, e a pessoa explica por que ficou assim'],
    ['3', 'Desenvolvida', 'As três regras valem, com um ou dois deslizes pequenos. Outra pessoa entende'],
    ['2', 'Em desenvolvimento', 'Falta uma das três regras, ou os deslizes são muitos. Quem lê precisa perguntar'],
    ['1', 'Não desenvolvida', 'Faltam duas ou três regras. Só quem escreveu entende']].forEach((b, i) => {
    const y = 2.55 + i * 1.08, cor = NIV[3 - i];
    cartao(s, 0.6, y, 12.1, 0.94, { line: cor });
    selo(s, b[0], 0.8, y + 0.12, 0.7, cor);
    txt(s, b[1], { x: 1.75, y, w: 3.2, h: 0.94, fontSize: 18, bold: true, color: cor, valign: 'middle' });
    txt(s, b[2], { x: 5.0, y, w: 7.5, h: 0.94, fontSize: 18, valign: 'middle' });
  });
  s.addNotes('E2, 3 min. Leia os níveis do 1 para o 4. "Qual é a diferença entre o 3 e o 4?" É a explicação. O nível descreve o código, e não a pessoa: ele muda no próximo commit. A rubrica foi escrita a partir do critério LOG-SA3-CR04; os nomes dos níveis são os mesmos da SA1 e da SA2.');

  aberturaAtividade(RU, { n: 1, titulo: 'Que nível é este código?', formato: 'AT01 · equipes de quatro, com cartas · 15 min', icone: 'FaGamepad',
    ensinado: ['As três regras do código limpo', 'Os quatro níveis da rubrica', 'Provar com uma linha do código'],
    ferramenta: ['Um jogo de quatro cartas por equipe', 'Caderno, AT01', 'Sem computador'],
    esperado: ['O nível de cada carta', 'A linha que prova', 'Ouvir quem leu outra carta'],
    conduzir: 'Rubrica (4 min); leitura em silêncio (3); mostrar (2); decidir (3); conferência (3).',
    notas: 'E2, 15 min ao todo, contando a rubrica. Gameficação com regras e pontos (MSEP p. 123). O placar é só do jogo: não vira nota. Arquivo: Atividades/Cartas_da_Rubrica_AT01.pdf, 2 páginas, um jogo por equipe. Respostas: A = 2 (bloco repetido três vezes), B = 4, C = 1 (nomes, números e blocos), D = 3 (o x e o 3 soltos). Gabarito, seção 1.' });

  s = novo('ATIVIDADE', RU);
  s.addText('Como se joga', { placeholder: 'title' });
  passos(s, ['Cada pessoa fica com uma carta: A, B, C ou D', '3 minutos em silêncio: ache um nome ruim, um número solto, um bloco repetido', '2 minutos: cada um mostra o que achou. “Em que linha está?”', '3 minutos: a equipe decide o nível das quatro cartas'], 0.6, 1.5, 7.6, 0.98, 1.14, 18);
  cartao(s, 8.5, 1.5, 4.2, 4.4);
  txt(s, 'Pontos', { x: 8.8, y: 1.65, w: 3.6, h: 0.5, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  [['+2', 'nível certo', C.accent3], ['+1', 'a linha que prova', C.accent3]].forEach((b, i) => {
    selo(s, b[0], 8.8, 2.35 + i * 1.05, 0.8, b[2]);
    txt(s, b[1], { x: 9.8, y: 2.35 + i * 1.05, w: 2.75, h: 0.8, fontSize: 19, valign: 'middle' });
  });
  txt(s, 'Total: 12 pontos', { x: 8.8, y: 4.6, w: 3.6, h: 0.9, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  destaqueFinal(s, 'Cada nível aparece uma vez só.', 6.1, 0.75, 22);
  s.addNotes('8 min. Marque os tempos em voz alta. Para o nível 4, a turma considera que quem escreveu explicou as escolhas. Equipe de três: a carta C fica no meio da mesa. Circule e pergunte sempre: "em que linha está isso?".');

  s = novo('ATIVIDADE', RU);
  s.addText('Conferência: qual linha prova?', { placeholder: 'title' });
  tabela(s, [['Carta', 'O nome diz o que é?', 'Sem número mágico?', 'Sem bloco repetido?', 'Nível', 'A linha que prova'], ...['A', 'B', 'C', 'D'].map((c) => [c, '', '', '', '', ''])], 0.6, 1.5, 12.1, [1.1, 2.2, 2.2, 2.2, 1.1, 3.3], { tam: 19, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'A meta mudou de 15 para 18. Quantas linhas mudam na carta B? E na C?', 5.5, 1.1, 22);
  s.addNotes('3 min. Comece pela C e pela B. Depois, A e D. A = 2: falta a regra 3 inteira. B = 4. C = 1: p, a, a2, aux, o 15 e o 3.0, tudo repetido. D = 3: dois deslizes, o x e o 3. A dúvida é sempre entre A e D: na A, um jogador novo obriga a copiar o bloco. Pergunta final: 1 linha na B; 3 linhas na C. Menos da metade das equipes acertou? Volte ao slide da rubrica antes da AT02.');

  aberturaAtividade(RU, { n: 2, titulo: 'O último ajuste', formato: 'AT02 · individual, no Visual Studio e no Terminal · 15 min', icone: 'FaBroom',
    ensinado: ['Ler o próprio código com a rubrica', 'Achar um número solto', 'Ajustar sem mudar a tela'],
    ferramenta: ['Visual Studio: localizar e renomear', 'Terminal: commit e push', 'A folha do portfólio'],
    esperado: ['O seu nível, com a linha que prova', 'Um ajuste pequeno e testado', 'O commit no site'],
    conduzir: 'Os truques (2 min); Parte A, o meu nível (4); Parte B, um ajuste, commit e push (9).',
    notas: 'E2, 15 min. Um ajuste só: arrumar o programa inteiro agora é arriscado. O caminho de volta é Ctrl + Z até a tela voltar. Se já salvou e fechou, git restore . volta ao último commit e perde o que não foi gravado: faça junto com o aluno. Gabarito, seção 2.' });

  s = novo('ATIVIDADE', RU);
  s.addText('Três truques para ler o próprio código', { placeholder: 'title' });
  linhas(s, 1.55, 1.15, 1.35, [['Leia em voz alta', 'Se dá para falar como uma frase, o nome está bom', C.accent1], ['Procure os números', 'Ctrl + F e digite 70. Ele só pode aparecer na linha da constante', C.accent3], ['E se o valor mudar?', 'O alerta passa a ser em 75 °C. Em quantos lugares você mexe?', C.accent2]], { tam: 20, tamT: 21, wT: 3.5 });
  destaqueFinal(s, 'O 0 que começa um contador e o 1 que soma um não são mágicos.', 5.75, 0.95, 21);
  s.addNotes('1 min. É difícil ver um nome ruim no próprio código, porque a gente sabe o que ele guarda. A resposta da terceira pergunta é: em um lugar. Guia do Visual Studio, seção 23 (localizar) e seção 21 (renomear com Ctrl + R duas vezes).');

  s = novo('ATIVIDADE', RU);
  s.addText('Um número solto aparece em quantos lugares?', { placeholder: 'title' });
  await imagem(s, AI('numero_solto_no_editor.png'), 0.6, 1.35, 6.6, 5.45, 'O código no Visual Studio, com o número 15 marcado em três lugares');
  cartao(s, 7.5, 1.4, 5.2, 2.55);
  txt(s, 'A meta passou para 18', { x: 7.8, y: 1.5, w: 4.6, h: 0.5, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, 'Aqui, são três mudanças. Se você esquecer uma, o programa mente para uma pessoa só. E ninguém percebe.', { x: 7.8, y: 2.05, w: 4.6, h: 1.8, fontSize: 19 });
  codigo(s, ['const int MetaDePontos = 15;'], 7.5, 4.2, 5.2, 0.85, 17, 'middle');
  cartao(s, 7.5, 5.3, 5.2, 1.5, { fill: C.background1 });
  txt(s, 'Com a constante, a mudança é numa linha só.', { x: 7.8, y: 5.3, w: 4.6, h: 1.5, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('1 min. Tela real do Visual Studio 2026, com os números marcados por nós. Mostre no projetor o Ctrl + F com 15. Não use Substituir Tudo: ele troca também o número dentro da linha da constante.');

  s = novo('ATIVIDADE', RU);
  s.addText('O ajuste vai para o GitHub', { placeholder: 'title' });
  passos(s, ['Mude uma coisa só e salve', 'Execute a opção 4: a tela continua igual?', 'Grave, com uma mensagem que diz o que mudou', 'Envie e confira no site'], 0.6, 1.5, 5.4, 0.98, 1.14, 18);
  const aj = GIT.ajuste;
  terminal(s, ['PS SA3_MonitorDeTurno> git add .', 'PS SA3_MonitorDeTurno> git commit -m "Ajuste do README"', 'PS SA3_MonitorDeTurno> git push', ...saidaDe(aj, 'git push').map((l) => l.replace('https://github.com/SEU-USUARIO/monitor-de-turno.git', '.../monitor-de-turno.git'))], 6.3, 1.5, 6.4, 2.75, 14);
  cartao(s, 6.3, 4.5, 6.4, 1.45);
  txt(s, [{ text: 'A tela mudou? ', options: { bold: true, color: C.accent4 } }, { text: 'Ctrl + Z até ela voltar, e tente de novo.' }], { x: 6.6, y: 4.5, w: 5.8, h: 1.45, fontSize: 20, valign: 'middle' });
  destaqueFinal(s, 'Não há nada para ajustar? Mostre a linha que prova e siga.', 6.1, 0.75, 20);
  s.addNotes('9 min. Respostas reais do Git, encurtadas para caber. Aos 5 minutos, avise: quem ainda não executou, execute agora. Peça para escrever a data em "Ajuste feito em", na folha do portfólio.');

  // ===== E3 — A apresentação (17 a 28)
  const AP = 'Cinco minutos para mostrar';
  pres.addSection({ title: AP });
  s = novo('ESCURO', AP);
  secao(s, 'Cinco minutos para mostrar', 'O que a supervisão precisa saber hoje?', 'FaMicrophone', 'E3, 55 min com os slides 17 a 28: apresentação do docente (7), AT03 (13) e AT04 (35). Você apresenta primeiro, de verdade, com o cronômetro na tela. A turma vai imitar o que você fizer.');

  s = novo('CONTEUDO', AP);
  s.addText('Cinco blocos, um minuto cada', { placeholder: 'title' });
  await imagem(s, AI('roteiro_5_minutos.png'), 0.7, 1.45, 11.9, 3.4, 'Os cinco blocos: o problema, o programa, o achado, o código e o repositório, um minuto para cada', { moldura: false });
  tresAoLado(s, 5.15, 1.55, [['Pode ler', 'O roteiro é para usar', 'FaBookOpen', C.accent3], ['Um método só', 'Não mostre o código inteiro', 'FaCode', C.accent1], ['O achado', 'É o bloco mais importante', 'FaSearch', C.accent2]], 16.5);
  s.addNotes('Use este slide como apoio da sua apresentação, com o relatório dos passos. Depois, volte a ele quando a turma escrever o roteiro. Falar bem não é critério: falar baixo, ler ou ficar nervoso não muda nada.');

  s = novo('CONTEUDO', AP);
  s.addText('O exemplo: quem está perto da meta?', { placeholder: 'title' });
  cartao(s, 0.6, 1.45, 12.1, 1.1, { fill: C.background2, sombra: false });
  selo(s, 1, 0.85, 1.67, 0.66, C.accent1);
  txt(s, 'O professor de Educação Física quer saber quem anda 8.000 passos por dia.', { x: 1.8, y: 1.45, w: 10.7, h: 1.1, fontSize: 21, valign: 'middle' });
  selo(s, 2, 0.85, 3.05, 0.66, C.accent1);
  consoleTela(s, TELA('Exemplo_Apresentacao_Passos'), 1.8, 2.8, 10.9, 2.9, 18);
  destaqueFinal(s, 'Uma linha veio com defeito. O programa avisou e seguiu.', 5.95, 0.85, 21);
  s.addNotes('Minutos 1 e 2 da sua apresentação. Fale o problema olhando para a turma e só depois execute o Exemplo_Apresentacao_Passos com Ctrl + F5. A tela é da execução real. A fala completa está no Guia do Docente, seção 3, E3.');

  s = novo('CONTEUDO', AP);
  s.addText('O achado: da tabela para uma frase', { placeholder: 'title' });
  [['Dado', '10200, 7800, 12000 e 10000', 'FaListOl', C.accent5], ['Informação', 'A Bia bateu a meta em 3 dos 4 dias', 'FaChartBar', C.accent1], ['Decisão', 'Ela pode puxar a caminhada do grupo', 'FaHandPointUp', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 4.25;
    cartao(s, x, 1.55, 3.6, 2.55, { line: b[3] });
    circuloIcone(s, b[2], x + 0.2, 1.75, 0.75, b[3]);
    txt(s, b[0], { x: x + 1.1, y: 1.75, w: 2.4, h: 0.75, fontSize: 22, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[1], { x: x + 0.25, y: 2.65, w: 3.1, h: 1.35, fontSize: 20 });
    if (i < 2) s.addShape(pres.shapes.RIGHT_ARROW, { x: x + 3.68, y: 2.6, w: 0.5, h: 0.45, fill: { color: C.accent5 }, line: { type: 'none' }, objectName: 'Seta' });
  });
  cartao(s, 0.6, 4.4, 12.1, 1.25, { fill: LAR, sombra: false });
  txt(s, '“O Leo está longe da meta, e falta um dia dele. Vale conferir o relógio.”', { x: 0.9, y: 4.4, w: 11.5, h: 1.25, fontSize: 23, italic: true, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'O quê, onde ou quando, e o que olhar.', 5.95, 0.85, 23);
  s.addNotes('Minuto 3 da sua apresentação e a conversa de 2 minutos depois dela: "que frase minha você consegue repetir?". Costuma ser esta. Achado é a frase que liga a tabela a uma decisão. Raciocínio Lógico e Análise de Dados (PC p. 28).');

  s = novo('CONTEUDO', AP);
  s.addText('O exemplo: um método e o README', { placeholder: 'title' });
  selo(s, 4, 0.6, 1.45, 0.66, C.accent1);
  codigo(s, trecho(CF('Exemplo_Apresentacao_Passos'), 'double CalcularMedia', '}').map(semNota), 1.45, 1.35, 6.95, 4.85, 14);
  selo(s, 5, 8.6, 1.45, 0.66, C.accent1);
  cartao(s, 9.4, 1.35, 3.3, 4.85);
  txt(s, 'No README', { x: 9.6, y: 1.55, w: 2.95, h: 0.5, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['o que faz', 'como executar', 'o que aparece', 'de onde vêm os dados']), { x: 9.6, y: 2.15, w: 2.95, h: 2.2, fontSize: 19, paraSpaceAfter: 7 });
  txt(s, 'E, no site, os commits de cada etapa.', { x: 9.6, y: 4.5, w: 2.95, h: 1.4, fontSize: 19, bold: true, color: C.text2 });
  destaqueFinal(s, '“Este método recebe..., faz... e devolve...”', 6.3, 0.62, 21);
  s.addNotes('Minutos 4 e 5. "Este método recebe a tabela e a pessoa, soma só os dias com registro e devolve a média. Por isso o dia sem bateria não puxou a média do Leo para baixo." Mostre um método só. O exemplo não está num repositório: mostre o README e diga que o deles está no GitHub, com os commits.');

  aberturaAtividade(AP, { n: 3, titulo: 'O meu roteiro de 5 minutos', formato: 'AT03 · individual, com um turno novo · 13 min', icone: 'FaRoute',
    ensinado: ['Executar com dados que você nunca viu', 'Achar o que importa na tabela', 'Preparar uma fala curta'],
    ferramenta: ['O seu Monitor de Turno', 'O arquivo do seu número na banca', 'Caderno, AT03'],
    esperado: ['A tabela copiada', 'Um achado, numa frase', 'Uma linha para cada bloco'],
    conduzir: 'Forme as bancas agora e numere de 1 a 4. Parte A, o turno (4 min); B, o achado (4); C, o roteiro (5).',
    notas: 'E3, 13 min. O número da pessoa na banca é a pasta do turno. Não diga o achado: pergunte "se você só pudesse dizer uma frase para a supervisão, qual seria?". Achados: turno 1, a P-07 em alerta nas quatro horas; turno 2, o pico de 86,0 da P-03 escondido pela média de 67,5; turno 3, as três na hora 3; turno 4, a P-09 subindo e a P-07 sem uma leitura. Gabarito, seção 3.' });

  s = novo('ATIVIDADE', AP);
  s.addText('O turno que você recebeu', { placeholder: 'title' });
  passos(s, ['O seu número na banca é a sua pasta: banca_1 a banca_4', 'Copie o leituras_turno.csv por cima do arquivo do projeto', 'Execute a opção 4 e copie os números no caderno'], 0.6, 1.5, 7.2, 1.15, 1.35, 20);
  cartao(s, 8.1, 1.5, 4.6, 3.85);
  txt(s, 'Onde colar', { x: 8.4, y: 1.65, w: 4.0, h: 0.5, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, 'Ao lado do Program.cs, na pasta do projeto.', { x: 8.4, y: 2.2, w: 4.0, h: 0.9, fontSize: 19 });
  txt(s, 'Apareceu o turno antigo?', { x: 8.4, y: 3.3, w: 4.0, h: 0.5, fontSize: 20, bold: true, color: C.accent4, valign: 'middle' });
  txt(s, 'O arquivo foi para a pasta errada.', { x: 8.4, y: 3.85, w: 4.0, h: 1.2, fontSize: 19 });
  destaqueFinal(s, 'Compare com o vizinho: os números têm que ser diferentes.', 5.7, 0.95, 22);
  s.addNotes('Parte A, 4 min. Os quatro arquivos têm o mesmo nome, para o programa achar sem mudar o código. O erro mais comum é copiar para bin ou para outra pasta. Quem tem o Monitor só até a Etapa 2 apresenta com a tabela da Aula 12.');

  s = novo('ATIVIDADE', AP);
  s.addText('Cinco perguntas para a sua tabela', { placeholder: 'title' });
  linhas(s, 1.4, 0.82, 0.95, [['Uma linha diferente?', 'O assunto é aquela máquina', C.accent1], ['Uma coluna diferente?', 'O assunto é aquela hora: o que aconteceu com todas?', C.accent1], ['A média esconde algo?', 'Compare a média com o maior valor da linha', C.accent3], ['Está subindo?', 'Hoje está bem, mas para onde vai?', C.accent3], ['Falta um dado?', 'Uma leitura que não chegou não é uma leitura normal', C.accent2]], { tam: 19, tamT: 20, wT: 3.6 });
  destaqueFinal(s, 'Agora escreva uma frase: o quê, onde ou quando, e o que olhar.', 6.2, 0.72, 21);
  s.addNotes('Parte B, 4 min, e Parte C, 5 min. Mais de uma pergunta pode ter resposta sim. Se o aluno não vê: turno 1, "quantos alertas tem cada linha?"; turno 2, "qual é o maior número da tabela?"; turno 3, "olhe a última linha"; turno 4, "leia a linha da P-09 em voz alta". No roteiro, só o começo de cada frase.');

  aberturaAtividade(AP, { n: 4, titulo: 'A apresentação', formato: 'AT04 · em bancas de quatro, todas ao mesmo tempo · 35 min', icone: 'FaMicrophone',
    ensinado: ['Mostrar um produto em 5 minutos', 'Fazer uma pergunta que ajuda', 'Dizer um ponto forte de verdade'],
    ferramenta: ['O programa, aberto e com letra grande', 'O seu roteiro', 'A ficha da banca, no caderno'],
    esperado: ['Os cinco blocos', 'Uma pergunta para cada colega', 'A ficha preenchida pela banca'],
    conduzir: 'Formar as bancas (3 min); quatro rodadas de 7 minutos (28); um achado de cada turno (4).',
    notas: 'E3, 35 min. Seminário com alunos como expositores (MSEP p. 122-123). A apresentação é evidência da SA3. Não há critério de oratória. Quem prefere apresenta só para você, no intervalo ou na E4. Turma que não divide por quatro: bancas de três, em que quem pergunta também anota.' });

  s = novo('ATIVIDADE', AP);
  s.addText('A banca anda, e os papéis trocam', { placeholder: 'title' });
  cartao(s, 0.6, 1.3, 12.1, 3.45);
  await imagem(s, AI('banca.png'), 0.8, 1.35, 11.7, 3.35, 'Quatro computadores vizinhos. A cada rodada, a banca vai para outro computador e cada pessoa troca de papel', { moldura: false });
  [['Apresenta', 'Entrega o caderno, aberto na ficha', 'FaMicrophone', C.accent2], ['Marca o tempo', 'Mão aberta: falta 1 minuto', 'FaStopwatch', C.accent1], ['Pergunta', 'Uma só, sobre o programa', 'FaQuestion', C.accent3], ['Anota', 'O achado, a pergunta e a resposta', 'FaPen', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 3.075;
    cartao(s, x, 4.9, 2.875, 1.15, { line: b[3] });
    circuloIcone(s, b[2], x + 0.12, 5.17, 0.6, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, fontSize: 17, color: b[3], breakLine: true } }, { text: b[1], options: { fontSize: 14 } }], { x: x + 0.82, y: 4.9, w: 2.0, h: 1.15, valign: 'middle' });
  });
  destaqueFinal(s, 'No fim da rodada, cada um da banca escreve um ponto forte.', 6.2, 0.7, 21);
  s.addNotes('Formar, 3 min. Cada banca começa no computador da pessoa 1. Circule: cerca de 1 minuto em cada banca, para ouvir ao menos um bloco de cada aluno. Anote no registro uma palavra sobre o que ouviu.');

  s = novo('ATIVIDADE', AP);
  s.addText('Cada rodada tem 7 minutos', { placeholder: 'title' });
  [['5 min', 'A apresentação', 'Ninguém interrompe', C.accent2, 6.3], ['1 min', 'Pergunta', 'e resposta', C.accent3, 2.75], ['1 min', 'Ficha', 'ponto forte', C.accent1, 2.75]].reduce((x, b) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.45, w: b[4], h: 1.45, rectRadius: 0.1, fill: { color: b[3] }, line: { type: 'none' }, objectName: 'Tempo: ' + b[1] });
    txt(s, [{ text: b[0] + ' · ' + b[1], options: { bold: true, fontSize: 21, breakLine: true } }, { text: b[2], options: { fontSize: 18 } }], { x, y: 1.45, w: b[4], h: 1.45, color: C.background1, align: 'center', valign: 'middle' });
    return x + b[4] + 0.15;
  }, 0.6);
  tabela(s, [['Ajuda', 'Não ajuda'], ['“O que acontece se faltar uma hora inteira?”', '“Por que você fez assim?”, em tom de bronca'], ['“O aviso mostra o número da linha.”', '“Ficou legal.”'], ['“Não sei. Vou olhar e respondo.”', 'Inventar uma resposta']], 0.6, 3.25, 12.1, [6.05, 6.05], { tam: 19, rowH: 0.62 });
  destaqueFinal(s, 'Falar bem não é critério. Ler é permitido.', 6.0, 0.85, 23);
  s.addNotes('28 min: quatro rodadas. Marque o tempo para a sala inteira: "começou"; aos 5, "pergunta"; aos 6, "ficha"; aos 7, "troca". Se alguém travar, não complete a frase: mostre o roteiro com o dedo e espere. Se o programa não abrir, a pessoa conta o que deveria aparecer e segue. Não comente voz, sotaque nem nervosismo.');

  s = novo('ATIVIDADE', AP);
  s.addText('O que cada turno contou?', { placeholder: 'title' });
  [1, 2, 3, 4].forEach((n, i) => {
    const x = 0.6 + (i % 2) * 6.15, y = 1.5 + Math.floor(i / 2) * 2.05;
    cartao(s, x, y, 5.95, 1.85, { line: C.accent1 });
    selo(s, n, x + 0.3, y + 0.5, 0.85, C.accent1);
    txt(s, 'Turno ' + n, { x: x + 1.4, y: y + 0.15, w: 4.3, h: 0.55, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, 'Uma frase para a supervisão:', { x: x + 1.4, y: y + 0.75, w: 4.3, h: 0.8, fontSize: 19, italic: true, color: C.accent5 });
  });
  destaqueFinal(s, 'Os quatro têm a mesma quantidade de números. A decisão é a mesma?', 5.8, 0.95, 22);
  s.addNotes('Fechamento, 4 min. Um voluntário de cada turno, 1 minuto cada. Turno 1: a máquina P-07. Turno 2: o pico da P-03 na hora 3, que a média de 67,5 esconde. Turno 3: a hora 3, para as três prensas. Turno 4: a P-09 subindo e um dado que falta na P-07. Amarre: o turno 1 é problema da máquina; o 3, da hora. São duas decisões diferentes.');

  s = novo('ESCURO', AP);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta, a prova prática: traga o seu programa funcionando.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo de 15 min, não letivo. Separe turno_X e turno_Y, abra o registro e, se vai usar o conferidor, deixe o pendrive à mão. Quem combinou apresentar só para você pode usar este momento, se quiser.');

  // ===== E4 — Prova (30 a 37)
  const PR = 'Prova prática da SA3';
  pres.addSection({ title: PR });
  s = novo('ESCURO', PR);
  secao(s, 'A prova prática da SA3', 'Um turno que ninguém viu ainda', 'FaClipboardCheck', 'E4, 85 min com os slides 30 a 37: orientação 5, prova 80. Entregue o arquivo do turno só agora: X para um computador, Y para o vizinho.');

  aberturaAtividade(PR, { n: 5, titulo: 'Prova prática da SA3', formato: 'AT05 · individual, no seu projeto · 80 min', icone: 'FaLaptopCode', avaliacao: true,
    ensinado: ['Os seis critérios da SA3', 'O programa com dados novos', 'O que você entende do seu código'],
    ferramenta: ['O seu projeto, no Visual Studio', 'O arquivo do turno, que o docente entrega', 'Terminal e GitHub'],
    esperado: ['A tabela certa e os casos difíceis', 'As explicações, nas folhas', 'O commit da versão entregue'],
    conduzir: 'Quatro partes de 20 minutos. O docente passa em cada computador, executa os testes e conversa.',
    notas: 'Avaliação somativa da SA3 (plano de ensino, linha LOG-A016). CR01 a CR03 e CR05 dicotômicos; CR04 e CR06 com rubrica de 4 níveis. Critérios, seções 1 a 5. A conversão em menção depende do Regimento (PEN-04).' });

  s = novo('ATIVIDADE', PR);
  s.addText('As quatro partes', { placeholder: 'title' });
  emLinha(s, 1.55, 3.85, [['O turno novo', 'Uma prensa à mão. Depois, a opção 4. Os números batem?', 'FaCalculator', C.accent1], ['Casos difíceis', 'Letra, valor fora da faixa, arquivo que falta', 'FaBug', C.accent4], ['Explicar o código', 'Um laço, uma decisão e um método seus', 'FaComments', C.accent3], ['Entregar', 'Commit, push e conferência no site', 'FaCloudUploadAlt', C.accent2]], { tamT: 21, tam: 19 });
  ['A · 20 min', 'B · 20 min', 'C · 20 min', 'D · 20 min'].forEach((t, i) => chip(s, t, 0.95 + i * 3.075, 4.85, 2.2, [C.accent1, C.accent4, C.accent3, C.accent2][i]));
  destaqueFinal(s, 'Na Parte A, faça a conta à mão antes de executar.', 5.75, 0.95, 23);
  s.addNotes('Orientação, 2 min. A conta à mão é da prensa que tem a linha com defeito: é ela que mostra se o zero entrou na média. Avise a troca de parte aos 20, 40 e 60 minutos.');

  s = novo('ATIVIDADE', PR);
  s.addText('O que pode e o que não pode', { placeholder: 'title' });
  parte(s, 0.6, 'Pode', 'Consultar', ['o seu repositório e o caderno', 'o Material Teórico e os exemplos', 'os guias do Visual Studio e do Git', 'a calculadora', 'chamar o docente'], C.accent3, 5.95, 21);
  parte(s, 6.75, 'Não pode', 'Consultar', ['o colega', 'código pronto de assistente de inteligência artificial'], C.accent4, 5.95, 21);
  txt(s, 'Hoje vale o que você sabe explicar.', { x: 7.05, y: 4.9, w: 5.3, h: 1.4, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Orientação, 1 min. A consulta é liberada porque é assim que se trabalha, e porque consultar antes de perguntar é o CR06.');

  s = novo('ATIVIDADE', PR);
  s.addText('O que o docente vai olhar', { placeholder: 'title' });
  tabela(s, [['Critério', 'Em poucas palavras', 'Como'], ['CR01', 'Laços que recusam e que percorrem, sem bloco repetido', 'Atende ou não atende'], ['CR02', 'Vetor e matriz, com todos os números certos', 'Atende ou não atende'], ['CR03', 'Lê o arquivo, avisa o defeito, grava o relatório e não para', 'Atende ou não atende'], ['CR04', 'Código limpo', 'Rubrica, 1 a 4'], ['CR05', 'O repositório com README e as quatro etapas', 'Atende ou não atende'], ['CR06', 'Autonomia: procurar e registrar antes de pedir ajuda', 'Rubrica, 1 a 4']],
    0.6, 1.45, 12.1, [1.4, 7.6, 3.1], { tam: 19, rowH: 0.6, negritoCol0: true, destaque: [4, 6] });
  destaqueFinal(s, 'O CR06 olha as oito aulas da SA3, e não só a de hoje.', 5.95, 0.85, 21);
  s.addNotes('Orientação, 1 min. O texto completo dos critérios está no fim da AT05, no caderno. Um só número errado na tabela é "não atende" no CR02 até ser corrigido.');

  s = novo('ATIVIDADE', PR);
  s.addText('Se um teste falhar', { placeholder: 'title' });
  linhas(s, 1.45, 0.98, 1.13, [['Leia', 'O que a tela mostrou? E a mensagem?', C.accent1], ['Procure', 'No caderno, no material ou no guia', C.accent3], ['Registre', 'Onde travei, onde procurei, o que decidi', C.accent3], ['Chame', 'O docente diz qual teste falhou. Você corrige até o fim do tempo', C.accent2]], { tam: 21, tamT: 22, wT: 2.2 });
  destaqueFinal(s, 'Pedir ajuda não baixa o nível. Conta o que você fez antes.', 6.1, 0.75, 21);
  s.addNotes('Orientação, 1 min. Quando um caso falhar, diga só qual e o que apareceu. Não diga a causa. Perguntas que ajudam: "qual é a menor leitura dessa linha? E a média?"; "o 70,0 é alerta?"; "o que a mensagem diz?".');

  s = novo('CONTEUDO', PR);
  s.addText('Prova em andamento', { placeholder: 'title' });
  [['A', 'O turno novo', 'Prensa à mão, opção 4, relatório', C.accent1], ['B', 'Casos difíceis', 'P1 a P5. Escreva antes o que deve acontecer', C.accent4], ['C', 'Explicar o código', 'Quatro perguntas, olhando o seu programa', C.accent3], ['D', 'Entregar', 'Mensagem: Versão entregue da SA3', C.accent2]].forEach((b, i) => {
    const y = 1.45 + i * 1.12;
    cartao(s, 0.6, y, 12.1, 0.98, { line: b[3] });
    selo(s, b[0], 0.85, y + 0.14, 0.7, b[3]);
    txt(s, b[1], { x: 1.85, y, w: 3.6, h: 0.98, fontSize: 23, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[2], { x: 5.5, y, w: 5.3, h: 0.98, fontSize: 19, valign: 'middle' });
    txt(s, '20 min', { x: 10.9, y, w: 1.6, h: 0.98, fontSize: 22, bold: true, align: 'center', valign: 'middle' });
  });
  destaqueFinal(s, 'Terminou? Confira no site: README, quatro etapas e a versão entregue.', 6.0, 0.85, 21);
  s.addNotes('Deixe este slide na tela durante os 80 minutos, com o cronômetro ao lado. Rota: 0 a 10 min, AT07 para quem precisa e troca do arquivo; 10 a 40, quem já terminou a Parte A; 40 a 70, os outros; 70 a 80, só entregas. Com cada aluno, 3 min: a bateria, o código e a conversa. Perguntas: "o alerta passa a 75 °C: o que você muda, em quantos lugares?" (CR04) e "conte uma vez em que você travou" (CR06). Valores certos: Critérios, seção 2.');

  s = novo('ATIVIDADE', PR);
  s.addText('Terminou antes? Precisa de passos menores?', { placeholder: 'title' });
  [['Atividade 6', 'Quem é o cestinha?', ['Escreva um método que devolve quem tem a maior média', 'Use o CalcularMedia que já existe', 'Fora do repositório do Monitor'], 'FaBasketballBall', C.accent3], ['Atividade 7', 'A mesma prova, passo a passo', ['Para quem tem o Monitor incompleto', 'Você entrega até onde o seu programa vai', 'O docente indica quem usa'], 'FaHandsHelping', C.accent1]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 4.3, { line: b[4] });
    circuloIcone(s, b[3], x + 0.3, 1.75, 1.0, b[4]);
    txt(s, b[0], { x: x + 1.55, y: 1.7, w: 4.2, h: 0.4, fontSize: 16, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, b[1], { x: x + 1.55, y: 2.1, w: 4.2, h: 0.7, fontSize: 21, bold: true, color: b[4], valign: 'middle' });
    txt(s, lista(b[2]), { x: x + 0.35, y: 3.1, w: 5.3, h: 2.55, fontSize: 20, paraSpaceAfter: 9 });
  });
  destaqueFinal(s, 'O que faltar hoje tem outra chance, com um caso novo.', 6.05, 0.8, 21);
  s.addNotes('AT06, 15 min: resposta Leo; com 30, 30 e 30 para a Bia, passa a ser Bia. Gabarito, seção 6. AT07: no lugar do enunciado da AT05, com as respostas nas mesmas folhas. As telas dela têm o formato, sem os números.');

  // ===== E5 — Correção e fechamento (38 a 45)
  const FE = 'Correção e fechamento';
  pres.addSection({ title: FE });
  s = novo('ESCURO', FE);
  secao(s, 'Correção e fechamento', 'Folhas da prova e do portfólio com o docente', 'FaFlagCheckered', 'E5, 40 min com os slides 38 a 45. Recolher, 3 min: as folhas da prova e do portfólio. Nenhum resultado individual é dito em sala.');

  s = novo('CONTEUDO', FE);
  s.addText('Vamos conferir juntos', { placeholder: 'title' });
  linhas(s, 1.5, 0.98, 1.13, [['A linha com defeito', 'Em que linha do arquivo ela estava? De qual prensa?', C.accent1], ['A média dessa prensa', 'Você dividiu por 4 ou por 3?', C.accent1], ['O 70,0', 'É alerta ou não é?', C.accent3], ['A primeira a olhar', 'Qual prensa a manutenção olha primeiro? Que números provam?', C.accent2]], { tam: 20, tamT: 21, wT: 3.6 });
  destaqueFinal(s, 'A regra diz: a partir de 70 °C.', 6.05, 0.8, 22);
  s.addNotes('Correção, 5 min. Execute o SA3_MonitorDeTurno_entrega com o turno X e depois com o Y. X: linha 8, P-03, média 68,0, 1 alerta; olhar primeiro a P-07 (3 alertas, média 73,5). Y: linha 12, P-07, média 68,0, 1 alerta; olhar primeiro a P-09 (4 alertas, média 74,0). Nas duas, 204,0 dividido por 3.');

  s = novo('CONTEUDO', FE);
  s.addText('Que erro deixaria este número diferente?', { placeholder: 'title' });
  codigo(s, ['if (tabela[maquina, hora] >= TemperaturaDeAlerta)'], 0.6, 1.5, 12.1, 0.95, 20, 'middle');
  txt(s, 'E se fosse só o sinal de maior? Que linha da tabela mudaria?', { x: 0.9, y: 2.55, w: 11.5, h: 0.7, fontSize: 21, valign: 'middle' });
  codigo(s, ['if (tabela[maquina, hora] > 0)'], 0.6, 3.5, 12.1, 0.95, 20, 'middle');
  txt(s, 'E se esta linha não existisse? O que aconteceria com a média?', { x: 0.9, y: 4.55, w: 11.5, h: 0.7, fontSize: 21, valign: 'middle' });
  destaqueFinal(s, 'Uma média menor que a menor leitura está mentindo.', 5.75, 0.95, 23);
  s.addNotes('Correção, 5 min, ao vivo, com o turno X. Troque o >= por > dentro de ContarAlertas: os alertas da P-03 vão de 1 para 0. Desfaça. Apague só a linha do if do CalcularMedia: a média da P-03 cai de 68,0 para 51,0, menor que a menor leitura (66,0). Desfaça e feche sem salvar. As duas trocas foram testadas em 24/12/2026.');

  s = novo('CONTEUDO', FE);
  s.addText('Autoavaliação da SA3', { placeholder: 'title' });
  tresAoLado(s, 1.6, 1.9, [['O que eu sei', 'Sozinho, com ajuda ou ainda não', 'FaTrafficLight', C.accent3], ['Como trabalhei', 'Li a mensagem? Procurei antes?', 'FaUserCheck', C.accent1], ['O meu código', 'O nível, com a linha que prova', 'FaCode', C.accent2]], 18);
  cartao(s, 0.6, 3.85, 12.1, 1.45, { fill: C.background2, sombra: false });
  txt(s, 'Dez minutos, no papel, sem conversar. Não vale nota.', { x: 0.9, y: 3.85, w: 11.5, h: 1.45, fontSize: 25, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Ser sincero ajuda: a devolutiva da Aula 17 parte daqui.', 5.65, 1.05, 22);
  s.addNotes('Autoavaliação, 12 min com a recolha (MSEP p. 129). Folha: Atividades/Autoavaliacao_SA3. Compare depois com o registro, principalmente a questão 13.');

  s = novo('CONTEUDO', FE);
  s.addText('O que você faz hoje que não fazia na Aula 9?', { placeholder: 'title' });
  emLinha(s, 1.55, 3.7, [['Repetir', 'while e for, sem copiar bloco', 'FaSyncAlt', C.accent1], ['Guardar', 'Vetor e matriz', 'FaTable', C.accent1], ['Ler e gravar', 'O arquivo do coletor e o relatório', 'FaFileAlt', C.accent3], ['Organizar', 'Métodos, nomes e constantes', 'FaBroom', C.accent3], ['Publicar', 'GitHub, com README', 'FaCloudUploadAlt', C.accent2]], { tamT: 21, tam: 18 });
  destaqueFinal(s, 'Um programa que lê, calcula, avisa, grava e tem quem explique.', 5.65, 1.05, 23);
  s.addNotes('5 min. Deixe a turma responder antes de comentar. Devolutiva coletiva: um ponto forte da turma e um ponto a treinar, tirados do que você viu hoje. Na indústria: demonstração, teste de aceite, revisão de código e versão entregue (Material Teórico, seção 12).');

  s = novo('CONTEUDO', FE);
  s.addText('Faltou um critério? Há um caso novo', { placeholder: 'title' });
  tabela(s, [['', 'A prensa', 'A estufa de pintura'], ['O problema', 'Esquentar demais', 'Esfriar: a tinta não seca'], ['O alerta', 'A partir de 70 °C', 'Abaixo de 60 °C'], ['A tabela', '3 prensas, 4 horas', '2 zonas, 5 horas']], 0.6, 1.5, 12.1, [2.7, 4.7, 4.7], { tam: 21, rowH: 0.72, negritoCol0: true });
  tresCartoes(s, 0.6, 12.1, 4.65, 1.0, 0.9, [['Só as partes que faltaram', 'Com um roteiro do que estudar antes e uma entrega por parte', 'FaPuzzlePiece', C.accent3]], 18);
  destaqueFinal(s, 'O resultado volta na Aula 17, em particular. A data é combinada com você.', 5.85, 0.95, 21);
  s.addNotes('5 min. Recuperação paralela: plano de estudos com novo conjunto de dados e entregas por etapa (LOG-SA3, seção 18; MSEP p. 157). Folha: Avaliacao/Recuperacao_SA3_Estufa. Não diga nomes nem prometa data: ela depende do Regimento e do calendário (PEN-04). O alerta ao contrário impede que a cópia do Monitor sirva.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: a semana perdida', { placeholder: 'title' });
  s.addText('Uma equipe perdeu uma semana de trabalho. O que aconteceu? Dava para evitar?', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaSearch', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Começa a SA4: trabalhar em equipe no mesmo código', { x: 0.8, y: 5.65, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('3 min. Aula 17 (plano de ensino, linha LOG-A017): estudo de caso da SA4 e comparação entre GitHub, Bitbucket e Azure Repos. Peça que guardem a pasta LOG inteira.');

  s = novo('CONTEUDO', FE);
  s.addText('Antes de levantar', { placeholder: 'title' });
  passos(s, ['O site mostra a Versão entregue da SA3', 'O git status diz nothing to commit', 'Saí da minha conta no Git e no site', 'As folhas ficaram com o docente'], 0.6, 1.5, 7.4, 1.0, 1.15, 21);
  cartao(s, 8.3, 1.5, 4.4, 4.45, { fill: LAR, sombra: false });
  circuloIcone(s, 'FaHandsHelping', 9.8, 1.85, 1.4, C.accent2);
  txt(s, 'Agradeça à sua banca.', { x: 8.6, y: 3.45, w: 3.8, h: 0.9, fontSize: 24, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  txt(s, 'Quem ouve com atenção também ensina.', { x: 8.6, y: 4.4, w: 3.8, h: 1.2, fontSize: 19, align: 'center' });
  destaqueFinal(s, 'Obrigado pelo trabalho nestas oito aulas.', 6.15, 0.75, 22);
  s.addNotes('2 min. Confira nos computadores se as contas do GitHub foram fechadas (Guia do Git, seção 27). Depois da aula: registro, comparação com a autoavaliação e devolutiva por critério (Guia do Docente, seção 6).');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
