// Gera a apresentação da Aula 20 de LOG (LOG-A020): Aula_020/Apresentacao.pptx
// Uso: node slides_log_a020.js
// Empresa, pessoas, mensagens e dados fictícios (Metalúrgica Horizonte). Respostas do Git copiadas das execuções reais (codigo_a020.py, 24/12/2026);
// as telas do site e do Visual Studio são capturas reais de 24/12/2026 (telas_a018.py e capturar_processo.ps1).
// Os dois problemas do exemplo, um parecer pronto e as fases do campeonato resolvidas ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_020');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a020_slides');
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
pres.title = 'LOG — Aula 20: parecer técnico e fechamento da UC';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A020';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 20 — Parecer técnico, recuperação e fechamento da UC · Empresa, times, pessoas e dados são fictícios';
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

// ---------- Aula 20: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a020', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a020_telas', n);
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


// Três palavras na tela do programa, cada uma com a faixa que ela representa.
function tresAoLadoTelas(s, x, y, w, h, itens) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: '0C0C0C' }, line: { color: '5B6B7F', width: 1 }, objectName: 'Console' });
  itens.forEach((b, i) => {
    const yy = y + 0.2 + i * ((h - 0.4) / 3), a = (h - 0.4) / 3;
    chip(s, b[0], x + 0.3, yy + (a - 0.42) / 2, 1.9, b[1]);
    txt(s, b[2], { x: x + 2.5, y: yy, w: w - 2.8, h: a, fontFace: 'Courier New', fontSize: 17, color: 'E6EDF3', valign: 'middle' });
  });
}
const GH = (n) => path.join(AULA, '..', 'Ferramentas', 'img', n);
const FOLHA = (n) => path.join(AULA, 'Atividades', 'img', n);
const PS1 = (c, d = '') => `PS C:\\LOG\\Aula18\\monitor-do-trio${d}> ${c}`;
const NOTA_TELA = ' Tela real de 24/12/2026, da Aula 18, num repositório privado de teste, com o nome da conta trocado.';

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
  const AB = 'O último dia';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 20', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O parecer e o fechamento', { placeholder: 'title' });
  s.addText('A direção perguntou: que serviço usar, e por quê? Hoje a resposta fica pronta.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA4 — A semana perdida da equipe de manutenção', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Recomendar', 'Combinar', 'Recuperar'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.0, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.15, y, w: 2.1, h: 1.0, fontSize: 21, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, 15 min com os slides 1 a 5. Última aula da SA4 e da unidade. A frase do dia: "mostre onde está escrito". As respostas (os dois problemas do exemplo, um parecer pronto e as fases do campeonato) ficam só nas anotações e no gabarito: o PDF vai para os alunos, depois da aula.');

  s = novo('CONTEUDO', AB);
  s.addText('A SA4 em quatro passos', { placeholder: 'title' });
  emLinha(s, 1.55, 3.5, [['Aula 17', 'O caso: três correções somem, e a pesquisa dos três serviços', 'FaSearch', C.accent5], ['Aula 18', 'Branch, pull request e revisão, no repositório do trio', 'FaCodeBranch', C.accent1], ['Aula 19', 'O conflito, resolvido sem perder nada', 'FaPuzzlePiece', C.accent3], ['Hoje', 'O parecer, o acordo e o que ainda falta', 'FaFlagCheckered', C.accent2]], { tam: 18, tamT: 23 });
  destaqueFinal(s, 'O que a direção ainda não recebeu?', 5.45, 1.15, 28);
  s.addNotes('1 min. A resposta: a recomendação. A direção sabe o que aconteceu e o que mudou. Falta saber que serviço usar, e por quê.');

  s = novo('CONTEUDO', AB);
  s.addText('O que ficou vermelho na última aula', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.55, 1.3, 1.12, [['Em cima, a branch em que estou. Embaixo, o que está chegando', 'As marcas do conflito', 'FaCompress', C.accent1], ['Ler, escrever, executar, gravar', 'Compilar não prova que está certo', 'FaCheckDouble', C.accent3], ['Falar do trabalho, e não da pessoa', 'Ninguém errou: os dois pedidos estavam certos', 'FaComments', C.accent2]], 20);
  destaqueFinal(s, 'Que frase do semáforo teve mais vermelhos? Começamos por ela.', 5.65, 1.05, 23);
  s.addNotes('3 min com a capa e a linha da SA4. Diga a frase com mais vermelhos da Aula 19 e responda com um exemplo só. Se foi a das marcas, escreva um conflito de três linhas no quadro e pergunte: "qual é o meu lado?".');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Onde o time treina?', 'Trio, no papel', '14 min', 'FaVolleyballBall', C.accent3],
    ['A minha segunda parte', 'Individual, no trio', '34 min', 'FaPencilAlt', C.accent1],
    ['Revisar e juntar o parecer', 'Trio, no GitHub', '30 min', 'FaCodeBranch', C.accent2],
    ['O painel', 'A turma toda', '30 min', 'FaMicrophone', C.accent3],
    ['O acordo de trabalho', 'Trio, no GitHub', '16 min', 'FaHandshake', C.accent1],
    ['O Campeonato da escola', 'Junto com o plantão', '40 min', 'FaTrophy', C.accent3]].forEach((a, i) => {
    const x = 0.6 + i * 2.04;
    cartao(s, x, 1.6, 1.9, 3.6, { line: i === 2 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.18, 1.8, 0.7, i === 2 ? C.accent2 : C.accent1);
    circuloIcone(s, a[3], x + 1.1, 1.85, 0.6, a[4]);
    txt(s, a[0], { x: x + 0.18, y: 2.7, w: 1.62, h: 1.15, fontSize: 17, bold: true, color: C.text2 });
    txt(s, a[1], { x: x + 0.18, y: 3.9, w: 1.62, h: 0.6, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.18, y: 4.6, w: 1.6, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'Na segunda metade, a turma se divide: plantão ou campeonato. A sua folha diz o seu caminho.', 5.5, 0.95, 20);
  s.addNotes('4 min. E1 15 + E2 20 + E3 40 + E4 35 + E5 30 + E6 20 + E7 45 + E8 20 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5. Fale do plantão AGORA, em tom de rotina. Depois, entregue a Folha do Aluno virada, na mão de cada um (3 min). Não leia nada em voz alta e não discuta resultado diante da turma.');

  s = novo('ATIVIDADE', AB);
  s.addText('Os três computadores iguais', { placeholder: 'title' });
  terminal(s, [PS1('git switch main'), PS1('git pull')], 0.6, 1.5, 7.3, 1.2, 15);
  tresAoLadoTelas(s, 0.6, 2.95, 7.3, 2.75, [['OK', C.accent3, 'abaixo de 66 °C'], ['OBSERVAR', C.accent2, 'de 66 a menos de 70 °C'], ['ALERTA', C.accent4, 'a partir de 70 °C']]);
  tresCartoes(s, 8.15, 4.55, 1.5, 1.45, 1.28, [['A pasta é a da Aula 18', 'Não copie para outro lugar', 'FaFolder', C.accent2], ['As três palavras na tela', 'Nos três computadores', 'FaTv', C.accent1], ['Os arquivos de hoje', 'Em LOG\\Aula20', 'FaCopy', C.accent3]], 17);
  destaqueFinal(s, 'Falta alguma palavra? Levante a mão agora.', 5.95, 0.85, 23);
  s.addNotes('5 min. git switch main, git pull, executar o MonitorDoTrio. O programa não muda hoje: é só para saber que os três partem do mesmo lugar. Trio com o conflito da Aula 19 aberto: resolva com ele no plantão; o parecer não depende disso.');

  // ===== E2 (6 a 11)
  const OT = 'Onde o time treina?';
  pres.addSection({ title: OT });
  s = novo('CONTEUDO', OT);
  s.addText('Em qual você confia?', { placeholder: 'title' });
  balao(s, '“O ginásio é melhor. Todo mundo sabe.”', 0.6, 1.6, 8.4, 1.35, 'EEF3F9', 26);
  balao(s, '“Em abril, a chuva cancelou 3 dos 8 treinos. O ginásio é coberto e custa R$ 120. O time tem R$ 150.”', 4.3, 3.2, 8.4, 1.7, 'E6F4EA', 24);
  destaqueFinal(s, 'Uma pede que você acredite. A outra deixa você conferir.', 5.45, 1.15, 26);
  s.addNotes('E2, 20 min com os slides 6 a 11: abertura (3), AT01 (14), conversa (3). Pergunte: "qual das duas eu consigo conferir? Onde?". A segunda é um parecer em três frases. Quem escreve recomenda; quem recebe decide. Material Teórico, seção 2.');

  s = novo('CONTEUDO', OT);
  s.addText('As cinco peças de um parecer', { placeholder: 'title' });
  await imagem(s, AI('cinco_pecas.png'), 0.6, 1.5, 12.1, 3.0, '1, fatos. 2, comparação: as mesmas perguntas para todas as opções. 3, recomendação, com o porquê. 4, o que se perde. 5, fontes', { moldura: false });
  destaqueFinal(s, 'Tire uma, e o texto fica fraco. Qual delas vocês mais esquecem?', 5.1, 1.2, 25);
  s.addNotes('Conte as cinco nos dedos. Quase sempre a turma esquece a 4: o que se perde. Contar o que se perde não enfraquece: mostra que as outras opções foram pensadas. Material Teórico, seção 3.');

  aberturaAtividade(OT, { n: 1, titulo: 'Onde o time treina?', formato: 'AT01 · em trios, no papel · 14 min', icone: 'FaFileAlt',
    ensinado: ['Reconhecer as cinco peças', 'Ligar o dado à recomendação', 'Conferir antes de confiar'],
    ferramenta: ['O Exemplo de Parecer, de uma página', 'A Lista do Parecer', 'Sem computador'],
    esperado: ['Diz o que falta no texto feito com pressa', 'Acha os dois problemas do exemplo', 'Explica por que corrigir'],
    conduzir: 'O texto feito com pressa (4 min); o parecer de uma página (7); a ponte para a empresa (3).',
    notas: 'Os dois problemas são de propósito. (1) A recomendação diz R$ 100, e a tabela diz R$ 120. (2) O horário da quadra da escola, terça e quinta às 18h, está sem o número da fonte. Pista aos 4 minutos: "compare os números do texto com os da tabela". Ordem das peças nos títulos: 1, 2, 3, 4, 5. Gabarito, seção 1.' });

  s = novo('ATIVIDADE', OT);
  s.addText('Leiam como quem vai decidir', { placeholder: 'title' });
  const EXP = path.join(BUILD, 'exemplo.png');
  await sharp(FOLHA('exemplo_de_parecer.png')).extract({ left: 25, top: 25, width: 744, height: 800 }).toFile(EXP);
  await imagem(s, EXP, 0.6, 1.4, 5.0, 5.35, 'O Exemplo de Parecer: uma página sobre onde o time treina, com um quadradinho ao lado de cada título');
  tresCartoes(s, 5.9, 6.8, 1.4, 1.42, 1.25, [['Ponha o número da peça em cada título', 'De 1 a 5, no quadradinho', 'FaListOl', C.accent1], ['Ache o que o time precisa', 'E o dado da tabela que responde a isso', 'FaBullseye', C.accent3], ['Há dois problemas aqui', 'Um número não bate. Um dado está sem fonte', 'FaSearch', C.accent2]], 19);
  cartao(s, 5.9, 5.75, 6.8, 1.0);
  txt(s, 'Mostre onde está escrito.', { x: 6.2, y: 5.75, w: 6.2, h: 1.0, fontSize: 25, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Fica na tela durante a AT01. A Parte A vem antes, no caderno: o texto feito com pressa. A frase sobre o Davi procura um culpado; peça que virem um fato. Não diga onde estão os dois problemas: o caderno já avisa que existem.');

  s = novo('CONTEUDO', OT);
  s.addText('Do dado para a recomendação', { placeholder: 'title' });
  await imagem(s, AI('do_dado_a_recomendacao.png'), 0.6, 1.45, 12.1, 2.7, 'O que o time precisa, mais o dado com a fonte, leva à recomendação', { moldura: false });
  cartao(s, 0.6, 4.45, 12.1, 1.15, { fill: LAR, sombra: false });
  txt(s, 'Recomendamos ___, porque precisamos de ___ e, segundo a fonte [ ], ___.', { x: 0.9, y: 4.45, w: 11.5, h: 1.15, fontSize: 24, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'No time, três quadras. Na empresa, três o quê?', 5.85, 0.95, 25);
  s.addNotes('Parte C da AT01. A frase com lacunas serve para o parecer da empresa. No time: três quadras; na empresa: GitHub, Bitbucket e Azure Repos. "A chuva cancelou 3 dos 8": as três correções que sumiram. R$ 150: a exigência da carta do cenário. Material Teórico, seção 5.');

  s = novo('CONTEUDO', OT);
  s.addText('Por que corrigir?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.6, [['A escolha não muda', 'Com ou sem o erro, a quadra é a mesma', 'FaBalanceScale', C.accent1], ['A confiança muda', 'E os outros números, estão certos?', 'FaQuestion', C.accent4], ['Quem lê confere', 'Principalmente quem vai pagar', 'FaUserTie', C.accent3]], 20);
  destaqueFinal(s, 'Quem acha um número errado deixa de confiar nos outros.', 4.9, 1.35, 27);
  s.addNotes('3 min. Pergunte antes de mostrar a frase de baixo. É o que justifica a Lista do Parecer: primeiro confere quem escreveu; depois, quem revisa.');

  // ===== E3 (12 a 17)
  const SP = 'A minha segunda parte';
  pres.addSection({ title: SP });
  s = novo('CONTEUDO', SP);
  s.addText('Metade já está pronta', { placeholder: 'title' });
  await imagem(s, AI('pasta_do_parecer.png'), 0.6, 1.35, 12.1, 4.2, 'A pasta parecer: as partes 1, 2 e 3 são da Aula 19. As partes 4, 5, 6 e o README, que é a capa, são de hoje. Um arquivo por pessoa', { moldura: false });
  destaqueFinal(s, 'Três pessoas na mesma pasta. Por que não vai dar conflito?', 5.85, 0.95, 26);
  s.addNotes('E3, 40 min com os slides 12 a 17: abertura (3), AT02 (34), conferência (3). Não vai dar conflito: ninguém mexe na linha de ninguém. O README.md dentro da pasta aparece no site embaixo da lista de arquivos: é a capa. Grupo de quatro: a quarta pessoa cuida das fontes (Guia do Docente, seção 4). Material Teórico, seção 7.');

  aberturaAtividade(SP, { n: 2, titulo: 'A minha segunda parte do parecer', formato: 'AT02 · individual, no repositório do trio · 34 min', icone: 'FaPencilAlt',
    ensinado: ['Comparar com as mesmas perguntas', 'Recomendar com um porquê', 'Dizer de onde veio cada dado'],
    ferramenta: ['Bloco de Notas e Terminal', 'O navegador, nas páginas dos serviços', 'O Quadro de análise da Aula 17', 'A Lista do Parecer'],
    esperado: ['A parte sem reticências e sem casa vazia', 'Um número de fonte em cada dado', 'O arquivo na nuvem, na sua branch'],
    conduzir: 'Combinar o serviço e as fontes (6 min); escrever (22); conferir, gravar e enviar (6).',
    notas: 'LOG-SA4-CR03, registrado hoje: lista D1 a D5. O que os dados favorecem, em 24/12/2026: carta 1, GitHub (sem limite de colaboradores); carta 2, Bitbucket (mesma empresa do Jira); carta 3, Azure Repos (política de revisores). Reabra as páginas na véspera. Outra escolha pode estar certa, com argumento e fonte. AT07 para quem trava na primeira frase. Gabarito, seção 2.' });

  s = novo('ATIVIDADE', SP);
  s.addText('Parte A: combinem antes de escrever', { placeholder: 'title' });
  linhas(s, 1.5, 1.05, 1.22, [['A carta do cenário', 'O que ela EXIGE? Sublinhem a frase', C.accent1], ['A recomendação', 'Que serviço, e que dado decide?', C.accent2], ['As fontes', 'Fonte 1, 2 e 3: os mesmos números para os três', C.accent3]], { tam: 21, tamT: 22, wT: 3.9 });
  destaqueFinal(s, 'Se a recomendação não responde à exigência da carta, voltem uma casa.', 5.5, 1.1, 23);
  s.addNotes('6 min, sem digitar. Passe em cada mesa: "que serviço, e qual dado decide?". Trio dividido: cada um está olhando um critério diferente. Volte à exigência da carta.');

  s = novo('ATIVIDADE', SP);
  s.addText('Parte B: cada pessoa, os seus arquivos', { placeholder: 'title' });
  emLinha(s, 1.5, 3.95, [['4_comparacao.md', 'A tabela dos três serviços. Nenhuma casa vazia, e um número de fonte em cada dado', 'FaTable', C.accent1], ['5_recomendacao.md', 'A escolha, com dois argumentos. O que se perde. O que faria mudar de ideia', 'FaBullseye', C.accent2], ['6_fontes.md e README.md', 'A lista das páginas, abertas DE NOVO hoje. E a capa', 'FaBook', C.accent3]], { tam: 19, tamT: 21, numeros: true });
  destaqueFinal(s, 'Não achou? Escreva “não encontrado na página” e a data. Não invente.', 5.75, 1.0, 23);
  s.addNotes('22 min, em silêncio. Primeiro a pergunta que você deixou na parte da Aula 19; depois, a parte nova. Circule: 5 a 10 min com a pessoa 3 ("o dado mudou?"), 10 a 16 com a 1 ("esta casa está vazia por quê?"), 16 a 22 com a 2 ("que linha da tabela prova isto?"). Copiar parágrafo do site não vale: uma frase com as próprias palavras, e a fonte ao lado.');

  s = novo('ATIVIDADE', SP);
  s.addText('Volte para a sua branch, grave e envie', { placeholder: 'title' });
  passoComando(s, 1.4, 0.78, 0.9, [['Antes de escrever: a sua branch', 'git switch parecer-1'], ['Confira com a Lista do Parecer', 'Coluna Autor, seis itens', 1], ['Veja o que vai entrar', E_DEPOIS('git add .', 'git status')], ['Grave com a mensagem da sua linha', 'git commit -m "..."'], ['Envie', 'git push']], { tam: 19, tamC: 17, wT: 5.0 });
  destaqueFinal(s, 'Desta vez, o git push vai sem -u origin. Por que funciona?', 6.0, 0.8, 23);
  s.addNotes('Pessoa 1 usa parecer-1; a 2, parecer-2; a 3, parecer-3. "invalid reference": git switch main, git pull e tente de novo; o Git traz a branch da nuvem. Se ela não existe no site, git switch -c. "nothing to commit": editou a cópia de LOG\\Aula20, e não a do repositório. O push sem -u funciona porque a branch já está ligada à da nuvem desde a Aula 19. Gabarito, seção 2, Parte C.');

  s = novo('CONTEUDO', SP);
  s.addText('Confiram no site', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.7, [['parecer-1', 'As partes 1 e 4', 'FaCodeBranch', C.accent1], ['parecer-2', 'As partes 2 e 5', 'FaCodeBranch', C.accent2], ['parecer-3', 'As partes 3 e 6, e a capa', 'FaCodeBranch', C.accent3]], 21);
  destaqueFinal(s, 'As três têm a hora de hoje? O parecer está completo, mas separado.', 5.0, 1.3, 24);
  s.addNotes('3 min. No projetor, abra a lista de branches de um trio. Quem não enviou envia agora: um texto pela metade também é trabalho guardado.');

  // ===== E4 (18 a 24)
  const RJ = 'Revisar e juntar';
  pres.addSection({ title: RJ });
  s = novo('CONTEUDO', RJ);
  s.addText('Texto se revisa como código', { placeholder: 'title' });
  tabela(s, [['Vi', 'Por quê', 'Sugestão'], ['A tabela diz “até 5”. A recomendação diz “até 6”.', 'Quem lê não sabe em qual número confiar.', 'Conferir na fonte 2 e deixar o mesmo número nos dois lugares.']], 0.6, 1.5, 12.1, [4.0, 3.9, 4.2], { tam: 20, rowH: 0.75 });
  balao(s, '“Eu escreveria de outro jeito.”', 0.6, 3.75, 5.9, 1.2, 'FBE9E7', 23);
  balao(s, '“Este dado não tem fonte.”', 6.8, 3.75, 5.9, 1.2, 'E6F4EA', 23);
  destaqueFinal(s, 'Qual dos dois comentários o colega consegue atender?', 5.45, 1.15, 26);
  s.addNotes('E4, 35 min com os slides 18 a 24: abertura (2), AT03 (30), conversa (3). Gosto não é problema do texto; dado sem fonte é. Esta revisão conta para o CR05 (respeito e conflito), e não para o CR04, que é de código limpo. Material Teórico, seção 8.');

  aberturaAtividade(RJ, { n: 3, titulo: 'Desafio: revisar e juntar o parecer', formato: 'AT03 · em trios, cada um no seu computador · 30 min', icone: 'FaGithub',
    ensinado: ['Pedir revisão de um texto', 'Comentar com motivo e sugestão', 'Juntar o trabalho de três pessoas'],
    ferramenta: ['GitHub, no navegador', 'Terminal e Bloco de Notas', 'A Lista do Parecer, coluna Revisor'],
    esperado: ['Um elogio com motivo e um comentário completo', 'Resposta para cada comentário', 'A pasta parecer inteira na main'],
    conduzir: 'Abrir o pedido (5 min); revisar em roda (9); responder e corrigir (7); juntar e conferir (9).',
    notas: 'Desafio profissional da SA4. Nova oportunidade do LOG-SA4-CR01, com a lista P1 a P5: "como testei" vira "como conferi". Durante a Parte D, faça a pergunta individual do CR03 (item D5): "mostre a fonte deste número". Uma por aluno. Gabarito, seção 3.' });

  s = novo('ATIVIDADE', RJ);
  s.addText('Parte A: abra o pull request', { placeholder: 'title' });
  await imagem(s, GH('gh_09_abrir_pull_request.png'), 0.6, 1.4, 6.0, 5.4, 'O formulário do pull request, com as branches, o título, a descrição e o botão Create pull request', { esquerda: true });
  tresCartoes(s, 7.0, 5.7, 1.4, 1.42, 1.25, [['O título', 'O que o parecer ganhou', 'FaTag', C.accent1], ['A descrição', 'O que escrevi e por quê', 'FaFileAlt', C.accent3], ['Como conferi', 'Que páginas abri, e quando', 'FaCheckDouble', C.accent2]], 19);
  cartao(s, 7.0, 5.75, 5.7, 1.0);
  txt(s, 'Texto não se testa. Texto se confere.', { x: 7.25, y: 5.75, w: 5.3, h: 1.0, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('5 min. É o mesmo caminho das Aulas 18 e 19. O exemplo da tela é o da cantina do time. No parecer, a terceira parte da descrição é "como conferi". Guia do Git, seção 33.' + NOTA_TELA);

  s = novo('ATIVIDADE', RJ);
  s.addText('Parte B: revise', { placeholder: 'title' });
  [['1', '2', C.accent1], ['2', '3', C.accent2], ['3', '1', C.accent3]].forEach((r, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.45, 3.85, 1.2, { line: r[2] });
    txt(s, `A pessoa ${r[0]} revisa a ${r[1]}`, { x: x + 0.2, y: 1.45, w: 3.45, h: 1.2, fontSize: 22, bold: true, color: r[2], align: 'center', valign: 'middle' });
  });
  linhas(s, 2.95, 0.85, 1.0, [['Leia as duas partes', 'Aba Files changed, com a Lista do Parecer na mão', C.accent1], ['Diga o que está bom', 'Com o motivo: o que ajudou você a entender?', C.accent3], ['Vi, Por quê, Sugestão', 'Escreva no caderno antes de ir para o site', C.accent2]], { tam: 20, tamT: 21, wT: 3.9 });
  destaqueFinal(s, 'Terminou em três minutos? Então releia o item 6 da lista.', 6.05, 0.75, 22);
  s.addNotes('9 min. O item 6 da lista é "não se contradiz": é o que mais escapa. Grupo de quatro: 1, 2, 3, 4 e volta. "Eu escreveria de outro jeito" não entra. Guia do Git, seção 34. Observe a LOG-CS03.');

  s = novo('ATIVIDADE', RJ);
  s.addText('Parte C: responda e corrija', { placeholder: 'title' });
  await imagem(s, GH('gh_14_resposta_e_correcao.png'), 7.1, 1.4, 5.6, 5.35, 'Uma conversa no pull request: o comentário, a resposta de quem escreveu e o commit com a correção');
  tresCartoes(s, 0.6, 6.2, 1.4, 1.42, 1.25, [['Leia tudo antes de responder', 'Respire. É sobre o texto', 'FaEye', C.accent1], ['Corrija na sua branch', 'Grave “Revisão: o que corrigi” e envie', 'FaPen', C.accent3], ['Responda a cada um', 'O que fiz, ou por que não fiz', 'FaReply', C.accent2]], 19);
  cartao(s, 0.6, 5.75, 6.2, 1.0);
  txt(s, 'Discordar pode. Com motivo.', { x: 0.9, y: 5.75, w: 5.7, h: 1.0, fontSize: 24, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('7 min. A correção vai na MESMA branch: o pull request se atualiza sozinho. Quem não mudou o texto explica por quê, e isso também atende ao critério. Anote a LOG-CS03: quem muda, quem explica, quem se irrita. Guia do Git, seção 35.' + NOTA_TELA);

  s = novo('ATIVIDADE', RJ);
  s.addText('Parte D: juntem e confiram', { placeholder: 'title' });
  passoComando(s, 1.4, 0.78, 0.9, [['Juntem os três pedidos, um de cada vez', 'No site: Merge, Confirm e Delete branch', 1], ['Todos tragam a main nova', E_DEPOIS('git switch main', 'git pull')], ['Contem os arquivos da pasta parecer', 'dir parecer'], ['Abram a pasta no site e cliquem em cada parte', 'A capa aparece embaixo da lista', 1], ['Apague a sua branch, que já foi juntada', 'git branch -d parecer-1']], { tam: 18, tamC: 16, wT: 5.6 });
  destaqueFinal(s, 'Leiam em voz alta a frase da capa e a recomendação.', 6.0, 0.8, 23);
  s.addNotes('9 min. Sem conflito: cada um mexeu nos seus arquivos. São sete arquivos: as seis partes e o README. Um link não abre: o nome do arquivo está diferente. Deu conflito no README? Duas pessoas criaram a capa: resolvam com os quatro passos da Aula 19. Enquanto juntam, faça a pergunta individual do CR03.');

  s = novo('CONTEUDO', RJ);
  s.addText('As duas dizem a mesma coisa?', { placeholder: 'title' });
  cartao(s, 0.6, 1.6, 5.9, 2.6, { line: C.accent3 });
  txt(s, [{ text: 'A capa', options: { bold: true, color: C.accent3, fontSize: 24, breakLine: true } }, { text: 'Uma frase. É a única que a direção lê com pressa.' }], { x: 0.9, y: 1.6, w: 5.3, h: 2.6, fontSize: 21, valign: 'middle', paraSpaceAfter: 8 });
  cartao(s, 6.8, 1.6, 5.9, 2.6, { line: C.accent2 });
  txt(s, [{ text: 'A recomendação', options: { bold: true, color: C.accent2, fontSize: 24, breakLine: true } }, { text: 'O texto inteiro, com os argumentos e as fontes.' }], { x: 7.1, y: 1.6, w: 5.3, h: 2.6, fontSize: 21, valign: 'middle', paraSpaceAfter: 8 });
  destaqueFinal(s, 'A capa foi escrita antes ou depois de o trio decidir?', 4.7, 1.3, 27);
  s.addNotes('3 min. Abra a pasta parecer de um trio no projetor. Quase sempre a capa foi escrita antes, e diz outra coisa. Quem precisar corrigir usa uma branch nova, ajusta-capa. Avise: depois do intervalo, uma pessoa de cada trio vai à mesa do painel.');

  s = novo('ESCURO', RJ);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta, a direção está na sala.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('Intervalo não letivo, de 15 min. Veja no site quais trios têm a pasta parecer na main. Escolha a ordem do painel, intercalando as cartas. Arrume a mesa e o relógio.');

  // ===== E5 (26 a 29)
  const PN = 'O painel';
  pres.addSection({ title: PN });
  aberturaAtividade(PN, { n: 4, titulo: 'O painel: três serviços, um cenário por trio', formato: 'AT04 · a turma toda · 30 min', icone: 'FaMicrophone',
    ensinado: ['Defender uma escolha com dado e fonte', 'Ouvir até o fim', 'Perguntar a partir do que foi dito'],
    ferramenta: ['O parecer do trio, no projetor', 'Um cartão por pessoa', 'O roteiro de quatro frases'],
    esperado: ['Quatro frases por trio', 'Um cartão com uma pergunta', 'Aceita que outro cenário peça outra resposta'],
    conduzir: 'Regras (2 min); preparo (5); exposições (12); debate com os cartões (8); resumo (3).',
    notas: 'Painel temático, MSEP p. 123. O seu papel é a mediação: regras, tempo, palavra e resumo. Não corrija no meio. Não há critério de oratória: ler é permitido. Mais de oito trios: metade expõe, e a outra metade entrega o roteiro.' });

  s = novo('CONTEUDO', PN);
  s.addText('Que serviço usar, e por quê?', { placeholder: 'title' });
  await imagem(s, AI('painel.png'), 0.6, 1.35, 7.6, 4.3, 'A mediação é do docente. Os painelistas são uma pessoa de cada trio. A plateia escreve uma pergunta no cartão enquanto ouve', { moldura: false });
  tresCartoes(s, 8.4, 4.3, 1.45, 1.42, 1.25, [['1 min 30', 'Para cada trio', 'FaStopwatch', C.accent2], ['A plateia escreve', 'Fala só no debate', 'FaPen', C.accent1], ['Por escrito', 'A pergunta vai no cartão', 'FaIdCard', C.accent3]], 17);
  destaqueFinal(s, 'Ninguém está aqui para ganhar. Cada trio tem um cenário.', 5.95, 0.85, 24);
  s.addNotes('2 min. A pergunta do painel é o título. Mostre a mão aberta quando faltarem 15 segundos. Com menos de oito trios, até 2 minutos cada um.');

  s = novo('ATIVIDADE', PN);
  s.addText('Quatro frases para um minuto e meio', { placeholder: 'title' });
  linhas(s, 1.4, 0.92, 1.05, [['O nosso cenário é...', 'Quantas pessoas? O que a carta exige?', C.accent1], ['Comparamos os três por...', 'Só os critérios, sem ler a tabela', C.accent3], ['Recomendamos..., porque...', 'O dado que decide, com a fonte', C.accent2], ['Com isso, a empresa perde...', 'Diga antes que alguém pergunte', C.accent4]], { tam: 20, tamT: 21, wT: 4.6 });
  cartao(s, 0.6, 5.7, 12.1, 1.05, { fill: C.background1 });
  txt(s, [{ text: 'Quem ouve escreve: ', options: { bold: true, color: C.text2 } }, { text: '“Vocês disseram que ______. E se ______?”' }], { x: 0.9, y: 5.7, w: 11.5, h: 1.05, fontSize: 23, valign: 'middle' });
  s.addNotes('Fica na tela durante o preparo (5 min), as exposições (12) e o debate (8). Entregue os cartões agora. No debate, escolha três ou quatro cartões, de preferência entre trios de cartas diferentes. Reserva: "O trio da carta 1 disse que a revisão depende do acordo. O trio da carta 3 aceitaria isso?".');

  s = novo('CONTEUDO', PN);
  s.addText('Dois trios, duas respostas. Quem errou?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.7, [['O que é igual', 'O que os três serviços fazem?', 'FaCheckDouble', C.accent3], ['O que muda', 'O que decidiu em cada cenário?', 'FaRandom', C.accent2], ['O que nenhum faz', 'O que continua com a equipe?', 'FaUsers', C.accent1]], 20);
  destaqueFinal(s, 'O que a ferramenta não resolve, a equipe combina.', 5.0, 1.3, 28);
  s.addNotes('3 min de resumo, em três frases suas: os três guardam repositórios Git e trabalham com pull request; o que muda é o limite de pessoas, o que o site obriga e com quem combina; a ferramenta não substitui o acordo. Os dois trios podem estar certos: o cenário não era o mesmo. É a ponte para a AT05.');

  // ===== E6 (30 a 34)
  const AC = 'O acordo de trabalho';
  pres.addSection({ title: AC });
  s = novo('CONTEUDO', AC);
  s.addText('Quem chegou às 18h55 cumpriu?', { placeholder: 'title' });
  balao(s, '“Chegar cedo ao treino.”', 0.6, 1.6, 7.0, 1.2, 'FBE9E7', 25);
  balao(s, '“Todo mundo na quadra às 18h50. Quem vai atrasar avisa no grupo até as 18h.”', 3.7, 3.05, 9.0, 1.5, 'E6F4EA', 24);
  tresAoLado(s, 4.85, 0.95, [['Quem', 'faz', 'FaUser', C.accent1], ['O quê', 'exatamente', 'FaTasks', C.accent3], ['Até quando', 'hora ou dia', 'FaClock', C.accent2]], 15);
  destaqueFinal(s, 'Num bom combinado, dá para saber se foi cumprido.', 6.05, 0.75, 23);
  s.addNotes('E6, 20 min com os slides 30 a 34: abertura (2), AT05 (16), conversa (2). Com o primeiro, ninguém sabe se 18h55 é cedo. Com o segundo, não há discussão. Material Teórico, seção 10.');

  aberturaAtividade(AC, { n: 5, titulo: 'O acordo de trabalho da equipe', formato: 'AT05 · em trios · 16 min', icone: 'FaHandshake',
    ensinado: ['Escrever combinados que dá para conferir', 'Decidir em equipe antes do problema', 'Assinar num pull request'],
    ferramenta: ['Bloco de Notas e Terminal, um que digita', 'GitHub, para ler e assinar', 'O arquivo acordo_de_trabalho.md'],
    esperado: ['Cinco combinados com quem, o quê e até quando', '“Li e concordo” de cada pessoa', 'O acordo na main'],
    conduzir: 'Vago ou dá para conferir (4 min); os cinco combinados (7); assinar e juntar (5).',
    notas: 'Parte A: C, V, V, C, V. Um acordo copiado do exemplo não serve: pergunte "isto aconteceu com vocês na Aula 18 ou 19?". O combinado 4, do conflito, é o mais importante: as duas pessoas que mudaram a linha resolvem juntas, no mesmo dia, e executam os casos de teste. Última observação do LOG-SA4-CR05: alguém aceitou um combinado que não era o seu? Gabarito, seção 5.' });

  s = novo('ATIVIDADE', AC);
  s.addText('Cinco combinados', { placeholder: 'title' });
  linhas(s, 1.35, 0.72, 0.84, [['Antes de mudar o programa', 'O que se faz primeiro? Quem avisa quem?', C.accent1], ['Quando alguém pede revisão', 'Quem responde, e até quando?', C.accent1], ['No comentário da revisão', 'O que entra, e o que não entra?', C.accent1], ['Quando der conflito', 'Quem resolve? Quando? Como sabe que ficou certo?', C.accent2], ['Numa urgência', 'O que pode pular, e quando se faz depois?', C.accent1]], { tam: 19, tamT: 20, wT: 4.4 });
  destaqueFinal(s, 'Pensem no que aconteceu DE VERDADE nas Aulas 18 e 19.', 5.85, 0.95, 24);
  s.addNotes('7 min. A pessoa 2 digita, as três ditam. "Todos", "sempre", "rápido" e "cuidado" são as palavras que denunciam um combinado vago. Marquem quando vão reler. Sem tempo: os combinados 2, 4 e 5.');

  s = novo('ATIVIDADE', AC);
  s.addText('Assinem no pull request', { placeholder: 'title' });
  passoComando(s, 1.4, 0.78, 0.9, [['Pessoa 2: crie a branch e copie o arquivo', 'git switch -c acordo'], ['Pessoa 2: grave', E_DEPOIS('git add .', 'git commit -m "..."')], ['Pessoa 2: envie e abra o pull request', 'git push -u origin acordo'], ['Pessoas 1 e 3: leiam no site e comentem', '“Li e concordo.” Ou: o que eu mudaria', 1], ['Só depois das assinaturas, juntem', E_DEPOIS('git switch main', 'git pull')]], { tam: 18, tamC: 16, wT: 5.6 });
  destaqueFinal(s, 'Não concorda? É para isso que o pedido existe.', 6.0, 0.8, 23);
  s.addNotes('5 min. Mensagem do commit: "Acordo de trabalho da equipe". O arquivo vai na pasta PRINCIPAL do repositório, e não dentro de parecer. Desta vez, com -u origin: a branch é nova. Fica registrado quem leu, quando e com qual texto. Material Teórico, seção 11.');

  s = novo('CONTEUDO', AC);
  s.addText('O que foi mais difícil de combinar?', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.7, [['O prazo?', 'Quanto tempo é “rápido”?', 'FaClock', C.accent1], ['A urgência?', 'Quem decide que é urgente?', 'FaExclamationTriangle', C.accent4], ['O comentário?', 'Como dizer sem machucar?', 'FaComments', C.accent3]], 20);
  destaqueFinal(s, 'A empresa do caso só escreveu o acordo no terceiro mês. Vocês já têm o de vocês.', 5.0, 1.3, 24);
  s.addNotes('2 min. Quase sempre é o prazo da revisão. Com isso, a SA4 está entregue: o parecer, os pull requests, o conflito e o acordo.');

  // ===== E7 (35 a 40)
  const PL = 'Plantão e campeonato';
  pres.addSection({ title: PL });
  s = novo('CONTEUDO', PL);
  s.addText('Quem erra o saque treina o saque', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.95, 3.6, { line: C.accent2 });
  circuloIcone(s, 'FaVolleyballBall', 0.9, 1.85, 0.9, C.accent2);
  txt(s, 'Plantão, com o docente', { x: 2.0, y: 1.85, w: 4.4, h: 0.9, fontSize: 24, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['Um critério de cada vez', 'Com um caso novo', 'Você faz e explica', 'O registro novo substitui o antigo']), { x: 0.95, y: 2.95, w: 5.4, h: 2.1, fontSize: 20, paraSpaceAfter: 6 });
  cartao(s, 6.75, 1.55, 5.95, 3.6, { line: C.accent1 });
  circuloIcone(s, 'FaTrophy', 7.05, 1.85, 0.9, C.accent1);
  txt(s, 'Campeonato, no seu ritmo', { x: 8.15, y: 1.85, w: 4.4, h: 0.9, fontSize: 24, bold: true, color: C.accent1, valign: 'middle' });
  txt(s, lista(['Um programa, quatro fases', 'O programa confere sozinho', 'Um commit por fase', 'Não precisa terminar as quatro']), { x: 7.1, y: 2.95, w: 5.4, h: 2.1, fontSize: 20, paraSpaceAfter: 6 });
  destaqueFinal(s, 'Os dois são treino. A sua folha diz onde você começa.', 5.5, 1.1, 25);
  s.addNotes('E7, 45 min com os slides 35 a 40: abertura (3), plantão e AT06 em paralelo (40), parada (2). Nunca projete nomes. "Quem combinou comigo pela folha vem para estas mesas. Os outros começam." Como conduzir o plantão: Critérios, seção 7, e Guia do Docente, E7. Material Teórico, seção 13.');

  aberturaAtividade(PL, { n: 6, titulo: 'O Campeonato da escola', formato: 'AT06 · desafio complementar, individual ou em dupla · 40 min', icone: 'FaCode',
    ensinado: ['Usar a unidade inteira num programa só', 'Conferir cada parte antes da próxima', 'Trabalhar sem o docente ao lado'],
    ferramenta: ['Visual Studio e Terminal', 'O projeto AT06_Campeonato', 'Os seus programas das Aulas 4, 8 e 16'],
    esperado: ['Duas fases com “confere” já é um bom resultado', 'Um commit por fase', 'Diz qual fase foi a mais difícil'],
    conduzir: 'A turma trabalha sozinha: pista do caderno, programa antigo, colega e, só então, o docente.',
    notas: 'À mão: Falcões 7, Lobos 5, Tubarões 3, Corujas 1. Os dois avisos do começo são normais: constantes que ainda não são usadas. Solução: Gabaritos/Codigo/AT06_Campeonato_solucao. O que cada erro mostra na tela: Gabarito, seção 6. Uma volta sua pela turma aos 20 minutos.' });

  s = novo('ATIVIDADE', PL);
  s.addText('Seis jogos, quatro times', { placeholder: 'title' });
  const jogos = ler(path.join(AULA, 'Codigo_Fonte', 'AT06_Campeonato', 'jogos.csv')).slice(1).map((l) => l.split(';'));
  tabela(s, [['Mandante', 'Gols', 'Visitante', 'Gols'], ...jogos], 0.6, 1.5, 6.6, [2.2, 1.1, 2.2, 1.1], { tam: 20, rowH: 0.58 });
  tresCartoes(s, 7.5, 5.2, 1.5, 1.45, 1.28, [['Vitória vale 3', 'Para quem fez mais gols', 'FaTrophy', C.accent3], ['Empate vale 1', 'Para os dois times', 'FaHandshake', C.accent1], ['Em casa ou fora', 'O time aparece nas duas colunas', 'FaExchangeAlt', C.accent2]], 19);
  destaqueFinal(s, 'Antes de programar, à mão: quantos pontos têm os Falcões? E os Lobos?', 5.95, 0.85, 22);
  s.addNotes('Falcões 7 (vitória, empate, vitória) e Lobos 5 (empate, empate, vitória). Fazer à mão primeiro dá o valor esperado para conferir o programa, como na SA1. Os jogos vêm do arquivo jogos.csv.');

  s = novo('CONTEUDO', PL);
  s.addText('O programa confere cada fase sozinho', { placeholder: 'title' });
  const VS26 = path.join(BUILD, 'vs26.png');
  await sharp(T('vs_26_campeonato_partida.png')).extract({ left: 42, top: 255, width: 1175, height: 292 }).toFile(VS26);
  await imagem(s, VS26, 0.6, 1.35, 12.1, 3.02, 'Recorte do Program.cs no Visual Studio: as chamadas do programa e a fase 1, o método Aproveitamento, que ainda devolve zero', { topo: true });
  consoleTela(s, TELA('AT06_Campeonato').slice(0, 4), 0.6, 4.65, 6.4, 1.95, 17);
  cartao(s, 7.25, 4.65, 5.45, 1.95);
  txt(s, [{ text: 'ainda não: ', options: { bold: true, color: C.accent4 } }, { text: 'falta completar a fase', options: { breakLine: true } },
    { text: 'confere: ', options: { bold: true, color: C.accent3 } }, { text: 'grave e siga', options: { breakLine: true } },
    { text: 'dois avisos: ', options: { bold: true, color: C.accent2 } }, { text: 'são normais no começo' }], { x: 7.55, y: 4.65, w: 5.0, h: 1.95, fontSize: 20, valign: 'middle', paraSpaceAfter: 6 });
  s.addNotes('Execute no projetor. As três fases dizem "ainda não": é o ponto de partida. Os avisos são das constantes PontosDaVitoria e PontosDoEmpate, que ainda não são usadas. Eles somem quando as fases 1 e 2 ficam prontas. Tela real do Visual Studio, de 24/12/2026.');

  s = novo('ATIVIDADE', PL);
  s.addText('Uma fase para cada situação de aprendizagem', { placeholder: 'title' });
  [['SA1 · contas', 'Aproveitamento', '4 pontos em 3 jogos dá 44,4. Deu 0? Olhe os tipos', 'FaCalculator', C.accent1], ['SA2 · decisão', 'PontosDoJogo', 'São três resultados possíveis. Qual é o fácil de esquecer?', 'FaMapSigns', C.accent3], ['SA3 · laço e arquivo', 'PontosDoTime', 'Mandante OU visitante. O que há na linha 0?', 'FaRedo', C.accent2], ['SA4 · branch', 'MostrarLider', 'O maior de um vetor. Guarde também o nome', 'FaCodeBranch', C.accent4]].forEach((b, i) => {
    const x = 0.6 + i * 3.075;
    cartao(s, x, 1.45, 2.875, 4.1, { line: b[4] });
    selo(s, i + 1, x + 0.2, 1.65, 0.75, b[4]);
    txt(s, b[0], { x: x + 1.08, y: 1.65, w: 1.7, h: 0.75, fontSize: 16, bold: true, color: b[4], valign: 'middle' });
    s.addShape(pres.shapes.RECTANGLE, { x: x + 0.2, y: 2.65, w: 2.475, h: 0.6, fill: { color: '1E1E1E' }, line: { type: 'none' }, objectName: 'Nome do método' });
    txt(s, b[1], { x: x + 0.2, y: 2.65, w: 2.475, h: 0.6, fontSize: 16, bold: true, fontFace: 'Courier New', color: 'DCDCAA', align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.2, y: 3.5, w: 2.475, h: 1.9, fontSize: 19 });
  });
  destaqueFinal(s, 'Executou, apareceu “confere”, gravou. Só então a próxima.', 5.85, 0.95, 24);
  s.addNotes('Fica na tela durante a AT06. Mensagens: Calcula o aproveitamento; Calcula os pontos de um jogo; Soma os pontos do time; Mostra o líder. Perguntas de uma frase: 0,0 % para todos, "quanto é 4 dividido por 9, em int?"; fase 2, "e se der empate?"; Falcões com 4, "e quando joga fora?"; FormatException, "o que há na linha 0?".');

  s = novo('ATIVIDADE', PL);
  s.addText('Travou? Antes de chamar', { placeholder: 'title' });
  linhas(s, 1.5, 0.95, 1.12, [['A pista', 'Está no caderno, na linha da sua fase', C.accent1], ['O programa antigo', 'A Aula 4, a 8 ou a 16 já resolveu algo parecido', C.accent3], ['Um colega', 'Explique o que você já tentou', C.accent2]], { tam: 21, tamT: 23, wT: 3.4 });
  terminal(s, ['PS C:\\LOG\\Aula20\\AT06_Campeonato> git switch -c mostra-lider', 'PS C:\\LOG\\Aula20\\AT06_Campeonato> git switch main', 'PS C:\\LOG\\Aula20\\AT06_Campeonato> git merge mostra-lider'], 0.6, 4.95, 12.1, 1.35, 16);
  txt(s, 'Na fase 4: crie a branch, grave nela, volte para a main e junte.', { x: 0.6, y: 6.38, w: 12.1, h: 0.45, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Fica na tela no fim da atividade, para liberar você no plantão. Aos 43 minutos, avise: "gravem o que têm, mesmo que não confira". No plantão, registre com a data e complete com cada aluno o verso da folha.');

  // ===== E8 (41 a 48)
  const FE = 'O fechamento';
  pres.addSection({ title: FE });
  s = novo('ATIVIDADE', FE);
  s.addText('A sua autoavaliação', { placeholder: 'title' });
  linhas(s, 1.5, 1.05, 1.22, [['O que eu sei fazer', '15 linhas. Pense na última vez em que você precisou disso', C.accent1], ['Como eu trabalho', '4 linhas. Prazos, partes, comentários, autonomia', C.accent3], ['O meu caminho', '4 respostas. Uma é sobre o seu maior orgulho', C.accent2]], { tam: 20, tamT: 22, wT: 3.6 });
  destaqueFinal(s, 'Não vale nota. Sozinho, no papel e com sinceridade.', 5.5, 1.1, 25);
  s.addNotes('E8, 20 min com os slides 41 a 48: autoavaliação (10), a unidade em uma página (5), o que vem depois (5). 8 min nesta folha. As linhas cobrem as 14 capacidades básicas e as 4 socioemocionais da UC. Compare depois com a Folha do Aluno (Critérios, seção 9).');

  s = novo('ATIVIDADE', FE);
  s.addText('Confira o parecer e pinte o semáforo', { placeholder: 'title' });
  tabela(s, [['No parecer do meu trio, eu mostro...'], ['Os três serviços, com as mesmas três perguntas ou mais'], ['A tabela sem casa vazia'], ['O número da fonte ao lado de cada dado'], ['A lista de fontes: título, endereço e data'], ['A minha parte, e o que a revisão mudou nela']], 0.6, 1.5, 7.4, [7.4], { tam: 19, rowH: 0.62 });
  tresCartoes(s, 8.3, 4.4, 1.5, 1.27, 1.1, [['Verde', 'Sei fazer sozinho', 'FaCheck', C.accent3], ['Amarelo', 'Sei com ajuda', 'FaHandsHelping', 'B78900'], ['Vermelho', 'Ainda não sei', 'FaQuestion', C.accent4]], 18);
  destaqueFinal(s, 'E a última linha: o que eu levo desta unidade para o próximo projeto?', 5.65, 1.05, 23);
  s.addNotes('2 min, na última folha do caderno. Recolha as duas folhas. Quem ainda não respondeu à pergunta individual do CR03 responde agora, enquanto os outros pintam.');

  s = novo('CONTEUDO', FE);
  s.addText('A unidade em uma página', { placeholder: 'title' });
  await imagem(s, AI('a_uc_inteira.png'), 0.6, 1.35, 12.1, 4.35, 'SA1, aulas 1 a 4, Fechamento do turno. SA2, aulas 5 a 8, Alerta da prensa P-07. SA3, aulas 9 a 16, Monitor de Turno. SA4, aulas 17 a 20, A semana perdida', { moldura: false });
  destaqueFinal(s, 'Nada foi embora: cada parte usa a anterior.', 5.95, 0.9, 26);
  s.addNotes('Percorra com a turma. "Na Aula 1, vocês puseram em ordem os passos do café da equipe. Hoje, um programa lê um arquivo e monta um campeonato." Material Teórico, seção 12.');

  s = novo('CONTEUDO', FE);
  s.addText('De que programa você tem mais orgulho?', { placeholder: 'title' });
  emLinha(s, 1.55, 3.3, [['Os indicadores', 'O fechamento do turno, com os três casos', 'FaPercentage', C.accent1], ['O alerta', 'A prensa P-07, com os valores-limite', 'FaThermometerHalf', C.accent3], ['O Monitor', 'Arquivo, matriz, relatório e README', 'FaChartLine', C.accent2], ['O do trio', 'Três pessoas, um conflito e nada perdido', 'FaUsers', C.accent4]], { tam: 18, tamT: 21 });
  destaqueFinal(s, 'Três pessoas contam: qual foi, e o que foi difícil?', 5.3, 1.2, 26);
  s.addNotes('5 min com o slide anterior. Três voluntários, um minuto cada. Não corrija: agradeça e diga uma coisa concreta que você viu naquele programa.');

  s = novo('CONTEUDO', FE);
  s.addText('O que você já faz, e onde continua', { placeholder: 'title' });
  tabela(s, [['O que você já faz', 'Onde continua', 'O que muda'], ['Métodos que recebem e devolvem', 'Programação Back-End', 'Passam a morar em classes'], ['Vetores de nomes e de números, lado a lado', 'Programação Back-End', 'Nome e números juntos, num objeto'], ['Ler e gravar um CSV', 'Banco de Dados', 'Tabelas que várias pessoas usam ao mesmo tempo'], ['Parecer, fontes e acordo', 'Projetos de Software', 'A documentação de um projeto inteiro']], 0.6, 1.5, 12.1, [4.4, 3.2, 4.5], { tam: 19, rowH: 0.74, destaque: [1] });
  destaqueFinal(s, 'Branch, pull request e revisão? É assim que a turma vai trabalhar.', 5.65, 1.05, 24);
  s.addNotes('5 min com os slides 45 a 48. Seja concreto. No cronograma, Programação Back-End já começou neste semestre e continua no próximo. PC p. 48-51 (Back-End) e p. 63-64 (Projetos de Software). Material Teórico, seção 14.');

  s = novo('CONTEUDO', FE);
  s.addText('O seu primeiro item de portfólio', { placeholder: 'title' });
  await imagem(s, GH('gh_04_com_readme.png'), 0.6, 1.45, 7.0, 4.15, 'A página de um repositório no GitHub, com a lista de arquivos e o README embaixo', { esquerda: true, topo: true });
  tresCartoes(s, 7.9, 4.8, 1.45, 1.42, 1.25, [['Não apague', 'O Monitor de Turno fica', 'FaSave', C.accent3], ['Cuide do README', 'É o que o visitante lê', 'FaBookOpen', C.accent1], ['Vai deixar público?', 'Converse antes com o trio e o docente', 'FaLock', C.accent4]], 17);
  destaqueFinal(s, 'Portfólio: os trabalhos que você mostra quando procura um estágio.', 5.95, 0.85, 22);
  s.addNotes('O repositório continua privado. Para deixar público, converse antes: o histórico tem os nomes dos colegas, e a decisão é de todos.' + NOTA_TELA.replace('da Aula 18', 'da Aula 15'));

  s = novo('CONTEUDO', FE);
  s.addText('Três coisas para levar', { placeholder: 'title' });
  emLinha(s, 1.55, 3.4, [['Mostre onde está', 'Um dado sem fonte é só opinião', 'FaSearch', C.accent1], ['Combine antes', 'Quem, o quê e até quando', 'FaHandshake', C.accent3], ['Treine o que falta', 'Um critério de cada vez', 'FaVolleyballBall', C.accent2]], { tam: 21, tamT: 24 });
  destaqueFinal(s, 'Qual delas você usa ainda esta semana?', 5.4, 1.15, 28);
  s.addNotes('Peça à turma que complete antes de mostrar cada cartão. Quem ficou com plano de estudos já sabe o que fazer, com que material e quando nos encontramos: está no verso da folha.');

  s = novo('ESCURO', FE);
  s.addText('Vocês começaram pelo passo a passo do café', { placeholder: 'title' });
  s.addText('Hoje entregam um programa em equipe, um parecer e um acordo.\nValeu pelo caminho.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaFlagCheckered', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('Fim da unidade: 20 aulas, 75 horas. Termine com um exemplo do que ESTA turma fez bem. Depois da aula: registre o CR03, os níveis finais do CR04 e do CR05 e o que foi recuperado (Guia do Docente, seção 5). A conversão em menção ou nota depende do Regimento (PEN-04).');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
