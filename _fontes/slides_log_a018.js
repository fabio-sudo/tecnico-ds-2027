// Gera a apresentação da Aula 18 de LOG (LOG-A018): Aula_018/Apresentacao.pptx
// Uso: node slides_log_a018.js
// Empresa, pessoas, mensagens e dados fictícios (Metalúrgica Horizonte). Telas e respostas do Git lidas das execuções reais (codigo_a018.py, 24/12/2026);
// a janela do Windows e os recortes das páginas oficiais são capturas reais de 24/12/2026 (figuras_a018.py, capturas_a018.py).
// A ordem das pistas, o número de alertas, as linhas perdidas e os dados dos três serviços ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_018');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a018_slides');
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
pres.title = 'LOG — Aula 18: branches e pull requests';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A018';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 18 — Branches e pull requests · Empresa, times, pessoas e dados são fictícios';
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
  const lista = ['FaVideo', 'FaReply', 'FaEye', 'FaUserCheck', 'FaCodeBranch', 'FaComments', 'FaTag', 'FaHashtag', 'FaTrashAlt', 'FaUndo', 'FaStar', 'FaLock', 'FaBoxOpen', 'FaTrafficLight', 'FaMapSigns', 'FaGavel', 'FaVolumeUp', 'FaMapMarkerAlt', 'FaCalendarCheck', 'FaPeopleCarry', 'FaTasks', 'FaDollarSign', 'FaMoneyBillWave', 'FaHands', 'FaCookieBite', 'FaCloud', 'FaCloudUploadAlt', 'FaCloudDownloadAlt', 'FaGlobe', 'FaUserPlus', 'FaUsb', 'FaEnvelope', 'FaDesktop', 'FaImage', 'FaIdCard', 'FaHandshake', 'FaQuoteRight', 'FaLink', 'FaBookOpen', 'FaDoorOpen', 'FaWifi', 'FaClock', 'FaFolderOpen', 'FaMobileAlt', 'FaHandsHelping', 'FaQuestion', 'FaRobot', 'FaUtensils',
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

// ---------- Aula 18: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a018', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a018_telas', n);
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
// Tela do git diff: vermelho para o que saiu, verde para o que entrou, como no Terminal.
function diffTela(s, ls, x, y, w, h, tam) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: '0C0C0C' }, line: { color: '5B6B7F', width: 1 }, objectName: 'Terminal' });
  const cor = (l) => (/^(---|\+\+\+|diff|index)/.test(l) ? 'FFFFFF' : l.startsWith('@@') ? '61D6D6' : l.startsWith('-') ? 'F1707B' : l.startsWith('+') ? '16C60C' : 'CCCCCC');
  s.addText(ls.map((l, k) => ({ text: l === '' ? ' ' : l, options: { color: cor(l), bold: /^[-+][^-+]/.test(l), breakLine: k < ls.length - 1 } })),
    { x: x + 0.2, y: y + 0.15, w: w - 0.4, h: h - 0.3, fontFace: 'Courier New', fontSize: tam, valign: 'top', margin: 0, isTextBox: true, paraSpaceAfter: 2 });
}
const balao = (s, t, x, y, w, h, cor, tam = 20) => {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.15, fill: { color: cor }, line: { type: 'none' }, objectName: 'Mensagem' });
  txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: tam, valign: 'middle' });
};

const GH = (n) => path.join(AULA, '..', 'Ferramentas', 'img', n);
const PS1 = (c, d = '') => `PS C:\\LOG\\Aula18${d}> ${c}`;
const NOTA_TELA = ' Tela real de 24/12/2026, num repositório privado de teste, com o nome da conta trocado.';

