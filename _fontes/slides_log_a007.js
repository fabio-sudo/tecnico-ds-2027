// Gera a apresentação da Aula 7 de LOG (LOG-A007): Aula_007/Apresentacao.pptx
// Uso: node slides_log_a007.js
// Empresa, pessoas e dados fictícios (Metalúrgica Horizonte). Código lido dos Program.cs testados (codigo_a007.py,
// .NET 10, 22/12/2026); fluxogramas reais do draw.io (capturas_a007.py); telas reais do Terminal e do depurador do Visual Studio (telas_a007.py).
// As respostas das rodadas da AT01, do teste de mesa e do defeito da versão antiga ficam só nas anotações (o PDF vai para os alunos).
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_007');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a007_slides');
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
pres.title = 'LOG — Aula 7: decisões encadeadas, teste de mesa e depuração';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A007';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 7 — Decisões encadeadas, teste de mesa e depuração · Metalúrgica Horizonte, pessoas e dados são fictícios';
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
    'FaStepForward', 'FaStop', 'FaDotCircle', 'FaTable', 'FaMedal', 'FaBatteryFull', 'FaPen', 'FaFilter', 'FaRoute', 'FaSortAmountDown', 'FaHandPointUp', 'FaLevelDownAlt'];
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

// ---------- Aula 7: utilidades ----------
const CF = (p, de = 1, ate = 999) => fs.readFileSync(path.join(AULA, 'Codigo_Fonte', p, 'Program.cs'), 'utf8')
  .replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n').slice(de - 1, ate);
const BLD = (n) => path.join(__dirname, 'build', 'a007', n);

function tamanhoLinha(texto, largura, max = 30) {
  // Courier New: cada caractere ocupa cerca de 0,6 do tamanho da fonte.
  return Math.max(16, Math.min(max, Math.floor(largura / (texto.length * 0.6 / 72))));
}

function codigoNumerado(s, linhas, primeira, x, y, w, h, tam = 12) {
  // Código C# com o número de cada linha à esquerda, como no editor (para o teste de mesa).
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: VS.fundo }, line: { type: 'none' }, objectName: 'Código C# com números de linha' });
  const runs = [];
  linhas.forEach((l, k) => {
    const n = String(primeira + k).padStart(2, ' ');
    runs.push({ text: n + '  ', options: { color: '858585' } });
    const r = trechosCs(l);
    if (k < linhas.length - 1) r[r.length - 1].options.breakLine = true;
    runs.push(...r);
  });
  s.addText(runs, { x: x + 0.2, y: y + 0.12, w: w - 0.4, h: h - 0.24, fontFace: 'Courier New', fontSize: tam, valign: 'top', margin: 0, isTextBox: true, paraSpaceAfter: 3 });
}

function tabelaVazia(cab, linhas) {
  return [cab, ...linhas.map((l) => l.concat(Array(cab.length - l.length).fill('')))];
}

// Os três programas da AT01 (os mesmos do caderno; testados em codigo_a007.py)
const PROG_A = ['if (golsTime > golsAdversario)          // caminho 1', '{', '    Console.WriteLine("VITÓRIA: +3 pontos");', '}',
  'else if (golsTime == golsAdversario)    // caminho 2', '{', '    Console.WriteLine("EMPATE: +1 ponto");', '}',
  'else                                    // caminho 3', '{', '    Console.WriteLine("DERROTA: 0 pontos");', '}'];
const PROG_B = ['if (bateria <= 5)', '{', '    Console.WriteLine("1 - Desligando...");', '}', 'else if (bateria <= 20)', '{',
  '    Console.WriteLine("2 - Bateria fraca");', '}', 'else', '{', '    Console.WriteLine("3 - Bateria OK");', '}'];
const PROG_C = ['if (bateria <= 20)', '{', '    Console.WriteLine("1 - Bateria fraca");', '}', 'else if (bateria <= 5)', '{',
  '    Console.WriteLine("2 - Desligando...");', '}', 'else', '{', '    Console.WriteLine("3 - Bateria OK");', '}'];
const PROGRAMAS = {
  A: { nome: 'o resultado da partida', icone: 'FaFutbol', linhas: PROG_A },
  B: { nome: 'a bateria do controle', icone: 'FaBatteryFull', linhas: PROG_B },
  C: { nome: 'a bateria, com as perguntas trocadas', icone: 'FaRandom', linhas: PROG_C },
};

