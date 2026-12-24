// Gera a apresentação da Aula 17 de LOG (LOG-A017): Aula_017/Apresentacao.pptx
// Uso: node slides_log_a017.js
// Empresa, pessoas, mensagens e dados fictícios (Metalúrgica Horizonte). Telas e respostas do Git lidas das execuções reais (codigo_a017.py, 24/12/2026);
// a janela do Windows e os recortes das páginas oficiais são capturas reais de 24/12/2026 (figuras_a017.py, capturas_a017.py).
// A ordem das pistas, o número de alertas, as linhas perdidas e os dados dos três serviços ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_017');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a017_slides');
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
pres.title = 'LOG — Aula 17: a semana perdida';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A017';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 17 — Estudo de caso: a semana perdida · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
  const lista = ['FaMapSigns', 'FaGavel', 'FaVolumeUp', 'FaMapMarkerAlt', 'FaCalendarCheck', 'FaPeopleCarry', 'FaTasks', 'FaDollarSign', 'FaMoneyBillWave', 'FaHands', 'FaCookieBite', 'FaCloud', 'FaCloudUploadAlt', 'FaCloudDownloadAlt', 'FaGlobe', 'FaUserPlus', 'FaUsb', 'FaEnvelope', 'FaDesktop', 'FaImage', 'FaIdCard', 'FaHandshake', 'FaQuoteRight', 'FaLink', 'FaBookOpen', 'FaDoorOpen', 'FaWifi', 'FaClock', 'FaFolderOpen', 'FaMobileAlt', 'FaHandsHelping', 'FaQuestion', 'FaRobot', 'FaUtensils',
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

// ---------- Aula 17: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a017', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a017_telas', n);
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
const DADOS = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a017', 'execucoes.json'), 'utf8'));
const saida = (p) => p.saida.replace(/\t/g, '        ').replace(/\s+$/, '').split('\n');
const DEM2 = DADOS.demonstracao.computador_2;
const EXEMPLO = DADOS.comparar[DADOS.comparar.length - 1];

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

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 (1 a 6)
  const AB = 'O painel não avisou';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 17', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('A semana perdida', { placeholder: 'title' });
  s.addText('Uma prensa parou. O painel estava ligado e quase não avisou.', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA4 — A semana perdida da equipe de manutenção', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Investigar', 'Entender', 'Decidir'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.0, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.15, y, w: 2.0, h: 1.0, fontSize: 19, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, 20 min com os slides 1 a 6. Primeira aula da SA4: estudo de caso (MSEP p. 116-117). As respostas (ordem das pistas, número de alertas, linhas perdidas, dados dos serviços) ficam só nas anotações e no gabarito: o PDF vai para os alunos, depois da aula.');

  s = novo('CONTEUDO', AB);
  s.addText('A sua folha da SA3', { placeholder: 'title' });
  linhas(s, 1.55, 1.15, 1.35, [['Leia em silêncio', 'O que você atingiu e o que ainda falta', C.accent1], ['Uma coisa para manter', 'O que deu certo e você quer repetir', C.accent3], ['Uma coisa para melhorar', 'O que você faria diferente na próxima', C.accent2]], { tam: 20, tamT: 21, wT: 3.9 });
  destaqueFinal(s, 'Escreva as duas no verso da folha. O resultado é seu: não precisa mostrar.', 5.75, 0.95, 21);
  s.addNotes('12 min. Entregue as folhas dobradas, em particular. Meio minuto em cada mesa. Com quem tem recuperação, combine só o dia (Critérios, seção 6). Não leia resultados em voz alta nem mostre lista no projetor.');

  s = novo('CONTEUDO', AB);
  s.addText('Quarta-feira, na Metalúrgica Horizonte', { placeholder: 'title' });
  emLinha(s, 1.55, 3.55, [['A prensa P-07', 'Parou por aquecimento. A linha ficou seis horas parada', 'FaThermometerHalf', C.accent4], ['O Painel de Alertas', 'Avisa quando uma prensa esquenta. Estava ligado', 'FaTv', C.accent1], ['A equipe', 'Três técnicos cuidam do mesmo programa', 'FaUsers', C.accent3]], { tam: 19, tamT: 22 });
  destaqueFinal(s, 'O que pode ter acontecido?', 5.5, 1.1, 28);
  s.addNotes('4 min com os slides 3 a 5. Conte devagar e pare na pergunta. Aceite três palpites, sem dizer se estão certos. A empresa, as pessoas e os números são fictícios.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['O arquivo do time', 'Trio, num computador', '20 min', 'FaFutbol', C.accent3],
    ['As pistas e o caso', 'Trio, com cartas', '23 min', 'FaSearch', C.accent3],
    ['O que a linha deixou de ver', 'Individual, no computador', '28 min', 'FaLaptopCode', C.accent1],
    ['Por que aconteceu', 'Trio, no Quadro', '28 min', 'FaComments', C.accent1],
    ['Que serviço usar?', 'Trio, na internet', '43 min e a visita', 'FaCloud', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.65, w: 1.98, h: 1.05, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.7, w: 1.4, h: 0.85, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 2.0, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'A entrega de hoje é uma folha por trio: o Quadro de análise do caso.', 5.5, 0.95, 22);
  s.addNotes('Meio minuto. Quem terminar a AT03 antes faz a AT06. A AT07 é o apoio da pesquisa, por indicação do docente.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Viver', '30 min', 'O arquivo do time', C.accent3, 'FaFutbol'],
    ['Investigar', '60 min', 'As pistas e o programa', C.accent3, 'FaSearch'],
    ['Entender', '35 min', 'As causas e a solução', C.accent1, 'FaLightbulb'],
    ['Decidir', '70 min', 'A pesquisa e a visita', C.accent2, 'FaBalanceScale'],
    ['Fechar', '10 min', 'Semáforo e próxima aula', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.5, { line: i === 3 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.75, 1.85, 0.8, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.75, w: 2.2, h: 0.5, fontSize: 20, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.25, w: 2.2, h: 0.42, fontSize: 18, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.12, y: 3.8, w: 2.06, h: 1.15, fontSize: 17, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois de investigar (não conta na carga horária)', 2.5, 5.45, 8.3, C.accent5);
  destaqueFinal(s, 'Hoje ninguém precisa entrar em conta nenhuma.', 6.02, 0.8, 19);
  s.addNotes('Meio minuto. E1 20 + E2 30 + E3 30 + E4 30 + E5 35 + E6 50 + E7 20 + E8 10 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5.');

  s = novo('CONTEUDO', AB);
  s.addText('O seu trio e a pasta de hoje', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.55, 1.3, 1.12, [['O trio é o mesmo até a Aula 20', 'Na próxima aula, vocês vão usar um repositório em comum', 'FaUserFriends', C.accent1], ['Cada um tem um papel', 'Quem escreve no Quadro muda a cada parte', 'FaPencilAlt', C.accent3], ['A pasta LOG\\Aula17', 'Copie para ela os arquivos de hoje', 'FaFolder', C.accent2]], 19);
  destaqueFinal(s, 'Três técnicos no caso, três pessoas no trio, três serviços para pesquisar.', 5.65, 1.05, 22);
  s.addNotes('4 min. Leia a lista dos trios. Grupo de quatro: duas pessoas dividem um serviço na AT05. Dupla: o terceiro serviço sai da Ficha de Reserva. Confira se a pasta LOG não está dentro de um repositório; se estiver, o --no-index da AT03 resolve.');

  // ===== E2 (7 a 15)
  const UL = 'Quem salva por último ganha';
  pres.addSection({ title: UL });
  s = novo('ESCURO', UL);
  secao(s, 'Quem salva por último ganha', 'Um arquivo, três pessoas, ao mesmo tempo', 'FaCopy', 'E2, 30 min com os slides 7 a 15: AT01 partes A e B (16, com a abertura), demonstração (8), Parte C (6).');

  aberturaAtividade(UL, { n: 1, titulo: 'O arquivo do time', formato: 'AT01 · em trios, num computador · 20 min', icone: 'FaFolder',
    ensinado: ['Copiar por cima troca o arquivo inteiro', 'O que o Windows avisa e o que não avisa', 'O que cada jeito de guardar mudaria'],
    ferramenta: ['Explorador de Arquivos', 'Bloco de Notas', 'A pasta AT01_ArquivoDoTime'],
    esperado: ['O arquivo oficial, no fim', 'Dizer o que aconteceu com cada mudança', 'A Parte C preenchida'],
    conduzir: 'Todos copiam antes de mudar. Parte A (10 min), Parte B (4), demonstração e Parte C (6).',
    notas: 'Resultado esperado: fica 9h, quadra do bairro e Nina. Duas mudanças somem, e ninguém errou a tarefa. Se um trio ficou com mais mudanças, alguém copiou depois de o colega devolver: use isso na conversa. Gabarito, seção 1.' });

  s = novo('ATIVIDADE', UL);
  s.addText('Três mudanças ao mesmo tempo', { placeholder: 'title' });
  passos(s, ['Abram o arquivo oficial, leiam e fechem', 'Antes de mudar: copiem o arquivo para as três pastas', 'Cada pessoa muda só a sua linha, na sua cópia, e salva', 'Copiem de volta para a oficial: pessoa 1, 2 e 3, nesta ordem', 'Abram o arquivo oficial de novo'], 0.6, 1.45, 7.7, 0.86, 1.0, 18);
  arquivoTexto(s, 'jogo_de_sabado.txt', ler(path.join(AULA, 'Codigo_Fonte', 'AT01_ArquivoDoTime', 'oficial', 'jogo_de_sabado.txt')), 8.65, 1.45, 4.05, 0.55, { numeros: false, tam: 16 });
  cartao(s, 8.65, 5.0, 4.05, 1.3, { fill: LAR, sombra: false });
  txt(s, 'Todo mundo já tem a sua cópia? Agora, sim, podem mudar.', { x: 8.85, y: 5.0, w: 3.65, h: 1.3, fontSize: 18, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  s.addNotes('10 min. O teclado passa de mão em mão. O passo 2 é o que faz a atividade funcionar: os três copiam antes de qualquer mudança. Tarefas: pessoa 1, horário 10h; pessoa 2, local ginásio municipal; pessoa 3, goleira Nina.');

  s = novo('ATIVIDADE', UL);
  s.addText('Leia a pergunta do Windows', { placeholder: 'title' });
  await imagem(s, AI('substituir_arquivo.png'), 0.6, 1.5, 6.4, 4.4, 'A pergunta do Windows: o destino já tem um arquivo chamado jogo_de_sabado.txt. A primeira opção é Substituir o arquivo no destino');
  tresCartoes(s, 7.4, 5.3, 1.5, 1.5, 1.3, [['O que ele pergunta?', '', 'FaQuestion', C.accent1], ['O que ele diz que vai ser perdido?', '', 'FaSearch', C.accent2], ['Por que ele não sabe?', '', 'FaLightbulb', C.accent3]], 19);
  destaqueFinal(s, 'Clique em Substituir o arquivo no destino e continue.', 6.1, 0.75, 20);
  s.addNotes('Pare a turma na primeira vez que a janela aparecer. O Windows compara o nome do arquivo, e não o que está dentro. Ele não diz que uma mudança vai ser perdida, porque não sabe. A janela é uma captura real do Windows 11.');

  s = novo('ATIVIDADE', UL);
  s.addText('O que aconteceu?', { placeholder: 'title' });
  linhas(s, 1.55, 1.2, 1.42, [['Quantas mudanças ficaram?', 'Compare com as três tarefas', C.accent1], ['Alguém fez a tarefa errada?', 'Confira a cópia de cada pessoa', C.accent3], ['E no sábado?', 'O time abre este arquivo para saber onde é o jogo', C.accent2]], { tam: 20, tamT: 21, wT: 4.4 });
  destaqueFinal(s, 'Que parte do trabalho de vocês não aparece mais em lugar nenhum da pasta oficial?', 5.9, 0.95, 20);
  s.addNotes('4 min. Peça a três trios o que ficou. Ficou só a da pessoa 3. Ninguém errou. Deixe a turma dizer. Depois, desenhe no quadro as três cópias e as três setas (figura no Gabarito, seção 1).');

  s = novo('CONTEUDO', UL);
  s.addText('A mesma história, com um repositório', { placeholder: 'title' });
  txt(s, 'Computador 2, depois que o computador 1 já enviou', { x: 0.6, y: 1.35, w: 12.1, h: 0.4, fontSize: 18, bold: true, color: C.accent1, valign: 'middle' });
  const pc2 = 'PS C:\\LOG\\Demonstracao17\\computador_2> ';
  terminal(s, [pc2 + 'git add .', pc2 + DEM2[1].comando, ...saida(DEM2[1]), pc2 + 'git push', ...saida(DEM2[2]).slice(0, 5)], 0.6, 1.85, 12.1, 3.3, 15.5);
  tresAoLado(s, 5.4, 1.4, [['rejected', 'Recusado', 'FaHandPaper', C.accent4], ['fetch first', 'Falta algo aqui', 'FaSearch', C.accent1], ['Nada se perdeu', 'As duas mudanças existem', 'FaCheck', C.accent3]], 16.5);
  s.addNotes('8 min com o slide 13. Faça ao vivo, com dois Terminais (Guia do Docente, seção 3, E2). Computador 1: horário 10h, commit e push. Computador 2: local ginásio municipal, commit e push recusado. Pergunte: "alguma mudança se perdeu?". Não faça o git pull hoje: é a Aula 18. Nunca ensine o --force. A saída é da execução real.');

  s = novo('CONTEUDO', UL);
  s.addText('A diferença é o aviso', { placeholder: 'title' });
  await imagem(s, AI('a_nuvem_avisa.png'), 0.9, 1.4, 11.5, 4.2, 'No pendrive, o segundo arquivo entra e apaga a mudança do primeiro, sem aviso. Na nuvem, com o Git, o segundo envio é recusado', { moldura: false });
  destaqueFinal(s, 'O serviço na nuvem não deixa passar por cima do que você ainda não viu.', 5.85, 0.95, 22);
  s.addNotes('Feche a demonstração. "E agora, como o computador 2 envia?" Guarde a pergunta: é a Aula 18.');

  s = novo('CONTEUDO', UL);
  s.addText('Quatro jeitos de guardar versões', { placeholder: 'title' });
  emLinha(s, 1.5, 3.9, [['Cópias manuais', 'lista_final, lista_final2, lista_agora_vai', 'FaCopy', C.accent4], ['Sistema local', 'As versões ficam num computador só', 'FaDesktop', C.accent5], ['Centralizado', 'As versões ficam num servidor', 'FaServer', C.accent1], ['Distribuído', 'O histórico inteiro em cada computador, como no Git', 'FaNetworkWired', C.accent3]], { tam: 18, tamT: 20 });
  destaqueFinal(s, 'Você viu isto na Aula 5, sozinho. E com três pessoas?', 5.7, 1.0, 23);
  s.addNotes('1 min. Conhecimento 6.1 Evolução (PC p. 30), retomado da Aula 5. Material Teórico, seção 4.');

  s = novo('ATIVIDADE', UL);
  s.addText('E com o arquivo do time?', { placeholder: 'title' });
  tabela(s, [['', 'O que aconteceria'], ['A', 'Todos veem as mesmas versões. Se o servidor sai do ar, ninguém grava'], ['B', 'Quem copia por último apaga o que os outros fizeram, sem registro'], ['C', 'Cada um tem o histórico inteiro, e o envio que passaria por cima é recusado'], ['D', 'Dá para voltar a uma versão antiga, só no computador em que ela foi guardada']], 0.6, 1.5, 12.1, [1.0, 11.1], { tam: 19, rowH: 0.72, negritoCol0: true });
  destaqueFinal(s, 'Ligue cada jeito de guardar a uma letra. Três minutos.', 5.6, 1.0, 23);
  s.addNotes('5 min: 3 para o trio, 2 para conferir. Respostas: cópias manuais B; sistema local D; centralizado A; distribuído C. A dúvida é entre A e C: "se o servidor sai do ar, quem ainda tem o histórico?".');

  // ===== E3 (16 a 21)
  const PI = 'As pistas';
  pres.addSection({ title: PI });
  s = novo('ESCURO', PI);
  secao(s, 'As pistas', 'Primeiro os fatos, depois a opinião', 'FaSearch', 'E3, 30 min com os slides 16 a 21: regras (3), Parte A (10), conferência (4), Parte B (8), Parte C (5).');

  aberturaAtividade(PI, { n: 2, titulo: 'As pistas e o caso', formato: 'AT02 · em trios, sem computador · 23 min', icone: 'FaIdCard',
    ensinado: ['Pôr os fatos em ordem', 'Provar com uma pista', 'Achar o momento em que tudo mudou'],
    ferramenta: ['Oito cartas, de A a H', 'O texto do caso', 'Caderno, AT02'],
    esperado: ['A linha do tempo', 'Um palpite escrito antes de ler', 'A carta que prova'],
    conduzir: 'Ordem das pistas (10 min); conferência; leitura do caso (8); três perguntas (5).',
    notas: 'Estudo de caso (MSEP p. 116-117). Entregue as cartas embaralhadas; as letras não estão em ordem. O texto do caso só depois da conferência. Gabarito, seção 2.' });

  s = novo('ATIVIDADE', PI);
  s.addText('Oito pistas, uma história', { placeholder: 'title' });
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'cartas_pistas.png'), 0.6, 1.45, 6.5, 4.5, 'As oito cartas, com uma mensagem, a tela do painel, um bilhete, a conversa da equipe, as propriedades do arquivo, um e-mail, a ordem de manutenção e o livro do turno');
  passos(s, ['Dividam as cartas', 'Leiam em voz alta para o trio', 'Ponham na ordem em que aconteceu', 'Escrevam o palpite: por que o painel não avisou?'], 7.4, 1.45, 5.3, 1.0, 1.15, 17);
  destaqueFinal(s, 'Atenção: há duas quartas-feiras nesta história. As letras não estão em ordem.', 6.1, 0.75, 20);
  s.addNotes('10 min. Os trios travam nas duas quartas-feiras: "qual destas cartas fala de um dia que só pode ser depois do sábado?". Aos 8 min, peça o palpite por escrito. Ordem: F, C, H, A, E, B, G, D.');

  s = novo('ATIVIDADE', PI);
  s.addText('Conferência: a linha do tempo', { placeholder: 'title' });
  s.addShape(pres.shapes.LINE, { x: 0.9, y: 2.75, w: 11.5, h: 0, line: { color: C.accent5, width: 4 }, objectName: 'Linha do tempo' });
  [...Array(8)].forEach((_, i) => {
    const x = 0.75 + i * 1.5;
    selo(s, `${i + 1}ª`, x + 0.25, 2.4, 0.7, i === 7 ? C.accent2 : C.accent1);
    cartao(s, x, 3.4, 1.35, 1.5);
    txt(s, 'carta', { x, y: 3.45, w: 1.35, h: 0.4, fontSize: 14, color: C.accent5, align: 'center', valign: 'middle' });
    s.addShape(pres.shapes.LINE, { x: x + 0.3, y: 4.6, w: 0.75, h: 0, line: { color: C.accent5, width: 1.5 }, objectName: 'Espaço para a letra' });
  });
  txt(s, 'Um trio diz a ordem. Os outros mostram a carta que concorda.', { x: 0.6, y: 1.4, w: 12.1, h: 0.6, fontSize: 21, valign: 'middle' });
  destaqueFinal(s, 'Em que momento as correções se perderam?', 5.45, 1.1, 26);
  s.addNotes('4 min. Escreva as letras no quadro: F (segunda, 16h10), C (quarta, 9h), H (quinta, 19h50), A (sexta, 17h20), E (sexta, 17h38), B (quarta seguinte, 13h55), G (14h15), D (15h02). A pista que separa as quartas é "o primeiro aviso desde sábado", na carta B. Ainda não confirme a causa.');

  s = novo('ATIVIDADE', PI);
  s.addText('Agora leiam o caso', { placeholder: 'title' });
  linhas(s, 1.5, 0.82, 0.96, [['A equipe e o programa', 'Quem cuida do Painel de Alertas'], ['A semana', 'O que cada um mudou, e onde'], ['Os cinco dias', 'O que a linha deixou de saber'], ['O que a empresa fez', 'Três medidas', C.accent3], ['Os três meses seguintes', 'O que melhorou e o que complicou', C.accent3]], { tam: 18.5, tamT: 19, wT: 4.0 });
  destaqueFinal(s, 'Leitura em voz alta, revezando. O palpite de vocês estava certo?', 6.4, 0.55, 18);
  s.addNotes('8 min. Entregue Caso_A_Semana_Perdida só agora. Quem terminar antes sublinha as três medidas da empresa. O caso não diz qual serviço a empresa escolheu, de propósito: é a decisão da AT05.');

  s = novo('ATIVIDADE', PI);
  s.addText('Três perguntas', { placeholder: 'title' });
  linhas(s, 1.55, 1.2, 1.42, [['Quando?', 'Em que momento as correções se perderam? Que carta prova?', C.accent1], ['Sabia?', 'Na sexta, o Sandro sabia que estava apagando alguma coisa?', C.accent2], ['Quem fez esse papel?', 'Na atividade do arquivo do time, quem foi o Sandro?', C.accent3]], { tam: 20, tamT: 21, wT: 3.4 });
  destaqueFinal(s, 'Com outra pessoa no lugar, seria diferente?', 5.9, 0.95, 24);
  s.addNotes('5 min. 1: na sexta, 17h38, carta E. 2: não. Carta A: ele diz só que tem o programa no pendrive; carta D: "eu só mudei o título". 3: a pessoa 3, que copiou por último. A pergunta final é a do dia inteiro.');

  // ===== E4 (22 a 28)
  const LI = 'O que a linha deixou de ver';
  pres.addSection({ title: LI });
  s = novo('ESCURO', LI);
  secao(s, 'O que a linha deixou de ver', 'Dois programas, o mesmo arquivo de leituras', 'FaIndustry', 'E4, 30 min com os slides 22 a 28: três tipos de problema (2), Parte A (7), Parte B (6), Parte C (12), Parte D (3).');

  aberturaAtividade(LI, { n: 3, titulo: 'O que a linha deixou de ver', formato: 'AT03 · individual, no Visual Studio e no Terminal · 28 min', icone: 'FaLaptopCode',
    ensinado: ['Um programa sem erro pode estar errado', 'Comparar dois arquivos com o Git', 'Corrigir uma coisa de cada vez'],
    ferramenta: ['Visual Studio', 'Terminal: git diff --no-index', 'Os dois projetos do Painel de Alertas'],
    esperado: ['O número de alertas de cada versão', 'As linhas diferentes', 'O painel certo, com o título novo'],
    conduzir: 'As duas versões (7 min); a comparação (6); uma correção por vez, com palpite (12); conversa (3).',
    notas: 'Números: na linha, 1 alerta; de quinta, 10. Correções na ordem limite, prensa, última linha: 1, 6, 9, 10. Quatro linhas diferentes; o título não é correção. Guia do Git, seção 29. Gabarito, seção 3. Quem termina antes faz a AT06.' });

  s = novo('CONTEUDO', LI);
  s.addText('Quem avisa que o programa está errado?', { placeholder: 'title' });
  tabela(s, [['O problema', 'Quem avisa?', 'Exemplo'], ['Não compila', 'O Visual Studio, antes de executar', 'Falta um ;'], ['Para no meio', 'O programa, com uma mensagem', 'Uma letra no lugar do número'], ['Executa e mostra o resultado errado', 'Ninguém', 'A conta usa o limite do mês passado']], 0.6, 1.55, 12.1, [4.4, 4.2, 3.5], { tam: 20, rowH: 0.82, negritoCol0: true, destaque: [3] });
  destaqueFinal(s, 'Para achar o terceiro, só um teste em que você já sabe a resposta.', 5.45, 1.1, 24);
  s.addNotes('2 min. "Qual destes ninguém avisa?" O terceiro. O painel da fábrica é o terceiro caso: abriu, com o título novo, e parecia funcionar. Material Teórico, seção 5.');

  s = novo('CONTEUDO', LI);
  s.addText('O Git compara dois arquivos quaisquer', { placeholder: 'title' });
  txt(s, 'git diff --no-index lista_antes.txt lista_depois.txt', { x: 0.6, y: 1.35, w: 12.1, h: 0.5, fontFace: 'Courier New', fontSize: 20, bold: true, color: C.accent1, valign: 'middle' });
  diffTela(s, saida(EXEMPLO), 0.6, 2.0, 7.4, 3.5, 16.5);
  tresCartoes(s, 8.3, 4.4, 2.0, 1.2, 1.05, [['Sinal de menos', 'Só no primeiro', 'FaTimes', C.accent4], ['Sinal de mais', 'Só no segundo', 'FaCheck', C.accent3], ['Sem sinal', 'Igual nos dois', 'FaCopy', C.accent5]], 17);
  destaqueFinal(s, 'Uma linha mudada aparece duas vezes: como era e como ficou.', 5.8, 0.95, 22);
  s.addNotes('Parte do tempo da Parte B. O exemplo é a lista do churrasco, para ninguém copiar a resposta. Três teclas: Tab completa o nome do arquivo, barra de espaço desce a tela, q sai. Saída da execução real. Guia do Git, seção 29.');

  s = novo('ATIVIDADE', LI);
  s.addText('As duas versões, lado a lado', { placeholder: 'title' });
  [['AT03_Painel_NaLinha', 'O que estava na linha, de sábado a quarta', C.accent4], ['AT03_Painel_DeQuinta', 'A cópia que a TI encontrou', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.45, 5.95, 1.95, { line: b[2] });
    circuloIcone(s, i ? 'FaHistory' : 'FaIndustry', x + 0.25, 1.95, 0.95, b[2]);
    txt(s, [{ text: b[0], options: { bold: true, fontSize: 20, color: b[2], breakLine: true } }, { text: b[1], options: { fontSize: 18, breakLine: true } }, { text: 'Alertas: ______', options: { fontSize: 20, bold: true } }], { x: x + 1.45, y: 1.45, w: 4.35, h: 1.95, valign: 'middle', paraSpaceAfter: 5 });
  });
  passos(s, ['Execute as duas versões e anote o número de alertas', 'No Terminal, em LOG\\Aula17, compare os dois Program.cs com o git diff --no-index', 'Conte as linhas diferentes. Qual delas não é correção da semana?'], 0.6, 3.65, 12.1, 0.72, 0.84, 18.5);
  destaqueFinal(s, 'Apareceu alguma mensagem de erro?', 6.25, 0.65, 21);
  s.addNotes('Parte A, 7 min; Parte B, 6 min. Na linha: 1 alerta (quarta, P-07, 81,5). De quinta: 10. A P-07 passou de 70 no sábado (72,5). Nenhuma mensagem de erro. Diferenças: o limite, o título, o for e o if. O título foi pedido da supervisão. Quem ficar preso na tela aperta q.');

  s = novo('ATIVIDADE', LI);
  s.addText('Uma correção de cada vez', { placeholder: 'title' });
  tabela(s, [['Correção', 'Meu palpite', 'O que apareceu'], ['Nenhuma', '—', ''], ['1. O limite do alerta', '', ''], ['2. A prensa nova', '', ''], ['3. A última linha do arquivo', '', '']], 0.6, 1.5, 7.6, [3.8, 1.8, 2.0], { tam: 19, rowH: 0.74, negritoCol0: true });
  ['Palpite', 'Corrige', 'Executa', 'Anota'].forEach((t, i) => {
    cartao(s, 8.6, 1.5 + i * 0.98, 4.1, 0.82);
    selo(s, i + 1, 8.8, 1.6 + i * 0.98, 0.62, C.accent1);
    txt(s, t, { x: 9.7, y: 1.5 + i * 0.98, w: 2.8, h: 0.82, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  });
  destaqueFinal(s, 'Não copie o arquivo de quinta por cima. Por quê?', 5.75, 0.95, 23);
  s.addNotes('12 min. Respostas: 1, 6, 9, 10. Quem corrige a prensa primeiro vê 1 de novo: a P-09 só passa de 80 na última linha, que ainda não é lida. Quem copiar o arquivo de quinta por cima perde o título: é o caso acontecendo na sala. Pare a turma por um minuto e use.');

  s = novo('ATIVIDADE', LI);
  s.addText('Pense como a equipe', { placeholder: 'title' });
  linhas(s, 1.55, 1.25, 1.5, [['Qual correção fez mais falta?', 'Olhe a sua tabela', C.accent1], ['E sem a cópia de quinta?', 'Como a equipe descobriria o que faltava?', C.accent2]], { tam: 21, tamT: 22, wT: 5.0 });
  cartao(s, 0.6, 4.75, 12.1, 1.75, { line: C.accent3 });
  circuloIcone(s, 'FaTv', 0.9, 5.15, 0.95, C.accent3);
  txt(s, [{ text: 'Terminou antes? Atividade 6', options: { bold: true, fontSize: 20, color: C.accent3, breakLine: true } }, { text: 'Faça o painel dizer o limite que está usando e quantas leituras conferiu. A operadora teria estranhado no sábado.', options: { fontSize: 18 } }], { x: 2.15, y: 4.75, w: 10.3, h: 1.75, valign: 'middle', paraSpaceAfter: 4 });
  s.addNotes('3 min. 1: a do limite, de 1 para 6. 2: resposta aberta: perguntando a cada um, lendo o e-mail, o bilhete e o livro, refazendo de memória. Com um repositório, git log e git diff mostram tudo. AT06: a última linha fica "Limite do alerta: 70 °C. Leituras conferidas: 15 de 15."; na versão da linha, seria 80 °C e 10 de 15.');

  // ===== Intervalo (29)
  s = novo('ESCURO', LI);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta: por que aconteceu?', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('15 min, não letivos. Deixe um Quadro de análise em cada mesa.');

  // ===== E5 (30 a 37)
  const PQ = 'Por que aconteceu';
  pres.addSection({ title: PQ });
  s = novo('ESCURO', PQ);
  secao(s, 'Por que aconteceu', 'O que falhou, e não quem falhou', 'FaComments', 'E5, 35 min com os slides 30 a 37: exemplo (3), Parte A (9), Parte B (8), as três medidas (3), Parte C (8), três opiniões (4).');

  aberturaAtividade(PQ, { n: 4, titulo: 'Por que aconteceu, e a solução da empresa', formato: 'AT04 · em trios, no Quadro; Parte B individual · 28 min', icone: 'FaClipboardList',
    ensinado: ['Causa técnica e causa de comportamento', 'Dizer o fato e fazer um pedido', 'Julgar uma solução com argumento'],
    ferramenta: ['Quadro de análise, partes 1 a 3', 'As cartas e o texto do caso', 'Caderno, AT04, Parte B'],
    esperado: ['Causas sem o nome de ninguém', 'A pista ao lado de cada causa', 'Uma posição, com um fato do caso'],
    conduzir: 'Causas (9 min); mensagens, em silêncio (8); a solução (11). Pergunte sempre: que pista prova isso?',
    notas: 'LOG-CS03, Demonstrar inteligência emocional (PC p. 30): primeira observação, sem nível. Um Quadro preenchido de exemplo está no Gabarito, seção 4. Não use brigas reais da turma como exemplo.' });

  s = novo('CONTEUDO', PQ);
  s.addText('Duas perguntas para achar as causas', { placeholder: 'title' });
  [['Causa técnica', 'O que, no jeito de guardar e testar, deixou isso acontecer?', 'O endereço da quadra estava em três mensagens diferentes', 'FaCogs', C.accent1], ['Causa de comportamento', 'O que as pessoas fizeram, ou deixaram de combinar?', 'Quem mudou a quadra não avisou o goleiro', 'FaUsers', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 3.95, { line: b[4] });
    circuloIcone(s, b[3], x + 0.3, 1.75, 0.9, b[4]);
    txt(s, b[0], { x: x + 1.4, y: 1.75, w: 4.4, h: 0.9, fontSize: 23, bold: true, color: b[4], valign: 'middle' });
    txt(s, b[1], { x: x + 0.3, y: 2.85, w: 5.4, h: 0.95, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, [{ text: 'No time: ', options: { bold: true } }, { text: b[2] }], { x: x + 0.3, y: 3.95, w: 5.4, h: 1.3, fontSize: 19, valign: 'top' });
  });
  destaqueFinal(s, 'Que pista prova isso?', 5.75, 0.95, 26);
  s.addNotes('Exemplo: o time que chegou na quadra errada (Material Teórico, seção 7). Deixe este slide na tela durante a Parte A (9 min): três causas técnicas e duas de comportamento, com a letra da pista. Respostas possíveis no Gabarito, seção 4.');

  s = novo('CONTEUDO', PQ);
  s.addText('“Foi o Leo” não é uma causa', { placeholder: 'title' });
  tresAoLado(s, 1.6, 2.2, [['Tire o Leo', 'Outra pessoa entra no time', 'FaUserFriends', C.accent1], ['O endereço', 'Continua em três mensagens', 'FaMapMarkerAlt', C.accent4], ['No outro sábado', 'Alguém vai à quadra errada', 'FaRedo', C.accent2]], 19);
  cartao(s, 0.6, 4.25, 12.1, 1.75, { fill: LAR, sombra: false });
  txt(s, 'O que precisaria ser diferente para isso não acontecer, mesmo com outra pessoa?', { x: 0.9, y: 4.25, w: 11.5, h: 1.75, fontSize: 28, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  s.addNotes('1 min. É a frase do dia: escreva no quadro. Causa "falta de atenção"? Pergunte: "o que ajudaria uma pessoa sem atenção a não errar?".');

  s = novo('CONTEUDO', PQ);
  s.addText('De acusação para fato', { placeholder: 'title' });
  balao(s, '“Você nunca marca ninguém!”', 0.6, 1.5, 7.4, 1.0, 'FBE3E1', 24);
  balao(s, '“No segundo gol, o ala ficou livre. Quem marca o lado direito agora?”', 2.6, 2.8, 10.1, 1.0, 'E1F1E7', 22);
  [['O fato', 'O que aconteceu, sem adjetivo para a pessoa', 'FaSearch', C.accent1], ['O pedido', 'Algo que dá para fazer agora', 'FaHandPointUp', C.accent3]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.15, 5.95, 1.35, { line: b[3] });
    circuloIcone(s, b[2], x + 0.25, 4.38, 0.9, b[3]);
    txt(s, [{ text: b[0], options: { bold: true, fontSize: 21, color: b[3], breakLine: true } }, { text: b[1], options: { fontSize: 18 } }], { x: x + 1.4, y: 4.15, w: 4.4, h: 1.35, valign: 'middle' });
  });
  destaqueFinal(s, 'Agora você: três mensagens do caso, em silêncio. Depois, troque com um colega.', 5.85, 0.95, 21);
  s.addNotes('Parte B, 8 min: 5 para escrever, 3 para trocar. Mensagens no caderno. Exemplos de reescrita no Gabarito, seção 4. Leia uma boa reescrita em voz alta, só se a pessoa deixar. Cuidado com a acusação disfarçada: "o fato é que você não presta atenção".');

  s = novo('CONTEUDO', PQ);
  s.addText('O que a empresa passou a fazer', { placeholder: 'title' });
  await imagem(s, AI('solucao_adotada.png'), 0.7, 1.35, 11.9, 4.1, 'A linha principal é a versão que a fábrica usa. A mudança é feita à parte, numa branch. Outra pessoa lê e aprova no pull request, e só então a mudança entra', { moldura: false });
  tresAoLado(s, 5.55, 1.2, [['1. Repositório', 'Um lugar só', 'FaCloud', C.accent1], ['2. Branch', 'A mudança à parte', 'FaCodeBranch', C.accent2], ['3. Pull request', 'Outra pessoa revisa', 'FaUserCheck', C.accent3]], 16);
  s.addNotes('3 min. Siga o desenho com o dedo. Branch e pull request são só apresentados hoje; a turma usa na Aula 18. Material Teórico, seção 9.');

  s = novo('ATIVIDADE', PQ);
  s.addText('Concordar não basta: por quê?', { placeholder: 'title' });
  tabela(s, [['Só opinião', 'Argumento: um motivo com um fato do caso'], ['“Achei exagero.”', '“São três pessoas, e a aprovação demorou dois dias no primeiro mês.”'], ['“É muito bom.”', '“A revisão achou o 700 antes de ele chegar à linha.”']], 0.6, 1.5, 12.1, [3.6, 8.5], { tam: 20, rowH: 0.82 });
  passos(s, ['Para cada medida: que causa resolve? O que custa ou complica?', 'O trio concorda? Se discordarem, escrevam os dois argumentos', 'Outra solução possível, e o que ela não resolve'], 0.6, 4.2, 12.1, 0.72, 0.84, 19);
  s.addNotes('Parte C, 8 min, no Quadro, parte 3. No estudo de caso, a solução é apresentada, e o aluno concorda, discorda ou propõe outra com argumentos técnicos (MSEP p. 116-117). Se todos concordarem, defenda o contrário: "um pendrive na gaveta resolvia".');

  s = novo('CONTEUDO', PQ);
  s.addText('O que ainda se discute na empresa', { placeholder: 'title' });
  balao(s, '“Somos só três. Precisamos de tudo isso?”', 0.6, 1.5, 8.6, 1.05, 'E3ECF8', 23);
  balao(s, '“Um pendrive só, guardado na gaveta, resolvia.”', 2.3, 2.8, 8.9, 1.05, 'FFF2C9', 23);
  balao(s, '“E quando a mudança é urgente?”', 4.0, 4.1, 8.7, 1.05, 'E1F1E7', 23);
  destaqueFinal(s, 'Uma opinião a favor, uma contra e uma alternativa. Sempre com um fato do caso.', 5.6, 1.05, 21);
  s.addNotes('4 min. Três trios falam, um minuto cada. Não feche a discussão: não há resposta única. Para "somos só três": o caso aconteceu com três pessoas. Para o pendrive: continua sem histórico, e duas pessoas não trabalham ao mesmo tempo. Para a urgência: o acordo do terceiro mês.');

  // ===== E6 (38 a 47)
  const SE = 'Que serviço usar?';
  pres.addSection({ title: SE });
  s = novo('ESCURO', SE);
  secao(s, 'Que serviço usar?', 'O caso não conta. A decisão é de vocês', 'FaCloud', 'E6, 50 min com os slides 38 a 47: exemplo (7), ficha (16), ensinar o trio (12), recomendar (15).');

  aberturaAtividade(SE, { n: 5, titulo: 'Desafio: que serviço esta empresa deve usar?', formato: 'AT05 · em trios, no navegador e no Quadro · 43 min e a visita', icone: 'FaGlobe',
    ensinado: ['Pesquisar na página do próprio serviço', 'Comparar com critérios', 'Recomendar para um cenário'],
    ferramenta: ['Navegador, sem conta', 'Links_da_Pesquisa', 'Quadro, partes 4 a 6, e a carta do cenário'],
    esperado: ['Três serviços, três critérios', 'Título, endereço e data', 'A recomendação e o que se perde'],
    conduzir: 'Uma pessoa, um serviço (16 min); cada um ensina o seu (12); a carta do cenário e a decisão (15).',
    notas: 'Prepara o LOG-SA4-CR03: comparar os três serviços em pelo menos três critérios e citar as fontes. As cartas do cenário só saem na Parte C. Dados e fontes de 24/12/2026 no Gabarito, seção 5: confira na véspera. AT07 para quem travar na página. Sem internet: Ficha de Reserva.' });

  s = novo('CONTEUDO', SE);
  s.addText('O mesmo Git, três serviços', { placeholder: 'title' });
  await imagem(s, AI('mesmo_git_tres_servicos.png'), 0.9, 1.35, 11.5, 4.25, 'O Git é o programa no computador. GitHub, Bitbucket e Azure Repos são três casas para o repositório, com as mesmas perguntas', { moldura: false });
  destaqueFinal(s, 'add, commit, push e clone são iguais nos três. O que muda é o que vem em volta.', 5.85, 0.95, 21);
  s.addNotes('2 min. Conhecimentos 7.1 a 7.1.3 (PC p. 30). O PC escreve "BitBucket" e "Azure Repository"; os nomes de hoje são Bitbucket e Azure Repos.');

  s = novo('CONTEUDO', SE);
  s.addText('Onde o time vai treinar?', { placeholder: 'title' });
  tabela(s, [['Critério', 'Quadra do bairro', 'Ginásio municipal', 'Quadra da escola'], ['Quanto custa?', 'Nada', 'R$ 40 por hora', 'Nada'], ['Tem luz às 19h?', 'Não', 'Sim', 'Sim'], ['Cabem 12 pessoas?', 'Sim', 'Sim', 'Sim']], 0.6, 1.4, 12.1, [3.1, 3.0, 3.0, 3.0], { tam: 19, rowH: 0.6, negritoCol0: true });
  [['O que decide', 'Luz às 19h e custo zero', C.accent1], ['Recomendamos', 'A quadra da escola', C.accent3], ['O que se perde', 'Ela fecha aos sábados', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 4.1, 3.85, 1.35, { line: b[2] });
    txt(s, [{ text: b[0], options: { bold: true, fontSize: 19, color: b[2], breakLine: true } }, { text: b[1], options: { fontSize: 19 } }], { x: x + 0.25, y: 4.1, w: 3.4, h: 1.35, valign: 'middle' });
  });
  destaqueFinal(s, 'E se o time tiver patrocínio e jogar aos sábados?', 5.8, 0.95, 24);
  s.addNotes('3 min. O exemplo resolvido da comparação (Material Teórico, seção 11). A tabela é a mesma; o cenário muda a resposta: com patrocínio e jogos aos sábados, o ginásio passa a ser a melhor. "Qual é o melhor?" não tem resposta; "melhor para quê?" tem.');

  s = novo('CONTEUDO', SE);
  s.addText('As regras da pesquisa', { placeholder: 'title' });
  tresCartoes(s, 0.6, 12.1, 1.5, 1.3, 1.12, [['Só vale página do próprio serviço', 'O buscador ou o assistente de IA ajuda a achar. A resposta é a que está na página', 'FaGlobe', C.accent1], ['Escreva com as suas palavras', 'Número, copie como está', 'FaPencilAlt', C.accent3], ['Anote título, endereço e data', 'Preço e plano mudam', 'FaCalendarCheck', C.accent2]], 19);
  destaqueFinal(s, 'Não achou? Ctrl + F e uma palavra. Não está lá? Escreva: a página não informa.', 5.6, 1.05, 21);
  s.addNotes('2 min. Aviso de cookies: Rejeitar todos. Se o site pedir para criar conta, é a página errada: volte ao endereço da lista. Página em inglês: ache o título primeiro e depois botão direito, Traduzir para português.');

  s = novo('ATIVIDADE', SE);
  s.addText('Onde procurar a pergunta 1', { placeholder: 'title' });
  await imagem(s, AI('onde_procurar.png'), 0.6, 1.45, 12.1, 3.6, 'O título do trecho em cada página: GitHub Free para contas pessoais; Free, nos preços do Bitbucket; Posso usar o Azure DevOps gratuitamente?', { moldura: false });
  tresAoLado(s, 5.2, 1.1, [['GitHub', 'Planos do GitHub', 'FaGlobe', C.accent1], ['Bitbucket', 'Precificação', 'FaGlobe', C.accent2], ['Azure Repos', 'Perguntas sobre cobrança', 'FaGlobe', C.accent3]], 15);
  destaqueFinal(s, 'Os endereços estão em Links_da_Pesquisa, para clicar.', 6.45, 0.5, 17);
  s.addNotes('Recortes reais das páginas em 24/12/2026, com a resposta coberta. Se a página mudou, procure o título. As respostas estão no Gabarito, seção 5.');

  s = novo('ATIVIDADE', SE);
  s.addText('A ficha do meu serviço', { placeholder: 'title' });
  linhas(s, 1.5, 0.95, 1.1, [['Pessoas', 'Quantas podem trabalhar de graça num repositório privado?', C.accent1], ['Revisão', 'Como se chama o pedido? O que quem revisa pode fazer?', C.accent3], ['Combina com', 'Que outras ferramentas trabalham junto?', C.accent2], ['Fonte', 'Título da página, endereço e data', C.accent5]], { tam: 20, tamT: 21, wT: 2.6 });
  destaqueFinal(s, 'Uma pessoa, um serviço. 16 minutos.', 6.05, 0.75, 22);
  s.addNotes('Parte A, 16 min, individual, no caderno. Bitbucket para quem lê inglês com mais facilidade. Aos 5 min, veja quem ainda não achou a pergunta 1: indique a AT07.');

  s = novo('ATIVIDADE', SE);
  s.addText('Ensine o seu serviço', { placeholder: 'title' });
  passos(s, ['Dois minutos para cada um, sem ler a ficha inteira', 'Os outros perguntam: “Onde está isso na página?”', 'O trio preenche a comparação: parte 4 do Quadro', 'O trio preenche as fontes: parte 6 do Quadro'], 0.6, 1.5, 7.6, 0.98, 1.14, 18.5);
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'quadro_de_analise.png'), 8.5, 1.5, 4.2, 4.4, 'As duas páginas do Quadro de análise do caso');
  destaqueFinal(s, 'Quem não pesquisou o serviço é quem escreve a coluna dele.', 6.2, 0.65, 20);
  s.addNotes('Parte B, 12 min: 6 de fala e 6 de escrita. Marque os 2 minutos em voz alta. Trocar quem escreve garante que o outro entendeu.');

  s = novo('ATIVIDADE', SE);
  s.addText('A carta do cenário', { placeholder: 'title' });
  await imagem(s, path.join(AULA, 'Atividades', 'img', 'cartas_cenarios.png'), 0.6, 1.4, 12.1, 3.75, 'As três cartas: a equipe vai crescer, as tarefas já estão no Jira e a revisão é obrigatória', { moldura: false });
  tresAoLado(s, 5.3, 1.1, [['Carta 1', 'Cabem sete pessoas?', 'FaUsers', C.accent1], ['Carta 2', 'E a ligação com o Jira?', 'FaLink', C.accent2], ['Carta 3', 'O site impede?', 'FaLock', C.accent3]], 16);
  destaqueFinal(s, 'Este é o critério do grupo: a última linha da comparação.', 6.52, 0.45, 16);
  s.addNotes('Entregue uma carta por trio só agora, alternando 1, 2 e 3. A 3 é a mais difícil: usa mais três páginas, uma por pessoa. Os dados favorecem: carta 1, GitHub; carta 2, Bitbucket; carta 3, Azure Repos, com a ressalva de confirmar se a política é gratuita. Outra resposta vale, com argumento e fonte.');

  s = novo('ATIVIDADE', SE);
  s.addText('A recomendação em quatro frases', { placeholder: 'title' });
  linhas(s, 1.5, 0.95, 1.1, [['O cenário exige', '“A empresa precisa de...”', C.accent1], ['Recomendamos', '“Recomendamos o...”', C.accent3], ['Porque', '“Segundo a página..., ...”', C.accent3], ['O que se perde', '“Com essa escolha, a empresa não terá...”', C.accent2]], { tam: 21, tamT: 21, wT: 3.4 });
  destaqueFinal(s, 'Toda escolha perde alguma coisa. Qual é a de vocês?', 6.05, 0.75, 22);
  s.addNotes('Parte C, 15 min com a carta, na parte 5 do Quadro. Dois argumentos, e pelo menos um com um dado da pesquisa. Estas quatro frases viram o parecer da Aula 20 (LOG-SA4-CR03). Uma recomendação completa está no Gabarito, seção 5.');

  // ===== E7 (48 a 50)
  const VI = 'A visita aos quadros';
  pres.addSection({ title: VI });
  s = novo('ATIVIDADE', VI);
  s.addText('A visita aos quadros', { placeholder: 'title' });
  emLinha(s, 1.55, 3.7, [['Prenda o Quadro', 'Na parede ou na mesa, com a parte 7 à mostra', 'FaImage', C.accent1], ['Primeira visita', '5 minutos, de preferência com outra carta', 'FaRoute', C.accent3], ['Segunda visita', '5 minutos, em outro quadro', 'FaRoute', C.accent3], ['De volta', '6 minutos: leiam os comentários e respondam a uma pergunta', 'FaHome', C.accent2]], { tam: 18, tamT: 20 });
  destaqueFinal(s, 'Em cada quadro: um argumento forte e uma pergunta.', 5.6, 1.05, 25);
  s.addNotes('E7, 20 min com os slides 48 a 50: preparo (2), visita (16), fechamento (2). Compartilhar os resultados do caso com os colegas (MSEP p. 116-117). Quem tem dificuldade para andar fica, e os quadros vão até a mesa.');

  s = novo('ATIVIDADE', VI);
  s.addText('Um comentário que ajuda', { placeholder: 'title' });
  tabela(s, [['Não ajuda', 'Ajuda'], ['“Ficou bom.”', '“O argumento do custo tem a fonte ao lado. Dá para conferir.”'], ['“Vocês erraram.”', '“A carta fala de sete pessoas. Onde isso entra na recomendação?”']], 0.6, 1.5, 12.1, [3.4, 8.7], { tam: 21, rowH: 0.95 });
  tresAoLado(s, 4.65, 1.4, [['O texto', 'Fale do que está escrito', 'FaFileAlt', C.accent1], ['O lugar', 'Diga em que parte', 'FaMapMarkerAlt', C.accent3], ['A pergunta', 'Que dê para responder', 'FaQuestion', C.accent2]], 18);
  destaqueFinal(s, 'É o mesmo cuidado que você vai ter na revisão de código da próxima aula.', 6.3, 0.65, 19);
  s.addNotes('Deixe este slide na tela durante a visita. Observe a LOG-CS03, sem nível: comentário sobre o que está escrito; receber a pergunta sem se defender. Fique perto de quem costuma ser irônico.');

  s = novo('CONTEUDO', VI);
  s.addText('Respostas diferentes: alguém errou?', { placeholder: 'title' });
  tresAoLado(s, 1.7, 2.3, [['A mesma tabela', 'Os dados dos três serviços são iguais para todos', 'FaTable', C.accent1], ['Outro cenário', 'O que decide é diferente em cada carta', 'FaIdCard', C.accent2], ['Outra resposta', 'Certa, se responde ao que a carta exige', 'FaCheck', C.accent3]], 18);
  cartao(s, 0.6, 4.45, 12.1, 1.7, { fill: LAR, sombra: false });
  txt(s, '“Qual é o melhor?” não tem resposta. “Melhor para quê?” tem.', { x: 0.9, y: 4.45, w: 11.5, h: 1.7, fontSize: 28, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  s.addNotes('2 min. Peça a dois trios com cartas diferentes que digam a recomendação e a exigência que decidiu. Recolha os Quadros no fim: eles voltam na Aula 18 e viram o parecer na Aula 20.');

  // ===== E8 (51 a 53)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Complete com o que você viu hoje', { placeholder: 'title' });
  linhas(s, 1.55, 1.2, 1.42, [['Copiar por cima', '“Quem copia por último...”', C.accent4], ['O painel sem erro', '“Um programa que abre pode...”', C.accent1], ['A causa', '“Em vez de perguntar quem foi, eu pergunto...”', C.accent3]], { tam: 21, tamT: 21, wT: 3.4 });
  destaqueFinal(s, 'O que você vai fazer diferente no próximo trabalho em grupo?', 5.9, 0.95, 22);
  s.addNotes('E8, 10 min com os slides 51 a 53. 3 min aqui. Esperado: apaga o que os outros fizeram, sem aviso; pode estar errado, e só uma resposta conhecida mostra; o que precisaria ser diferente, mesmo com outra pessoa.');

  s = novo('ATIVIDADE', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  ['Por que copiar por cima apaga o trabalho dos outros', 'Comparar dois arquivos com o git diff', 'Separar causa técnica de causa de comportamento', 'Uma diferença entre os três serviços, com a fonte', 'Falar de um erro sem acusar a pessoa'].forEach((t, i) => {
    const y = 1.45 + i * 0.8;
    cartao(s, 0.6, y, 9.4, 0.68);
    selo(s, i + 1, 0.75, y + 0.09, 0.5, C.accent1);
    txt(s, t, { x: 1.5, y, w: 8.3, h: 0.68, fontSize: 19, valign: 'middle' });
  });
  [['Sei sozinho', C.accent3], ['Sei com ajuda', 'B78900'], ['Ainda não sei', C.accent4]].forEach((b, i) => {
    s.addShape(pres.shapes.OVAL, { x: 10.4, y: 1.5 + i * 1.3, w: 0.95, h: 0.95, fill: { color: b[1] }, line: { type: 'none' }, objectName: 'Luz: ' + b[0] });
    txt(s, b[0], { x: 11.5, y: 1.5 + i * 1.3, w: 1.35, h: 0.95, fontSize: 16, bold: true, valign: 'middle' });
  });
  destaqueFinal(s, 'Embaixo, escreva o seu usuário do GitHub. Só o usuário: nunca a senha.', 5.75, 0.95, 21);
  s.addNotes('4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha com os Quadros. O usuário do GitHub é para os convites da Aula 18: confira letra por letra.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: a sua mudança, com revisão', { placeholder: 'title' });
  s.addText('Um repositório para o trio. Cada um faz uma mudança numa branch e pede para juntar. Outra pessoa revisa.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCodeBranch', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Traga a sua conta do GitHub abrindo, e guarde a pasta LOG inteira.', { x: 0.8, y: 5.65, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('3 min. Aula 18 (plano de ensino, linha LOG-A018): branches e pull requests com revisão de código. Volte à pergunta da demonstração: "como o computador 2 consegue enviar?". É por aí que a próxima aula começa.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
