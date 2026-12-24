// Gera a apresentação da Aula 15 de LOG (LOG-A015): Aula_015/Apresentacao.pptx
// Uso: node slides_log_a015.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código, telas e respostas do Git lidos das execuções reais (codigo_a015.py,
// publicar_a015.py e demonstracao_a015.py, 24/12/2026); páginas do GitHub: capturas reais do repositório privado de teste (telas_a015.py).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_015');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a015_slides');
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
pres.title = 'LOG — Aula 15: publicando no GitHub';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A015';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 15 — Publicando no GitHub · Metalúrgica Horizonte, pessoas e dados são fictícios';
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

// ---------- Aula 15: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a015', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a015_telas', n);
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
const DEMO = JSON.parse(fs.readFileSync(path.join(__dirname, 'dados', 'a015_demonstracao.json'), 'utf8'));   // respostas reais da demonstração
const GH = JSON.parse(fs.readFileSync(path.join(__dirname, 'dados', 'a015_github.json'), 'utf8'));            // respostas reais do GitHub
const saidaDe = (passos, comeco, qual = 0) => passos.filter((p) => p.comando.startsWith(comeco))[qual].saida.replace(/\t/g, '        ').replace(/\s+$/, '').split('\n');

// Quatro ou cinco cartões lado a lado, com ícone em cima.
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

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Abertura (1 a 7)
  const AB = 'Abertura';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 15', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O projeto vai para a nuvem', { placeholder: 'title' });
  s.addText('Publicar no GitHub e escrever a página que explica o programa', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Ligar', 'Enviar', 'Explicar'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 18, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, 15 min com os slides 1 a 7. Aula no mesmo molde das anteriores: papel, jogo, treino com um projeto pequeno e, depois, o Monitor. É a primeira parte da Etapa 4 da SA3. As respostas das atividades e o README pronto do Monitor ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', AB);
  s.addText('O que o semáforo da Aula 14 mostrou', { placeholder: 'title' });
  tabela(s, [['A frase', 'Para lembrar'], ['1. Gravar as linhas de um vetor', 'Monte o vetor inteiro. O File.WriteAllLines grava por cima'], ['2. Escrever um método', 'Recebe entre os parênteses. Devolve com o return'], ['3. Nome ruim e número mágico', 'O nome diz o que é. O número que se repete vira constante'], ['4. O texto vira número?', 'O TryParse responde sim ou não. No não, a variável fica com 0'], ['5. O Monitor grava o relatório', 'Opção 4: a tabela na tela e o relatorio_turno.txt']],
    0.6, 1.5, 12.1, [4.6, 7.5], { tam: 20, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'Vamos rever a frase que teve mais vermelhos.', 5.85, 0.95, 22);
  s.addNotes('E1, 5 min com a devolutiva. Devolva as folhas da Etapa 3 do portfólio: dois minutos de leitura em silêncio. Depois, reveja só a frase com mais vermelhos. A frase 4 volta hoje: o 0 que o TryParse deixa é o assunto da AT04. Não reveja as cinco.');

  s = novo('CONTEUDO', AB);
  s.addText('Onde estamos no projeto', { placeholder: 'title' });
  [['Etapa 1', 'Menu e leituras com recusa', 'Aula 10'], ['Etapa 2', 'Vetor e tabela das prensas', 'Aula 12'], ['Etapa 3', 'Arquivo e relatório', 'Aula 14'], ['Etapa 4', 'Código limpo, README e publicação', 'Aulas 15 e 16']].forEach((b, i) => {
    const x = 0.6 + i * 3.08, cor = i === 3 ? C.accent2 : C.accent3;
    cartao(s, x, 1.6, 2.86, 3.5, { line: cor });
    circuloIcone(s, i === 3 ? 'FaCloudUploadAlt' : 'FaCheck', x + 0.98, 1.85, 0.9, cor);
    txt(s, b[0], { x: x + 0.15, y: 2.9, w: 2.56, h: 0.5, fontSize: 24, bold: true, color: cor, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.15, y: 3.45, w: 2.56, h: 0.95, fontSize: 18, align: 'center' });
    txt(s, b[2], { x: x + 0.15, y: 4.5, w: 2.56, h: 0.4, fontSize: 15, color: C.accent5, align: 'center', valign: 'middle' });
  });
  destaqueFinal(s, [{ text: 'Hoje: ', options: { bold: true, color: C.accent2 } }, { text: 'o código termina de ficar limpo, ganha um README e vai para o GitHub. Na Aula 16, cada um apresenta o seu.' }], 5.5, 1.1, 20);
  s.addNotes('E1, 1 min. As etapas são as da SA3 (LOG-SA3). Pergunte: a sua folha tem as três primeiras etapas? Quem tem um ajuste da Etapa 3 mostra na Parte A do desafio.');

  s = novo('CONTEUDO', AB);
  s.addText('Se este computador quebrar hoje, onde está o seu projeto?', { placeholder: 'title' });
  tresAoLado(s, 1.65, 1.5, [['No pendrive?', 'De que dia é a cópia?', 'FaUsb', C.accent5], ['No e-mail?', 'Qual dos cinco anexos?', 'FaEnvelope', C.accent5], ['Só aqui?', 'Então ele foi junto.', 'FaDesktop', C.accent4]], 18);
  cartao(s, 0.6, 3.5, 12.1, 1.75, { fill: LAR, sombra: false });
  circuloIcone(s, 'FaHistory', 0.95, 3.82, 1.1, C.accent2);
  txt(s, 'E o histórico? Todos os commits, da Aula 9 até hoje.', { x: 2.35, y: 3.5, w: 10.0, h: 1.75, fontSize: 26, bold: true, color: C.text2, valign: 'middle' });
  destaqueFinal(s, 'Hoje o projeto passa a estar em dois lugares, com o histórico inteiro.', 5.6, 1.1, 24);
  s.addNotes('E1, 2 min. Deixe a turma responder antes de comentar. Pergunte também: se você precisar mostrar o projeto para alguém amanhã, o que você manda? O histórico está na pasta escondida .git: quem copia só o Program.cs perde tudo o que veio antes.');

  s = novo('CONTEUDO', AB);
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['O save do jogo', 'Papel, individual', '10 min', 'FaSave', C.accent3],
    ['Caça ao README', 'Cartas, em duplas', '18 min', 'FaSearch', C.accent1],
    ['O placar vai para o GitHub', 'No computador, junto', '40 min', 'FaGithub', C.accent3],
    ['Uma melhoria e mais um envio', 'No computador, junto', '30 min', 'FaSyncAlt', C.accent3],
    ['O Monitor publicado', 'Individual, com teste do colega', '65 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.7, w: 1.4, h: 0.85, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'No fim da aula, o seu Monitor tem um endereço na internet, só para quem você convidar.', 5.5, 0.95, 21);
  s.addNotes('E1. Quem terminar a AT05 antes faz a AT06 (a tela do programa no README). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. A avaliação de hoje é formativa, no portfólio, Etapa 4: a primeira conferência do CR05.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomar', '15 min', 'O semáforo e o quadro', C.accent1, 'FaRedo'],
    ['Nuvem', '25 min', 'Commit guarda, push envia', C.accent3, 'FaCloud'],
    ['Jogo', '25 min', 'A caça ao README', C.accent3, 'FaSearch'],
    ['Placar', '40 min', 'Do computador para o site', C.accent3, 'FaGithub'],
    ['Melhoria', '30 min', 'Mudar, testar, gravar e enviar', C.accent3, 'FaSyncAlt'],
    ['Monitor', '75 min', 'A Etapa 4 da SA3', C.accent2, 'FaIndustry'],
    ['Fechar', '15 min', 'O código dos outros', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 1.75;
    cartao(s, x, 1.6, 1.62, 3.6, { line: i === 5 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.46, 1.82, 0.7, b[3]);
    txt(s, b[0], { x: x + 0.05, y: 2.65, w: 1.52, h: 0.45, fontSize: 16, bold: true, color: C.text2, align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.05, y: 3.1, w: 1.52, h: 0.4, fontSize: 15, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[2], { x: x + 0.1, y: 3.6, w: 1.42, h: 1.45, fontSize: 15, align: 'center' });
  });
  chip(s, 'Intervalo de 15 min depois do placar (não conta na carga horária)', 2.7, 5.6, 7.9, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('E1 15 + E2 25 + E3 25 + E4 40 + E5 30 + E6 75 + E7 15 = 225 min letivos. O intervalo de 15 min fica entre a E4 e a E5.');

  s = novo('CONTEUDO', AB);
  s.addText('O quadro, a pasta e a conta', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.4, 3.75, [['Enviar para o GitHub', 'Escrever o README', '?'], [], ['Gravar o relatório', 'Avisar a linha com defeito', 'Commit da Etapa 3']]);
  passos(s, ['Escreva os cartões da Etapa 4, com “Pronto quando...”', 'Crie a pasta LOG\\Aula15 e copie os arquivos do .zip', 'Entre na sua conta do GitHub'], 8.3, 1.5, 4.4, 1.12, 1.31, 16);
  destaqueFinal(s, [{ text: 'A senha é só sua. ', options: { bold: true, color: C.accent2 } }, { text: 'Digite só em github.com e não mostre a ninguém. Não conseguiu entrar? Avise agora.' }], 5.6, 1.1, 20);
  s.addNotes('E1, 7 min: quadro 4, pasta e conta 3. Se o grupo travar nos cartões: Tirar as letras que param o programa; Escrever o README; Enviar para o GitHub; Preparar a apresentação. A lista com "Pronto quando" está no Guia do Docente, seção 3, E1. Anote quem não conseguiu entrar: essa pessoa usa a pasta no lugar da nuvem (Guia do Docente, seção 4). Não digite a senha do aluno. Quem não tem a Etapa 3: PontoDePartida_Aula14.');

  // ===== E2 — O save na nuvem (8 a 14)
  const NU = 'O save na nuvem';
  pres.addSection({ title: NU });
  s = novo('ESCURO', NU);
  secao(s, 'O save na nuvem', 'Trocou de console e o jogo continuou de onde parou. Onde estava o save?', 'FaCloud', 'E2, 25 min com os slides 8 a 14. Pergunte quem já trocou de celular ou de console e continuou o jogo. Quem nunca jogou pode pensar nas fotos do celular. Ponto de chegada: na nuvem, ou seja, num computador ligado à internet que não é o seu.');

  s = novo('CONTEUDO', NU);
  s.addText('O projeto também tem dois saves', { placeholder: 'title' });
  await imagem(s, AI('computador_e_nuvem.png'), 0.9, 1.35, 11.5, 4.6, 'Os três commits no computador; o git push envia para o GitHub, na nuvem, e o git clone traz uma cópia', { moldura: false });
  destaqueFinal(s, [{ text: 'Repositório local: ', options: { bold: true, color: C.accent1 } }, { text: 'o do seu computador.   ' }, { text: 'Repositório remoto: ', options: { bold: true, color: C.accent2 } }, { text: 'o do GitHub.' }], 6.05, 0.8, 21);
  s.addNotes('E2, 3 min. Siga as setas com o dedo: push leva, clone traz. Os dois lados têm o histórico inteiro, e não só o último código. Local e remoto são os nomes que a documentação usa.');

  s = novo('CONTEUDO', NU);
  s.addText('Dois nomes parecidos', { placeholder: 'title' });
  [['Git', 'É um programa', 'Fica no seu computador. Guarda os commits. Funciona sem internet.', 'FaGitAlt', C.accent1], ['GitHub', 'É um serviço', 'Fica na internet. Guarda uma cópia do repositório e mostra numa página.', 'FaGithub', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.55, 5.95, 3.75, { line: b[4] });
    circuloIcone(s, b[3], x + 0.35, 1.9, 1.35, b[4]);
    txt(s, b[0], { x: x + 2.0, y: 1.85, w: 3.7, h: 0.75, fontSize: 34, bold: true, color: b[4], valign: 'middle' });
    txt(s, b[1], { x: x + 2.0, y: 2.6, w: 3.7, h: 0.55, fontSize: 21, bold: true, valign: 'middle' });
    txt(s, b[2], { x: x + 0.4, y: 3.55, w: 5.2, h: 1.6, fontSize: 21 });
  });
  destaqueFinal(s, 'Dá para usar o Git sem o GitHub? A turma faz isso desde a Aula 5.', 5.65, 1.05, 23);
  s.addNotes('E2, 2 min. Existem outros serviços iguais ao GitHub: a Aula 17 compara alguns. O GitHub usa o Git por baixo: por isso os comandos são os mesmos.');

  s = novo('CONTEUDO', NU);
  s.addText('O commit guarda. O push envia.', { placeholder: 'title' });
  terminal(s, ['PS Exemplo_LerNivel> git log --oneline', ...saidaDe(DEMO, 'git log'), '', 'PS Exemplo_LerNivel> git status', ...saidaDe(DEMO, 'git status').slice(0, 3)], 0.6, 1.45, 8.0, 2.85, 15.5);
  cartao(s, 8.9, 1.45, 3.8, 2.85, { line: C.accent2 });
  circuloIcone(s, 'FaGithub', 9.15, 1.65, 0.85, C.accent2);
  txt(s, 'No site, antes', { x: 10.15, y: 1.65, w: 2.45, h: 0.85, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, '1 commit', { x: 9.1, y: 2.65, w: 3.4, h: 0.8, fontSize: 34, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  txt(s, 'Onde está o outro?', { x: 9.1, y: 3.5, w: 3.4, h: 0.6, fontSize: 17, italic: true, align: 'center', valign: 'middle' });
  terminal(s, ['PS Exemplo_LerNivel> git push', ...saidaDe(DEMO, 'git push')], 0.6, 4.5, 12.1, 1.15, 15.5);
  destaqueFinal(s, [{ text: 'ahead by 1 commit: ', options: { bold: true, color: C.accent2 } }, { text: 'o seu computador está 1 commit à frente. Falta o push.' }], 5.9, 0.9, 22);
  s.addNotes('E2, demonstração "Um commit sobe", 5 min (Guia do Docente, seção 3, E2). Projete a página demonstracao-da-nuvem com 1 commit. No Terminal, git log e git status; depois, git push e F5 na página: 2 commits. Clique no mais novo: verde é o que entrou, vermelho é o que saiu. Respostas reais do Git 2.51.2, com uma pasta no papel da nuvem; o endereço foi trocado. Escreva no quadro e deixe lá: o commit guarda, o push envia.');

  aberturaAtividade(NU, { n: 1, titulo: 'O save do jogo', formato: 'AT01 · individual, no papel · 10 min', icone: 'FaPencilAlt',
    ensinado: ['O que está no computador e o que está no GitHub', 'O que cada comando faz com o histórico', 'O que se perde quando o computador quebra'],
    ferramenta: ['Papel e lápis', 'Caderno, AT01', 'Sem computador'],
    esperado: ['Os commits contados, momento a momento', 'Dizer qual comando a Lia esqueceu', 'Completar os três lugares'],
    conduzir: 'Parte A, os seis momentos (5 min); Parte B, o computador novo (2); Parte C, complete (3).',
    notas: 'E2, 10 min. Respostas da Parte A, no computador / no GitHub: 1/0, 2/0, 2/2, 2/2, 3/2 e, no fim, só 2 no GitHub. Ela ainda tem Menu do jogo e Placar; perdeu Recorde; faltou o git push. Parte B: 2 commits. Parte C: computador, computador, GitHub. A pegadinha é o momento 4: salvar não cria commit.' });

  s = novo('ATIVIDADE', NU);
  s.addText('Seis momentos no jogo da Lia', { placeholder: 'title' });
  tabela(s, [['Momento', 'O que a Lia fez', 'No computador', 'No GitHub'], ['1', 'git commit -m "Menu do jogo"', '', ''], ['2', 'git commit -m "Placar"', '', ''], ['3', 'git push', '', ''], ['4', 'Mudou o código e salvou, sem commit', '', ''], ['5', 'git commit -m "Recorde"', '', ''], ['6', 'O computador quebrou', 'não há mais', '']], 0.6, 1.45, 12.1, [1.5, 5.8, 2.4, 2.4], { tam: 20, rowH: 0.58, negritoCol0: true });
  destaqueFinal(s, 'Quantos commits há em cada lugar, no fim de cada momento?', 5.85, 0.95, 23);
  s.addNotes('Parte A, 5 min, individual. Se alguém travar no momento 3, volte à demonstração: o push levou um ou levou todos os que faltavam? Depois, Parte B (2 min) e Parte C (3 min), no caderno.');

  s = novo('ATIVIDADE', NU);
  s.addText('Vamos conferir', { placeholder: 'title' });
  tresAoLado(s, 1.6, 1.75, [['No momento 4', 'o que mudou no histórico?', 'FaSave', C.accent1], ['No momento 5', 'os dois lugares estão iguais?', 'FaBalanceScale', C.accent2], ['Quebrou', 'o que o clone traz de volta?', 'FaCloudDownloadAlt', C.accent3]], 18.5);
  cartao(s, 0.6, 3.75, 12.1, 1.55, { fill: LAR, sombra: false });
  txt(s, 'O que a Lia deveria fazer no fim de cada dia de trabalho?', { x: 0.95, y: 3.75, w: 11.4, h: 1.55, fontSize: 28, bold: true, color: C.text2, valign: 'middle', align: 'center' });
  destaqueFinal(s, 'Salvar, gravar e enviar são três coisas diferentes.', 5.6, 1.1, 25);
  s.addNotes('E2, 2 min. Momento 4: nada, salvar não é commit. Momento 5: não, 3 no computador e 2 no GitHub. O clone traz 2. No fim do dia: commit e push. Conte quantos responderam que faltou o git push: se for menos da metade, repita a demonstração com outro commit.');

  // ===== E3 — A caça ao README (15 a 22)
  const RE = 'O README';
  pres.addSection({ title: RE });
  s = novo('ESCURO', RE);
  secao(s, 'A primeira página do projeto', 'Alguém chega ao seu repositório e você não está lá para explicar', 'FaBookOpen', 'E3, 25 min com os slides 15 a 22. Pergunte: ao abrir a página de um jogo na loja, o que vocês olham primeiro? Descrição, imagens, quem fez. O README é essa página.');

  s = novo('CONTEUDO', RE);
  s.addText('O que aparece quando alguém abre o repositório', { placeholder: 'title' });
  await imagem(s, T('gh_04_com_readme.png'), 0.6, 1.4, 8.3, 4.95, 'A página do repositório no GitHub: em cima, a lista de arquivos e o botão Code; embaixo, o começo do README', {});
  tresCartoes(s, 9.15, 3.55, 1.4, 1.3, 1.15, [['Os arquivos', 'e o último commit de cada um', 'FaFolderOpen', C.accent1], ['O histórico', 'em “8 Commits”', 'FaHistory', C.accent3], ['O README', 'montado embaixo', 'FaBookOpen', C.accent2]], 15.5);
  txt(s, 'README.md quer dizer “leia-me”. O GitHub mostra esse arquivo sozinho, sem ninguém pedir.', { x: 0.6, y: 6.4, w: 12.1, h: 0.45, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E3, 2 min. Captura real do repositório privado de teste, com uma aluna fictícia. Pergunte: quem chega aqui lê o quê primeiro? A página inteira, com o README pronto do Monitor, está só no gabarito (Gabaritos/README/monitor-de-turno/pagina_no_github.png): não mostre antes do desafio.');

  s = novo('CONTEUDO', RE);
  s.addText('Cinco perguntas de quem chega', { placeholder: 'title' });
  emLinha(s, 1.55, 3.7, [['O que o programa faz?', 'E para quem ele serve', 'FaBullseye', C.accent1], ['Como eu executo?', 'Qual arquivo abrir, qual tecla', 'FaPlay', C.accent3], ['O que eu digito?', 'Um número? Um nome? Uma opção?', 'FaKeyboard', C.accent1], ['O que aparece na tela?', 'Um exemplo de verdade', 'FaTv', C.accent3], ['Quem fez?', 'Primeiro nome e curso', 'FaUser', C.accent2]], { tamT: 19, tam: 17 });
  destaqueFinal(s, 'Um bom README responde às cinco sem você por perto.', 5.6, 1.1, 25);
  s.addNotes('E3, 3 min. Leia as cinco perguntas com a turma e deixe este slide no projetor até começar o jogo. São as mesmas da AT02, da AT03 e do teste do colega, na AT05.');

  aberturaAtividade(RE, { n: 2, titulo: 'Caça ao README', formato: 'AT02 · em duplas, com cartas · 18 min', icone: 'FaSearch',
    ensinado: ['O que não pode faltar num README', 'A diferença entre estar escrito e imaginar', 'Como completar o que falta'],
    ferramenta: ['Um jogo de quatro cartas por dupla', 'Caderno, AT02', 'Sem computador'],
    esperado: ['Respostas tiradas da carta', '“Não está escrito”, quando não está', 'Uma linha que completa uma carta'],
    conduzir: 'Regras (3 min); quatro rodadas de 3 minutos (12); depois do jogo (3).',
    notas: 'E3, 18 min. Gameficação com regras e pontos (MSEP p. 123). O placar é só do jogo: não vira nota. Entregue as cartas viradas para baixo. Arquivo: Atividades/Cartas_Caca_ao_README_AT02.pdf, 2 páginas, um jogo por dupla. A tabela de respostas está no Gabarito, seção 2.' });

  s = novo('ATIVIDADE', RE);
  s.addText('Regras do jogo', { placeholder: 'title' });
  passos(s, ['Quatro cartas viradas para baixo. O docente diz a letra', 'Procurem na carta as cinco respostas: 2 minutos', 'Não está na carta? Escrevam “não está escrito”', 'A turma confere: 1 minuto'], 0.6, 1.5, 7.3, 0.98, 1.16, 19);
  cartao(s, 8.2, 1.5, 4.5, 4.46);
  txt(s, 'Pontos', { x: 8.5, y: 1.65, w: 3.9, h: 0.5, fontSize: 22, bold: true, color: C.accent2, valign: 'middle' });
  [['+1', 'resposta certa', C.accent3], ['+1', '“não está escrito”, quando não está mesmo', C.accent3], ['−1', 'resposta inventada', C.accent4]].forEach((b, i) => {
    const y = 2.35 + i * 1.18;
    selo(s, b[0], 8.5, y, 0.95, b[2]);
    txt(s, b[1], { x: 9.65, y, w: 2.85, h: 0.95, fontSize: 18.5, valign: 'middle' });
  });
  txt(s, 'Quatro rodadas, cinco perguntas: 20 pontos possíveis.', { x: 0.6, y: 6.2, w: 12.1, h: 0.55, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E3, 3 min. Leia em voz alta o quadro dos pontos: resposta inventada tira ponto. É o centro do jogo. Se a turma for ímpar, forme um trio. Se faltar tempo, tire a carta A e comece pela B.');

  s = novo('ATIVIDADE', RE);
  s.addText('Virem a carta', { placeholder: 'title' });
  ['A', 'B', 'C', 'D'].forEach((l, i) => {
    const x = 0.6 + i * 1.62;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 1.45, h: 2.05, rectRadius: 0.12, fill: { color: C.accent1 }, line: { type: 'none' }, shadow: sombra(), objectName: 'Carta ' + l });
    txt(s, l, { x, y: 1.6, w: 1.45, h: 2.05, fontSize: 54, bold: true, color: C.background1, align: 'center', valign: 'middle' });
  });
  cartao(s, 0.6, 3.95, 6.3, 1.6, { fill: LAR, sombra: false });
  circuloIcone(s, 'FaStopwatch', 0.85, 4.3, 0.9, C.accent2);
  txt(s, '3 minutos por carta: 2 para procurar e 1 para conferir', { x: 2.0, y: 3.95, w: 4.7, h: 1.6, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  tabela(s, [['Pergunta', 'Resposta'], ['1. O que o programa faz?', ''], ['2. Como eu executo?', ''], ['3. O que eu digito?', ''], ['4. O que aparece na tela?', ''], ['5. Quem fez?', '']], 7.2, 1.6, 5.5, [3.5, 2.0], { tam: 18.5, rowH: 0.66, negritoCol0: true });
  destaqueFinal(s, 'Na conferência: em que linha da carta está isso?', 5.8, 1.0, 24);
  s.addNotes('E3, 12 min. Confira cada rodada com a sala. Carta A: responde a tudo (jogo do tesouro; Ctrl + F5; número de 1 a 20; quente ou frio e a conta dos palpites; Duda). Carta B: as cinco não estão escritas. Carta C: falta o como executar; Caio e Nina. Carta D: falta o que faz e quem fez. São 8 "não está escrito". Na D, quem escrever "não está escrito, mas parece contar dias na meta" ganha o ponto.');

  s = novo('ATIVIDADE', RE);
  s.addText('Depois do jogo', { placeholder: 'title' });
  passos(s, ['Qual destes projetos você conseguiria usar agora?', 'Escolha a carta B, C ou D e escreva uma linha que falta', '“projeto final v2” ou “Cronômetro do Kart”: qual título ajuda mais?'], 0.6, 1.55, 7.6, 1.15, 1.36, 20);
  cartao(s, 8.5, 1.55, 4.2, 3.87, { line: C.accent2 });
  circuloIcone(s, 'FaQuoteRight', 10.1, 1.85, 1.0, C.accent2);
  txt(s, 'Quem escreveu a carta B sabia tudo isso. Só não escreveu.', { x: 8.8, y: 3.0, w: 3.6, h: 2.2, fontSize: 23, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Daqui a seis meses, quem não vai lembrar pode ser você.', 5.75, 1.0, 24);
  s.addNotes('E3, 3 min. Peça a linha que falta a três duplas. Respostas possíveis: 1, a carta A; com a D dá para executar sem saber para que serve. 2, na C: "Abra a pasta do projeto no Visual Studio e execute com Ctrl + F5." 3, Cronômetro do Kart: o nome já diz o assunto.');

  s = novo('CONTEUDO', RE);
  s.addText('Sinais simples viram uma página', { placeholder: 'title' });
  await imagem(s, AI('markdown_vira_pagina.png'), 0.6, 1.4, 12.1, 4.5, 'À esquerda, o texto do README com os sinais; à direita, a página que o GitHub monta', { moldura: false });
  destaqueFinal(s, [{ text: 'Markdown: ', options: { bold: true, color: C.accent2 } }, { text: 'um espaço depois do sinal e uma linha em branco antes da lista.' }], 6.0, 0.8, 21);
  s.addNotes('E3, 2 min. Não peça para decorar: o Modelo_README já vem com os sinais. Os dois cuidados do rodapé resolvem quase todos os problemas de formatação. A tabela dos sinais está no Material Teórico, seção 9.');

  // ===== E4 — O placar vai para o GitHub (23 a 33) e intervalo (34)
  const PL = 'O projeto sobe';
  const PP = "PS AT03_PlacarDeVolei> ";
  pres.addSection({ title: PL });
  s = novo('ESCURO', PL);
  secao(s, 'O projeto sobe', 'Primeiro, um projeto pequeno: o placar de vôlei. Depois, o Monitor.', 'FaCloudUploadAlt', 'E4, 40 min com os slides 23 a 33. É o caminho inteiro, com a turma toda no mesmo passo. No desafio, cada um repete sozinho com o Monitor.');

  aberturaAtividade(PL, { n: 3, titulo: 'O placar de vôlei vai para o GitHub', formato: 'AT03 · individual, junto com o docente · 40 min', icone: 'FaGithub',
    ensinado: ['Criar o repositório no site', 'Ligar o computador ao GitHub e enviar', 'Escrever o README e enviar de novo'],
    ferramenta: ['Site do GitHub', 'Terminal, com o Git', 'Visual Studio, para o README'],
    esperado: ['O repositório privado, com 2 commits', 'O README montado na página', 'Ler a resposta do Git antes de seguir'],
    conduzir: 'Criar (6 min); no computador (8); ligar e enviar (10); ver no site (4); o README (12).',
    notas: 'E4, 40 min. Regra da atividade: ninguém passa de passo antes de a sala inteira ver a resposta certa. Quem está sem conta faz tudo igual com a pasta no lugar da nuvem (Guia do Docente, seção 4). Se a internet cair, o README e os commits continuam no computador, e um push leva tudo depois. Respostas: Gabarito, seção 3.' });

  s = novo('CONTEUDO', PL);
  s.addText('Passo 1: criar o repositório no site', { placeholder: 'title' });
  await imagem(s, T('gh_01_novo_repositorio.png'), 0.6, 1.35, 5.2, 5.5, 'O formulário do GitHub: o nome (1), Private (2), Add README desligado (3) e Create repository (4)');
  passos(s, ['O nome: placar-de-volei', 'Private: privado, só você e quem você convidar', 'Add README: Off, desligado', 'Create repository: criar'], 6.1, 1.4, 6.6, 0.88, 1.03, 19);
  cartao(s, 6.1, 5.6, 6.6, 1.2, { fill: LAR, sombra: false });
  txt(s, [{ text: 'O atalho que já preenche: ', options: { bold: true, color: C.accent2, breakLine: true } }, { text: 'github.com/new?name=placar-de-volei', options: { fontFace: 'Courier New', fontSize: 15, bold: true, breakLine: true } }, { text: '   &visibility=private', options: { fontFace: 'Courier New', fontSize: 15, bold: true } }], { x: 6.35, y: 5.6, w: 6.2, h: 1.2, fontSize: 18, valign: 'middle', paraSpaceAfter: 4 });
  s.addNotes('6 min. O endereço completo está no caderno, com https:// no começo. Captura real; o nome da conta foi trocado por SEU-USUARIO, e o repositório da imagem é o do Monitor (monitor-de-turno): o da turma, agora, é placar-de-volei. Insista na marca 3: com README, o repositório nasce com um commit que o computador não tem, e o primeiro push é recusado. O .gitignore também fica de fora: ele é criado no Terminal.');

  s = novo('CONTEUDO', PL);
  s.addText('Privado ou público?', { placeholder: 'title' });
  tabela(s, [['', 'Private (privado)', 'Public (público)'], ['Quem vê', 'Você e quem você convidar', 'Qualquer pessoa na internet'], ['Quem muda', 'Você e quem você convidar', 'Você e quem você convidar'], ['Serve para', 'Aprender, trabalhar numa empresa', 'Mostrar o que você sabe fazer']], 0.6, 1.5, 12.1, [2.3, 4.9, 4.9], { tam: 21, rowH: 0.72, negritoCol0: true });
  cartao(s, 0.6, 4.65, 12.1, 0.95, { fill: LAR, sombra: false });
  txt(s, 'Hoje, tudo é privado.', { x: 0.95, y: 4.65, w: 11.4, h: 0.95, fontSize: 26, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'Privado não é cofre: senha não entra em nenhum dos dois.', 5.85, 0.95, 23);
  s.addNotes('1 min, enquanto a turma confere o formulário. Tornar público depois é uma decisão do aluno e, se for menor de idade, também da família (PEN-10). Quem é convidado também pode mudar os arquivos: por isso se convida só quem trabalha no projeto.');

  s = novo('CONTEUDO', PL);
  s.addText('Passo 2: o repositório no computador', { placeholder: 'title' });
  terminal(s, [PP + 'git init', PP + 'dotnet new gitignore', PP + 'git config user.name "Seu Nome"', PP + 'git config user.email "seu.email@exemplo.com"', PP + 'git add .', PP + 'git commit -m "Placar de vôlei em 3 sets"'], 0.6, 1.5, 12.1, 2.35, 17);
  tresAoLado(s, 4.15, 1.2, [['Já conhecidos', 'São os comandos da Aula 9', 'FaRedo', C.accent1], ['O .gitignore', 'deixa bin e obj de fora', 'FaBan', C.accent3], ['O nome', 'aparece em cada commit', 'FaUser', C.accent2]], 16.5);
  destaqueFinal(s, 'Quantos commits há agora no GitHub?', 5.65, 1.05, 26);
  s.addNotes('8 min. Antes, execute o programa uma vez com 25, 20, 22, 25, 25 e 18: o placar é Azul 2 x 1 Verde. Peça que a turma diga o próximo comando antes de você digitar. Cada um usa o próprio nome e o e-mail da própria conta. Resposta da pergunta: zero. O commit guarda, mas ainda não enviou.');

  s = novo('CONTEUDO', PL);
  s.addText('Passo 3: ligar o computador ao GitHub', { placeholder: 'title' });
  await imagem(s, T('gh_02_repositorio_vazio.png'), 0.6, 1.4, 7.7, 3.05, 'A página do repositório vazio: o endereço com o botão de copiar (1) e os três comandos que o site sugere');
  passos(s, ['No site: copie o endereço', 'No Terminal: cole depois do comando', 'Confira: o nome da conta é o seu?'], 8.6, 1.4, 4.1, 0.9, 1.07, 16.5);
  terminal(s, [PP + 'git remote add origin https://github.com/SEU-USUARIO/placar-de-volei.git', PP + 'git remote -v'], 0.6, 4.7, 12.1, 0.95, 14);
  destaqueFinal(s, [{ text: 'origin ', options: { bold: true, color: C.accent2 } }, { text: 'é o apelido desse endereço. O Git usa o apelido para você não digitar o endereço de novo.' }], 5.9, 0.9, 19.5);
  s.addNotes('10 min com os slides 28 a 30. A imagem é do repositório monitor-de-turno; a página do placar é igual. Copiar, e não digitar. O git remote -v mostra o endereço duas vezes, uma para trazer (fetch) e uma para enviar (push). Digitou duas vezes o remote add? Aparece remote origin already exists: se o endereço está certo, siga em frente.');

  s = novo('CONTEUDO', PL);
  s.addText('Passo 3: enviar pela primeira vez', { placeholder: 'title' });
  terminal(s, [PP + 'git branch -M main', PP + 'git push -u origin main'], 0.6, 1.5, 12.1, 1.1, 20);
  tabela(s, [['O pedaço', 'O que quer dizer'], ['git branch -M main', 'O nome da linha principal passa a ser main, igual no site'], ['git push', 'Enviar os commits que o GitHub ainda não tem'], ['origin main', 'Para onde vai e qual linha vai'], ['-u', 'Guarda essa ligação. Da próxima vez, basta git push']], 0.6, 2.9, 12.1, [3.9, 8.2], { tam: 20, rowH: 0.54, monoCol: 0 });
  destaqueFinal(s, 'Deu certo? A última linha da resposta termina com main -> main.', 5.9, 0.9, 23);
  s.addNotes('Linha, aqui, é a branch: hoje existe uma só, e a Aula 18 trabalha com mais de uma. As linhas Enumerating objects e Writing objects são normais. A resposta certa tem [new branch] main -> main. src refspec main does not match any: faltou o git branch -M main ou o commit.');

  s = novo('CONTEUDO', PL);
  s.addText('A janela do login', { placeholder: 'title' });
  await imagem(s, T('git_26_login_github.png'), 0.6, 1.45, 5.3, 4.5, 'A janela Connect to GitHub, com o botão Sign in with your browser');
  passos(s, ['Sign in with your browser: entrar pelo navegador', 'Confira o endereço: precisa ser github.com', 'Autorize e volte ao Terminal'], 6.2, 1.45, 6.5, 1.0, 1.2, 19);
  cartao(s, 6.2, 5.05, 6.5, 0.9, { fill: LAR, sombra: false });
  txt(s, 'Não apareceu? Olhe a barra de tarefas.', { x: 6.5, y: 5.05, w: 6.0, h: 0.9, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'Ela aparece só na primeira vez. Por isso, no fim da aula, a gente sai da conta.', 6.1, 0.75, 20);
  s.addNotes('Captura real da janela. A tela de autorização, no navegador, não foi capturada: confira no seu computador antes da aula (PEN-05). Se o Terminal parece parado, a janela está atrás das outras. Se a conta usa verificação em duas etapas, o código chega no celular ou no e-mail do aluno.');

  s = novo('CONTEUDO', PL);
  s.addText('Passo 4: ver no site', { placeholder: 'title' });
  await imagem(s, T('gh_03_sem_readme.png'), 0.6, 1.4, 6.4, 5.45, 'O repositório depois do envio: a lista de arquivos, o número de commits e o pedido para criar um README');
  passos(s, ['Atualize a página: F5', 'Quantos commits aparecem no seu?', 'A pasta bin está na lista? Por quê?', 'O que o site pede para você criar?'], 7.3, 1.4, 5.4, 0.92, 1.08, 18.5);
  cartao(s, 7.3, 5.8, 5.4, 1.05, { fill: LAR, sombra: false });
  txt(s, 'Não clique nesse botão: o nosso README é escrito no computador.', { x: 7.55, y: 5.8, w: 4.95, h: 1.05, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('4 min. A imagem é de outro projeto, com 7 commits; o do placar tem 1. A pasta bin não aparece por causa do .gitignore. O site pede um README. Se alguém criar no site, o computador fica sem esse commit e o próximo push é recusado: resolva com o aluno antes de seguir.');

  s = novo('CONTEUDO', PL);
  s.addText('Passo 5: escrever o README', { placeholder: 'title' });
  await imagem(s, T('vs_25_readme_modelo.png'), 0.6, 1.4, 7.0, 5.0, 'O modelo do README aberto no Visual Studio, com o botão Versão prévia marcado com o número 1');
  passos(s, ['Copie o README.md do modelo para o lado do Program.cs', 'Arquivo > Abrir > Arquivo', 'Troque o texto pelo do placar', 'O exemplo é copiado da tela', 'Versão prévia (1) e salvar'], 7.9, 1.4, 4.8, 0.88, 1.03, 16.5);
  txt(s, 'Na autoria, só o primeiro nome.', { x: 0.6, y: 6.45, w: 12.1, h: 0.4, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('12 min com o slide 33: 7 para escrever. Deixe este slide na tela. Lembre das cinco perguntas. O README de exemplo está no Material Teórico, seção 8, e em Gabaritos/README/placar-de-volei. Cuidado com o nome README.md.txt: copiar o modelo evita o problema.');

  s = novo('CONTEUDO', PL);
  s.addText('Gravou. E no site?', { placeholder: 'title' });
  terminal(s, [PP + 'git add .', PP + 'git commit -m "README do placar"', PP + 'git status', 'On branch main', "Your branch is ahead of 'origin/main' by 1 commit.", '  (use "git push" to publish your local commits)'], 0.6, 1.5, 12.1, 2.35, 17);
  tabela(s, [['A mensagem', 'Em português'], ['ahead of ... by 1 commit', 'Você está 1 commit à frente do GitHub'], ['up to date with ...', 'Os dois estão iguais'], ['working tree clean', 'Não há mudança sem commit']], 0.6, 4.1, 12.1, [4.8, 7.3], { tam: 18.5, rowH: 0.42, monoCol: 0 });
  destaqueFinal(s, 'Leia a terceira linha da resposta: o próprio Git diz o que falta.', 6.0, 0.8, 22);
  s.addNotes('Pare aqui e pergunte: o que falta? git push, só isso, sem o -u, e F5 na página. O README aparece embaixo dos arquivos. Resposta real do Git. Conte quantos veem o README no site: é o resultado esperado da E4.');

  s = novo('ESCURO', PL);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Antes de sair, atualize a página: o README do placar apareceu?', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.0, 2.45, 2.3, C.accent2);
  s.addNotes('15 min, fora da carga horária. Quem ficou com o envio pendente resolve agora ou no começo da E5. Peça que bloqueiem a tela: a conta está aberta.');

  // ===== E5 — Uma melhoria e mais um envio (35 a 41)
  const ME = 'Melhorar e enviar';
  pres.addSection({ title: ME });
  aberturaAtividade(ME, { n: 4, titulo: 'Uma melhoria e mais um envio', formato: 'AT04 · individual e em dupla, junto com o docente · 30 min', icone: 'FaLaptopCode',
    ensinado: ['Um método que pergunta até valer', 'O ciclo: mudar, testar, gravar e enviar', 'O que não pode ir para a nuvem'],
    ferramenta: ['Visual Studio, com o projeto da AT03', 'Terminal e site do GitHub', 'Caderno, para a Parte D'],
    esperado: ['O placar não para com letras', '3 commits no site', 'Decidir o que se publica, com o porquê'],
    conduzir: 'A letra (4 min); o método (9); gravar e enviar (7); pode ir para a nuvem? (10).',
    notas: 'E5, 30 min. O método é o mesmo tipo de que o Monitor precisa: este treino prepara a Parte B do desafio. Na Parte C, o aluno escreve os três comandos sem copiar. Respostas: Gabarito, seção 4.' });

  s = novo('ATIVIDADE', ME);
  s.addText('Parte A: a letra que para o jogo', { placeholder: 'title' });
  consoleTela(s, ['PLACAR DE VÔLEI', 'Set 1', '  Pontos do Azul: 25', '  Pontos do Verde: 20', 'Set 2', '  Pontos do Azul: vinte'], 0.6, 1.5, 6.4, 3.0, 19);
  passos(s, ['Execute com o botão verde e digite vinte', 'Qual é o nome da exceção?', 'Quantos lugares do programa param com letra?'], 7.3, 1.5, 5.4, 0.92, 1.04, 18);
  destaqueFinal(s, 'O mesário digitou uma palavra, e o placar do jogo inteiro se perdeu.', 4.85, 0.85, 22);
  cartao(s, 0.6, 5.9, 12.1, 0.85, { fill: LAR, sombra: false });
  txt(s, 'E se um método fizesse essa pergunta por você?', { x: 0.95, y: 5.9, w: 11.4, h: 0.85, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('4 min. FormatException, na linha 13 do programa. São dois Convert.ToInt32: um para o Azul e um para o Verde. Pare a depuração antes de mexer no código. É o mesmo problema da letra no menu, da Aula 14, agora com uma diferença: a pergunta precisa se repetir.');

  s = novo('CONTEUDO', ME);
  s.addText('Um método que pergunta até valer', { placeholder: 'title' });
  codigo(s, trecho(CF('Exemplo_LerNivel').map(semNota), 'int LerNivel', '}'), 0.6, 1.35, 8.2, 5.0, 14.5, 'middle');
  tresCartoes(s, 9.05, 3.65, 1.35, 1.71, 1.58, [['1. Começa', 'com um valor que não vale', 'FaFlag', C.accent1], ['2. Repete', 'enquanto a resposta não vale', 'FaRedo', C.accent2], ['3. Devolve', 'só quando vale', 'FaCheck', C.accent3]], 17);
  txt(s, 'Exemplo: o nível do jogo, de 1 a 10. NivelMaximo é uma constante.', { x: 0.6, y: 6.47, w: 12.1, h: 0.4, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('9 min com o slide 38. Projeto: Codigo_Fonte/Exemplo_LerNivel. Execute com a, 15 e 3: ele pergunta três vezes e diz Começando no nível 3. Pergunte, nesta ordem: com que valor começa? Quando pergunta de novo? Quando devolve? O while é o da Aula 9, e o TryParse é o da Aula 14: a novidade é estarem juntos num método. O return fica depois da chave do while.');

  s = novo('CONTEUDO', ME);
  s.addText('O valor de começo não pode valer', { placeholder: 'title' });
  [['Nível do jogo', 'de 1 a 10', 'começa com 0', C.accent1, 'O 0 está fora da faixa: o laço começa.'], ['Pontos do set', '0 ou mais', 'começa com −1', C.accent2, 'E se começasse com 0?']].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.5, 5.95, 3.7, { line: b[3] });
    txt(s, b[0], { x: x + 0.35, y: 1.7, w: 5.25, h: 0.55, fontSize: 24, bold: true, color: b[3], valign: 'middle' });
    txt(s, 'O que vale: ' + b[1], { x: x + 0.35, y: 2.3, w: 5.25, h: 0.5, fontSize: 20, valign: 'middle' });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.35, y: 2.95, w: 5.25, h: 0.9, rectRadius: 0.1, fill: { color: b[3] }, line: { type: 'none' }, objectName: 'Valor de começo' });
    txt(s, b[2], { x: x + 0.35, y: 2.95, w: 5.25, h: 0.9, fontSize: 25, bold: true, color: C.background1, align: 'center', valign: 'middle' });
    txt(s, b[4], { x: x + 0.35, y: 4.05, w: 5.25, h: 0.95, fontSize: 20, valign: 'middle' });
  });
  destaqueFinal(s, 'Antes de escrever o método, pergunte: que valor nunca seria uma resposta certa?', 5.55, 1.1, 22);
  s.addNotes('Resposta: 0 ponto é um placar possível. Com 0, o while (pontos < 0) já começaria falso: o programa nunca perguntaria, e todo set ficaria 0 a 0. É a questão 5 da Parte B. A mesma pergunta volta no desafio, com a quantidade de leituras e com a temperatura: não adiante.');

  s = novo('CONTEUDO', ME);
  s.addText('O ciclo de todo dia', { placeholder: 'title' });
  [['Mudar', 'uma coisa só', 'FaPencilAlt', C.accent1], ['Testar', 'com valor certo e errado', 'FaPlay', C.accent3], ['Gravar', 'com uma mensagem clara', 'FaSave', C.accent1], ['Enviar', 'para o GitHub', 'FaCloudUploadAlt', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 3.13;
    cartao(s, x, 1.55, 2.7, 2.7, { line: b[3] });
    circuloIcone(s, b[2], x + 0.9, 1.75, 0.9, b[3]);
    txt(s, b[0], { x: x + 0.1, y: 2.75, w: 2.5, h: 0.55, fontSize: 24, bold: true, color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.15, y: 3.3, w: 2.4, h: 0.8, fontSize: 17, align: 'center' });
    if (i < 3) s.addShape(pres.shapes.RIGHT_ARROW, { x: x + 2.75, y: 2.65, w: 0.33, h: 0.45, fill: { color: C.accent5 }, line: { type: 'none' }, objectName: 'Seta: próximo passo' });
  });
  passos(s, ['Quais são os três comandos? Escreva sem olhar', 'No site: 3 Commits e, depois, o commit novo'], 0.6, 4.5, 12.1, 0.68, 0.8, 20);
  destaqueFinal(s, 'Testou antes de gravar? O que está no GitHub precisa funcionar.', 6.1, 0.72, 21);
  s.addNotes('Parte C, 7 min. git add ., git commit -m "Pontos sem parar com letras" e git push. Só depois mostre a resposta. O site mostra, em verde, as linhas que entraram: o método LerPontos e as duas chamadas; em vermelho, as que saíram. Conte quantos escreveram os três comandos sem ajuda.');

  s = novo('ATIVIDADE', ME);
  s.addText('Pode ir para a nuvem?', { placeholder: 'title' });
  tabela(s, [['O que está no projeto', 'Pode', 'Não pode', 'Por quê?'], ['1. A senha do Wi-Fi da escola, num comentário', '', '', ''], ['2. As temperaturas das prensas fictícias', '', '', ''], ['3. O telefone de um colega, “para dúvidas”', '', '', ''], ['4. Um método achado num site, com um comentário que diz de onde veio', '', '', ''], ['5. O trabalho de outra pessoa, com o seu nome', '', '', ''], ['6. A foto da turma, sem perguntar a ninguém', '', '', ''], ['7. O exemplo da tela do programa', '', '', '']], 0.6, 1.4, 12.1, [7.0, 0.95, 1.25, 2.9], { tam: 18, rowH: 0.53 });
  destaqueFinal(s, 'Cinco minutos em dupla. O que vale é o porquê.', 6.0, 0.8, 23);
  s.addNotes('Parte D, 10 min: 5 em dupla e 5 com a sala. Cidadania e Ética (PC p. 28). Respostas: 1 não; 2 pode; 3 não, é dado pessoal; 4 pode, com crédito e entendendo o código; 5 não, é plágio; 6 não, cada um decide sobre a própria imagem; 7 pode. Itens que dão discussão: 4 e 6. Não use exemplos com pessoas da sala.');

  s = novo('CONTEUDO', ME);
  s.addText('Apagar a senha resolve?', { placeholder: 'title' });
  [['Commit 5', '// senha do Wi-Fi: ********', 'A senha foi enviada', C.accent4], ['Commit 6', '(a linha foi apagada)', 'O arquivo novo está limpo', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.65;
    cartao(s, 0.6, y, 8.0, 1.45, { line: b[3] });
    circuloIcone(s, i ? 'FaCheck' : 'FaKey', 0.85, y + 0.3, 0.85, b[3]);
    txt(s, [{ text: b[0] + '  ', options: { bold: true, color: b[3], fontSize: 21 } }, { text: b[2], options: { breakLine: true, fontSize: 18 } }, { text: b[1], options: { fontFace: 'Courier New', fontSize: 17 } }], { x: 2.0, y, w: 6.4, h: 1.45, valign: 'middle', paraSpaceAfter: 4 });
  });
  cartao(s, 8.9, 1.5, 3.8, 3.1, { fill: LAR, sombra: false });
  circuloIcone(s, 'FaHistory', 10.3, 1.75, 1.0, C.accent2);
  txt(s, 'E se alguém clicar no commit 5, no histórico?', { x: 9.15, y: 2.9, w: 3.3, h: 1.5, fontSize: 21, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, [{ text: 'Enviou por engano? ', options: { bold: true, color: C.accent4 } }, { text: 'Avise na hora. Quanto antes, menor o problema.' }], 5.0, 0.8, 22);
  txt(s, 'O histórico guarda tudo. É a força dele e também o cuidado que ele pede.', { x: 0.6, y: 6.05, w: 12.1, h: 0.6, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Fechamento da Parte D. Não resolveu: o commit antigo continua no histórico, com a senha. Foi testado: o git log -p mostra a linha apagada. O que resolve é trocar a senha e avisar o responsável; a documentação do GitHub diz o mesmo, primeiro invalidar o segredo. Situação fictícia.');

  // ===== E6 — Desafio (42 a 52)
  const DES = 'Desafio da SA3';
  pres.addSection({ title: DES });
  const PM = 'PS LOG\\SA3_MonitorDeTurno> ';
  s = novo('ESCURO', DES);
  secao(s, 'O Monitor de Turno publicado', 'O mesmo caminho do placar, agora no projeto que vale para a SA3', 'FaIndustry', 'E6, 75 min com os slides 42 a 52. Pergunte: se vocês mudarem de turma amanhã, quem continua este projeto?');

  s = novo('CONTEUDO', DES);
  s.addText('O que a supervisão quer', { placeholder: 'title' });
  consoleTela(s, ['1 - Registrar leituras', '2 - Ver resumo do turno', '3 - Ver leituras do turno', '4 - Ver tabela das prensas', '0 - Sair', 'Opção: 1', 'Quantas leituras, de 1 a 8? oito'], 0.6, 1.45, 6.5, 2.95, 17);
  cartao(s, 7.4, 1.45, 5.3, 2.95, { line: C.accent4 });
  circuloIcone(s, 'FaTimes', 7.7, 1.7, 0.95, C.accent4);
  txt(s, 'O programa para', { x: 8.85, y: 1.7, w: 3.7, h: 0.95, fontSize: 23, bold: true, color: C.accent4, valign: 'middle' });
  txt(s, 'Na Aula 14, só o menu deixou de parar com letras. Faltam a quantidade e a temperatura.', { x: 7.7, y: 2.8, w: 4.8, h: 1.45, fontSize: 19 });
  [['1', 'Não parar com letras', 'em nenhuma pergunta', C.accent1], ['2', 'Achar, entender e executar', 'sem precisar chamar você', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.7, 5.95, 1.15, { line: b[3] });
    selo(s, b[0], x + 0.2, 4.88, 0.8, b[3]);
    txt(s, [{ text: b[1], options: { bold: true, color: b[3], fontSize: 21, breakLine: true } }, { text: b[2], options: { fontSize: 17 } }], { x: x + 1.2, y: 4.7, w: 4.6, h: 1.15, valign: 'middle' });
  });
  txt(s, 'Os dois pedidos são para quem vai usar o programa quando você não estiver lá.', { x: 0.6, y: 6.15, w: 12.1, h: 0.5, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E6, 3 min. Tela real do ponto de partida, antes da exceção. Cenário fictício da Metalúrgica Horizonte. O segundo pedido é o README e o GitHub.');

  s = novo('CONTEUDO', DES);
  s.addText('Do placar para o Monitor', { placeholder: 'title' });
  tabela(s, [['No README do placar', 'No README do Monitor'], ['Mostra quem ganhou mais sets', 'O que ele mostra? Para quem?'], ['Abra o projeto no Visual Studio', 'Qual arquivo abrir? São dois na pasta'], ['Execute com Ctrl + F5', 'E depois? Qual opção escolher?'], ['O exemplo: os 3 sets', 'Qual tela explica melhor o programa?'], ['Autoria: o primeiro nome', 'Igual. E os dados são de verdade?']], 0.6, 1.5, 12.1, [5.4, 6.7], { tam: 21, rowH: 0.68 });
  destaqueFinal(s, [{ text: 'Os modelos do desafio: ', options: { bold: true, color: C.accent2 } }, { text: 'o seu README do placar e o Exemplo_LerNivel.' }], 5.85, 0.95, 22);
  s.addNotes('E6, 7 min. Mostre o README do placar no site, ao lado das cinco perguntas, e percorra a tabela. As respostas ficam com o aluno: a supervisão da linha de prensas; o arquivo SA3_MonitorDeTurno.slnx; a opção 4; a tabela da opção 4; os dados são fictícios, e isso precisa estar escrito. Não mostre o README pronto do Monitor.');

  aberturaAtividade(DES, { n: 5, titulo: 'O Monitor de Turno publicado', formato: 'AT05 · individual, com teste do colega · 65 min', icone: 'FaIndustry',
    ensinado: ['Usar um exemplo como modelo', 'Escrever para quem não conhece o projeto', 'Publicar um projeto com todo o histórico'],
    ferramenta: ['Visual Studio, com o seu Monitor', 'Terminal e site do GitHub', 'Exemplo_LerNivel, aberto ao lado'],
    esperado: ['As leituras não param com letras', 'O repositório privado, com README', 'A folha do portfólio, Etapa 4'],
    conduzir: 'A casa (8), B métodos (17), C README (15), D enviar (12), E convite (5), F clone, portfólio e saída (8).',
    notas: 'E6, 65 min. Quando alguém chamar, pergunte primeiro: o que a mensagem diz? Onde você já procurou? (LOG-CS04, última observação antes do nível). As mensagens do Git estão no Guia do Git, seção 28. A AT07 é para quem travar na Parte B ou para quem combinou essa adequação. Conferência V1 a V6 e CR05: Critérios, seção 2.' });

  s = novo('ATIVIDADE', DES);
  s.addText('Seis partes, uma de cada vez', { placeholder: 'title' });
  tabela(s, [['Parte', 'O que fazer', 'Tempo', 'Pronto quando...'], ['A', 'Conferir a casa', '8 min', 'a opção 4 dá total 4, e o git status está limpo'], ['B', 'Dois métodos que perguntam até valer', '17 min', 'os três testes dão certo. Commit'], ['C', 'O README do Monitor', '15 min', 'um colega responde às cinco perguntas. Commit'], ['D', 'Enviar tudo', '12 min', 'o site mostra o histórico inteiro'], ['E', 'Convidar o docente', '5 min', 'o convite aparece como pendente'], ['F', 'Clone, portfólio e saída', '8 min', 'a cópia executa e a conta foi fechada']], 0.6, 1.45, 12.1, [0.9, 4.7, 1.2, 5.3], { tam: 19, rowH: 0.6, negritoCol0: true });
  destaqueFinal(s, 'Só passe para a próxima quando a atual funcionar.', 5.95, 0.85, 23);
  s.addNotes('Parte A, 8 min: quem não vê o total 4 termina a Aula 14 ou recebe o PontoDePartida_Aula14. O git status precisa estar limpo antes de mexer. São pelo menos 6 commits até aqui. A exceção é FormatException, e são dois Convert que leem o teclado na opção 1. A ordem protege o trabalho: quem parar na Parte C já tem tudo gravado e envia no início da Aula 16.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte B: a tela esperada', { placeholder: 'title' });
  const SA = TELA('SA3_MonitorDeTurno_aula15', 1);
  const i1 = SA.indexOf('Opção: 1'), i2 = SA.indexOf('RESUMO DO TURNO - Prensa P-07');
  if (i1 < 0 || i2 < 0) throw new Error('Tela da Parte B mudou');
  consoleTela(s, [...SA.slice(i1, i1 + 7), '', ...SA.slice(i2, i2 + 6)], 0.6, 1.4, 6.9, 5.4, 17);
  cartao(s, 7.8, 1.4, 4.9, 3.05);
  txt(s, 'Use o Exemplo_LerNivel', { x: 8.1, y: 1.5, w: 4.3, h: 0.5, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['Que valor nunca seria uma quantidade?', 'E uma temperatura?', 'Que tipo a temperatura usa?', 'O que o método precisa receber?']), { x: 8.1, y: 2.05, w: 4.4, h: 2.3, fontSize: 18.5, paraSpaceAfter: 6 });
  cartao(s, 7.8, 4.65, 4.9, 2.15, { fill: LAR, sombra: false });
  txt(s, [{ text: 'Os outros testes', options: { bold: true, color: C.accent2, fontSize: 20, breakLine: true } }, { text: '9 leituras e 200 °C também são recusados. A opção 4 ainda dá total 4.' }], { x: 8.1, y: 4.65, w: 4.35, h: 2.15, fontSize: 18.5, valign: 'middle', paraSpaceAfter: 4 });
  s.addNotes('17 min. Tela real da solução, teste 1. Respostas: 0 para a quantidade, −1 para a temperatura; double; o número da leitura. A temperatura digitada com ponto (72.5) é recusada: no Windows em português, vira 725. Tudo 0,0 no resumo: a resposta do método não foi guardada. Nunca pergunta: usaram && no lugar de ||. Todos esses erros foram testados (Gabarito, seção 8). Não mostre o código pronto.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte C: onde fica o README', { placeholder: 'title' });
  await imagem(s, AI('onde_fica_o_readme.png'), 0.6, 1.4, 7.6, 3.6, 'A pasta de fora do projeto, com o README.md ao lado do arquivo SA3_MonitorDeTurno.slnx, e a pasta de dentro com o Program.cs', { moldura: false });
  cartao(s, 8.5, 1.4, 4.2, 3.6);
  txt(s, 'As partes', { x: 8.8, y: 1.5, w: 3.6, h: 0.5, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['O título e a frase', 'O que ele faz', 'Como executar', 'Exemplo, copiado da tela', 'Autoria']), { x: 8.8, y: 2.05, w: 3.7, h: 2.85, fontSize: 19, paraSpaceAfter: 6 });
  cartao(s, 0.6, 5.2, 12.1, 1.55, { line: C.accent3 });
  circuloIcone(s, 'FaUsers', 0.9, 5.47, 1.0, C.accent3);
  txt(s, [{ text: 'Teste do colega, 3 minutos', options: { bold: true, color: C.accent3, fontSize: 21, breakLine: true } }, { text: 'Ele lê só o README. Você não explica nada. O que ele não conseguiu responder é o que falta escrever.' }], { x: 2.15, y: 5.2, w: 10.3, h: 1.55, fontSize: 18.5, valign: 'middle', paraSpaceAfter: 3 });
  s.addNotes('15 min. O arquivo vai na pasta de fora, ao lado do .slnx: na de dentro, o site não mostra na primeira página. Aos 12 min, avise a troca. Quem não sabe o que escrever: peça que explique o programa falando, em uma frase, e escreva essa frase. Precisa dizer que a empresa e os dados são fictícios. Commit: Etapa 4: README do Monitor de Turno.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte D: enviar tudo', { placeholder: 'title' });
  parte(s, 0.6, 'No computador', 'Você escreve', ['Antes: há senha, telefone ou dado de pessoa real?', 'Crie um repositório novo, privado e vazio: monitor-de-turno', 'Na pasta de fora: ligar, conferir, dar o nome main e enviar', 'git status: o que diz a segunda linha?'], C.accent1, 5.95, 22);
  parte(s, 6.75, 'No site', 'Você confere', ['Private, ao lado do nome', 'O README embaixo dos arquivos', 'O mesmo número de commits do seu git log', 'Nenhuma pasta bin ou obj'], C.accent2, 5.95, 22);
  s.addNotes('12 min. Os quatro comandos são os do passo 3 da AT03: git remote add origin, git remote -v, git branch -M main, git push -u origin main. Não use o repositório do placar: é um projeto por repositório. Depois do push, o git status diz up to date with origin/main. São pelo menos 8 commits. remote origin already exists: veja se o Terminal está na pasta do Monitor ou na do placar.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte E: convidar o docente', { placeholder: 'title' });
  await imagem(s, T('gh_07_convidar.png'), 0.6, 1.4, 8.0, 4.5, 'A página de configurações do repositório: Settings (1), Collaborators (2) e Add people (3)');
  passos(s, ['Settings', 'Collaborators', 'Add people', 'O usuário do quadro. Confira o nome'], 8.9, 1.4, 3.8, 1.0, 1.17, 18);
  destaqueFinal(s, 'O repositório continua privado. Entra só quem você convidou.', 6.05, 0.8, 22);
  s.addNotes('5 min. Captura real do repositório de teste; a janela do convite não foi capturada. O GitHub pode pedir a senha de novo nessa página: é normal. O convite chega no seu e-mail e nas notificações do site. Aceite um por um e comece a conferir V3 e V4 pelo site.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte F: a prova final e a saída', { placeholder: 'title' });
  terminal(s, ['PS LOG\\Aula15> git clone https://github.com/SEU-USUARIO/monitor-de-turno.git', ...saidaDe(GH.clone.passos, 'git clone')], 0.6, 1.45, 12.1, 1.0, 16);
  tresAoLado(s, 2.65, 1.25, [['Abra a cópia', 'e siga o seu README', 'FaBookOpen', C.accent1], ['Opção 4', 'a tabela aparece?', 'FaPlay', C.accent3], ['Portfólio', 'a sua parte da Etapa 4', 'FaClipboardList', C.accent2]], 17);
  cartao(s, 0.6, 4.15, 12.1, 2.6, { line: C.accent4 });
  circuloIcone(s, 'FaDoorOpen', 0.9, 4.35, 0.9, C.accent4);
  txt(s, 'O computador é de todos: saia da sua conta', { x: 2.0, y: 4.35, w: 10.4, h: 0.9, fontSize: 23, bold: true, color: C.accent4, valign: 'middle' });
  terminal(s, ['PS LOG\\Aula15> git credential-manager github list', 'PS LOG\\Aula15> git credential-manager github logout SEU-USUARIO'], 0.9, 5.35, 8.0, 0.95, 14);
  txt(s, 'E no site: a sua foto e Sign out (sair).', { x: 9.15, y: 5.35, w: 3.4, h: 0.95, fontSize: 18.5, bold: true, valign: 'middle' });
  s.addNotes('8 min. A cópia vai em LOG\\Aula15, e não na pasta da SA3. Se ela não executa, falta algum arquivo no repositório: em geral, o leituras_turno.csv. Os dois comandos de saída foram testados com uma conta inventada. O list mostra a conta guardada; o logout apaga. Passe pelos computadores e confira.');

  s = novo('ATIVIDADE', DES);
  s.addText('Confira antes de chamar', { placeholder: 'title' });
  tabela(s, [['', 'O que precisa estar certo'], ['V1', 'Letra ou número fora da faixa não param a opção 1'], ['V2', 'LerQuantidade e LerTemperatura são métodos. O 8 e o 150 são constantes. Sei explicar'], ['V3', 'O README está na pasta de fora e responde às cinco perguntas'], ['V4', 'O repositório está no GitHub, privado, com os commits das quatro etapas'], ['V5', 'Nada falta enviar. A cópia clonada executa'], ['V6', 'Sem senha nem dado de pessoa real. Docente convidado. Saí da conta']], 0.6, 1.4, 12.1, [0.9, 11.2], { tam: 19.5, rowH: 0.56, negritoCol0: true });
  cartao(s, 0.6, 5.6, 12.1, 1.15, { line: C.accent3 });
  circuloIcone(s, 'FaImage', 0.85, 5.75, 0.85, C.accent3);
  txt(s, [{ text: 'Terminou antes? ', options: { bold: true, color: C.accent3 } }, { text: 'Atividade 6: a tela do programa no README, como na loja de jogos.' }], { x: 1.95, y: 5.6, w: 10.5, h: 1.15, fontSize: 21, valign: 'middle' });
  s.addNotes('Deixe este slide na tela no fim da AT05. CR05: "atende" com V3 e V4 (Critérios, seção 2). Hoje é a primeira conferência; o registro é na Aula 16, depois do ajuste. V1 e V2 preparam o CR04. Dado pessoal publicado é o primeiro ajuste a pedir, na hora e em particular. AT06, 15 min: antes do envio, confira se a captura não mostra o nome completo do aluno.');

  // ===== E7 — Fechamento (53 a 56)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('Usei um código de um site. Preciso dizer?', { placeholder: 'title' });
  tresAoLado(s, 1.55, 1.75, [['De um site', 'O que escrever no comentário?', 'FaGlobe', C.accent1], ['De um colega', 'Como agradecer?', 'FaHandshake', C.accent3], ['De uma IA', 'Você sabe explicar cada linha?', 'FaRobot', C.accent2]], 18.5);
  cartao(s, 0.6, 3.6, 12.1, 1.7, { fill: LAR, sombra: false });
  txt(s, 'Na Aula 16, alguém pergunta: “o que faz esta linha?”', { x: 0.95, y: 3.6, w: 11.4, h: 1.7, fontSize: 29, italic: true, bold: true, color: C.text2, align: 'center', valign: 'middle' });
  destaqueFinal(s, 'Um minuto em dupla: o que você responde?', 5.65, 1.05, 25);
  s.addNotes('E7, 4 min. Cidadania e Ética (PC p. 28). Um minuto em dupla e duas ou três respostas. Ponto de chegada: sim, dizer de onde veio, num comentário, e só usar o que entende. O colega é citado no README se concordar. Com uma ferramenta de IA vale o mesmo: siga as regras da escola e da empresa, e só entregue o que sabe explicar.');

  s = novo('CONTEUDO', FE);
  s.addText('O quadro e o que a gente aprendeu', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.4, 3.75, [['Preparar a apresentação', 'O ajuste do docente'], [], ['Tirar as letras que param', 'Escrever o README', 'Enviar para o GitHub']]);
  cartao(s, 8.3, 1.5, 4.4, 3.75);
  txt(s, 'Para levar', { x: 8.6, y: 1.65, w: 3.9, h: 0.5, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['O commit guarda, o push envia.', 'O clone traz tudo de volta.', 'O README responde a cinco perguntas.', 'Um método pode perguntar até valer.', 'Senha não entra no projeto.']), { x: 8.6, y: 2.2, w: 3.9, h: 2.95, fontSize: 17, paraSpaceAfter: 5 });
  destaqueFinal(s, 'Vai para Feito só o que cumpriu o “Pronto quando...”.', 5.6, 1.0, 22);
  s.addNotes('E7, 4 min. Cada grupo move os cartões. O da apresentação fica em A fazer. Recolha os quadros ou prenda na parede.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei dizer a diferença entre git commit e git push.', '', '', ''], ['2. Sei criar um repositório no GitHub e enviar um projeto.', '', '', ''], ['3. Sei escrever um README que responde às cinco perguntas.', '', '', ''], ['4. Sei dizer o que não pode ir para a nuvem.', '', '', ''], ['5. Meu Monitor de Turno está no GitHub, com README e o histórico inteiro.', '', '', '']],
    0.6, 1.5, 12.1, [7.9, 1.4, 1.4, 1.4], { tam: 19, rowH: 0.68 });
  [['Verde: sei fazer sozinho', C.accent3], ['Amarelo: sei com ajuda', 'B78900'], ['Vermelho: ainda não sei', C.accent4]].forEach((b, i) => chip(s, b[0], 0.6 + i * 4.1, 6.05, 3.85, b[1]));
  s.addNotes('E7, 4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha, junto com as folhas do portfólio. Antes de liberar a turma, confira nos computadores: a conta foi fechada no Git e no site.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: a apresentação', { placeholder: 'title' });
  s.addText('5 minutos para cada um: o problema, o programa executando, um trecho do código e o repositório.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaMicrophone', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Traga pronta uma frase: “O meu programa ajuda a supervisão a...”', { x: 0.8, y: 5.65, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 3 min. Aula 16 (plano de ensino, linha LOG-A016): entrega e apresentação da SA3, com avaliação prática e autoavaliação. A rubrica do CR04 e do CR06 é lida com a turma antes de ser usada. Quem não enviou hoje envia no início da aula. Peça que guardem a pasta LOG inteira.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
