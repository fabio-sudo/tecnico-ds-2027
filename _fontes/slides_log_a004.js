// Gera a apresentação da Aula 4 de LOG (LOG-A004): Aula_004/Apresentacao.pptx
// Uso: node slides_log_a004.js
// Empresa e dados fictícios (Metalúrgica Horizonte). Telas reais do Visual Studio: telas_a004.py. Código e saídas reais: codigo_a004.py.
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_004');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a004_slides');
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
pres.title = 'LOG — Aula 4: variáveis, tipos e cálculos do turno';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A004';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 4 — Variáveis, tipos e cálculos do turno · Metalúrgica Horizonte é uma empresa fictícia';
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
    'FaHeart', 'FaCoins', 'FaStopwatch', 'FaPercentage', 'FaCodeBranch', 'FaBoxOpen', 'FaLock', 'FaTag', 'FaHashtag', 'FaUserCheck', 'FaInbox', 'FaFont'];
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
async function montar() {
  await carregarIcones();
  const IM = (n) => path.join(AULA, 'img', n);
  const img = {
    personagemCod: IM('exemplo_personagem_codigo.png'),
    personagemExe: IM('exemplo_personagem_execucao.png'),
    basqueteCod: IM('exemplo_basquete_codigo.png'),
    corridaCod: IM('exemplo_corrida_codigo.png'),
    erroTipo: IM('erro_tipo_codigo.png'),
    at04: path.join(AULA, 'Atividades', 'img', 'AT04_codigo_com_erros.png'),
  };

  // 1 — Capa
  pres.addSection({ title: 'Abertura' });
  let s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 4', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Variáveis, tipos e cálculos do turno', { placeholder: 'title' });
  s.addText('Entrega da SA1: o programa lê a ficha do turno e calcula os quatro indicadores', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Fechamento do turno na linha de estampagem', { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Variáveis', 'Contas e leitura', 'Prova da SA1'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('Hoje o programa da Aula 3, que só mostrava mensagens, passa a guardar números, fazer contas e ler o que o líder digita. Primeira parte (E2 a E4): ensinar com exemplos de videogame e esporte. Segunda parte (E5): prova prática da SA1, individual. Decisão do docente responsável em 18/12/2026: ensino com exemplo e depois prova; leitura pelo teclado; CR01 e CR02 avaliados nos trabalhos das Aulas 2 e 3.');

  // 2 — Agenda
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomada', '10 min', 'Devolutiva da Aula 3 e como vai ser a prova', C.accent1, 'FaUsers'],
    ['Variáveis e contas', '65 min', 'Tipos, constantes, operadores e a divisão de inteiros', C.accent3, 'FaCalculator'],
    ['Ler e testar', '35 min', 'Ler números do teclado e conferir com casos de teste', C.accent3, 'FaKeyboard'],
    ['Prova da SA1', '85 min', 'O programa do fechamento do turno, individual', C.accent2, 'FaIndustry'],
    ['Fechamento', '30 min', 'Entrega, correção e autoavaliação', C.accent1, 'FaFlagCheckered']].forEach((b, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.8, { line: i === 3 ? C.accent2 : undefined });
    circuloIcone(s, b[4], x + 0.25, 1.85, 0.8, b[3]);
    txt(s, b[1], { x: x + 1.15, y: 1.95, w: 1.1, h: 0.6, fontSize: 18, bold: true, color: b[3], valign: 'middle' });
    txt(s, b[0], { x: x + 0.25, y: 2.85, w: 1.9, h: 0.85, fontSize: 18, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.25, y: 3.75, w: 1.9, h: 1.5, fontSize: 14 });
  });
  chip(s, 'Intervalo de 15 min depois das contas (não conta na carga horária)', 2.9, 5.7, 7.5, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.3, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Blocos: E1 (10 min); E2 e E3 (65 min); intervalo de 15 min; E4 (35 min); E5 (85 min: 5 de orientação e 80 de prova); E6 (30 min).');

  // 3 — As atividades
  s = novo('CONTEUDO', 'Abertura');
  s.addText('As atividades de hoje', { placeholder: 'title' });
  [['Que tipo de variável?', 'Caderno', '8 min', 'FaPencilAlt', C.accent1],
    ['O aproveitamento no futsal', 'Visual Studio, junto', '18 min', 'FaFutbol', C.accent3],
    ['A pontuação na corrida', 'Visual Studio', '12 min', 'FaGamepad', C.accent3],
    ['Caça aos erros de cálculo', 'Em dupla', '15 min', 'FaBug', C.accent1],
    ['Prova da SA1', 'Visual Studio, individual', '80 min', 'FaIndustry', C.accent2]].forEach((a, i) => {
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
  txt(s, [{ text: 'As atividades 1 a 4 preparam para a prova. Cada uma começa com um slide que diz ' }, { text: 'o que vai ser ensinado', options: { bold: true, color: C.accent1 } }, { text: ', ' }, { text: 'a ferramenta', options: { bold: true, color: C.accent3 } }, { text: ' e ' }, { text: 'o que esperamos de você', options: { bold: true, color: C.accent2 } }, { text: '.' }],
    { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 17, valign: 'middle' });
  s.addNotes('AT06 (parada total) é a complementar, para quem entregar a prova antes. AT07 (roteiro passo a passo) é a de apoio, no lugar do enunciado da AT05, por indicação do docente.');

  // 4 — Retomando a Aula 3
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Retomando a Aula 3', { placeholder: 'title' });
  cartao(s, 0.6, 1.6, 5.9, 3.5);
  circuloIcone(s, 'FaCheck', 0.9, 1.85, 0.8, C.accent3);
  txt(s, 'Você já sabe', { x: 1.9, y: 1.85, w: 4.3, h: 0.8, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['Criar, compilar e executar no Visual Studio', 'Mostrar mensagens com Console.WriteLine', 'Corrigir erros com a Lista de Erros']),
    { x: 0.95, y: 2.85, w: 5.3, h: 2.1, fontSize: 17, paraSpaceAfter: 6 });
  cartao(s, 6.8, 1.6, 5.9, 3.5);
  circuloIcone(s, 'FaArrowRight', 7.1, 1.85, 0.8, C.accent2);
  txt(s, 'Hoje', { x: 8.1, y: 1.85, w: 4.3, h: 0.8, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  txt(s, lista(['O programa guarda números em variáveis', 'Faz contas e lê o que você digita', 'O fechamento do turno fica completo']),
    { x: 7.15, y: 2.85, w: 5.3, h: 2.1, fontSize: 17, paraSpaceAfter: 6 });
  cartao(s, 0.6, 5.4, 12.1, 0.9, { fill: C.background2, sombra: false });
  txt(s, 'Crie a pasta LOG\\Aula04. Confira se o seu projeto LOG\\Aula03\\AT05_BoasVindasTurno abre: ele é o ponto de partida da prova.', { x: 0.9, y: 5.4, w: 11.6, h: 0.9, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Devolutiva (3 min): diga à turma o que mais apareceu na lista C1 a C4 da Aula 3. Se algum item do semáforo da Aula 3 teve mais de 5 vermelhos, retome-o em 2 min. Recuperação contínua prevista na Aula 3: quem não atendeu C2 ou C3 recebe atendimento no começo da E5, antes da prova, ou usa o arquivo Codigo_Fonte/SA1_ponto_de_partida.txt.');

  // 5 — Como vai ser a prova
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Como vai ser a prova da SA1', { placeholder: 'title' });
  [['FaClock', '80 minutos', 'Depois do intervalo e das atividades de preparação. Individual, no Visual Studio.', C.accent1],
    ['FaBook', 'Pode consultar', 'O Material Teórico, os exemplos e os seus projetos de hoje. Colegas, não.', C.accent3],
    ['FaClipboardCheck', 'O docente confere com você', 'Abre o projeto, executa os três casos do líder e marca a lista de verificação.', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 2.75);
    circuloIcone(s, c[0], x + 0.3, 1.8, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.25, y: 1.8, w: 2.45, h: 0.8, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[2], { x: x + 0.3, y: 2.8, w: 3.3, h: 1.4, fontSize: 15 });
  });
  tabela(s, [['Critério', 'O que é conferido', 'Onde'],
    ['CR01 e CR02', 'Ordem dos passos e fluxograma', 'Já avaliados: trabalho da Aula 2, revisado na Aula 3'],
    ['CR03', 'Tipos das variáveis e a meta por hora como constante', 'Prova de hoje'],
    ['CR04', 'Os quatro indicadores certos nos três casos', 'Prova de hoje'],
    ['CR05', 'Projeto criado, compilado e executado sem erros', 'Prova de hoje'],
    ['CR06', 'Autogestão: organização e prazo', 'Observado nas quatro aulas']], 0.6, 4.5, 12.1, [1.9, 5.6, 4.6], { tam: 14, rowH: 0.38, negritoCol0: true });
  s.addNotes('Critérios da SA1 (LOG-SA1.md, seção 14). A conversão em menção ou nota depende do Regimento da unidade (PEN-04): não anuncie nota mínima. Deixe claro que CR01 e CR02 já estão avaliados, para a turma focar no programa.');

  // 6 — Seção variáveis
  pres.addSection({ title: 'Variáveis' });
  s = novo('ESCURO', 'Variáveis');
  s.addText('Variáveis e tipos', { placeholder: 'title' });
  s.addText('Como o programa guarda os números enquanto roda', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaBoxOpen', 10.2, 2.4, 2.0, C.accent3);
  s.addNotes('E2 (30 min): slides 6 a 13. 22 min de explicação com a demonstração do Exemplo_FichaPersonagem e 8 min de AT01.');

  // 7 — O que é uma variável
  s = novo('CONTEUDO', 'Variáveis');
  s.addText('O que é uma variável', { placeholder: 'title' });
  [['FaHeart', 'Vidas', '3', C.accent4], ['FaCoins', 'Moedas', '0', C.accent6], ['FaStopwatch', 'Tempo', '42,5 s', C.accent1], ['FaGamepad', 'Personagem', 'Raio', C.accent3]].forEach((c, i) => {
    const x = 0.6 + i * 3.08;
    cartao(s, x, 1.6, 2.85, 2.5);
    circuloIcone(s, c[0], x + 0.3, 1.85, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.25, y: 1.85, w: 1.5, h: 0.8, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[2], { x: x + 0.3, y: 2.85, w: 2.3, h: 1.0, fontSize: 36, bold: true, color: c[3], valign: 'middle' });
  });
  txt(s, 'O canto da tela de um jogo: cada número tem um nome e muda durante a partida.', { x: 0.6, y: 4.3, w: 12.1, h: 0.45, fontSize: 16, color: C.accent5 });
  cartao(s, 0.6, 5.0, 12.1, 1.45, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Variável: ', options: { bold: true, color: C.text2 } }, { text: 'um espaço na memória, com um nome, onde o programa guarda um valor. O valor pode mudar enquanto o programa roda. No fechamento do turno: peças produzidas, peças refugadas, minutos de parada.' }],
    { x: 0.9, y: 5.0, w: 11.6, h: 1.45, fontSize: 18, valign: 'middle' });
  s.addNotes('Material Teórico, seção 2. Pergunte: "quando você pega uma moeda, o que muda na tela?". Depois: "e quais números o líder anota na ficha do turno?".');

  // 8 — Declarar
  s = novo('CONTEUDO', 'Variáveis');
  s.addText('Declarar uma variável', { placeholder: 'title' });
  codigo(s, ['int vidas = 3;'], 3.4, 1.55, 6.5, 1.1, 34, 'middle');
  [['int', 'O tipo: que valor ela guarda (aqui, número inteiro)', C.accent1], ['vidas', 'O nome da variável', C.accent3], ['=', 'A atribuição: guarda o valor da direita na variável da esquerda', C.accent2], ['3', 'O valor guardado', C.accent5], [';', 'Fim da instrução', C.accent5]].forEach((c, i) => {
    const y = 2.95 + i * 0.72;
    cartao(s, 0.6, y, 12.1, 0.6);
    txt(s, c[0], { x: 0.85, y, w: 1.5, h: 0.6, fontFace: 'Courier New', fontSize: 20, bold: true, color: c[2], valign: 'middle' });
    txt(s, c[1], { x: 2.4, y, w: 10.1, h: 0.6, fontSize: 17, valign: 'middle' });
  });
  s.addNotes('Escreva int vidas = 3; no quadro e aponte cada pedaço. Leitura em voz alta: "crie uma variável inteira chamada vidas e guarde 3 nela".');

  // 9 — Tipos
  s = novo('CONTEUDO', 'Variáveis');
  s.addText('Três tipos para começar', { placeholder: 'title' });
  [['FaHashtag', 'int', 'Número inteiro', ['3 · 0 · 900 · -5', 'Vidas, gols, peças, minutos'], C.accent1],
    ['FaPercentage', 'double', 'Número com casas decimais', ['42.5 · 3.0 · 120.4', 'Tempo, média, percentual, horas'], C.accent2],
    ['FaFont', 'string', 'Texto, entre aspas', ['"Raio" · "Turno A"', 'Nome do personagem, do time'], C.accent3]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 3.55);
    circuloIcone(s, c[0], x + 0.3, 1.8, 0.85, c[4]);
    txt(s, c[1], { x: x + 1.35, y: 1.8, w: 2.3, h: 0.5, fontFace: 'Courier New', fontSize: 26, bold: true, color: c[4] });
    txt(s, c[2], { x: x + 1.35, y: 2.3, w: 2.3, h: 0.5, fontSize: 15, bold: true, color: C.text2 });
    txt(s, c[3][0], { x: x + 0.3, y: 3.05, w: 3.3, h: 0.6, fontFace: 'Courier New', fontSize: 16, color: C.text1 });
    txt(s, c[3][1], { x: x + 0.3, y: 3.75, w: 3.3, h: 1.1, fontSize: 16 });
  });
  cartao(s, 0.6, 5.4, 12.1, 1.05, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 0.85, 5.58, 0.7, C.accent6);
  txt(s, 'No código, o decimal se escreve com ponto: 42.5. Na tela do computador em português, aparece com vírgula: 42,5.', { x: 1.8, y: 5.4, w: 10.7, h: 1.05, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Material Teórico, seção 3. Pergunte o tipo de cada número da ficha do turno: peças produzidas (int), minutos de parada (int), percentual de refugo (double).');

  // 10 — Constantes e nomes
  s = novo('CONTEUDO', 'Variáveis');
  s.addText('Constantes e nomes', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.9, 4.9);
  circuloIcone(s, 'FaLock', 0.9, 1.8, 0.8, C.accent1);
  txt(s, 'Constante: valor que não muda', { x: 1.9, y: 1.8, w: 4.4, h: 0.8, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['const int MetrosPorVolta = 400;'], 0.9, 2.9, 5.3, 0.75, 16, 'middle');
  txt(s, lista(['Uma volta na pista tem sempre 400 m.', 'A meta da linha é sempre a mesma no turno.', 'Tentar mudar a constante: o programa não compila.']),
    { x: 0.95, y: 3.9, w: 5.3, h: 2.3, fontSize: 16, paraSpaceAfter: 6 });
  cartao(s, 6.8, 1.55, 5.9, 4.9);
  circuloIcone(s, 'FaTag', 7.1, 1.8, 0.8, C.accent3);
  txt(s, 'Nomes', { x: 8.1, y: 1.8, w: 4.4, h: 0.8, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: 'Regras (senão, erro)', options: { bold: true, color: C.accent4, breakLine: true } },
    { text: 'Sem espaço; não começa com número; maiúscula e minúscula contam: gols ≠ Gols.', options: { breakLine: true } },
    { text: ' ', options: { breakLine: true } },
    { text: 'Costume do C#', options: { bold: true, color: C.accent3, breakLine: true } },
    { text: 'Nome que diz o que guarda. Variável: pecasProduzidas. Constante: MetaPorHora. Sem acento.' }],
  { x: 7.15, y: 2.85, w: 5.3, h: 3.4, fontSize: 16 });
  s.addNotes('Material Teórico, seções 4 e 5. Mostre que pecas produzidas (com espaço) dá erro e que pecasProduzidas é o costume (camelCase).');

  // 11 — Exemplo 1
  s = novo('CONTEUDO', 'Variáveis');
  s.addText('Exemplo resolvido: a ficha do personagem', { placeholder: 'title' });
  await imagem(s, img.personagemCod, 0.6, 1.4, 7.7, 3.45, 'Código da ficha do personagem no Visual Studio: constante VidasIniciais, variáveis personagem, vidas, moedas e tempo, e as atribuições', { esquerda: true, topo: true });
  await imagem(s, img.personagemExe, 0.6, 5.05, 5.6, 1.25, 'Console com Personagem Raio, começo da fase com 3 vidas e 0 moedas, depois do obstáculo 2 vidas e 10 moedas, tempo 42,5 segundos', { esquerda: true, topo: true });
  ['A constante VidasIniciais dá o valor inicial de vidas.', 'moedas = moedas + 10: pega o valor atual, soma 10 e guarda de novo.', 'Com $ e chaves, {vidas} mostra o valor no texto.', 'No código 42.5; na tela 42,5.'].forEach((t, i) => {
    const y = 1.4 + i * 1.3;
    cartao(s, 8.6, y, 4.1, 1.12);
    selo(s, i + 1, 8.75, y + 0.28, 0.55, C.accent1);
    txt(s, t, { x: 9.45, y, w: 3.15, h: 1.12, fontSize: 14, valign: 'middle' });
  });
  s.addNotes('Projeto Codigo_Fonte/Exemplo_FichaPersonagem: abra e execute no projetor (demonstração). Antes de executar a linha 14, pergunte: "quantas moedas o personagem vai ter?". O = não é "igual": é "guarde". Material Teórico, seção 6. Telas reais do Visual Studio, capturadas em 18/12/2026.');

  // 12 — Abertura AT01
  aberturaAtividade('Variáveis', { n: 1, titulo: 'Que tipo de variável?', formato: '8 min · individual · no caderno', icone: 'FaPencilAlt',
    ensinado: ['Escolher int, double, string ou const', 'O = guarda; nome não tem espaço'],
    ferramenta: ['Caderno e caneta', 'Os 10 itens do próximo slide'],
    esperado: ['Acertar pelo menos 8 dos 10 itens'],
    conduzir: '5 min para responder; correção oral de 3 min, pedindo o porquê de cada resposta.',
    notas: 'Itens que mais confundem: 4 (vidas sempre 3: const int) e 7 (o = não é igual da matemática). Respostas no Gabarito, seção 1.' });

  // 13 — AT01
  s = novo('ATIVIDADE', 'Variáveis');
  s.addText('AT01 — Que tipo de variável?', { placeholder: 'title' });
  txt(s, 'Parte A — escreva int, double, string ou const int', { x: 0.6, y: 1.4, w: 5.95, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  txt(s, 'Parte B — escreva V (verdadeiro) ou F (falso)', { x: 6.75, y: 1.4, w: 5.95, h: 0.45, fontSize: 16, bold: true, color: C.accent5 });
  ['O número de gols de uma partida', 'O tempo de uma volta: 42,5 segundos', 'O nome do jogador: Bia', 'As vidas no começo de toda fase: sempre 3', 'A altura do jogador: 1,82 m', 'As moedas coletadas na fase'].forEach((t, i) => {
    const y = 1.95 + i * 0.78;
    cartao(s, 0.6, y, 5.95, 0.66);
    selo(s, i + 1, 0.75, y + 0.11, 0.44, C.accent1);
    txt(s, t, { x: 1.35, y, w: 5.1, h: 0.66, fontSize: 15, valign: 'middle' });
  });
  ['Em C#, o sinal = quer dizer "igual", como na matemática.', 'int media = 61 / 3; guarda o valor 20.', 'pecas produzidas é um nome válido para uma variável.', 'O valor de uma constante pode mudar no meio do programa.'].forEach((t, i) => {
    const y = 1.95 + i * 1.17;
    cartao(s, 6.75, y, 5.95, 1.0);
    selo(s, i + 7, 6.9, y + 0.25, 0.5, C.accent2);
    txt(s, t, { x: 7.6, y, w: 4.95, h: 1.0, fontSize: 15, valign: 'middle' });
  });
  s.addNotes('Gabarito, seção 1: 1 int; 2 double; 3 string; 4 const int; 5 double; 6 int; 7 F; 8 V; 9 F; 10 F.');

  // 14 — Seção contas
  pres.addSection({ title: 'Contas' });
  s = novo('ESCURO', 'Contas');
  s.addText('Contas no programa', { placeholder: 'title' });
  s.addText('Operadores, a armadilha da divisão de inteiros e as casas decimais', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCalculator', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('E3 (35 min): slides 14 a 19. 17 min de explicação com o Exemplo_MediaBasquete e 18 min de AT02, fazendo junto.');

  // 15 — Operadores
  s = novo('CONTEUDO', 'Contas');
  s.addText('Operadores aritméticos', { placeholder: 'title' });
  tabela(s, [['Operador', 'Conta', 'Exemplo', 'Resultado'],
    ['+', 'Soma', '20 + 25', '45'], ['-', 'Subtração', '900 - 27', '873'], ['*', 'Multiplicação', '10 * 400', '4000'], ['/', 'Divisão', '4000 / 1000.0', '4.0'], ['%', 'Resto da divisão', '10 % 3', '1']],
  0.6, 1.5, 7.2, [1.4, 2.4, 2.0, 1.4], { tam: 16, rowH: 0.58, monoCol: 2 });
  cartao(s, 8.1, 1.5, 4.6, 3.48);
  circuloIcone(s, 'FaListOl', 8.4, 1.75, 0.75, C.accent1);
  txt(s, 'Ordem das contas', { x: 9.35, y: 1.75, w: 3.2, h: 0.75, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Como na matemática: * e / antes de + e -. Parênteses vêm primeiro.', { x: 8.4, y: 2.7, w: 4.1, h: 0.9, fontSize: 15 });
  codigo(s, ['int a = 2 + 3 * 4;   // 14', 'int b = (2 + 3) * 4; // 20'], 8.35, 3.7, 4.15, 1.05, 13, 'middle');
  cartao(s, 0.6, 5.3, 12.1, 1.15, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'No turno: ', options: { bold: true, color: C.text2 } }, { text: 'peças boas = produzidas - refugadas. Horas efetivas = (480 - parada) / 60.0: os parênteses fazem a subtração vir antes da divisão.' }],
    { x: 0.9, y: 5.3, w: 11.6, h: 1.15, fontSize: 17, valign: 'middle' });
  s.addNotes('Material Teórico, seção 7. Resultados conferidos com o .NET 10. Pergunte: "sem os parênteses, 480 - 45 / 60.0 dá quanto?" (479,25: a divisão vem primeiro).');

  // 16 — Divisão de inteiros (Exemplo 2)
  s = novo('CONTEUDO', 'Contas');
  s.addText('A armadilha da divisão de inteiros', { placeholder: 'title' });
  await imagem(s, img.basqueteCod, 0.6, 1.4, 7.6, 2.85, 'Código da média de pontos no basquete: total 61, média com int dividido por int e média com 3.0', { esquerda: true, topo: true });
  txt(s, 'A tela (saída real)', { x: 8.5, y: 1.4, w: 4.2, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  consoleTela(s, ['Total de pontos: 61', 'Média com int / int: 20', 'Média com 3.0: 20,3'], 8.5, 1.85, 4.2, 1.6, 15);
  cartao(s, 0.6, 4.5, 5.9, 1.95);
  circuloIcone(s, 'FaExclamationTriangle', 0.85, 4.72, 0.7, C.accent4);
  txt(s, 'int / int', { x: 1.75, y: 4.72, w: 4.5, h: 0.7, fontSize: 19, bold: true, color: C.accent4, valign: 'middle' });
  txt(s, 'Corta as casas decimais, sem arredondar e sem aviso: 61 / 3 = 20.', { x: 0.85, y: 5.5, w: 5.5, h: 0.85, fontSize: 16 });
  cartao(s, 6.8, 4.5, 5.9, 1.95);
  circuloIcone(s, 'FaCheck', 7.05, 4.72, 0.7, C.accent3);
  txt(s, 'Um número com .0', { x: 7.95, y: 4.72, w: 4.5, h: 0.7, fontSize: 19, bold: true, color: C.accent3, valign: 'middle' });
  txt(s, 'Basta um dos números ter casas decimais: 61 / 3.0 = 20,33…', { x: 7.05, y: 5.5, w: 5.5, h: 0.85, fontSize: 16 });
  s.addNotes('Projeto Codigo_Fonte/Exemplo_MediaBasquete: execute no projetor. Antes, pergunte: "quanto dá a média? as duas linhas vão mostrar o mesmo?". Material Teórico, seção 8. A mesma conta deu 20 e 20,3: só mudou o 3.0.');

  // 17 — Percentual e F1
  s = novo('CONTEUDO', 'Contas');
  s.addText('Percentual e casas decimais na tela', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.9, 4.9);
  circuloIcone(s, 'FaPercentage', 0.9, 1.8, 0.8, C.accent2);
  txt(s, 'Percentual: multiplique por 100.0 antes', { x: 1.9, y: 1.8, w: 4.45, h: 0.8, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['// errado: 3 / 12 = 0, e 0 * 100 = 0', 'gols / chutes * 100', '', '// certo: 300.0 / 12 = 25', 'gols * 100.0 / chutes'], 0.9, 2.85, 5.3, 2.2, 15);
  txt(s, 'Com 3 gols em 12 chutes.', { x: 0.9, y: 5.25, w: 5.3, h: 0.5, fontSize: 15, color: C.accent5 });
  cartao(s, 6.8, 1.55, 5.9, 4.9);
  circuloIcone(s, 'FaTv', 7.1, 1.8, 0.8, C.accent1);
  txt(s, 'Mostrar com uma casa decimal: :F1', { x: 8.1, y: 1.8, w: 4.45, h: 0.8, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  codigo(s, ['$"Aproveitamento: {aproveitamento:F1} %"'], 7.1, 2.85, 5.3, 0.95, 13, 'middle');
  tabela(s, [['Guardado', '{valor}', '{valor:F1}'], ['20.333…', '20,333333333333332', '20,3'], ['25.0', '25', '25,0']], 7.1, 4.0, 5.3, [1.35, 2.55, 1.4], { tam: 14, rowH: 0.45 });
  txt(s, 'Saídas reais do .NET 10.', { x: 7.1, y: 5.5, w: 5.3, h: 0.4, fontSize: 13, color: C.accent5 });
  s.addNotes('Material Teórico, seções 8 e 9. Curiosidade para guardar até a correção da prova: 92,25 com F1 aparece 92,2 (o .NET arredonda o meio para o número par).');

  // 18 — Abertura AT02
  aberturaAtividade('Contas', { n: 2, titulo: 'O aproveitamento no futsal', formato: '18 min · individual · no Visual Studio, junto com o docente', icone: 'FaFutbol',
    ensinado: ['Declarar variáveis e calcular um percentual', 'Ver na prática a divisão de inteiros'],
    ferramenta: ['Visual Studio: novo projeto AT02_Aproveitamento', 'O código do próximo slide'],
    esperado: ['A primeira versão mostra 0,0 %', 'A corrigida mostra 25,0 %', 'Explicar por que deu 0'],
    conduzir: 'todos digitam a primeira versão com você; deixe a turma descobrir o 0,0 % e explicar antes de corrigir.',
    notas: 'Saídas reais: primeira versão "Aproveitamento: 0,0 %"; corrigida "25,0 %"; com 15 chutes e 4 gols, "26,7 %". Gabarito, seção 2.' });

  // 19 — AT02
  s = novo('ATIVIDADE', 'Contas');
  s.addText('AT02 — O aproveitamento no futsal', { placeholder: 'title' });
  txt(s, 'O ala chutou 12 vezes e fez 3 gols. Qual foi o aproveitamento?', { x: 0.6, y: 1.4, w: 12.1, h: 0.45, fontSize: 16, color: C.accent5 });
  codigo(s, ['// AT02 - Aproveitamento nos chutes ao gol (futsal)', 'int chutes = 12;', 'int gols = 3;', 'double aproveitamento = gols / chutes * 100;', '', 'Console.WriteLine($"Chutes: {chutes}");', 'Console.WriteLine($"Gols: {gols}");', 'Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");'], 0.6, 1.95, 6.9, 3.6, 12);
  passos(s, ['Crie AT02_Aproveitamento em LOG\\Aula04 e digite o código.', 'Execute. Deu quanto? E na calculadora?', 'Explique no caderno por que deu esse valor.', 'Corrija para gols * 100.0 / chutes e execute.', 'Troque para 15 chutes e 4 gols. Calcule antes.'], 7.8, 1.95, 4.9, 0.66, 0.74, 14);
  cartao(s, 0.6, 5.8, 12.1, 0.75, { fill: C.background2, sombra: false });
  txt(s, 'Guardar o resultado num double não basta: a conta já foi feita com inteiros.', { x: 0.9, y: 5.8, w: 11.6, h: 0.75, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('O código deste slide é o da primeira versão, com o erro de propósito (passo 3). A solução está em Gabaritos/Codigo/AT02_Aproveitamento.');

  // 20 — Intervalo
  pres.addSection({ title: 'Ler e testar' });
  s = novo('ESCURO', 'Ler e testar');
  s.addText('Intervalo — 15 minutos', { placeholder: 'title' });
  s.addText('Na volta: o programa vai ler o que você digita. Depois, a prova da SA1.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo não letivo, fora da carga horária. Peça que deixem o Visual Studio aberto.');

  // 21 — Seção ler e testar
  s = novo('ESCURO', 'Ler e testar');
  s.addText('Ler do teclado e testar', { placeholder: 'title' });
  s.addText('O programa pergunta, você digita, ele calcula e você confere', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaKeyboard', 10.2, 2.4, 2.0, C.accent3);
  s.addNotes('E4 (35 min): slides 21 a 29. 8 min de explicação com o Exemplo_TreinoCorrida, 12 min de AT03 e 15 min de AT04 em dupla.');

  // 22 — Ler números
  s = novo('CONTEUDO', 'Ler e testar');
  s.addText('Ler um número do teclado', { placeholder: 'title' });
  codigo(s, ['Console.Write("Voltas na pista: ");', 'int voltas = Convert.ToInt32(Console.ReadLine());'], 0.6, 1.5, 12.1, 1.25, 22, 'middle');
  [['Console.Write("...")', 'Mostra a pergunta sem pular de linha: o número digitado aparece logo depois.', C.accent1],
    ['Console.ReadLine()', 'Espera a pessoa digitar e apertar Enter. Devolve o que foi digitado, como texto.', C.accent3],
    ['Convert.ToInt32(...)', 'Transforma o texto digitado ("10") em número inteiro (10).', C.accent2],
    ['int voltas =', 'Guarda o número na variável voltas.', C.accent5]].forEach((c, i) => {
    const y = 3.0 + i * 0.8;
    cartao(s, 0.6, y, 12.1, 0.68);
    txt(s, c[0], { x: 0.85, y, w: 3.9, h: 0.68, fontFace: 'Courier New', fontSize: 16, bold: true, color: c[2], valign: 'middle' });
    txt(s, c[1], { x: 4.8, y, w: 7.7, h: 0.68, fontSize: 16, valign: 'middle' });
  });
  chip(s, 'Digite só o número inteiro, sem ponto e sem vírgula, e aperte Enter', 2.4, 6.35, 8.5, C.accent4);
  s.addNotes('Material Teórico, seção 10. Mostre no projetor: clique na janela do console antes de digitar. Se digitar letra, ponto, vírgula ou só Enter, o programa para com FormatException.');

  // 23 — Exemplo 3
  s = novo('CONTEUDO', 'Ler e testar');
  s.addText('Exemplo resolvido: o treino de corrida', { placeholder: 'title' });
  await imagem(s, img.corridaCod, 0.6, 1.4, 7.4, 3.45, 'Código do treino de corrida: constante MetrosPorVolta, leitura de voltas e minutos, contas de metros, quilômetros, horas e velocidade, e a saída', { esquerda: true, topo: true });
  txt(s, 'A tela com 10 voltas em 20 minutos', { x: 8.3, y: 1.4, w: 4.4, h: 0.4, fontSize: 14, bold: true, color: C.accent5 });
  consoleTela(s, ['Voltas na pista: 10', 'Minutos de treino: 20', 'Distância: 4000 metros (4,0 km)', 'Velocidade média: 12,0 km/h'], 8.3, 1.85, 4.4, 1.85, 13);
  txt(s, 'Saída real. O 10 e o 20 foram digitados.', { x: 8.3, y: 3.8, w: 4.4, h: 0.4, fontSize: 13, color: C.accent5 });
  [['FaSignInAlt', 'Entrada', 'Linhas 6 a 9: lê voltas e minutos', C.accent1], ['FaCogs', 'Processamento', 'Linhas 12 a 15: as contas', C.accent3], ['FaSignOutAlt', 'Saída', 'Linhas 18 e 19: mostra', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.15, 3.85, 1.3);
    circuloIcone(s, c[0], x + 0.25, 5.4, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.2, y: 5.25, w: 2.55, h: 0.5, fontSize: 17, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 1.2, y: 5.75, w: 2.55, h: 0.6, fontSize: 14 });
  });
  s.addNotes('Projeto Codigo_Fonte/Exemplo_TreinoCorrida: execute no projetor e digite 10 e 20. Repare na linha 14: minutos / 60.0. Com / 60, 20 minutos virariam 0 hora. É a mesma sequência da Aula 1: entrada, processamento, saída. Material Teórico, seções 10 e 13.');

  // 24 — Casos de teste
  s = novo('CONTEUDO', 'Ler e testar');
  s.addText('Testar com casos de teste', { placeholder: 'title' });
  txt(s, 'Um programa que compila pode estar errado. Para conferir: entrada → esperado (à mão) → obtido (programa).', { x: 0.6, y: 1.4, w: 12.1, h: 0.5, fontSize: 17, color: C.text1 });
  tabela(s, [['Caso', 'Entradas', 'Esperado (à mão)', 'Obtido (programa)', 'Confere?'],
    ['A', '10 voltas, 20 min', '4000 m; 12,0 km/h', '4000 m; 12,0 km/h', 'Sim'],
    ['B', '12 voltas, 30 min', '4800 m; 9,6 km/h', '4800 m; 9,6 km/h', 'Sim']], 0.6, 2.1, 12.1, [1.0, 2.7, 3.3, 3.3, 1.8], { tam: 16, rowH: 0.6 });
  cartao(s, 0.6, 4.2, 5.9, 2.25);
  circuloIcone(s, 'FaCalculator', 0.85, 4.45, 0.75, C.accent1);
  txt(s, 'Calcule antes de executar', { x: 1.8, y: 4.45, w: 4.5, h: 0.75, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Se você olha o resultado primeiro, acaba achando que está certo.', { x: 0.85, y: 5.35, w: 5.4, h: 0.9, fontSize: 16 });
  cartao(s, 6.8, 4.2, 5.9, 2.25);
  circuloIcone(s, 'FaSearch', 7.05, 4.45, 0.75, C.accent2);
  txt(s, 'Um caso só não basta', { x: 8.0, y: 4.45, w: 4.5, h: 0.75, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Um erro pode aparecer num caso e se esconder em outro. Por isso o líder separou três turnos.', { x: 7.05, y: 5.35, w: 5.4, h: 0.9, fontSize: 16 });
  s.addNotes('Material Teórico, seção 11. Os valores da tabela são as saídas reais do Exemplo_TreinoCorrida.');

  // 25 — Erros comuns
  s = novo('CONTEUDO', 'Ler e testar');
  s.addText('Erros comuns com variáveis e tipos', { placeholder: 'title' });
  await imagem(s, img.erroTipo, 0.6, 1.4, 7.2, 1.1, 'Editor com int media = total / 3.0 sublinhado em vermelho e o indicador com 1 erro', { esquerda: true, topo: true });
  txt(s, 'CS0266: guardar uma conta com casas decimais num int.', { x: 8.1, y: 1.4, w: 4.6, h: 1.1, fontSize: 15, bold: true, color: C.accent4, valign: 'middle' });
  tabela(s, [['Código', 'O que aconteceu', 'Como corrigir'],
    ['CS0266', 'Conta com casas decimais guardada num int', 'Use double'],
    ['CS0029', 'Texto guardado num int, ou faltou o Convert.ToInt32', 'Convert.ToInt32(Console.ReadLine())'],
    ['CS0103', 'O nome não existe: escrito diferente da declaração', 'Confira maiúsculas e letras'],
    ['CS0165', 'Usou a variável antes de guardar um valor', 'Dê um valor na declaração'],
    ['CS0131', 'Tentou mudar uma constante', 'Não mude; ou não use const'],
    ['FormatException', 'Na execução: digitou letra, ponto, vírgula ou nada', 'Execute de novo e digite só o número']],
  0.6, 2.75, 12.1, [2.1, 5.6, 4.4], { tam: 14, rowH: 0.48, monoCol: 0 });
  s.addNotes('Mensagens reais do Visual Studio e do .NET 10, conferidas em 18/12/2026 (Material Teórico, seção 12). A FormatException aparece em inglês: "The input string ... was not in a correct format.". Lembre: a divisão de inteiros não aparece na Lista de Erros; só o teste encontra.');

  // 26 — Abertura AT03
  aberturaAtividade('Ler e testar', { n: 3, titulo: 'A pontuação na corrida do videogame', formato: '12 min · individual · no Visual Studio', icone: 'FaGamepad',
    ensinado: ['Ler três números do teclado', 'Usar uma constante nas contas', 'Conferir com dois casos de teste'],
    ferramenta: ['Visual Studio: novo projeto AT03_PontuacaoCorrida', 'O Exemplo_TreinoCorrida, como modelo'],
    esperado: ['PontosPorVolta como const', 'Os casos A e B conferindo'],
    conduzir: 'deixe o exemplo do treino aberto no projetor; circule perguntando "qual caso você já testou?".',
    notas: 'Saídas reais: A (5, 37, 4) → Pontos 537, 80,0 %; B (3, 15, 2) → 315, 66,7 %. Gabarito, seção 3.' });

  // 27 — AT03
  s = novo('ATIVIDADE', 'Ler e testar');
  s.addText('AT03 — A pontuação na corrida do videogame', { placeholder: 'title' });
  cartao(s, 0.6, 1.5, 5.5, 2.6, { fill: C.text2, sombra: false });
  circuloIcone(s, 'FaGamepad', 0.9, 1.75, 0.8, C.accent2);
  txt(s, 'Regras do jogo', { x: 1.9, y: 1.75, w: 4.0, h: 0.8, fontSize: 19, bold: true, color: 'F6A65B', valign: 'middle' });
  txt(s, lista(['Cada volta completada vale 100 pontos.', 'Cada moeda vale mais 1 ponto.', '% sem batida = voltas sem batida × 100 ÷ voltas.']), { x: 0.95, y: 2.7, w: 5.0, h: 1.3, fontSize: 16, color: C.background1, paraSpaceAfter: 4 });
  passos(s, ['Crie AT03_PontuacaoCorrida em LOG\\Aula04.', 'Declare a constante PontosPorVolta = 100.', 'Leia: voltas, moedas e voltas sem batida.', 'Calcule e mostre os pontos e o % (:F1).'], 6.4, 1.5, 6.3, 0.58, 0.67, 15);
  tabela(s, [['Caso', 'Voltas', 'Moedas', 'Sem batida', 'Pontos esperados', '% esperado', 'Obtido', 'Confere?'],
    ['A', '5', '37', '4', '537', '80,0', '', ''], ['B', '3', '15', '2', '315', '66,7', '', '']], 0.6, 4.45, 12.1, [0.9, 1.1, 1.2, 1.5, 2.1, 1.6, 2.1, 1.6], { tam: 15, rowH: 0.55 });
  txt(s, 'Preencha a tabela no caderno de atividades.', { x: 0.6, y: 6.25, w: 12.1, h: 0.4, fontSize: 14, color: C.accent5 });
  s.addNotes('Erros típicos: voltasSemBatida / voltas * 100 (0,0 %); PontosPorVolta sem const; (voltas + moedas) * 100.');

  // 28 — Abertura AT04
  aberturaAtividade('Ler e testar', { n: 4, titulo: 'Caça aos erros de cálculo', formato: '15 min · em dupla · no Visual Studio', icone: 'FaBug',
    ensinado: ['Achar erros que a Lista de Erros não mostra', 'Testar todos os casos depois de cada correção'],
    ferramenta: ['Visual Studio: projeto AT04_CampanhaComErros', 'Calculadora; a tabela do caderno'],
    esperado: ['Esperado calculado antes de executar', 'Os 2 erros achados e corrigidos', 'Os 3 casos conferindo'],
    conduzir: 'avise que o programa compila e tem 2 erros de conta; um da dupla calcula, o outro executa; depois trocam.',
    notas: 'Erros: linha 14 (empate multiplicado por 3, em vez da vitória) e linha 15 (divisão de inteiros antes do × 100). Com só o primeiro corrigido, o caso B fica certo por acaso (100,0 %) e A e C continuam 0,0 %: por isso testar os três. Gabarito, seção 4.' });

  // 29 — AT04
  s = novo('ATIVIDADE', 'Ler e testar');
  s.addText('AT04 — Caça aos erros: a campanha do time', { placeholder: 'title' });
  await imagem(s, img.at04, 0.6, 1.4, 6.6, 3.1, 'Código da AT04: lê vitórias, empates e derrotas e calcula jogos, pontos e aproveitamento, com dois erros de cálculo', { esquerda: true, topo: true });
  cartao(s, 7.5, 1.4, 5.2, 3.1, { fill: C.text2, sombra: false });
  txt(s, 'Regras do campeonato', { x: 7.75, y: 1.55, w: 4.8, h: 0.5, fontSize: 18, bold: true, color: 'F6A65B' });
  txt(s, lista(['Vitória 3 pontos, empate 1, derrota 0.', 'Jogos = vitórias + empates + derrotas.', 'Aproveitamento = pontos × 100 ÷ (jogos × 3).', 'Compila sem erros, mas tem 2 erros de conta.']), { x: 7.75, y: 2.1, w: 4.75, h: 2.3, fontSize: 15, color: C.background1, paraSpaceAfter: 4 });
  tabela(s, [['Caso', 'V', 'E', 'D', 'Pontos esperados', 'Pontos obtidos', 'Aprov. esperado', 'Aprov. obtido'],
    ['A', '5', '2', '3', '', '', '', ''], ['B', '10', '0', '0', '', '', '', ''], ['C', '0', '3', '1', '', '', '', '']], 0.6, 4.75, 12.1, [0.9, 0.7, 0.7, 0.7, 2.3, 2.3, 2.25, 2.25], { tam: 14, rowH: 0.45 });
  s.addNotes('Calcule o esperado ANTES de executar. Correção: cada dupla explica um erro. Respostas no Gabarito, seção 4.');

  // 30 — Seção prova
  pres.addSection({ title: 'Prova da SA1' });
  s = novo('ESCURO', 'Prova da SA1');
  s.addText('Prova prática da SA1', { placeholder: 'title' });
  s.addText('O programa do fechamento do turno: individual, 80 minutos', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaIndustry', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('E5 (85 min): 5 min de orientação (slides 30 a 36) e 80 min de prova. Atenda primeiro, por 5 min, quem não atendeu C2 ou C3 na Aula 3 (recuperação contínua). Indique a AT07 a quem precisa de apoio. Confira cada aluno que terminar (lista de verificação, cerca de 3 min por aluno).');

  // 31 — Do pseudocódigo ao C#
  s = novo('CONTEUDO', 'Prova da SA1');
  s.addText('O seu plano vira C#', { placeholder: 'title' });
  txt(s, 'Cada linha do pseudocódigo da Aula 2 vira uma ou duas linhas de C#. Exemplo com o treino de corrida:', { x: 0.6, y: 1.4, w: 12.1, h: 0.5, fontSize: 16, color: C.accent5 });
  [[['leia voltas'], ['Console.Write("Voltas: ");', 'int voltas = Convert.ToInt32(Console.ReadLine());']],
    [['metros <- voltas * 400'], ['int metros = voltas * MetrosPorVolta;']],
    [['km <- metros / 1000'], ['double km = metros / 1000.0;']],
    [['escreva km'], ['Console.WriteLine($"Distância: {km:F1} km");']]].forEach((r, i) => {
    const y = 2.05 + i * 1.05;
    bloco(s, r[0], 0.6, y, 4.3, 0.88, 17, 'middle');
    circuloIcone(s, 'FaArrowRight', 5.1, y + 0.16, 0.56, C.accent2);
    codigo(s, r[1], 5.85, y, 6.85, 0.88, r[1].length > 1 ? 13 : 15, 'middle');
  });
  cartao(s, 0.6, 6.3, 12.1, 0.5, { fill: C.background2, sombra: false });
  txt(s, 'Entrada (leia) → processamento (<-) → saída (escreva). A mesma ordem no programa.', { x: 0.9, y: 6.3, w: 11.6, h: 0.5, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Material Teórico, seção 13. O exemplo é o do treino de corrida, não o do turno: a prova é do aluno.');

  // 32 — Abertura AT05
  aberturaAtividade('Prova da SA1', { n: 5, titulo: 'Prova prática da SA1: o fechamento do turno', formato: '80 min · individual · no Visual Studio · avaliação somativa', icone: 'FaLaptopCode',
    ensinado: ['Juntar tudo da SA1 num programa da fábrica', 'Testar com os três casos do líder'],
    ferramenta: ['Visual Studio: projeto SA1_FechamentoTurno', 'O seu AT05_BoasVindasTurno da Aula 3', 'As regras da fábrica e a tabela'],
    esperado: ['Tipos certos e a meta como const (CR03)', 'Os 4 indicadores certos nos 3 casos (CR04)', 'Compila e executa (CR05)'],
    conduzir: 'não dite código; responda com perguntas. Confira cada aluno que terminar. AT07 para apoio; AT06 para quem entregar.',
    notas: 'Procedimento de conferência e interpretação dos critérios: Avaliacao/Criterios_e_Instrumentos_Aula_004.md, seção 2. Código de referência e erros típicos: Gabarito, seção 5.' });

  // 33 — AT05 passos
  s = novo('ATIVIDADE', 'Prova da SA1');
  s.addText('AT05 — O que fazer', { placeholder: 'title' });
  passos(s, ['Crie o projeto SA1_FechamentoTurno em LOG\\Aula04 e cole o código da sua AT05 da Aula 3.',
    'Declare como constantes a duração do turno (480) e a meta por hora (120).',
    'Depois das boas-vindas, leia: peças produzidas, peças refugadas e minutos de parada.',
    'Calcule os quatro indicadores com as regras da fábrica. Inteiro para contagens; double para percentuais e horas.',
    'Mostre os quatro indicadores, com uma casa decimal nos que têm decimais.',
    'Teste os três casos, preencha a tabela e mostre ao docente.'], 0.6, 1.45, 12.1, 0.7, 0.8, 16);
  chip(s, 'Precisa de apoio? AT07', 0.6, 6.4, 3.1, C.accent5);
  chip(s, 'Entregou? AT06', 3.9, 6.4, 3.1, C.accent3);
  s.addNotes('Sem o projeto da Aula 3: Codigo_Fonte/SA1_ponto_de_partida.txt. Lembre: compilar a cada passo; a Lista de Erros deve ficar vazia.');

  // 34 — Regras da fábrica
  s = novo('CONTEUDO', 'Prova da SA1');
  s.addText('As regras da fábrica', { placeholder: 'title' });
  [['480 min', 'Duração do turno (8 h)', C.accent1], ['120 peças/h', 'Meta (meta do turno: 960 peças)', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 3.1;
    cartao(s, x, 1.5, 2.85, 1.55);
    txt(s, c[0], { x: x + 0.25, y: 1.6, w: 2.4, h: 0.75, fontSize: 26, bold: true, color: c[2], valign: 'middle' });
    txt(s, c[1], { x: x + 0.25, y: 2.35, w: 2.4, h: 0.6, fontSize: 14 });
  });
  ['Peças boas (produção líquida) = produzidas − refugadas', 'Percentual de refugo = refugadas ÷ produzidas × 100', 'Horas efetivas = (480 − minutos de parada) ÷ 60', 'Produção por hora efetiva = peças boas ÷ horas efetivas', 'Atingimento da meta = peças boas ÷ 960 × 100'].forEach((t, i) => {
    const y = 3.3 + i * 0.66;
    cartao(s, 0.6, y, 5.95, 0.56);
    selo(s, i + 1, 0.72, y + 0.08, 0.4, C.accent1);
    txt(s, t, { x: 1.25, y, w: 5.2, h: 0.56, fontSize: 14, valign: 'middle' });
  });
  txt(s, 'Os textos da tela', { x: 6.9, y: 1.5, w: 5.8, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
  consoleTela(s, ['Peças boas: ...', 'Percentual de refugo: ... %', 'Produção por hora efetiva: ... peças/h', 'Atingimento da meta: ... %'], 6.9, 1.95, 5.8, 1.9, 15);
  cartao(s, 6.9, 4.1, 5.8, 2.4, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 7.15, 4.3, 0.7, C.accent6);
  txt(s, 'As mesmas regras da ficha do turno da Aula 2. Pense em cada conta: qual tipo de variável? Precisa de .0?', { x: 8.05, y: 4.1, w: 4.5, h: 2.4, fontSize: 16, valign: 'middle' });
  s.addNotes('Regras da ficha do turno (Aula 2, Ficha_do_Turno_Aula2). Não responda qual conta precisa de .0: é parte do que a prova avalia (CR03 e CR04).');

  // 35 — Tabela de casos
  s = novo('CONTEUDO', 'Prova da SA1');
  s.addText('Os três turnos que o líder separou', { placeholder: 'title' });
  tabela(s, [['Caso', 'Produzidas', 'Refugadas', 'Parada (min)', 'Peças boas', 'Refugo', 'Produção por hora', 'Meta'],
    ['1 — Turno A', '900', '27', '45', '873', '3,0 %', '120,4 peças/h', '90,9 %'],
    ['2 — Turno B', '1000', '50', '0', '950', '5,0 %', '118,8 peças/h', '99,0 %'],
    ['3 — Turno C', '410', '41', '240', '369', '10,0 %', '92,2 ou 92,3 peças/h', '38,4 %']], 0.6, 1.55, 12.1, [1.6, 1.3, 1.3, 1.4, 1.35, 1.15, 2.6, 1.4], { tam: 15, rowH: 0.65, negritoCol0: true });
  txt(s, 'Valores esperados. Anote o obtido de cada um na tabela do caderno.', { x: 0.6, y: 4.3, w: 12.1, h: 0.4, fontSize: 14, color: C.accent5 });
  cartao(s, 0.6, 4.9, 5.9, 1.55);
  circuloIcone(s, 'FaSearch', 0.85, 5.15, 0.7, C.accent2);
  txt(s, 'Um caso não conferiu? Procure a conta, corrija e teste de novo os três.', { x: 1.75, y: 4.9, w: 4.6, h: 1.55, fontSize: 16, valign: 'middle' });
  cartao(s, 6.8, 4.9, 5.9, 1.55, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 7.05, 5.15, 0.7, C.accent6);
  txt(s, 'Caso 3: a conta dá 92,25. O C# mostra 92,2; a calculadora, 92,3. Os dois conferem.', { x: 7.95, y: 4.9, w: 4.6, h: 1.55, fontSize: 16, valign: 'middle' });
  s.addNotes('Valores das saídas reais do programa de referência (18/12/2026). O caso 2 é o turno sem parada, como pede a orientação da SA1.');

  // 36 — Critérios e apoio
  s = novo('CONTEUDO', 'Prova da SA1');
  s.addText('Como a prova será conferida', { placeholder: 'title' });
  [['CR03', 'Cada dado do turno em variável de tipo adequado (inteiro para contagens; real para percentuais e tempos) e a meta por hora como constante', 'LOG-CB05, CB12'],
    ['CR04', 'Os quatro indicadores coincidem com os valores esperados nos três casos de teste', 'LOG-CB06, CB09'],
    ['CR05', 'O projeto é criado, compilado e executado na IDE sem erros de compilação', 'LOG-CB13']].forEach((c, i) => {
    const y = 1.55 + i * 1.2;
    cartao(s, 0.6, y, 12.1, 1.02);
    circuloIcone(s, 'FaCheck', 0.85, y + 0.2, 0.62, C.accent3);
    txt(s, c[0], { x: 1.7, y, w: 1.0, h: 1.02, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[1], { x: 2.7, y, w: 7.9, h: 1.02, fontSize: 16, valign: 'middle' });
    txt(s, c[2], { x: 10.6, y, w: 1.95, h: 1.02, fontSize: 13, color: C.accent5, valign: 'middle', align: 'right' });
  });
  [['FaHandsHelping', 'AT07 — apoio', 'O mesmo programa, com um roteiro em 11 passos e linhas-modelo dos exemplos.', C.accent5], ['FaFlagCheckered', 'AT06 — entregou?', 'Teste o turno com 480 min de parada e explique o que apareceu.', C.accent3]].forEach((c, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 5.3, 5.95, 1.25, { fill: C.background2, sombra: false });
    circuloIcone(s, c[0], x + 0.25, 5.5, 0.8, c[3]);
    txt(s, c[1], { x: x + 1.2, y: 5.35, w: 4.6, h: 0.45, fontSize: 16, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 1.2, y: 5.8, w: 4.6, h: 0.7, fontSize: 14 });
  });
  s.addNotes('Texto dos critérios igual ao da SA1. Deixe este slide no projetor durante a prova. Só "atende" ou "não atende"; a conversão em menção ou nota segue o Regimento (PEN-04).');

  // 37 — Entrega
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Entrega', { placeholder: 'title' });
  passos(s, ['Salve tudo (Ctrl + S) e feche o console.', 'Confira: a pasta LOG\\Aula04\\SA1_FechamentoTurno existe e o programa executa.', 'Se o docente ainda não conferiu: copie a pasta para o local que o docente indicar, com o seu nome: SA1_SeuNome.', 'Entregue a tabela de casos de teste preenchida.'], 0.6, 1.5, 8.2, 0.9, 1.05, 16);
  cartao(s, 9.1, 1.5, 3.6, 4.05, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaInbox', 9.4, 1.75, 0.85, C.accent2);
  txt(s, 'Entregou antes da correção', { x: 9.4, y: 2.75, w: 3.1, h: 0.8, fontSize: 18, bold: true, color: C.text2 });
  txt(s, 'Os projetos são recolhidos antes de a solução aparecer no projetor.', { x: 9.4, y: 3.6, w: 3.1, h: 1.8, fontSize: 15 });
  s.addNotes('E6 (30 min): 5 min de entrega (slide 37), 10 min de correção (slides 38 e 39), 10 min de autoavaliação (slide 40) e 5 min de fechamento (slides 41 e 42). Recolha os projetos não conferidos ANTES de abrir a solução.');

  // 38 — Correção: casos
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Vamos conferir: o caso 1', { placeholder: 'title' });
  consoleTela(s, ['Peças produzidas: 900', 'Peças refugadas: 27', 'Minutos de parada: 45', '', 'RESULTADO DO TURNO', 'Peças boas: 873', 'Percentual de refugo: 3,0 %', 'Produção por hora efetiva: 120,4 peças/h', 'Atingimento da meta: 90,9 %'], 0.6, 1.5, 6.4, 4.0, 15);
  txt(s, 'Saída real do programa de referência (sem o cabeçalho de boas-vindas).', { x: 0.6, y: 5.6, w: 6.4, h: 0.6, fontSize: 13, color: C.accent5 });
  [['Horas efetivas', '(480 − 45) ÷ 60 = 7,25 h'], ['Produção por hora', '873 ÷ 7,25 = 120,41…'], ['Meta', '873 ÷ 960 × 100 = 90,94…']].forEach((c, i) => {
    const y = 1.5 + i * 1.35;
    cartao(s, 7.3, y, 5.4, 1.15);
    txt(s, c[0], { x: 7.55, y: y + 0.08, w: 5.0, h: 0.45, fontSize: 16, bold: true, color: C.text2 });
    txt(s, c[1], { x: 7.55, y: y + 0.55, w: 5.0, h: 0.5, fontSize: 17, color: C.accent1, bold: true });
  });
  cartao(s, 7.3, 5.6, 5.4, 0.85, { fill: C.background2, sombra: false });
  txt(s, 'Casos 2 e 3: confira com a tabela do slide 35.', { x: 7.55, y: 5.6, w: 5.0, h: 0.85, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Abra Material_do_Docente/Gabaritos/Codigo/SA1_FechamentoTurno no Visual Studio e execute os três casos no projetor. Peça a um aluno que explique a conta das horas efetivas. Caso 3: 369 ÷ 4 = 92,25; o C# mostra 92,2 (arredonda o meio para o par) e a calculadora 92,3: os dois atendem.');

  // 39 — Erros típicos
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Os erros que o teste encontra', { placeholder: 'title' });
  tabela(s, [['O que apareceu', 'Por quê', 'Qual caso revela'],
    ['Refugo 0,0 % ou meta 0,0 %', 'Divisão de inteiros antes do × 100', 'Os três'],
    ['124,7 peças/h no caso 1', 'Horas efetivas com / 60, sem .0', 'Só o caso 1'],
    ['109,1 peças/h no caso 1', 'Dividiu por 8 h: esqueceu a parada', 'Casos 1 e 3'],
    ['O programa parou: FormatException', 'Digitou ponto, vírgula ou letra', 'Na hora de digitar']], 0.6, 1.5, 12.1, [4.0, 5.1, 3.0], { tam: 16, rowH: 0.7, destaque: [2] });
  cartao(s, 0.6, 5.3, 12.1, 1.15, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaLightbulb', 0.85, 5.5, 0.75, C.accent6);
  txt(s, 'No caso 2 (sem parada), a conta errada das horas dá 118,8, igual à certa. Quem testou só ele achou que estava pronto.', { x: 1.85, y: 5.3, w: 10.7, h: 1.15, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Resultados conferidos com o .NET 10, executando cada fórmula errada com os três casos (Gabarito, seção 5). Não exponha quem errou: pergunte "alguém viu um destes na tela?".');

  // 40 — Autoavaliação
  s = novo('ATIVIDADE', 'Fechamento');
  s.addText('Autoavaliação da SA1', { placeholder: 'title' });
  [['FaClipboardList', 'O que eu sei fazer', '9 itens: algoritmo, fluxograma, Visual Studio, tipos, contas, leitura e testes', C.accent1],
    ['FaUserCheck', 'Como eu me organizei', '4 itens de autogestão nas quatro aulas', C.accent3],
    ['FaPencilAlt', 'Para pensar', 'O mais difícil, um erro que aprendi a corrigir e o que vou fazer diferente', C.accent2]].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 3.4);
    circuloIcone(s, c[0], x + 0.3, 1.8, 0.85, c[3]);
    txt(s, c[1], { x: x + 0.3, y: 2.85, w: 3.3, h: 0.6, fontSize: 19, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 0.3, y: 3.5, w: 3.3, h: 1.3, fontSize: 15 });
  });
  cartao(s, 0.6, 5.25, 12.1, 1.2, { fill: C.background1 });
  txt(s, '10 minutos, sozinho(a), na folha de autoavaliação. Não vale nota: o docente compara com o seu trabalho e devolve com um comentário na Aula 5.', { x: 0.9, y: 5.25, w: 11.6, h: 1.2, fontSize: 17, valign: 'middle' });
  s.addNotes('Folha: Atividades/Autoavaliacao_SA1 (MSEP p. 129). Recolha as folhas: elas entram no feedback individual da Aula 5.');

  // 41 — A SA1 em quatro aulas
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('A SA1 em quatro aulas', { placeholder: 'title' });
  [['Aula 1', 'Algoritmo em passos', 'draw.io', 'FaListOl'], ['Aula 2', 'Fluxograma e pseudocódigo', 'draw.io e Bloco de Notas', 'FaProjectDiagram'], ['Aula 3', 'A tela de boas-vindas em C#', 'Visual Studio', 'FaLaptopCode'], ['Aula 4', 'O programa que calcula o turno', 'Visual Studio', 'FaIndustry']].forEach((c, i) => {
    const x = 0.6 + i * 3.08;
    cartao(s, x, 1.6, 2.8, 3.4, { line: i === 3 ? C.accent2 : undefined });
    circuloIcone(s, c[3], x + 0.95, 1.85, 0.9, i === 3 ? C.accent2 : C.accent1);
    txt(s, c[0], { x: x + 0.2, y: 2.95, w: 2.4, h: 0.45, fontSize: 16, bold: true, color: C.accent5, align: 'center' });
    txt(s, c[1], { x: x + 0.2, y: 3.4, w: 2.4, h: 0.9, fontSize: 17, bold: true, color: C.text2, align: 'center' });
    txt(s, c[2], { x: x + 0.2, y: 4.35, w: 2.4, h: 0.5, fontSize: 14, color: C.accent3, align: 'center' });
    if (i < 3) circuloIcone(s, 'FaArrowRight', x + 2.84, 3.05, 0.2, C.accent5);
  });
  cartao(s, 0.6, 5.35, 12.1, 1.1, { fill: C.background2, sombra: false });
  txt(s, 'Do papel ao programa: o líder digita os números da ficha e o programa calcula os quatro indicadores, sem erro de conta.', { x: 0.9, y: 5.35, w: 11.6, h: 1.1, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Reconheça o caminho da turma. Volte ao problema do começo da SA1: as contas à mão chegavam erradas à reunião de produção.');

  // 42 — Próxima aula
  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: Git local', { placeholder: 'title' });
  s.addText('Versionando o trabalho e a apresentação da SA2 — Alerta de condição da prensa P-07.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCodeBranch', 10.2, 2.4, 2.0, C.accent3);
  txt(s, 'Hoje o programa calcula. Na SA2, ele vai decidir.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('Aula 5 (plano de ensino): "Git local: versionando o trabalho; apresentação da SA2". Produto previsto da Aula 5: repositório local com commits. Feedback individual da SA1 entregue na Aula 5; recuperação paralela conforme o Regimento (PEN-04).');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
