// Gera a apresentação da Aula 2 de LOG (LOG-A002): Aula_002/Apresentacao.pptx
// Uso: node slides_log_a001.js
// Empresa e dados fictícios (Metalúrgica Horizonte). Valores de sa1_dados.py. Telas e imagens: capturas_drawio.py e capturas_a002.py.
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_002');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a002');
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
pres.title = 'LOG — Aula 2: do diagrama ao fluxograma e ao pseudocódigo';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A002';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 2 — Fluxograma e pseudocódigo · Metalúrgica Horizonte é uma empresa fictícia';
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
    'FaShapes', 'FaFlag'];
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

// ---------- slides ----------
function bloco(s, linhas, x, y, w, h, tam = 15) {
  // Quadro escuro no estilo de editor de texto, para mostrar pseudocódigo.
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: '1B2430' }, line: { type: 'none' }, objectName: 'Pseudocódigo' });
  const cor = (l) => (l.trim().startsWith('//') ? '8B9BB0' : /^(algoritmo|inicio|fim)/.test(l.trim()) ? 'F6A65B' : 'E6EDF3');
  s.addText(linhas.map((l, i) => ({ text: l === '' ? ' ' : l, options: { color: cor(l), breakLine: i < linhas.length - 1 } })),
    { x: x + 0.25, y: y + 0.2, w: w - 0.5, h: h - 0.4, fontFace: 'Courier New', fontSize: tam, valign: 'top', margin: 0, isTextBox: true, paraSpaceAfter: 3 });
}

