// Gera a apresentação da Aula 1 de LOG (LOG-A001), v0.2 simplificada: Aula_001/Apresentacao.pptx
// Uso: node slides_log_a001.js
// Empresa e dados fictícios (Metalúrgica Horizonte). Valores de sa1_dados.py. Telas do draw.io: capturas_drawio.py.
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const SKILL = process.env.PPTX_SKILL || '';
const AULA = path.resolve(__dirname, '../Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_001');
const SAIDA = path.join(AULA, 'Apresentacao.pptx');
const BUILD = path.join(__dirname, 'build', 'a001');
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
pres.title = 'LOG — Aula 1: Algoritmos, do dia a dia à fábrica';
pres.author = 'Equipe de planejamento — Técnico em Desenvolvimento de Sistemas';
pres.subject = 'Lógica de Programação e Algoritmos — LOG-A001';
const C = pres.SchemeColor;

// ---------- layouts ----------
const RODAPE = 'LOG · Aula 1 — Algoritmos: do dia a dia à fábrica · Metalúrgica Horizonte é uma empresa fictícia';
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
    'FaRunning', 'FaListOl', 'FaFolderOpen'];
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
async function montar() {
  await carregarIcones();
  const img = {
    tela: path.join(FERR, 'drawio_01_tela_inicial.png'),
    inserir: await recorte(path.join(FERR, 'drawio_02_inserir_caixa.png'), 'inserir.png', 0, 56, 720, 450),
    seta: await recorte(path.join(FERR, 'drawio_04_seta_proximo_passo.png'), 'seta.png', 440, 270, 330, 270),
    etapa: await recorte(path.join(FERR, 'drawio_05_escolher_etapa.png'), 'etapa.png', 430, 380, 500, 330),
    ligados: await recorte(path.join(FERR, 'drawio_06_dois_passos_ligados.png'), 'ligados.png', 470, 330, 270, 330),
    salvar: await recorte(path.join(FERR, 'drawio_08_salvar_como.png'), 'salvar.png', 330, 125, 620, 545),
    cafe: path.join(AULA, 'img', 'at03_fazer_cafe_embaralhado.png'),
    dois: path.join(BUILD, 'exemplo_total_de_dois_turnos_slide.png'), // gerada por capturas_drawio.py variantes
    penalti: path.join(BUILD, 'exemplo_cobrar_penalti_slide.png'),
    game: path.join(BUILD, 'exemplo_comecar_partida_videogame_slide.png'),
    abrir: await recorte(path.join(FERR, 'drawio_10_abrir_de.png'), 'abrir.png', 0, 40, 530, 305),
    escovar: path.join(AULA, 'img', 'exemplo_escovar_os_dentes.png'),
  };

  // 1 — Capa
  pres.addSection({ title: 'Abertura' });
  let s = novo('ESCURO', 'Abertura');
  txt(s, 'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS · AULA 1', { x: 0.8, y: 1.55, w: 8.5, h: 0.4, fontSize: 14, bold: true, color: 'F6A65B', charSpacing: 2 });
  s.addText('Algoritmos: do dia a dia à fábrica', { placeholder: 'title' });
  s.addText('Acolhimento, diagnóstico e o seu primeiro algoritmo desenhado no draw.io', { placeholder: 'subtitulo' });
  txt(s, 'Técnico em Desenvolvimento de Sistemas · SENAI · SA1 — Fechamento do turno na linha de estampagem',
    { x: 0.8, y: 6.55, w: 9, h: 0.35, fontSize: 12, color: 'CFE0F5' });
  ['O que é algoritmo', 'A ordem importa', 'Instrução precisa'].forEach((t, i) => {
    const y = 1.6 + i * 1.55;
    selo(s, i + 1, 10.1, y, 1.0, i === 2 ? C.accent2 : C.accent1);
    txt(s, t, { x: 11.25, y, w: 1.9, h: 1.0, fontSize: 15, color: 'CFE0F5', valign: 'middle' });
  });
  s.addNotes('Projete esta capa enquanto os alunos chegam. Fala de abertura sugerida: "Toda fábrica funciona com instruções. A partir de hoje, vocês vão aprender a escrever instruções tão bem que até um computador consegue seguir." Hoje são só três ideias, as dos números à direita, e uma ferramenta: o draw.io.');

  // 2 — Agenda
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossa aula de hoje', { placeholder: 'title' });
  const blocos = [
    ['Chegada', '40 min', 'Apresentação, combinados e uma avaliação rápida, sem nota', C.accent1, 'FaUsers'],
    ['Algoritmos', '55 min', 'Exemplos do dia a dia, o professor-robô e a dinâmica em dupla', C.accent1, 'FaLightbulb'],
    ['A ferramenta', '25 min', 'Primeiro diagrama no draw.io', C.accent3, 'FaProjectDiagram'],
    ['A fábrica', '105 min', 'O setup da prensa e o desafio das peças boas', C.accent2, 'FaIndustry'],
  ];
  blocos.forEach((b, i) => {
    const x = 0.6 + i * 3.1;
    cartao(s, x, 1.65, 2.85, 3.75);
    circuloIcone(s, b[4], x + 0.3, 1.95, 0.85, b[3]);
    txt(s, b[1], { x: x + 1.3, y: 2.05, w: 1.5, h: 0.6, fontSize: 24, bold: true, color: b[3] });
    txt(s, b[0], { x: x + 0.3, y: 3.0, w: 2.3, h: 0.85, fontSize: 19, bold: true, color: C.text2 });
    txt(s, b[2], { x: x + 0.3, y: 3.95, w: 2.3, h: 1.3, fontSize: 15 });
  });
  chip(s, 'Intervalo de 15 min depois da ferramenta (não conta na carga horária)', 2.9, 5.7, 7.5, C.accent5);
  txt(s, 'Total: 225 minutos de aula', { x: 0.6, y: 6.3, w: 6, h: 0.35, fontSize: 14, color: C.accent5 });
  s.addNotes('Mostre a agenda e combine o horário do intervalo (escreva no quadro). Blocos: E1-E2 (40 min), E3-E4 (55 min), E5 (25 min), intervalo, E6-E9 (105 min).');

  // 3 — Sequência das atividades
  s = novo('CONTEUDO', 'Abertura');
  s.addText('As cinco atividades de hoje', { placeholder: 'title' });
  const seq = [
    ['Preciso ou ambíguo?', 'Caderno', '5 min', 'FaPencilAlt', C.accent1],
    ['Só faço o que está escrito', 'Papel, em dupla', '25 min', 'FaPencilAlt', C.accent1],
    ['O café da equipe', 'draw.io', '15 min', 'FaProjectDiagram', C.accent3],
    ['Setup da prensa', 'Folha', '25 min', 'FaClipboardList', C.accent1],
    ['Peças boas', 'draw.io', '30 min', 'FaProjectDiagram', C.accent3],
  ];
  seq.forEach((a, i) => {
    const x = 0.6 + i * 2.45;
    cartao(s, x, 1.6, 2.3, 3.6, { line: a[1] === 'draw.io' ? C.accent3 : undefined });
    selo(s, i + 1, x + 0.2, 1.8, 0.7, i === 4 ? C.accent2 : C.accent1);
    txt(s, 'Atividade ' + (i + 1), { x: x + 1.0, y: 1.8, w: 1.25, h: 0.7, fontSize: 13, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, a[0], { x: x + 0.2, y: 2.7, w: 1.95, h: 1.0, fontSize: 17, bold: true, color: C.text2 });
    circuloIcone(s, a[3], x + 0.2, 3.85, 0.55, a[4]);
    txt(s, a[1], { x: x + 0.85, y: 3.85, w: 1.35, h: 0.55, fontSize: 14, bold: true, color: a[4], valign: 'middle' });
    txt(s, a[2], { x: x + 0.2, y: 4.6, w: 1.9, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  cartao(s, 0.6, 5.5, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Cada atividade começa com um slide que diz: ', options: {} }, { text: 'o que vai ser ensinado', options: { bold: true, color: C.accent1 } }, { text: ' · ' }, { text: 'a ferramenta', options: { bold: true, color: C.accent3 } }, { text: ' · ' }, { text: 'o que esperamos de você', options: { bold: true, color: C.accent2 } }, { text: '.' }],
    { x: 0.9, y: 5.5, w: 11.6, h: 0.95, fontSize: 17, valign: 'middle' });
  s.addNotes('Mostre a sequência didática: duas atividades no papel para aprender a pensar em passos, depois a ferramenta (draw.io) para desenhar, primeiro no dia a dia (café) e depois na fábrica (peças boas). Antes de cada atividade, leia com a turma o slide de abertura.');

  // 3 — Objetivo da UC
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Para que serve esta unidade curricular?', { placeholder: 'title' });
  cartao(s, 0.6, 1.6, 7.4, 3.9, { fill: C.background2, sombra: false });
  txt(s, [
    { text: '“', options: { fontSize: 60, bold: true, color: C.accent2, breakLine: true } },
    { text: 'Proporcionar capacidades básicas e socioemocionais que permitem desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas.', options: { fontSize: 21, color: C.text2, italic: true, breakLine: true } },
    { text: 'Objetivo da UC — Plano de Curso, p. 29', options: { fontSize: 13, color: C.accent5 } },
  ], { x: 0.95, y: 1.65, w: 6.8, h: 3.7, paraSpaceAfter: 8 });
  [['75 h', 'de carga horária'], ['20', 'encontros de 225 min'], ['4', 'situações de aprendizagem']].forEach((k, i) => {
    const y = 1.6 + i * 1.32;
    txt(s, k[0], { x: 8.6, y, w: 1.9, h: 1.0, fontSize: 44, bold: true, color: C.accent1, valign: 'middle' });
    txt(s, k[1], { x: 10.5, y, w: 2.3, h: 1.0, fontSize: 16, color: C.text1, valign: 'middle' });
  });
  txt(s, 'Módulo Básico · 1º semestre · Laboratório com um computador por aluno', { x: 0.6, y: 5.85, w: 12, h: 0.4, fontSize: 15, color: C.accent5 });
  s.addNotes('Leia o objetivo da UC (Plano de Curso, p. 29). Destaque "algoritmos" e "lógica de programação": é o que começa hoje.');

  // 4 — As 4 SAs
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Quatro desafios da Metalúrgica Horizonte', { placeholder: 'title' });
  const sas = [
    ['SA1', 'Fechamento do turno na linha de estampagem', 'Situação-problema', '15 h · Aulas 1 a 4', C.accent2],
    ['SA2', 'Alerta de condição da prensa P-07', 'Situação-problema', '15 h · Aulas 5 a 8', C.accent1],
    ['SA3', 'Monitor de turno', 'Projeto', '30 h · Aulas 9 a 16', C.accent1],
    ['SA4', 'A semana perdida da equipe de manutenção', 'Estudo de caso', '15 h · Aulas 17 a 20', C.accent1],
  ];
  sas.forEach((a, i) => {
    const x = 0.6 + i * 3.1;
    cartao(s, x, 1.75, 2.85, 3.9, { line: i === 0 ? C.accent2 : undefined });
    txt(s, a[0], { x: x + 0.3, y: 1.95, w: 2.2, h: 0.6, fontSize: 28, bold: true, color: a[4] });
    txt(s, a[1], { x: x + 0.3, y: 2.65, w: 2.3, h: 1.4, fontSize: 18, bold: true, color: C.text2 });
    txt(s, a[2], { x: x + 0.3, y: 4.15, w: 2.3, h: 0.4, fontSize: 15, color: C.text1 });
    txt(s, a[3], { x: x + 0.3, y: 4.6, w: 2.3, h: 0.4, fontSize: 15, color: C.accent5 });
  });
  chip(s, 'Você está aqui', 0.85, 5.85, 2.35, C.accent2);
  txt(s, 'Uma empresa, quatro problemas de TI industrial (empresa fictícia).', { x: 3.6, y: 5.88, w: 9, h: 0.4, fontSize: 15, color: C.accent5 });
  s.addNotes('Cada SA é um problema da mesma empresa. A SA1 começa hoje e termina na Aula 4 com um programa em C#. Horas e estratégias conforme o plano de ensino aprovado.');

  // 5 — Avaliação
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Como você será avaliado', { placeholder: 'title' });
  txt(s, 'Peso de cada SA na avaliação da UC', { x: 0.6, y: 1.5, w: 8, h: 0.4, fontSize: 16, bold: true, color: C.text2 });
  const pesos = [['SA1', 20, C.accent2], ['SA2', 20, C.accent1], ['SA3', 40, C.text2], ['SA4', 20, C.accent5]];
  let px = 0.6;
  pesos.forEach((p) => {
    const w = 12.1 * p[1] / 100;
    s.addShape(pres.shapes.RECTANGLE, { x: px, y: 2.0, w: w - 0.05, h: 0.75, fill: { color: p[2] }, line: { type: 'none' }, objectName: `Peso ${p[0]}` });
    txt(s, `${p[0]} · ${p[1]} %`, { x: px, y: 2.0, w: w - 0.05, h: 0.75, align: 'center', valign: 'middle', fontSize: 16, bold: true, color: C.background1 });
    px += w;
  });
  [['FaSearch', 'Diagnóstica', 'Hoje. Não vale nota: serve para planejar as aulas.', C.accent5],
    ['FaClipboardCheck', 'Formativa', 'Em todas as aulas, com feedback para você melhorar.', C.accent1],
    ['FaFlagCheckered', 'Somativa', 'No fim de cada SA: Aulas 4, 8, 16 e 20.', C.accent2]].forEach((t, i) => {
    const x = 0.6 + i * 4.1;
    circuloIcone(s, t[0], x, 3.35, 0.8, t[3]);
    txt(s, t[1], { x: x + 1.0, y: 3.35, w: 2.9, h: 0.45, fontSize: 19, bold: true, color: C.text2 });
    txt(s, t[2], { x: x + 1.0, y: 3.85, w: 2.9, h: 1.0, fontSize: 15 });
  });
  cartao(s, 0.6, 5.3, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Recuperação: ', options: { bold: true, color: C.accent3 } },
    { text: 'contínua durante as aulas e paralela no fim de cada SA. Errar faz parte; o importante é aprender com o erro.' }],
  { x: 0.9, y: 5.3, w: 11.6, h: 0.95, fontSize: 16, valign: 'middle' });
  s.addNotes('Pesos 20/20/40/20 aprovados no plano de ensino. A conversão em menção segue o Regimento da unidade. Reforce que hoje nada vale nota.');

  // 6 — Combinados
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Nossos combinados', { placeholder: 'title' });
  [['FaClock', 'Horário', 'Começamos e voltamos do intervalo no horário combinado.'],
    ['FaFolderOpen', 'Pasta LOG\\AulaNN', 'Todo trabalho salvo na pasta da aula. Hoje: LOG\\Aula01.'],
    ['FaMobileAlt', 'Celular', 'Só quando o docente liberar (ex.: calculadora).'],
    ['FaHandsHelping', 'Ajuda', 'Ajude o colega a pensar, sem fazer por ele.'],
    ['FaQuestion', 'Perguntas', 'Perguntar é parte do trabalho de quem desenvolve.']].forEach((c, i) => {
    const x = 0.6 + i * 2.48;
    circuloIcone(s, c[0], x + 0.6, 1.8, 1.0, i === 1 ? C.accent2 : C.accent1);
    txt(s, c[1], { x, y: 3.0, w: 2.2, h: 0.5, fontSize: 18, bold: true, color: C.text2, align: 'center' });
    txt(s, c[2], { x, y: 3.55, w: 2.2, h: 1.6, fontSize: 15, align: 'center' });
  });
  cartao(s, 0.6, 5.45, 12.1, 0.85, { fill: C.background2, sombra: false });
  txt(s, 'Agora: crie a pasta LOG e, dentro dela, a pasta Aula01 no seu computador.', { x: 0.9, y: 5.45, w: 11.5, h: 0.85, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Combine as regras com a turma. A pasta LOG\\Aula01 vai ser usada o dia todo para salvar os arquivos do draw.io. Organização da pasta é um primeiro passo da autogestão (LOG-CS01), avaliada na Aula 4.');

  // 7 — Onde vamos chegar
  s = novo('CONTEUDO', 'Abertura');
  s.addText('Onde vamos chegar até a Aula 4', { placeholder: 'title' });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 1.55, w: 7.6, h: 4.7, rectRadius: 0.1, fill: { color: '1B2430' }, line: { type: 'none' }, objectName: 'Console' });
  const linhas = [
    ['=== Metalúrgica Horizonte · Fechamento do turno ===', 'FFFFFF'],
    ['Peças produzidas: 800', '9CDCFE'], ['Peças refugadas: 16', '9CDCFE'], ['Minutos de parada: 30', '9CDCFE'], [' ', 'FFFFFF'],
    ['Produção líquida ........ 784 peças', 'B5E8B5'], ['Refugo .................. 2,0 %', 'B5E8B5'],
    ['Produção por hora efetiva 104,5 peças/h', 'B5E8B5'], ['Atingimento da meta ..... 81,7 %', 'B5E8B5'],
  ];
  s.addText(linhas.map((l, i) => ({ text: l[0], options: { color: l[1], breakLine: i < linhas.length - 1 } })),
    { x: 0.9, y: 1.8, w: 7.1, h: 4.2, fontFace: 'Courier New', fontSize: 15, valign: 'top', margin: 0, isTextBox: true, paraSpaceAfter: 4 });
  txt(s, 'Um programa que faz as contas do líder do turno', { x: 8.6, y: 1.6, w: 4.2, h: 0.9, fontSize: 20, bold: true, color: C.text2 });
  txt(s, [
    { text: 'Hoje: o primeiro algoritmo, no draw.io', options: { bullet: true, breakLine: true } },
    { text: 'Aula 2: o fluxograma', options: { bullet: true, breakLine: true } },
    { text: 'Aula 3: o primeiro programa em C#', options: { bullet: true, breakLine: true } },
    { text: 'Aula 4: o programa completo e testado', options: { bullet: true } },
  ], { x: 8.6, y: 2.65, w: 4.2, h: 2.4, fontSize: 17, paraSpaceAfter: 10 });
  txt(s, 'Quem vai escrever este programa? Você, passo a passo.', { x: 8.6, y: 5.3, w: 4.2, h: 0.9, fontSize: 18, bold: true, color: C.accent2 });
  s.addNotes('No máximo 3 minutos. Execute Material_do_Docente/Demonstracao_FechamentoTurno (dotnet run) com o turno de demonstração: 800, 16 e 30. NÃO use o turno A (900, 27): é o número do desafio de hoje. Mostre só a execução, NÃO o código. Diga: "não precisa entender as contas agora; até a Aula 4, vocês fazem um igual".');

  // 8 — Diagnóstica
  s = novo('ATIVIDADE', 'Abertura');
  s.addText('Avaliação diagnóstica', { placeholder: 'title' });
  txt(s, [{ text: '20 min', options: { fontSize: 54, bold: true, color: C.accent1, breakLine: true } }, { text: 'sem nota · individual · sem consulta', options: { fontSize: 18, color: C.text1 } }], { x: 0.6, y: 1.6, w: 4.2, h: 2.0 });
  txt(s, '“Não sei” também é uma resposta útil.', { x: 0.6, y: 4.1, w: 4.2, h: 1.0, fontSize: 20, italic: true, color: C.accent2 });
  [['A', 'Sobre você', '3 min · opcional'], ['B', 'Uso do computador', '7 min · inclui uma tarefa prática'], ['C', 'Raciocínio', '10 min · 5 questões curtas']].forEach((p, i) => {
    const y = 1.6 + i * 1.5;
    cartao(s, 5.4, y, 7.3, 1.25);
    selo(s, p[0], 5.65, y + 0.2, 0.85, i === 2 ? C.accent2 : C.accent1);
    txt(s, p[1], { x: 6.8, y: y + 0.18, w: 5.6, h: 0.5, fontSize: 20, bold: true, color: C.text2 });
    txt(s, p[2], { x: 6.8, y: y + 0.68, w: 5.6, h: 0.45, fontSize: 15, color: C.accent5 });
  });
  s.addNotes('Distribua Avaliacao/Avaliacao_Diagnostica.pdf. Avise o tempo aos 10 e aos 17 min. Na Parte B2, anote quem não conseguiu criar a pasta ou o arquivo: essas pessoas vão precisar de ajuda para salvar no draw.io. Registro na planilha só depois da aula.');

  // 9 — Seção
  pres.addSection({ title: 'Algoritmos' });
  s = novo('ESCURO', 'Algoritmos');
  s.addText('O que é um algoritmo?', { placeholder: 'title' });
  s.addText('Exemplos do dia a dia, o professor-robô e a dinâmica em dupla', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaLightbulb', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Transição para E3 e E4 (55 min).');

  // 10a — No seu dia a dia
  s = novo('CONTEUDO', 'Algoritmos');
  s.addText('Você já usa algoritmos no seu dia a dia', { placeholder: 'title' });
  const dia = [
    ['FaUtensils', 'Receita de bolo', 'misturar antes de assar', C.accent1],
    ['FaMapMarkedAlt', 'GPS', '“siga 300 m, vire à direita”', C.accent1],
    ['FaHome', 'Manual de um móvel', 'montar a base antes da porta', C.accent1],
    ['FaFutbol', 'Cobrar um pênalti', 'esperar o apito antes de correr para a bola', C.accent3],
    ['FaGamepad', 'Começar uma partida no videogame', 'escolher o modo e o time antes de jogar', C.accent3],
    ['FaRunning', 'Treino', 'aquecer antes de correr e alongar no fim', C.accent3],
  ];
  dia.forEach((d, i) => {
    const col = i % 3, lin = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.6 + lin * 2.25;
    cartao(s, x, y, 3.85, 2.0);
    circuloIcone(s, d[0], x + 0.3, y + 0.3, 0.85, d[3]);
    txt(s, d[1], { x: x + 1.35, y: y + 0.25, w: 2.35, h: 0.95, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, d[2], { x: x + 0.3, y: y + 1.25, w: 3.3, h: 0.65, fontSize: 15 });
  });
  txt(s, 'Tudo isso são algoritmos: passos, em ordem, para fazer alguma coisa.', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 18, bold: true, color: C.text2 });
  s.addNotes('Pergunte antes de mostrar: "o que vocês fizeram hoje, passo a passo, antes de chegar aqui?". Pergunte quem joga bola ou videogame e peça um passo a passo falado: como bater um pênalti, como começar uma partida. Mostre que eles já seguem algoritmos sem perceber.');

  // 10b — Na fábrica
  s = novo('CONTEUDO', 'Algoritmos');
  s.addText('Na fábrica também', { placeholder: 'title' });
  [['FaClipboardList', 'Instrução de trabalho', 'como inspecionar uma peça, passo a passo'], ['FaTools', 'Roteiro de manutenção', 'o que conferir na máquina, em que ordem'], ['FaIndustry', 'Troca de ferramenta da prensa', 'desligar e bloquear antes de mexer']].forEach((f, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.7, 3.85, 3.4);
    circuloIcone(s, f[0], x + 0.3, 1.95, 1.0, C.accent2);
    txt(s, f[1], { x: x + 0.3, y: 3.15, w: 3.3, h: 0.8, fontSize: 20, bold: true, color: C.text2 });
    txt(s, f[2], { x: x + 0.3, y: 3.95, w: 3.3, h: 0.9, fontSize: 16 });
  });
  cartao(s, 0.6, 5.4, 12.1, 0.95, { fill: C.background2, sombra: false });
  txt(s, 'Na fábrica, um passo fora de ordem pode estragar uma peça ou machucar alguém.', { x: 0.9, y: 5.4, w: 11.6, h: 0.95, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  s.addNotes('Ligue o dia a dia à indústria: as mesmas regras valem, mas o erro custa mais caro. A troca de ferramenta volta na Atividade 4.');

  // 11 — Professor-robô
  s = novo('ATIVIDADE', 'Algoritmos');
  s.addText('Desafio: o professor-robô', { placeholder: 'title' });
  circuloIcone(s, 'FaRobot', 0.9, 1.9, 2.6, C.accent1);
  txt(s, 'Façam o robô sair da porta, ir até o quadro e escrever OLÁ.', { x: 4.1, y: 1.8, w: 8.6, h: 1.8, fontSize: 32, bold: true, color: C.text2, valign: 'middle' });
  cartao(s, 4.1, 3.9, 8.6, 1.5);
  txt(s, [{ text: 'Regra: ', options: { bold: true, color: C.accent2 } }, { text: 'o robô faz exatamente o que ouvir. Nada a mais, nada a menos. Se a instrução não estiver clara, ele para.' }], { x: 4.4, y: 3.9, w: 8.1, h: 1.5, fontSize: 19, valign: 'middle' });
  txt(s, '10 min · a turma inteira dita as instruções', { x: 4.1, y: 5.7, w: 8.6, h: 0.45, fontSize: 16, color: C.accent5 });
  s.addNotes('Você é o robô. "Ande" sem dizer quantos passos: ande até alguém mandar parar. "Pegue o pincel" sem dizer onde: fique parado. "Escreva" com o pincel tampado: tente escrever sem destampar. Depois de 2 ou 3 tentativas, escreva no quadro as instruções que funcionaram, numeradas. Não use água nem objetos que possam cair nos computadores.');

  // 12 — Definição
  s = novo('CONTEUDO', 'Algoritmos');
  s.addText('Algoritmo', { placeholder: 'title' });
  cartao(s, 0.6, 1.5, 12.1, 1.55, { fill: C.text2, sombra: false });
  txt(s, [{ text: 'Uma sequência de passos, em uma ' }, { text: 'ordem', options: { color: 'F6A65B', bold: true } }, { text: ' definida, para ' }, { text: 'resolver um problema', options: { color: 'F6A65B', bold: true } }, { text: ' ou realizar uma tarefa.' }],
    { x: 0.95, y: 1.5, w: 11.5, h: 1.55, fontSize: 26, color: C.background1, valign: 'middle' });
  txt(s, 'Escovar os dentes fora de ordem:', { x: 0.6, y: 3.4, w: 6, h: 0.45, fontSize: 18, bold: true, color: C.text2 });
  ['Enxaguar a boca com água', 'Escovar os dentes por 2 minutos', 'Colocar pasta na escova', 'Pegar a escova de dentes'].forEach((t, i) => {
    const y = 3.95 + i * 0.6;
    selo(s, i + 1, 0.6, y, 0.45, C.accent4);
    txt(s, t, { x: 1.25, y, w: 5.2, h: 0.45, fontSize: 17, valign: 'middle' });
  });
  cartao(s, 7.0, 3.4, 5.7, 2.7, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaSortNumericDown', 7.3, 3.65, 0.8, C.accent3);
  txt(s, 'A ordem importa', { x: 8.3, y: 3.65, w: 4.2, h: 0.8, fontSize: 21, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Para achar a ordem, pergunte em cada passo: “o que eu preciso ter feito antes deste?”', { x: 7.3, y: 4.6, w: 5.2, h: 1.3, fontSize: 17 });
  s.addNotes('Construa a definição com as palavras que a turma usou no professor-robô. Peça à turma a ordem certa do exemplo: 4, 3, 2, 1. Lembre a troca de ferramenta: desligar e bloquear vêm antes de mexer, por segurança.');

  // 12b — A ordem importa no esporte e no videogame
  s = novo('CONTEUDO', 'Algoritmos');
  s.addText('A ordem importa no esporte e no videogame', { placeholder: 'title' });
  [['FaFutbol', 'Pênalti', ['Correr até a bola', 'Esperar o apito do árbitro'], 'O jogador correu antes do apito: a cobrança não vale.'],
    ['FaGamepad', 'Videogame', ['Apertar o botão para começar', 'Escolher o time'], 'O jogo começa com o time errado, ou nem deixa começar.']].forEach((c, i) => {
    const x = 0.6 + i * 6.2;
    cartao(s, x, 1.55, 5.9, 3.9);
    circuloIcone(s, c[0], x + 0.3, 1.8, 0.85, C.accent3);
    txt(s, c[1], { x: x + 1.35, y: 1.8, w: 4.2, h: 0.85, fontSize: 22, bold: true, color: C.text2, valign: 'middle' });
    txt(s, 'Fora de ordem:', { x: x + 0.3, y: 2.85, w: 5.3, h: 0.4, fontSize: 15, bold: true, color: C.accent5 });
    c[2].forEach((t, k) => {
      selo(s, k + 1, x + 0.3, 3.35 + k * 0.6, 0.45, C.accent4);
      txt(s, t, { x: x + 0.95, y: 3.35 + k * 0.6, w: 4.7, h: 0.45, fontSize: 17, valign: 'middle' });
    });
    txt(s, c[3], { x: x + 0.3, y: 4.6, w: 5.3, h: 0.75, fontSize: 16, bold: true, color: C.accent4 });
  });
  cartao(s, 0.6, 5.75, 12.1, 0.8, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Pergunta para achar a ordem: ', options: { bold: true, color: C.text2 } }, { text: '“o que eu preciso ter feito antes deste passo?”' }], { x: 0.9, y: 5.75, w: 11.6, h: 0.8, fontSize: 19, valign: 'middle' });
  s.addNotes('Pergunte à turma o que acontece em cada caso antes de mostrar a resposta. No futebol, o cobrador espera o apito do árbitro. No videogame, a partida só começa depois de escolher o modo e o time.');

  // 13 — Bom passo
  s = novo('CONTEUDO', 'Algoritmos');
  s.addText('Como escrever um bom passo', { placeholder: 'title' });
  const regras = [['1', 'Um passo, uma ação', '“Ler e calcular” são dois passos.'], ['2', 'Comece com um verbo', 'Pegar, ler, calcular, mostrar.'], ['3', 'Diga quantidades', '“Espere 5 minutos”, e não “espere um pouco”.'], ['4', 'Tenha começo e fim', 'Todo algoritmo vai de Início a Fim.']];
  regras.forEach((r, i) => {
    const col = i % 2, lin = Math.floor(i / 2);
    const x = 0.6 + col * 6.15, y = 1.55 + lin * 1.55;
    cartao(s, x, y, 5.95, 1.35);
    selo(s, r[0], x + 0.25, y + 0.3, 0.75, C.accent1);
    txt(s, r[1], { x: x + 1.25, y: y + 0.12, w: 4.5, h: 0.6, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, r[2], { x: x + 1.25, y: y + 0.7, w: 4.5, h: 0.55, fontSize: 16 });
  });
  [['“Pegue umas chapas.”', '“Pegue 10 chapas do código CH-2,0.”'], ['“Joga bem aí!”', '“Passe a bola para o colega livre à sua direita.”']].forEach((e, i) => {
    const x = 0.6 + i * 6.15;
    cartao(s, x, 4.75, 5.95, 1.6, { fill: C.background2, sombra: false });
    txt(s, [{ text: 'Ambíguo: ', options: { bold: true, color: C.accent4 } }, { text: e[0], options: { breakLine: true } }, { text: 'Preciso: ', options: { bold: true, color: C.accent3 } }, { text: e[1] }],
      { x: x + 0.3, y: 4.75, w: 5.4, h: 1.6, fontSize: 17, valign: 'middle', paraSpaceAfter: 6 });
  });
  s.addNotes('O computador faz exatamente o que está escrito, como o robô. Por isso cada passo precisa ser preciso: só pode ser entendido de um jeito.');

  // Abertura da Atividade 1
  aberturaAtividade('Algoritmos', { n: 1, titulo: 'Preciso ou ambíguo?', formato: '5 min · individual · no caderno', icone: 'FaPencilAlt',
    ensinado: ['A diferença entre instrução precisa e ambígua', 'Por que o computador precisa de precisão'],
    ferramenta: ['Caderno e caneta', 'As 4 instruções do próximo slide'],
    esperado: ['Classificar pelo menos 3 das 4 instruções', 'Reescrever uma ambígua com quantidade e identificação'],
    conduzir: 'leia cada instrução em voz alta; 3 min para marcar P ou A; correção oral de 2 min.',
    notas: 'Leia com a turma os três quadros. Respostas no próximo slide (anotações).' });

  // 14 — AT01
  s = novo('ATIVIDADE', 'Algoritmos');
  s.addText('AT01 — Preciso ou ambíguo?', { placeholder: 'title' });
  txt(s, '5 min · individual · marque P (precisa) ou A (ambígua) no caderno', { x: 0.6, y: 1.45, w: 12.1, h: 0.45, fontSize: 16, color: C.accent5 });
  ['“Pegue umas peças da caixa.”', '“Meça a espessura de 5 peças com o paquímetro.”', '“Espere um pouco antes de ligar a prensa.”', '“Anote na ficha a quantidade de peças refugadas.”'].forEach((t, i) => {
    const y = 2.1 + i * 0.95;
    cartao(s, 0.6, y, 12.1, 0.78);
    selo(s, i + 1, 0.8, y + 0.12, 0.54, C.accent1);
    txt(s, t, { x: 1.6, y, w: 9.5, h: 0.78, fontSize: 19, valign: 'middle' });
    txt(s, 'P   ou   A ?', { x: 10.9, y, w: 1.6, h: 0.78, fontSize: 16, bold: true, color: C.accent5, valign: 'middle', align: 'right' });
  });
  txt(s, 'Depois, reescreva de forma precisa uma das que você marcou com A.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 17, bold: true, color: C.text2 });
  s.addNotes('Respostas (corrija oralmente): 1 A, 2 P, 3 A, 4 P. Reescritas aceitas: "Pegue 10 peças da caixa do lote 23"; "Espere 2 minutos antes de ligar a prensa".');

  // Abertura da Atividade 2
  aberturaAtividade('Algoritmos', { n: 2, titulo: 'Só faço o que está escrito', formato: '25 min · em dupla · papel e lápis', icone: 'FaPencilAlt',
    ensinado: ['Um algoritmo precisa ser completo, preciso e ordenado', 'Quem executa não pode perguntar'],
    ferramenta: ['Figuras A e B, em envelope fechado', 'Folha em branco e lápis', 'Cronômetro projetado'],
    esperado: ['Escrever as instruções só com palavras', 'Apontar uma instrução que causou erro e dizer como ficaria precisa'],
    conduzir: 'rodada 1 (8 min), troca de papéis (8 min), conversa comparando os desenhos (9 min).',
    notas: 'Forme as duplas antes de mostrar o próximo slide. Entregue os envelopes fechados.' });

  // 15 — Dinâmica
  s = novo('ATIVIDADE', 'Algoritmos');
  s.addText('AT02 — Dinâmica: “Só faço o que está escrito”', { placeholder: 'title' });
  ['Em dupla, decidam quem é A e quem é B.', 'A recebe a Figura A e escreve as instruções para desenhá-la, só com palavras.', 'B desenha seguindo exatamente o que está escrito.', 'Troquem os papéis com a Figura B.'].forEach((r, i) => {
    const y = 1.55 + i * 1.12;
    selo(s, i + 1, 0.6, y, 0.75, C.accent1);
    txt(s, r, { x: 1.6, y, w: 6.4, h: 0.85, fontSize: 18, valign: 'middle' });
  });
  cartao(s, 8.5, 1.55, 4.2, 1.5);
  txt(s, [{ text: '8 min + 8 min', options: { fontSize: 30, bold: true, color: C.accent1, breakLine: true } }, { text: 'depois, 9 min de conversa', options: { fontSize: 16 } }], { x: 8.8, y: 1.7, w: 3.7, h: 1.25 });
  cartao(s, 8.5, 3.35, 4.2, 1.45, { fill: 'FDECEA', sombra: false });
  circuloIcone(s, 'FaEyeSlash', 8.75, 3.7, 0.75, C.accent4);
  txt(s, 'Proibido falar, gesticular ou perguntar. O computador também não pergunta.', { x: 9.7, y: 3.35, w: 2.85, h: 1.45, fontSize: 15, bold: true, color: C.accent4, valign: 'middle' });
  s.addNotes('Atividade AT02 (25 min). Entregue as figuras em envelope fechado. Controle o tempo com cronômetro. Na conversa, peça a 3 duplas que mostrem o desenho ao lado da figura.');

  // 16 — O que a dinâmica ensinou
  s = novo('CONTEUDO', 'Algoritmos');
  s.addText('O que a dinâmica ensinou', { placeholder: 'title' });
  txt(s, 'O computador faz exatamente o que está escrito. Três coisas estragam um algoritmo:', { x: 0.6, y: 1.5, w: 12.1, h: 0.6, fontSize: 19 });
  [['FaRandom', 'Ambíguo', '“Desenhe um retângulo.”', 'De que tamanho? Em que posição?'], ['FaPuzzlePiece', 'Faltando', 'A linha de dobra da Figura B ficou de fora.', 'O que é óbvio para quem escreve não é para quem executa.'], ['FaSortNumericDown', 'Fora de ordem', '“Faça um círculo dentro do retângulo.”', '...antes de o retângulo existir.']].forEach((l, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 2.35, 3.85, 3.75);
    circuloIcone(s, l[0], x + 0.3, 2.6, 0.85, C.accent4);
    txt(s, l[1], { x: x + 1.35, y: 2.65, w: 2.3, h: 0.75, fontSize: 22, bold: true, color: C.accent4, valign: 'middle' });
    txt(s, l[2], { x: x + 0.3, y: 3.7, w: 3.3, h: 0.95, fontSize: 16, italic: true, color: C.text2 });
    txt(s, l[3], { x: x + 0.3, y: 4.7, w: 3.3, h: 1.2, fontSize: 15 });
  });
  s.addNotes('Feche a conversa com estas três palavras: ambíguo, faltando, fora de ordem.');

  // 17 — Seção draw.io
  pres.addSection({ title: 'Ferramenta' });
  s = novo('ESCURO', 'Ferramenta');
  s.addText('A ferramenta: draw.io', { placeholder: 'title' });
  s.addText('Desenhe o algoritmo com caixas e setas. Gratuito, em português, no navegador: app.diagrams.net', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaProjectDiagram', 10.2, 2.4, 2.0, C.accent3);
  s.addNotes('E5 (25 min): 10 min de demonstração + 15 min de AT03. Monte ao vivo o diagrama de escovar os dentes, seguindo o Guia do draw.io. Plano B: Atividades/drawio/Exemplo_Escovar_os_Dentes.drawio.');

  // 18 — A tela
  s = novo('CONTEUDO', 'Ferramenta');
  s.addText('Conheça a tela do draw.io', { placeholder: 'title' });
  await imagem(s, img.tela, 0.6, 1.45, 8.3, 5.2, 'Tela inicial do draw.io com cinco áreas numeradas', { esquerda: true });
  [['1', 'Arquivo', 'salvar, abrir, exportar'], ['2', 'Formas', 'as caixas do desenho'], ['3', 'Área de desenho', 'onde você monta'], ['4', 'Formatação', 'cor e texto'], ['5', 'Zoom', 'aproximar e afastar']].forEach((a, i) => {
    const y = 1.5 + i * 1.0;
    selo(s, a[0], 9.25, y + 0.1, 0.6, C.accent2);
    txt(s, [{ text: a[1], options: { bold: true, color: C.text2, breakLine: true } }, { text: a[2], options: { fontSize: 15 } }], { x: 10.05, y, w: 2.7, h: 0.85, fontSize: 17, valign: 'middle' });
  });
  s.addNotes('Tela capturada em 17/12/2026. Se o draw.io do laboratório estiver diferente, mostre os mesmos nomes: Arquivo, Formas, Salvar como. Se aparecer a janela "onde salvar os diagramas", escolha Dispositivo.');

  // 19 — Três movimentos
  s = novo('CONTEUDO', 'Ferramenta');
  s.addText('Três movimentos para montar o diagrama', { placeholder: 'title' });
  const mov = [
    [img.inserir, '1', 'Inserir uma caixa', 'Em Formas, clique no retângulo arredondado. Dois cliques na caixa para escrever.'],
    [img.etapa, '2', 'Criar o próximo passo', 'Selecione a caixa, clique na seta para baixo e escolha Etapa.'],
    [img.ligados, '3', 'Pronto: ligados', 'A nova caixa já vem ligada por seta. Escreva o passo e repita.'],
  ];
  for (let i = 0; i < mov.length; i++) {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.5, 3.85, 5.15);
    await imagem(s, mov[i][0], x + 0.2, 1.7, 3.45, 2.7, `Tela do draw.io: ${mov[i][2]}`);
    selo(s, mov[i][1], x + 0.2, 4.6, 0.6, C.accent2);
    txt(s, mov[i][2], { x: x + 0.95, y: 4.6, w: 2.75, h: 0.6, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
    txt(s, mov[i][3], { x: x + 0.25, y: 5.3, w: 3.4, h: 1.2, fontSize: 15 });
  }
  s.addNotes('Faça cada movimento no projetor enquanto mostra o slide. Erre de propósito e use Ctrl + Z. Passo a passo completo: Guia do draw.io, seções 2 a 4.');

  // 19b — Salvar e abrir
  s = novo('CONTEUDO', 'Ferramenta');
  s.addText('Salvar e abrir arquivos', { placeholder: 'title' });
  await imagem(s, img.salvar, 0.6, 1.5, 6.0, 4.4, 'Janela Salvar como do draw.io com nome, Dispositivo e Salvar destacados');
  await imagem(s, img.abrir, 6.9, 1.5, 5.8, 4.4, 'Menu Arquivo do draw.io com Abrir de e Dispositivo destacados');
  txt(s, [{ text: 'Salvar: ', options: { bold: true, color: C.text2 } }, { text: 'Arquivo > Salvar como... > nome > Dispositivo > Salvar > pasta LOG\\Aula01' }], { x: 0.6, y: 6.0, w: 6.0, h: 0.75, fontSize: 15 });
  txt(s, [{ text: 'Abrir: ', options: { bold: true, color: C.text2 } }, { text: 'Arquivo > Abrir de > Dispositivo... > escolha o arquivo .drawio' }], { x: 6.9, y: 6.0, w: 5.8, h: 0.75, fontSize: 15 });
  s.addNotes('Mostre os dois caminhos no projetor. É aqui que mais aluno se perde: reforce "sempre Dispositivo". Se alguém usar Baixar, o arquivo vai para a pasta Downloads. Guia do draw.io, seções 7 e 8.');

  // 19c — Exemplos prontos do esporte e do videogame
  s = novo('CONTEUDO', 'Ferramenta');
  s.addText('Exemplos prontos: esporte e videogame', { placeholder: 'title' });
  await imagem(s, img.penalti, 0.6, 1.45, 4.3, 5.25, 'Fluxograma de cobrar um pênalti: Início, colocar a bola, dar 4 passos para trás, escolher o canto, esperar o apito, correr, chutar, Fim', { moldura: false });
  await imagem(s, img.game, 4.95, 1.45, 4.3, 5.25, 'Fluxograma de começar uma partida no videogame: Início, ligar o console e a TV, pegar o controle, abrir o jogo, escolher o modo, escolher o time, apertar o botão para começar, Fim', { moldura: false });
  cartao(s, 9.45, 1.55, 3.25, 4.95, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaFolderOpen', 9.7, 1.8, 0.8, C.accent3);
  txt(s, 'Abra e consulte', { x: 10.6, y: 1.8, w: 2.0, h: 0.8, fontSize: 18, bold: true, color: C.text2, valign: 'middle' });
  txt(s, [{ text: 'Na pasta drawio:', options: { bold: true, breakLine: true } }, { text: 'Exemplo_Cobrar_Penalti.drawio', options: { breakLine: true } }, { text: 'Exemplo_Comecar_Partida_', options: { breakLine: true } }, { text: 'Videogame.drawio', options: { breakLine: true } }, { text: ' ', options: { breakLine: true } }, { text: 'Use como modelo quando montar os seus.' }],
    { x: 9.7, y: 2.85, w: 2.85, h: 3.5, fontSize: 14, paraSpaceAfter: 4 });
  s.addNotes('Mostre rapidamente (2 min). Pergunte: "onde está a ordem que não pode mudar?" (apito antes de correr; escolher o time antes de começar). Os alunos podem abrir os arquivos depois.');

  // Abertura da Atividade 3
  aberturaAtividade('Ferramenta', { n: 3, titulo: 'O café da equipe no draw.io', formato: '15 min · individual · no computador', icone: 'FaProjectDiagram',
    ensinado: ['Montar um fluxograma simples em sequência', 'Abrir um arquivo, ordenar as caixas, ligar com setas e salvar'],
    ferramenta: ['draw.io: app.diagrams.net', 'Arquivo da AT03: o café com as caixas embaralhadas', 'Guia do draw.io, seções 5 e 7'],
    esperado: ['Arquivo AT03_fazer_cafe.drawio salvo em LOG\\Aula01', 'De Início a Fim, todas as caixas ligadas', 'Uma ordem que funcione na vida real'],
    conduzir: 'faça junto os dois primeiros passos (abrir o arquivo e ligar Início à primeira caixa); depois, eles terminam sozinhos.',
    notas: 'Tutorial passo a passo com as telas: Material_do_Docente/Guia_do_Docente.md, Atividade 3.' });

  // 20 — AT03
  s = novo('ATIVIDADE', 'Ferramenta');
  s.addText('AT03 — No draw.io: o café da equipe', { placeholder: 'title' });
  await imagem(s, img.cafe, 0.6, 1.5, 6.6, 4.4, 'Arquivo da AT03 com as caixas do café fora de ordem', { esquerda: true });
  ['Abra AT03_Fazer_Cafe_embaralhado.drawio (Arquivo > Abrir de > Dispositivo).', 'Arraste as caixas para a ordem certa, de cima para baixo.', 'Ligue Início, as caixas e Fim com setas.', 'Salve como AT03_fazer_cafe.drawio em LOG\\Aula01 (Arquivo > Salvar como > Dispositivo).'].forEach((t, i) => {
    const y = 1.5 + i * 1.12;
    cartao(s, 7.5, y, 5.2, 0.98);
    selo(s, i + 1, 7.68, y + 0.2, 0.58, C.accent1);
    txt(s, t, { x: 8.45, y, w: 4.1, h: 0.98, fontSize: 14.5, valign: 'middle' });
  });
  txt(s, '15 min · individual · o docente faz os dois primeiros passos junto', { x: 0.6, y: 6.15, w: 12.1, h: 0.45, fontSize: 15, color: C.accent5 });
  s.addNotes('Faça junto: abrir o arquivo e ligar Início à primeira caixa. Solução: Gabaritos/drawio/AT03_Fazer_Cafe_solucao.drawio. Ferver a água pode vir antes ou depois de preparar o filtro e o pó. Confira se todos salvaram antes do intervalo.');

  // 21 — Intervalo
  s = novo('ESCURO', 'Ferramenta');
  s.addText('Intervalo', { placeholder: 'title' });
  s.addText('15 minutos. Deixe o draw.io aberto: na volta, vamos para a fábrica.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaCoffee', 10.2, 2.4, 2.0, C.accent2);
  s.addNotes('Intervalo não letivo, fora da carga horária. Escreva no quadro o horário de volta.');

  // 22 — A fábrica
  pres.addSection({ title: 'Fábrica' });
  s = novo('CONTEUDO', 'Fábrica');
  s.addText('Bem-vindo à Metalúrgica Horizonte', { placeholder: 'title' });
  txt(s, 'Você faz parte da equipe de TI de uma fábrica de peças estampadas. No fim de cada turno, o líder anota numa ficha:', { x: 0.6, y: 1.55, w: 6.2, h: 1.3, fontSize: 19 });
  [['quantas peças a linha produziu;', C.accent1], ['quantas foram refugadas (com defeito, descartadas);', C.accent4], ['quantas peças boas sobraram.', C.accent3]].forEach((t, i) => {
    const y = 3.0 + i * 0.75;
    s.addShape(pres.shapes.OVAL, { x: 0.65, y: y + 0.15, w: 0.3, h: 0.3, fill: { color: t[1] }, line: { type: 'none' }, objectName: 'Marcador' });
    txt(s, t[0], { x: 1.15, y, w: 5.6, h: 0.6, fontSize: 18, valign: 'middle' });
  });
  chip(s, 'Empresa fictícia, criada para fins didáticos', 0.6, 5.5, 5.0, C.accent5);
  [['FaTractor', 'Peças estampadas para máquinas agrícolas'], ['FaIndustry', 'Prensas que transformam chapas de aço em peças'], ['FaUsers', 'Três turnos: A, B e C'], ['FaCalculator', 'O líder faz as contas à mão e às vezes erra']].forEach((f, i) => {
    const y = 1.55 + i * 1.18;
    cartao(s, 7.3, y, 5.4, 1.0);
    circuloIcone(s, f[0], 7.5, y + 0.15, 0.7, i === 3 ? C.accent2 : C.accent1);
    txt(s, f[1], { x: 8.4, y, w: 4.1, h: 1.0, fontSize: 16, valign: 'middle' });
  });
  s.addNotes('Apresente a empresa como se os alunos fossem contratados. Pergunte se alguém conhece uma metalúrgica da região. E6: 15 min com os slides 30 a 32.');

  // 23 — Ficha do turno A
  s = novo('CONTEUDO', 'Fábrica');
  s.addText('A ficha do turno A', { placeholder: 'title' });
  [['900', 'peças produzidas', C.accent1], ['27', 'peças refugadas', C.accent4], ['927', 'peças boas, anotadas pelo líder', C.accent2]].forEach((k, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 1.6, 3.85, 2.6);
    txt(s, k[0], { x: x + 0.3, y: 1.8, w: 3.3, h: 1.3, fontSize: 64, bold: true, color: k[2], valign: 'middle' });
    txt(s, k[1], { x: x + 0.3, y: 3.15, w: 3.3, h: 0.8, fontSize: 18, color: C.text1 });
  });
  cartao(s, 0.6, 4.55, 12.1, 1.05, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Regra da fábrica: ', options: { bold: true, color: C.text2 } }, { text: 'peças boas = peças produzidas − peças refugadas' }], { x: 0.95, y: 4.55, w: 11.5, h: 1.05, fontSize: 22, valign: 'middle' });
  txt(s, 'O supervisor desconfiou do número do líder. Ele está certo? Você vai descobrir com um algoritmo.', { x: 0.6, y: 5.85, w: 12.1, h: 0.6, fontSize: 19, bold: true, color: C.accent2 });
  s.addNotes('Não faça a conta com a turma agora: é o desafio da E8. Só deixe a dúvida no ar. A ficha impressa é Atividades/Ficha_do_Turno_Caso1.pdf.');

  // 24 — Exemplo resolvido
  s = novo('CONTEUDO', 'Fábrica');
  s.addText('Exemplo resolvido: total de dois turnos', { placeholder: 'title' });
  await imagem(s, img.dois, 0.6, 1.45, 5.2, 5.25, 'Diagrama de passos do total de peças de dois turnos: Início, ler turno A, ler turno B, calcular o total, mostrar o total, Fim', { moldura: false });
  txt(s, 'Teste com números de exemplo', { x: 6.2, y: 1.5, w: 6.5, h: 0.5, fontSize: 20, bold: true, color: C.text2 });
  const teste = [['Passo', 'Valor'], ['Ler as peças do turno A', '900'], ['Ler as peças do turno B', '1.000'], ['Calcular total = turno A + turno B', '900 + 1.000 = 1.900'], ['Mostrar o total de peças', '1.900 peças']];
  s.addTable(teste.map((l, i) => l.map((c) => ({ text: c, options: { bold: i === 0, color: i === 0 ? 'FFFFFF' : '1B2430', fill: { color: i === 0 ? '0B4F9C' : (i % 2 ? 'FFFFFF' : 'F5F8FC') } } }))),
    { x: 6.2, y: 2.1, w: 6.5, colW: [4.0, 2.5], fontSize: 15, fontFace: 'Calibri', border: { type: 'solid', pt: 0.75, color: 'D0D5DD' }, rowH: 0.5 });
  cartao(s, 6.2, 5.1, 6.5, 1.1, { fill: C.background2, sombra: false });
  txt(s, [{ text: 'Primeiro ', options: {} }, { text: 'ler', options: { bold: true, color: C.accent1 } }, { text: ', depois ' }, { text: 'calcular', options: { bold: true, color: C.accent2 } }, { text: ', por último ' }, { text: 'mostrar', options: { bold: true, color: C.accent3 } }, { text: '.' }],
    { x: 6.5, y: 5.1, w: 6.0, h: 1.1, fontSize: 20, valign: 'middle' });
  s.addNotes('Abra Atividades/drawio/Exemplo_Total_de_Dois_Turnos.drawio no draw.io e faça o teste com a turma. Este exemplo é o modelo do desafio: mesma estrutura, outra conta.');

  // Abertura da Atividade 4
  aberturaAtividade('Fábrica', { n: 4, titulo: 'Setup da prensa', formato: '25 min · individual, depois em dupla · folha', icone: 'FaClipboardList',
    ensinado: ['A ordem dos passos num procedimento da fábrica', 'Na indústria, a ordem também é segurança'],
    ferramenta: ['Folha da AT04, com 8 passos embaralhados', 'Lápis'],
    esperado: ['Pôr os 8 passos numa ordem segura', 'Escrever um motivo para a ordem escolhida'],
    conduzir: '10 min sozinho, 5 min comparando com a dupla, 10 min de correção com a turma.',
    notas: 'Na correção, pergunte primeiro qual passo é mais perigoso de fazer fora de ordem. Ordem de referência nas anotações do próximo slide.' });

  // 25 — AT04
  s = novo('ATIVIDADE', 'Fábrica');
  s.addText('AT04 — Setup da prensa P-03', { placeholder: 'title' });
  txt(s, 'A prensa vai trocar de ferramenta (setup). Os 8 passos da instrução de trabalho ficaram embaralhados. Ponha em ordem.', { x: 0.6, y: 1.5, w: 12.1, h: 0.9, fontSize: 19 });
  [['10 min', 'Sozinho, na folha'], ['5 min', 'Compare com a dupla'], ['10 min', 'Correção com a turma']].forEach((r, i) => {
    const x = 0.6 + i * 4.1;
    cartao(s, x, 2.6, 3.85, 2.0);
    selo(s, i + 1, x + 0.25, 2.8, 0.65, i === 2 ? C.accent2 : C.accent1);
    txt(s, r[0], { x: x + 1.1, y: 2.8, w: 2.4, h: 0.65, fontSize: 20, bold: true, color: C.accent5, valign: 'middle' });
    txt(s, r[1], { x: x + 0.25, y: 3.6, w: 3.4, h: 0.8, fontSize: 19, bold: true, color: C.text2 });
  });
  cartao(s, 0.6, 5.0, 12.1, 1.2, { fill: 'FFF4E5', sombra: false });
  circuloIcone(s, 'FaExclamationTriangle', 0.85, 5.2, 0.75, C.accent2);
  txt(s, 'Instrução fictícia e simplificada, para fins didáticos. Na indústria, a troca de ferramenta segue os procedimentos da empresa e as normas regulamentadoras.', { x: 1.8, y: 5.0, w: 10.7, h: 1.2, fontSize: 15, valign: 'middle' });
  s.addNotes('Folha: Atividades/Folha_Setup_Prensa.pdf. Ordem de referência: D, B, F, H, A, G, E, C (D pode vir em qualquer posição antes de A). Na correção, pergunte primeiro: "qual é o passo mais perigoso de fazer fora de ordem?".');

  // 26 — Desafio
  pres.addSection({ title: 'Desafio' });
  aberturaAtividade('Desafio', { n: 5, titulo: 'O diagrama das peças boas', formato: '30 min · individual · no computador', icone: 'FaProjectDiagram',
    ensinado: ['Resolver um problema da fábrica com um algoritmo', 'Primeiro ler, depois calcular, por último mostrar', 'Testar com números reais da ficha'],
    ferramenta: ['draw.io', 'AT05_Pecas_Boas_inicio.drawio (AT07: caixas prontas)', 'Ficha do turno A'],
    esperado: ['AT05_pecas_boas.drawio salvo em LOG\\Aula01', 'O teste com a ficha certo', 'Explicar se o número do líder está certo e por quê'],
    conduzir: 'AT07 (caixas prontas) para quem precisa de apoio; AT06 (percentual de refugo) para quem termina antes.',
    notas: 'Tutorial com as telas do arquivo inicial, da AT07 e da solução: Guia do docente, Atividade 5.' });

  s = novo('ATIVIDADE', 'Desafio');
  s.addText('AT05 — Desafio: o diagrama das peças boas', { placeholder: 'title' });
  cartao(s, 0.6, 1.55, 5.3, 4.65, { fill: C.text2, sombra: false });
  circuloIcone(s, 'FaLaptopCode', 0.9, 1.85, 0.9, C.accent2);
  txt(s, '30 min · individual · no draw.io', { x: 2.0, y: 1.95, w: 3.7, h: 0.7, fontSize: 16, bold: true, color: 'F6A65B', valign: 'middle' });
  txt(s, 'Você é desenvolvedor(a) júnior da TI. Desenhe o algoritmo que calcula as peças boas do turno e use-o para conferir o número do líder.', { x: 0.9, y: 3.0, w: 4.7, h: 3.0, fontSize: 19, color: C.background1 });
  ['Abra AT05_Pecas_Boas_inicio.drawio (só tem Início e Fim).', 'Crie as caixas: primeiro ler, depois calcular, por último mostrar.', 'Teste com a ficha do turno A. O líder anotou 927: ele acertou?', 'Salve como AT05_pecas_boas.drawio em LOG\\Aula01.'].forEach((e, i) => {
    const y = 1.55 + i * 1.18;
    cartao(s, 6.3, y, 6.4, 1.0);
    selo(s, i + 1, 6.5, y + 0.18, 0.64, C.accent1);
    txt(s, e, { x: 7.35, y, w: 5.2, h: 1.0, fontSize: 16, valign: 'middle' });
  });
  chip(s, 'Precisa de apoio? AT07: caixas prontas', 6.3, 6.3, 3.1, C.accent5);
  chip(s, 'Terminou? AT06: o percentual', 9.6, 6.3, 3.1, C.accent3);
  s.addNotes('Indique a AT07 para quem teve dificuldade na AT03 ou na tarefa B2 da diagnóstica. Não diga a conta: use as perguntas do Guia do docente, seção 4. Resultado: 900 − 27 = 873; o líder somou (900 + 27 = 927). AT06: 27 ÷ 900 × 100 = 3 %.');

  // 27 — Critérios
  s = novo('CONTEUDO', 'Desafio');
  s.addText('Como o desafio será conferido', { placeholder: 'title' });
  [['C1', 'O diagrama vai de Início a Fim, com todas as caixas ligadas por setas, na ordem', 'LOG-CB01'], ['C2', 'As leituras vêm antes da conta, e a conta vem antes de mostrar', 'LOG-CB01'], ['C3', 'Cada caixa tem uma ação e começa com verbo', 'LOG-CB01'], ['C4', 'O teste com a ficha está certo, e você explica se o líder acertou', 'LOG-CB09']].forEach((c, i) => {
    const y = 1.55 + i * 1.1;
    cartao(s, 0.6, y, 12.1, 0.9);
    circuloIcone(s, 'FaCheck', 0.85, y + 0.14, 0.62, C.accent3);
    txt(s, c[0], { x: 1.7, y, w: 0.8, h: 0.9, fontSize: 20, bold: true, color: C.text2, valign: 'middle' });
    txt(s, c[1], { x: 2.5, y, w: 8.4, h: 0.9, fontSize: 17, valign: 'middle' });
    txt(s, c[2], { x: 10.9, y, w: 1.6, h: 0.9, fontSize: 13, color: C.accent5, valign: 'middle', align: 'right' });
  });
  txt(s, 'Avaliação formativa: não vale nota hoje. Você recebe feedback para melhorar o diagrama na Aula 2.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 16, bold: true, color: C.accent2 });
  s.addNotes('Lista de verificação: Avaliacao/Criterios_e_Instrumentos_Aula_001.md, seção 2. Na AT07, o C3 não se aplica (as caixas já vêm escritas).');

  // 28 — Conferir juntos
  pres.addSection({ title: 'Fechamento' });
  s = novo('CONTEUDO', 'Fechamento');
  s.addText('Vamos conferir juntos', { placeholder: 'title' });
  const conf = [['Passo (texto da caixa)', 'Valor'], ['', ''], ['', ''], ['', ''], ['', '']];
  s.addTable(conf.map((l, i) => l.map((c) => ({ text: c, options: { bold: i === 0, color: i === 0 ? 'FFFFFF' : '1B2430', fill: { color: i === 0 ? '0B4F9C' : (i % 2 ? 'FFFFFF' : 'F5F8FC') } } }))),
    { x: 0.6, y: 1.55, w: 7.6, colW: [5.6, 2.0], fontSize: 17, fontFace: 'Calibri', border: { type: 'solid', pt: 0.75, color: 'D0D5DD' }, rowH: 0.62 });
  cartao(s, 8.6, 1.55, 4.1, 3.1, { fill: C.background2, sombra: false });
  circuloIcone(s, 'FaSearch', 8.9, 1.8, 0.8, C.accent2);
  txt(s, 'O líder anotou 927.', { x: 9.9, y: 1.8, w: 2.7, h: 0.8, fontSize: 19, bold: true, color: C.text2, valign: 'middle' });
  txt(s, 'Que conta ele fez para chegar a esse número?', { x: 8.9, y: 2.8, w: 3.6, h: 1.6, fontSize: 18 });
  txt(s, 'Preencha com a turma, caixa por caixa, a partir do seu diagrama. O que você mudaria nele?', { x: 0.6, y: 5.0, w: 12.1, h: 0.6, fontSize: 19, bold: true, color: C.accent2 });
  s.addNotes('Abra Material_do_Docente/Gabaritos/drawio/AT05_Pecas_Boas_solucao.drawio no projetor e preencha a tabela com a turma: 900; 27; 900 − 27 = 873; 873 peças. O líder somou: 900 + 27 = 927. Ligue com a aula: o algoritmo precisa dizer exatamente qual conta fazer.');

  // 29 — Semáforo
  s = novo('ATIVIDADE', 'Fechamento');
  s.addText('Autoavaliação: como você está?', { placeholder: 'title' });
  [['Sei sozinho', C.accent3], ['Sei com ajuda', C.accent6], ['Ainda não sei', C.accent4]].forEach((c, j) => {
    txt(s, c[0], { x: 7.75 + j * 1.7, y: 1.45, w: 1.6, h: 0.5, fontSize: 14, bold: true, align: 'center', color: C.text2 });
  });
  ['Explicar o que é um algoritmo', 'Colocar passos na ordem certa', 'Escrever uma instrução precisa', 'Montar um diagrama no draw.io'].forEach((o, i) => {
    const y = 2.05 + i * 1.0;
    cartao(s, 0.6, y, 12.1, 0.85);
    txt(s, o, { x: 0.9, y, w: 6.6, h: 0.85, fontSize: 18, valign: 'middle' });
    [C.accent3, C.accent6, C.accent4].forEach((cor, j) => {
      s.addShape(pres.shapes.OVAL, { x: 8.3 + j * 1.7, y: y + 0.17, w: 0.5, h: 0.5, fill: { color: cor }, line: { type: 'none' }, objectName: 'Semáforo' });
    });
  });
  txt(s, 'Levante a mão na cor que representa você em cada item.', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 15, color: C.accent5 });
  s.addNotes('Conte as mãos por cor e anote. Item com mais de 5 vermelhos é retomado no início da Aula 2.');

  // 30 — Próxima aula
  s = novo('ESCURO', 'Fechamento');
  s.addText('Próxima aula: do diagrama ao fluxograma', { placeholder: 'title' });
  s.addText('O seu diagrama das peças boas ganha os símbolos oficiais de fluxograma. Traga o arquivo .drawio salvo em LOG\\Aula01.', { placeholder: 'subtitulo' });
  circuloIcone(s, 'FaProjectDiagram', 10.2, 2.4, 2.0, C.accent2);
  txt(s, 'Hoje você pensou como um desenvolvedor: primeiro a solução, depois o código.', { x: 0.8, y: 5.75, w: 9, h: 0.8, fontSize: 18, italic: true, color: 'F6A65B' });
  s.addNotes('Recolha os arquivos .drawio da AT05/AT07 (pasta compartilhada ou pen drive). O feedback escrito do desafio será entregue no início da Aula 2, junto com a devolutiva coletiva da diagnóstica.');

  await pres.writeFile({ fileName: SAIDA });
  // Grava as cores do tema no arquivo (pptxgenjs não escreve o tema). apply_theme.js fica em _fontes.
  const { applyTheme } = require(SKILL ? path.join(SKILL, 'scripts', 'apply_theme.js') : './apply_theme.js');
  await applyTheme(SAIDA, THEME);
  console.log('Gerado:', SAIDA);
}

montar().catch((e) => { console.error(e); process.exit(1); });
