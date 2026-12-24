// Gera a apresentação da Aula 19 de LOG (LOG-A019): Aula_019/Apresentacao.pptx
// Uso: node slides_log_a019.js
// Empresa, pessoas, mensagens e dados fictícios (Metalúrgica Horizonte). Respostas do Git copiadas das execuções reais (codigo_a019.py, 24/12/2026);
// as telas do site e do Visual Studio são capturas reais de 24/12/2026 (telas_a019.py).
// Os montes da AT02, o conflito resolvido do Monitor do Trio e os casos de teste preenchidos ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_019');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a019_slides');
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
pres.title = 'LOG — Aula 19: conflitos';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A019';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 19 — Conflitos: provocar, entender e resolver · Empresa, times, pessoas e dados são fictícios';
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
  const lista = ['FaCompress', 'FaHandshake', 'FaCloudSun', 'FaSnowflake', 'FaVideo', 'FaReply', 'FaEye', 'FaUserCheck', 'FaCodeBranch', 'FaComments', 'FaTag', 'FaHashtag', 'FaTrashAlt', 'FaUndo', 'FaStar', 'FaLock', 'FaBoxOpen', 'FaTrafficLight', 'FaMapSigns', 'FaGavel', 'FaVolumeUp', 'FaMapMarkerAlt', 'FaCalendarCheck', 'FaPeopleCarry', 'FaTasks', 'FaDollarSign', 'FaMoneyBillWave', 'FaHands', 'FaCookieBite', 'FaCloud', 'FaCloudUploadAlt', 'FaCloudDownloadAlt', 'FaGlobe', 'FaUserPlus', 'FaUsb', 'FaEnvelope', 'FaDesktop', 'FaImage', 'FaIdCard', 'FaHandshake', 'FaQuoteRight', 'FaLink', 'FaBookOpen', 'FaDoorOpen', 'FaWifi', 'FaClock', 'FaFolderOpen', 'FaMobileAlt', 'FaHandsHelping', 'FaQuestion', 'FaRobot', 'FaUtensils',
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

// ---------- Aula 19: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a019', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a019_telas', n);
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
const PS1 = (c, d = '') => `PS C:\\LOG\\Aula19${d}> ${c}`;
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
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 19', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Conflitos', { placeholder: 'title' });
  s.addText('Duas pessoas mudam a mesma linha. O Git para e pergunta. Quem responde é você.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA4 — A semana perdida da equipe de manutenção', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Provocar', 'Entender', 'Resolver'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.0, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.15, y, w: 2.0, h: 1.0, fontSize: 21, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, 15 min com os slides 1 a 5. Terceira aula da SA4. A frase do dia: "conflito não é erro: é uma pergunta do Git". As respostas (os montes da AT02, o conflito do trio e os casos de teste) ficam só nas anotações e no gabarito: o PDF vai para os alunos, depois da aula.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Duas ideias para a mesma falta', 'Individual, no Terminal', '32 min', 'FaFutbol', C.accent3],
    ['Quem fica?', 'Trio, com cartas', '16 min', 'FaIdCard', C.accent3],
    ['Três pedidos, e um conflito', 'Trio, no GitHub', '29 min', 'FaCodeBranch', C.accent1],
    ['Resolver o conflito do trio', 'Cada um resolve', '38 min', 'FaPuzzlePiece', C.accent2],
    ['O rascunho do parecer', 'Individual, no trio', '32 min', 'FaPencilAlt', C.accent1]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 3 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 3 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.65, w: 1.98, h: 1.05, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.7, w: 1.4, h: 0.85, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 2.0, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'A atividade 4 é o desafio: o programa volta a funcionar, e ninguém perde o trabalho.', 5.5, 0.95, 21);
  s.addNotes('E1 15 + E2 45 + E3 20 + E4 35 + E5 50 + E6 10 + E7 35 + E8 15 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5. Quem terminar a AT04 antes faz a AT06. A AT07 é o apoio.');

  s = novo('CONTEUDO', AB);
  s.addText('O que ficou vermelho na última aula', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.55, 1.3, 1.12, [['A pasta é a mesma, e o arquivo muda', 'O Git troca o que está dentro quando a branch muda', 'FaFolder', C.accent1], ['O pull request é um pedido para juntar', 'Com título, descrição e conversa', 'FaCodeBranch', C.accent3], ['Vi, Por quê, Sugestão', 'O comentário fala do código, e não da pessoa', 'FaComments', C.accent2]], 20);
  destaqueFinal(s, 'Que frase do semáforo teve mais vermelhos? Começamos por ela.', 5.65, 1.05, 23);
  s.addNotes('4 min com a capa e as atividades. Diga a frase com mais vermelhos e responda com um exemplo só. Se foi a primeira, troque de branch no projetor. Não revise as cinco.');

  s = novo('CONTEUDO', AB);
  s.addText('E se duas pessoas mudarem a mesma linha?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.35, [['O último ganha?', 'E o trabalho do outro?', 'FaTrophy', C.accent1], ['Dá erro?', 'E ninguém consegue juntar?', 'FaTimes', C.accent4], ['Ele junta?', 'Como ele saberia o que vocês queriam?', 'FaRandom', C.accent3]], 19);
  cartao(s, 0.6, 4.3, 12.1, 1.15, { fill: LAR, sombra: false });
  txt(s, 'Na última aula, três pessoas mudaram o mesmo arquivo, e nada sumiu.', { x: 0.9, y: 4.3, w: 11.5, h: 1.15, fontSize: 23, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Qual é o seu palpite?', 5.8, 0.95, 27);
  s.addNotes('4 min. Colha palpites e não responda ainda. Na Aula 18, cada um mexeu num método diferente; por isso não houve conflito. A resposta aparece na AT01, no computador de cada um.');

  s = novo('ATIVIDADE', AB);
  s.addText('Os três computadores iguais', { placeholder: 'title' });
  terminal(s, ['PS C:\\LOG\\Aula18\\monitor-do-trio> git switch main', 'PS C:\\LOG\\Aula18\\monitor-do-trio> git pull'], 0.6, 1.5, 7.3, 1.2, 15);
  consoleTela(s, ['==========================================', '  MONITOR DO TRIO - Linha de prensas', '  Leituras recebidas: 12 de 12', '==========================================', 'P-03  hora 1  62,0 °C  normal (faltam 8,0 °C)', '...', 'Alertas no turno: 4', 'Maior do turno: 74,5 °C, na P-07'], 0.6, 2.95, 7.3, 2.75, 15);
  tresCartoes(s, 8.15, 4.55, 1.5, 1.45, 1.28, [['A pasta é a da Aula 18', 'Não copie para outro lugar', 'FaFolder', C.accent2], ['A mesma tela', 'Nos três computadores', 'FaTv', C.accent1], ['Os arquivos de hoje', 'Em LOG\\Aula19', 'FaCopy', C.accent3]], 17);
  destaqueFinal(s, 'Não aparece “Leituras recebidas”? Levante a mão agora.', 5.95, 0.85, 23);
  s.addNotes('7 min. git switch main, git pull, executar. Trio com pedido aberto ou programa quebrado usa o ponto de partida (Guia do Docente, seção 4). Só faltam as melhorias? Pode seguir: os três pedidos de hoje funcionam sobre o programa original. A tela real tem 12 leituras; aqui só a primeira.');

  // ===== E2 (6 a 14)
  const DI = 'Duas ideias para a mesma falta';
  pres.addSection({ title: DI });
  s = novo('ESCURO', DI);
  secao(s, 'Duas ideias para a mesma falta', 'A linha é uma só. As ideias são duas. E as duas são boas.', 'FaFutbol', 'E2, 45 min com os slides 6 a 14: a ideia (6), como fazer (3), AT01 (32), conversa (4).');

  s = novo('CONTEUDO', DI);
  s.addText('O Git para e pergunta', { placeholder: 'title' });
  await imagem(s, AI('duas_ideias.png'), 0.6, 1.35, 12.1, 4.1, 'A branch ideia-da-lia e a main mudam a mesma linha. No ponto em que se encontram, o Git para e pergunta. Depois, você decide, e ficam as duas ideias', { moldura: false });
  destaqueFinal(s, 'Conflito não é erro: é uma pergunta do Git.', 5.8, 1.0, 27);
  s.addNotes('6 min com o slide 6. Siga o desenho com o dedo até o ponto vermelho. "A Lia quer no canto. Outra pessoa quer por cima da barreira. O Git sabe qual é a melhor?" Não: ele não entende de futebol. Material Teórico, seção 2.');

  aberturaAtividade(DI, { n: 1, titulo: 'Duas ideias para a mesma falta', formato: 'AT01 · individual, no Terminal · 32 min', icone: 'FaCode',
    ensinado: ['Provocar um conflito, de propósito', 'Ler as três marcas', 'Resolver, ou desistir sem perder nada'],
    ferramenta: ['Terminal', 'Bloco de Notas', 'O arquivo plano_de_jogo.txt', 'A Lista da Mesclagem, na mesa'],
    esperado: ['Diz de quem é cada lado', 'O arquivo com as duas ideias, sem marcas', 'O desenho das duas linhas no histórico'],
    conduzir: 'Provocar (12 min) e ler as marcas com a turma; resolver (12); desistir (8).',
    notas: 'Diga: "hoje eu quero que dê conflito. Quem não conseguir me chame". Isso tira o medo da mensagem. Salvar E fechar o Bloco de Notas antes de trocar de branch. O slide 10 só aparece depois que a maioria viu a palavra CONFLICT. Respostas no Gabarito, seção 1.' });

  s = novo('ATIVIDADE', DI);
  s.addText('Parte A: provoque', { placeholder: 'title' });
  passoComando(s, 1.4, 0.78, 0.9, [['Crie a branch da Lia', 'git switch -c ideia-da-lia'], ['Mude a linha da falta, salve, feche e grave', E_DEPOIS('git add .', 'git commit -m "..."')], ['Volte para a main', 'git switch main'], ['Mude a mesma linha, com a outra ideia, e grave', E_DEPOIS('git add .', 'git commit -m "..."')], ['Dê o seu palpite, e só então junte', 'git merge ideia-da-lia']], { tam: 18, tamC: 16, wT: 5.3 });
  destaqueFinal(s, 'Hoje eu quero que dê conflito. Não deu? Me chame.', 6.0, 0.8, 23);
  s.addNotes('3 min com a abertura; a Parte A leva 12. Não deu conflito: faltou o commit na main, ou as duas mudanças foram na mesma branch. "Already up to date": juntou estando na branch da Lia. Guia do Git, seção 41.');

  s = novo('CONTEUDO', DI);
  s.addText('As três marcas', { placeholder: 'title' });
  await imagem(s, AI('marcas_do_conflito.png'), 0.6, 1.4, 12.1, 3.75, 'As três marcas: o começo, com HEAD, que é a branch em que você está; a divisória; e o fim, com o nome da outra branch', { moldura: false });
  destaqueFinal(s, 'Em cima: a branch em que você está. Embaixo: o que está chegando.', 5.5, 1.15, 25);
  s.addNotes('Mostre SÓ depois que a maioria viu CONFLICT. Leia de cima para baixo com a turma: "onde eu estou? Então, de quem é o lado de cima?". Na AT01, em cima está a ideia da main, por cima da barreira; embaixo, a da Lia. Conhecimento 7.3 (PC p. 30). Material Teórico, seção 4.');

  s = novo('CONTEUDO', DI);
  s.addText('Quatro passos', { placeholder: 'title' });
  await imagem(s, AI('quatro_passos.png'), 0.6, 1.5, 12.1, 2.85, 'Um: pare e leia o que cada lado queria. Dois: escreva como deve ficar, sem as marcas. Três: execute e confira os casos de teste. Quatro: grave com git add e git commit', { moldura: false });
  tresAoLado(s, 4.6, 1.0, [['Não apague antes', 'Leia os dois lados', 'FaEye', C.accent1], ['Pode ser linha nova', 'Nem a de cima, nem a de baixo', 'FaPen', C.accent2], ['Só grave no fim', 'O Git aceita até com as marcas', 'FaExclamationTriangle', C.accent4]], 15);
  destaqueFinal(s, 'Ler, escrever, executar, gravar.', 5.9, 0.9, 27);
  s.addNotes('Escreva as quatro palavras no quadro: elas ficam lá a aula toda. O Git NÃO confere se as marcas saíram: git add e git commit funcionam com elas dentro. Material Teórico, seções 5 e 9.');

  s = novo('ATIVIDADE', DI);
  s.addText('Parte B: resolva', { placeholder: 'title' });
  passoComando(s, 1.4, 0.78, 0.9, [['Leia: as duas ideias podem valer juntas?', 'plano_de_jogo.txt', 1], ['Escreva uma linha só e apague as três marcas', 'No Bloco de Notas', 1], ['Confira o arquivo', 'type plano_de_jogo.txt'], ['Avise ao Git que está resolvido', 'git add .'], ['Termine a junção', 'git commit -m "Junta as duas ideias da falta"']], { tam: 18, tamC: 14, wT: 5.2 });
  destaqueFinal(s, 'Quantas linhas de falta o arquivo deve ter? E quantas marcas?', 6.0, 0.8, 23);
  s.addNotes('Parte B, 12 min. Uma linha de falta e nenhuma marca. "Committing is not possible because you have unmerged files": faltou o git add. Gravou com as marcas dentro: apague e grave um commit novo. No fim, git log --oneline --graph mostra as duas linhas se encontrando. Guia do Git, seção 42.');

  s = novo('ATIVIDADE', DI);
  s.addText('Parte C: desista sem perder nada', { placeholder: 'title' });
  terminal(s, [PS1('git merge ideia-do-caio', '\\AT01_DuasIdeias'), 'CONFLICT (content): Merge conflict in plano_de_jogo.txt', 'Automatic merge failed; fix conflicts and then commit the result.', '', PS1('git merge --abort', '\\AT01_DuasIdeias')], 0.6, 1.5, 12.1, 2.1, 17);
  tresAoLado(s, 3.9, 1.6, [['Volta tudo', 'Como estava antes do git merge', 'FaUndo', C.accent1], ['Nada se perde', 'As duas branches continuam lá', 'FaCheck', C.accent3], ['Só antes do commit', 'Depois, já não há o que abandonar', 'FaClock', C.accent2]], 17);
  destaqueFinal(s, 'Dá para pôr a Bia e o Davi na lateral? Quem decide?', 5.8, 0.95, 25);
  s.addNotes('Parte C, 8 min. Aqui não há versão que sirva aos dois: só uma pessoa joga na lateral, e quem decide é o técnico do time. Alguém escreveu "Bia e Davi"? "O time joga com doze?" A main fica com o Davi; a ideia do Caio continua na branch ideia-do-caio. Se faltar tempo, faça no projetor. Guia do Git, seção 45.');

  s = novo('CONTEUDO', DI);
  s.addText('E se o Git escolhesse sozinho?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.5, [['Alguém perderia', 'O trabalho estava certo', 'FaUserEdit', C.accent4], ['Sem aviso', 'O arquivo abriria normalmente', 'FaEyeSlash', C.accent2], ['Já aconteceu', 'Com quem, na Aula 17?', 'FaHistory', C.accent1]], 20);
  cartao(s, 0.6, 4.45, 12.1, 1.0, { fill: LAR, sombra: false });
  txt(s, 'O Git compara textos. Ele não sabe o que cada um queria.', { x: 0.9, y: 4.45, w: 11.5, h: 1.0, fontSize: 25, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Por isso ele para. E por isso a resposta é sua.', 5.8, 0.95, 25);
  s.addNotes('4 min. Na semana perdida, o Windows perguntou se queria substituir, e três correções sumiram sem ninguém perceber. O conflito é a mesma situação, com uma diferença: alguém é obrigado a olhar os dois lados.');

  // ===== E3 (15 a 18)
  const QF = 'Quem fica?';
  pres.addSection({ title: QF });
  s = novo('ESCURO', QF);
  secao(s, 'Quem fica?', 'As marcas você já sabe ler. Agora, o difícil: decidir.', 'FaBalanceScale', 'E3, 20 min com os slides 15 a 18: os três montes (2), AT02 (16), conversa (2).');

  aberturaAtividade(QF, { n: 2, titulo: 'Quem fica?', formato: 'AT02 · em trios, com as cartas · 16 min', icone: 'FaIdCard',
    ensinado: ['Decidir o que fazer com os dois lados', 'Escrever uma versão que serve aos dois', 'Saber quando a decisão não é sua'],
    ferramenta: ['As seis cartas', 'A Lista da Mesclagem', 'Sem computador'],
    esperado: ['Um motivo para cada monte', 'Uma linha escrita para cada carta', 'Uma pergunta para quem decide'],
    conduzir: 'Três montes, lendo o porquê de cada lado (9 min); escrever como fica (7).',
    notas: 'Montes: os dois cabem 1, 4 e 5; só um vale 3 e 6; precisa perguntar 2. A 6 se decide pela data: estamos em maio. A 4 é a mais rica: cada lado conserta metade da regra; com 25 pontos e 1 de vantagem, o set não termina. Quem propuser duas constantes na 2 teve uma ótima ideia, e ainda assim a decisão é de quem pediu. Gabarito, seção 2.' });

  s = novo('ATIVIDADE', QF);
  s.addText('Três montes', { placeholder: 'title' });
  emLinha(s, 1.55, 3.3, [['Os dois cabem', 'Dá para escrever uma versão que atende aos dois', 'FaHandshake', C.accent3], ['Só um vale', 'Um lado já resolve tudo, ou o outro ficou velho', 'FaCheckCircle', C.accent1], ['Precisa perguntar', 'Os dois fazem sentido e se contradizem', 'FaQuestion', C.accent2]], { tam: 20, tamT: 24 });
  destaqueFinal(s, 'Leia o porquê de cada lado, e não só a linha. É ele que decide.', 5.3, 1.2, 25);
  s.addNotes('Fica na tela durante a AT02. Cada pessoa pega duas cartas e lê em voz alta: como era antes, o que cada lado escreveu e por quê. Na Parte B, uma linha por carta, sem marcas. Na que precisa de pergunta, em branco. Material Teórico, seção 8.');

  s = novo('CONTEUDO', QF);
  s.addText('Qual carta vocês não puderam resolver?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.9, [['A quem perguntar?', 'Quem pediu? Quem usa?', 'FaUserTie', C.accent1], ['Perguntar o quê?', 'Uma pergunta que se responde em uma frase', 'FaComments', C.accent3], ['E enquanto isso?', 'git merge --abort, e nada se perde', 'FaUndo', C.accent2]], 19);
  destaqueFinal(s, 'E se vocês tivessem escolhido assim mesmo?', 5.0, 1.35, 28);
  s.addNotes('2 min. É a carta 2, das vidas: 5 vidas para quem está começando ou 1 vida no modo campeonato. O arquivo não diz qual vale. Escolher assim mesmo faria o jogo sair errado para metade dos jogadores. Observe a LOG-CS03: quem reconhece que a decisão não é sua.');

  // ===== E4 (19 a 25)
  const TP = 'Três pedidos';
  pres.addSection({ title: TP });
  s = novo('CONTEUDO', TP);
  s.addText('Quando o Git junta, e quando ele para', { placeholder: 'title' });
  await imagem(s, AI('quando_da_conflito.png'), 0.6, 1.35, 12.1, 4.15, 'Arquivos diferentes: o Git junta sozinho. Mesmo arquivo, em lugares distantes: junta sozinho. Mesma linha ou linha vizinha: conflito, você decide', { moldura: false });
  destaqueFinal(s, 'Mesma linha, ou linha vizinha: conflito.', 5.8, 1.0, 26);
  s.addNotes('E4, 35 min com os slides 19 a 25: os pedidos (4), AT03 (29), quem errou (2). 2 min aqui. Na Aula 18, as três melhorias eram o caso do meio. Este slide ajuda a fazer o palpite da AT03. Material Teórico, seção 3.');

  s = novo('CONTEUDO', TP);
  s.addText('Três áreas, três pedidos, o mesmo dia', { placeholder: 'title' });
  emLinha(s, 1.55, 3.7, [['A manutenção', 'Quer um aviso antes do alerta, para dar tempo de chegar: OBSERVAR', 'FaTools', C.accent1], ['A operação', 'Quer ler OK no lugar de normal, como no painel das prensas', 'FaIndustry', C.accent2], ['A supervisão', 'Quer explicar as palavras a quem chega ao turno', 'FaUserTie', C.accent3]], { tam: 19, tamT: 23, numeros: true });
  destaqueFinal(s, 'Quem está certo?', 5.6, 1.05, 29);
  s.addNotes('2 min. Os três têm razão, e a turma precisa dizer isso agora: o conflito vai aparecer entre dois pedidos certos. OBSERVAR vai de 66 até menos de 70 °C. A palavra não é ATENÇÃO, porque ATENÇÃO já tem outro limite na SA2.');

  aberturaAtividade(TP, { n: 3, titulo: 'Três pedidos, e um conflito marcado', formato: 'AT03 · em trios, cada um no seu computador · 29 min', icone: 'FaLaptopCode',
    ensinado: ['Prever onde vai dar conflito', 'O caminho da Aula 18, com menos ajuda', 'O conflito visto no site'],
    ferramenta: ['Visual Studio e Terminal', 'GitHub', 'O arquivo do seu pedido', 'Bloco de Notas, no pedido 3'],
    esperado: ['Um pull request por pessoa', 'Dois juntados e um em conflito', 'Explica por que ninguém errou'],
    conduzir: 'Ler e prever (5 min); mudar, enviar e pedir (10); revisar (6); juntar o 1 e o 3 (8).',
    notas: 'O palpite certo é 1 e 2: mexem em linhas vizinhas do método Classificar. Não confirme. A mudança precisa ser feita EXATAMENTE no lugar indicado: se o bloco do pedido 1 for colado longe do return "normal", o conflito não aparece (Guia do Docente, seção 4). É a nova oportunidade do LOG-SA4-CR01. Gabarito, seção 3.' });

  s = novo('ATIVIDADE', TP);
  s.addText('Cada um atende ao seu pedido', { placeholder: 'title' });
  passoComando(s, 1.4, 0.68, 0.78, [['Comece do mais novo', E_DEPOIS('git switch main', 'git pull')], ['Crie a branch do seu arquivo', 'git switch -c NOME-DA-BRANCH'], ['Mude exatamente no lugar indicado e confira', 'Program.cs ou README.md', 1], ['Grave com a mensagem do seu arquivo', E_DEPOIS('git add .', 'git commit -m "..."')], ['Envie', 'git push -u origin NOME-DA-BRANCH'], ['Abra o pull request, e um colega revisa', 'No GitHub', 1]], { tam: 18, tamC: 16, wT: 5.2 });
  destaqueFinal(s, 'Mostre o seu git branch antes de mudar.', 6.15, 0.7, 22);
  s.addNotes('Partes B e C, 16 min. Quase tudo é repetição da Aula 18. Pessoa 3: README no Bloco de Notas. Revisão curta: um comentário, com Vi, Por quê e Sugestão, ou o que está bom. A pergunta que importa: "o pedido tem algum erro?". Não. Guarde essa resposta para o slide 25.');

  s = novo('ATIVIDADE', TP);
  s.addText('Juntem dois. O terceiro fica', { placeholder: 'title' });
  linhas(s, 1.5, 1.05, 1.22, [['Juntem o pedido 1', 'Merge pull request, Confirm merge e Delete branch', C.accent1, 1], ['Juntem o pedido 3', 'Do mesmo jeito', C.accent3, 3], ['Olhem o pedido 2', 'Só olhem. Se a página não mudou, F5', C.accent2, 2]], { tam: 20, tamT: 22, wT: 3.9 });
  destaqueFinal(s, 'O que o site diz agora no pedido 2? Que arquivo ele mostra?', 5.5, 1.1, 24);
  s.addNotes('Parte D, 8 min, os três na mesma tela. Pode levar alguns segundos: F5. Juntaram o 2 antes do 1? O conflito passa para o pedido 1, e a AT04 funciona igual, na branch faixa-observar. Não deixe clicar em Resolve conflicts: a resolução é no computador, onde dá para executar.');

  s = novo('CONTEUDO', TP);
  s.addText('O conflito no site', { placeholder: 'title' });
  await imagem(s, GH('gh_18_conflito_no_pedido.png'), 0.6, 1.4, 12.1, 3.3, 'O pull request da cantina em conflito: o aviso This branch has conflicts that must be resolved e o botão Merge pull request desligado');
  tresAoLado(s, 4.95, 1.1, [['1. O aviso', 'Há conflitos para resolver', 'FaExclamationTriangle', C.accent4], ['2. O botão', 'Desligado: não dá para juntar', 'FaLock', C.accent5], ['Resolve conflicts', 'Hoje, não clique', 'FaHandPaper', C.accent2]], 16);
  destaqueFinal(s, 'Ele não deixa juntar enquanto ninguém decidir.', 6.25, 0.6, 20);
  s.addNotes('Mostre depois que os trios acharam o aviso. O exemplo é o da cantina do time, da Aula 18. O site tem um editor para resolver, mas ele não executa o programa (Guia do Git, seção 44).' + NOTA_TELA);

  s = novo('CONTEUDO', TP);
  s.addText('Quem errou?', { placeholder: 'title' });
  emLinha(s, 1.55, 2.95, [['Pedido 1', 'Revisado. Faz o que promete', 'FaUserCheck', C.accent1], ['Pedido 2', 'Revisado. Faz o que promete', 'FaUserCheck', C.accent2], ['O Git', 'Avisou, em vez de escolher', 'FaGitAlt', C.accent3]], { tam: 20, tamT: 24 });
  destaqueFinal(s, 'Depois do intervalo, vocês resolvem no computador. Deixem o site aberto.', 4.95, 1.15, 23);
  s.addNotes('2 min. Ninguém errou. Volte à resposta da Parte C: os dois foram lidos por um colega, e os dois estavam certos. Só chegaram no mesmo dia e no mesmo lugar. É a segunda metade do critério LOG-SA4-CR05: tratar o conflito sem atribuir culpa.');

  s = novo('ESCURO', TP);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta, você resolve o conflito do seu trio.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('Intervalo não letivo, de 15 min. Veja se há um pull request em conflito em cada repositório: os trios que não têm são a sua primeira parada na volta.');

  // ===== E5 (27 a 39)
  const RC = 'Resolver o conflito do trio';
  pres.addSection({ title: RC });
  s = novo('CONTEUDO', RC);
  s.addText('A cantina em conflito', { placeholder: 'title' });
  terminal(s, ['PS C:\\LOG\\cantina-do-time> git switch copo-com-granola', 'PS C:\\LOG\\cantina-do-time> git merge main', 'Auto-merging Cantina/Program.cs', 'CONFLICT (content): Merge conflict in Cantina/Program.cs', 'Automatic merge failed; fix conflicts and then commit the result.'], 0.6, 1.5, 12.1, 2.1, 17);
  tresAoLado(s, 3.95, 1.55, [['Primeiro, a main nova', 'git switch main e git pull', 'FaCloudDownloadAlt', C.accent1], ['Depois, a sua branch', 'É aqui que se resolve', 'FaCodeBranch', C.accent2], ['Traga a main para ela', 'git merge main', 'FaRandom', C.accent3]], 17);
  destaqueFinal(s, 'O conflito se resolve na minha branch. A main continua funcionando.', 5.8, 0.95, 24);
  s.addNotes('E5, 50 min com os slides 27 a 39: demonstração (9), AT04 (38), conversa (3). Demonstração, 2 min: mostre antes o pull request da cantina em conflito, no site. Dois pedidos do time: o tamanho do copo e a granola. Leia CONFLICT em voz alta. Guia do Git, seção 42.');

  s = novo('CONTEUDO', RC);
  s.addText('As marcas no Visual Studio', { placeholder: 'title' });
  await imagem(s, GH('vs_git_03_conflito.png'), 0.6, 1.35, 12.1, 4.35, 'Program.cs no Visual Studio, com as três marcas do conflito sublinhadas em vermelho');
  destaqueFinal(s, 'Três marcas, três erros. Com elas, o programa não compila.', 5.95, 0.9, 25);
  s.addNotes('Demonstração, 2 min. Se o Visual Studio perguntar, aceite recarregar. Para achar as marcas, Ctrl + F e <<<<. Pense em voz alta: "em cima, a granola: quem tem alergia precisa saber. Embaixo, o tamanho. As duas cabem". NÃO mostre o Editor de Mesclagem: uma ferramenta por vez (Guia do Git, seção 43).' + NOTA_TELA.replace(', num repositório privado de teste, com o nome da conta trocado', ''));

  s = novo('CONTEUDO', RC);
  s.addText('Uma linha nova, com as duas mudanças', { placeholder: 'title' });
  codigo(s, ['<<<<<<< HEAD', 'Console.WriteLine($"Copos de açaí com granola: {copos}");', '=======', 'Console.WriteLine($"Copos de açaí de 300 ml: {copos}");', '>>>>>>> main'], 0.6, 1.45, 12.1, 1.85, 17);
  s.addShape(pres.shapes.DOWN_ARROW, { x: 6.3, y: 3.42, w: 0.7, h: 0.5, fill: { color: C.accent2 }, line: { type: 'none' }, objectName: 'Seta: resolvido' });
  codigo(s, ['Console.WriteLine($"Copos de açaí de 300 ml com granola: {copos}");'], 0.6, 4.05, 12.1, 0.65, 17, 'middle');
  consoleTela(s, ['CANTINA DO TIME', 'Copos de açaí de 300 ml com granola: 3', 'Total: R$ 25,20'], 0.6, 4.95, 7.0, 1.4, 16);
  txt(s, [{ text: 'Compilou. Terminei?', options: { bold: true, color: C.text2, fontSize: 24, breakLine: true } }, { text: 'Só depois de olhar a tela: o tamanho, a granola e o mesmo total.', options: { fontSize: 18 } }], { x: 7.9, y: 4.95, w: 4.8, h: 1.4, valign: 'middle' });
  s.addNotes('Demonstração, 3 min. Apague as marcas e escreva a linha nova: ela não é nem a de cima, nem a de baixo. Execute. "Compilou. Terminei?" Não: o total precisa continuar 25,20, e as duas informações precisam aparecer. Material Teórico, seção 6.');

  s = novo('CONTEUDO', RC);
  s.addText('Gravou, enviou: o site libera', { placeholder: 'title' });
  terminal(s, ['PS C:\\LOG\\cantina-do-time> git add .', 'PS C:\\LOG\\cantina-do-time> git commit -m "Junta a main: tamanho e granola"', 'PS C:\\LOG\\cantina-do-time> git push'], 0.6, 1.45, 12.1, 1.3, 16);
  await imagem(s, GH('gh_20_conflito_resolvido.png'), 0.6, 2.95, 9.0, 2.85, 'O pull request depois do push: o commit da junção, o aviso No conflicts with base branch e o botão Merge pull request ligado', { esquerda: true, topo: true });
  tresCartoes(s, 9.85, 2.85, 2.95, 0.98, 0.86, [['1. O commit', 'Da junção', 'FaCheck', C.accent1], ['2. Sem conflito', 'O aviso mudou', 'FaCheckCircle', C.accent3], ['3. Pode juntar', 'O botão ligou', 'FaCodeBranch', C.accent2]], 14);
  destaqueFinal(s, 'É o mesmo pull request. A mensagem diz o que ficou.', 6.05, 0.8, 24);
  s.addNotes('Demonstração, 2 min. F5 se o aviso demorar. Junte o pedido da cantina. O commit de mesclagem tem dois pais: a minha branch e a main (Material Teórico, seção 7).' + NOTA_TELA);

  aberturaAtividade(RC, { n: 4, titulo: 'Desafio: resolver o conflito do trio', formato: 'AT04 · cada um resolve; depois, o trio compara · 38 min', icone: 'FaCode',
    ensinado: ['Juntar duas mudanças certas sem perder nenhuma', 'Ler erros e avisos', 'Provar com casos de teste'],
    ferramenta: ['Visual Studio e Terminal', 'GitHub', 'A Lista da Mesclagem', 'A tabela do README'],
    esperado: ['Os dois pedidos na tela', 'Nenhum erro e nenhum aviso', 'Os cinco casos iguais', 'Um commit de mesclagem seu'],
    conduzir: 'Abrir (8 min); resolver e testar (14); gravar e enviar (6); comparar e juntar (10).',
    notas: 'Desafio profissional da SA4. LOG-SA4-CR02 é registrado hoje, com a lista M1 a M5. Solução: o if do ALERTA, o if do OBSERVAR e, no fim, return "OK". Casos: 62,0 OK; 66,0 OBSERVAR; 69,5 OBSERVAR; 70,0 ALERTA; 74,5 ALERTA. As resoluções erradas e a pergunta para cada uma: Gabarito, seção 4. AT07 para quem travar; AT06 para quem terminar antes.' });

  s = novo('CONTEUDO', RC);
  s.addText('Três respostas para a mesma pergunta', { placeholder: 'title' });
  await imagem(s, AI('cada_um_resolve.png'), 0.6, 1.35, 12.1, 4.25, 'As pessoas 1 e 3 criam resolucao-1 e resolucao-3 a partir da palavra-ok. A pessoa 2 fica na palavra-ok. As três trazem a main, e só a da pessoa 2 entra na main', { moldura: false });
  destaqueFinal(s, 'Depois, vocês comparam. Só uma entra na main.', 5.85, 0.95, 25);
  s.addNotes('1 min. Por que os três resolvem? Para cada aluno praticar e ter a sua evidência. A comparação ensina mais do que ver o colega digitar.');

  s = novo('ATIVIDADE', RC);
  s.addText('Parte A: abram o conflito', { placeholder: 'title' });
  passoComando(s, 1.45, 0.82, 0.95, [['Todos: a main nova', E_DEPOIS('git switch main', 'git pull')], ['Todos: a branch do pedido 2', 'git switch palavra-ok'], ['Pessoas 1 e 3: a sua cópia', 'git switch -c resolucao-1   (ou -3)'], ['Todos: tragam a main', 'git merge main']], { tam: 19, tamC: 16, wT: 4.6 });
  cartao(s, 0.6, 5.35, 12.1, 1.3, { line: C.accent4 });
  circuloIcone(s, 'FaHandPaper', 0.9, 5.58, 0.85, C.accent4);
  txt(s, 'Ninguém digita git push até os três terem visto o CONFLICT.', { x: 2.05, y: 5.35, w: 10.4, h: 1.3, fontSize: 25, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Parte A, 8 min. Se a pessoa 2 enviar antes, as outras recebem o conflito já resolvido ("Already up to date"); a saída está no Gabarito, seção 4. Peça que os trios levantem a mão com os três prontos. Depois: de quem é o lado de cima? É o pedido 2, da operação, porque todos partiram da palavra-ok.');

  s = novo('ATIVIDADE', RC);
  s.addText('Antes de mexer: o que deve aparecer?', { placeholder: 'title' });
  tabela(s, [['Caso', 'Temperatura', 'Deve ser', 'Apareceu'], ['P-03, hora 1', '62,0 °C', '?', ''], ['P-03, hora 4', '66,0 °C', '?', ''], ['P-07, hora 2', '69,5 °C', '?', ''], ['P-09, hora 3', '70,0 °C', '?', ''], ['P-07, hora 4', '74,5 °C', '?', '']], 0.6, 1.5, 7.6, [2.2, 1.9, 1.75, 1.75], { tam: 19, rowH: 0.65, negritoCol0: true });
  tresCartoes(s, 8.45, 4.25, 1.5, 1.38, 1.2, [['A tabela do README', 'Diz o que a fábrica espera', 'FaTable', C.accent1], ['Primeiro, a previsão', 'Depois, a execução', 'FaPencilAlt', C.accent2], ['Por que 66 e 70?', 'São os limites', 'FaBullseye', C.accent3]], 17);
  destaqueFinal(s, 'Quem prevê antes percebe quando a tela está errada.', 5.8, 0.95, 24);
  s.addNotes('Parte B, passo 1. Respostas: OK, OBSERVAR, OBSERVAR, ALERTA, ALERTA. Sem a previsão, a turma olha a tela e acha que está certa. 66,0 e 70,0 são os limites das faixas (Aulas 6 e 7).');

  s = novo('ATIVIDADE', RC);
  s.addText('Parte B: resolva e prove', { placeholder: 'title' });
  linhas(s, 1.45, 0.95, 1.1, [['Escreva', 'O fim do método Classificar, com os dois pedidos e sem as marcas', C.accent1], ['Compile', 'Erro: sobrou alguma marca? Aviso: clique nele e leia', C.accent4], ['Execute', 'Os cinco casos, um por um, na coluna “Apareceu”', C.accent3], ['Confira o resto', 'O número de alertas do turno mudou?', C.accent2]], { tam: 19, tamT: 21, wT: 2.9 });
  destaqueFinal(s, 'Deu diferente? Leia o método com 69,5, linha por linha. Em que return ele sai?', 5.95, 0.85, 21);
  s.addNotes('Parte B, 14 min, individual. Aos 5 min, em quem ainda lê as marcas: "o que a manutenção pediu? E a operação?". Aos 10: "quem tem um aviso na lista de erros?". CS0219: a constante ficou sem uso, e o pedido da manutenção sumiu. CS0162, código inacessível: ficaram dois return seguidos. Deixar só o lado de baixo compila SEM aviso, e o pedido da operação some. Os alertas continuam 4.');

  s = novo('ATIVIDADE', RC);
  s.addText('Parte C: grave e envie', { placeholder: 'title' });
  passoComando(s, 1.45, 0.82, 0.95, [['Confira a Lista da Mesclagem, parte 3', 'Os cinco casos passaram?', 1], ['Avise que está resolvido e leia a resposta', E_DEPOIS('git add .', 'git status')], ['Termine a junção', 'git commit -m "Junta a main: ..."'], ['Envie a sua branch', 'git push']], { tam: 19, tamC: 16, wT: 5.4 });
  destaqueFinal(s, 'Primeiro envio da sua branch: git push -u origin resolucao-1 (ou -3).', 5.5, 1.1, 22);
  s.addNotes('Parte C, 6 min. A mensagem do caderno diz o que ficou: as duas palavras. A pessoa 2 usa só git push, porque a palavra-ok já está na nuvem. Quem quiser recomeçar: git merge --abort, ANTES do commit. O commit de mesclagem é a evidência do item M5.');

  s = novo('ATIVIDADE', RC);
  s.addText('Parte D: comparem e juntem', { placeholder: 'title' });
  emLinha(s, 1.5, 3.1, [['Lado a lado', 'As três telas, no método Classificar', 'FaDesktop', C.accent1], ['O teste decide', 'E não quem terminou primeiro', 'FaClipboardCheck', C.accent2], ['Juntem', 'No site, o pedido 2', 'FaCodeBranch', C.accent3], ['Tragam', 'git switch main, git pull, executar', 'FaCloudDownloadAlt', C.accent5]], { tam: 18, tamT: 21 });
  destaqueFinal(s, 'Diferente não quer dizer errado. As três passam nos cinco casos?', 5.0, 1.15, 24);
  s.addNotes('Parte D, 10 min. Diferenças que não são erro: else if, comentário, espaço em branco. Se só a da pessoa 2 falhar, ela corrige antes de juntar. No site, "No conflicts with base branch". Observe a LOG-CS03: como cada um defende a sua solução e como recebe que a escolhida seja a de outra pessoa.');

  s = novo('ATIVIDADE', RC);
  s.addText('Terminou antes? O conflito que o Git não vê', { placeholder: 'title' });
  tresAoLado(s, 1.55, 2.3, [['Uma mudança', 'Troca o nome de uma constante', 'FaTag', C.accent1], ['Outra mudança', 'Usa essa constante, longe dali', 'FaCalculator', C.accent2], ['O git merge', 'Junta sem reclamar', 'FaGitAlt', C.accent3]], 19);
  destaqueFinal(s, 'E o programa, funciona?', 4.2, 1.05, 28);
  txt(s, 'Atividade 6, no caderno. Nada dela vai para a nuvem: não digite git push.', { x: 0.6, y: 5.55, w: 12.1, h: 0.8, fontSize: 20, italic: true, color: C.text2, align: 'center', valign: 'middle' });
  s.addNotes('Só para quem terminou a AT04. Não compila: CS0103, o nome TemperaturaDeObservacao não existe. Nenhuma linha foi mudada pelas duas branches, e por isso o Git não avisou. Prova que compilar e executar faz parte de juntar, mesmo sem conflito. Gabarito, seção 6.');

  s = novo('CONTEUDO', RC);
  s.addText('Compilou. Está certo?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.4, [['O compilador', 'Vê erro de escrita', 'FaCogs', C.accent1], ['O aviso', 'Desconfia de algumas coisas', 'FaExclamationTriangle', 'B78900'], ['O caso de teste', 'Vê o que faltou', 'FaClipboardCheck', C.accent3]], 20);
  destaqueFinal(s, 'Alguma resolução compilou e estava errada? O que ela mostrou?', 4.4, 1.1, 24);
  txt(s, 'Juntar só termina depois de executar.', { x: 0.6, y: 5.75, w: 12.1, h: 0.75, fontSize: 25, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  s.addNotes('3 min. Se ninguém errou, conte: deixar só o lado de baixo compila sem erro e sem aviso; aparece OBSERVAR, e a operação continua lendo "normal". Só o caso de 62 °C mostra. Material Teórico, seção 9.');

  // ===== E6 (40 a 42)
  const CV = 'A conversa e a prevenção';
  pres.addSection({ title: CV });
  s = novo('CONTEUDO', CV);
  s.addText('Diga de outro jeito', { placeholder: 'title' });
  balao(s, '“Quem mexeu na minha linha?”', 0.6, 1.5, 9.6, 1.05, 'F9E1DE', 25);
  balao(s, '“Vou deixar a minha.”', 1.85, 2.8, 9.6, 1.05, 'F9E1DE', 25);
  balao(s, '“O Git quebrou o meu código.”', 3.1, 4.1, 9.6, 1.05, 'F9E1DE', 25);
  destaqueFinal(s, 'Como perguntar o que o outro queria, sem procurar culpado?', 5.6, 1.05, 24);
  s.addNotes('E6, 10 min com os slides 40 a 42. 3 min aqui: a turma reescreve as três. Exemplos: "nós dois mudamos a mesma linha; o que você queria com a sua mudança?"; "dá para ficar com as duas? Olhe como ficaria"; "o Git parou para a gente decidir". Material Teórico, seção 12.');

  s = novo('CONTEUDO', CV);
  s.addText('Menos conflitos, e menores', { placeholder: 'title' });
  emLinha(s, 1.5, 3.4, [['Comece do mais novo', 'git switch main e git pull, antes da branch', 'FaCloudDownloadAlt', C.accent1], ['Mudanças pequenas', 'Um dia encontra menos gente do que um mês', 'FaCompress', C.accent3], ['Junte logo', 'Pull request parado envelhece', 'FaClock', C.accent2], ['Combine antes', '“Hoje eu mexo no Classificar”', 'FaComments', 'B78900']], { tam: 18, tamT: 20 });
  destaqueFinal(s, 'Acabar com eles não dá: quem trabalha junto mexe nas mesmas coisas.', 5.3, 1.2, 23);
  s.addNotes('4 min. Peça as ideias ANTES de mostrar o slide: quase sempre saem as quatro. Material Teórico, seção 13. As ideias servem para a parte 3 do parecer.');

  s = novo('CONTEUDO', CV);
  s.addText('A semana perdida e o conflito de hoje', { placeholder: 'title' });
  tabela(s, [['', 'Na semana perdida', 'Hoje'], ['O que aconteceu', 'Uma cópia por cima das outras', 'Dois pedidos na mesma linha'], ['O aviso', '“Substituir o arquivo?”', 'CONFLICT'], ['Quem leu os dois lados', 'Ninguém', 'Vocês'], ['Mudanças perdidas', 'Três correções', '?']], 0.6, 1.5, 12.1, [3.6, 4.35, 4.15], { tam: 21, rowH: 0.76, negritoCol0: true });
  destaqueFinal(s, 'O que impediu que alguma se perdesse?', 5.65, 1.05, 26);
  s.addNotes('3 min. Hoje: nenhuma mudança perdida. O Git parou, e uma pessoa leu os dois lados. As duas coisas: a ferramenta avisa, e o jeito de trabalhar decide. É a conclusão que vai para o parecer.');

  // ===== E7 (43 a 46)
  const PA = 'O rascunho do parecer';
  pres.addSection({ title: PA });
  aberturaAtividade(PA, { n: 5, titulo: 'O rascunho do parecer técnico', formato: 'AT05 · individual, no repositório do trio · 32 min', icone: 'FaFileAlt',
    ensinado: ['Escrever só o que dá para provar', 'Dividir um texto em arquivos', 'Guardar texto no Git, como código'],
    ferramenta: ['Bloco de Notas e Terminal', 'O Quadro de análise, da Aula 17', 'O texto do caso', 'O modelo da sua parte'],
    esperado: ['De 6 a 10 linhas por pessoa', 'Dias, números e nomes de coisas', 'Uma branch por pessoa, na nuvem'],
    conduzir: 'Dividir (5 min); escrever em silêncio (20); gravar e enviar (7). Sem pull request hoje.',
    notas: 'E7, 35 min com os slides 43 a 46. O parecer fica pronto na Aula 20: hoje, as três partes que a turma já sabe. A comparação dos serviços, a recomendação, as fontes e o acordo são da próxima aula. O critério LOG-SA4-CR03 só é registrado lá. Exemplos de cada parte no Gabarito, seção 5; não mostre antes de a turma escrever.' });

  s = novo('ATIVIDADE', PA);
  s.addText('Quem escreve o quê', { placeholder: 'title' });
  tabela(s, [['Pessoa', 'A parte', 'De onde vêm os fatos'], ['1', 'O que aconteceu', 'Quadro de análise, partes 1 e 2'], ['2', 'O que a empresa mudou', 'Quadro, parte 3, e o caso, seções 4 e 5'], ['3', 'O que nós vivemos', 'Os pull requests do trio e o caderno']], 0.6, 1.5, 12.1, [1.5, 4.4, 6.2], { tam: 22, rowH: 0.8, negritoCol0: true });
  destaqueFinal(s, 'Três pessoas, três arquivos. Vai dar conflito na hora de juntar? Por quê?', 5.1, 1.2, 24);
  s.addNotes('Parte A, 5 min. Não vai dar conflito: cada pessoa cria um arquivo diferente. É uma das quatro maneiras de ter menos conflitos: dividir bem. Grupo de quatro: a quarta pessoa escreve 4_fontes.md, com os endereços do Quadro, parte 6.');

  s = novo('CONTEUDO', PA);
  s.addText('Um fato dá para provar', { placeholder: 'title' });
  tabela(s, [['Parecer fraco', 'Bom parecer'], ['“Deu problema no programa.”', '“Na sexta-feira, três correções sumiram do programa da linha.”'], ['“O GitHub é muito bom.”', '“Juntamos 6 pull requests e resolvemos 1 conflito.”'], ['“A culpa foi de quem copiou.”', '“Não havia um lugar único para a versão que vale.”']], 0.6, 1.5, 12.1, [4.6, 7.5], { tam: 20, rowH: 0.78 });
  tresAoLado(s, 4.85, 1.05, [['Quando?', 'O dia', 'FaCalendarCheck', C.accent1], ['Quanto?', 'O número', 'FaHashtag', C.accent3], ['Como eu sei?', 'De onde veio', 'FaSearch', C.accent2]], 16);
  destaqueFinal(s, 'Travou? Comece pelo dia: “Na segunda-feira...”', 6.1, 0.75, 21);
  s.addNotes('Fica na tela durante a Parte B, 20 min, em silêncio. Marque com um ponto de interrogação toda frase sem fato. Não corrija português agora. Perguntas: "como vocês provam esta frase?"; "isto é um fato ou uma opinião?"; "quem ler vai achar que a culpa é de alguém?". MSEP p. 116-117: estudo de caso.');

  s = novo('ATIVIDADE', PA);
  s.addText('Grave e envie a sua parte', { placeholder: 'title' });
  passoComando(s, 1.45, 0.82, 0.95, [['Antes de escrever: a branch', 'git switch -c parecer-1'], ['Só o seu arquivo, na pasta parecer', 'parecer\\1_o_que_aconteceu.md', 1], ['Grave', E_DEPOIS('git add .', 'git commit -m "..."')], ['Envie', 'git push -u origin parecer-1']], { tam: 19, tamC: 16, wT: 5.0 });
  destaqueFinal(s, 'Troque o 1 pelo seu número. Pull request, só na próxima aula.', 5.5, 1.1, 24);
  s.addNotes('Parte C, 7 min. Antes da branch: git switch main e git pull. A mensagem: Rascunho do parecer: parte 1. Quem não terminou envia o que tem: um texto pela metade também é trabalho guardado. Confira no site as três branches: parecer-1, parecer-2 e parecer-3.');

  // ===== E8 (47 a 50)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Complete com o que você viu hoje', { placeholder: 'title' });
  linhas(s, 1.55, 1.2, 1.42, [['O conflito', '“O Git parou porque...”', C.accent1], ['Antes de escrever', '“Eu leio...”', C.accent3], ['Antes de gravar', '“Eu executo e confiro...”', C.accent2]], { tam: 23, tamT: 23, wT: 3.6 });
  destaqueFinal(s, 'Conflito não é erro: é uma pergunta do Git.', 5.9, 0.95, 25);
  s.addNotes('E8, 15 min com os slides 47 a 50. 4 min aqui. Esperado: duas pessoas mudaram a mesma linha, e ele não sabe o que cada uma queria; os dois lados, e o porquê de cada um; os casos de teste, porque compilar não basta.');

  s = novo('ATIVIDADE', FE);
  s.addText('Confira a sua resolução', { placeholder: 'title' });
  ['Não tem nenhuma marca, e compila sem erros e sem avisos', 'Mostra OBSERVAR, o pedido da manutenção', 'Mostra OK, o pedido da operação', 'Passa nos cinco casos de teste', 'Está num commit de mesclagem meu, com mensagem, enviado'].forEach((t, i) => {
    const y = 1.5 + i * 0.84;
    cartao(s, 0.6, y, 12.1, 0.72);
    selo(s, i + 1, 0.78, y + 0.1, 0.52, C.accent1);
    txt(s, t, { x: 1.6, y, w: 10.8, h: 0.72, fontSize: 21, valign: 'middle' });
  });
  destaqueFinal(s, 'Faltou alguma coisa? Ainda dá: corrija, execute e grave um commit novo.', 5.85, 0.95, 21);
  s.addNotes('4 min. É a lista M1 a M5 do LOG-SA4-CR02. Cada um abre o seu commit de mesclagem e marca na última folha do caderno. A coluna do docente é preenchida depois da aula. Quem não atingir refaz na Aula 20.');

  s = novo('ATIVIDADE', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  ['Explicar por que um conflito acontece', 'Ler as três marcas e dizer de quem é cada lado', 'Resolver sem perder o trabalho de ninguém', 'Conferir com os casos de teste antes de gravar', 'Conversar sobre um conflito sem procurar culpado'].forEach((t, i) => {
    const y = 1.45 + i * 0.8;
    cartao(s, 0.6, y, 9.4, 0.68);
    selo(s, i + 1, 0.75, y + 0.09, 0.5, C.accent1);
    txt(s, t, { x: 1.5, y, w: 8.3, h: 0.68, fontSize: 19, valign: 'middle' });
  });
  [['Sei sozinho', C.accent3], ['Sei com ajuda', 'B78900'], ['Ainda não sei', C.accent4]].forEach((b, i) => {
    s.addShape(pres.shapes.OVAL, { x: 10.4, y: 1.5 + i * 1.3, w: 0.95, h: 0.95, fill: { color: b[1] }, line: { type: 'none' }, objectName: 'Luz: ' + b[0] });
    txt(s, b[0], { x: 11.5, y: 1.5 + i * 1.3, w: 1.35, h: 0.95, fontSize: 16, bold: true, valign: 'middle' });
  });
  destaqueFinal(s, 'Embaixo, escreva uma coisa que ajudou o trio a decidir.', 5.75, 0.95, 23);
  s.addNotes('4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha a folha: ela também tem a conferência da resolução.');

  s = novo('ESCURO', FE);
  s.addText('O que o trio recomenda à empresa?', { placeholder: 'title' });
  s.addText('Próxima aula, a última da unidade: o parecer pronto e a apresentação.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaClipboardCheck', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Tragam o Quadro da Aula 17. Não apaguem o repositório do trio.', { x: 0.8, y: 5.65, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('3 min. Aula 20 (plano de ensino, linha LOG-A020): parecer técnico, recuperação e fechamento da UC. Há tempo para quem ainda não atingiu o CR01 ou o CR02. Leia as três partes de cada trio antes da próxima aula e deixe uma pergunta em cada uma.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