function rodada(n, letra, valores, notas) {
  const p = PROGRAMAS[letra];
  const s = novo('ATIVIDADE', 'else if');
  s.addText(`Rodada ${n} de 10`, { placeholder: 'title' });
  chip(s, '20 segundos para a equipe · ao sinal, todos levantam 1, 2 ou 3 dedos', 0.6, 1.38, 7.2, C.accent5);
  circuloIcone(s, p.icone, 0.6, 1.98, 0.6, letra === 'C' ? C.accent2 : C.accent1);
  txt(s, `Programa ${letra}: ${p.nome}`, { x: 1.35, y: 1.98, w: 6.6, h: 0.6, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, p.linhas, 0.6, 2.75, 7.6, 4.05, 14);
  cartao(s, 8.55, 1.98, 4.15, 4.82);
  circuloIcone(s, 'FaKeyboard', 8.85, 2.25, 0.7, C.accent1);
  txt(s, 'O valor digitado', { x: 9.7, y: 2.25, w: 2.9, h: 0.7, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  const maior = valores.reduce((a, b) => (a.length > b.length ? a : b));
  txt(s, valores.map((v, k) => ({ text: v, options: { breakLine: k < valores.length - 1 } })),
    { x: 8.85, y: 3.2, w: 3.6, h: 1.6, fontFace: 'Courier New', fontSize: tamanhoLinha(maior, 3.5, 28), bold: true, valign: 'middle', paraSpaceAfter: 8 });
  txt(s, 'Qual caminho:\n1, 2 ou 3?', { x: 8.85, y: 5.0, w: 3.6, h: 1.5, fontSize: 26, bold: true, color: C.accent2, align: 'center', valign: 'middle' });
  s.addNotes(notas);
  return s;
}

async function montar() {
  await carregarIcones();
  let s;

  // ===== E1 — Devolutiva da Aula 6 (slides 1 a 5)
  pres.addSection({ title: 'Abertura' });
  s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 7', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Decisões encadeadas, teste de mesa e depuração', { placeholder: 'title' });
  s.addText('else if, a ordem das perguntas, o programa no papel e no depurador, e as três faixas da prensa P-07', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA2 — Alerta de condição da prensa P-07', { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Três caminhos: else if', 'Teste de mesa e depurador', 'A SA2: três faixas'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('E1, slides 1 a 3: 3 min. Recorte definido pelo docente responsável em 22/12/2026: a leitura inválida é a que está fora da faixa de uma ficha didática do sensor (0 a 150 °C; 0 a 50 mm/s; valores fictícios); o depurador é treinado num jogo (as estrelas da fase), junto com o docente, e depois usado sozinho na versão antiga da P-07; o teste de mesa é feito no papel, com a tabela pronta. Avaliação formativa (plano de ensino, linha LOG-A007: evidência "Teste de mesa e relato do defeito"). As respostas das rodadas da AT01, da correção do teste de mesa e do defeito da versão antiga ficam só nestas anotações: o PDF da apresentação vai para os alunos.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomada', '15 min', 'O que faltou na Aula 6 e o seu repositório', C.accent1, 'FaHistory'],
    ['else if', '35 min', 'Três caminhos e o jogo "qual caminho?"', C.accent3, 'FaSitemap'],
    ['Prática', '30 min', 'O nível do jogador', C.accent3, 'FaLaptopCode'],
    ['Teste de mesa', '20 min', 'O programa no papel', C.accent3, 'FaPencilAlt'],
    ['Depurador', '25 min', 'O programa linha por linha', C.accent3, 'FaBug'],
    ['A SA2', '75 min', 'A P-07: três faixas, recusa e o defeito', C.accent2, 'FaIndustry'],
    ['Fechamento', '25 min', 'Correção, histórico e semáforo', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 1.75;
    cartao(s, x, 1.6, 1.62, 3.75, { line: i === 5 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.15, 1.82, 0.62, b[3]);
    txt(s, b[1], { x: x + 0.82, y: 1.82, w: 0.78, h: 0.62, fontSize: 14, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[0], { x: x + 0.15, y: 2.6, w: 1.35, h: 0.8, fontSize: 16, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.15, y: 3.45, w: 1.35, h: 1.8, fontSize: 14 });
  });
  chip(s, 'Intervalo de 15 min depois do teste de mesa (não conta na carga horária)', 2.6, 5.7, 8.1, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.35, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Blocos: E1 retomada (15 min); E2 else if, demonstração e AT01 (35 min); E3 AT02 (30 min); E4 teste de mesa e AT03 (20 min); intervalo de 15 min; E5 depurador e AT04 (25 min); E6 SA2 e AT05 (75 min); E7 fechamento (25 min). 15 + 35 + 30 + 20 + 25 + 75 + 25 = 225 min letivos.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Jogo: qual caminho?', 'Equipes, dedos', '15 min', 'FaTrophy', C.accent1],
    ['O nível do jogador', 'Visual Studio, junto', '30 min', 'FaMedal', C.accent3],
    ['Teste de mesa: as estrelas', 'Papel e lápis', '15 min', 'FaPencilAlt', C.accent3],
    ['O depurador nas estrelas', 'Visual Studio, dupla', '20 min', 'FaBug', C.accent1],
    ['A P-07: três faixas e o defeito', 'SA2, individual', '78 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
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
  s.addNotes('AT05: 70 min na E6 e 8 min de correção na E7. AT06 (o nível do jogador com recusa) é a complementar, para quem terminar a AT05 antes. AT07 (roteiro da AT05 com as telas esperadas) é a de apoio, por indicação do docente. As tabelas e o semáforo estão no caderno.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('O que o programa da Aula 6 ainda não faz', { placeholder: 'title' });
  [['60,0', '7,0', 'Pela regra completa, é ATENÇÃO (7,0 ≥ 7).', 'B9770E'],
    ['-300', '2,0', 'Temperatura impossível, e o programa aceita.', C.accent4]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    consoleTela(s, ['Temperatura do óleo (°C): ' + c[0], 'Vibração (mm/s): ' + c[1], 'Faixa: NÃO CRÍTICO'], x, 1.55, 3.85, 1.55, 13);
    txt(s, c[2], { x, y: 3.3, w: 3.85, h: 1.0, fontSize: 16, bold: true, color: c[3] });
  });
  cartao(s, 8.85, 1.55, 3.85, 2.75);
  circuloIcone(s, 'FaTrafficLight', 9.1, 1.75, 0.7, C.accent4);
  txt(s, 'O semáforo da Aula 6', { x: 9.95, y: 1.7, w: 2.6, h: 0.8, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'A frase com mais vermelhos: ________________', { x: 9.1, y: 2.75, w: 3.4, h: 1.3, fontSize: 15, valign: 'middle' });
  cartao(s, 0.6, 4.6, 12.1, 1.8, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLayerGroup', 0.9, 4.95, 0.9, C.accent1);
  txt(s, [{ text: 'Hoje: ', options: { bold: true, color: C.text2 } }, { text: 'a terceira faixa com o else if, a recusa das leituras impossíveis e duas formas de conferir um programa: no papel e no depurador.' }], { x: 2.1, y: 4.6, w: 10.3, h: 1.8, fontSize: 19, valign: 'middle' });
  s.addNotes('E1, 5 min. Escreva no quadro a frase do semáforo da Aula 6 com mais vermelhos e retome em 1 min. Depois execute, no projetor, o seu SA2_AlertaP07 da Aula 6 (a sua solução copiada para LOG\\Demonstracao) com as duas leituras: as duas telas são saídas reais do programa da Aula 6 (codigo_a006.py testar, 22/12/2026), sem o cabeçalho. Pergunte "o que falta?" antes de mostrar o quadro de baixo.');

  s = novo('CONTEUDO', 'Abertura');
  s.addText('Confira o seu repositório da SA1', { placeholder: 'title' });
  terminal(s, ['PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git log --oneline', 'PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git status'], 0.6, 1.5, 12.1, 0.95, 15);
  await imagem(s, T('git_17_sa2_antes_da_aula7.png'), 0.6, 2.7, 7.6, 2.6, 'Tela real: git log com 5 commits e git status com working tree clean', { esquerda: true, topo: true });
  cartao(s, 8.6, 2.7, 4.1, 3.6);
  txt(s, 'Está pronto quando...', { x: 8.85, y: 2.85, w: 3.6, h: 0.5, fontSize: 17, bold: true, color: C.text2 });
  txt(s, lista(['o git log mostra 5 commits: 3 da Aula 5 e 2 da Aula 6', 'o git status diz working tree clean', 'a pasta LOG\\Aula07 está criada, com os arquivos da aula']), { x: 8.85, y: 3.45, w: 3.6, h: 2.7, fontSize: 15, paraSpaceAfter: 8 });
  txt(s, 'Os códigos dos commits são diferentes em cada computador.', { x: 0.6, y: 5.6, w: 7.6, h: 0.5, fontSize: 14, italic: true, color: C.accent5 });
  s.addNotes('E1, 7 min. Todos abrem o Terminal na pasta da solução da SA1 e digitam os dois comandos (Guia do Git, seção 18). Anote quem não tem os 5 commits: esse aluno faz a AT07 da Aula 6 no começo da E6, antes da Parte A da AT05 de hoje. Peça que todos criem LOG\\Aula07 e descompactem o .zip da aula nela.');

  // ===== E2 — Três caminhos: o else if (slides 6 a 24)
  pres.addSection({ title: 'else if' });
  s = novo('CONTEUDO', 'else if');
  s.addText('else if: um entre três caminhos', { placeholder: 'title' });
  codigo(s, CF('Exemplo_BarraCompleta', 7, 18), 0.6, 1.55, 6.6, 4.35, 14, 'middle');
  [['1', 'O if faz a primeira pergunta.'], ['2', 'O else if só é perguntado quando a resposta de cima foi Não.'], ['3', 'O else não tem pergunta: é o caminho de quando todas deram Não.']].forEach((c, i) => {
    const y = 1.55 + i * 1.2;
    cartao(s, 7.55, y, 5.15, 1.05);
    selo(s, c[0], 7.75, y + 0.22, 0.6, C.accent2);
    txt(s, c[1], { x: 8.55, y, w: 4.0, h: 1.05, fontSize: 16, valign: 'middle' });
  });
  chip(s, 'Decisão encadeada: if, else if, else', 7.55, 5.3, 5.15, C.accent1);
  txt(s, 'A primeira resposta Sim ganha: as perguntas de baixo não são feitas. Só um caminho acontece.', { x: 0.6, y: 6.1, w: 12.1, h: 0.7, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('E2, 2 min. Código do Exemplo_BarraCompleta (Material Teórico, seção 2), conhecimento 3.4.3 Encadeada (PC p. 29). Leia de cima para baixo com a turma. A barra da Aula 5 tinha três situações; na Aula 6 o programa só tinha duas (PERIGO ou OK). Saídas reais: 80 e 26 → OK; 25 e 1 → PERIGO; 0 e -5 → FIM DE JOGO.');

  s = novo('CONTEUDO', 'else if');
  s.addText('Demonstração: a barra de energia completa', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 4.2, 4.95, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaGamepad', 0.9, 1.8, 0.8, C.accent1);
  txt(s, 'A regra do jogo (Aula 5)', { x: 1.85, y: 1.8, w: 2.8, h: 0.8, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['energia 0 ou menos: FIM DE JOGO', 'energia até 25: PERIGO', 'mais de 25: OK']), { x: 0.9, y: 2.85, w: 3.7, h: 1.9, fontSize: 18, paraSpaceAfter: 10 });
  txt(s, 'Onde entra a terceira situação?', { x: 0.9, y: 4.9, w: 3.7, h: 1.2, fontSize: 22, bold: true, color: C.accent2 });
  const demo = fs.readFileSync(path.join(AULA, 'Material_do_Docente', 'Demonstracao_BarraCompleta', 'Program.cs'), 'utf8').replace(/^\uFEFF/, '').replace(/\r/g, '').replace(/\n+$/, '').split('\n').slice(3);
  codigo(s, demo.concat(['', '// FIM DE JOGO: escrito agora, com a turma']), 5.1, 1.55, 7.6, 3.75, 14);
  consoleTela(s, ['Energia do personagem (0 a 100): 0', 'Barra: PERIGO (vermelha)'], 5.1, 5.5, 4.3, 1.0, 13);
  txt(s, 'Com energia 0, o jogo acabou. A barra diz PERIGO?', { x: 9.6, y: 5.5, w: 3.1, h: 1.0, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Demonstração, 3 min neste slide (Guia do docente, seção 3, E2). Projeto Material_do_Docente/Demonstracao_BarraCompleta copiado para LOG\\Demonstracao: é a barra da Aula 6. 1) Execute com 0: aparece "Barra: PERIGO (vermelha)" (saída real). 2) Pergunte onde escrever o FIM DE JOGO. Se ninguém propuser, escreva DE PROPÓSITO depois do if: else if (energia <= 0) { Console.WriteLine("FIM DE JOGO"); }. Execute com 0 e com -5: as duas dão "Barra: PERIGO (vermelha)" (saídas reais). Pergunte: por que o FIM DE JOGO não aparece? Porque 0 já é menor ou igual a 25: a primeira pergunta pega o valor. 3) Troque a ordem e passe ao próximo slide.');

  s = novo('CONTEUDO', 'else if');
  s.addText('Na ordem certa: o que vai aparecer?', { placeholder: 'title' });
  codigo(s, ['if (energia <= 0)  ...  else if (energia <= 25)  ...  else  ...'], 0.6, 1.5, 12.1, 0.75, 16, 'middle');
  tabela(s, tabelaVazia(['Energia', 'energia <= 0', 'energia <= 25', 'O que aparece?'], [['80'], ['26'], ['25'], ['1'], ['0'], ['-5']]),
    0.6, 2.5, 12.1, [1.9, 2.6, 2.6, 5.0], { tam: 18, rowH: 0.47 });
  circuloIcone(s, 'FaLightbulb', 0.6, 6.05, 0.65, C.accent6);
  txt(s, 'Escreva Sim, Não ou "não é feita". Preveja primeiro; depois, o Visual Studio confere.', { x: 1.45, y: 6.05, w: 11.2, h: 0.65, fontSize: 17, valign: 'middle' });
  s.addNotes('Demonstração, 3 min. Com a ordem trocada (o if (energia <= 0) primeiro), execute os 6 casos, com a turma dizendo antes. Saídas reais (Exemplo_BarraCompleta, 22/12/2026): 80 → Não, Não, "Barra: OK (verde)"; 26 → Não, Não, OK; 25 → Não, Sim, "Barra: PERIGO (vermelha)"; 1 → Não, Sim, PERIGO; 0 → Sim, não é feita, "FIM DE JOGO"; -5 → Sim, não é feita, FIM DE JOGO. Destaque o 0 e o -5: a segunda pergunta não é feita. Preencha no quadro a cada execução.');

  s = novo('CONTEUDO', 'else if');
  s.addText('Exemplo: o resultado da partida', { placeholder: 'title' });
  codigo(s, CF('Exemplo_ResultadoDaPartida', 4, 20), 0.6, 1.5, 7.4, 4.75, 13);
  txt(s, 'Três execuções reais', { x: 8.4, y: 1.5, w: 4.3, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  [['3', '1', 'VITÓRIA: +3 pontos'], ['2', '2', 'EMPATE: +1 ponto'], ['0', '1', 'DERROTA: 0 pontos']].forEach((c, i) => {
    consoleTela(s, ['Gols do nosso time: ' + c[0], 'Gols do adversário: ' + c[1], c[2]], 8.4, 2.05 + i * 1.4, 4.3, 1.25, 13);
  });
  txt(s, 'Por que o else não tem pergunta?', { x: 0.6, y: 6.25, w: 12.1, h: 0.55, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  s.addNotes('E2, 4 min. Projeto Codigo_Fonte/Exemplo_ResultadoDaPartida (Material Teórico, seção 3): campeonato de futsal da escola, fictício. Saídas reais de 22/12/2026. Resposta: se não foi vitória (>) nem empate (==), só sobra a derrota; não precisa perguntar. Se perguntarem: 0 x 0 também é empate (saída real "EMPATE: +1 ponto"); vai aparecer no jogo da AT01.');

  s = novo('CONTEUDO', 'else if');
  s.addText('Losangos em cascata', { placeholder: 'title' });
  await imagem(s, BLD('barra_slide.png'), 0.6, 1.45, 5.6, 5.4, 'Fluxograma real do draw.io: a barra de energia completa, com dois losangos em cascata');
  [['1', 'O primeiro losango é o if: energia ≤ 0?'], ['2', 'O segundo losango fica na seta Não do primeiro: é o else if.'], ['3', 'A última seta Não leva ao else: a barra OK.']].forEach((c, i) => {
    const y = 1.55 + i * 1.3;
    cartao(s, 6.7, y, 6.0, 1.12);
    selo(s, c[0], 6.9, y + 0.26, 0.6, C.accent1);
    txt(s, c[1], { x: 7.7, y, w: 4.85, h: 1.12, fontSize: 17, valign: 'middle' });
  });
  cartao(s, 6.7, 5.55, 6.0, 1.15, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaProjectDiagram', 6.9, 5.75, 0.75, C.accent3);
  txt(s, 'Cada losango tem uma seta Sim e uma seta Não. Todos os caminhos chegam ao Fim.', { x: 7.85, y: 5.55, w: 4.7, h: 1.15, fontSize: 16, valign: 'middle' });
  s.addNotes('E2, 3 min. Fluxograma real do draw.io (Atividades/drawio/Exemplo_BarraCompleta.drawio), sem o título e a nota. No projetor, abra o arquivo no draw.io e aponte cada parte (Guia do draw.io, seção 13). Retomada da Aula 6: o losango é a decisão.');

  s = novo('CONTEUDO', 'else if');
  s.addText('A ordem das perguntas importa', { placeholder: 'title' });
  const errada = ['if (energia <= 25)', '{', '    Console.WriteLine("Barra: PERIGO (vermelha)");', '}', 'else if (energia <= 0)', '{', '    Console.WriteLine("FIM DE JOGO");', '}'];
  const certa = ['if (energia <= 0)', '{', '    Console.WriteLine("FIM DE JOGO");', '}', 'else if (energia <= 25)', '{', '    Console.WriteLine("Barra: PERIGO (vermelha)");', '}'];
  [[errada, 'Ordem errada', C.accent4, 'FaTimes', 'Barra: PERIGO (vermelha)'], [certa, 'Ordem certa', C.accent3, 'FaCheck', 'FIM DE JOGO']].forEach((c, i) => {
    const x = 0.6 + i * 6.15;
    circuloIcone(s, c[3], x, 1.42, 0.5, c[2]);
    txt(s, c[1], { x: x + 0.65, y: 1.42, w: 4, h: 0.5, fontSize: 18, bold: true, color: c[2], valign: 'middle' });
    codigo(s, c[0], x, 2.05, 5.95, 2.4, 12);
    consoleTela(s, ['Energia do personagem (0 a 100): 0', c[4]], x, 4.6, 5.95, 0.9, 13);
  });
  cartao(s, 0.6, 5.75, 12.1, 1.0, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaSortAmountDown', 0.85, 5.87, 0.75, C.accent2);
  txt(s, [{ text: 'Regra prática: ', options: { bold: true, color: C.text2 } }, { text: 'pergunte primeiro a situação mais restrita (a mais grave).' }], { x: 1.85, y: 5.75, w: 10.6, h: 1.0, fontSize: 19, valign: 'middle' });
  s.addNotes('E2, 5 min. As duas telas são saídas reais com energia 0 (22/12/2026). Na ordem errada, o FIM DE JOGO nunca aparece: todo valor ≤ 0 também é ≤ 25, e a primeira pergunta pega o valor (testado também com -5). Peça um exemplo: no jogo das estrelas (AT03), qual pergunta vem primeiro, 300 ou 900 pontos? Não corrija agora.');

  aberturaAtividade('else if', { n: 1, titulo: 'Jogo: qual caminho?', formato: 'Equipes de 4 · 1, 2 ou 3 dedos · 15 min',
    ensinado: ['Seguir uma decisão encadeada', 'Achar o caminho nos valores-limite', 'Perceber a ordem trocada'],
    ferramenta: ['Os dedos: 1, 2 ou 3', 'Os slides das rodadas', 'O placar no quadro'], icone: 'FaHandPointUp',
    esperado: ['Pelo menos 8 das 10 rodadas certas', 'Dizer, em ordem, as perguntas que o programa fez'],
    conduzir: '20 segundos por rodada; ao sinal, todas as equipes levantam os dedos juntas; uma equipe diz as perguntas feitas.',
    notas: 'AT01, 15 min (gameficação com objetivo definido pela capacidade LOG-CB08, MSEP p. 123). O placar é só do jogo: não vira nota nem menção. Respostas: nas anotações de cada rodada (slides 14 a 23) e no Gabarito, seção 1. Anote as rodadas com mais erros (Critérios, seção 3).' });

  s = novo('ATIVIDADE', 'else if');
  s.addText('Regras do jogo: qual caminho?', { placeholder: 'title' });
  passos(s, ['Equipes de 4.', 'O slide mostra o programa, com os caminhos 1, 2 e 3, e o valor digitado.', '20 segundos para conversar. Ao sinal, todas as equipes levantam 1, 2 ou 3 dedos.',
    'Cada acerto vale 1 ponto. Uma equipe diz as perguntas que o programa fez, em ordem.', 'Pergunta bônus: a equipe escreve e explica. Vale 2 pontos.'], 0.6, 1.5, 7.4, 0.88, 1.03, 16);
  cartao(s, 8.4, 1.5, 4.3, 5.0);
  txt(s, 'Os programas (caderno, AT01)', { x: 8.65, y: 1.65, w: 3.9, h: 0.5, fontSize: 17, bold: true, color: C.text2 });
  [['A', 'Rodadas 1 a 4', 'o resultado da partida', 'FaFutbol', C.accent1], ['B', 'Rodadas 5 a 8', 'a bateria do controle', 'FaBatteryFull', C.accent1], ['C', 'Rodadas 9 e 10', 'a bateria, com as perguntas trocadas (e o bônus)', 'FaRandom', C.accent2]].forEach((p, i) => {
    const y = 2.35 + i * 1.35;
    circuloIcone(s, p[3], 8.65, y + 0.05, 0.7, p[4]);
    txt(s, `Programa ${p[0]} · ${p[1]}`, { x: 9.5, y, w: 3.05, h: 0.5, fontSize: 15, bold: true, color: p[4] });
    txt(s, p[2], { x: 9.5, y: y + 0.48, w: 3.05, h: 0.7, fontSize: 15 });
  });
  s.addNotes('AT01, 2 min com o slide anterior. Combine o sinal: "3, 2, 1, já!". Nas rodadas 9 e 10 (ordem trocada), não explique antes: deixe a turma errar e discuta depois. Empate no fim: pergunta de desempate do Gabarito, seção 1.');

  const R = (n, letra, valores, resp, perguntas, saida) => rodada(n, letra, valores,
    `Rodada ${n}. RESPOSTA: caminho ${resp}. Perguntas feitas: ${perguntas} Saída real: "${saida}" (Gabarito, seção 1).`);
  R(1, 'A', ['golsTime = 3', 'golsAdversario = 1'], 1, '3 > 1? Sim. Para aí.', 'VITÓRIA: +3 pontos');
  R(2, 'A', ['golsTime = 1', 'golsAdversario = 1'], 2, '1 > 1? Não. 1 == 1? Sim.', 'EMPATE: +1 ponto');
  R(3, 'A', ['golsTime = 0', 'golsAdversario = 4'], 3, '0 > 4? Não. 0 == 4? Não. Vai para o else.', 'DERROTA: 0 pontos');
  R(4, 'A', ['golsTime = 0', 'golsAdversario = 0'], 2, '0 > 0? Não. 0 == 0? Sim. O 0 x 0 também é empate.', 'EMPATE: +1 ponto');
  R(5, 'B', ['bateria = 50'], 3, '50 ≤ 5? Não. 50 ≤ 20? Não. Vai para o else.', '3 - Bateria OK');
  R(6, 'B', ['bateria = 20'], 2, '20 ≤ 5? Não. 20 ≤ 20? Sim: "menor ou igual".', '2 - Bateria fraca');
  R(7, 'B', ['bateria = 5'], 1, '5 ≤ 5? Sim. Para aí: a segunda pergunta não é feita.', '1 - Desligando...');
  R(8, 'B', ['bateria = 6'], 2, '6 ≤ 5? Não. 6 ≤ 20? Sim.', '2 - Bateria fraca');
  R(9, 'C', ['bateria = 3'], 1, '3 ≤ 20? Sim. Para aí. A "bateria fraca" aparece no lugar do "desligando". As equipes tendem a responder 2: discuta depois de marcar o placar.', '1 - Bateria fraca');
  R(10, 'C', ['bateria = 5'], 1, '5 ≤ 20? Sim. Para aí.', '1 - Bateria fraca');

  s = novo('ATIVIDADE', 'else if');
  s.addText('Pergunta bônus (2 pontos)', { placeholder: 'title' });
  circuloIcone(s, 'FaRandom', 0.6, 1.5, 0.6, C.accent2);
  txt(s, 'Programa C: a bateria, com as perguntas trocadas', { x: 1.35, y: 1.5, w: 6.6, h: 0.6, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, PROG_C, 0.6, 2.3, 7.6, 4.5, 14);
  cartao(s, 8.55, 1.5, 4.15, 5.3);
  circuloIcone(s, 'FaQuestionCircle', 8.85, 1.8, 0.8, C.accent2);
  txt(s, [{ text: 'Existe algum valor da bateria que mostre esta mensagem?', options: { breakLine: true } }, { text: '2\u00a0-\u00a0Desligando...', options: { bold: true, fontFace: 'Courier New' } }], { x: 8.85, y: 2.85, w: 3.6, h: 1.9, fontSize: 19 });
  txt(s, 'Sim ou Não? Por quê?', { x: 8.85, y: 4.85, w: 3.6, h: 0.7, fontSize: 22, bold: true, color: C.accent2 });
  txt(s, 'A equipe escreve na tabela do caderno.', { x: 8.85, y: 5.65, w: 3.6, h: 0.8, fontSize: 15, italic: true, color: C.accent5 });
  s.addNotes('AT01, pergunta bônus, 2 min. RESPOSTA: Não. Todo valor que é ≤ 5 também é ≤ 20, e a primeira pergunta já pega esse valor; a pergunta bateria <= 5 só seria feita com a bateria maior que 20, e aí ela dá Não. Teste real: com 0 e com -1, o programa C mostrou "1 - Bateria fraca"; com 21, "3 - Bateria OK". Desempate: no programa B, qual é o maior valor que mostra "1 - Desligando..."? Resposta: 5. Fechamento (1 min): anuncie a equipe vencedora.');

  // ===== E3 — Prática guiada (slides 25 a 28)
  pres.addSection({ title: 'Prática guiada' });
  aberturaAtividade('Prática guiada', { n: 2, titulo: 'Prática guiada: o nível do jogador', formato: 'Individual · no Visual Studio, junto com o docente · 30 min',
    ensinado: ['Escrever if, else if e else', 'Acrescentar um else if por vez', 'Testar os valores-limite'],
    ferramenta: ['Visual Studio', 'Projeto AT02_NivelDoJogador', 'Guia do Visual Studio, seção 10'], icone: 'FaLaptopCode',
    esperado: ['O programa compila', 'O nível certo nos 8 casos da tabela'],
    conduzir: 'Um passo de cada vez, no projetor; execute depois de cada passo; no passo 3, o aluno escreve sozinho.',
    notas: 'AT02, abertura: 5 min. Todos abrem LOG\\Aula07\\AT02_NivelDoJogador e executam com qualquer XP: o programa só lê e termina. Respostas no Gabarito, seção 2. Erros que vão aparecer (testes reais): o else if escrito depois do else não compila (CS8641 "\'else\' não pode iniciar uma instrução"); o BRONZE antes da PRATA faz 999 e 500 darem BRONZE; chave faltando.' });

  s = novo('ATIVIDADE', 'Prática guiada');
  s.addText('AT02 · Passo 1: dois caminhos', { placeholder: 'title' });
  txt(s, 'Regra do jogo (fictícia): 1000 XP ou mais = OURO; 500 ou mais = PRATA; 100 ou mais = BRONZE; menos de 100 = INICIANTE.', { x: 0.6, y: 1.45, w: 12.1, h: 0.8, fontSize: 17, color: C.accent5 });
  txt(s, 'No lugar do comentário "// Escreva a decisão aqui", escreva:', { x: 0.6, y: 2.35, w: 12.1, h: 0.45, fontSize: 16, bold: true, color: C.text2 });
  codigo(s, ['if (xp >= 1000)', '{', '    Console.WriteLine("Nível: OURO");', '}', 'else', '{', '    Console.WriteLine("Nível: INICIANTE");', '}'], 0.6, 2.95, 6.6, 3.0, 16, 'middle');
  cartao(s, 7.55, 2.95, 5.15, 3.0);
  circuloIcone(s, 'FaPlay', 7.8, 3.2, 0.75, C.accent3);
  txt(s, 'Execute e anote', { x: 8.75, y: 3.2, w: 3.8, h: 0.75, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['1000 XP: apareceu OURO?', '999 XP: o que apareceu? Pela regra, deveria ser?']), { x: 7.8, y: 4.15, w: 4.7, h: 1.6, fontSize: 17, paraSpaceAfter: 8 });
  s.addNotes('AT02, passo 1, 6 min. Saídas reais: 1000 → "Nível: OURO"; 999 → "Nível: INICIANTE". Pergunte: pela regra, 999 é INICIANTE? Não, é PRATA: falta uma pergunta. É o gancho para o passo 2.');

  s = novo('ATIVIDADE', 'Prática guiada');
  s.addText('AT02 · Passos 2 e 3: um else if por vez', { placeholder: 'title' });
  selo(s, 2, 0.6, 1.55, 0.6, C.accent1);
  txt(s, 'Entre a chave } do if e o else, escreva:', { x: 1.35, y: 1.55, w: 5.5, h: 0.6, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['else if (xp >= 500)', '{', '    Console.WriteLine("Nível: PRATA");', '}'], 0.6, 2.3, 6.3, 1.85, 16, 'middle');
  txt(s, 'Execute com 999, com 500 e com 499. O 499 deu o nível certo?', { x: 0.6, y: 4.3, w: 6.3, h: 0.75, fontSize: 16 });
  selo(s, 3, 7.3, 1.55, 0.6, C.accent2);
  txt(s, 'Agora sozinho:', { x: 8.05, y: 1.55, w: 4.6, h: 0.6, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  cartao(s, 7.3, 2.3, 5.4, 2.75);
  txt(s, lista(['pelo mesmo modelo, escreva o else if do BRONZE (100 XP ou mais), no lugar certo', 'execute os 8 casos e preencha a tabela']), { x: 7.55, y: 2.45, w: 4.95, h: 2.45, fontSize: 17, paraSpaceAfter: 10 });
  cartao(s, 0.6, 5.35, 12.1, 1.35, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaExclamationTriangle', 0.9, 5.62, 0.8, C.accent2);
  txt(s, 'A ordem é sempre if, else if, else. Um else if escrito depois do else não compila.', { x: 2.0, y: 5.35, w: 10.5, h: 1.35, fontSize: 18, valign: 'middle' });
  s.addNotes('AT02, passo 2 (6 min) e passo 3 (8 min). Saídas reais do passo 2: 999 e 500 → "Nível: PRATA"; 499 → "Nível: INICIANTE" (deveria ser BRONZE). No passo 3, circule. Teste real do aviso: o else if depois do else dá o erro CS8641 "\'else\' não pode iniciar uma instrução". Se 999 e 500 derem BRONZE, o aluno pôs o BRONZE antes da PRATA (teste real): peça o caso 3 e pergunte qual pergunta deu Sim primeiro.');

  s = novo('ATIVIDADE', 'Prática guiada');
  s.addText('AT02 · A tabela de testes', { placeholder: 'title' });
  tabela(s, tabelaVazia(['Caso', 'XP', 'Quantas perguntas o programa fez?', 'Nível que apareceu'],
    [['1', '1200'], ['2', '1000'], ['3', '999'], ['4', '500'], ['5', '499'], ['6', '100'], ['7', '99'], ['8', '0']]), 0.6, 1.5, 12.1, [1.1, 1.6, 4.9, 4.5], { tam: 17, rowH: 0.48 });
  txt(s, 'Pergunta: por que a pergunta xp >= 1000 precisa vir antes da xp >= 500?', { x: 0.6, y: 6.05, w: 12.1, h: 0.7, fontSize: 17, italic: true, color: C.accent5, valign: 'middle' });
  s.addNotes('AT02, 5 min de fechamento. Respostas (saídas reais, Gabarito, seção 2): 1200 e 1000 → 1 pergunta, OURO; 999 e 500 → 2, PRATA; 499 e 100 → 3, BRONZE; 99 e 0 → 3, INICIANTE (o else não tem pergunta: é a resposta que mais confunde). Pergunta: todo XP ≥ 1000 também é ≥ 500; se o 500 viesse primeiro, quem tem 1200 ficaria PRATA.');

  // ===== E4 — O teste de mesa (slides 29 a 31)
  pres.addSection({ title: 'Teste de mesa' });
  s = novo('CONTEUDO', 'Teste de mesa');
  s.addText('Teste de mesa: o programa no papel', { placeholder: 'title' });
  codigoNumerado(s, CF('Exemplo_BarraCompleta', 4, 18), 4, 0.6, 1.5, 6.15, 4.3, 12);
  tabela(s, [['Passo', 'Linha', 'energia', 'O que acontece'],
    ['1', '4', '—', 'mostra o pedido'], ['2', '5', '25', 'lê o valor digitado'], ['3', '7', '25', '25 ≤ 0? Não'],
    ['4', '11', '25', '25 ≤ 25? Sim'], ['5', '13', '25', 'mostra PERIGO'], ['6', '15 a 18', '', 'else: pulado']], 7.0, 1.5, 5.7, [0.8, 1.05, 1.05, 2.8], { tam: 14, rowH: 0.44, destaque: [4] });
  consoleTela(s, ['Energia do personagem (0 a 100): 25', 'Barra: PERIGO (vermelha)'], 7.0, 4.85, 5.7, 0.95, 13);
  [['FaArrowDown', 'Siga de cima para baixo'], ['FaQuestion', 'Numa pergunta, anote Sim ou Não'], ['FaRoute', 'Siga só o caminho da resposta']].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 6.0, 3.85, 0.8, { fill: C.background2, sombra: false });
    circuloIcone(s, c[0], x + 0.15, 6.08, 0.64, C.accent1);
    txt(s, c[1], { x: x + 0.95, y: 6.0, w: 2.8, h: 0.8, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  });
  s.addNotes('E4, 5 min. Exemplo resolvido do Material Teórico, seção 8 (os números são as linhas do Program.cs do Exemplo_BarraCompleta). Faça no quadro, uma linha por passo, antes de mostrar a tabela. A execução real com 25 mostrou "Barra: PERIGO (vermelha)": confere com o teste de mesa. O teste de mesa não precisa de computador: é usado em provas, entrevistas e revisão de código.');

  aberturaAtividade('Teste de mesa', { n: 3, titulo: 'Teste de mesa: as estrelas da fase', formato: 'Individual · no caderno, sem computador · 15 min',
    ensinado: ['Executar um programa à mão, linha por linha', 'Anotar as variáveis e as respostas', 'Achar por que o resultado sai errado'],
    ferramenta: ['O caderno: o programa e a tabela', 'Lápis', 'O computador desligado'], icone: 'FaPencilAlt',
    esperado: ['A tabela com o caminho do programa com 950 pontos', 'A ordem que corrige o programa (pergunta 4)'],
    conduzir: 'Circule perguntando "a linha 9 deu Sim ou Não?"; não corrija a pergunta 4: o depurador da AT04 vai mostrar o mesmo caminho.',
    notas: 'AT03, 15 min. Respostas no Gabarito, seção 3. Nos últimos 3 min, peça a resposta da pergunta 1 a duas ou três duplas. Se menos da metade da turma fizer o caminho certo, faça o teste de mesa no quadro no início da E5 (Critérios, seção 7).' });

  s = novo('ATIVIDADE', 'Teste de mesa');
  s.addText('AT03 · O teste de mesa com 950 pontos', { placeholder: 'title' });
  codigoNumerado(s, CF('Treino_EstrelasDaFase', 5, 22), 5, 0.6, 1.45, 6.45, 4.85, 12);
  cartao(s, 7.35, 1.45, 5.35, 1.55, { fill: C.background1 });
  circuloIcone(s, 'FaStar', 7.55, 1.62, 0.65, C.accent6);
  txt(s, 'Regra do jogo (fictícia)', { x: 8.35, y: 1.62, w: 4.2, h: 0.65, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  txt(s, '900 ou mais = 3 estrelas · 600 ou mais = 2 · 300 ou mais = 1 · menos de 300 = nenhuma', { x: 7.55, y: 2.32, w: 5.0, h: 0.62, fontSize: 14 });
  cartao(s, 7.35, 3.15, 5.35, 3.15);
  txt(s, [{ text: '1. ', options: { bold: true } }, { text: 'Com 950 pontos, quantas estrelas aparecem? Quantas deveriam?', options: { breakLine: true } },
    { text: '2. ', options: { bold: true } }, { text: 'As perguntas das linhas 13 e 17 foram feitas? Por quê?', options: { breakLine: true } },
    { text: '3. ', options: { bold: true } }, { text: 'Sem executar: e com 600? E com 300?', options: { breakLine: true } },
    { text: '4. ', options: { bold: true } }, { text: 'Qual é o defeito? Escreva a ordem certa das três perguntas.' }],
  { x: 7.6, y: 3.3, w: 4.9, h: 2.9, fontSize: 15, paraSpaceAfter: 8 });
  chip(s, 'Intervalo: 15 min · na volta, o depurador confere a sua tabela', 0.6, 6.42, 12.1, C.accent5);
  s.addNotes('AT03. RESPOSTAS (Gabarito, seção 3): o caminho é 5, 6, 7, 9, 11, 22. Passos: linha 5 mostra o pedido; linha 6, pontos = 950; linha 7, estrelas = 0; linha 9, 950 ≥ 300? Sim; linha 11, estrelas = 1; linha 22 mostra "Estrelas: 1". 1) Aparece 1; deveriam ser 3. 2) Não: a linha 9 deu Sim, e um else if só é perguntado quando a pergunta de cima dá Não. 3) Com 600, 1; com 300, 1 (testes reais: 950, 600 e 300 deram 1 estrela). 4) A pergunta do 300 pega todo valor maior; a ordem certa é 900, 600, 300. Deixe este slide na tela durante o intervalo.');

  // ===== E5 — O depurador (slides 32 a 37)
  pres.addSection({ title: 'O depurador' });
  s = novo('CONTEUDO', 'O depurador');
  s.addText('O depurador: as palavras da tela', { placeholder: 'title' });
  tabela(s, [['Na tela', 'O que é'],
    ['Ponto de interrupção (bolinha vermelha)', 'A linha onde o programa vai parar'],
    ['Iniciar Depuração (F5)', 'Executa com o depurador ligado: o botão verde'],
    ['Seta amarela', 'A próxima linha: ela ainda não foi executada'],
    ['Locais', 'A janela com as variáveis e os valores de agora'],
    ['Pular método (F10)', 'Executa a linha da seta e para na próxima'],
    ['Continuar (F5)', 'Segue até o próximo ponto ou até o fim'],
    ['Parar Depuração (Shift+F5)', 'Encerra o programa']], 0.6, 1.5, 7.7, [3.2, 4.5], { tam: 14, rowH: 0.6, negritoCol0: true });
  cartao(s, 8.6, 1.5, 4.1, 2.45);
  txt(s, 'Com o programa parado, a barra mostra:', { x: 8.85, y: 1.62, w: 3.6, h: 0.7, fontSize: 15, bold: true, color: C.text2 });
  await imagem(s, T('vs_14_barra_de_depuracao.png'), 8.85, 2.4, 3.6, 0.55, 'Tela real: os botões Continuar, Parar Depuração e Pular método');
  txt(s, 'Continuar · Parar Depuração · Pular método', { x: 8.85, y: 3.1, w: 3.6, h: 0.7, fontSize: 14, color: C.accent5 });
  cartao(s, 8.6, 4.15, 4.1, 2.15, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaBug', 8.85, 4.35, 0.75, C.accent3);
  txt(s, 'O depurador faz no computador o que o teste de mesa faz no papel.', { x: 8.85, y: 5.15, w: 3.6, h: 1.05, fontSize: 16, bold: true, color: C.text2 });
  s.addNotes('E5, 3 min. Nomes da interface do Visual Studio em português, conferidos nas telas reais (Guia do Visual Studio, seção 14; Material Teórico, seção 9). Conhecimento 4.3 Recursos e interfaces (PC p. 30). Se menos da metade da turma fez o caminho certo na AT03, faça antes o teste de mesa no quadro.');

  s = novo('CONTEUDO', 'O depurador');
  s.addText('O ponto de interrupção', { placeholder: 'title' });
  await imagem(s, T('vs_13_ponto_de_interrupcao.png'), 0.6, 1.5, 7.4, 4.6, 'Tela real: o ponto de interrupção na linha 9 das estrelas da fase', { esquerda: true, topo: true });
  passos(s, ['Clique na margem cinza, à esquerda do número da linha.', 'Ou: cursor na linha e F9 (Alternar Ponto de Interrupção).', 'Aparece a bolinha vermelha: o programa vai parar ali.'], 8.3, 1.5, 4.4, 1.2, 1.4, 15);
  txt(s, 'Na linha 9 das estrelas da fase, o programa para antes de fazer a primeira pergunta.', { x: 0.6, y: 6.2, w: 12.1, h: 0.6, fontSize: 16, italic: true, color: C.accent5, valign: 'middle' });
  s.addNotes('E5, 2 min. No projetor, com Treino_EstrelasDaFase aberto, marque o ponto na linha 9. Tela real (telas_a007.py). O F9 é o "Alternar Ponto de Interrupção" do menu Depurar: liga e desliga o ponto na linha do cursor.');

  aberturaAtividade('O depurador', { n: 4, titulo: 'O depurador nas estrelas da fase', formato: 'Em dupla · no Visual Studio, junto com o docente · 20 min',
    ensinado: ['Parar o programa no ponto de interrupção', 'Ler as variáveis na janela Locais', 'Avançar com Pular método (F10)'],
    ferramenta: ['Visual Studio, com o depurador', 'Projeto Treino_EstrelasDaFase', 'Guia do Visual Studio, seção 14'], icone: 'FaBug',
    esperado: ['A tabela da seta amarela preenchida', 'O programa corrigido, com os 8 casos certos'],
    conduzir: 'Faça junto, no projetor; um aluno da dupla no mouse e o outro anotando; na correção, eles trocam.',
    notas: 'AT04, 20 min. Respostas no Gabarito, seção 4. Todos copiam Treino_EstrelasDaFase para LOG\\Aula07 e abrem o projeto (Guia do Visual Studio, seção 10).' });

  s = novo('ATIVIDADE', 'O depurador');
  s.addText('AT04 · Parar: F5 e 950 no console', { placeholder: 'title' });
  await imagem(s, T('vs_15_parado_no_ponto.png'), 0.6, 1.45, 7.4, 5.35, 'Tela real: o programa parado na linha 9, com a seta amarela e a janela Locais', { esquerda: true, topo: true });
  passos(s, ['Ponto de interrupção na linha 9', 'F5 ou o botão verde', 'No console: 950 e Enter', 'Aba Locais, embaixo: pontos e estrelas'], 8.3, 1.45, 4.4, 0.95, 1.12, 15);
  cartao(s, 8.3, 6.0, 4.4, 0.8, { fill: C.background2, sombra: false });
  txt(s, 'O → true ao lado do if é a resposta da pergunta.', { x: 8.5, y: 6.0, w: 4.1, h: 0.8, fontSize: 14, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('AT04, parar, 5 min. Tela real: o Visual Studio volta para a frente, com a seta amarela na linha 9 e o título "(Depurando)". Na janela Locais: pontos = 950, estrelas = 0. A variável args aparece sempre: ignore. Se o programa não parar: foi iniciado com Ctrl+F5 (Iniciar Sem Depurar) ou ainda espera a digitação no console (procure a janela na barra de tarefas).');

  s = novo('ATIVIDADE', 'O depurador');
  s.addText('AT04 · Avançar: Pular método (F10)', { placeholder: 'title' });
  tabela(s, tabelaVazia(['Vez', 'Linha da seta amarela', 'pontos', 'estrelas'], [['Parou no ponto', '9'], ['1ª'], ['2ª'], ['3ª'], ['4ª']]), 0.6, 1.5, 6.0, [1.9, 1.9, 1.1, 1.1], { tam: 16, rowH: 0.6 });
  cartao(s, 0.6, 5.35, 6.0, 1.4, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaQuestionCircle', 0.85, 5.6, 0.85, C.accent2);
  txt(s, 'A seta está na linha 11. estrelas já vale 1?', { x: 1.95, y: 5.35, w: 4.5, h: 1.4, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  await imagem(s, T('vs_16_pular_metodo.png'), 6.95, 1.5, 5.75, 4.6, 'Tela real: Pular método, com a seta amarela na linha 11');
  txt(s, 'Aperte uma vez e espere a turma. Anote a linha e os valores.', { x: 6.95, y: 6.2, w: 5.75, h: 0.55, fontSize: 15, italic: true, color: C.accent5, valign: 'middle' });
  s.addNotes('AT04, avançar, 7 min. Sequência real com 950 (Gabarito, seção 4): parou na 9 (pontos 950, estrelas 0); 1ª vez → linha 10 (a chave), 950, 0; 2ª → linha 11, 950, 0; 3ª → linha 12, 950, 1; 4ª → linha 22, 950, 1. A seta pulou os dois else if. Resposta da pergunta: não; a seta mostra a linha que VAI ser executada. Pergunte no fim: é o mesmo caminho da AT03? Sim.');

  s = novo('ATIVIDADE', 'O depurador');
  s.addText('AT04 · Parar e corrigir', { placeholder: 'title' });
  passos(s, ['Parar Depuração (Shift+F5)', 'Troque a ordem das perguntas: a sua resposta 4 da AT03', 'Salve: Ctrl + S', 'Execute os 8 casos e preencha a tabela'], 0.6, 1.5, 5.7, 0.85, 1.0, 16);
  cartao(s, 0.6, 5.65, 5.7, 1.15, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaExclamationTriangle', 0.8, 5.85, 0.75, C.accent2);
  txt(s, 'Não feche o console com o programa parado: isso encerra o programa.', { x: 1.75, y: 5.65, w: 4.45, h: 1.15, fontSize: 15, valign: 'middle' });
  tabela(s, tabelaVazia(['Pontos', 'Estrelas que deveriam aparecer', 'Estrelas que apareceram'], [['950'], ['900'], ['899'], ['600'], ['599'], ['300'], ['299'], ['0']]), 6.6, 1.5, 6.1, [1.5, 2.3, 2.3], { tam: 16, rowH: 0.58 });
  s.addNotes('AT04, parar e corrigir, 8 min. Agora sim, corrija a pergunta 4 da AT03 com a turma: a ordem certa é 900, 600, 300. Saídas reais depois da correção (Gabarito, seção 4): 950 e 900 → 3; 899 e 600 → 2; 599 e 300 → 1; 299 e 0 → 0. Fechar o console com o programa parado: o programa termina, e a janela Saída mostra o código 3221225786 (0xc000013a) (teste real). Se o aluno começar a editar o código com o programa parado: peça que pare, salve e inicie de novo, para testar desde o começo.');

  // ===== E6 — A SA2 hoje (slides 38 a 45)
  pres.addSection({ title: 'A SA2' });
  s = novo('CONTEUDO', 'A SA2');
  s.addText('A SA2 hoje: as três faixas e a ficha do sensor', { placeholder: 'title' });
  faixa(s, 0.6, 1.5, 7.1, 1.0, 'CRÍTICO', 'temperatura ≥ 85 °C\nou vibração ≥ 11 mm/s', C.accent4, 'FBEAEA');
  faixa(s, 0.6, 2.65, 7.1, 1.0, 'ATENÇÃO', 'temperatura ≥ 70 °C\nou vibração ≥ 7 mm/s', 'B9770E', 'FEF5E0');
  faixa(s, 0.6, 3.8, 7.1, 1.0, 'NORMAL', 'nos demais casos', C.accent3, 'E8F4EC');
  txt(s, 'Limites didáticos da SA2 (LOG-SA2, seção 9): não são norma técnica.', { x: 0.6, y: 4.95, w: 7.1, h: 0.4, fontSize: 14, italic: true, color: C.accent5 });
  cartao(s, 8.0, 1.5, 4.7, 3.85);
  circuloIcone(s, 'FaThermometerHalf', 8.25, 1.7, 0.75, C.accent1);
  txt(s, 'Ficha didática do sensor (fictícia)', { x: 9.15, y: 1.65, w: 3.4, h: 0.85, fontSize: 16, bold: true, color: C.text2, valign: 'middle' });
  tabela(s, [['Sensor', 'Faixa de medição'], ['Temperatura do óleo', '0 a 150 °C'], ['Vibração', '0 a 50 mm/s']], 8.25, 2.7, 4.2, [2.2, 2.0], { tam: 14, rowH: 0.45 });
  txt(s, [{ text: 'Fora da faixa: ' , options: { bold: true } }, { text: 'Leitura inválida: confira o sensor.', options: { fontFace: 'Courier New' } }], { x: 8.25, y: 4.2, w: 4.2, h: 1.0, fontSize: 14 });
  [['4', 'Implementar as três faixas e a recusa'], ['5', 'Teste de mesa nos limites'], ['6', 'Depurar a versão antiga']].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.65, 3.85, 1.1, { fill: C.background2, sombra: false });
    selo(s, c[0], x + 0.2, 5.87, 0.66, C.accent2);
    txt(s, [{ text: 'Etapa ' + c[0] + ': ', options: { bold: true, color: C.text2 } }, { text: c[1] }], { x: x + 1.05, y: 5.65, w: 2.7, h: 1.1, fontSize: 15, valign: 'middle' });
  });
  s.addNotes('E6, 3 min. Regra completa da LOG-SA2, seção 9; etapas 4, 5 e 6 da LOG-SA2, seção 13. A ficha do sensor é didática, com valores fictícios definidos no recorte da aula (22/12/2026): não é norma técnica nem dado de fabricante (Material Teórico, seção 6). Os limites são didáticos (LOG-SA2, seção 17).');

  s = novo('CONTEUDO', 'A SA2');
  s.addText('Recusar primeiro', { placeholder: 'title' });
  chip(s, 'Teste real: a recusa colocada no fim', 0.6, 1.45, 5.6, C.accent4);
  consoleTela(s, ['Temperatura do óleo (°C): 500', 'Vibração (mm/s): 4,0', 'Faixa: CRÍTICO'], 0.6, 2.05, 5.6, 1.45, 15);
  txt(s, '500 °C é ≥ 85: o programa deu CRÍTICO antes de chegar à recusa.', { x: 0.6, y: 3.65, w: 5.6, h: 0.9, fontSize: 17, bold: true, color: C.accent4 });
  cartao(s, 0.6, 4.75, 5.6, 1.95, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaCheck', 0.85, 4.98, 0.7, C.accent3);
  txt(s, 'Os limites do sensor são leituras possíveis: 0 e 150 °C, 0 e 50 mm/s são válidos.', { x: 1.75, y: 4.75, w: 4.3, h: 1.95, fontSize: 16, valign: 'middle' });
  cartao(s, 6.6, 1.45, 6.1, 5.25);
  txt(s, 'A ordem das perguntas do programa', { x: 6.85, y: 1.6, w: 5.6, h: 0.5, fontSize: 17, bold: true, color: C.text2 });
  [['1', 'A leitura está fora da faixa do sensor?', 'Leitura inválida', C.accent5], ['2', 'CRÍTICO?', 'Faixa: CRÍTICO', C.accent4], ['3', 'ATENÇÃO?', 'Faixa: ATENÇÃO', 'B9770E'], ['', 'Senão', 'Faixa: NORMAL', C.accent3]].forEach((c, i) => {
    const y = 2.3 + i * 0.95;
    if (c[0]) selo(s, c[0], 6.85, y + 0.08, 0.6, c[3]);
    else circuloIcone(s, 'FaLevelDownAlt', 6.85, y + 0.08, 0.6, c[3]);
    txt(s, c[1], { x: 7.65, y, w: 2.9, h: 0.76, fontSize: 15, bold: true, valign: 'middle' });
    txt(s, c[2], { x: 10.55, y, w: 2.0, h: 0.76, fontSize: 14, color: c[3], valign: 'middle' });
  });
  txt(s, 'Por que a recusa vem antes de tudo?', { x: 6.85, y: 6.1, w: 5.6, h: 0.5, fontSize: 17, bold: true, color: C.accent2 });
  s.addNotes('E6, 2 min. Saída real da versão com a recusa como último else if (Gabarito, seção 7): 500 e 4,0 → "Faixa: CRÍTICO". Com a recusa como primeira pergunta, a mesma leitura dá "Leitura inválida: confira o sensor.". Resposta: se a recusa vier depois, o número impossível cai numa faixa antes de ser recusado. Os limites do sensor são válidos: por isso a recusa usa < e >, e não <= e >= (teste real com <= e >=: 0 e 0 e 150,0 e 50,0 deram inválida). Letras no lugar do número ainda param o programa (FormatException): fica para outra aula.');

  aberturaAtividade('A SA2', { n: 5, titulo: 'Desafio da SA2: três faixas, recusa e o defeito', formato: 'Individual · 70 min + 8 min de correção',
    ensinado: ['As três faixas com else if', 'A recusa como primeira pergunta', 'O teste de mesa nos limites', 'O defeito com o depurador'],
    ferramenta: ['Visual Studio e Terminal', 'draw.io', 'O caderno: Partes B e D'], icone: 'FaTools',
    esperado: ['C1 a C7: programa, tabela, fluxograma e relato', '8 commits e working tree clean'],
    conduzir: 'Individual; o tempo de cada parte no quadro (A até 25 min, B até 40, C até 55, D até 70); quem travar recebe a AT07.',
    notas: 'AT05, 70 min (LOG-SA2, etapas 4, 5 e 6). Confira C1 a C7 quando o aluno chamar (cerca de 2 min; Critérios, seção 2). Formativa: o resultado da SA2 é registrado na Aula 8. Observe o pensamento analítico (LOG-CS02) sem atribuir nível: anote quem justifica a ordem dos testes (Critérios, seção 4). Respostas no Gabarito, seção 5.' });

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Parte A: o programa (25 min)', { placeholder: 'title' });
  [['1', 'As três faixas', ['Troque o else do NÃO CRÍTICO por um else if da ATENÇÃO', 'Um else com Faixa: NORMAL', 'Teste as leituras 1, 2, 6 e 7 (digite com vírgula)']],
    ['2', 'A recusa', ['Antes do CRÍTICO: a pergunta da leitura inválida (ficha do sensor)', 'A pergunta do CRÍTICO vira else if', 'Teste: -300 e 4,0 · 500 e 4,0 · 60,0 e -4 · 0 e 0']]].forEach((c, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 1.45, 5.95, 3.1);
    selo(s, c[0], x + 0.25, 1.62, 0.6, C.accent1);
    txt(s, 'Passo ' + c[0] + ': ' + c[1], { x: x + 1.0, y: 1.62, w: 4.8, h: 0.6, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, lista(c[2]), { x: x + 0.3, y: 2.4, w: 5.4, h: 2.05, fontSize: 15, paraSpaceAfter: 6 });
  });
  terminal(s, ['PS ...\\SA1_FechamentoTurno> git status', 'PS ...\\SA1_FechamentoTurno> git add .', 'PS ...\\SA1_FechamentoTurno> git commit -m "Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL"',
    'PS ...\\SA1_FechamentoTurno> git add .', 'PS ...\\SA1_FechamentoTurno> git commit -m "Recusa leituras fora da faixa do sensor"'], 0.6, 4.75, 12.1, 1.6, 13);
  txt(s, 'Um commit no fim de cada passo (Guia do Git, seção 18).', { x: 0.6, y: 6.42, w: 12.1, h: 0.38, fontSize: 14, italic: true, color: C.accent5 });
  s.addNotes('AT05, Parte A, até 25 min. Saídas reais (Gabarito, seção 5): passo 1 → leituras 1 NORMAL, 2 ATENÇÃO, 6 ATENÇÃO, 7 CRÍTICO; passo 2 → -300 e 4,0, 500 e 4,0 e 60,0 e -4 → "Leitura inválida: confira o sensor."; 0 e 0 → "Faixa: NORMAL". Na conferência, peça T7 (72,0 e 11,0) e T9 (150,0 e 50,0): as duas devem dar CRÍTICO. Se T9 der inválida, o aluno usou <= e >= na recusa (teste real; Critérios, casos de dúvida). O primeiro commit tem 8 linhas inseridas e 3 removidas no arquivo (roteiro real).');

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Parte B: o teste de mesa (15 min)', { placeholder: 'title' });
  tabela(s, tabelaVazia(['Linha', 'Temp. (°C)', 'Vibr. (mm/s)', '1. Inválida?', '2. CRÍTICO?', '3. ATENÇÃO?', 'Faixa à mão'],
    [['T1', '69,9', '6,9'], ['T2', '70,0', '3,0'], ['T3', '84,9', '6,5'], ['T4', '85,0', '2,0'], ['T5', '60,0', '7,0'], ['T6', '55,0', '10,9'], ['T7', '72,0', '11,0'], ['T8', '-300', '4,0'], ['T9', '150,0', '50,0'], ['T10', '80,0', '50,1']]),
  0.6, 1.45, 12.1, [1.0, 1.55, 1.65, 1.65, 1.65, 1.7, 2.9], { tam: 15, rowH: 0.4, negritoCol0: true });
  cartao(s, 0.6, 6.0, 12.1, 0.8, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaPen', 0.8, 6.07, 0.66, C.accent2);
  txt(s, 'Escreva a faixa à mão ANTES de executar. Depois do primeiro Sim, as perguntas seguintes não são feitas: escreva —.', { x: 1.65, y: 6.0, w: 10.9, h: 0.8, fontSize: 15, valign: 'middle' });
  s.addNotes('AT05, Parte B, até 40 min. No papel (caderno). Insista: a faixa à mão é escrita antes de executar; depois, o aluno executa e preenche "Faixa na execução" e "Confere?" no caderno. Quem já executou tudo antes faz T6 e T10 à mão na sua frente. Pergunte: "qual foi a primeira pergunta que deu Sim?". As respostas ficam para a correção da E7 (slide 46).');

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Parte C: o fluxograma (15 min)', { placeholder: 'title' });
  await imagem(s, await recorte(T('drawio_20_losangos_em_cascata.png'), 'drawio_20_recorte.png', 409, 314, 1007, 802, 1), 0.6, 1.45, 6.0, 4.6, 'Tela real do draw.io: losangos em cascata no exemplo da barra completa', { esquerda: true, topo: true });
  txt(s, 'Exemplo: a barra completa (Guia do draw.io, seção 13)', { x: 0.6, y: 6.1, w: 6.0, h: 0.5, fontSize: 14, italic: true, color: C.accent5 });
  cartao(s, 6.9, 1.45, 5.8, 3.55);
  txt(s, lista(['Abra SA2_Fluxograma_P07.drawio (o da Aula 6)', 'Depois da leitura: o losango da recusa', 'Na seta Não: o CRÍTICO; na Não dele, a ATENÇÃO', 'Na última seta Não: Faixa: NORMAL', 'Sim e Não em todas as setas; salve com o mesmo nome']),
    { x: 7.15, y: 1.6, w: 5.35, h: 3.3, fontSize: 15, paraSpaceAfter: 6 });
  cartao(s, 6.9, 5.2, 5.8, 1.6, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaGitAlt', 7.1, 5.4, 0.7, C.accent3);
  txt(s, [{ text: 'git add e git commit, com a mensagem:', options: { breakLine: true } }, { text: '"Fluxograma com as três faixas e a recusa"', options: { fontFace: 'Courier New', bold: true, fontSize: 12 } }],
    { x: 7.95, y: 5.2, w: 4.6, h: 1.6, fontSize: 14, valign: 'middle' });
  s.addNotes('AT05, Parte C, até 55 min. O exemplo da tela é a barra completa, não a P-07: a solução da P-07 está só no Gabarito, seção 5 (Parte C). No git status, o arquivo aparece como modified; no roteiro real, o commit mostrou "1 file changed". Depois do commit, o git log --oneline mostra 8 commits.');

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Parte D: o defeito da versão antiga (15 min)', { placeholder: 'title' });
  passos(s, ['Copie SA2_VersaoAntiga_P07 para LOG\\Aula07 (não para o repositório)', 'Execute T1 a T7 e compare com a Parte B', 'Na leitura que não confere: ponto na linha 15, F5 e os valores no console',
    'Na janela Locais, confira cada variável bool', 'Corrija só a linha do defeito e preencha o relato'], 0.6, 1.45, 6.55, 0.9, 1.04, 15);
  await imagem(s, AI('vs_p07_ponto_de_interrupcao.png'), 7.45, 1.45, 5.25, 2.65, 'Tela real: a versão antiga com o ponto de interrupção na linha 15');
  txt(s, 'O ponto de interrupção na linha 15 (tela real)', { x: 7.45, y: 4.15, w: 5.25, h: 0.45, fontSize: 14, italic: true, color: C.accent5 });
  cartao(s, 7.45, 4.75, 5.25, 1.9, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaClipboardList', 7.65, 4.95, 0.75, C.accent2);
  txt(s, 'O relato: a leitura, a variável, a linha, a causa e a correção. Depois, chame o docente.', { x: 8.55, y: 4.75, w: 4.0, h: 1.9, fontSize: 16, valign: 'middle' });
  s.addNotes('AT05, Parte D, até 70 min. Não aponte a linha. Perguntas que ajudam, nesta ordem: "qual leitura não confere?"; "na janela Locais, qual variável deveria ser true?"; "em que linha ela recebe o valor?". RESPOSTA (só o docente; Gabarito, seção 5): só T7 (72,0 e 11,0) não confere, saída real "Faixa: ATENÇÃO"; parado na linha 15, a janela Locais mostra vibracao = 11 e vibracaoCritica = false; o defeito é a linha 11, vibracao > 11, que deixa de fora o limite 11; a correção é vibracao >= 11; depois dela, T7 dá CRÍTICO (teste real). Para C6, o aluno mostra o programa parado no ponto, com a janela Locais.');

  s = novo('ATIVIDADE', 'A SA2');
  s.addText('AT05 · Como conferir: C1 a C7', { placeholder: 'title' });
  tabela(s, [['Item', 'Está pronto quando...'],
    ['C1', 'T1 a T7 saem certos, inclusive os limites 70 °C, 85 °C, 7 mm/s e 11 mm/s'],
    ['C2', 'A recusa é a primeira pergunta, e T8, T9 e T10 saem certos'],
    ['C3', 'As condições das faixas usam || e >='],
    ['C4', 'A tabela da Parte B está completa, com a faixa à mão escrita antes da execução'],
    ['C5', 'O fluxograma tem os 3 losangos na ordem do código, com Sim e Não, e está no repositório'],
    ['C6', 'O relato traz a leitura, a linha, a causa e a correção; o programa parado no ponto, com a janela Locais'],
    ['C7', 'O git log --oneline mostra 8 commits, e o git status, working tree clean']], 0.6, 1.5, 12.1, [1.2, 10.9], { tam: 16, rowH: 0.62, negritoCol0: true });
  s.addNotes('E6. Confira C1 a C7 quando o aluno chamar (cerca de 2 min por aluno; Critérios, seção 2, com os casos de dúvida). Formativa: nada é registrado como atende ou não atende na SA2 hoje. C1 a C5 preparam os critérios LOG-SA2-CR01 a CR03; C6, o CR04; C7, o CR05.');

  // ===== E7 — Fechamento (slides 46 a 50)
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Correção: o teste de mesa T1 a T10', { placeholder: 'title' });
  tabela(s, tabelaVazia(['Linha', 'Temp. (°C)', 'Vibr. (mm/s)', '1ª pergunta com Sim', 'Faixa'],
    [['T1', '69,9', '6,9'], ['T2', '70,0', '3,0'], ['T3', '84,9', '6,5'], ['T4', '85,0', '2,0'], ['T5', '60,0', '7,0'], ['T6', '55,0', '10,9'], ['T7', '72,0', '11,0'], ['T8', '-300', '4,0'], ['T9', '150,0', '50,0'], ['T10', '80,0', '50,1']]),
  0.6, 1.45, 8.6, [1.0, 1.55, 1.65, 2.4, 2.0], { tam: 15, rowH: 0.42, negritoCol0: true });
  cartao(s, 9.5, 1.45, 3.2, 4.62);
  circuloIcone(s, 'FaPen', 9.75, 1.65, 0.75, C.accent2);
  txt(s, 'Corrija com outra cor, sem apagar.', { x: 9.75, y: 2.55, w: 2.75, h: 1.0, fontSize: 17, bold: true, color: C.text2 });
  txt(s, 'Qual linha testa o limite do sensor? Ela é válida?', { x: 9.75, y: 3.7, w: 2.75, h: 1.4, fontSize: 16 });
  txt(s, 'Por que o CRÍTICO vem antes da ATENÇÃO?', { x: 0.6, y: 6.2, w: 12.1, h: 0.55, fontSize: 17, italic: true, color: C.accent5, valign: 'middle' });
  s.addNotes('E7, 8 min. Monte a tabela no quadro com a turma ditando. RESPOSTAS (saídas reais, Gabarito, seção 5): T1 nenhuma pergunta deu Sim → NORMAL; T2 a 3 (ATENÇÃO, 70,0 ≥ 70) → ATENÇÃO; T3 a 3 → ATENÇÃO; T4 a 2 (85,0 ≥ 85) → CRÍTICO; T5 a 3 (7,0 ≥ 7) → ATENÇÃO; T6 a 3 (10,9 ≥ 7) → ATENÇÃO; T7 a 2 (11,0 ≥ 11) → CRÍTICO; T8 a 1 → Leitura inválida; T9 a 2 (150,0 e 50,0 estão dentro da faixa do sensor, e 150 ≥ 85) → CRÍTICO; T10 a 1 (50,1 > 50) → Leitura inválida. Limite do sensor: T9, válida. Pergunta: toda leitura CRÍTICA também passa na pergunta da ATENÇÃO; se a ATENÇÃO viesse primeiro, as leituras críticas sairiam ATENÇÃO (teste real: leituras 8, 10 e 5 deram ATENÇÃO).');

  s = novo('CONTEUDO', 'Fechamento');
  s.addText('O defeito da versão antiga: conte o seu relato', { placeholder: 'title' });
  [['FaTable', 'A leitura', 'Qual leitura não conferiu?'], ['FaEye', 'A variável', 'Qual bool estava errada na janela Locais?'], ['FaHashtag', 'A linha', 'Em que linha ela recebe o valor?'], ['FaSearch', 'A causa', 'O que está escrito e por que está errado?'], ['FaCheck', 'A correção', 'O que você escreveu no lugar?']].forEach((c, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.55, 2.3, 3.4);
    circuloIcone(s, c[0], x + 0.2, 1.75, 0.7, i === 4 ? C.accent3 : C.accent1);
    txt(s, c[1], { x: x + 0.2, y: 2.6, w: 1.95, h: 0.55, fontSize: 18, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 0.2, y: 3.2, w: 1.95, h: 1.6, fontSize: 15 });
  });
  cartao(s, 0.6, 5.2, 12.1, 1.5, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaBug', 0.9, 5.5, 0.9, C.accent2);
  txt(s, 'O caminho para achar um defeito: a leitura que não confere → a variável errada na janela Locais → a linha que dá o valor a ela.', { x: 2.1, y: 5.2, w: 10.4, h: 1.5, fontSize: 18, valign: 'middle' });
  s.addNotes('E7, 5 min. Peça a um aluno que conte o relato. RESPOSTA (Gabarito, seção 5): leitura T7 (72,0 e 11,0), saiu ATENÇÃO e deveria ser CRÍTICO; parado na linha 15, vibracaoCritica vale false e deveria valer true (vibracao = 11); o defeito está na linha 11: vibracao > 11 deixa de fora o limite 11; a correção é vibracao >= 11, e T7 passa a dar CRÍTICO (teste real). Agora pode mostrar no projetor a versão antiga parada na linha 15 com T7 (Gabarito, img/vs_p07_locais_defeito.png). Ligue com a Aula 6: é o mesmo cuidado do >= no limite.');

  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Confira o histórico: 8 commits', { placeholder: 'title' });
  terminal(s, ['PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git log --oneline', 'PS ...\\LOG\\Aula04\\SA1_FechamentoTurno> git status'], 0.6, 1.5, 12.1, 0.95, 15);
  await imagem(s, T('git_20_commit_fluxograma_e_historico.png'), 0.6, 2.7, 8.0, 3.7, 'Tela real: o commit do fluxograma e o histórico com 8 commits', { esquerda: true, topo: true });
  cartao(s, 8.9, 2.7, 3.8, 3.7);
  circuloIcone(s, 'FaGitAlt', 9.15, 2.9, 0.8, C.accent3);
  txt(s, 'Na Aula 8 (LOG-SA2-CR05): pelo menos 4 commits com mensagens que dizem o que mudou.', { x: 9.15, y: 3.85, w: 3.35, h: 2.4, fontSize: 16 });
  s.addNotes('E7, 5 min. Todos digitam git log --oneline e git status. Peça que levante a mão quem tem 8 commits e working tree clean (C7). Quem não chegou termina no início da Aula 8, antes da entrega. Os códigos dos commits são diferentes em cada computador.');

  s = novo('ATIVIDADE', 'Fechamento');
  s.addText('O semáforo da aula', { placeholder: 'title' });
  [['FaCheckCircle', 'Verde', 'Sei fazer sozinho(a)', '2E8B57'], ['FaBook', 'Amarelo', 'Sei com ajuda', 'B9770E'], ['FaHandPaper', 'Vermelho', 'Ainda não sei', 'C0392B']].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 1.6);
    circuloIcone(s, c[0], x + 0.25, 1.75, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.2, y: 1.7, w: 2.5, h: 0.55, fontSize: 19, bold: true, color: c[3] });
    txt(s, c[2], { x: x + 1.2, y: 2.25, w: 2.5, h: 0.7, fontSize: 15 });
  });
  txt(s, lista(['Sei escrever uma decisão com if, else if e else', 'Sei explicar por que a ordem das perguntas muda o resultado', 'Sei fazer o teste de mesa de um programa curto', 'Sei usar o ponto de interrupção, a janela Locais e o Pular método', 'Meu repositório tem 8 commits, e o programa da P-07 dá as três faixas e recusa leituras inválidas']), { x: 0.9, y: 3.5, w: 11.6, h: 3.1, fontSize: 18, paraSpaceAfter: 8 });
  s.addNotes('E7, 4 min: 3 para marcar e 1 para recolher. Página "Semáforo da aula" do caderno (autoavaliação, MSEP p. 129). Recolha o semáforo, a folha da Parte B e o relato do defeito: são evidências da SA2 (LOG-SA2, seção 16) e voltam ao aluno na Aula 8. Conte os vermelhos de cada frase: a Aula 8 começa pela frase com mais vermelhos.');

  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: a entrega da SA2', { placeholder: 'title' });
  s.addText('O docente testa o seu programa com uma bateria de casos. O repositório é a entrega.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaFlagCheckered', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Guarde a pasta LOG como foi combinado: os 8 commits vão junto.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('E7, 3 min. Aula 8 (plano de ensino, linha LOG-A008): "Entrega da SA2: classificador da P-07", avaliação somativa da SA2 (prova prática) e autoavaliação. A bateria de casos de teste é fornecida pelo docente na Aula 8 (LOG-SA2, seção 12).');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