async function montar() {
  await carregarIcones();
  const A2 = path.join(AULA, 'img');
  const img = {
    legenda: path.join(A2, 'legenda_simbolos.png'),
    saldo: path.join(BUILD, 'saldo_slide.png'),
    pontos: path.join(BUILD, 'pontuacao_slide.png'),
    at02: path.join(BUILD, 'at02_slide.png'),
    at04: path.join(BUILD, 'at04_slide.png'),
    painel: await recorte(path.join(FERR, 'drawio_13_simbolos_no_painel.png'), 'painel.png', 0, 40, 280, 330),
    inserido: await recorte(path.join(FERR, 'drawio_14_paralelogramo_inserido.png'), 'inserido.png', 460, 330, 300, 190),
    copiar: await recorte(path.join(FERR, 'drawio_15_copiar_da_legenda.png'), 'copiar.png', 140, 50, 520, 370),
  };
  const SALDO = ['// Exemplo resolvido: saldo de gols', 'algoritmo saldo_de_gols', 'inicio', '    leia gols_marcados', '    leia gols_sofridos', '    saldo <- gols_marcados - gols_sofridos', '    escreva saldo', 'fim'];
  const DOIS = ['// Exemplo resolvido: total de dois turnos', 'algoritmo total_dois_turnos', 'inicio', '    leia pecas_turno_a', '    leia pecas_turno_b', '    total <- pecas_turno_a + pecas_turno_b', '    escreva total', 'fim'];

  // 1 — Capa
  pres.addSection({ title: 'Abertura' });
  let s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 2', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Do diagrama ao fluxograma', { placeholder: 'title' });
  s.addText('Os símbolos do fluxograma e o pseudocódigo do fechamento do turno', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Fechamento do turno na linha de estampagem', { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['Os símbolos', 'Fluxograma no draw.io', 'Pseudocódigo'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('Hoje o diagrama da Aula 1 ganha símbolos (fluxograma) e vira texto (pseudocódigo). Três ideias, duas ferramentas: draw.io e Bloco de Notas.');

  // 2 — Agenda
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  [['Retomada', '25 min', 'Devolutiva da Aula 1 e as atividades de hoje', C.accent1, 'FaUsers'],
    ['Fluxograma', '65 min', 'Os três símbolos e como usá-los no draw.io', C.accent3, 'FaShapes'],
    ['Pseudocódigo', '35 min', 'O algoritmo em texto, no Bloco de Notas', C.accent1, 'FaFileAlt'],
    ['Desafio', '100 min', 'Caça aos erros, fechamento do turno e conferência', C.accent2, 'FaIndustry']].forEach((b, i) => {
    const x = 0.6 + i * 3.1;
    cartao(s, x, 1.65, 2.85, 3.75);
    circuloIcone(s, b[4], x + 0.3, 1.95, 0.85, b[3]);
    txt(s, b[1], { x: x + 1.3, y: 2.05, w: 1.5, h: 0.6, fontSize: 24, bold: true, color: b[3] });
    txt(s, b[0], { x: x + 0.3, y: 3.0, w: 2.3, h: 0.85, fontSize: 19, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.3, y: 3.95, w: 2.3, h: 1.3, fontSize: 15 });
  });
  chip(s, 'Intervalo de 15 min depois do draw.io (não conta na carga horária)', 2.9, 5.7, 7.5, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.3, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Blocos: E1 (25 min); E2 e E3 (65 min); intervalo; E4 (35 min); E5, E6 e E7 (100 min).');

  // 3 — As cinco atividades
  s = novo('CONTEUDO', 'Abertura');
  s.addText('As cinco atividades de hoje', { placeholder: 'title' });
  [['Qual é o símbolo?', 'Caderno', '8 min', 'FaPencilAlt', C.accent1],
    ['Transformar em fluxograma', 'draw.io', '20 min', 'FaProjectDiagram', C.accent3],
    ['Pontuação no videogame', 'Bloco de Notas', '15 min', 'FaFileAlt', C.accent3],
    ['Caça aos erros', 'Em dupla', '20 min', 'FaBug', C.accent1],
    ['Fechamento do turno', 'draw.io + Bloco de Notas', '35 min', 'FaProjectDiagram', C.accent3]].forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: a[4] === C.accent3 ? C.accent3 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 13, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 17, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.75, w: 1.4, h: 0.75, fontSize: 13, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Cada atividade começa com um slide que diz: ' }, { text: 'o que vai ser ensinado', options: { bold: true, color: C.accent1 } }, { text: ' · ' }, { text: 'a ferramenta', options: { bold: true, color: C.accent3 } }, { text: ' · ' }, { text: 'o que esperamos de você', options: { bold: true, color: C.accent2 } }, { text: '.' }],
    { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 17, valign: 'middle' });
  s.addNotes('Sequência: reconhecer os símbolos no papel, usar no draw.io, escrever em texto, achar erros, e juntar tudo no problema da fábrica.');

  // 4 — Retomando a Aula 1
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Retomando a Aula 1', { placeholder: 'title' });
  cartao(s, 0.6, 1.6, 5.9, 3.5);
  circuloIcone(s, 'FaCheck', 0.9, 1.85, 0.8, C.accent3);
  txt(s, 'Você já sabe', { x: 1.9, y: 1.85, w: 4.3, h: 0.8, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  txt(s, ['O que é um algoritmo', 'Que a ordem dos passos importa', 'Escrever uma instrução precisa', 'Montar um diagrama de passos no draw.io'].map((t, k, a) => ({ text: t, options: { bullet: true, breakLine: k < a.length - 1 } })),
    { x: 0.95, y: 2.85, w: 5.3, h: 2.1, fontSize: 17, paraSpaceAfter: 6 });
  cartao(s, 6.8, 1.6, 5.9, 3.5);
  circuloIcone(s, 'FaArrowRight', 7.1, 1.85, 0.8, C.accent2);
  txt(s, 'Hoje', { x: 8.1, y: 1.85, w: 4.3, h: 0.8, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  txt(s, ['Cada tipo de passo ganha o seu símbolo: o diagrama vira fluxograma', 'O mesmo algoritmo vira texto: o pseudocódigo', 'As duas primeiras contas do fechamento do turno'].map((t, k, a) => ({ text: t, options: { bullet: true, breakLine: k < a.length - 1 } })),
    { x: 7.15, y: 2.85, w: 5.3, h: 2.1, fontSize: 17, paraSpaceAfter: 6 });
  cartao(s, 0.6, 5.4, 12.1, 0.9, { fill: C.background2, sombra: false });
  txt(s, 'Leia o feedback escrito do seu desafio da Aula 1 e anote uma coisa que você vai melhorar hoje.', { x: 0.9, y: 5.4, w: 11.6, h: 0.9, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Devolutiva coletiva da diagnóstica (10 min): pontos fortes da turma e o que será reforçado, sem citar nomes (resumo em Aula_001/Material_do_Docente/Registro_Diagnostico.xlsx, aba Resumo). Entregue o feedback escrito do desafio da Aula 1. Peça que criem a pasta LOG\\Aula02.');

  // 5 — Seção fluxograma
  pres.addSection({ title: 'Fluxograma' });
  s = novo('ESCURO', 'Fluxograma');
  s.addText('Fluxograma', { placeholder: 'title' });
  s.addText('Símbolos que todo mundo entende do mesmo jeito', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaShapes', 10.2, 2.4, 2.0, C.accent3);
  s.addNotes('E2 (30 min): slides 5 a 11.');

  // 6 — Por que símbolos
  s = novo('CONTEUDO', 'Fluxograma');
  s.addText('Por que usar símbolos?', { placeholder: 'title' });
  [['FaExclamationTriangle', 'No trânsito', 'O formato da placa já diz o que fazer. Todo motorista entende.'],
    ['FaFutbol', 'No futebol', 'Cartão amarelo é advertência em qualquer jogo, em qualquer país.'],
    ['FaProjectDiagram', 'No fluxograma', 'O formato da forma diz o tipo do passo: ler, calcular ou mostrar.']].forEach((c, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.7, 3.85, 3.5);
    circuloIcone(s, c[0], x + 0.3, 1.95, 1.0, i === 2 ? C.accent3 : C.accent1);
    txt(s, c[1], { x: x + 0.3, y: 3.15, w: 3.3, h: 0.6, fontSize: 21, bold: true, color: C.text2 });
    txt(s, c[2], { x: x + 0.3, y: 3.8, w: 3.3, h: 1.3, fontSize: 16 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.85, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Fluxograma: ', options: { bold: true, color: C.text2 } }, { text: 'o desenho do algoritmo com símbolos combinados e setas, do Início ao Fim.' }], { x: 0.9, y: 5.5, w: 11.6, h: 0.85, fontSize: 19, valign: 'middle' });
  s.addNotes('Pergunte: "como todo motorista sabe o que fazer numa placa de pare?". O símbolo combinado evita confusão entre turnos, equipes e empresas.');

  // 7 — Os três símbolos
  s = novo('CONTEUDO', 'Fluxograma');
  s.addText('Os três símbolos', { placeholder: 'title' });
  await imagem(s, img.legenda, 0.6, 1.5, 5.4, 4.7, 'Legenda: oval para Início e Fim, paralelogramo para entrada ou saída, retângulo para processo', { moldura: false });
  [['Oval', 'Início e Fim', 'Todo fluxograma tem um Início e um Fim.', '2E8B57'], ['Paralelogramo', 'Entrada ou saída', 'Ler um número · mostrar um resultado', 'B8860B'], ['Retângulo', 'Processo', 'Fazer uma conta', '0B4F9C']].forEach((c, i) => {
    const y = 1.55 + i * 1.5;
    cartao(s, 6.4, y, 6.3, 1.3);
    txt(s, [{ text: c[0] + ' — ', options: { bold: true, color: c[3] } }, { text: c[1], options: { bold: true, color: C.text2, breakLine: true } }, { text: c[2], options: { fontSize: 15 } }], { x: 6.7, y, w: 5.8, h: 1.3, fontSize: 19, valign: 'middle' });
  });
  txt(s, 'As setas mostram o caminho, de cima para baixo.', { x: 6.4, y: 6.15, w: 6.3, h: 0.45, fontSize: 16, bold: true, color: C.accent2 });
  s.addNotes('Mostre um símbolo de cada vez. Pergunte exemplos da turma para cada um.');

  // 8 — Entrada, processamento e saída
  s = novo('CONTEUDO', 'Fluxograma');
  s.addText('Entrada, processamento e saída', { placeholder: 'title' });
  [['FaKeyboard', 'ENTRADA', 'Os botões que você aperta no controle', 'Os números da ficha do turno', 'Paralelogramo', 'B8860B'],
    ['FaMicrochip', 'PROCESSAMENTO', 'O console calcula o que acontece no jogo', 'As contas do fechamento', 'Retângulo', '0B4F9C'],
    ['FaTv', 'SAÍDA', 'A imagem e o placar na tela', 'As peças boas e o refugo no relatório', 'Paralelogramo', 'B8860B']].forEach((e, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.55, 3.85, 4.1);
    circuloIcone(s, e[0], x + 0.3, 1.8, 0.85, i === 1 ? C.accent1 : C.accent2);
    txt(s, e[1], { x: x + 1.3, y: 1.8, w: 2.4, h: 0.85, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, [{ text: 'No videogame: ', options: { bold: true, color: C.accent3 } }, { text: e[2], options: { breakLine: true } }, { text: ' ', options: { breakLine: true } }, { text: 'Na fábrica: ', options: { bold: true, color: C.accent2 } }, { text: e[3] }], { x: x + 0.3, y: 2.9, w: 3.3, h: 1.9, fontSize: 15 });
    chip(s, 'Símbolo: ' + e[4], x + 0.3, 5.05, 3.25, e[5]);
  });
  cartao(s, 0.6, 5.9, 12.1, 0.75, { fill: C.background2, sombra: false });
  txt(s, 'Pergunte antes de desenhar: o que eu preciso saber? O que eu faço com isso? O que eu mostro?', { x: 0.9, y: 5.9, w: 11.6, h: 0.75, fontSize: 17, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Peça um terceiro exemplo à turma: uma máquina de café, um caixa eletrônico, o celular.');

  // 9 — Exemplo: saldo de gols
  s = novo('CONTEUDO', 'Fluxograma');
  s.addText('Exemplo resolvido: saldo de gols', { placeholder: 'title' });
  await imagem(s, img.saldo, 0.6, 1.45, 5.2, 5.3, 'Fluxograma do saldo de gols: Início, ler gols marcados, ler gols sofridos, calcular saldo, mostrar saldo, Fim', { moldura: false });
  txt(s, 'Teste: o time marcou 3 e sofreu 1', { x: 6.3, y: 1.55, w: 6.4, h: 0.5, fontSize: 20, bold: true, color: C.text2 });
  const testeSaldo = [['Passo', 'Valor'], ['Ler os gols marcados', '3'], ['Ler os gols sofridos', '1'], ['Calcular saldo = marcados − sofridos', '3 − 1 = 2'], ['Mostrar o saldo de gols', '2']];
  s.addTable(testeSaldo.map((l, i) => l.map((c) => ({ text: c, options: { bold: i === 0, color: i === 0 ? 'FFFFFF' : '1B2430', fill: { color: i === 0 ? '0B4F9C' : (i % 2 ? 'FFFFFF' : 'F5F8FC') } } }))),
    { x: 6.3, y: 2.15, w: 6.4, colW: [4.3, 2.1], fontSize: 15, fontFace: 'Calibri', border: { type: 'solid', pt: 0.75, color: 'D0D5DD' }, rowH: 0.5 });
  cartao(s, 6.3, 5.05, 6.4, 1.2, { fill: C.background2, sombra: false });
  txt(s, 'As leituras e o resultado são paralelogramos; a conta é retângulo.', { x: 6.6, y: 5.05, w: 5.9, h: 1.2, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Leia cada forma e pergunte o tipo antes de mostrar. Arquivo: Atividades/drawio/Exemplo_Saldo_de_Gols.drawio.');

  // 10 — Abertura da Atividade 1
  aberturaAtividade('Fluxograma', { n: 1, titulo: 'Qual é o símbolo?', formato: '8 min · individual · no caderno', icone: 'FaPencilAlt',
    ensinado: ['Reconhecer o símbolo de cada tipo de passo', 'Oval, paralelogramo ou retângulo'],
    ferramenta: ['Caderno e caneta', 'Os 8 passos do próximo slide'],
    esperado: ['Acertar pelo menos 6 dos 8 passos'],
    conduzir: '5 min para responder O, P ou R; correção oral de 3 min.',
    notas: 'O item 5 (digitar o nome do jogador) costuma confundir: é uma entrada.' });

  // 11 — AT01
  s = novo('ATIVIDADE', 'Fluxograma');
  s.addText('AT01 — Qual é o símbolo?', { placeholder: 'title' });
  txt(s, 'Escreva O (oval), P (paralelogramo) ou R (retângulo) para cada passo', { x: 0.6, y: 1.45, w: 12.1, h: 0.45, fontSize: 16, color: C.accent5 });
  ['Início', 'Ler os gols marcados', 'Calcular o saldo de gols', 'Mostrar o saldo na tela', 'Digitar o nome do jogador no videogame', 'Somar os pontos das duas fases', 'Ler as peças produzidas', 'Fim'].forEach((t, i) => {
    const col = Math.floor(i / 4), lin = i % 4;
    const x = 0.6 + col * 6.15, y = 2.05 + lin * 1.05;
    cartao(s, x, y, 5.95, 0.85);
    selo(s, i + 1, x + 0.2, y + 0.15, 0.55, C.accent1);
    txt(s, t, { x: x + 0.95, y, w: 3.9, h: 0.85, fontSize: 17, valign: 'middle' });
    txt(s, 'O · P · R', { x: x + 4.7, y, w: 1.1, h: 0.85, fontSize: 14, bold: true, color: C.accent5, valign: 'middle', align: 'right' });
  });
  s.addNotes('Respostas: 1 O; 2 P; 3 R; 4 P; 5 P; 6 R; 7 P; 8 O.');

  // 12 — Seção ferramenta
  pres.addSection({ title: 'Ferramenta' });
  s = novo('ESCURO', 'Ferramenta');
  s.addText('Os símbolos no draw.io', { placeholder: 'title' });
  s.addText('Os três símbolos estão no painel Formas. A legenda pronta ajuda: copie e cole.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaProjectDiagram', 10.2, 2.4, 2.0, C.accent3);
  s.addNotes('E3 (35 min): 10 min de demonstração (saldo de gols do zero) + 25 min de AT02. Tutorial com as telas: Guia do docente, E3.');

  // 13 — Símbolos no painel
  s = novo('CONTEUDO', 'Ferramenta');
  s.addText('Onde estão os símbolos', { placeholder: 'title' });
  await imagem(s, img.painel, 0.6, 1.5, 5.0, 4.9, 'Painel Formas do draw.io com oval, paralelogramo e retângulo destacados');
  await imagem(s, img.inserido, 6.1, 1.5, 6.6, 3.0, 'Paralelogramo inserido na área de desenho, com o texto Ler os gols marcados');
  txt(s, [{ text: 'Formas > Geral: ', options: { bold: true, color: C.text2 } }, { text: '(1) oval, (2) paralelogramo, (3) retângulo.', options: { breakLine: true } }, { text: 'Clique no símbolo, dê dois cliques nele e escreva o passo.' }],
    { x: 6.1, y: 4.8, w: 6.6, h: 1.4, fontSize: 17 });
  s.addNotes('Mostre no projetor. Guia do draw.io, seção 11.');

  // 14 — Copiar da legenda
  s = novo('CONTEUDO', 'Ferramenta');
  s.addText('Atalho: copiar da legenda', { placeholder: 'title' });
  await imagem(s, img.copiar, 0.6, 1.5, 7.2, 4.9, 'Símbolo copiado da legenda com Ctrl+C e Ctrl+V');
  ['Clique no símbolo da legenda (1)', 'Ctrl + C, depois Ctrl + V', 'Arraste a cópia (2) e troque o texto'].forEach((t, i) => {
    const y = 1.6 + i * 1.25;
    cartao(s, 8.2, y, 4.5, 1.05);
    selo(s, i + 1, 8.4, y + 0.22, 0.6, C.accent1);
    txt(s, t, { x: 9.2, y, w: 3.35, h: 1.05, fontSize: 16, valign: 'middle' });
  });
  txt(s, 'Para trocar um símbolo: insira o novo, apague o antigo (Delete) e ligue as setas de novo.', { x: 8.2, y: 5.5, w: 4.5, h: 1.0, fontSize: 15, bold: true, color: C.accent2 });
  s.addNotes('Os arquivos AT05 e a Legenda_Simbolos_Fluxograma.drawio trazem a legenda pronta.');

  // 15 — Abertura da Atividade 2
  aberturaAtividade('Ferramenta', { n: 2, titulo: 'Transformar em fluxograma', formato: '20 min · individual · no computador', icone: 'FaProjectDiagram',
    ensinado: ['Trocar caixas pelos símbolos certos no draw.io', 'Manter a ordem e as setas'],
    ferramenta: ['draw.io', 'O diagrama de dois turnos da Aula 1, para converter', 'Legenda dos símbolos; Guia, seção 11'],
    esperado: ['O fluxograma da AT02 salvo em LOG\\Aula02', 'Leituras e saída em paralelogramo; conta em retângulo', 'Todas as setas ligadas'],
    conduzir: 'faça junto a primeira troca (ler o turno A); depois, eles terminam sozinhos.',
    notas: 'Tutorial com as telas do arquivo inicial e da solução: Guia do docente, Atividade 2.' });

  // 16 — AT02
  s = novo('ATIVIDADE', 'Ferramenta');
  s.addText('AT02 — Transformar em fluxograma', { placeholder: 'title' });
  await imagem(s, img.at02, 0.6, 1.45, 4.6, 5.25, 'Diagrama de passos da Aula 1: total de peças de dois turnos', { moldura: false });
  ['Abra AT02_Dois_Turnos_para_converter.drawio.', 'Ler e mostrar: troque por paralelogramos.', 'Calcular: troque por retângulo.', 'Ligue as setas de novo, de Início a Fim.', 'Salve como AT02_dois_turnos_fluxograma.drawio em LOG\\Aula02.'].forEach((t, i) => {
    const y = 1.5 + i * 1.0;
    cartao(s, 5.7, y, 7.0, 0.85);
    selo(s, i + 1, 5.88, y + 0.14, 0.57, C.accent1);
    txt(s, t, { x: 6.65, y, w: 5.9, h: 0.85, fontSize: 16, valign: 'middle' });
  });
  txt(s, 'Dica: copie os símbolos de Legenda_Simbolos_Fluxograma.drawio.', { x: 5.7, y: 6.6, w: 7.0, h: 0.4, fontSize: 14, color: C.accent5 });
  s.addNotes('Solução: Gabaritos/drawio/AT02_Dois_Turnos_solucao.drawio. Pergunte em cada caixa: "esse passo recebe um dado ou faz uma conta?".');

  // 17 — Intervalo
  s = novo('ESCURO', 'Ferramenta');
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Na volta: o mesmo algoritmo, agora em texto.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo não letivo, fora da carga horária.');

  // 18 — Seção pseudocódigo
  pres.addSection({ title: 'Pseudocódigo' });
  s = novo('ESCURO', 'Pseudocódigo');
  s.addText('Pseudocódigo', { placeholder: 'title' });
  s.addText('O mesmo algoritmo, escrito em texto. É o rascunho do programa.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaFileAlt', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('E4 (35 min): 20 min de explicação + 15 min de AT03.');

  // 19 — Fluxograma e pseudocódigo lado a lado
  s = novo('CONTEUDO', 'Pseudocódigo');
  s.addText('Cada forma vira uma linha', { placeholder: 'title' });
  await imagem(s, img.saldo, 0.6, 1.45, 4.6, 5.25, 'Fluxograma do saldo de gols', { moldura: false });
  bloco(s, SALDO, 5.6, 1.6, 7.1, 3.9, 17);
  cartao(s, 5.6, 5.75, 7.1, 0.85, { fill: C.background2, sombra: false });
  txt(s, 'Paralelogramo de ler → leia · retângulo → <- · paralelogramo de mostrar → escreva', { x: 5.85, y: 5.75, w: 6.7, h: 0.85, fontSize: 15, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Aponte forma por forma e a linha correspondente. Arquivo: Atividades/pseudocodigo/Exemplo_saldo_de_gols.txt.');

  // 20 — Os comandos
  s = novo('CONTEUDO', 'Pseudocódigo');
  s.addText('Os comandos de hoje', { placeholder: 'title' });
  [['leia', 'Recebe um dado e guarda com um nome', 'leia gols_marcados', 'Paralelogramo'], ['<-', 'Faz a conta e guarda o resultado (lê-se “recebe”)', 'saldo <- gols_marcados - gols_sofridos', 'Retângulo'], ['escreva', 'Mostra um resultado', 'escreva saldo', 'Paralelogramo'], ['inicio/fim', 'Começo e fim do algoritmo', 'inicio ... fim', 'Oval']].forEach((c, i) => {
    const y = 1.5 + i * 1.08;
    cartao(s, 0.6, y, 12.1, 0.92);
    txt(s, c[0], { x: 0.85, y, w: 1.7, h: 0.92, fontFace: 'Courier New', fontSize: c[0].length > 7 ? 16 : 20, bold: true, color: C.accent2, valign: 'middle' });
    txt(s, c[1], { x: 2.6, y, w: 4.3, h: 0.92, fontSize: 15, valign: 'middle' });
    txt(s, c[2], { x: 7.0, y, w: 3.9, h: 0.92, fontFace: 'Courier New', fontSize: 13, color: C.text2, valign: 'middle' });
    txt(s, c[3], { x: 10.9, y, w: 1.7, h: 0.92, fontSize: 13, bold: true, color: C.accent5, valign: 'middle', align: 'right' });
  });
  [['Sem espaço: use _', 'gols_marcados'], ['Sem acento e sem ç', 'pecas_boas'], ['Nome que diz o que é', 'pecas_refugadas, não x']].forEach((r, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 5.95, 3.85, 0.85, { fill: C.background2, sombra: false });
    txt(s, [{ text: r[0] + ': ', options: { bold: true, color: C.text2 } }, { text: r[1], options: { fontFace: 'Courier New' } }], { x: x + 0.2, y: 5.95, w: 3.5, h: 0.85, fontSize: 14, valign: 'middle' });
  });
  s.addNotes('Esses nomes são o começo das variáveis, estudadas a fundo na Aula 4. Linha com // é comentário.');

  // 21 — No Bloco de Notas
  s = novo('CONTEUDO', 'Pseudocódigo');
  s.addText('Escrevendo no Bloco de Notas', { placeholder: 'title' });
  ['Iniciar, digite Bloco de Notas, Enter', 'Escreva uma linha por símbolo do fluxograma', 'Use 4 espaços de recuo entre inicio e fim', 'Arquivo > Salvar como > pasta LOG\\Aula02 > nome.txt'].forEach((t, i) => {
    const y = 1.55 + i * 1.12;
    cartao(s, 0.6, y, 5.4, 0.95);
    selo(s, i + 1, 0.8, y + 0.17, 0.6, C.accent1);
    txt(s, t, { x: 1.6, y, w: 4.25, h: 0.95, fontSize: 15.5, valign: 'middle' });
  });
  bloco(s, DOIS, 6.4, 1.55, 6.3, 3.9, 15);
  txt(s, 'Exemplo pronto: Atividades/pseudocodigo/Exemplo_total_dois_turnos.txt', { x: 6.4, y: 5.6, w: 6.3, h: 0.5, fontSize: 14, color: C.accent5 });
  s.addNotes('Mostre ao vivo: abrir o Bloco de Notas, abrir o exemplo (Arquivo > Abrir), salvar com outro nome na pasta da aula.');

  // 22 — Abertura da Atividade 3
  aberturaAtividade('Pseudocódigo', { n: 3, titulo: 'Pontuação no videogame', formato: '15 min · individual · no Bloco de Notas', icone: 'FaFileAlt',
    ensinado: ['Passar do fluxograma para o pseudocódigo', 'Uma linha por símbolo, na mesma ordem'],
    ferramenta: ['Bloco de Notas', 'O fluxograma da pontuação (próximo slide)', 'O exemplo do saldo de gols, como modelo'],
    esperado: ['AT03_pontuacao.txt salvo em LOG\\Aula02', 'Dois leia, uma conta com <- e um escreva', 'Teste: 1.500 + 2.300'],
    conduzir: 'deixe o exemplo do saldo de gols aberto no projetor; no fim, um aluno lê o seu em voz alta.',
    notas: 'Solução: Gabaritos/pseudocodigo/AT03_pontuacao_videogame_solucao.txt.' });

  // 23 — AT03
  s = novo('ATIVIDADE', 'Pseudocódigo');
  s.addText('AT03 — Pontuação no videogame', { placeholder: 'title' });
  await imagem(s, img.pontos, 0.6, 1.45, 4.8, 5.25, 'Fluxograma da pontuação no videogame: ler pontos da fase 1, ler pontos da fase 2, calcular total, mostrar total', { moldura: false });
  ['Abra o Bloco de Notas.', 'Escreva o pseudocódigo deste fluxograma.', 'Teste: fase 1 = 1.500 e fase 2 = 2.300.', 'Salve como AT03_pontuacao.txt em LOG\\Aula02.'].forEach((t, i) => {
    const y = 1.55 + i * 1.12;
    cartao(s, 5.9, y, 6.8, 0.95);
    selo(s, i + 1, 6.08, y + 0.17, 0.6, C.accent1);
    txt(s, t, { x: 6.9, y, w: 5.65, h: 0.95, fontSize: 17, valign: 'middle' });
  });
  s.addNotes('Resposta: leia pontos_fase1; leia pontos_fase2; total <- pontos_fase1 + pontos_fase2; escreva total. Teste: 3.800.');

  // 24 — Abertura da Atividade 4
  pres.addSection({ title: 'Desafio' });
  aberturaAtividade('Desafio', { n: 4, titulo: 'Caça aos erros', formato: '20 min · em dupla · imagem impressa', icone: 'FaBug',
    ensinado: ['Reconhecer erros de símbolo, de ordem e de conexão', 'Corrigir um fluxograma'],
    ferramenta: ['O fluxograma da inspeção (impresso ou projetado)', 'Opcional: o arquivo no draw.io'],
    esperado: ['Encontrar pelo menos 2 dos 3 erros', 'Explicar como fica certo'],
    conduzir: 'avise que há exatamente 3 erros: um símbolo, uma ordem e uma seta; 15 min em dupla, 5 min de correção.',
    notas: 'Erros: (1) Ler a espessura em retângulo; (2) Mostrar antes de Calcular; (3) falta a seta entre Ler o código e Ler a espessura.' });

  // 25 — AT04
  s = novo('ATIVIDADE', 'Desafio');
  s.addText('AT04 — Caça aos erros: inspeção da primeira peça', { placeholder: 'title' });
  await imagem(s, img.at04, 0.6, 1.45, 4.8, 5.25, 'Fluxograma da inspeção da primeira peça, com três erros', { moldura: false });
  cartao(s, 5.9, 1.55, 6.8, 1.9);
  txt(s, 'O inspetor mede a espessura da primeira peça de cada lote e compara com o padrão de 2,0 mm. Um colega novo desenhou este fluxograma e errou três coisas.', { x: 6.2, y: 1.55, w: 6.3, h: 1.9, fontSize: 16, valign: 'middle' });
  [['FaShapes', 'Um símbolo errado'], ['FaSortNumericDown', 'Dois passos fora de ordem'], ['FaArrowDown', 'Uma seta faltando']].forEach((e, i) => {
    const y = 3.7 + i * 0.95;
    circuloIcone(s, e[0], 5.95, y, 0.7, C.accent4);
    txt(s, e[1], { x: 6.85, y, w: 5.8, h: 0.7, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  });
  s.addNotes('Correção: um erro por dupla. Teste do fluxograma corrigido: 2,3 − 2,0 = 0,3 mm.');

  // 26 — Abertura da Atividade 5
  aberturaAtividade('Desafio', { n: 5, titulo: 'Fechamento do turno', formato: '35 min · individual · no computador', icone: 'FaProjectDiagram',
    ensinado: ['Representar um problema da fábrica em fluxograma', 'Escrever o pseudocódigo correspondente', 'Testar com os números da ficha'],
    ferramenta: ['draw.io: AT05_Fechamento_inicio.drawio (com a legenda)', 'Bloco de Notas', 'Ficha do turno A'],
    esperado: ['Fluxograma (.drawio) e pseudocódigo (.txt) salvos em LOG\\Aula02', 'Símbolos e setas certos; leituras antes das contas', 'O teste com a ficha certo'],
    conduzir: 'AT07 (símbolos prontos e pseudocódigo com lacunas) para quem precisa de apoio; AT06 (as quatro contas) para quem termina antes.',
    notas: 'Tutorial com as telas: Guia do docente, Atividade 5.' });

  // 27 — AT05
  s = novo('ATIVIDADE', 'Desafio');
  s.addText('AT05 — Desafio: fechamento do turno, versão 1', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.3, 4.65, { fill: C.text2, sombra: false });
  circuloIcone(s, 'FaLaptopCode', 0.9, 1.85, 0.9, C.accent2);
  txt(s, '35 min · draw.io + Bloco de Notas', { x: 2.0, y: 1.95, w: 3.8, h: 0.7, fontSize: 15, bold: true, color: 'F6A65B', valign: 'middle' });
  txt(s, 'O supervisor quer o fechamento do turno no padrão da empresa: fluxograma e pseudocódigo das peças boas e do percentual de refugo. Isso vira programa nas Aulas 3 e 4.', { x: 0.9, y: 3.0, w: 4.7, h: 3.0, fontSize: 18, color: C.background1 });
  ['Abra AT05_Fechamento_inicio.drawio e monte o fluxograma (regras na ficha).', 'Salve como AT05_fechamento_fluxograma.drawio.', 'No Bloco de Notas, escreva o pseudocódigo. Salve como AT05_fechamento.txt.', 'Teste com a ficha do turno A e anote no caderno.'].forEach((e, i) => {
    const y = 1.55 + i * 1.18;
    cartao(s, 6.3, y, 6.4, 1.0);
    selo(s, i + 1, 6.5, y + 0.18, 0.64, C.accent1);
    txt(s, e, { x: 7.35, y, w: 5.2, h: 1.0, fontSize: 15.5, valign: 'middle' });
  });
  chip(s, 'Precisa de apoio? AT07', 6.3, 6.3, 3.1, C.accent5);
  chip(s, 'Terminou? AT06', 9.6, 6.3, 3.1, C.accent3);
  s.addNotes('Não diga as contas. Resultado: 900 − 27 = 873 peças boas; 27 ÷ 900 × 100 = 3 % de refugo. AT06: 7,25 h; 120,41 peças/h; 90,94 % da meta.');

  // 28 — Critérios
  s = novo('CONTEUDO', 'Desafio');
  s.addText('Como o desafio será conferido', { placeholder: 'title' });
  [['C1', 'Símbolos certos: oval, paralelogramo para ler e mostrar, retângulo para calcular', 'LOG-CB04'], ['C2', 'Todas as formas ligadas por setas, de Início a Fim, sem forma solta', 'LOG-CB04'], ['C3', 'Leituras antes das contas; cada conta antes de mostrar o seu resultado', 'LOG-CB01'], ['C4', 'Pseudocódigo com os mesmos passos e a mesma ordem; teste certo', 'LOG-CB01']].forEach((c, i) => {
    const y = 1.55 + i * 1.1;
    cartao(s, 0.6, y, 12.1, 0.9);
    circuloIcone(s, 'FaCheck', 0.85, y + 0.14, 0.62, C.accent3);
    txt(s, c[0], { x: 1.7, y, w: 0.8, h: 0.9, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[1], { x: 2.5, y, w: 8.4, h: 0.9, fontSize: 17, valign: 'middle' });
    txt(s, c[2], { x: 10.9, y, w: 1.6, h: 0.9, fontSize: 13, color: C.accent5, valign: 'middle', align: 'right' });
  });
  txt(s, 'Avaliação formativa: não vale nota hoje. Você recebe feedback para revisar antes de programar, na Aula 3.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 16, bold: true, color: C.accent2 });
  s.addNotes('Lista de verificação: Avaliacao/Criterios_e_Instrumentos_Aula_002.md. Na AT07, o C1 não se aplica.');

  // 29 — Conferir juntos
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Vamos conferir juntos', { placeholder: 'title' });
  const conf = [['Linha do pseudocódigo', 'Valor'], ['', ''], ['', ''], ['', ''], ['', ''], ['', ''], ['', '']];
  s.addTable(conf.map((l, i) => l.map((c) => ({ text: c, options: { bold: i === 0, color: i === 0 ? 'FFFFFF' : '1B2430', fill: { color: i === 0 ? '0B4F9C' : (i % 2 ? 'FFFFFF' : 'F5F8FC') } } }))),
    { x: 0.6, y: 1.55, w: 8.0, colW: [6.0, 2.0], fontSize: 16, fontFace: 'Calibri', border: { type: 'solid', pt: 0.75, color: 'D0D5DD' }, rowH: 0.6 });
  cartao(s, 9.0, 1.55, 3.7, 3.4, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaSearch', 9.3, 1.8, 0.8, C.accent2);
  txt(s, 'Confira', { x: 10.3, y: 1.8, w: 2.2, h: 0.8, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Cada forma do seu fluxograma tem a sua linha? Os símbolos estão certos?', { x: 9.3, y: 2.8, w: 3.2, h: 2.0, fontSize: 16 });
  s.addNotes('Abra Gabaritos/drawio/AT05_Fechamento_solucao.drawio e Gabaritos/pseudocodigo/AT05_fechamento_solucao.txt no projetor. Preencha com a turma: 900; 27; 873; 3; mostrar 873; mostrar 3 %.');

  // 30 — Semáforo
  s = novo('ATIVIDADE', 'Fechamento');
  s.addText('Autoavaliação: como você está?', { placeholder: 'title' });
  [['Sei sozinho', C.accent3], ['Sei com ajuda', C.accent6], ['Ainda não sei', C.accent4]].forEach((c, j) => {
    txt(s, c[0], { x: 7.75 + j * 1.7, y: 1.45, w: 1.6, h: 0.5, fontSize: 14, bold: true, align: 'center', color: C.text2 });
  });
  ['Escolher o símbolo certo para cada passo', 'Desenhar um fluxograma no draw.io', 'Escrever pseudocódigo com leia, <- e escreva', 'Passar do fluxograma para o pseudocódigo'].forEach((o, i) => {
    const y = 2.05 + i * 1.0;
    cartao(s, 0.6, y, 12.1, 0.85);
    txt(s, o, { x: 0.9, y, w: 6.6, h: 0.85, fontSize: 18, valign: 'middle' });
    [C.accent3, C.accent6, C.accent4].forEach((cor, j) => {
      s.addShape(pres.shapes.OVAL, { x: 8.3 + j * 1.7, y: y + 0.17, w: 0.5, h: 0.5, fill: { color: cor }, line: { type: 'none' }, objectName: 'Semáforo' });
    });
  });
  txt(s, 'Levante a mão na cor que representa você em cada item.', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 15, color: C.accent5 });
  s.addNotes('Conte as mãos por cor e anote. Item com mais de 5 vermelhos é retomado no início da Aula 3.');

  // 31 — Próxima aula
  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: o primeiro programa em C#', { placeholder: 'title' });
  s.addText('O pseudocódigo começa a virar código no Visual Studio. Guarde os arquivos de hoje em LOG\\Aula02.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCode', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Primeiro a solução, depois o código: hoje você escreveu o rascunho do seu primeiro programa.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('Recolha os arquivos da AT05/AT07. O feedback escrito será entregue no início da Aula 3.');

  await pres.writeFile({ fileName: SAIDA });
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