const E_DEPOIS = (a, b) => [{ text: a }, { text: '  e depois  ', options: { color: 'F6A65B', bold: false, fontFace: 'Calibri', fontSize: 13 } }, { text: b }];
// Cada passo com o comando do lado: o aluno não procura qual linha do Terminal é de qual passo.
function passoComando(s, y, h, passo, itens, o = {}) {
  const wT = o.wT || 5.0;
  itens.forEach((b, i) => {
    const yy = y + i * passo;
    cartao(s, 0.6, yy, 12.1, h);
    selo(s, i + 1, 0.78, yy + (h - 0.52) / 2, 0.52, C.accent1);
    txt(s, b[0], { x: 1.5, y: yy, w: wT, h, fontSize: o.tam || 18, valign: 'middle' });
    if (!b[1]) return;
    const x = 1.5 + wT + 0.15, w = 12.55 - x;
    s.addShape(pres.shapes.RECTANGLE, { x, y: yy + 0.11, w, h: h - 0.22, fill: { color: b[2] ? 'E3ECF8' : '0C0C0C' }, line: { type: 'none' }, objectName: b[2] ? 'Onde' : 'Comando' });
    txt(s, b[1], { x: x + 0.2, y: yy + 0.11, w: w - 0.3, h: h - 0.22, fontSize: o.tamC || 16, valign: 'middle', ...(b[2] ? { color: C.text2, bold: true } : { color: 'FFFFFF', bold: true, fontFace: 'Courier New' }) });
  });
}

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 (1 a 5)
  const AB = 'A pergunta que ficou';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 18', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Branches e pull requests', { placeholder: 'title' });
  s.addText('Três pessoas no mesmo código, no mesmo dia, sem perder nada.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA4 — A semana perdida da equipe de manutenção', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Mudar à parte', 'Pedir para juntar', 'Revisar'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.0, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.15, y, w: 2.0, h: 1.0, fontSize: 19, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, 15 min com os slides 1 a 5. Segunda aula da SA4. As respostas (os montes da AT04 e o que há para achar em cada rascunho) ficam só nas anotações e no gabarito: o PDF vai para os alunos, depois da aula.');

  s = novo('CONTEUDO', AB);
  s.addText('O que ficou vermelho na última aula', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.55, 1.3, 1.12, [['Copiar por cima apaga o trabalho dos outros', 'E ninguém é avisado', 'FaSave', C.accent4], ['O git diff compara dois arquivos', 'Menos é o que saiu; mais é o que entrou', 'FaSearch', C.accent1], ['Causa técnica e causa de comportamento', '“O que precisaria ser diferente, mesmo com outra pessoa?”', 'FaComments', C.accent3]], 20);
  destaqueFinal(s, 'Que frase do semáforo teve mais vermelhos? Começamos por ela.', 5.65, 1.05, 23);
  s.addNotes('4 min com a capa. Diga a frase com mais vermelhos e responda com um exemplo só. Não revise as cinco.');

  s = novo('CONTEUDO', AB);
  s.addText('O computador 2 foi recusado. E agora?', { placeholder: 'title' });
  terminal(s, ['PS C:\\LOG\\Demonstracao17\\computador_2> git push', ' ! [rejected]        main -> main (fetch first)'], 0.6, 1.5, 12.1, 1.15, 18);
  emLinha(s, 2.95, 2.45, [['Computador 1', 'Enviou para a main', 'FaDesktop', C.accent3], ['A mesma linha', 'Os dois no mesmo lugar', 'FaRoute', C.accent4], ['Computador 2', 'Também enviou para a main', 'FaDesktop', C.accent2]], { tam: 17, tamT: 20 });
  destaqueFinal(s, 'E se cada um tivesse a sua linha?', 5.75, 0.95, 28);
  s.addNotes('4 min. Retoma a demonstração da Aula 17. Aceite palpites. Se alguém disser "manda à força", pergunte: "e o trabalho do computador 1?". A resposta de hoje: cada mudança na sua branch, e alguém confere antes de juntar.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['A jogada de treino', 'Individual, no Terminal', '26 min', 'FaFutbol', C.accent3],
    ['O repositório do trio', 'Trio, no GitHub', '25 min', 'FaCloud', C.accent3],
    ['O meu pull request', 'Individual, no trio', '30 min', 'FaCodeBranch', C.accent1],
    ['O VAR do código', 'Trio, com cartas', '19 min', 'FaVideo', C.accent1],
    ['Revisar e juntar', 'Trio, no GitHub', '40 + 10 min', 'FaUserCheck', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.65, w: 1.98, h: 1.05, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.7, w: 1.4, h: 0.85, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 2.0, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'Enquanto isso, o seu Quadro da Aula 17 volta: um ponto forte e um item para completar.', 5.5, 0.95, 20);
  s.addNotes('4 min. Devolva os Quadros. O item que faltou é completado em casa ou no parecer da Aula 20. E1 15 + E2 35 + E3 30 + E4 40 + E5 25 + E6 50 + E7 15 + E8 15 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5. Quem terminar a AT05 antes faz a AT06. A AT07 é o apoio.');

  s = novo('CONTEUDO', AB);
  s.addText('Escolham os números do trio', { placeholder: 'title' });
  emLinha(s, 1.55, 3.4, [['Pessoa 1', 'Cria o repositório e convida. Faz a melhoria 1', 'FaCloud', C.accent1], ['Pessoa 2', 'Lê o programa e clona. Faz a melhoria 2', 'FaCloudDownloadAlt', C.accent3], ['Pessoa 3', 'Lê o programa e clona. Faz a melhoria 3', 'FaCloudDownloadAlt', C.accent2]], { tam: 20, tamT: 24, numeros: true });
  destaqueFinal(s, 'Anotem os três usuários do GitHub na capa do caderno. Copiem os arquivos para LOG\\Aula18.', 5.35, 1.15, 21);
  s.addNotes('3 min. A pessoa 1 deve ser alguém que entra na conta sem ajuda. Dupla: melhorias 1 e 2, um revisa o outro. Grupo de quatro: a quarta pessoa recebe a melhoria 4 (Material_do_Docente/Grupo_de_Quatro).');

  // ===== E2 (6 a 13)
  const TR = 'A jogada de treino';
  pres.addSection({ title: TR });
  s = novo('ESCURO', TR);
  secao(s, 'A jogada de treino', 'Você risca o plano oficial antes de saber se a jogada funciona?', 'FaFutbol', 'E2, 35 min com os slides 6 a 13: a ideia (6), AT01 (26), conversa (3).');

  s = novo('CONTEUDO', TR);
  s.addText('Branch: treinar sem mexer no plano', { placeholder: 'title' });
  await imagem(s, AI('jogada_de_treino.png'), 0.6, 1.35, 12.1, 4.3, 'A linha azul é a main, o plano oficial. A linha laranja sai dela, tem a jogada nova e volta com o git merge', { moldura: false });
  destaqueFinal(s, 'A branch é uma linha à parte. A main é a linha principal.', 5.85, 0.95, 24);
  s.addNotes('3 min. Siga o desenho com o dedo: sai da linha, treina, volta. "Se a jogada não funcionar, o que acontece com o plano?" Nada. Material Teórico, seção 2.');

  aberturaAtividade(TR, { n: 1, titulo: 'A jogada de treino', formato: 'AT01 · individual, no Terminal · 26 min', icone: 'FaCode',
    ensinado: ['Criar uma branch e trocar', 'Por que o arquivo muda', 'Juntar o que deu certo e apagar o que não deu'],
    ferramenta: ['Terminal', 'Bloco de Notas', 'O arquivo plano_de_jogo.txt'],
    esperado: ['Diz em que branch está', 'Explica onde ficou a mudança', 'O histórico com o treino na main'],
    conduzir: 'Parte A com palpite antes de conferir (12 min); juntar (8); jogar fora (6).',
    notas: 'Insista em salvar E fechar o Bloco de Notas: é a causa de quase todos os problemas. No passo 5, o palpite vem antes. O slide 10 só aparece depois que a maioria conferiu. Respostas no Gabarito, seção 1.' });

  s = novo('ATIVIDADE', TR);
  s.addText('Criar, conferir, voltar', { placeholder: 'title' });
  terminal(s, [PS1('git switch -c treino-escanteio'), "Switched to a new branch 'treino-escanteio'", '', PS1('git branch'), '  main', '* treino-escanteio', '', PS1('git switch main'), "Switched to branch 'main'"], 0.6, 1.45, 7.6, 3.9, 17);
  tresCartoes(s, 8.45, 4.25, 1.45, 1.35, 1.2, [['-c cria e já leva', 'Só na primeira vez', 'FaCodeBranch', C.accent2], ['Onde eu estou?', 'O asterisco mostra', 'FaMapMarkerAlt', C.accent1], ['Sem o -c', 'Vai para uma que já existe', 'FaRoute', C.accent3]], 16);
  destaqueFinal(s, 'Antes de trocar: salve, feche o Bloco de Notas e grave com o commit.', 5.75, 0.95, 22);
  s.addNotes('3 min com a abertura. Escreva no quadro: git branch = onde eu estou? O nome da branch diz a mudança, em minúsculas, com hífen, sem espaço e sem acento. Guia do Git, seção 30.');

  s = novo('CONTEUDO', TR);
  s.addText('A pasta é a mesma. O arquivo muda', { placeholder: 'title' });
  await imagem(s, AI('a_pasta_muda.png'), 0.6, 1.5, 12.1, 3.75, 'Na main, o plano mostra bola curta. Na branch, mostra segundo poste. O Git troca o que está dentro do arquivo', { moldura: false });
  destaqueFinal(s, 'A mudança não some: ela está guardada na outra branch.', 5.6, 1.1, 25);
  s.addNotes('Mostre SÓ depois do passo 6 da Parte A. Pergunte: "quem marcou segundo poste no palpite?". Peça a essa pessoa que explique o que aconteceu. Material Teórico, seção 3.');

  s = novo('ATIVIDADE', TR);
  s.addText('Deu certo? Junte', { placeholder: 'title' });
  passoComando(s, 1.5, 0.88, 1.02, [['Vá para quem recebe: a main', 'git switch main'], ['Junte, dizendo de onde vem', 'git merge treino-escanteio'], ['Confira o arquivo', 'type plano_de_jogo.txt'], ['Apague a branch, que já cumpriu o papel', 'git branch -d treino-escanteio']], { tam: 20, tamC: 18, wT: 5.3 });
  destaqueFinal(s, 'Quem recebe a mudança? Vá para lá primeiro.', 5.8, 0.95, 25);
  s.addNotes('Parte B, 8 min. Erro mais comum: dar o merge dentro da própria branch, e o Git responde "Already up to date". Pergunte: "onde está o asterisco?". O commit do treino continua no git log depois de apagar a branch.');

  s = novo('ATIVIDADE', TR);
  s.addText('Não deu certo? Jogue fora', { placeholder: 'title' });
  terminal(s, [PS1('git branch -d treino-lateral'), "error: the branch 'treino-lateral' is not fully merged", "hint: If you are sure you want to delete it, run 'git branch -D treino-lateral'"], 0.6, 1.5, 12.1, 1.55, 16);
  tresAoLado(s, 3.4, 1.9, [['-d minúsculo', 'Só apaga o que já foi juntado', 'FaCheck', C.accent3], ['O Git recusa', 'Leia: o que ele está protegendo?', 'FaHandPaper', C.accent2], ['-D maiúsculo', 'Apaga mesmo assim. Só com certeza', 'FaTrashAlt', C.accent4]], 18);
  destaqueFinal(s, 'O plano oficial nunca soube desse treino.', 5.7, 1.0, 25);
  s.addNotes('Parte C, 6 min. O Git protege um commit que não está em nenhum outro lugar. Se faltar tempo, faça esta parte no projetor.');

  s = novo('CONTEUDO', TR);
  s.addText('E na semana perdida?', { placeholder: 'title' });
  emLinha(s, 1.5, 2.6, [['Segunda', 'A última linha', 'FaTools', C.accent1], ['Quarta', 'A prensa nova', 'FaTools', C.accent3], ['Quinta', 'O limite novo', 'FaTools', 'B78900'], ['Sexta', 'Uma cópia por cima', 'FaSave', C.accent4]], { tam: 18, tamT: 21 });
  cartao(s, 0.6, 4.35, 12.1, 1.05, { fill: LAR, sombra: false });
  txt(s, 'O que mudaria se cada técnico tivesse a sua branch?', { x: 0.9, y: 4.35, w: 11.5, h: 1.05, fontSize: 27, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'E o que ainda faltaria?', 5.75, 0.95, 27);
  s.addNotes('3 min. As três correções e o título novo existiriam ao mesmo tempo, cada um na sua branch. O que ainda faltaria: alguém para juntar com cuidado. É o pull request, na próxima etapa.');

  // ===== E3 (14 a 17)
  const RE = 'Um repositório para o trio';
  pres.addSection({ title: RE });
  aberturaAtividade(RE, { n: 2, titulo: 'O repositório do trio', formato: 'AT02 · em trios, cada um no seu computador · 25 min', icone: 'FaCloud',
    ensinado: ['Um repositório privado para a equipe', 'Convidar e aceitar', 'Clonar e executar'],
    ferramenta: ['GitHub, com a conta da Aula 15', 'Terminal', 'Visual Studio', 'A pasta Monitor_do_Trio'],
    esperado: ['O mesmo programa nos três computadores', 'A resposta “up to date with origin/main”', 'O docente convidado'],
    conduzir: 'A pessoa 1 cria enquanto as pessoas 2 e 3 leem (14 min); clonar (7); conferir (4).',
    notas: 'E3, 30 min com os slides 14 a 17. Comece pelas pessoas 1. Antes do commit, o git status não pode mostrar bin nem obj. Na tela de criação, Private marcado. Convite: e-mail, ou o endereço do repositório com /invitations no fim (não testado; confira no ensaio). Gabarito, seção 2.' });

  s = novo('ATIVIDADE', RE);
  s.addText('Quem faz o quê', { placeholder: 'title' });
  [['Pessoa 1', ['Copia a pasta e executa', 'Grava o ponto de partida', 'Cria o repositório no site', 'Envia e convida'], C.accent1], ['Pessoas 2 e 3', ['Leem o Program.cs e o README', 'Respondem as três perguntas', 'Aceitam o convite', 'Clonam e executam'], C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 4.0, { line: b[2] });
    txt(s, b[0], { x: x + 0.3, y: 1.65, w: 5.3, h: 0.6, fontSize: 24, bold: true, color: b[2], valign: 'middle' });
    b[1].forEach((t, k) => { selo(s, k + 1, x + 0.3, 2.42 + k * 0.74, 0.55, b[2]); txt(s, t, { x: x + 1.05, y: 2.42 + k * 0.74, w: 4.75, h: 0.55, fontSize: 19, valign: 'middle' }); });
  });
  destaqueFinal(s, 'Ninguém espera parado: quem não cria, lê o programa que vai mudar.', 5.8, 0.95, 22);
  s.addNotes('Partes A e B, 21 min. Respostas da leitura: MostrarTitulo; 70 °C, na constante TemperaturaDeAlerta; um pull request e a revisão de outra pessoa. Quem não conseguir clonar em 7 min trabalha ao lado de um colega e clona no intervalo.');

  s = novo('ATIVIDADE', RE);
  s.addText('Três cuidados ao criar', { placeholder: 'title' });
  tresAoLado(s, 1.55, 2.6, [['Privado', 'Private marcado antes de criar', 'FaLock', C.accent4], ['Vazio', 'Sem README e sem .gitignore: eles já estão na pasta', 'FaBoxOpen', C.accent2], ['Letra por letra', 'Leia o usuário em voz alta antes de convidar', 'FaUserPlus', C.accent1]], 19);
  terminal(s, [PS1('git remote add origin https://github.com/SEU-USUARIO/monitor-do-trio.git', '\\...'), PS1('git push -u origin main', '\\...')], 0.6, 4.5, 12.1, 1.05, 14);
  destaqueFinal(s, 'O endereço é o do seu repositório: copie do site.', 5.85, 0.9, 22);
  s.addNotes('"rejected" no primeiro push: o repositório nasceu com README. Apague no site e crie de novo, vazio. "repository not found" no clone: o convite não foi aceito, ou o login é de outra conta (Guia do Git, seção 27).');

  s = novo('ATIVIDADE', RE);
  s.addText('Os três estão prontos?', { placeholder: 'title' });
  terminal(s, [PS1('git status', '\\monitor-do-trio'), 'On branch main', "Your branch is up to date with 'origin/main'.", '', 'nothing to commit, working tree clean'], 0.6, 1.5, 7.3, 2.45, 16);
  consoleTela(s, ['==========================================', '  MONITOR DO TRIO - Linha de prensas', '==========================================', 'P-03  hora 1  62,0 °C  normal', '...', 'Alertas no turno: 4'], 0.6, 4.15, 7.3, 2.3, 15);
  tresCartoes(s, 8.15, 4.55, 1.5, 1.66, 1.48, [['A mesma resposta', 'Nos três computadores', 'FaCheck', C.accent3], ['A mesma tela', 'Quatro alertas', 'FaTv', C.accent1], ['O mesmo lugar', 'Privado, com o docente', 'FaLock', C.accent2]], 18);
  s.addNotes('Parte C, 4 min. A turma toda digita git status ao mesmo tempo. A tela real tem 12 leituras; aqui só a primeira. Um trio atrasado começa a AT03 com dois computadores prontos.');

  // ===== E4 (18 a 27)
  const PJ = 'Peça para juntar';
  pres.addSection({ title: PJ });
  s = novo('ESCURO', PJ);
  secao(s, 'Peça para juntar', 'A mudança está pronta. Quem decide que ela entra?', 'FaCodeBranch', 'E4, 40 min com os slides 18 a 26: demonstração da cantina (8), AT03 (30), fechamento (2).');

  s = novo('CONTEUDO', PJ);
  s.addText('O caminho de uma mudança', { placeholder: 'title' });
  await imagem(s, AI('caminho_do_pull_request.png'), 0.6, 1.3, 12.1, 4.45, 'No computador: criar a branch, mudar e testar, enviar. No site: pedir para juntar, o colega revisa, juntar. De volta ao computador: todos trazem a main', { moldura: false });
  destaqueFinal(s, 'Pull request: um pedido para juntar, com conversa.', 5.95, 0.85, 24);
  s.addNotes('1 min. Os sete passos: hoje, antes do intervalo, vamos até o 4. Conhecimento 7.2 Pull Requests (PC p. 30). Material Teórico, seção 6.');

  s = novo('CONTEUDO', PJ);
  s.addText('Enviar a branch e achar o aviso', { placeholder: 'title' });
  terminal(s, ['PS C:\\LOG\\cantina-do-time> git push -u origin melhoria-total', ' * [new branch]      melhoria-total -> melhoria-total'], 0.6, 1.5, 12.1, 1.1, 17);
  await imagem(s, GH('gh_08_aviso_pull_request.png'), 0.6, 2.85, 12.1, 2.3, 'O aviso amarelo no site, com o botão Compare & pull request marcado');
  destaqueFinal(s, 'Ninguém foi recusado: a linha é só minha. E a main continua igual.', 5.6, 1.1, 24);
  s.addNotes('Demonstração, 3 min: git switch -c melhoria-total; colar as duas linhas do Roteiro_da_Demonstracao; executar (Total: 25,20); add, commit, push -u. No site, atualizar a página. O aviso some depois de um tempo: aí é Pull requests, New pull request.' + NOTA_TELA);

  s = novo('CONTEUDO', PJ);
  s.addText('O formulário do pedido', { placeholder: 'title' });
  await imagem(s, GH('gh_09_abrir_pull_request.png'), 0.6, 1.35, 6.1, 5.45, 'O formulário com quatro marcas: base e compare, título, descrição e o botão Create pull request', { esquerda: true, topo: true });
  tresCartoes(s, 6.95, 5.75, 1.35, 1.38, 1.24, [['1. Quem recebe e quem traz', 'base: main; compare: a sua branch', 'FaRandom', C.accent1], ['2. O título', 'O que mudou, sem abrir o código', 'FaTag', C.accent3], ['3. A descrição', 'O que mudou, por que e como testei', 'FaFileAlt', C.accent2], ['4. Create pull request', 'Só depois de ler tudo', 'FaCheck', C.accent1]], 17);
  s.addNotes('Demonstração, 3 min. Leia em voz alta: "a main recebe; a melhoria-total traz". Cole o título e a descrição do roteiro. Clique em Create pull request e NÃO junte: ele será revisado depois do intervalo.' + NOTA_TELA);

  s = novo('CONTEUDO', PJ);
  s.addText('Um pedido que outra pessoa entende', { placeholder: 'title' });
  tabela(s, [['', 'Não ajuda', 'Ajuda'], ['Título', '“mudanças”', '“Mostra o total do pedido”'], ['Por que', '“porque sim”', '“Quem está no caixa não precisa fazer a conta.”'], ['Como testei', '“funcionou”', '“Executei com 3 copos: apareceu Total: 25,20.”']], 0.6, 1.5, 12.1, [2.2, 3.4, 6.5], { tam: 21, rowH: 0.88, negritoCol0: true });
  destaqueFinal(s, 'Quem lê precisa conseguir repetir o seu teste.', 5.6, 1.1, 26);
  s.addNotes('1 min. É o que o critério LOG-SA4-CR01 pede: título e descrição da mudança. "Funcionou" não basta: o que você executou, e o que apareceu? Material Teórico, seção 7.');

  aberturaAtividade(PJ, { n: 3, titulo: 'A minha melhoria e o meu pull request', formato: 'AT03 · individual, no repositório do trio · 30 min', icone: 'FaLaptopCode',
    ensinado: ['Mudar o código na própria branch', 'Enviar a branch', 'Abrir um pull request que se explica'],
    ferramenta: ['Visual Studio e Terminal', 'GitHub', 'O arquivo da sua melhoria', 'O modelo do pull request'],
    esperado: ['A linha nova na tela', 'Um pull request aberto por pessoa', 'A main ainda sem as melhorias'],
    conduzir: 'Dividir (5 min); mudar na branch (12); enviar (5); pedir para juntar (8). Ninguém junta ainda.',
    notas: 'Diga ANTES de começar: "o rascunho funciona e não está perfeito, de propósito. Quem achar guarda segredo". Senão, metade corrige antes, e não sobra o que revisar. AT07 para quem travar entre o Terminal e o site. Exemplos de título e descrição no Gabarito, seção 3. O que há para achar em cada rascunho: Gabarito, seção 5.' });

  s = novo('ATIVIDADE', PJ);
  s.addText('Três melhorias, três linhas', { placeholder: 'title' });
  await imagem(s, AI('tres_branches.png'), 0.6, 1.35, 12.1, 3.95, 'Três branches saem do mesmo ponto da main. Cada uma tem o rascunho e a revisão, e volta para a main uma de cada vez', { moldura: false });
  destaqueFinal(s, 'O rascunho funciona, mas não está perfeito, de propósito. Achou? Guarde segredo.', 5.6, 1.1, 22);
  s.addNotes('Parte A, 5 min, em trio. A tabela: pessoa 1, melhoria-titulo, em MostrarTitulo; pessoa 2, melhoria-leituras, em MostrarLeituras; pessoa 3, melhoria-resumo, em MostrarResumo. Ninguém mexe no mesmo método: por isso hoje não há conflito. Ninguém mexe em Classificar (é da Aula 19).');

  s = novo('ATIVIDADE', PJ);
  s.addText('Primeiro a branch, depois o código', { placeholder: 'title' });
  passoComando(s, 1.4, 0.68, 0.78, [['Crie a branch', 'git switch -c NOME-DA-BRANCH'], ['Confira o asterisco', 'git branch'], ['Cole o código, execute e ache a linha nova', 'No Visual Studio', 1], ['Veja o que mudou: só linhas com +', 'git diff'], ['Grave com a mensagem do seu arquivo', E_DEPOIS('git add .', 'git commit -m "..."')], ['Envie a branch', 'git push -u origin NOME-DA-BRANCH']], { tam: 18, tamC: 16, wT: 5.0 });
  destaqueFinal(s, 'Mostre o seu git branch antes de colar.', 6.15, 0.7, 22);
  s.addNotes('Partes B e C, 17 min. Passe nas mesas com uma pergunta só: "mostre o seu git branch". Esqueceu a branch e já mudou: git switch -c NOME, e a mudança vai junto. Já fez o commit na main: o mesmo comando, sem enviar a main. Guia do Git, seções 30 e 40.');

  s = novo('ATIVIDADE', PJ);
  s.addText('Antes de clicar em Create pull request', { placeholder: 'title' });
  linhas(s, 1.5, 0.95, 1.1, [['base: main', 'E a minha branch em compare', C.accent1], ['O título', 'Leia para o trio: “o que mudou no programa?”', C.accent3], ['As três partes', 'O que mudou, por que e como testei', C.accent3], ['Com as suas palavras', 'Quem escreveu foi você, e não o arquivo', C.accent2]], { tam: 20, tamT: 21, wT: 3.7 });
  destaqueFinal(s, 'Abriu? Não junte ainda. A main já tem as melhorias?', 6.0, 0.8, 23);
  s.addNotes('Parte D, 8 min, e 2 min de fechamento. A main ainda não tem nada: ninguém junta sem revisão. O título se corrige no lápis ao lado dele. Quem clicou em Merge sem querer: deixe assim; o colega comenta no pedido já juntado, e a correção vai num novo.');

  s = novo('ESCURO', PJ);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta, você vai revisar o código de um colega.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('Intervalo não letivo, de 15 min. Veja se cada trio tem três pull requests abertos: os que faltam são a sua primeira parada na volta.');

  // ===== E5 (28 a 32)
  const VA = 'O VAR do código';
  pres.addSection({ title: VA });
  s = novo('ESCURO', VA);
  secao(s, 'O VAR do código', 'A cabine revisa o lance, e não o jogador', 'FaVideo', 'E5, 25 min com os slides 28 a 32: o VAR (3), AT04 (19), conversa (3). "O que a cabine revisa: o lance ou o jogador?" É a regra do dia.');

  aberturaAtividade(VA, { n: 4, titulo: 'O VAR do código: treino de revisor', formato: 'AT04 · em trios, com as cartas · 19 min', icone: 'FaIdCard',
    ensinado: ['O que um comentário precisa ter', 'As três regras do código limpo, no código dos outros', 'Falar do código, e não da pessoa'],
    ferramenta: ['Cartas O VAR do código', 'Lista do Revisor', 'Sem computador'],
    esperado: ['Os oito comentários em três montes', 'Um comentário escrito por pessoa', 'Algo de bom no código, com o motivo'],
    conduzir: 'Três montes: ajuda, vago, fala da pessoa ou ofende (8 min); escrever o seu (11).',
    notas: 'Prepara o LOG-SA4-CR04 (LOG-CB11) e o CR05 (LOG-CS03). Montes: ajudam A, C, F, G; vagos E, H; falam da pessoa ou ofendem B, D. O F não pede mudança: diz que caso foi testado. Parte B, na barra de vida: x, 120 e o 30 do if, um para cada pessoa. Gabarito, seção 4.' });

  s = novo('CONTEUDO', VA);
  s.addText('O que olhar no código do colega', { placeholder: 'title' });
  emLinha(s, 1.55, 3.55, [['O nome', 'Sem ler o resto, dá para saber o que ele guarda?', 'FaTag', C.accent1], ['O número solto', 'Alguém vai querer mudar? Ele já tem uma constante?', 'FaHashtag', C.accent2], ['O método', 'Faz uma tarefa só? Tem um bloco copiado?', 'FaPuzzlePiece', C.accent3], ['O que está bom', 'O que você faria igual?', 'FaStar', 'B78900']], { tam: 18, tamT: 21 });
  destaqueFinal(s, 'As três primeiras são as regras da Aula 14. Agora, no código de outra pessoa.', 5.5, 1.1, 21);
  s.addNotes('Antes da Parte B. Técnicas de código limpo, 3.8 (PC p. 30). O i do for é a exceção dos nomes curtos. A Lista do Revisor tem as mesmas perguntas e fica na mesa.');

  s = novo('CONTEUDO', VA);
  s.addText('Vi, Por quê, Sugestão', { placeholder: 'title' });
  await imagem(s, AI('vi_por_que_sugestao.png'), 0.6, 1.35, 12.1, 3.45, 'Vi: o 8.40 está solto na conta. Por quê: é o preço do açaí, e alguém vai esquecer de trocar. Sugestão: uma constante PrecoDoAcai', { moldura: false });
  tresAoLado(s, 4.95, 1.05, [['Fale da linha', 'E não de quem escreveu', 'FaCode', C.accent1], ['Pode ser pergunta', '“Por que 2?”', 'FaQuestion', C.accent2], ['Dê uma saída', 'Que o colega consiga usar', 'FaLightbulb', C.accent3]], 16);
  destaqueFinal(s, 'Eu gostaria de receber este comentário?', 6.2, 0.62, 20);
  s.addNotes('1 min, e fica na tela durante a Parte B (10 min). O exemplo é da cantina, e não do Monitor do Trio. Se aparecer uma piada com alguém da sala, volte à carta D: "em que linha está isso?".');

  s = novo('CONTEUDO', VA);
  s.addText('E quem recebe, faz o quê?', { placeholder: 'title' });
  balao(s, '“Concordo. Criei a constante PrecoDoAcai e já enviei.”', 0.6, 1.5, 9.6, 1.05, 'E1F1E7', 23);
  balao(s, '“Pensei diferente: ... O que você acha?”', 1.85, 2.8, 9.6, 1.05, 'FFF2C9', 23);
  balao(s, '“Não entendi. Você pode mostrar como ficaria?”', 3.1, 4.1, 9.6, 1.05, 'E3ECF8', 23);
  destaqueFinal(s, 'Leia tudo antes de responder. Quem revisa também pode estar errado.', 5.6, 1.05, 23);
  s.addNotes('3 min. Três respostas possíveis, todas boas. Discordar com motivo atende o critério. Material Teórico, seção 12.');

  // ===== E6 (33 a 41)
  const RV = 'Revisar, responder e juntar';
  pres.addSection({ title: RV });
  s = novo('CONTEUDO', RV);
  s.addText('Verde entrou, vermelho saiu', { placeholder: 'title' });
  await imagem(s, GH('gh_10_files_changed.png'), 0.6, 1.4, 8.3, 3.9, 'A aba Files changed e as duas linhas novas em verde, com o botão azul de mais', { esquerda: true, topo: true });
  tresCartoes(s, 9.1, 3.6, 1.4, 1.95, 1.75, [['1. Files changed', 'Só as linhas que mudaram', 'FaFileAlt', C.accent1], ['2. O + azul', 'Aparece quando o mouse passa na linha', 'FaMousePointer', C.accent2]], 17);
  destaqueFinal(s, 'Antes do código, leia o título e a descrição.', 5.6, 1.1, 25);
  s.addNotes('E6, 50 min com os slides 33 a 41: demonstração (8), AT05 partes A, B e C (40), conversa (2). Demonstração, 2 min: abra o pull request da cantina em Files changed. Quem não distingue as cores olha os sinais + e -.' + NOTA_TELA);

  s = novo('CONTEUDO', RV);
  s.addText('Comentar na linha', { placeholder: 'title' });
  await imagem(s, GH('gh_11_comentario_na_linha.png'), 0.6, 1.4, 6.6, 4.95, 'A caixa de comentário na linha 7, com o texto sobre o 8.40 solto e o botão Start a review', { esquerda: true, topo: true });
  tresCartoes(s, 7.45, 5.25, 1.4, 1.68, 1.5, [['1. O comentário', 'Vi, Por quê, Sugestão', 'FaComments', C.accent1], ['2. Start a review', 'No primeiro. Nos outros: Add review comment', 'FaPlay', C.accent3], ['Pending', 'Só você vê, até enviar', 'FaEyeSlash', C.accent4]], 18);
  s.addNotes('Demonstração, 1 min. Cole o comentário do roteiro. O botão Comment publica um comentário só, na hora; hoje usamos a revisão, para enviar tudo junto.' + NOTA_TELA);

  s = novo('CONTEUDO', RV);
  s.addText('Enviar a revisão', { placeholder: 'title' });
  await imagem(s, GH('gh_12_enviar_revisao.png'), 0.6, 1.35, 6.0, 5.4, 'O painel Finish your review: comentário geral, as opções Comment, Approve e Request changes, e o botão Submit review', { esquerda: true, topo: true });
  tresCartoes(s, 6.85, 5.85, 1.35, 1.38, 1.24, [['1. O comentário geral', 'Diga o que está bom', 'FaStar', C.accent1], ['2. Comment', 'Deixei comentários', 'FaComments', C.accent3], ['Approve ou Request changes', 'Pode juntar, ou precisa mudar antes', 'FaUserCheck', C.accent2], ['3. Submit review', 'Sem ele, o colega não vê nada', 'FaEyeSlash', C.accent4]], 18);
  s.addNotes('Demonstração, 1 min. No comentário geral, diga o que está bom. Aqui, Approve e Request changes estão apagados porque o pedido é da mesma conta: ninguém aprova o próprio. Na equipe, ficam disponíveis (segundo a documentação do GitHub; não testado com segunda conta).' + NOTA_TELA);

  s = novo('CONTEUDO', RV);
  s.addText('Responder e corrigir', { placeholder: 'title' });
  await imagem(s, GH('gh_14_resposta_e_correcao.png'), 0.6, 1.35, 5.75, 5.45, 'A resposta de quem escreveu, a marca Outdated e o botão Resolve conversation', { esquerda: true, topo: true });
  tresCartoes(s, 6.6, 6.1, 1.35, 1.38, 1.24, [['Corrija na mesma branch', 'add, commit, push: o pedido se atualiza sozinho', 'FaCodeBranch', C.accent1], ['1. Responda', 'O que você fez, ou por que não fez', 'FaReply', C.accent3], ['2. Outdated', 'A linha comentada já mudou', 'FaClock', C.accent5], ['3. Resolve conversation', 'Quem comentou confere e clica', 'FaCheck', C.accent2]], 17);
  s.addNotes('Demonstração, 4 min. Troque de papel: crie a constante, troque o t por total, execute, add, commit "Revisão: constante e nome do total", push. Recarregue a página. Não se abre outro pull request.' + NOTA_TELA);

  aberturaAtividade(RV, { n: 5, titulo: 'Desafio: revisar, responder e juntar', formato: 'AT05 · em trios, no GitHub e no Visual Studio · 40 min', icone: 'FaUserCheck',
    ensinado: ['Revisar o código de um colega', 'Responder com calma e corrigir', 'Juntar um pedido de cada vez'],
    ferramenta: ['GitHub', 'Visual Studio e Terminal', 'A Lista do Revisor, na mesa'],
    esperado: ['Dois comentários em linhas e um geral', 'Resposta em todos os que recebeu', 'Três pedidos juntados'],
    conduzir: 'Revisar em silêncio (15 min); responder e corrigir (15); juntar na ordem 1, 2, 3 (10).',
    notas: 'Desafio profissional da SA4. LOG-SA4-CR01 é registrado hoje, com a lista P1 a P5. Primeira amostra do CR04, com nível provisório. Observação do CR05, sem nível. O que há para achar: 1, x e 12; 2, o 70 duas vezes e d; 3, m e p e o método com duas tarefas. Gabarito, seção 5. Quem terminar antes faz a AT06.' });

  s = novo('ATIVIDADE', RV);
  s.addText('Quem revisa quem', { placeholder: 'title' });
  await imagem(s, AI('quem_revisa_quem.png'), 0.6, 1.4, 7.7, 3.6, 'A pessoa 1 revisa a 2, a 2 revisa a 3 e a 3 revisa a 1', { moldura: false });
  tresCartoes(s, 8.5, 4.2, 1.4, 1.22, 1.08, [['Leia primeiro', 'Título e descrição', 'FaBookOpen', C.accent1], ['Dois comentários', 'Em linhas do código', 'FaComments', C.accent2], ['Um geral', 'O que está bom', 'FaStar', C.accent3]], 17);
  destaqueFinal(s, 'Só vale o que você sabe explicar. Terminou? Submit review.', 5.6, 1.1, 24);
  s.addNotes('Parte A, 15 min, em silêncio. Aos 5 min, em quem não comentou: "leia só os nomes das variáveis. Algum você não entendeu?". Aos 12: "quem já clicou em Submit review?". Grupo de quatro: 1, 2, 3, 4 e volta para o 1.');

  s = novo('ATIVIDADE', RV);
  s.addText('Agora o revisado é você', { placeholder: 'title' });
  passoComando(s, 1.4, 0.78, 0.9, [['Leia todos os comentários antes de responder', 'No site, em Conversation', 1], ['Decida: concordo, penso diferente ou não entendi', 'Lista do Revisor, parte 3', 1], ['Confira onde está, corrija e execute', 'git branch'], ['Grave', E_DEPOIS('git add .', 'git commit -m "Revisão: ..."')], ['Envie: o pedido se atualiza sozinho', 'git push']], { tam: 18, tamC: 14, wT: 5.05 });
  destaqueFinal(s, 'Depois, responda a cada comentário no site. O assunto é o código, e não você.', 6.02, 0.8, 21);
  s.addNotes('Parte B, 15 min. Quem não entendeu pergunta no site, e não de longe. "ok" não é resposta: "quem ler daqui a um mês vai saber o que você fez?". Pessoa 3 tem mais trabalho: pode trocar os nomes agora e deixar o método novo para depois, com o motivo escrito. Observe a LOG-CS03.');

  s = novo('ATIVIDADE', RV);
  s.addText('Juntar: três cliques, os três olhando', { placeholder: 'title' });
  await imagem(s, GH('gh_15_juntar.png'), 0.6, 1.35, 5.1, 5.45, 'Os três momentos: Merge pull request, Confirm merge e Delete branch', { esquerda: true, topo: true });
  tresCartoes(s, 5.95, 6.75, 1.35, 1.38, 1.24, [['Quem revisou', 'Confere, resolve as conversas e marca Approve', 'FaUserCheck', C.accent3], ['Quem escreveu', '1. Merge pull request   2. Confirm merge', 'FaCodeBranch', C.accent1], ['E apaga a branch', '3. Delete branch', 'FaTrashAlt', C.accent5], ['Na ordem', 'Pessoa 1, pessoa 2, pessoa 3', 'FaListOl', C.accent2]], 18);
  s.addNotes('Parte C, 10 min. Um de cada vez, na mesma tela. O passo Confirm merge mostra o e-mail da conta: cuidado se for no projetor. O botão Revert, que aparece depois, abre um pedido para desfazer: não usar.' + NOTA_TELA);

  s = novo('ATIVIDADE', RV);
  s.addText('Pode juntar?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.1, [['Tudo respondido', 'Nenhum comentário sem resposta', 'FaReply', C.accent1], ['O programa executa', 'Depois da correção', 'FaPlay', C.accent3], ['O colega aprovou', 'Quem revisou disse que pode', 'FaUserCheck', C.accent2]], 19);
  cartao(s, 0.6, 4.0, 12.1, 1.35, { line: C.accent4 });
  circuloIcone(s, 'FaExclamationTriangle', 0.9, 4.25, 0.85, C.accent4);
  txt(s, 'Apareceu “This branch has conflicts”? Parem e chamem o docente.', { x: 2.05, y: 4.0, w: 10.4, h: 1.35, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  destaqueFinal(s, 'Um comentário que você recebeu e que melhorou o código: qual foi?', 5.7, 1.05, 23);
  s.addNotes('Fica na tela durante a Parte C. Conflito não deve acontecer: as três melhorias foram juntadas nas seis ordens, sem conflito. Se aparecer, alguém mexeu fora do lugar: feche o pedido, atualize a main, crie outra branch e cole de novo (Gabarito, seção 5). Conversa final, 2 min.');

  // ===== E7 (42 a 44)
  const TZ = 'De volta aos computadores';
  pres.addSection({ title: TZ });
  s = novo('ATIVIDADE', TZ);
  s.addText('O site juntou. E o seu computador?', { placeholder: 'title' });
  cartao(s, 0.6, 1.5, 12.1, 1.15, { fill: LAR, sombra: false });
  txt(s, 'Antes de qualquer comando: o que o seu programa vai mostrar?', { x: 0.9, y: 1.5, w: 11.5, h: 1.15, fontSize: 26, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  terminal(s, [PS1('git switch main', '\\monitor-do-trio'), PS1('git pull', '\\monitor-do-trio')], 0.6, 2.95, 7.3, 1.2, 16);
  passos(s, ['Vá para a main', 'Traga o que está na nuvem', 'Execute de novo', 'Apague a branch que já foi juntada'], 8.15, 2.95, 4.55, 0.62, 0.72, 16);
  txt(s, 'Todos fazem isso, e não só quem juntou.', { x: 0.6, y: 4.4, w: 7.3, h: 1.2, fontSize: 22, italic: true, color: C.text2, valign: 'middle' });
  destaqueFinal(s, 'Quantas das linhas novas você escreveu?', 5.95, 0.85, 25);
  s.addNotes('E7, 15 min com os slides 42 a 44. Parte D, 10 min. Palpite antes. Depois do git pull, aparecem as três melhorias: cada pessoa escreveu uma. "Already up to date" sem as melhorias: o pull foi feito na branch, e não na main. git branch -d recusado: falta o pull na main.');

  s = novo('CONTEUDO', TZ);
  s.addText('O desenho das branches', { placeholder: 'title' });
  terminal(s, ['PS C:\\LOG\\cantina-do-time> git log --oneline --graph', '*   90db341 Merge pull request #6 from SEU-USUARIO/melhoria-total', '|\\', '| * 8e96d58 Revisão: constante e nome do total', '| * 3abcd24 Update Cantina/Program.cs', '| * cd79dfb Mostra o total do pedido', '|/', '*   d7e3c09 (...)'], 0.6, 1.5, 12.1, 3.3, 17);
  tresAoLado(s, 5.05, 1.1, [['A linha da esquerda', 'É a main', 'FaRoute', C.accent1], ['A que abre e fecha', 'É a branch', 'FaCodeBranch', C.accent2], ['Para sair', 'Aperte q', 'FaKeyboard', C.accent3]], 17);
  destaqueFinal(s, 'Quem mudou, o que mudou e quem juntou: está tudo aqui.', 6.35, 0.55, 18);
  s.addNotes('2 min. O exemplo é o da cantina. O commit "Update Cantina/Program.cs" é o de uma sugestão aceita no site (Guia do Git, seção 36). No repositório do trio aparecem três junções. É a rastreabilidade do padrão 1.2.3 (PC p. 14).');

  s = novo('CONTEUDO', TZ);
  s.addText('A semana perdida e a aula de hoje', { placeholder: 'title' });
  tabela(s, [['', 'Na semana perdida', 'Hoje'], ['Pessoas no mesmo arquivo', 'Três', 'Três'], ['Onde cada um mudou', 'Em cópias soltas', 'Na sua branch'], ['Quem conferiu', 'Ninguém', 'Um colega'], ['Mudanças perdidas', 'Três correções', '?']], 0.6, 1.5, 12.1, [4.3, 3.9, 3.9], { tam: 21, rowH: 0.76, negritoCol0: true });
  destaqueFinal(s, 'O que foi diferente: a ferramenta ou o jeito de trabalhar?', 5.65, 1.05, 25);
  s.addNotes('5 min. Hoje: nenhuma mudança perdida. Peça duas respostas, uma sobre a ferramenta e outra sobre as pessoas. As duas coisas: a branch guarda, e o combinado de revisar faz alguém olhar.');

  // ===== E8 (45 a 48)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Complete com o que você viu hoje', { placeholder: 'title' });
  linhas(s, 1.55, 1.2, 1.42, [['A branch', '“Cada mudança fica...”', C.accent1], ['O pull request', '“É um pedido para...”', C.accent3], ['A revisão', '“A gente revisa..., e não...”', C.accent2]], { tam: 23, tamT: 23, wT: 3.4 });
  destaqueFinal(s, 'O VAR revisa o lance, e não o jogador.', 5.9, 0.95, 25);
  s.addNotes('E8, 15 min com os slides 45 a 48. 4 min aqui. Esperado: na sua linha, sem mexer na main; juntar, com conversa; o código, e não a pessoa.');

  s = novo('ATIVIDADE', FE);
  s.addText('Confira o seu pull request', { placeholder: 'title' });
  ['Sai de uma branch minha, e não da main', 'O título diz o que mudou', 'A descrição tem: o que mudou, por que e como testei', 'Tem resposta minha em todos os comentários', 'Recebeu a correção na mesma branch, ou o motivo de não corrigir'].forEach((t, i) => {
    const y = 1.5 + i * 0.84;
    cartao(s, 0.6, y, 12.1, 0.72);
    selo(s, i + 1, 0.78, y + 0.1, 0.52, C.accent1);
    txt(s, t, { x: 1.6, y, w: 10.8, h: 0.72, fontSize: 21, valign: 'middle' });
  });
  destaqueFinal(s, 'Faltou alguma coisa? Ainda dá: o título e a descrição podem ser editados.', 5.85, 0.95, 21);
  s.addNotes('4 min. É a lista P1 a P5 do LOG-SA4-CR01. Cada um abre o seu pull request, em Pull requests, Closed, e marca na última folha do caderno. A coluna do docente é preenchida depois da aula.');

  s = novo('ATIVIDADE', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  ['Criar uma branch e explicar por que a pasta muda', 'Abrir um pull request com título e descrição', 'Comentar com Vi, Por quê e Sugestão', 'Receber um comentário, corrigir e responder', 'Trazer para o meu computador o que a equipe juntou'].forEach((t, i) => {
    const y = 1.45 + i * 0.8;
    cartao(s, 0.6, y, 9.4, 0.68);
    selo(s, i + 1, 0.75, y + 0.09, 0.5, C.accent1);
    txt(s, t, { x: 1.5, y, w: 8.3, h: 0.68, fontSize: 19, valign: 'middle' });
  });
  [['Sei sozinho', C.accent3], ['Sei com ajuda', 'B78900'], ['Ainda não sei', C.accent4]].forEach((b, i) => {
    s.addShape(pres.shapes.OVAL, { x: 10.4, y: 1.5 + i * 1.3, w: 0.95, h: 0.95, fill: { color: b[1] }, line: { type: 'none' }, objectName: 'Luz: ' + b[0] });
    txt(s, b[0], { x: 11.5, y: 1.5 + i * 1.3, w: 1.35, h: 0.95, fontSize: 16, bold: true, valign: 'middle' });
  });
  destaqueFinal(s, 'Embaixo, escreva um comentário de hoje que ajudou você.', 5.75, 0.95, 23);
  s.addNotes('4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha a folha: ela também tem a conferência do pull request.');

  s = novo('ESCURO', FE);
  s.addText('E se duas pessoas mudarem a mesma linha?', { placeholder: 'title' });
  s.addText('Próxima aula: o conflito, e como resolver sem perder o trabalho de ninguém.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaExclamationTriangle', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Não apague o repositório do trio: a próxima aula começa nele.', { x: 0.8, y: 5.65, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('3 min. Aula 19 (plano de ensino, linha LOG-A019): conflitos. Hoje cada um mexeu num método. Deixe a pergunta no ar. Confira se os três pull requests de cada trio foram juntados.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
