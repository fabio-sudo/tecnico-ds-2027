// Gera a apresentação da Aula 14 de LOG (LOG-A014): Aula_014/Apresentacao.pptx
// Uso: node slides_log_a014.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código e saídas lidos dos programas testados (codigo_a014.py,
// .NET 10, 24/12/2026); fluxogramas reais do draw.io (capturas_a014.py); janelas do depurador do Visual Studio (captura real).
// As respostas das atividades e o código pronto da AT05 ficam só nas anotações e no gabarito (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_014');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a014_slides');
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
pres.title = 'LOG — Aula 14: o relatório do turno e o código limpo';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A014';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 14 — O relatório do turno e o código limpo · Metalúrgica Horizonte, pessoas e dados são fictícios';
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

// ---------- Aula 14: utilidades ----------
const ler = (arq) => fs.readFileSync(arq, 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n');
const semTopo = (l) => { while (l[0].trim() === '' || l[0].startsWith('//')) l.shift(); return l; };
const CF = (p) => semTopo(ler(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs')));
const EXEC = JSON.parse(fs.readFileSync(path.join(__dirname, 'build', 'a014', 'execucoes.json'), 'utf8')).programas;
const TELA = (nome, i = 0) => EXEC[nome].execucoes[i].tela.replace(/\n+$/, '').split('\n');   // saída real
const BLD = (n) => path.join(__dirname, 'build', 'a014_telas', n);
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

async function montar() {
  await carregarIcones();
  let s;
  const DEFEITO = CSVA('Arquivos_CSV', 'turno_com_defeito', 'leituras_turno.csv');
  if (DEFEITO.length !== 13 || !DEFEITO[8].includes('ERRO')) throw new Error('Dados lidos errados');

  // ===== E1 — Abertura (1 a 7)
  const AB = 'Abertura';
  pres.addSection({ title: AB });
  s = novo('ESCURO', AB);
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 14', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('O relatório que fica', { placeholder: 'title' });
  s.addText('Gravar num arquivo e deixar o código fácil de ler', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA3 — Monitor de turno: histórico de leituras das prensas', { x: 0.8, y: 6.55, w: 9.5, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Gravar', 'Não parar', 'Ser fácil de ler'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 16, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 4: 5 min. Aula no mesmo molde das anteriores: papel, jogo, treino com videogame e corrida e, depois, o Monitor. É a entrega da Etapa 3 da SA3. As respostas das atividades e o código pronto da AT05 ficam só nestas anotações e no gabarito: o PDF vai para os alunos.');

  s = novo('CONTEUDO', AB);
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomar', '15 min', 'O semáforo e o quadro', C.accent1, 'FaRedo'],
    ['Gravar', '25 min', 'Do vetor para o arquivo', C.accent3, 'FaSave'],
    ['Jogo', '25 min', 'A caixa misteriosa', C.accent3, 'FaBox'],
    ['Placar', '40 min', 'O código sujo fica limpo', C.accent3, 'FaBroom'],
    ['Corrida', '30 min', 'A largada queimada', C.accent3, 'FaRunning'],
    ['Relatório', '75 min', 'A Etapa 3 da SA3', C.accent2, 'FaIndustry'],
    ['Fechar', '15 min', 'A verdade no relatório', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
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
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['A súmula do jogo', 'Papel, individual', '10 min', 'FaClipboardList', C.accent3],
    ['A caixa misteriosa', 'Duas duplas', '18 min', 'FaBox', C.accent1],
    ['O placar sujo fica limpo', 'Visual Studio, junto', '40 min', 'FaBroom', C.accent3],
    ['A largada queimada', 'Visual Studio, junto', '30 min', 'FaRunning', C.accent3],
    ['O relatório do turno', 'Individual e em dupla', '65 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 14, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 18, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  destaqueFinal(s, 'No fim da aula, a Etapa 3 está entregue: o Monitor lê, avisa e grava.', 5.5, 0.95, 21);
  s.addNotes('Quem terminar a AT05 antes faz a AT06 (a linha passa na inspeção?). Quem travar usa a AT07 (roteiro com telas), por indicação do docente. A avaliação de hoje é formativa, no portfólio, Etapa 3.');

  s = novo('CONTEUDO', AB);
  s.addText('O que o semáforo da Aula 13 mostrou', { placeholder: 'title' });
  tabela(s, [['A frase', 'Para lembrar'], ['1. Achar uma linha e um campo', 'As duas contagens começam em 0. A linha 0 é o cabeçalho'], ['2. Ler e cortar', 'ReadAllLines traz as linhas. Split corta uma delas'], ['3. Número com ponto', 'CultureInfo.InvariantCulture na conversão'], ['4. O arquivo existe?', 'File.Exists antes de ler'], ['5. O Monitor lê o arquivo', 'Opção 4, com o total 5 no turno A']],
    0.6, 1.5, 12.1, [4.6, 7.5], { tam: 20, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, 'Vamos rever a frase que teve mais vermelhos.', 5.85, 0.95, 22);
  s.addNotes('E1, 5 min com os slides 1 a 3. Reveja só a frase com mais vermelhos, com um exemplo curto no quadro. Se for a 1, escreva um arquivo de três linhas e peça linhas[2] e campos[0]. Não reveja as cinco.');

  s = novo('CONTEUDO', AB);
  s.addText('E se a supervisão quiser guardar?', { placeholder: 'title' });
  consoleTela(s, trecho(TELA('PontoDePartida_Aula13'), 'Opção: 4', 'Alertas'), 0.6, 1.5, 8.0, 2.75, 14.5);
  s.addShape(pres.shapes.RIGHT_ARROW, { x: 8.75, y: 2.5, w: 0.75, h: 0.75, fill: { color: C.accent2 }, line: { type: 'none' }, objectName: 'Seta: o programa fecha' });
  cartao(s, 9.65, 1.5, 3.05, 2.75, { line: C.accent4 });
  circuloIcone(s, 'FaTimes', 10.7, 1.75, 0.95, C.accent4);
  txt(s, 'O programa fechou. A tabela sumiu.', { x: 9.85, y: 2.8, w: 2.65, h: 1.3, fontSize: 18, bold: true, color: C.accent4, align: 'center', valign: 'middle' });
  tresAoLado(s, 4.55, 1.15, [['Copiar à mão?', 'Demora e dá erro.', 'FaPencilAlt', C.accent5], ['Tirar foto?', 'Não dá para usar os números.', 'FaCamera', C.accent5], ['Gravar', 'O programa escreve o arquivo.', 'FaSave', C.accent3]], 15.5);
  destaqueFinal(s, 'E tem outro problema: e se o sensor falhar e o arquivo vier com defeito?', 5.95, 0.85, 21);
  s.addNotes('E1, 3 min. É a pergunta que ficou no fim da Aula 13. A tela é a do ponto de partida (execução real, turno A). Pergunte como a turma guardaria a tabela hoje. A segunda pergunta, a do arquivo com defeito, fica aberta: é a AT04.');

  s = novo('CONTEUDO', AB);
  s.addText('O quadro: fechar a Etapa 3', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.9, 3.75, [['Gravar o relatório', 'Linha com defeito no arquivo', '?'], [], ['Ler o arquivo do coletor', 'Avisar se o arquivo faltar', 'Commit da Aula 13']]);
  passos(s, ['O que ficou em Fazendo na última aula?', 'Escreva os cartões que faltam', 'Cada um com verbo e “Pronto quando...”'], 8.8, 1.5, 3.9, 1.12, 1.31, 15.5);
  destaqueFinal(s, [{ text: 'Etapa 3: ', options: { bold: true, color: C.accent2 } }, { text: 'a entrega é hoje. O Monitor grava o relatório, e a folha do portfólio é preenchida.' }], 5.6, 1.1, 18.5);
  s.addNotes('E1, 4 min. Exemplos de cartões, se o grupo travar: Gravar o relatório; Avisar a linha com defeito; Organizar as contas em métodos; Revisar o código de um colega; Fazer o commit da Etapa 3. A lista com "Pronto quando" está no Guia do Docente, seção 3, E1.');

  s = novo('CONTEUDO', AB);
  s.addText('Prepare a pasta da aula', { placeholder: 'title' });
  passos(s, ['Crie a pasta LOG\\Aula14', 'Copie para ela os arquivos do .zip da aula', 'Abra o seu SA3_MonitorDeTurno: a opção 4 lê o arquivo?'], 0.6, 1.6, 6.6, 1.05, 1.3, 19);
  cartao(s, 7.6, 1.6, 5.1, 3.65);
  circuloIcone(s, 'FaFolderOpen', 7.9, 1.85, 0.8, C.accent1);
  txt(s, 'LOG', { x: 8.9, y: 1.85, w: 3.5, h: 0.8, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: '├── Aula14', options: { bold: true, color: C.accent1, breakLine: true } }, { text: '│     os treinos e os CSV', options: { breakLine: true } }, { text: '│', options: { breakLine: true } },
    { text: '└── SA3_MonitorDeTurno', options: { bold: true, color: C.accent2, breakLine: true } }, { text: '      o projeto continua aqui' }], { x: 7.95, y: 2.85, w: 4.6, h: 2.2, fontFace: 'Courier New', fontSize: 15, paraSpaceAfter: 3 });
  destaqueFinal(s, 'O seu Monitor ainda não lê o arquivo? Avise agora. O docente tem um ponto de partida.', 5.6, 1.1, 19.5);
  s.addNotes('E1, 3 min. No .zip: 6 exemplos, os pontos de partida da AT03 e da AT04 e a pasta Arquivos_CSV, com quatro turnos. Quem não terminou a Aula 13: copie o Program.cs e o leituras_turno.csv de Material_do_Docente/PontoDePartida_Aula13 para o projeto do aluno, marque Copiar sempre e grave um commit.');

  // ===== E2 — Gravar (8 a 16)
  const GR = 'Gravar no arquivo';
  pres.addSection({ title: GR });
  s = novo('CONTEUDO', GR);
  s.addText('A tela some, o arquivo fica', { placeholder: 'title' });
  [['Console.WriteLine', 'Fala. Quem não estava ali não ouviu.', 'FaBullhorn', C.accent1], ['File.WriteAllLines', 'Escreve. Dá para ler amanhã.', 'FaFileAlt', C.accent2]].forEach((b, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.55, 5.95, 3.7, { line: b[3] });
    circuloIcone(s, b[2], x + 2.2, 1.85, 1.55, b[3]);
    txt(s, b[0], { x: x + 0.3, y: 3.55, w: 5.35, h: 0.6, fontSize: 25, bold: true, fontFace: 'Courier New', color: b[3], align: 'center', valign: 'middle' });
    txt(s, b[1], { x: x + 0.3, y: 4.2, w: 5.35, h: 0.8, fontSize: 20, align: 'center', valign: 'top' });
  });
  destaqueFinal(s, 'Gravar não mostra nada na tela. Mostrar não grava nada no arquivo.', 5.6, 1.1, 24);
  s.addNotes('E2, 1 min. A súmula do jogo é um bom exemplo: o placar do ginásio apaga, a súmula fica. São duas ações diferentes, e o programa de hoje faz as duas.');

  s = novo('CONTEUDO', GR);
  s.addText('Gravar: cada lugar do vetor vira uma linha', { placeholder: 'title' });
  codigo(s, ['File.WriteAllLines("sumula.txt", sumula);'], 0.6, 1.4, 12.1, 0.9, 24, 'middle');
  await imagem(s, AI('vetor_vira_arquivo.png'), 0.6, 2.5, 7.6, 3.2, 'Os quatro lugares do vetor sumula viram as quatro linhas do arquivo sumula.txt', { moldura: false });
  tresCartoes(s, 8.4, 4.3, 2.5, 1.08, 0.98, [['Primeiro o nome', 'depois o vetor', 'FaSignature', C.accent1], ['Não existe?', 'o programa cria', 'FaPlusCircle', C.accent3], ['Já existe?', 'grava por cima', 'FaExclamationTriangle', C.accent4]], 15.5);
  destaqueFinal(s, 'É como salvar o jogo sempre no mesmo lugar: fica só a última partida.', 5.95, 0.85, 22);
  s.addNotes('E2, 2 min. É o caminho de volta do ReadAllLines da Aula 13: lá, o arquivo vira vetor; aqui, o vetor vira arquivo. Exemplo: Codigo_Fonte/Exemplo_GravarArquivo. Existe também o File.AppendAllLines, que acrescenta no fim. Hoje não precisamos dele.');

  s = novo('CONTEUDO', GR);
  s.addText('O texto que cresce', { placeholder: 'title' });
  codigo(s, trecho(CF('Exemplo_TextoQueCresce'), 'int[] pontos', '}').map(semNota), 0.6, 1.45, 6.3, 3.0, 16.5, 'middle');
  await imagem(s, AI('texto_que_cresce.png'), 7.1, 1.45, 5.6, 3.0, 'A variável linha começa com Time Azul: e ganha 25, depois 23, depois 27', { moldura: false });
  tabela(s, [['Acumulador', 'Começa com', 'A cada volta'], ['de número', '0', 'soma = soma + valor'], ['de texto', 'o começo da linha', 'linha = linha + pedaço']], 0.6, 4.65, 7.4, [2.0, 2.5, 2.9], { tam: 17, rowH: 0.42, negritoCol0: true });
  cartao(s, 8.3, 4.65, 4.4, 1.3, { fill: LAR, sombra: false });
  txt(s, 'Monte primeiro. Depois mostre e grave.', { x: 8.6, y: 4.65, w: 3.85, h: 1.3, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, 'Para o arquivo, a linha precisa estar inteira dentro de uma variável.', { x: 0.6, y: 6.25, w: 12.1, h: 0.5, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E2, 2 min. Na tabela das prensas, a gente mostrava um pedaço de cada vez, com Console.Write. O arquivo recebe linhas inteiras. A saída é o acumulador, que a turma já conhece da Aula 10: a diferença é que ele emenda texto. Tela do exemplo: Time Azul:  25  23  27.');

  aberturaAtividade(GR, { n: 1, titulo: 'A súmula do jogo', formato: 'AT01 · individual, no papel · 10 min', icone: 'FaPencilAlt',
    ensinado: ['O que vai para o arquivo, linha por linha', 'O texto que cresce dentro do laço', 'O que acontece ao gravar duas vezes'],
    ferramenta: ['Papel e lápis', 'Caderno, AT01', 'Sem computador'],
    esperado: ['O arquivo escrito no papel', 'A diferença entre mostrar e gravar', 'Perceber que a gravação é por cima'],
    conduzir: 'Parte A, o arquivo no papel (4 min); Parte B, o texto que cresce (3); Parte C, gravar duas vezes (3).',
    notas: 'E2, 10 min. Respostas: Parte A, as quatro linhas da súmula; na tela, nada. Parte B, Azul: 1 / Azul: 1 0 / Azul: 1 0 2. Parte C, 2 linhas: Azul 2 e Verde 0. O Azul 1 se perdeu: a segunda gravação foi por cima.' });

  s = novo('ATIVIDADE', GR);
  s.addText('Parte A: o arquivo no papel', { placeholder: 'title' });
  codigo(s, ['string[] sumula = new string[4];', 'sumula[0] = "SÚMULA DO JOGO";', 'sumula[1] = "Time Azul: 3 gols";', 'sumula[2] = "Time Verde: 2 gols";', 'sumula[3] = "Cartões: 1";', '', 'File.WriteAllLines("sumula.txt", sumula);'], 0.6, 1.5, 7.0, 3.5, 18, 'middle');
  arquivoTexto(s, 'sumula.txt', [' ', ' ', ' ', ' '], 7.9, 1.5, 4.8, 0.72, { numeros: false });
  destaqueFinal(s, 'E na tela: o que aparece quando este programa executa?', 5.5, 1.1, 26);
  s.addNotes('4 min. Respostas (execução real): o arquivo tem quatro linhas, uma para cada lugar do vetor. Na tela, nada: não há Console.WriteLine. É a pergunta que mais gera dúvida. Pergunte: como quem usa saberia que o arquivo foi gravado? O programa precisa avisar.');

  s = novo('ATIVIDADE', GR);
  s.addText('Partes B e C: crescer e gravar por cima', { placeholder: 'title' });
  txt(s, 'Parte B', { x: 0.6, y: 1.35, w: 5.9, h: 0.42, fontSize: 19, bold: true, color: C.accent1, valign: 'middle' });
  codigo(s, ['int[] gols = { 1, 0, 2 };', 'string linha = "Azul:";', '', 'for (int i = 0; i < gols.Length; i++)', '{', '    linha = linha + $" {gols[i]}";', '}'], 0.6, 1.8, 5.95, 2.6, 15, 'middle');
  tabela(s, [['i', 'linha, no fim da volta'], ['começo', 'Azul:'], ['0', ''], ['1', ''], ['2', '']], 0.6, 4.6, 5.95, [1.3, 4.65], { tam: 16, rowH: 0.42, negritoCol0: true });
  txt(s, 'Parte C', { x: 6.75, y: 1.35, w: 5.9, h: 0.42, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  codigo(s, ['string[] placar = new string[2];', '', 'placar[0] = "Azul 1";', 'placar[1] = "Verde 0";', 'File.WriteAllLines("placar.txt", placar);', '', 'placar[0] = "Azul 2";', 'File.WriteAllLines("placar.txt", placar);'], 6.75, 1.8, 5.95, 2.9, 15, 'middle');
  cartao(s, 6.75, 4.95, 5.95, 1.75);
  txt(s, lista(['Quantas linhas o arquivo tem no fim?', 'O que está escrito nele?', 'Onde foi parar o Azul 1?']), { x: 7.05, y: 4.95, w: 5.4, h: 1.75, fontSize: 19, valign: 'middle', paraSpaceAfter: 5 });
  s.addNotes('6 min, 3 para cada parte. Respostas (execução real). Parte B: Azul: 1; Azul: 1 0; Azul: 1 0 2. Parte C: 2 linhas, Azul 2 e Verde 0; o Azul 1 se perdeu, porque a segunda gravação foi por cima. Quem responde 4 linhas pensou que o arquivo acumula.');

  const DEM = DOCC('Demonstracao_Sumula');
  s = novo('CONTEUDO', GR);
  s.addText('Da tela para o arquivo', { placeholder: 'title' });
  codigo(s, semVazias(DEM.slice(DEM.findIndex((l) => l.startsWith('Console.WriteLine("SÚMULA')))), 0.6, 1.45, 7.0, 3.75, 15.5, 'middle');
  consoleTela(s, TELA('Demonstracao_Sumula'), 7.9, 1.45, 4.8, 1.75, 19);
  cartao(s, 7.9, 3.45, 4.8, 1.75, { line: C.accent2 });
  txt(s, [{ text: 'Hoje, a súmula só aparece', options: { bold: true, color: C.accent2, fontSize: 20, breakLine: true } }, { text: 'Cada Write mostra um pedaço da linha.' }], { x: 8.2, y: 3.45, w: 4.3, h: 1.75, fontSize: 18, valign: 'middle', paraSpaceAfter: 4 });
  destaqueFinal(s, 'O que precisa mudar para estas três linhas irem para um arquivo?', 5.55, 1.1, 24);
  s.addNotes('Demonstração do docente, 10 min com os slides 15 e 16. Abra Material_do_Docente/Demonstracao_Sumula e execute. É a tabela da Aula 12, com os pontos de cada set. Antes de mexer, deixe a turma responder à pergunta do rodapé.');

  s = novo('CONTEUDO', GR);
  s.addText('Três trocas e duas linhas novas', { placeholder: 'title' });
  tabela(s, [['', 'Antes: mostrava', 'Agora: monta'], ['1', 'Console.WriteLine("SÚMULA DO JOGO");', 'sumula[0] = "SÚMULA DO JOGO";'], ['2', 'Console.Write($"{sets[time, set],4}");', 'linha = linha + $"{sets[time, set],4}";'], ['3', 'Console.WriteLine();', 'sumula[time + 1] = linha;']], 0.6, 1.45, 12.1, [0.5, 5.7, 5.9], { tam: 16.5, rowH: 0.56, negritoCol0: true });
  codigo(s, ['File.WriteAllLines("sumula.txt", sumula);', 'Console.WriteLine("Súmula gravada em sumula.txt.");'], 0.6, 3.95, 7.4, 1.15, 16, 'middle');
  consoleTela(s, TELA('Demonstracao_Sumula_pronta'), 8.3, 3.95, 4.4, 1.85, 15);
  txt(s, 'No fim, gravar e avisar.', { x: 0.6, y: 5.2, w: 7.4, h: 0.5, fontSize: 18, bold: true, color: C.accent3, valign: 'middle' });
  destaqueFinal(s, 'A tela e o arquivo ficam iguais: os dois saem do mesmo vetor.', 6.0, 0.8, 22);
  s.addNotes('Demonstração. A ordem, ao vivo: criar string[] sumula = new string[3]; trocar o título; criar string linha = com o nome do time, no lugar do primeiro Write; trocar o Write dos sets; guardar a linha; depois do laço, percorrer o vetor mostrando; gravar; avisar. Versão pronta em Gabaritos/Codigo/Demonstracao_Sumula_pronta. O tamanho do vetor é 3: o título e dois times.');

  s = novo('CONTEUDO', GR);
  s.addText('Onde o arquivo aparece?', { placeholder: 'title' });
  await imagem(s, AI('onde_fica_o_relatorio.png'), 0.6, 1.45, 7.6, 4.2, 'A pasta do projeto: dentro de bin, Debug, net10.0 ficam o leituras_turno.csv, copiado do projeto, e o relatorio_turno.txt, gravado pelo programa', { moldura: false });
  passos(s, ['Gerenciador de Soluções: Mostrar Todos os Arquivos', 'Abra bin, Debug e net10.0', 'Duplo clique no arquivo'], 8.5, 1.45, 4.2, 1.2, 1.4, 16);
  destaqueFinal(s, 'O programa grava na pasta em que ele roda. O Git não guarda essa pasta.', 5.95, 0.85, 22);
  s.addNotes('Demonstração, 2 min. A figura já mostra o Monitor, mas a pasta é a mesma da súmula. Guia do Visual Studio, seção 20. O arquivo lido precisa do Copiar sempre; o gravado nasce lá e não precisa de nada. O .gitignore deixa a pasta bin fora do commit: o relatório pode ser gerado de novo. O caminho do botão segue a documentação da Microsoft e precisa ser conferido no laboratório (PEN-05).');

  // ===== E3 — O método (17 a 23)
  const ME = 'Uma tarefa com nome';
  pres.addSection({ title: ME });
  s = novo('CONTEUDO', ME);
  s.addText('A mesma conta, três vezes', { placeholder: 'title' });
  codigo(s, ['Console.WriteLine($"Time Azul: {5 * 3 + 2} pontos");', 'Console.WriteLine($"Time Verde: {4 * 3 + 4} pontos");', 'Console.WriteLine($"Time Branco: {6 * 3 + 0} pontos");'], 0.6, 1.5, 12.1, 1.75, 20, 'middle');
  tresAoLado(s, 3.55, 1.5, [['O que é o 3?', 'Quem lê precisa adivinhar.', 'FaQuestion', C.accent1], ['E se mudar?', 'Vitória passa a valer 2: três lugares para mexer.', 'FaPen', C.accent2], ['E com 20 times?', 'Vinte linhas quase iguais.', 'FaCopy', C.accent4]], 16.5);
  destaqueFinal(s, 'E se a conta fosse escrita uma vez só, com um nome?', 5.5, 1.1, 28);
  s.addNotes('E3, 2 min. O programa funciona: 17, 16 e 18 pontos (execução real). O problema não é a resposta, é a manutenção. No campeonato, vitória vale 3 pontos e empate vale 1.');

  s = novo('CONTEUDO', ME);
  s.addText('O método: uma tarefa com nome', { placeholder: 'title' });
  await imagem(s, AI('metodo_maquina.png'), 0.6, 1.4, 7.4, 2.9, 'O método CalcularPontos como uma máquina: entram 5 vitórias e 2 empates, e sai 17', { moldura: false });
  tresCartoes(s, 8.3, 4.4, 1.4, 1.0, 0.9, [['Você já usa', 'WriteLine, Exists, ToInt32', 'FaCheck', C.accent3], ['Alguém escreveu', 'e deu um nome', 'FaUserEdit', C.accent1], ['Agora é você', 'que escreve', 'FaLaptopCode', C.accent2]], 16);
  codigo(s, ['Console.WriteLine($"Time Azul: {CalcularPontos(5, 2)} pontos");', 'Console.WriteLine($"Time Verde: {CalcularPontos(4, 4)} pontos");', 'Console.WriteLine($"Time Branco: {CalcularPontos(6, 0)} pontos");'], 0.6, 4.5, 12.1, 1.4, 17.5, 'middle');
  txt(s, 'Entra a fruta, sai o suco. Você não precisa abrir a máquina para usar.', { x: 0.6, y: 6.15, w: 12.1, h: 0.6, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E3, 2 min. O 5 vai para vitorias, e o 2 vai para empates, na ordem. A resposta volta para o lugar da chamada. Projeto: Codigo_Fonte/Exemplo_MetodoPontos.');

  s = novo('CONTEUDO', ME);
  s.addText('O método por dentro', { placeholder: 'title' });
  await imagem(s, AI('partes_do_metodo.png'), 0.6, 1.4, 7.5, 3.7, 'As partes do método: int é o tipo da resposta; CalcularPontos é o nome, com verbo; int vitorias e int empates são o que ele precisa receber; return devolve a resposta', { moldura: false });
  tresCartoes(s, 8.4, 4.3, 1.4, 1.26, 1.14, [['Nome com verbo', 'e letra maiúscula', 'FaSignature', C.accent1], ['Os dados entram', 'pelos parênteses', 'FaSignInAlt', C.accent2], ['A resposta sai', 'pelo return', 'FaSignOutAlt', C.accent3]], 16.5);
  destaqueFinal(s, [{ text: 'Onde escrever? ', options: { bold: true, color: C.accent2 } }, { text: 'No fim do Program.cs. O programa só executa o método quando ele é chamado.' }], 5.55, 1.1, 21);
  s.addNotes('E3, 3 min. int, o tipo da resposta, combina com a variável que recebe. O return é a última linha. O valor fixo (PontosPorVitoria) fica no começo do programa, e o método enxerga. O dado que muda entra pelos parênteses. As variáveis de dentro só existem dentro. Não entre em static, sobrecarga ou parâmetros por referência: estão fora do recorte (LOG-SA3, seção 17).');

  aberturaAtividade(ME, { n: 2, titulo: 'A caixa misteriosa', formato: 'AT02 · jogo, dupla contra dupla · 18 min', icone: 'FaBox',
    ensinado: ['O método recebe valores e devolve uma resposta', 'Dá para usar sem saber como é por dentro', 'Um bom nome começa com verbo'],
    ferramenta: ['Quatro cartas por dupla', 'O registro, no caderno', 'Sem computador'],
    esperado: ['Testar valores diferentes antes de responder', 'Descobrir a regra da caixa', 'Propor um nome que diga o que ela faz'],
    conduzir: 'regras e treino (3 min); 6 rodadas de 2 minutos (12); fechamento, com as três perguntas (3).',
    notas: 'E3, 18 min. As cartas estão em Atividades/Cartas_Caixa_Misteriosa_AT02.pdf: a Dupla 1 fica com A, C, E e G; a Dupla 2, com B, D, F e H. Respostas: A dobro; B o maior; C pontos do campeonato; D quantos chegaram a 70; E perímetro; F saldo de gols; G nível, 1 para cada 100 pontos; H saudação. Os nomes sugeridos estão no Gabarito, seção 2. O resultado é só do jogo.' });

  s = novo('ATIVIDADE', ME);
  s.addText('As regras do jogo', { placeholder: 'title' });
  passos(s, ['Joguem em quatro. Não mostrem as cartas', 'A dupla dona da caixa diz só o que entra e o que sai', 'A outra dupla chama: “Caixa de 3 e 8”', 'Até 4 chamadas. Anotem tudo', 'Digam o que a caixa faz e que nome ela merece'], 0.6, 1.5, 7.3, 0.86, 1.02, 19);
  [['2', 'pontos: a regra certa', C.accent1], ['1', 'ponto: nome com verbo, que diz o que ela faz', C.accent2]].forEach((b, i) => {
    const y = 1.5 + i * 1.75;
    cartao(s, 8.2, y, 4.5, 1.55);
    selo(s, b[0], 8.45, y + 0.33, 0.9, b[2]);
    txt(s, b[1], { x: 9.6, y, w: 2.95, h: 1.55, fontSize: 19, bold: true, color: b[2], valign: 'middle' });
  });
  cartao(s, 8.2, 5.0, 4.5, 1.44, { fill: LAR, sombra: false });
  txt(s, 'Experimentem o 0, um número grande e dois iguais.', { x: 8.5, y: 5.0, w: 3.95, h: 1.44, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('2 min. Forme os quartetos antes de explicar. Turma com número ímpar de duplas: um trio de duplas joga em rodízio, ou o docente faz a dupla que falta. São 6 rodadas de 2 minutos: avise a troca em voz alta. As cartas G e H são as mais rápidas; a D é a mais difícil.');

  s = novo('ATIVIDADE', ME);
  s.addText('Treino: o que esta caixa faz?', { placeholder: 'title' });
  maquina(s, 0.6, 1.5, 7.2, 1.0, 'Caixa', '4', '14');
  maquina(s, 0.6, 2.75, 7.2, 1.0, 'Caixa', '0', '10');
  maquina(s, 0.6, 4.0, 7.2, 1.0, 'Caixa', '50', '60');
  codigo(s, ['int Caixa(int x)', '{', '    return x + 10;', '}'], 8.2, 1.5, 4.5, 1.9, 18, 'middle');
  tresCartoes(s, 8.2, 4.5, 3.65, 0.73, 0.65, [['Caixa', '', 'FaTimes', C.accent4], ['SomarDez', '', 'FaCheck', C.accent3]], 17);
  destaqueFinal(s, 'O nome Caixa não ajuda. E o x? Que nome você daria?', 5.55, 1.1, 25);
  s.addNotes('1 min, com a turma toda. É o exemplo do caderno. Mostre as três chamadas, pergunte a regra e, depois, o nome. Para o x: numero, ou pontos, se for o bônus de um jogo. O nome certo depende do que o programa faz com ele.');

  s = novo('ATIVIDADE', ME);
  s.addText('Depois do jogo', { placeholder: 'title' });
  [['Foi preciso saber como a caixa faz a conta por dentro?', 'FaEyeSlash', C.accent1], ['Na carta, os valores se chamam x e y. Que nomes seriam melhores?', 'FaSpellCheck', C.accent2], ['Qual palavra do código faz a resposta sair da caixa?', 'FaSignOutAlt', C.accent3]].forEach((b, i) => {
    const y = 1.5 + i * 1.35;
    cartao(s, 0.6, y, 12.1, 1.18);
    circuloIcone(s, b[1], 0.9, y + 0.19, 0.8, b[2]);
    txt(s, b[0], { x: 2.0, y, w: 10.4, h: 1.18, fontSize: 23, valign: 'middle' });
  });
  destaqueFinal(s, 'Quem usa o método só vê o nome. Por isso o nome é tão importante.', 5.7, 1.0, 24);
  s.addNotes('3 min. Respostas: não foi preciso; depende da carta, como golsFeitos e golsSofridos na F; return. Peça a um quarteto o melhor nome que surgiu. Se alguém propôs um nome sem verbo, como Dobro, pergunte: o que a caixa faz com o número?');

  // ===== E4 — Código limpo (24 a 33)
  const LI = 'O código limpo';
  pres.addSection({ title: LI });
  s = novo('CONTEUDO', LI);
  s.addText('Código limpo: três regras', { placeholder: 'title' });
  [['1', 'O nome diz o que é', 'p, n, a', 'pontos, nomes, total', C.accent1], ['2', 'Sem número mágico', 'if (a >= 1000)', 'if (total >= PontosParaPassar)', C.accent2], ['3', 'Método curto, uma tarefa', 'o bloco copiado 3 vezes', 'SomarPontos(pontos, jogador)', C.accent3]].forEach((b, i) => {
    const y = 1.45 + i * 1.4;
    cartao(s, 0.6, y, 12.1, 1.22);
    selo(s, b[0], 0.82, y + 0.24, 0.74, b[4]);
    txt(s, b[1], { x: 1.8, y, w: 3.3, h: 1.22, fontSize: 21, bold: true, color: b[4], valign: 'middle' });
    txt(s, b[2], { x: 5.1, y, w: 2.9, h: 1.22, fontFace: 'Courier New', fontSize: 15, color: C.accent4, valign: 'middle' });
    s.addShape(pres.shapes.RIGHT_ARROW, { x: 8.05, y: y + 0.41, w: 0.45, h: 0.4, fill: { color: C.accent5 }, line: { type: 'none' }, objectName: 'Seta: do sujo para o limpo' });
    txt(s, b[3], { x: 8.65, y, w: 3.95, h: 1.22, fontFace: 'Courier New', fontSize: 15, bold: true, color: C.accent3, valign: 'middle' });
  });
  destaqueFinal(s, 'Código limpo: outra pessoa entende sem pedir explicação.', 5.8, 1.0, 25);
  s.addNotes('E4, parte dos 5 min do passo 1. As três regras são as do critério CR04 da SA3: nomes significativos, sem números mágicos e métodos curtos com uma responsabilidade. A constante já é conhecida da Aula 4. O 0 que começa um contador e o 1 que soma um não são mágicos.');

  aberturaAtividade(LI, { n: 3, titulo: 'O placar sujo fica limpo', formato: 'AT03 · individual, junto com o docente · 40 min', icone: 'FaLaptopCode',
    ensinado: ['Trocar nomes ruins sem quebrar o programa', 'Escrever e chamar um método', 'Gravar o resultado num arquivo'],
    ferramenta: ['Visual Studio', 'Projeto AT03_PlacarDaFinal', 'Guia do Visual Studio, seções 20 e 21'],
    esperado: ['A mesma tela depois de cada mudança', 'Uma conta só, com nome', 'O arquivo placar.txt'],
    conduzir: 'ler o código sujo (5), os nomes (7), a constante (5), o método (13), o arquivo (10).',
    notas: 'E4, 40 min. Respostas: Bia 950, fora; Leo 1150 e Nina 1100, passaram. n são os nomes, p os pontos, 1000 é o mínimo para passar; o bloco se repete 3 vezes. SomarPontos recebe a matriz de pontos e o número do jogador, e devolve o total. O arquivo tem 4 linhas. Com 900, muda 1 lugar, e a Bia também passa. Código no Gabarito, seção 3.' });

  const SUJO = CF('AT03_PlacarDaFinal');
  s = novo('ATIVIDADE', LI);
  s.addText('Passo 1: ler o código sujo', { placeholder: 'title' });
  codigo(s, trecho(SUJO, 'int a = p', '}').concat(SUJO.slice(SUJO.findIndex((l) => l === 'else'), SUJO.findIndex((l) => l === 'else') + 4)), 0.6, 1.5, 7.9, 3.35, 16, 'middle');
  tresCartoes(s, 8.8, 3.9, 1.5, 1.16, 1.03, [['O que é n?', '', 'FaQuestion', C.accent1], ['O que é p?', '', 'FaQuestion', C.accent1], ['Por que 1000?', '', 'FaQuestion', C.accent2]], 18);
  destaqueFinal(s, 'Funciona. E este bloco aparece mais duas vezes, quase igual.', 5.15, 0.8, 22);
  txt(s, 'Execute e anote: quem passou para a final?', { x: 0.6, y: 6.2, w: 12.1, h: 0.5, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('5 min, com o slide 24. Bia 950, fora; Leo 1150, passou; Nina 1100, passou (execução real). Deixe a turma tentar ler antes de explicar. A graça é o incômodo: o programa funciona e ninguém entende.');

  s = novo('ATIVIDADE', LI);
  s.addText('Passos 2 e 3: nomes e constante', { placeholder: 'title' });
  parte(s, 0.6, 'Passo 2 · 7 min', 'Renomear', ['Clique em n. Ctrl + R, duas vezes', 'Digite nomes e tecle Enter', 'Faça o mesmo com p: pontos', 'Execute: a tela mudou?'], C.accent1, 5.95, 21);
  cartao(s, 0.9, 5.2, 5.35, 1.3, { fill: LAR, sombra: false });
  txt(s, 'Trocar à mão deixa algum para trás. O Renomear troca todos.', { x: 1.15, y: 5.2, w: 4.85, h: 1.3, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  parte(s, 6.75, 'Passo 3 · 5 min', 'O número com nome', [' '], C.accent2, 5.95, 21);
  s.addShape(pres.shapes.RECTANGLE, { x: 6.95, y: 2.3, w: 5.55, h: 0.6, fill: { color: 'FFFFFF' }, line: { type: 'none' }, objectName: 'Fundo' });
  codigo(s, ['const int PontosParaPassar = 1000;'], 7.0, 2.4, 5.45, 0.85, 16, 'middle');
  txt(s, lista(['No começo do programa, depois do comentário', 'Troque os três 1000 pela constante', 'Execute: a tela mudou?']), { x: 7.05, y: 3.5, w: 5.35, h: 2.6, fontSize: 21, paraSpaceAfter: 9 });
  s.addNotes('12 min. Nas duas vezes, a tela não muda: isso é refatorar. O atalho Ctrl + R, Ctrl + R é o do perfil padrão do Visual Studio (documentação da Microsoft); se não funcionar, botão direito na variável, Renomear. Guia do Visual Studio, seção 21. Pergunte: por que executar depois de cada mudança? Porque, se quebrar, a gente sabe o que foi.');

  const LIMPO = GABC('AT03_PlacarDaFinal_solucao');
  s = novo('ATIVIDADE', LI);
  s.addText('Passo 4: escrever o método', { placeholder: 'title' });
  codigo(s, ['const int Fases = 3;'], 0.6, 1.45, 7.6, 0.62, 17, 'middle');
  codigo(s, semVazias(trecho(LIMPO, 'int SomarPontos(', '}')), 0.6, 2.25, 7.6, 3.45, 16.5, 'middle');
  tresCartoes(s, 8.5, 4.2, 1.45, 1.42, 1.28, [['Recebe', 'o quê? Olhe os parênteses', 'FaSignInAlt', C.accent2], ['Faz', 'uma tarefa só: soma', 'FaCogs', C.accent1], ['Devolve', 'o quê? Olhe o return', 'FaSignOutAlt', C.accent3]], 17);
  destaqueFinal(s, 'O método fica no fim do programa. A constante, no começo.', 5.95, 0.8, 23);
  s.addNotes('13 min com o próximo slide. O código está no caderno: o aluno copia, para treinar as partes. Recebe a matriz de pontos e o número do jogador; devolve o total. Depois de escrever, execute: nada muda, e o Visual Studio avisa que o método não é usado (CS8321). Ele só trabalha quando é chamado. Erros comuns: falta do return ou return dentro do laço (CS0161).');

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 4: chamar o método', { placeholder: 'title' });
  codigo(s, ['for (int jogador = 0; jogador < nomes.Length; jogador++)', '{', '    int total = SomarPontos(pontos, jogador);', '    string situacao = "fora";', '', '    if (total >= PontosParaPassar)', '    {', '        situacao = "passou";', '    }', '', '    Console.WriteLine($"{nomes[jogador]}: {total} pontos - {situacao}");', '}'], 0.6, 1.45, 9.2, 4.15, 14, 'middle');
  cartao(s, 10.05, 1.45, 2.65, 1.95, { line: C.accent4 });
  txt(s, [{ text: 'Saem', options: { bold: true, color: C.accent4, fontSize: 20, breakLine: true } }, { text: 'os três blocos repetidos' }], { x: 10.25, y: 1.45, w: 2.3, h: 1.95, fontSize: 18, valign: 'middle' });
  cartao(s, 10.05, 3.65, 2.65, 1.95, { line: C.accent3 });
  txt(s, [{ text: 'Entra', options: { bold: true, color: C.accent3, fontSize: 20, breakLine: true } }, { text: 'um laço, com uma chamada' }], { x: 10.25, y: 3.65, w: 2.3, h: 1.95, fontSize: 18, valign: 'middle' });
  destaqueFinal(s, 'Leia em voz alta. Se entrar mais um jogador, o que muda no laço?', 5.9, 0.85, 23);
  s.addNotes('Continuação dos 13 min. A tela continua igual (execução real). Se entrar mais um jogador, nada muda no laço: só os dados. Guardar a resposta é importante: quem escreve só SomarPontos(pontos, jogador); vê 0 pontos para todos (teste real).');

  s = novo('CONTEUDO', LI);
  s.addText('O método que só faz: void', { placeholder: 'title' });
  codigo(s, CF('Exemplo_MetodoMostrar').filter((l) => l.startsWith('MostrarLinhas') || l.startsWith('Console.WriteLine("')), 0.6, 1.45, 6.0, 1.5, 16, 'middle');
  codigo(s, trecho(CF('Exemplo_MetodoMostrar'), 'void MostrarLinhas', '}'), 0.6, 3.1, 6.0, 2.6, 14.5, 'middle');
  consoleTela(s, TELA('Exemplo_MetodoMostrar'), 6.9, 1.45, 2.8, 2.9, 15);
  tabela(s, [['O método...', 'Tipo'], ['devolve uma resposta', 'int, double, string'], ['só faz', 'void']], 6.9, 4.55, 5.8, [2.9, 2.9], { tam: 16, rowH: 0.38, negritoCol0: true });
  cartao(s, 9.95, 1.45, 2.75, 2.9, { fill: LAR, sombra: false });
  txt(s, 'Escreveu uma vez, usou duas.', { x: 10.2, y: 1.45, w: 2.3, h: 2.9, fontSize: 21, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'void quer dizer “vazio”: não volta nada. Não há return com valor.', 5.95, 0.8, 22);
  s.addNotes('1 min, antes do passo 5. Projeto: Codigo_Fonte/Exemplo_MetodoMostrar. O MostrarLinhas da AT03 é igual, sem os dois espaços da margem. Console.WriteLine também é void: ninguém guarda a resposta dele numa variável.');

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 5: o placar vai para o arquivo', { placeholder: 'title' });
  [['No lugar do título', ['string[] placar = new string[nomes.Length + 1];', 'placar[0] = "PLACAR DA FINAL";'], C.accent1, 0.95], ['Dentro do laço, no lugar do WriteLine', ['placar[jogador + 1] = $"{nomes[jogador]}: {total} pontos - {situacao}";'], C.accent2, 0.62], ['Depois do laço: mostrar, gravar e avisar', ['MostrarLinhas(placar);', 'File.WriteAllLines("placar.txt", placar);', 'Console.WriteLine("Placar gravado em placar.txt.");'], C.accent3, 1.2]].reduce((y, b, i) => {
    selo(s, i + 1, 0.6, y, 0.48, b[2]);
    txt(s, b[0], { x: 1.25, y, w: 11, h: 0.48, fontSize: 19, bold: true, color: b[2], valign: 'middle' });
    codigo(s, b[1], 0.6, y + 0.53, 12.1, b[3], 16, 'middle');
    return y + 0.53 + b[3] + 0.1;
  }, 1.3);
  destaqueFinal(s, 'E o MostrarLinhas? Escreva no fim do programa, junto com o SomarPontos.', 6.12, 0.72, 21);
  s.addNotes('10 min com o próximo slide. O vetor tem um lugar a mais, para o título: por isso nomes.Length + 1 e jogador + 1. Se a gravação ficar dentro do laço, funciona, mas grava o arquivo várias vezes; se o vetor for menor, aparece a IndexOutOfRangeException (teste real).');

  s = novo('ATIVIDADE', LI);
  s.addText('Passo 5: achar o arquivo e mudar a regra', { placeholder: 'title' });
  passos(s, ['Execute. Ache o placar.txt em bin, Debug, net10.0', 'Abra: quantas linhas ele tem?', 'Agora passa quem fez 900. Mude e execute', 'Volte para 1000, execute e salve'], 0.6, 1.5, 7.3, 0.95, 1.12, 20);
  cartao(s, 8.2, 1.5, 4.5, 2.05, { line: C.accent4 });
  txt(s, [{ text: 'No código sujo', options: { bold: true, color: C.accent4, fontSize: 21, breakLine: true } }, { text: 'Três lugares para trocar o 1000.' }], { x: 8.5, y: 1.5, w: 3.95, h: 2.05, fontSize: 19, valign: 'middle', paraSpaceAfter: 4 });
  cartao(s, 8.2, 3.8, 4.5, 2.05, { line: C.accent3 });
  txt(s, [{ text: 'No código limpo', options: { bold: true, color: C.accent3, fontSize: 21, breakLine: true } }, { text: 'Quantos lugares você mudou?' }], { x: 8.5, y: 3.8, w: 3.95, h: 2.05, fontSize: 19, valign: 'middle', paraSpaceAfter: 4 });
  txt(s, 'Isso se chama refatorar: o código melhora, e a tela continua igual.', { x: 0.6, y: 6.15, w: 12.1, h: 0.6, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('O arquivo tem 4 linhas: o título e os três jogadores. Com 900, muda um lugar, a constante, e a Bia também passa (execução real). A mensagem Placar gravado fica só na tela: não está no vetor.');

  s = novo('ESCURO', LI);
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Salve o projeto antes de sair.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.0, 2.4, 2.2, C.accent2);
  s.addNotes('15 min, não letivos. Na volta: a largada queimada, com o arquivo que tem defeito. Deixe o projeto Demonstracao_LetraNoMenu aberto para a Parte D.');

  // ===== E5 — A largada queimada (34 a 40)
  const CO = 'A linha com defeito';
  pres.addSection({ title: CO });
  aberturaAtividade(CO, { n: 4, titulo: 'A largada queimada', formato: 'AT04 · individual, junto com o docente · 30 min', icone: 'FaLaptopCode',
    ensinado: ['Perguntar se o texto vira número', 'Avisar a linha com defeito e seguir', 'Calcular a média só com o que chegou'],
    ferramenta: ['Visual Studio', 'Projeto AT04_LargadaQueimada', 'Material Teórico, seções 9 a 11'],
    esperado: ['O programa chega ao fim', 'O aviso diz a linha do arquivo', 'Desconfiar de uma média impossível'],
    conduzir: 'o programa parou (5), perguntar antes (9), a média que mente (8), a letra no menu e fechamento (8).',
    notas: 'E5, 30 min. Respostas: linha 3 do Bloco de Notas; FormatException; queimou; 1 corredor na tela e 3 com tempo no arquivo. Linha 3 ignorada: Theo;queimou; i + 1 porque o Bloco de Notas conta a partir da 1. Média 10,2 s, com o mais rápido em 13,1 s: impossível; somou 3 e dividiu por 4; validos cresce dentro do if; média certa 13,6 s. Parte D no slide 40. Código no Gabarito, seção 4.' });

  s = novo('ATIVIDADE', CO);
  s.addText('Parte A: o programa parou', { placeholder: 'title' });
  arquivoTexto(s, 'tempos.csv', CSVA('AT04_LargadaQueimada', 'tempos.csv'), 0.6, 1.5, 4.9, 0.62, { tam: 22, numeros: false });
  passos(s, ['Ache a linha com problema', 'Execute com o botão verde', 'Leia o nome da exceção e o texto entre aspas simples', 'Quantos corredores apareceram na tela?'], 5.8, 1.5, 6.9, 0.84, 0.98, 18.5);
  destaqueFinal(s, 'Theo queimou a largada. E Iris e Davi, que correram certo?', 5.75, 1.0, 24);
  s.addNotes('5 min. É a FormatException da Aula 13, agora por outro motivo: The input string queimou was not in a correct format. O problema está na linha 3 do Bloco de Notas. Só a Nina apareceu: 13,4 s (execução real). Um defeito numa linha não pode parar o programa inteiro. A tela do depurador está no Guia do Docente.');

  const PN = CF('Exemplo_PerguntarNumero');
  s = novo('CONTEUDO', CO);
  s.addText('Pergunte antes de converter', { placeholder: 'title' });
  tabela(s, [['A dúvida', 'A pergunta'], ['O arquivo está lá?', 'File.Exists(arquivo)'], ['O texto vira número?', 'double.TryParse(...)']], 0.6, 1.4, 12.1, [4.6, 7.5], { tam: 20, rowH: 0.48, monoCol: 1, negritoCol0: true });
  codigo(s, trecho(PN, 'string[] textos', '}').map((l) => l.replace(/^ {4}/, '')).slice(4, 8), 0.6, 3.05, 12.1, 1.6, 15.5, 'middle');
  consoleTela(s, TELA('Exemplo_PerguntarNumero'), 0.6, 4.8, 5.4, 1.75, 16);
  tresCartoes(s, 6.3, 6.4, 4.8, 0.9, 0.8, [['Responde true ou false', 'por isso cabe no if', 'FaQuestion', C.accent1], ['Se deu certo, guarda o número', 'na variável depois do out', 'FaInbox', C.accent3]], 15.5);
  s.addNotes('Parte dos 9 min da Parte B. Try parse quer dizer tente converter. out quer dizer para fora: é por ali que o método entrega o número. Não aprofunde o out: ele é a única exceção à regra de que a resposta sai pelo return. O InvariantCulture é a mesma regra do ponto da Aula 13. A tela é a do Exemplo_PerguntarNumero, com as distâncias do relógio.');

  s = novo('ATIVIDADE', CO);
  s.addText('Parte B: avise a linha e siga', { placeholder: 'title' });
  codigo(s, ['if (double.TryParse(campos[1], CultureInfo.InvariantCulture, out double segundos))', '{', '    Console.WriteLine($"{campos[0]}: {segundos:F1} s");', '    soma = soma + segundos;', '}', 'else', '{', '    Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");', '}'], 0.6, 1.4, 12.1, 3.2, 16.5, 'middle');
  tresAoLado(s, 4.85, 1.0, [['Saem', 'as 3 linhas depois do Split', 'FaEraser', C.accent4], ['Entra', 'a pergunta, com if e else', 'FaPlusCircle', C.accent3], ['Execute', 'chegou ao fim?', 'FaPlay', C.accent1]], 15);
  destaqueFinal(s, 'Por que a mensagem mostra i + 1, e não i?', 6.05, 0.8, 25);
  s.addNotes('9 min com o slide anterior. Na tela: Nina, Linha 3 ignorada: Theo;queimou, Iris, Davi e a média 10,2 s (execução real). i + 1 porque quem lê o aviso vai abrir o Bloco de Notas, que conta a partir da 1. Não comente a média: é a Parte C.');

  s = novo('ATIVIDADE', CO);
  s.addText('Parte C: a média que mente', { placeholder: 'title' });
  arquivoTexto(s, 'tempos.csv', CSVA('AT04_LargadaQueimada', 'tempos.csv'), 0.6, 1.5, 4.2, 0.52, { tam: 19, numeros: false, realce: [2] });
  passos(s, ['Anote a média da tela', 'Anote o tempo mais rápido', 'Isso é possível?', 'Quantos tempos o programa somou? Dividiu por quantos?'], 5.1, 1.5, 7.6, 0.75, 0.88, 19);
  cartao(s, 0.6, 5.2, 12.1, 0.72);
  txt(s, [{ text: 'Conserte: ', options: { bold: true, color: C.accent3 } }, { text: 'crie o contador validos e divida por ele. Onde ele cresce: no if ou no else?' }], { x: 0.9, y: 5.2, w: 11.5, h: 0.72, fontSize: 19, valign: 'middle' });
  destaqueFinal(s, 'Não parar não basta. A conta também precisa estar certa.', 6.1, 0.75, 24);
  s.addNotes('8 min. Respostas: 10,2 s; o mais rápido é o Davi, 13,1 s; impossível, porque a média não pode ser menor que o menor valor; somou 3 tempos (40,7) e dividiu por 4. validos cresce dentro do if. Depois: 13,6 s (execução real). Deixe a turma descobrir: o programa não avisou nada.');

  s = novo('CONTEUDO', CO);
  s.addText('A média fica entre o menor e o maior', { placeholder: 'title' });
  await imagem(s, AI('media_que_mente.png'), 0.6, 1.4, 8.6, 4.2, 'Os passos do Leo: 3000, 5000 e 3900, e o dia 3 sem bateria. Dividindo por 4, a média dá 2975. Dividindo por 3, dá 3967', { moldura: false });
  tresCartoes(s, 9.4, 3.3, 1.5, 1.4, 1.26, [['O menor', '3000', 'FaArrowDown', C.accent1], ['O maior', '5000', 'FaCrown', C.accent2], ['Fora disso', 'a conta está errada', 'FaExclamationTriangle', C.accent4]], 17);
  destaqueFinal(s, 'Ignore a linha com defeito e também o lugar dela na conta.', 5.85, 0.95, 24);
  s.addNotes('Fechamento da Parte C. É o relógio do Leo, do grupo da Aula 13: no dia 3, sem bateria. Os números são de execuções reais. É a mesma situação da P-07 no desafio. Regra para sempre: média fora do intervalo entre o menor e o maior é conta errada.');

  s = novo('ATIVIDADE', CO);
  s.addText('Parte D: a letra no menu', { placeholder: 'title' });
  tabela(s, [['O programa do jogo', 'Ao digitar a'], ['Com Convert.ToInt32', ''], ['Só com int.TryParse(Console.ReadLine(), out opcao);', ''], ['Com o if e o opcao = -1;', '']], 0.6, 1.4, 12.1, [7.0, 5.1], { tam: 18, rowH: 0.55 });
  codigo(s, trecho(GABC('Demonstracao_LetraNoMenu_pronta').map((l) => l.replace(/^ {4}/, '')), 'if (!int.TryParse', '}'), 0.6, 3.85, 7.6, 1.6, 17, 'middle');
  cartao(s, 8.5, 3.85, 4.2, 1.6, { fill: LAR, sombra: false });
  txt(s, 'O ! quer dizer “não”: se não virou número.', { x: 8.8, y: 3.85, w: 3.65, h: 1.6, fontSize: 20, bold: true, color: C.accent2, valign: 'middle' });
  destaqueFinal(s, 'Quando não dá certo, que valor o TryParse deixa na variável? Por que isso é um problema neste menu?', 5.75, 1.0, 20.5);
  s.addNotes('8 min: demonstração 5, fechamento 3. Projeto Material_do_Docente/Demonstracao_LetraNoMenu. Primeiro, digite a: FormatException. Depois, troque a linha por int.TryParse(Console.ReadLine(), out opcao); e digite a: aparece Até logo!, e o programa fecha. O TryParse deixa 0, e 0 é Sair. Por fim, o if com opcao = -1: Opção inválida. Todas as telas foram testadas. No desafio, só o menu muda: as letras na opção 1 ficam para a Etapa 4, na Aula 15.');

  // ===== E6 — Desafio (41 a 50)
  const DES = 'Desafio da SA3';
  pres.addSection({ title: DES });
  const SA3 = TELA('SA3_MonitorDeTurno_aula14');
  s = novo('CONTEUDO', DES);
  s.addText('O que a supervisão quer', { placeholder: 'title' });
  consoleTela(s, trecho(SA3, 'Opção: 4', 'Relatório gravado'), 0.6, 1.4, 12.1, 3.75, 16);
  tresAoLado(s, 5.4, 1.35, [['Avisar', 'a linha com defeito, sem parar', 'FaExclamationTriangle', C.accent2], ['Mostrar', 'a tabela, com a média certa', 'FaTv', C.accent1], ['Gravar', 'as mesmas linhas no arquivo', 'FaSave', C.accent3]], 16);
  s.addNotes('E6, 3 min. Tela real da solução, com o arquivo do turno com defeito. Pergunte: qual linha falhou? Qual lugar da tabela ficou sem leitura? O relatório tem 7 linhas, do título até a das ignoradas. Os avisos ficam só na tela. Dados fictícios. Não mostre o código pronto.');

  const REL = CSVA('Exemplo_RelatorioDePassos', 'passos.csv');
  s = novo('CONTEUDO', DES);
  s.addText('Um exemplo parecido: o relatório dos passos', { placeholder: 'title' });
  arquivoTexto(s, 'passos.csv', ['...'].concat(REL.slice(8, 11), ['...']), 0.6, 1.45, 3.9, 0.42, { tam: 17, numeros: false, realce: [2] });
  s.addShape(pres.shapes.RIGHT_ARROW, { x: 4.6, y: 2.4, w: 0.65, h: 0.65, fill: { color: C.accent2 }, line: { type: 'none' }, objectName: 'Seta: vira o relatório' });
  consoleTela(s, TELA('Exemplo_RelatorioDePassos'), 5.4, 1.45, 7.3, 2.65, 15.5);
  tresAoLado(s, 4.5, 1.2, [['1. Ler e perguntar', 'O valor vira número?', 'FaQuestion', C.accent1], ['2. Montar', 'Uma linha por pessoa', 'FaLayerGroup', C.accent2], ['3. Mostrar e gravar', 'O mesmo vetor', 'FaSave', C.accent3]], 15.5);
  destaqueFinal(s, 'Deixe este projeto aberto ao lado. Ele é o modelo do desafio.', 6.0, 0.8, 23);
  s.addNotes('E6, 7 min com os slides 42 a 44. Projeto: Codigo_Fonte/Exemplo_RelatorioDePassos. A linha 10 do arquivo é Leo;3;sem bateria. Abra o código no Visual Studio e mostre os três momentos, sem ler linha por linha. Depois, desça até os métodos: CalcularMedia, ContarDiasNaMeta e MostrarLinhas.');
  if (!REL[9].includes('sem bateria')) throw new Error('A linha com defeito mudou de lugar');

  s = novo('CONTEUDO', DES);
  s.addText('O caminho inteiro', { placeholder: 'title' });
  caminhoDaLinha(s);
  cartao(s, 11.15, 2.85, 1.75, 3.6, { fill: LAR, sombra: false });
  txt(s, 'Os dois caminhos voltam para a próxima linha.', { x: 11.27, y: 2.85, w: 1.52, h: 3.6, fontSize: 16.5, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('É o fluxograma do arquivo Atividades/drawio/Exemplo_LinhaComDefeito.drawio, resumido para caber no slide. Siga com o dedo uma linha boa e, depois, a linha com defeito. As duas chegam ao i = i + 1: por isso o programa não para. A imagem com a resposta do Monitor está em Gabaritos/img/at05_relatorio_do_turno.png.');

  s = novo('CONTEUDO', DES);
  s.addText('Dos passos para as prensas', { placeholder: 'title' });
  tabela(s, [['No exemplo dos passos', 'No Monitor de Turno'], ['int.TryParse', 'A temperatura é inteira? E o ponto?'], ['MetaDePassos', 'Qual é o número que se repete no código?'], ['CalcularMedia(passos, pessoa)', 'O que o método precisa receber?'], ['ContarDiasNaMeta', 'O que ele conta agora? Dê um nome'], ['relatorio_passos.txt', 'relatorio_turno.txt']], 0.6, 1.5, 12.1, [5.5, 6.6], { tam: 22, rowH: 0.68 });
  destaqueFinal(s, [{ text: 'O problema tem a mesma forma. ', options: { bold: true, color: C.accent2 } }, { text: 'Troque uma coisa por vez e execute.' }], 5.85, 0.95, 22);
  s.addNotes('Respostas, que ficam para o caderno: double.TryParse, com CultureInfo.InvariantCulture; TemperaturaDeAlerta, no lugar do 70; a tabela e a máquina; ContarAlertas. Não escreva o código do Monitor.');

  aberturaAtividade(DES, { n: 5, titulo: 'O relatório do turno', formato: 'AT05 · individual, com revisão em pares · 65 min', icone: 'FaIndustry',
    ensinado: ['Tratar a linha com defeito num projeto real', 'Organizar as contas em métodos', 'Gravar e conferir um relatório'],
    ferramenta: ['Visual Studio', 'Terminal, com o Git', 'Exemplo_RelatorioDePassos, aberto ao lado'],
    esperado: ['Os cinco testes certos', 'O código lido e comentado por um colega', 'O sexto commit e a folha do portfólio'],
    conduzir: 'A defeito (7), B avisar (12), C métodos (13), D relatório (12), E testes (6), F revisão, commit e portfólio (15).',
    notas: 'E6, 65 min. Quando alguém chamar, pergunte primeiro: o que a mensagem diz? Onde você já procurou? (LOG-CS04). A tabela de erros está no Material Teórico, seção 15. A AT07 é para quem não terminou a Parte B em 20 min, ou desde o começo, para quem combinou essa adequação. Conferência V1 a V6 e critério CR03: Critérios, seção 2.' });

  s = novo('ATIVIDADE', DES);
  s.addText('Partes A e B: o defeito e o aviso', { placeholder: 'title' });
  parte(s, 0.6, 'Parte A · 7 min', 'O programa para', ['Opção 4: o total é 5?', 'git status: grave o que estiver pendente', 'Copie o CSV da pasta turno_com_defeito por cima do seu', 'Execute com o botão verde e leia a exceção', 'Em que linha do arquivo está o defeito?'], C.accent1, 5.95, 20);
  parte(s, 6.75, 'Parte B · 12 min', 'Avisar e seguir', ['Um contador para as linhas ignoradas', 'A pergunta, no lugar da conversão da temperatura', 'No if, o laço que procura a prensa', 'No else, o aviso e a contagem', 'O menu: letra não é opção', 'Execute: a média da P-07 é possível?'], C.accent2, 5.95, 20);
  s.addNotes('Parte A: FormatException, com ERRO; linha 9 do Bloco de Notas, linhas[8]. Quem não vê o total 5 recebe o PontoDePartida_Aula13. Parte B: a média da P-07 aparece como 51,2, impossível, porque a menor leitura é 64,5: a conta dividiu por 4 com um lugar vazio. A correção é a Parte C. No menu, sem o opcao = -1, a letra fecha o programa.');

  s = novo('ATIVIDADE', DES);
  s.addText('Partes C e D: os métodos e o relatório', { placeholder: 'title' });
  parte(s, 0.6, 'Parte C · 13 min', 'As contas viram métodos', ['A constante para o 70: quantos havia?', 'No fim: CalcularMedia, que pula o lugar vazio', 'No fim: ContarAlertas', 'No laço, apague as contas antigas e faça as duas chamadas', 'Execute: a média da P-07 mudou?'], C.accent1, 5.95, 20);
  parte(s, 6.75, 'Parte D · 12 min', 'O relatório', ['O nome do arquivo numa variável', 'Um vetor: conte as linhas da tela', 'Cada linha da tabela é um texto que cresce', 'MostrarLinhas, igual ao da AT03', 'Gravar e avisar', 'Abra o arquivo: está igual à tela?'], C.accent2, 5.95, 20);
  s.addNotes('Parte C: havia quatro 70, nas opções 2, 3 e 4 (duas vezes). A média da P-07 passa a 68,3. Parte D: são 7 linhas, maquinas + 4. Quem erra a conta das linhas vê a IndexOutOfRangeException ou linhas em branco no fim do arquivo (testes reais). As partes A a C já formam um programa que não para e calcula certo: quem parar aqui grava o commit e termina a D como ajuste.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte E: cinco testes', { placeholder: 'title' });
  tabela(s, [['', 'O que fazer', 'O que precisa aparecer'], ['1', 'Turno com defeito: opção 4', 'A tela esperada. O arquivo gravado tem as mesmas 7 linhas'], ['2', 'Turno A: copie o arquivo por cima. Opção 4', 'P-07 com média 74,0. Total 5. Ignoradas: 0'], ['3', 'Turno B: copie o arquivo por cima. Opção 4', 'Médias 70,0, 65,0 e 69,5. Total 6. Ignoradas: 0'], ['4', 'Letra a no menu e, depois, 4', 'Opção inválida, o menu e a tabela'], ['5', 'Outro nome na variável: leituras_manha.csv', 'O aviso da Aula 13 e o menu']],
    0.6, 1.45, 12.1, [0.5, 5.6, 6.0], { tam: 17.5, rowH: 0.68, negritoCol0: true });
  destaqueFinal(s, [{ text: 'Terminou? ', options: { bold: true, color: C.accent2 } }, { text: 'Volte o nome certo e o arquivo do turno com defeito. Execute mais uma vez.' }], 5.85, 0.95, 20);
  s.addNotes('6 min. Todas as respostas são de execuções reais. No teste 2, compare a P-07 com a do teste 1: a leitura perdida era a de 91,0. É o assunto do fechamento. O commit leva o arquivo com defeito, para o docente conferir o aviso.');

  s = novo('ATIVIDADE', DES);
  s.addText('Parte F: leia o código de um colega', { placeholder: 'title' });
  tabela(s, [['O que olhar', 'Sim', 'Não', 'Onde'], ['Os nomes dizem o que cada coisa é?', '', '', ''], ['O 70 aparece uma vez só, na constante?', '', '', ''], ['Cada método tem um verbo no nome e faz uma tarefa só?', '', '', ''], ['Você entendeu a opção 4 sem pedir explicação?', '', '', '']], 0.6, 1.45, 8.1, [5.2, 0.7, 0.7, 1.5], { tam: 17.5, rowH: 0.72 });
  tresCartoes(s, 9.0, 3.7, 1.45, 1.27, 1.13, [['Comente o código', 'e não a pessoa', 'FaCommentDots', C.accent1], ['Um ponto forte', 'e uma sugestão', 'FaStar', C.accent3], ['Não mexa', 'o dono decide', 'FaHandPaper', C.accent4]], 16.5);
  destaqueFinal(s, [{ text: 'Em vez de “está ruim”: ', options: { bold: true, color: C.accent2 } }, { text: '“não entendi o nome x. Que tal temperatura?”' }], 5.6, 1.1, 22);
  s.addNotes('8 min da Parte F. Duplas próximas, cada um no computador do outro, 3 min de leitura e 1 de conversa para cada lado. A ficha é preenchida no caderno do dono do código. É a revisão em pares do plano de ensino e prepara o CR04. Não há nota. Passe pelas duplas e reforce os comentários bem feitos. Quem está atrasado troca o que já tem pronto.');

  s = novo('ATIVIDADE', DES);
  s.addText('Grave e confira', { placeholder: 'title' });
  terminal(s, ['PS LOG\\SA3_MonitorDeTurno> git status', 'PS LOG\\SA3_MonitorDeTurno> git add .', 'PS LOG\\SA3_MonitorDeTurno> git commit -m "Etapa 3: relatório do turno e linha com defeito"', 'PS LOG\\SA3_MonitorDeTurno> git log --oneline'], 0.6, 1.4, 12.1, 1.55, 15.5);
  cartao(s, 0.6, 3.15, 7.4, 3.6);
  txt(s, 'Confira antes de chamar', { x: 0.9, y: 3.25, w: 6.8, h: 0.45, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, ['A linha 9 é avisada, e o programa segue', 'A média da P-07 usa só o que chegou', 'O arquivo é igual à tela e conta as ignoradas', 'Sem o arquivo ou com letra: aviso e menu', 'A constante e os dois métodos: sei explicar', 'A ficha da revisão e 6 commits'].flatMap((t, i, a) => [{ text: `V${i + 1}  `, options: { bold: true, color: C.accent1 } }, { text: t, options: { breakLine: i < a.length - 1 } }]), { x: 0.9, y: 3.75, w: 6.9, h: 2.9, fontSize: 18, paraSpaceAfter: 5, valign: 'middle' });
  cartao(s, 8.3, 3.15, 4.4, 1.7);
  txt(s, [{ text: 'Portfólio: Etapa 3', options: { bold: true, color: C.accent1, fontSize: 18, breakLine: true } }, { text: 'A mensagem do commit, o que já funciona e o que você aprendeu.' }], { x: 8.6, y: 3.15, w: 3.85, h: 1.7, fontSize: 17, valign: 'middle', paraSpaceAfter: 3 });
  cartao(s, 8.3, 5.05, 4.4, 1.7, { line: C.accent3 });
  txt(s, [{ text: 'Terminou antes?', options: { bold: true, color: C.accent3, fontSize: 18, breakLine: true } }, { text: 'Atividade 6: um método que inspeciona a linha inteira.' }], { x: 8.6, y: 5.05, w: 3.85, h: 1.7, fontSize: 17, valign: 'middle', paraSpaceAfter: 3 });
  s.addNotes('7 min da Parte F. Deixe este slide na tela no fim da AT05. O git status mostra o Program.cs e o leituras_turno.csv; o relatório não aparece, porque está em bin. O commit responde 2 files changed. Quem gravou pendências na Parte A tem mais de 6 commits. Recolha as folhas do portfólio: hoje se marca o CR03. AT06, 15 min, em LOG\\Aula14, fora da pasta da SA3.');

  // ===== E7 — Fechamento (51 a 54)
  const FE = 'Fechamento';
  pres.addSection({ title: FE });
  s = novo('CONTEUDO', FE);
  s.addText('“Tira essa linha do relatório?”', { placeholder: 'title' });
  tabela(s, [['P-07', 'Hora 1', 'Hora 2', 'Hora 3', 'Hora 4', 'Total do turno'], ['Turno A', '68,0', '72,5', '91,0', '64,5', '5 alertas'], ['Com defeito', '68,0', '72,5', 'sem leitura', '64,5', '4 alertas']], 0.6, 1.4, 12.1, [2.2, 1.75, 1.75, 2.1, 1.75, 2.55], { tam: 19, rowH: 0.52, negritoCol0: true });
  cartao(s, 0.6, 3.25, 12.1, 1.2, { fill: LAR, sombra: false });
  txt(s, '“Tira a linha das ignoradas do relatório. Vai dar pergunta.”', { x: 0.95, y: 3.25, w: 11.4, h: 1.2, fontSize: 25, italic: true, color: C.text2, valign: 'middle' });
  tresAoLado(s, 4.7, 1.2, [['O que se perdeu?', 'Qual era aquela leitura?', 'FaSearch', C.accent4], ['Quem lê', 'o relatório decide o quê?', 'FaUsers', C.accent1], ['Sem a linha', 'o que a pessoa vai pensar?', 'FaEyeSlash', C.accent2]], 16);
  destaqueFinal(s, 'O que você responde?', 6.1, 0.72, 25);
  s.addNotes('E7, 4 min. Cidadania e Ética (PC p. 28). Um minuto em dupla e duas ou três respostas. A leitura perdida era a de 91,0, a maior do turno: com o defeito, a tabela parece mais tranquila do que o turno foi. Ponto de chegada: o programa pode ignorar a linha, mas não pode esconder que ignorou. Não se inventa um valor. Quem decide o que fazer com a leitura perdida é uma pessoa: chamar a manutenção, conferir o sensor, medir de novo. Situação fictícia.');

  s = novo('CONTEUDO', FE);
  s.addText('O quadro: a Etapa 3 está entregue?', { placeholder: 'title' });
  quadro(s, 0.6, 1.5, 7.4, 3.75, [['Publicar no GitHub', 'Escrever o README'], [], ['Gravar o relatório', 'Avisar a linha com defeito', 'Commit da Etapa 3']]);
  cartao(s, 8.3, 1.5, 4.4, 3.75);
  txt(s, 'O que a gente aprendeu', { x: 8.6, y: 1.65, w: 3.9, h: 0.5, fontSize: 19, bold: true, color: C.accent2, valign: 'middle' });
  txt(s, lista(['Monte num vetor. Mostre e grave.', 'Um método é uma tarefa com nome.', 'Nome claro, sem número mágico.', 'Pergunte antes de converter.', 'Ignorar não é esconder.']), { x: 8.6, y: 2.25, w: 3.9, h: 2.9, fontSize: 17, paraSpaceAfter: 5 });
  destaqueFinal(s, 'O que ficou em Fazendo é a primeira tarefa da Aula 15.', 5.6, 1.0, 22);
  s.addNotes('E7, 4 min. Cada grupo move os cartões: só vai para Feito o que todos terminaram e testaram. Recolha os quadros ou prenda na parede.');

  s = novo('CONTEUDO', FE);
  s.addText('Semáforo da aula', { placeholder: 'title' });
  tabela(s, [['Marque uma cor para cada frase', 'Verde', 'Amarelo', 'Vermelho'], ['1. Sei gravar as linhas de um vetor num arquivo.', '', '', ''], ['2. Sei escrever um método que recebe um valor e devolve uma resposta.', '', '', ''], ['3. Sei achar um nome ruim e um número mágico num código.', '', '', ''], ['4. Sei perguntar se um texto vira número antes de converter.', '', '', ''], ['5. Meu Monitor de Turno grava o relatório do turno, com o commit gravado.', '', '', '']],
    0.6, 1.5, 12.1, [7.9, 1.4, 1.4, 1.4], { tam: 19, rowH: 0.68 });
  [['Verde: sei fazer sozinho', C.accent3], ['Amarelo: sei com ajuda', 'B78900'], ['Vermelho: ainda não sei', C.accent4]].forEach((b, i) => chip(s, b[0], 0.6 + i * 4.1, 6.05, 3.85, b[1]));
  s.addNotes('E7, 4 min. Individual, no papel, sem nota (MSEP p. 129). Recolha, junto com as folhas do portfólio. A Aula 15 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', FE);
  s.addText('Próxima aula: o projeto no GitHub', { placeholder: 'title' });
  s.addText('O repositório sai do seu computador e ganha uma página de apresentação.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaGithub', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Para pensar: se alguém abrir o seu projeto hoje, vai saber para que ele serve?', { x: 0.8, y: 5.55, w: 9, h: 0.9, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 3 min. Aula 15 (plano de ensino, linha LOG-A015): GitHub e README, na Etapa 4 da SA3. Cada aluno vai precisar de uma conta no GitHub, criada por ele mesmo: peça que pense em qual e-mail vai usar e converse com a família, se for menor de idade. Peça que guardem a pasta LOG inteira.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
