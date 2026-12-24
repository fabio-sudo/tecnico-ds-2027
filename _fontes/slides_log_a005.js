// Gera a apresentação da Aula 5 de LOG (LOG-A005): Aula_005/Apresentacao.pptx
// Uso: node slides_log_a004.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Telas reais do Terminal e do Visual Studio: telas_a005.py.
// Repositórios, código e saídas reais: codigo_a005.py (testado em 22/12/2026, Git 2.51.2 para Windows e .NET 10).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_005');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a005_slides');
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
pres.title = 'LOG — Aula 5: Git local e a apresentação da SA2';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A005';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 5 — Git local: versionando o trabalho · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
    'FaNetworkWired', 'FaCamera', 'FaEye', 'FaFolder', 'FaUserEdit', 'FaExchangeAlt', 'FaCheckCircle', 'FaLinux', 'FaFileCode', 'FaBan'];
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
    ['FaLightbulb', 'O que vai ser ensinado', d.ensinado, C.accent1],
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
const VS = { fundo: '1E1E1E', comentario: '57A64A', texto: 'D69D85', tipo: '4EC9B0', metodo: 'DCDCAA', normal: 'DCDCDC', palavra: '569CD6', numero: 'B5CEA8', variavel: '9CDCFE' };
function trechosCs(linha) {
  if (linha.trim() === '') return [{ text: ' ', options: { color: VS.normal } }];
  const runs = [];
  const re = /(\/\/.*$)|(\$?"[^"]*"?)|\b(int|double|string|const)\b|\b(Console|Convert)\b|\b(WriteLine|Write|ReadLine|ToInt32)\b|\b(\d+(?:\.\d+)?)\b|\b([a-z][A-Za-z0-9]*)\b/g;
  let i = 0;
  let m;
  while ((m = re.exec(linha))) {
    if (m.index > i) runs.push({ text: linha.slice(i, m.index), options: { color: VS.normal } });
    const cor = m[1] ? VS.comentario : m[2] ? VS.texto : m[3] ? VS.palavra : m[4] ? VS.tipo : m[5] ? VS.metodo : m[6] ? VS.numero : VS.variavel;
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

async function montar() {
  await carregarIcones();

  // 1 — Capa
  pres.addSection({ title: 'Abertura' });
  let s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 5', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Git local: versionando o trabalho', { placeholder: 'title' });
  s.addText('Os seis comandos iniciais do Git, a SA1 sob controle de versão e o começo da SA2', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Alerta de condição da prensa P-07', { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Por que versionar', 'Git no Terminal', 'A SA2 começa'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('Recorte aprovado pelo docente responsável em 22/12/2026: Terminal primeiro (os seis comandos da ementa, PC p. 30), com a janela do Git do Visual Studio só no fim, para ver o histórico; treino com um exemplo de videogame e depois o projeto da SA1 (etapa 1 da SA2); apresentação da SA2 com a tabela das faixas da P-07 no papel, sem código (o if/else é da Aula 6). Avaliação formativa (plano de ensino: "Formativa (git log)").');

  // 2 — Agenda
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Devolutiva', '20 min', 'A SA1 volta com o seu comentário', C.accent1, 'FaUsers'],
    ['Por que versionar', '25 min', 'Pontos de salvamento e a evolução até o Git', C.accent3, 'FaHistory'],
    ['Git no Terminal', '50 min', 'Os seis comandos, no treino', C.accent3, 'FaTerminal'],
    ['A SA1 no Git', '50 min', 'O seu projeto da SA1 com histórico', C.accent3, 'FaGitAlt'],
    ['A SA2', '50 min', 'A prensa P-07 e a tabela das faixas', C.accent2, 'FaIndustry'],
    ['Fechamento', '30 min', 'Correção, histórico e semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 2.05;
    cartao(s, x, 1.6, 1.9, 3.7, { line: i === 4 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.2, 1.85, 0.7, b[3]);
    txt(s, b[1], { x: x + 0.95, y: 1.9, w: 0.9, h: 0.6, fontSize: 15, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[0], { x: x + 0.2, y: 2.75, w: 1.55, h: 0.85, fontSize: 17, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.2, y: 3.65, w: 1.55, h: 1.5, fontSize: 14 });
  });
  chip(s, 'Intervalo de 15 min depois do Git no Terminal (não conta na carga horária)', 2.6, 5.65, 8.1, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.3, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Blocos: E1 devolutiva (20 min); E2 por que versionar e AT01 (25 min); E3 demonstração e AT02 (50 min); intervalo de 15 min; E4 AT03 e AT04 (50 min); E5 SA2 e AT05 (50 min); E6 fechamento (30 min). 20 + 25 + 50 + 50 + 50 + 30 = 225 min letivos.');

  // 3 — As atividades
  s = novo('CONTEUDO', 'Abertura');
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Cópias, servidor ou Git?', 'Caderno', '8 min', 'FaPencilAlt', C.accent1],
    ['O treino de Git', 'Terminal, junto', '35 min', 'FaGamepad', C.accent3],
    ['A SA1 sob controle de versão', 'Terminal', '30 min', 'FaGitAlt', C.accent3],
    ['O repositório do colega', 'Em dupla', '15 min', 'FaUsers', C.accent1],
    ['A tabela das faixas da P-07', 'Dupla, no papel', '35 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: i === 4 ? C.accent2 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 13, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 17, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 13, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Cada atividade começa com um slide que diz ' }, { text: 'o que vai ser ensinado', options: { bold: true, color: C.accent1 } }, { text: ', ' }, { text: 'a ferramenta', options: { bold: true, color: C.accent3 } }, { text: ' e ' }, { text: 'o que esperamos de você', options: { bold: true, color: C.accent2 } }, { text: '.' }],
    { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 17, valign: 'middle' });
  s.addNotes('AT06 (git diff) é a complementar, para quem terminar a AT03 antes. AT07 (roteiro da AT03 com as telas esperadas) é a de apoio, por indicação do docente. O semáforo (autoavaliação) fica na última página do caderno.');

  // 4 — Devolutiva da SA1
  s = novo('CONTEUDO', 'Abertura');
  s.addText('A SA1 volta para você', { placeholder: 'title' });
  [['FaClipboardCheck', 'A lista da prova', 'Os critérios CR03, CR04 e CR05 marcados: atende ou não atende.', C.accent1],
    ['FaUserEdit', 'A sua autoavaliação', 'Com um comentário: um ponto forte e uma coisa para rever.', C.accent3],
    ['FaHandsHelping', 'Recuperação', 'Quem precisa recebe o caso do setor de embalagem, com roteiro de estudo.', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.6, 3.85, 3.3);
    circuloIcone(s, c[0], x + 0.3, 1.85, 0.85, c[3]);
    txt(s, c[1], { x: x + 0.3, y: 2.9, w: 3.3, h: 0.6, fontSize: 19, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 0.3, y: 3.5, w: 3.3, h: 1.3, fontSize: 16 });
  });
  cartao(s, 0.6, 5.2, 12.1, 1.2, { fill: C.background2, sombra: false });
  txt(s, 'Leia o comentário e compare com o que você marcou na autoavaliação. O seu programa da SA1 continua: hoje ele ganha um histórico.', { x: 0.9, y: 5.2, w: 11.6, h: 1.2, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E1 (20 min). Combinado da Aula 4 (Critérios da Aula 4, seções 2 e 7): a lista de verificação e a autoavaliação voltam com comentário individual. Slides 1 a 3: 3 min. Este slide: 17 min. 1) Entregue as folhas (4 min). 2) Comente para a turma, sem expor ninguém, os dois erros que mais apareceram na prova (5 min). 3) Leitura individual e dúvidas (6 min). 4) Entregue a folha Recuperacao_SA1_Embalagem a quem tem algum "não atende" (2 min); a data segue o Regimento e o calendário (PEN-04). Peça que todos confiram se o projeto LOG\\Aula04\\SA1_FechamentoTurno abre: ele é a base da AT03.');

  // 5 — E se o programa mudar?
  s = novo('CONTEUDO', 'Abertura');
  s.addText('E se você mudar o programa amanhã?', { placeholder: 'title' });
  cartao(s, 0.6, 1.6, 5.9, 4.6);
  circuloIcone(s, 'FaCopy', 0.9, 1.85, 0.8, C.accent4);
  txt(s, 'Sem controle de versão', { x: 1.9, y: 1.85, w: 4.4, h: 0.8, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  terminal(s, ['Program.cs', 'Program_final.cs', 'Program_final2.cs', 'Program_final_AGORA_VAI.cs', 'Program_final_AGORA_VAI_corrigido.cs'], 0.8, 2.9, 5.5, 2.0, 14);
  txt(s, 'Qual é a versão certa? O que mudou de uma para outra? Quem mudou?', { x: 0.95, y: 5.05, w: 5.2, h: 0.95, fontSize: 16, italic: true, color: C.accent4 });
  cartao(s, 6.8, 1.6, 5.9, 4.6);
  circuloIcone(s, 'FaGitAlt', 7.1, 1.85, 0.8, C.accent3);
  txt(s, 'Com o Git', { x: 8.1, y: 1.85, w: 4.4, h: 0.8, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  terminal(s, ['5d88b95 Mostra as horas efetivas', '1d87f99 Acrescenta o nome da autora no cabeçalho', '4920682 Versão entregue da SA1'], 7.0, 2.9, 5.5, 2.0, 12);
  txt(s, 'Um arquivo só. Cada versão tem mensagem, autor e data.', { x: 7.15, y: 5.05, w: 5.2, h: 0.95, fontSize: 16, italic: true, color: C.accent3 });
  s.addNotes('Pergunte: "quem já salvou um trabalho como final, final2, agora vai?". À direita, o git log --oneline real do repositório da SA1 da aluna fictícia Ana Souza, que a turma vai fazer na AT03.');

  // ===== E2
  pres.addSection({ title: 'Por que versionar' });
  s = novo('CONTEUDO', 'Por que versionar');
  s.addText('O ponto de salvamento do jogo', { placeholder: 'title' });
  circuloIcone(s, 'FaSave', 0.6, 1.6, 1.1, C.accent1);
  txt(s, 'Antes da fase difícil, você salva. Se perder, volta ao ponto salvo, e não ao começo do jogo.', { x: 1.95, y: 1.6, w: 10.7, h: 1.1, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  tabela(s, [['No jogo', 'No Git'],
    ['Ponto de salvamento', 'Commit: uma versão gravada do projeto'],
    ['Lista de salvamentos', 'Histórico (git log)'],
    ['Nome do jogador no salvamento', 'Autor do commit'],
    ['"Fase 3 – Castelo"', 'Mensagem do commit: o que foi feito'],
    ['Cartão de memória', 'Repositório: onde as versões ficam']], 0.6, 3.0, 12.1, [4.6, 7.5], { tam: 17, rowH: 0.55 });
  s.addNotes('Material Teórico, seção 2. Peça exemplos de jogos com salvamento e com checkpoint automático. Diferença para fechar: no trabalho, versionar serve para não perder, para saber o que mudou e para mostrar quem fez o quê.');

  s = novo('CONTEUDO', 'Por que versionar');
  s.addText('A evolução do controle de versão', { placeholder: 'title' });
  await imagem(s, AI('evolucao_versionamento.png'), 0.6, 1.45, 12.1, 3.6, 'Cópias manuais, sistema centralizado e sistema distribuído', { moldura: false });
  tabela(s, [['Etapa', 'O problema'],
    ['Cópias manuais', 'Ninguém sabe qual é a certa'],
    ['Sistemas locais', 'Só para quem está naquele computador'],
    ['Centralizado', 'Servidor fora do ar: ninguém grava versões'],
    ['Distribuído (Git)', 'Cada computador tem o histórico completo']], 0.6, 5.1, 12.1, [3.6, 8.5], { tam: 14, rowH: 0.36 });
  s.addNotes('Conhecimento 6.1 Evolução (PC p. 30). Fonte: Pro Git, cap. 1, "Sobre Controle de Versão" (git-scm.com, acesso em 22/12/2026), que descreve os sistemas locais, centralizados e distribuídos. Hoje o repositório é local; o remoto (GitHub) fica para outra aula.');

  s = novo('CONTEUDO', 'Por que versionar');
  s.addText('De onde veio o Git', { placeholder: 'title' });
  [['1991–2002', 'As mudanças do núcleo (kernel) do Linux circulam como arquivos compactados', 'FaFileCode', C.accent5],
    ['2002', 'O projeto passa a usar o BitKeeper, uma ferramenta distribuída comercial', 'FaServer', C.accent1],
    ['2005', 'O BitKeeper deixa de ser gratuito para o projeto. A comunidade do Linux, em especial Linus Torvalds, cria o Git', 'FaGitAlt', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.7, 3.85, 3.9, { line: i === 2 ? C.accent2 : undefined });
    circuloIcone(s, c[2], x + 0.3, 1.95, 0.85, c[3]);
    txt(s, c[0], { x: x + 1.35, y: 1.95, w: 2.3, h: 0.85, fontSize: 24, bold: true, color: c[3], valign: 'middle' });
    txt(s, c[1], { x: x + 0.3, y: 3.05, w: 3.3, h: 2.4, fontSize: 17 });
    if (i < 2) circuloIcone(s, 'FaArrowRight', x + 3.9, 3.45, 0.2, C.accent5);
  });
  cartao(s, 0.6, 5.85, 12.1, 0.7, { fill: C.background2, sombra: false });
  txt(s, 'Fonte: CHACON e STRAUB, Pro Git, cap. 1, "Uma Breve História do Git" (git-scm.com, acesso em 22/12/2026).', { x: 0.9, y: 5.85, w: 11.6, h: 0.7, fontSize: 14, color: C.accent5, valign: 'middle' });
  s.addNotes('Só os fatos do capítulo 1 do Pro Git. Não invente números de uso ou de mercado. Se perguntarem por que "Git": não está na fonte desta aula; deixe como pesquisa.');

  s = novo('CONTEUDO', 'Por que versionar');
  s.addText('As palavras do Git', { placeholder: 'title' });
  tabela(s, [['Palavra', 'O que é'],
    ['Repositório', 'A pasta do projeto com o histórico (na pasta escondida .git)'],
    ['Commit', 'Uma versão gravada: a "foto" dos arquivos, com autor, data e mensagem'],
    ['Pasta de trabalho', 'Os arquivos que você edita e salva'],
    ['Área de preparação', 'Onde você separa o que vai entrar no próximo commit'],
    ['Histórico', 'A lista dos commits, do mais novo para o mais antigo'],
    ['Código do commit', 'Letras e números que identificam o commit: 3e07225'],
    ['Ramo (branch)', 'A linha do histórico. Hoje só uma: master (ou main)']], 0.6, 1.5, 12.1, [3.4, 8.7], { tam: 17, rowH: 0.6, negritoCol0: true });
  s.addNotes('Material Teórico, seção 4. "Confirmação" é a tradução de commit usada no Visual Studio em português.');

  s = novo('CONTEUDO', 'Por que versionar');
  s.addText('O caminho de toda mudança', { placeholder: 'title' });
  await imagem(s, AI('ciclo_git.png'), 0.6, 1.5, 12.1, 3.5, 'Pasta de trabalho, git add, área de preparação, git commit, repositório', { moldura: false });
  cartao(s, 0.6, 5.25, 12.1, 1.15, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaCamera', 0.85, 5.45, 0.75, C.accent1);
  txt(s, 'Salvar no editor não grava versão. A versão só existe depois do git add e do git commit.', { x: 1.85, y: 5.25, w: 10.7, h: 1.15, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Analogia da foto: o git add escolhe quem entra na foto; o git commit tira a foto. O git status mostra em vermelho o que está na pasta de trabalho e em verde o que está preparado.');

  aberturaAtividade('Por que versionar', { n: 1, titulo: 'Cópias, servidor ou Git?', formato: 'Individual · no papel · 8 min',
    ensinado: ['As etapas da evolução do controle de versão', 'O que faz cada comando inicial', 'A ordem do primeiro commit'],
    ferramenta: ['Caderno de atividades, AT01', 'Material Teórico, seções 2 a 5'], icone: 'FaPencilAlt',
    esperado: ['Acertar pelo menos 8 dos 10 itens', 'Dizer por que o Git é distribuído'],
    conduzir: '5 min para responder sozinho; 3 min de correção oral, item por item, pedindo o porquê.',
    notas: 'AT01 (formativa). Respostas no Gabarito, seção 1. No item 9, aceite git add antes do git config: o config só precisa vir antes do commit. Anote quantos acertaram 8 ou mais (Critérios, seção 7).' });

  // ===== E3
  pres.addSection({ title: 'Git no Terminal' });
  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('Os seis comandos iniciais', { placeholder: 'title' });
  tabela(s, [['Comando', 'Para quê', 'Quando', 'Ementa'],
    ['git init', 'Criar o repositório na pasta', 'Uma vez por projeto', '6.2.1'],
    ['git status', 'Ver o estado dos arquivos', 'Sempre que tiver dúvida', '6.2.3'],
    ['git add .', 'Preparar os arquivos', 'Antes de cada commit', '6.2.2'],
    ['git config', 'Dizer o seu nome e o seu e-mail', 'Uma vez por projeto, no laboratório', '6.2.4'],
    ['git commit -m "..."', 'Gravar uma versão com mensagem', 'A cada mudança que funciona', '6.2.5'],
    ['git log', 'Ver o histórico', 'Para conferir', '6.2.6']], 0.6, 1.5, 12.1, [3.3, 4.0, 3.6, 1.2], { tam: 17, rowH: 0.62, monoCol: 0 });
  txt(s, 'Ementa: Plano de Curso, p. 30, conhecimentos 6.2.1 a 6.2.6. Os comandos são digitados no Terminal, dentro da pasta do projeto.', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 14, color: C.accent5 });
  s.addNotes('A ordem da ementa é init, add, status, config, commit, log; aqui a ordem é a de uso. Cartão de comandos completo no Guia do Git, seção 16.');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('Primeiro: o Terminal na pasta do projeto', { placeholder: 'title' });
  cartao(s, 0.6, 1.6, 5.9, 2.4);
  circuloIcone(s, 'FaFolderOpen', 0.9, 1.85, 0.8, C.accent1);
  txt(s, 'Pelo Explorador (Windows 11)', { x: 1.9, y: 1.85, w: 4.4, h: 0.8, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Abra a pasta do projeto, clique com o botão direito numa área vazia e escolha Abrir no Terminal.', { x: 0.95, y: 2.8, w: 5.3, h: 1.1, fontSize: 16 });
  cartao(s, 6.8, 1.6, 5.9, 2.4);
  circuloIcone(s, 'FaKeyboard', 7.1, 1.85, 0.8, C.accent3);
  txt(s, 'Com o comando cd', { x: 8.1, y: 1.85, w: 4.4, h: 0.8, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Digite cd e o caminho da pasta. A tecla Tab completa o nome das pastas.', { x: 7.15, y: 2.8, w: 5.3, h: 1.1, fontSize: 16 });
  terminal(s, ['PS C:\\Users\\aluno> cd Documents\\LOG\\Aula05\\TreinoGit_FichaJogador', 'PS C:\\Users\\aluno\\Documents\\LOG\\Aula05\\TreinoGit_FichaJogador> '], 0.6, 4.3, 12.1, 1.15, 15);
  cartao(s, 0.6, 5.7, 12.1, 0.8, { fill: C.background2, sombra: false });
  txt(s, 'Confira sempre o caminho no começo da linha: o Git age na pasta onde o Terminal está.', { x: 0.9, y: 5.7, w: 11.6, h: 0.8, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Guia do Git, seção 1. O item "Abrir no Terminal" depende da versão do Windows e do Terminal do laboratório: confira antes da aula (PEN-05). O caminho C:\\Users\\aluno\\Documents é só um exemplo: use o caminho onde a turma criou a pasta LOG. Nas telas reais do material, a pasta LOG aparece na unidade L:.');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('Demonstração: o placar do futsal', { placeholder: 'title' });
  passos(s, ['git init  e  dotnet new gitignore', 'git config user.name "Docente"  e  git config user.email ...', 'git status  →  git add .  →  git status  (vermelho → verde)', 'git commit -m "Primeira versão do placar"', 'Acrescente o total de gols, salve, git status (modified)', 'git add .  →  git commit -m "Mostra o total de gols da partida"', 'git log --oneline'],
    0.6, 1.5, 7.6, 0.62, 0.72, 15);
  cartao(s, 8.5, 1.5, 4.2, 4.95, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaFutbol', 8.8, 1.75, 0.8, C.accent3);
  txt(s, 'Projeto Demonstracao_PlacarFutsal', { x: 9.75, y: 1.75, w: 2.85, h: 0.8, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Faça no projetor, devagar', 'Leia em voz alta cada resposta do Git', 'Mostre o vermelho virando verde', 'O exemplo pronto, com 3 commits, está em Codigo_Fonte/Exemplo_PlacarFutsal']),
    { x: 8.8, y: 2.8, w: 3.7, h: 3.5, fontSize: 15, paraSpaceAfter: 8 });
  s.addNotes('E3, 9 min. Material do docente: Demonstracao_PlacarFutsal (sem repositório). Roteiro testado em 22/12/2026, com as saídas reais no Guia do docente, seção 3. Resposta real do primeiro commit: "3 files changed, 501 insertions(+)" (o .gitignore tem 484 linhas). Use git config local com "Docente" e docente@example.com, nunca o seu e-mail pessoal no projetor.');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('Boas mensagens de commit', { placeholder: 'title' });
  tabela(s, [['Ruim', 'Por quê', 'Boa'],
    ['asdf', 'Não diz nada', 'Mostra o total de gols da partida'],
    ['mudanças', 'Toda versão tem mudanças', 'Corrige a conta dos pontos: vitória vale 3'],
    ['arrumei', 'Arrumou o quê?', 'Ignora as pastas bin e obj'],
    ['versão final agora vai', 'Diz o que você sente, não o que mudou', 'Mostra as horas efetivas']], 0.6, 1.5, 12.1, [3.0, 4.1, 5.0], { tam: 17, rowH: 0.62 });
  [['FaPlay', 'Comece com um verbo', 'mostra, corrige, acrescenta, troca'], ['FaSearch', 'Diga o que mudou', 'para alguém achar a versão depois'], ['FaCheck', 'Commit pequeno que funciona', 'compilou, executou e conferiu']].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 4.95, 3.85, 1.5, { fill: C.background2, sombra: false });
    circuloIcone(s, c[0], x + 0.2, 5.1, 0.6, C.accent3);
    txt(s, c[1], { x: x + 0.95, y: 5.05, w: 2.8, h: 0.6, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[2], { x: x + 0.95, y: 5.65, w: 2.8, h: 0.7, fontSize: 14 });
  });
  s.addNotes('Material Teórico, seção 7. O critério LOG-SA2-CR05 pede "pelo menos quatro commits cujas mensagens descrevem a mudança feita" (LOG-SA2, seção 14): a mensagem conta na entrega da Aula 8.');

  aberturaAtividade('Git no Terminal', { n: 2, titulo: 'O treino de Git com a ficha do jogador', formato: 'Individual · no Terminal, junto com o docente · 35 min',
    ensinado: ['Os seis comandos: init, status, add, config, commit, log', 'Ler a resposta do Git', 'O .gitignore'],
    ferramenta: ['Terminal (PowerShell)', 'Bloco de Notas', 'Projeto TreinoGit_FichaJogador', 'Guia do Git, seções 1 a 10'], icone: 'FaTerminal',
    esperado: ['3 commits com as mensagens pedidas', 'O próprio nome no git log', 'Explicar o vermelho e o verde do git status'],
    conduzir: 'Faça cada passo no projetor junto com a turma e espere todos. O erro do passo 6 é proposital: pare e explique o git config.',
    notas: 'AT02 (formativa). Copie a pasta TreinoGit_FichaJogador para LOG\\Aula05 antes. Respostas e saídas reais no Gabarito, seção 2. Quem terminar antes faz o passo "se der tempo" (4º commit). Ao final, confira o git log --oneline de cada um com uma volta rápida pela sala.' });

  s = novo('ATIVIDADE', 'Git no Terminal');
  s.addText('AT02 — o roteiro em três partes', { placeholder: 'title' });
  [['1', 'Primeiro commit', 1, ['Terminal na pasta do treino', 'git --version', 'git init', 'git status', 'git add .', 'git commit (vai recusar!)', 'git config: nome e e-mail', 'git status (verde)', 'git commit -m "Primeira versão da ficha do jogador"', 'git log']],
    ['2', 'Segundo commit', 11, ['notepad Program.cs; no fim: Console.WriteLine("Fase atual: 1 - Floresta"); salve', 'git status (modified)', 'git add Program.cs e git commit -m "Mostra a fase atual"', 'git log --oneline']],
    ['3', 'bin, obj e .gitignore', 15, ['dotnet run', 'git status (bin/ e obj/)', 'dotnet new gitignore e git status', 'git add .gitignore e git commit -m "Ignora as pastas bin e obj"', 'git log --oneline: 3 commits']]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.5, 3.85, 5.0);
    selo(s, c[0], x + 0.25, 1.7, 0.65, C.accent1);
    txt(s, c[1], { x: x + 1.05, y: 1.65, w: 2.65, h: 0.45, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, 'Passos ' + c[2] + ' a ' + (c[2] + c[3].length - 1), { x: x + 1.05, y: 2.08, w: 2.65, h: 0.3, fontSize: 13, color: C.accent5 });
    const runs = [];
    c[3].forEach((t, k) => {
      runs.push({ text: (c[2] + k) + '. ', options: { bold: true, color: C.accent1 } });
      runs.push({ text: t, options: { breakLine: k < c[3].length - 1 } });
    });
    txt(s, runs, { x: x + 0.25, y: 2.55, w: 3.4, h: 3.85, fontSize: 13, fontFace: 'Courier New', paraSpaceAfter: 4, valign: 'top' });
  });
  s.addNotes('O enunciado completo, com as perguntas de cada passo, está no caderno (AT02). Os seis slides seguintes são as telas esperadas de cada parte: avance junto com a turma.');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('git init e git status', { placeholder: 'title' });
  await imagem(s, T('git_01_init_status.png'), 0.6, 1.45, 12.1, 3.45, 'git --version, git init e git status no projeto do treino', { esquerda: true, topo: true });
  [['Initialized empty Git repository', 'Repositório criado (pasta escondida .git)', C.accent3],
    ['No commits yet', 'Ainda não há nenhuma versão gravada', C.accent1],
    ['Untracked files (vermelho)', 'Arquivos que o Git ainda não acompanha', C.accent4]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.1, 3.85, 1.35);
    txt(s, c[0], { x: x + 0.25, y: 5.15, w: 3.4, h: 0.55, fontSize: 15, bold: true, color: c[2], fontFace: 'Courier New', valign: 'middle' });
    txt(s, c[1], { x: x + 0.25, y: 5.7, w: 3.4, h: 0.7, fontSize: 15 });
  });
  s.addNotes('Tela esperada da AT02, parte 1 (passos 1 a 4): avance este slide quando a turma chegar lá. Tela real (22/12/2026). A faixa cinza cobre o caminho da pasta de rascunho usada para fazer a tela. "On branch master": no laboratório pode aparecer main, conforme a instalação (PEN-05).');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('O Git quer saber quem é você', { placeholder: 'title' });
  await imagem(s, T('git_02_commit_sem_identidade.png'), 0.6, 1.45, 7.0, 3.6, 'O commit recusado: Author identity unknown', { esquerda: true, topo: true });
  cartao(s, 7.9, 1.45, 4.8, 3.6);
  circuloIcone(s, 'FaUserEdit', 8.15, 1.7, 0.75, C.accent1);
  txt(s, 'Dentro da pasta do projeto:', { x: 9.05, y: 1.7, w: 3.5, h: 0.75, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  terminal(s, ['git config user.name "Seu Nome"', 'git config user.email "seu@exemplo.com"'], 8.15, 2.65, 4.3, 1.0, 12);
  txt(s, 'Depois, repita o commit.', { x: 8.15, y: 3.85, w: 4.3, h: 0.5, fontSize: 16 });
  cartao(s, 0.6, 5.3, 12.1, 1.15, { fill: 'FDEBD9', sombra: false });
  circuloIcone(s, 'FaBan', 0.85, 5.5, 0.75, C.accent4);
  txt(s, [{ text: 'No laboratório, sem --global. ', options: { bold: true, color: C.accent4 } }, { text: 'O computador é compartilhado: com --global, o próximo aluno faria commits com o seu nome. Faça o git config em cada projeto.' }],
    { x: 1.85, y: 5.3, w: 10.7, h: 1.15, fontSize: 17, valign: 'middle' });
  s.addNotes('Tela real. O erro aparece de propósito no passo 6 da AT02. A faixa cinza cobre o nome do usuário e do computador que o Git mostra. A última linha da mensagem do Git diz: "Omit --global to set the identity only in this repository". Em casa, num computador só seu, o --global pode ser usado uma vez.');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('O primeiro commit e o histórico', { placeholder: 'title' });
  await imagem(s, T('git_03_config_primeiro_commit.png'), 0.6, 1.45, 8.0, 5.0, 'git config, git status em verde, o primeiro commit e o git log', { esquerda: true, topo: true });
  [['Verde: new file', 'Preparado para o commit'], ['root-commit 3e07225', 'O primeiro commit e o seu código'], ['2 files changed', '2 arquivos, 18 linhas'], ['Author · Date', 'Quem fez e quando']].forEach((c, i) => {
    const y = 1.45 + i * 1.27;
    cartao(s, 8.9, y, 3.8, 1.1);
    txt(s, c[0], { x: 9.1, y: y + 0.05, w: 3.5, h: 0.5, fontSize: 14, bold: true, color: C.accent1, fontFace: 'Courier New', valign: 'middle' });
    txt(s, c[1], { x: 9.1, y: y + 0.55, w: 3.5, h: 0.5, fontSize: 15 });
  });
  s.addNotes('Tela real. O código do commit (3e07225) é diferente em cada computador: depende do autor e da hora. A aluna Ana Souza e o e-mail example.com são fictícios.');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('O ciclo do dia a dia', { placeholder: 'title' });
  await imagem(s, T('git_04_segundo_commit.png'), 0.6, 1.45, 7.2, 3.9, 'modified, git add, git commit e git log --oneline', { esquerda: true, topo: true });
  passos(s, ['Mude o código e salve', 'git status: modified', 'git add Program.cs', 'git commit -m "o que mudou"', 'git log --oneline'], 8.1, 1.45, 4.6, 0.68, 0.8, 15);
  cartao(s, 0.6, 5.6, 12.1, 0.85, { fill: C.background2, sombra: false });
  txt(s, 'HEAD -> master marca a versão em que você está agora. O mais novo fica em cima.', { x: 0.9, y: 5.6, w: 11.6, h: 0.85, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Tela real. A linha da fase foi acrescentada no fim do Program.cs, como no passo 11 da AT02 (Bloco de Notas: notepad Program.cs).');

  s = novo('CONTEUDO', 'Git no Terminal');
  s.addText('bin, obj e o arquivo .gitignore', { placeholder: 'title' });
  await imagem(s, T('git_05_bin_obj_gitignore.png'), 0.6, 1.45, 6.6, 4.4, 'bin e obj no git status; depois do dotnet new gitignore, só o .gitignore', { esquerda: true, topo: true });
  await imagem(s, T('git_06_terceiro_commit.png'), 7.45, 1.45, 5.25, 1.6, 'O commit do .gitignore', { esquerda: true, topo: true });
  cartao(s, 7.45, 3.3, 5.25, 2.55);
  circuloIcone(s, 'FaEyeSlash', 7.7, 3.5, 0.7, C.accent2);
  txt(s, 'dotnet new gitignore', { x: 8.55, y: 3.5, w: 4.0, h: 0.7, fontSize: 16, bold: true, fontFace: 'Courier New', color: C.text2, valign: 'middle' });
  txt(s, 'bin e obj são feitas de novo a cada compilação: não entram no repositório. Faça o .gitignore antes do primeiro git add . sempre que puder.', { x: 7.7, y: 4.3, w: 4.8, h: 1.5, fontSize: 15 });
  s.addNotes('Telas reais. O .gitignore do .NET tem 484 linhas ("1 file changed, 484 insertions(+)"). Se bin e obj já entraram num commit: Guia do Git, seção 15, e Gabarito, seção 3 (testado: git rm -r --cached ., git add ., commit).');

  // ===== E4
  pres.addSection({ title: 'A SA1 no Git' });
  s = novo('CONTEUDO', 'A SA1 no Git');
  s.addText('Uma solução do Visual Studio tem duas pastas', { placeholder: 'title' });
  terminal(s, ['LOG\\Aula04\\SA1_FechamentoTurno\\            <- pasta da SOLUÇÃO: git init aqui', '    SA1_FechamentoTurno.slnx', '    SA1_FechamentoTurno\\                   <- pasta do PROJETO', '        Program.cs', '        SA1_FechamentoTurno.csproj'], 0.6, 1.55, 12.1, 2.35, 17);
  [['FaCheckCircle', 'Pasta de fora (com o .slnx)', 'A solução e o projeto entram juntos no repositório.', C.accent3],
    ['FaTimes', 'Pasta de dentro', 'O .slnx fica de fora. Refazer com o docente.', C.accent4],
    ['FaEyeSlash', 'A pasta .vs/', 'Preferências do Visual Studio. O .gitignore a ignora.', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 4.2, 3.85, 2.25);
    circuloIcone(s, c[0], x + 0.25, 4.4, 0.7, c[3]);
    txt(s, c[1], { x: x + 1.1, y: 4.4, w: 2.6, h: 0.7, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[2], { x: x + 0.25, y: 5.25, w: 3.4, h: 1.1, fontSize: 15 });
  });
  s.addNotes('Estrutura que o Visual Studio 2026 cria com a opção padrão (caixa "Colocar a solução e o projeto no mesmo diretório" desmarcada), conferida na Aula 4. Peça à turma que abra LOG\\Aula04\\SA1_FechamentoTurno no Explorador e encontre o .slnx antes de abrir o Terminal.');

  aberturaAtividade('A SA1 no Git', { n: 3, titulo: 'A SA1 sob controle de versão', formato: 'Individual · Terminal e Visual Studio · 30 min',
    ensinado: ['git init na pasta certa de uma solução', 'O .gitignore com .vs, bin e obj', 'Um commit por melhoria'],
    ferramenta: ['Terminal', 'Visual Studio (editar e salvar)', 'O seu projeto da SA1, na pasta LOG\\Aula04', 'Guia do Git, seção 12'], icone: 'FaGitAlt',
    esperado: ['3 commits com o próprio nome', 'Mensagens que dizem o que mudou', 'git status: working tree clean'],
    conduzir: 'Circule e confira cada repositório com a lista R1 a R6 (git log, git status, git ls-files). Quem travar recebe a AT07 (roteiro com as telas).',
    notas: 'AT03: etapa 1 da SA2 (LOG-SA2, seção 13). Lista de verificação formativa nos Critérios da Aula 5, seção 2. Quem não tem o projeto da SA1 usa a variante do enunciado (SA1_ponto_de_partida.txt). Quem terminar antes faz a AT06 (git diff). O repositório continua nas Aulas 6 a 8: lembre que é nele que entram os próximos commits.' });

  s = novo('CONTEUDO', 'A SA1 no Git');
  s.addText('A SA1: git init e .gitignore', { placeholder: 'title' });
  await imagem(s, T('git_08_sa1_init_status.png'), 0.6, 1.45, 12.1, 2.55, 'git init e git status na pasta da solução: aparece .vs/', { esquerda: true, topo: true });
  await imagem(s, T('git_09_sa1_gitignore.png'), 0.6, 4.15, 7.0, 2.35, 'Depois do dotnet new gitignore, o .vs/ some', { esquerda: true, topo: true });
  cartao(s, 7.9, 4.15, 4.8, 2.3, { fill: C.background2, sombra: false });
  txt(s, 'Antes: .vs/ em vermelho. Depois do dotnet new gitignore: .gitignore no lugar.', { x: 8.15, y: 4.15, w: 4.3, h: 2.3, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Tela esperada da AT03, passos 1 a 3. Telas reais com a solução da SA1 depois de aberta no Visual Studio (por isso o .vs/). Se o aluno ainda não abriu a solução neste computador, o .vs/ não aparece.');

  s = novo('CONTEUDO', 'A SA1 no Git');
  s.addText('A SA1: o primeiro commit', { placeholder: 'title' });
  await imagem(s, T('git_10_sa1_primeiro_commit.png'), 0.6, 1.45, 7.6, 5.0, 'git config, git add, git status com 4 arquivos e o primeiro commit', { esquerda: true, topo: true });
  cartao(s, 8.5, 1.45, 4.2, 5.0);
  circuloIcone(s, 'FaClipboardCheck', 8.75, 1.7, 0.75, C.accent3);
  txt(s, 'Confira: 4 arquivos', { x: 9.65, y: 1.7, w: 2.9, h: 0.75, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['.gitignore', 'SA1_FechamentoTurno.slnx', 'SA1_FechamentoTurno/Program.cs', 'SA1_FechamentoTurno/SA1_FechamentoTurno.csproj']), { x: 8.75, y: 2.65, w: 3.8, h: 2.2, fontSize: 13, fontFace: 'Courier New', paraSpaceAfter: 6 });
  txt(s, 'Apareceu bin, obj ou .vs? Pare e chame o docente.', { x: 8.75, y: 5.1, w: 3.8, h: 1.2, fontSize: 16, bold: true, color: C.accent4 });
  s.addNotes('Tela real. O número de linhas (532) varia com o programa de cada aluno.');

  s = novo('CONTEUDO', 'A SA1 no Git');
  s.addText('A SA1: duas melhorias, dois commits', { placeholder: 'title' });
  cartao(s, 0.6, 1.5, 6.1, 2.35);
  selo(s, 1, 0.85, 1.65, 0.6, C.accent1);
  txt(s, 'O nome de quem fez', { x: 1.6, y: 1.65, w: 4.9, h: 0.6, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['// Autor(a): Seu Nome - LOG, Aula 5'], 0.82, 2.35, 5.66, 0.55, 16);
  txt(s, [{ text: 'git commit -m   ' }, { text: '(tudo numa linha só)', options: { bold: false, fontFace: 'Calibri', color: C.text2, breakLine: true } }, { text: '"Acrescenta o nome do autor no cabeçalho"' }], { x: 0.85, y: 3.0, w: 5.6, h: 0.75, fontSize: 15, bold: true, fontFace: 'Courier New', color: C.text1, valign: 'middle' });
  cartao(s, 0.6, 4.05, 6.1, 2.4);
  selo(s, 2, 0.85, 4.2, 0.6, C.accent1);
  txt(s, 'As horas efetivas na tela', { x: 1.6, y: 4.2, w: 4.9, h: 0.6, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['Console.WriteLine(', '  $"Horas efetivas: {horasEfetivas:F2} h");'], 0.82, 4.9, 5.66, 0.8, 14);
  txt(s, 'Use o nome da sua variável. Caso 1 (900, 27, 45): 7,25 h.', { x: 0.85, y: 5.75, w: 5.6, h: 0.6, fontSize: 16, valign: 'middle' });
  await imagem(s, T('git_12_sa1_historico.png'), 6.95, 1.5, 5.75, 4.95, 'O terceiro commit e o git log da SA1', { esquerda: true, topo: true });
  s.addNotes('Telas reais. Por que :F2? 7,25 está no meio entre 7,2 e 7,3, e o :F1 do .NET mostra 7,2 (arredonda o meio para o par, como os 92,25 da Aula 4). Saída real do caso 1 com a linha nova: Peças boas 873; refugo 3,0 %; 120,4 peças/h; Horas efetivas: 7,25 h; meta 90,9 %.');

  s = novo('CONTEUDO', 'A SA1 no Git');
  s.addText('O Git dentro do Visual Studio', { placeholder: 'title' });
  await imagem(s, T('vs_git_01_alteracoes_do_git.png'), 0.6, 1.45, 5.0, 4.95, 'A janela Alterações do Git e a barra de status do Visual Studio 2026', { esquerda: true, topo: true });
  await imagem(s, T('vs_git_02_menu_commits.png'), 5.9, 1.45, 4.3, 1.8, 'O menu do número de commits na barra de status', { esquerda: true, topo: true });
  cartao(s, 5.9, 3.5, 6.8, 2.9);
  txt(s, lista(['Barra de status: o número de commits (3), o lápis (arquivos mudados) e o ramo (master)', 'O lápis abre a janela Alterações do Git', 'Exibir todas as confirmações abre o histórico ("confirmação" = commit)', 'Nesta UC, os commits são feitos no Terminal; o Visual Studio serve para conferir']), { x: 6.15, y: 3.65, w: 6.3, h: 2.65, fontSize: 15, paraSpaceAfter: 6 });
  s.addNotes('Telas reais do Visual Studio 2026 Enterprise com a solução da SA1 depois dos 3 commits. A janela do histórico não foi capturada para o material: mostre-a ao vivo no projetor e confira na edição Community do laboratório (PEN-05). Mostre depois da AT03 (2 min), quando os repositórios já têm 3 commits: a barra de status e a janela Alterações do Git, na solução da SA1 de um aluno voluntário. A janela do histórico fica para a E6.');

  aberturaAtividade('A SA1 no Git', { n: 4, titulo: 'O repositório do colega', formato: 'Dupla · no Terminal · 15 min',
    ensinado: ['Ler o histórico e o estado de um repositório de outra pessoa', 'Avaliar mensagens de commit', 'Gravar só o que deve entrar'],
    ferramenta: ['Terminal', 'Projeto AT04_RepositorioDoColega', 'git log -p -1 e git diff'], icone: 'FaUsers',
    esperado: ['Achar as 2 mensagens ruins e reescrevê-las', 'Achar o arquivo modificado e o não rastreado', 'Gravar só o Program.cs'],
    conduzir: '10 min em dupla; 5 min de correção com as perguntas do caderno. Nunca dê a resposta: pergunte o que o git status mostra.',
    notas: 'AT04. O colega (Bruno Lima) é fictício. Respostas e saídas reais no Gabarito, seção 4. Lembre que o git config é por repositório: quem esquecer verá Author identity unknown de novo.' });

  s = novo('ATIVIDADE', 'A SA1 no Git');
  s.addText('AT04 — o que investigar', { placeholder: 'title' });
  passos(s, ['git log --oneline: quantos commits há?', 'git log: quem é o autor? Em que dia foram feitos os commits?', 'Quais duas mensagens não dizem o que mudou?', 'git log -p -1 <código>: o que cada commit ruim mudou? Reescreva as duas mensagens no caderno', 'git status: qual arquivo está modificado? Qual é novo e não rastreado?', 'git diff: o que o Bruno acrescentou e não gravou?', 'notepad anotacoes.txt: ele deve entrar no repositório?', 'Grave só o Program.cs: git config, git add Program.cs e um commit com boa mensagem', 'git log --oneline (5 commits) e git status: o que ainda aparece? Por quê?'],
    0.6, 1.45, 12.1, 0.5, 0.555, 15);
  s.addNotes('Se a tela do git log -p encher, a tecla q volta ao prompt. A correção das mensagens antigas fica só no caderno: reescrever o histórico não faz parte desta UC.');

  // ===== E5
  pres.addSection({ title: 'A SA2' });
  s = novo('ESCURO', 'A SA2');
  s.addText('SA2 — Alerta de condição da prensa P-07', { placeholder: 'title' });
  s.addText('Situação-problema · Aulas 5 a 8 · 15 h', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaTrafficLight', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Na SA1, o programa calculou. Na SA2, ele vai decidir.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('LOG-SA2 (aprovada em 15/12/2026): estratégia situação-problema (MSEP p. 116), 15 h = 4 encontros de 225 min. Apresentação da SA2: 15 min (este slide e os quatro seguintes).');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('A situação', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 7.4, 4.9);
  circuloIcone(s, 'FaIndustry', 0.9, 1.8, 0.85, C.accent1);
  txt(s, 'Metalúrgica Horizonte (fictícia)', { x: 1.95, y: 1.8, w: 5.9, h: 0.85, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['A prensa hidráulica P-07 tem dois sensores: temperatura do óleo e vibração', 'A manutenção definiu três faixas: NORMAL, ATENÇÃO e CRÍTICO', 'Os operadores consultam uma tabela impressa e já leram errado', 'Resultado: uma parada não programada da linha']), { x: 0.95, y: 2.9, w: 6.8, h: 3.4, fontSize: 18, paraSpaceAfter: 10 });
  [['FaThermometerHalf', 'Temperatura do óleo', 'em °C', C.accent4], ['FaWaveSquare', 'Vibração', 'em mm/s', C.accent1]].forEach((c, i) => {
    const y = 1.55 + i * 2.5;
    cartao(s, 8.3, y, 4.4, 2.3);
    circuloIcone(s, c[0], 8.6, y + 0.3, 1.0, c[3]);
    txt(s, c[1], { x: 9.8, y: y + 0.3, w: 2.8, h: 0.6, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[2], { x: 9.8, y: y + 0.9, w: 2.8, h: 0.5, fontSize: 17, color: C.accent5 });
  });
  s.addNotes('LOG-SA2, seção 9 (contextualização). Pergunte: "por que uma tabela impressa pode ser lida errado?". Guarde as respostas: elas voltam na AT05.');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('A regra das faixas', { placeholder: 'title' });
  faixa(s, 0.6, 1.55, 12.1, 1.2, 'CRÍTICO', 'temperatura maior ou igual a 85 °C  ou  vibração maior ou igual a 11 mm/s', 'C0392B', 'FBE3E0');
  faixa(s, 0.6, 2.95, 12.1, 1.2, 'ATENÇÃO', 'temperatura maior ou igual a 70 °C  ou  vibração maior ou igual a 7 mm/s', 'B9770E', 'FFF4D6');
  faixa(s, 0.6, 4.35, 12.1, 1.2, 'NORMAL', 'nos demais casos', '2E8B57', 'E3F4EA');
  cartao(s, 0.6, 5.8, 12.1, 0.7, { fill: C.background2, sombra: false });
  txt(s, 'Limites criados para esta situação didática: não são norma técnica.', { x: 0.9, y: 5.8, w: 11.6, h: 0.7, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('LOG-SA2, seções 9 e 17 ("deixar claro aos alunos que não são norma técnica"). Destaque o "ou": basta um dos sensores para acionar a faixa. Destaque o "maior ou igual": o valor do limite pertence à faixa de cima.');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('O desafio e o que você vai entregar', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 6.2, 4.9);
  circuloIcone(s, 'FaBullseye', 0.85, 1.8, 0.8, C.accent2);
  txt(s, 'O desafio', { x: 1.85, y: 1.8, w: 4.8, h: 0.8, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Algoritmo e fluxograma da classificação', 'Programa que lê as duas leituras, recusa valores inválidos e informa a faixa', 'Achar, com o depurador, o defeito de uma versão antiga', 'Tudo num repositório Git, um commit por etapa']), { x: 0.85, y: 2.85, w: 5.75, h: 3.5, fontSize: 17, paraSpaceAfter: 8 });
  cartao(s, 7.1, 1.55, 5.6, 4.9);
  circuloIcone(s, 'FaInbox', 7.35, 1.8, 0.8, C.accent3);
  txt(s, 'Resultados esperados', { x: 8.35, y: 1.8, w: 4.2, h: 0.8, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Fluxograma com decisões', 'Programa classificador em C#', 'Teste de mesa com 70, 85, 7 e 11', 'Relato do defeito encontrado', 'Repositório com histórico de commits']), { x: 7.35, y: 2.85, w: 5.15, h: 3.5, fontSize: 17, paraSpaceAfter: 8 });
  s.addNotes('LOG-SA2, seções 10 (desafio) e 11 (resultados esperados). Recursos: Visual Studio com depurador, Git, draw.io, bateria de casos e versão defeituosa fornecidas pelo docente (seção 12).');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('A SA2 em quatro aulas', { placeholder: 'title' });
  [['Aula 5', 'Git e a tabela das faixas', 'Terminal e papel', 'FaGitAlt'], ['Aula 6', 'Decisões em C#: if/else e tabela-verdade', 'Visual Studio e draw.io', 'FaProjectDiagram'], ['Aula 7', 'Decisões encadeadas, teste de mesa e depurador', 'Visual Studio', 'FaBug'], ['Aula 8', 'Entrega: o classificador da P-07', 'Com o histórico de commits', 'FaFlagCheckered']].forEach((c, i) => {
    const x = 0.6 + i * 3.08;
    cartao(s, x, 1.6, 2.8, 3.5, { line: i === 0 ? C.accent2 : undefined });
    circuloIcone(s, c[3], x + 0.95, 1.85, 0.9, i === 0 ? C.accent2 : C.accent1);
    txt(s, c[0], { x: x + 0.2, y: 2.95, w: 2.4, h: 0.45, fontSize: 16, bold: true, color: C.accent5, align: 'center' });
    txt(s, c[1], { x: x + 0.2, y: 3.4, w: 2.4, h: 1.0, fontSize: 16, bold: true, color: C.text2, align: 'center' });
    txt(s, c[2], { x: x + 0.2, y: 4.45, w: 2.4, h: 0.5, fontSize: 14, color: C.accent3, align: 'center' });
    if (i < 3) circuloIcone(s, 'FaArrowRight', x + 2.84, 3.15, 0.2, C.accent5);
  });
  cartao(s, 0.6, 5.4, 12.1, 1.05, { fill: C.background2, sombra: false });
  txt(s, 'Na Aula 8, o repositório precisa ter pelo menos 4 commits com mensagens que descrevem a mudança (critério CR05). Os 3 de hoje já contam.', { x: 0.9, y: 5.4, w: 11.6, h: 1.05, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Aulas do plano de ensino: LOG-A005 a LOG-A008 (LOG-SA2, seção 4). Critérios CR01 a CR06 na seção 14 da SA2; detalhes de onde cada um aparece nos Critérios da Aula 5, seção 1. O resultado da SA2 é registrado na Aula 8; a conversão em menção segue o Regimento (PEN-04).');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('Decidir: perguntas de sim ou não', { placeholder: 'title' });
  circuloIcone(s, 'FaBatteryQuarter', 0.6, 1.55, 1.0, C.accent4);
  txt(s, 'A barra de energia no jogo vai de 0 a 100. O jogo mostra FIM DE JOGO, PERIGO ou OK.', { x: 1.85, y: 1.55, w: 10.8, h: 1.0, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  passos(s, ['A energia é menor ou igual a 0?   Sim → FIM DE JOGO   ·   Não → pergunta 2', 'A energia é menor ou igual a 25?   Sim → PERIGO   ·   Não → OK'], 0.6, 2.85, 12.1, 0.75, 0.9, 17);
  tabela(s, [['Energia', 'Pergunta 1 (≤ 0?)', 'Pergunta 2 (≤ 25?)', 'Resultado'],
    ['80', 'Não', 'Não', 'OK'],
    ['25', 'Não', 'Sim', 'PERIGO (25 é "menor ou igual")'],
    ['0', 'Sim', '—', 'FIM DE JOGO']], 0.6, 4.75, 12.1, [1.8, 3.0, 3.0, 4.3], { tam: 16, rowH: 0.42, destaque: [2] });
  s.addNotes('Material Teórico, seção 11. Capacidade LOG-CB02 (PC p. 29): tomada de decisão para elaborar o algoritmo. Sem código hoje: o if/else é da Aula 6. Pergunte: e com energia 26?');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('Por que a ordem das perguntas importa', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.9, 3.7, { line: 'C0392B' });
  circuloIcone(s, 'FaTimes', 0.85, 1.8, 0.75, C.accent4);
  txt(s, 'Perguntando primeiro "≤ 25?"', { x: 1.8, y: 1.8, w: 4.5, h: 0.75, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Energia 0: "0 é menor ou igual a 25?" Sim → PERIGO. Mas o jogo já acabou!', { x: 0.85, y: 2.8, w: 5.4, h: 2.3, fontSize: 18 });
  cartao(s, 6.8, 1.55, 5.9, 3.7, { line: '2E8B57' });
  circuloIcone(s, 'FaCheck', 7.05, 1.8, 0.75, C.accent3);
  txt(s, 'Perguntando primeiro "≤ 0?"', { x: 8.0, y: 1.8, w: 4.5, h: 0.75, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Energia 0: "0 é menor ou igual a 0?" Sim → FIM DE JOGO. Certo.', { x: 7.05, y: 2.8, w: 5.4, h: 2.3, fontSize: 18 });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 0.85, 5.62, 0.7, C.accent6);
  txt(s, 'A situação mais grave é perguntada primeiro. E o valor exato do limite é onde mais acontecem erros.', { x: 1.8, y: 5.5, w: 10.8, h: 0.95, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('LOG-SA2, seção 17: "testar ATENÇÃO antes de CRÍTICO é o erro mais comum". Não diga isso da P-07 ainda: deixe a dupla descobrir na Parte D da AT05.');

  aberturaAtividade('A SA2', { n: 5, titulo: 'A tabela das faixas da P-07', formato: 'Dupla · no papel · 35 min (25 + 10 de correção)',
    ensinado: ['Aplicar a regra das faixas a leituras reais', 'O valor-limite e o "maior ou igual"', 'A decisão como perguntas em ordem'],
    ferramenta: ['Caderno de atividades, AT05', 'Material Teórico, seções 10 a 12', 'Lápis e borracha'], icone: 'FaPencilAlt',
    esperado: ['Pelo menos 9 das 10 leituras certas', 'double para as leituras, string para a faixa', 'Perguntas que começam por CRÍTICO'],
    conduzir: 'Circule e, nas leituras-limite, pergunte "por quê?". Anote as falas sobre a ordem das perguntas (pensamento analítico).',
    notas: 'AT05: desafio profissional da aula, formativo. Capacidades LOG-CB02 e LOG-CB12. Respostas no Gabarito, seção 5. Primeira observação do pensamento analítico (LOG-CS02, capacidade da SA2), sem nível hoje (decisão aprovada com a v0.1, Critérios, seção 4). A correção (10 min) acontece na E6.' });

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 — classifique as leituras', { placeholder: 'title' });
  tabela(s, [['Leitura', 'Temperatura (°C)', 'Vibração (mm/s)', 'Faixa', 'Limite?'],
    ['1', '65,0', '4,2', '', ''], ['2', '70,0', '3,0', '', ''], ['3', '69,9', '6,9', '', ''], ['4', '84,9', '6,5', '', ''], ['5', '85,0', '2,0', '', ''],
    ['6', '60,0', '7,0', '', ''], ['7', '72,0', '11,0', '', ''], ['8', '90,0', '12,5', '', ''], ['9', '55,0', '10,9', '', ''], ['10', '86,0', '8,0', '', '']], 0.6, 1.45, 7.6, [1.1, 1.9, 1.8, 1.7, 1.1], { tam: 14, rowH: 0.43 });
  cartao(s, 8.5, 1.45, 4.2, 5.0);
  txt(s, [{ text: 'Parte A: ', options: { bold: true, color: C.text2 } }, { text: 'a faixa de cada leitura; L se algum valor está exatamente em 70, 85, 7 ou 11.', options: { breakLine: true } },
    { text: 'Parte B: ', options: { bold: true, color: C.text2 } }, { text: 'o tipo C# da temperatura, da vibração e da faixa.', options: { breakLine: true } },
    { text: 'Parte C: ', options: { bold: true, color: C.text2 } }, { text: 'as perguntas de sim ou não, em ordem.', options: { breakLine: true } },
    { text: 'Parte D: ', options: { bold: true, color: C.text2 } }, { text: 'o que daria errado perguntando primeiro por ATENÇÃO?' }], { x: 8.75, y: 1.65, w: 3.75, h: 4.6, fontSize: 15, paraSpaceAfter: 10 });
  s.addNotes('As leituras são dados demonstrativos, criados para a atividade, não medições reais. Deixe este slide no projetor durante a AT05.');

  // ===== E6
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Correção da AT05', { placeholder: 'title' });
  tabela(s, [['Leitura', 'Temperatura', 'Vibração', 'Qual pergunta responde "sim" primeiro?', 'Faixa'],
    ['2', '70,0', '3,0', '', ''], ['5', '85,0', '2,0', '', ''], ['6', '60,0', '7,0', '', ''], ['7', '72,0', '11,0', '', ''], ['3', '69,9', '6,9', '', '']], 0.6, 1.5, 12.1, [1.3, 1.8, 1.6, 5.4, 2.0], { tam: 16, rowH: 0.55 });
  cartao(s, 0.6, 5.0, 12.1, 1.45, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaQuestion', 0.85, 5.3, 0.8, C.accent1);
  txt(s, 'Para cada leitura, uma dupla responde e explica. As outras conferem na própria ficha. Comece pelas leituras exatamente no limite.', { x: 1.9, y: 5.0, w: 10.6, h: 1.45, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('E6, 10 min. Preencha a tabela ao vivo com as respostas das duplas (confira no Gabarito, seção 5, aberto só na tela do docente). Depois, pergunte as outras cinco rapidamente. Recolha as fichas e anote quais leituras tiveram mais erros: elas abrem a Aula 6.');

  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Confira o seu repositório da SA1', { placeholder: 'title' });
  terminal(s, ['PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git log --oneline', 'PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git status', 'PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git ls-files'], 0.6, 1.5, 12.1, 1.4, 15);
  tabela(s, [['Item', 'Está certo quando...'],
    ['R1', 'O git ls-files mostra o .slnx e SA1_FechamentoTurno/Program.cs'],
    ['R2', 'O autor dos commits é você'],
    ['R3', 'Há pelo menos 3 commits'],
    ['R4', 'Todas as mensagens dizem o que mudou'],
    ['R5', 'O git status diz working tree clean'],
    ['R6', 'Não há bin, obj nem .vs no git ls-files']], 0.6, 3.1, 12.1, [1.3, 10.8], { tam: 16, rowH: 0.47, negritoCol0: true });
  s.addNotes('E6, 10 min. 7 min de autoconferência com a lista do docente (Critérios, seção 2). Depois, 3 min: abra no Visual Studio a janela do histórico (Exibir todas as confirmações) no repositório de um voluntário e mostre os 3 commits com autor e data. Quem não foi conferido na E4 é conferido no início da Aula 6, no mesmo repositório.');

  s = novo('ATIVIDADE', 'Fechamento');
  s.addText('O semáforo da aula', { placeholder: 'title' });
  [['FaCheckCircle', 'Verde', 'Sei fazer sozinho(a)', '2E8B57'], ['FaBook', 'Amarelo', 'Faço com o Guia ao lado', 'B9770E'], ['FaHandPaper', 'Vermelho', 'Ainda não sei', 'C0392B']].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 1.6);
    circuloIcone(s, c[0], x + 0.25, 1.75, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.2, y: 1.7, w: 2.5, h: 0.55, fontSize: 19, bold: true, color: c[3] });
    txt(s, c[2], { x: x + 1.2, y: 2.25, w: 2.5, h: 0.7, fontSize: 15 });
  });
  txt(s, lista(['Sei criar um repositório e fazer o primeiro commit', 'Sei ler o git status e dizer o que falta para o commit', 'Sei escrever uma mensagem de commit que diz o que mudou', 'Sei para que serve o .gitignore', 'Entendi o desafio da SA2 e a regra das faixas da P-07']), { x: 0.9, y: 3.5, w: 11.6, h: 2.9, fontSize: 18, paraSpaceAfter: 8 });
  s.addNotes('E6, 5 min: 3 para marcar e 2 para recolher. Última página do caderno (autoavaliação, MSEP p. 129). Recolha e conte os vermelhos de cada frase: a Aula 6 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: decisões em C#', { placeholder: 'title' });
  s.addText('if/else, operadores lógicos e a tabela-verdade das faixas da P-07.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCodeBranch', 10.2, 2.4, 2.0, C.accent3);
  txt(s, 'As perguntas de sim ou não de hoje viram código. E cada etapa vira um commit.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('Aula 6 (plano de ensino, linha LOG-A006): "Decisões: if/else, operadores lógicos e tabela-verdade", conhecimentos 1.2.2, 1.3, 3.3.3, 3.4, 3.4.1 e 3.4.2. Traga as fichas da AT05 corrigidas.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
