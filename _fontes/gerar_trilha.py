# -*- coding: utf-8 -*-
"""Gera a trilha do docente no GitHub: a página inicial do repositório, a página da UC de Lógica e a página de cada aula.
Em Back-End, gera a página das aulas já produzidas; a página da UC vem de gerar_plano_be.py.

O GitHub mostra sozinho o README.md de cada pasta. Tudo aqui sai do material já aprovado (Plano_de_Aula.md,
Guia_do_Docente.md, proposta_log.py e o Plano de Curso): estas páginas só indicam o caminho; não trazem conteúdo novo.

Uso: python gerar_trilha.py        gera as páginas (gerar_estrutura.py também as gera)
     python conferir_links.py      confere os links e as âncoras
"""
import re
import zipfile
from datetime import date

import plano_oficial as po
import proposta_be as pb
import proposta_log as pl
from estilo import RAIZ

PROJ = RAIZ.parent
LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
BE = RAIZ / '04_Unidades_Curriculares_AULAS' / '07_Programacao_Backend'
EM = po.carregar_ementas()
PLANO = {'LOG': pl, 'BE': pb}
PASTA = {'LOG': LOG, 'BE': BE}
TRILHA = {'LOG': 'Trilha de Lógica', 'BE': 'Programação Back-End'}
RAMO = {'LOG': 'aula-', 'BE': 'back-end-aula-'}
CAP = {f'{uc}-C{c["tipo"][0]}{int(c["numero"]):02d}': c for uc in PLANO for c in EM[uc]['capacidades']}   # CB, CT ou CS
CON = {uc: {k['codigo']: k for k in EM[uc]['conhecimentos']} for uc in PLANO}
SA = {s['id']: s for m in PLANO.values() for s in m.SAS}
SITUACAO = {'Aprovado': 'Aprovada', 'Aguardando validação': 'Aguardando validação'}


def ancora(titulo):
    """A âncora que o GitHub cria para um título."""
    t = re.sub(r'[`*]', '', titulo.strip()).replace('\\', '').lower()
    return re.sub(r'[^\w\- ]', '', t).replace(' ', '-')


def situacao(n, uc='LOG'):
    p = PLANO[uc].PRODUCAO_AULAS.get(n)
    return SITUACAO.get(p['status'], p['status']) if p else 'A produzir'


def ler(caminho):
    return caminho.read_text(encoding='utf-8-sig') if caminho.exists() else ''


def secao(texto, titulo):
    """O texto entre um título (### Objetivo...) e o próximo título de nível igual ou maior."""
    m = re.search(rf'^(#+) {titulo}.*$', texto, flags=re.M)
    if not m:
        return ''
    resto = texto[m.end():]
    f = re.search(rf'^#{{1,{len(m.group(1))}}} ', resto, flags=re.M)
    return resto[:f.start() if f else None].strip()


def titulos(texto):
    return [(len(m.group(1)), m.group(2).strip()) for m in re.finditer(r'^(#{2,4}) (.+)$', texto, flags=re.M)]


def etapas(plano):
    """As linhas da tabela de etapas do Plano de Aula: (etapa, minutos, conteúdo)."""
    linhas, dentro = [], False
    for l in plano.splitlines():
        if re.match(r'^\| *Etapa *\| *Tempo letivo', l):
            dentro = True
        elif dentro and not l.startswith('|'):
            break
        elif dentro and not l.startswith('|---'):
            linhas.append([c.strip() for c in re.split(r'(?<!\\)\|', l)[1:-1]])
    return linhas


def numero(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def navegacao(n, uc='LOG'):
    """As aulas vizinhas (em Back-End, só as já produzidas) e a página da UC."""
    existe = lambda k: uc == 'LOG' or k in PLANO[uc].PRODUCAO_AULAS
    partes = []
    if n > 1 and existe(n - 1):
        partes.append(f'[← Aula {n - 1}](../Aula_{n - 1:03d}/README.md)')
    partes.append(f'[{TRILHA[uc]}](../README.md)')
    if n < len(PLANO[uc].AULAS) and existe(n + 1):
        partes.append(f'[Aula {n + 1} →](../Aula_{n + 1:03d}/README.md)')
    return ' · '.join(partes)


def base_curricular(a, uc='LOG'):
    L = ['## Base no Plano de Curso', '', '| Capacidade | Texto oficial | Página |', '|---|---|---|']
    L += [f'| {c} | {CAP[c]["texto"]} | p. {CAP[c]["pagina"]} |' for c in a[3]]
    L += ['', '**Conhecimentos:** ' + '; '.join(f'{k} {CON[uc][k]["texto"]}' for k in a[4]) + '.']
    return L


def link(base, rel, nome):
    return f'[{nome}]({rel})' if (base / rel).exists() else None


def pagina_aula(a, uc='LOG'):
    n, sa, tema = a[:3]
    base = PASTA[uc] / f'Aula_{n:03d}'
    p = PLANO[uc].PRODUCAO_AULAS.get(n)
    aulas_sa = [x[0] for x in PLANO[uc].AULAS if x[1] == sa]
    L = [f'# Aula {n} — {tema}', '', navegacao(n, uc), '',
         f'**{situacao(n, uc)}**' + (f' · {p["versao"]} · {date(*p["data"]):%d/%m/%Y}' if p else '') +
         f' · {uc}-A{n:03d} · aula {aulas_sa.index(n) + 1} de {len(aulas_sa)} da '
         f'[{sa.replace(uc + "-", "")}](../Situacoes_de_Aprendizagem/{sa}.md) ({SA[sa]["titulo"]})', '']
    if not p:
        L += ['> Esta aula ainda não foi produzida. Abaixo está o que o plano de ensino aprovado prevê para ela.', '',
              '| O que está previsto | |', '|---|---|',
              f'| Atividade principal | {a[6]} |', f'| Como se ensina | {a[5]} |', f'| O que o aluno entrega | {a[7]} |',
              f'| Avaliação | {a[8]} |', f'| Complexidade | {a[9]} |', ''] + base_curricular(a, uc)
        return '\n'.join(L) + '\n'
    plano, guia = ler(base / 'Plano_de_Aula.md'), ler(base / 'Material_do_Docente/Guia_do_Docente.md')
    G = 'Material_do_Docente/Guia_do_Docente.md'
    tit = titulos(guia)
    antes = next(t for _, t in tit if t.endswith('Antes da aula'))
    passo = next(t for _, t in tit if 'Passo a passo da aula' in t)
    depois = next(t for _, t in tit if 'Registro depois da aula' in t)
    i = [t for _, t in tit].index(antes)
    quando = [t for nv, t in tit[i + 1:[t for _, t in tit].index(passo)] if nv == 3 and 'Tempo' not in t]
    crit = f'Avaliacao/Criterios_e_Instrumentos_Aula_{n:03d}.md'
    L += ['## O que o aluno vai fazer', '', secao(plano, 'Objetivo'), '',
          '## Siga nesta ordem', '', '| Passo | O que fazer | Abra |', '|---|---|---|',
          '| 1. Preparar | O que imprimir, copiar e testar | ' +
          ' · '.join(f'[{re.sub(r" [(].*[)]$", "", q).split(",")[0]}]({G}#{ancora(q)})' for q in quando) + ' |',
          '| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | '
          '[O que pode ser entregue](#o-que-entregar-aos-alunos) |',
          f'| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, '
          f'{passo.split(".")[0]}]({G}#{ancora(passo)}) · [Slides com anotações](Apresentacao.pptx) |',
          f'| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, '
          f'{depois.split(".")[0]}]({G}#{ancora(depois)}) · [Critérios e instrumentos]({crit}) |', '',
          '## Roteiro da aula', '', '| Etapa | Min | O que acontece | Passo a passo |', '|---|---|---|---|']
    soma = 0
    for e in etapas(plano):
        cod, minutos, conteudo = e[0], e[2].replace('*', ''), e[3]
        if re.match(r'^E\d+$', cod):
            soma += int(minutos)
            alvo = next((t for _, t in tit if re.match(rf'^{cod}\b', t)), None)
            slides = re.search(r'slides? ([\d a-e]+)', alvo or '')
            texto = 'abrir' + (f' (slides {slides.group(1).strip()})' if slides else '')
            L.append(f'| {cod} | {minutos} | {conteudo} | ' + (f'[{texto}]({G}#{ancora(alvo)})' if alvo else '—') + ' |')
        else:
            L.append(f'| — | {minutos} | Intervalo, fora da carga horária | |')
    assert soma == PLANO[uc].DURACAO_MIN, (uc, n, soma)
    L += ['', f'Soma: **{soma} minutos letivos**. O horário real da turma ainda depende da escola.', '',
          '## Atividades', '', f'Enunciados no [caderno de atividades](Atividades/Atividades_Aula_{n:03d}.md).', '',
          '| Atividade | Tipo |', '|---|---|'] + [f'| {x[2]} | {x[1]} |' for x in p['atividades']]
    L += ['',
          '## Arquivos principais', '', '| Para o docente | Para os alunos |', '|---|---|']
    doc = [link(base, G, 'Guia do Docente') and f'[Guia do Docente]({G}) ([PDF]({G[:-2]}pdf))',
           link(base, 'Plano_de_Aula.md', 'Plano de aula'), link(base, 'Apresentacao.pptx', 'Slides com anotações (.pptx)'),
           link(base, f'Material_do_Docente/Gabaritos/Gabarito_Aula_{n:03d}.md', 'Gabarito'),
           link(base, crit, 'Critérios e instrumentos')]
    if uc == 'LOG' and n <= 9:  # a partir da Aula 10, as adequações e os temas estão no próprio plano
        folha = '../Folha_Complementar_Aulas_01_a_09'
        tit9 = next(t for _, t in titulos(ler(LOG / 'Folha_Complementar_Aulas_01_a_09.md')) if t.startswith(f'Aula {n} '))
        doc.append(f'[Adequações e Educação para o Trabalho]({folha}.md#{ancora(tit9)}) ([PDF]({folha}.pdf))')
    alu = [link(base, 'Material_Teorico.pdf', 'Material teórico (PDF)'),
           link(base, f'Atividades/Atividades_Aula_{n:03d}.pdf', 'Caderno de atividades (PDF)'),
           link(base, 'Apresentacao.pdf', 'Slides sem anotações (PDF)'),
           link(base, 'Codigo_Fonte', 'Código-fonte'), link(base, 'Atividades/drawio', 'Arquivos do draw.io'),
           link(base, 'Referencias.md', 'Referências')]
    doc, alu = [x for x in doc if x], [x for x in alu if x]
    for k in range(max(len(doc), len(alu))):
        L.append(f'| {doc[k] if k < len(doc) else ""} | {alu[k] if k < len(alu) else ""} |')
    L += ['', '## O que entregar aos alunos', '', p.get('distribuicao', pl_distribuicao_padrao()), '']
    if uc == 'LOG' and n == 5:
        L += aviso_zip(base)
    L += base_curricular(a, uc)
    L += ['', '<details>', '<summary>Todos os arquivos desta aula</summary>', '']
    return '\n'.join(L + lista_arquivos(base) + ['', '</details>']) + '\n'


def pl_distribuicao_padrao():
    return ('**Distribuição aos alunos:** os PDFs de `Material_Teorico`, `Atividades/` e `Avaliacao/`, a pasta '
            '`Atividades/drawio` (arquivos do draw.io), `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do '
            'draw.io (`../Ferramentas/Guia_drawio.pdf`). São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as '
            'anotações do apresentador trazem respostas) e `Material_do_Docente/`; os gabaritos '
            '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.')


def lista_arquivos(base):
    arquivos = set()
    for f in base.rglob('*'):
        if not f.is_file() or f == base / 'README.md':
            continue
        partes = f.relative_to(base).parts
        if '.git' in partes:   # repositório Git pronto da Aula 5: uma linha só
            arquivos.add('/'.join(partes[:partes.index('.git') + 1]) + '/ (repositório Git; no GitHub, dentro do ZIP)')
        else:
            arquivos.add('/'.join(partes))
    return [f'- `{f}`' for f in sorted(arquivos)]


# Repositórios Git prontos da Aula 5. O Git não guarda um repositório dentro de outro, então quem baixa o material pelo
# GitHub os recebe em ZIP (com a pasta escondida .git dentro).
ZIPS = ['Codigo_Fonte/AT04_RepositorioDoColega', 'Codigo_Fonte/Exemplo_PlacarFutsal',
        'Material_do_Docente/Gabaritos/Codigo/TreinoGit_FichaJogador_concluido']


def zipar_repositorios():
    base = LOG / 'Aula_005'
    for rel in ZIPS:
        pasta, destino = base / rel, base / (rel + '.zip')
        if destino.exists() or not (pasta / '.git').exists():
            continue
        with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as z:
            for f in sorted(pasta.rglob('*')):
                nome = f.relative_to(pasta.parent).as_posix()
                if f.is_dir():
                    z.writestr(zipfile.ZipInfo(nome + '/', (2026, 12, 22, 12, 0, 0)), '')
                else:
                    info = zipfile.ZipInfo(nome, (2026, 12, 22, 12, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(info, f.read_bytes())


def aviso_zip(base):
    L = ['> **Se você baixou o material pelo GitHub:** três pastas desta aula são repositórios Git prontos e vêm em ZIP. '
         'Extraia cada uma no lugar onde está o ZIP, antes de copiar os arquivos para os alunos.', '>']
    return L + [f'> - [`{r.split("/")[-1]}.zip`]({r}.zip)' + (' (gabarito, só do docente)' if 'Gabaritos' in r else
                ' (dos alunos)') for r in ZIPS] + ['']


def progresso():
    aprov = [a[0] for a in pl.AULAS if situacao(a[0]) == 'Aprovada']
    return len(aprov), len(aprov) * pl.DURACAO_MIN / 60


def pagina_log():
    n, h = progresso()
    e = EM['LOG']
    L = ['# Trilha de Lógica de Programação e Algoritmos', '', '[← Início do repositório](../../../README.md)', '',
         f'Unidade curricular do Módulo Básico, com **75 horas em 20 aulas** de 225 minutos (Plano de Curso, p. 22 e 29 a 31). '
         f'**{n} de {len(pl.AULAS)} aulas aprovadas** ({numero(h)} h de 75 h).', '',
         '## Como usar a trilha', '',
         '1. Siga as aulas na ordem. Cada uma usa o que a anterior ensinou.',
         '2. Abra a página da aula e faça os quatro passos: **preparar, entregar aos alunos, dar a aula, registrar**.',
         '3. Durante a aula, deixe o Guia do Docente aberto: ele traz cada etapa com o tempo, o slide, a tela da ferramenta '
         'e o que perguntar ao aluno.',
         '4. Entregue aos alunos só o que a página da aula indica. O gabarito e as anotações dos slides são do docente.', '']
    for s in pl.SAS:
        aulas = [a for a in pl.AULAS if a[1] == s['id']]
        L += [f'## {s["id"].replace("LOG-", "")} — {s["titulo"]}', '',
              f'Aulas {aulas[0][0]} a {aulas[-1][0]} · {s["horas"]} h · {s["estrategia"].split(" (")[0]} · '
              f'[Situação de aprendizagem completa](Situacoes_de_Aprendizagem/{s["id"]}.md)', '',
              '| Aula | Tema | O que o aluno entrega | Situação | Atalhos |', '|---|---|---|---|---|']
        for a in aulas:
            b = LOG / f'Aula_{a[0]:03d}'
            pasta = f'Aula_{a[0]:03d}'
            at = [link(b, 'Material_do_Docente/Guia_do_Docente.md', 'Guia'), link(b, 'Apresentacao.pptx', 'Slides'),
                  link(b, f'Atividades/Atividades_Aula_{a[0]:03d}.pdf', 'Atividades')]
            at = ' · '.join(x.replace('](', f']({pasta}/') for x in at if x) or '—'
            L.append(f'| {a[0]} | [{a[2]}]({pasta}/README.md) | {a[7]} | {situacao(a[0])} | {at} |')
        L.append('')
    L += ['## Guias das ferramentas', '', '| Guia | Para quê |', '|---|---|',
          '| [draw.io](Ferramentas/Guia_drawio.md) ([PDF](Ferramentas/Guia_drawio.pdf)) | Desenhar os fluxogramas |',
          '| [Visual Studio](Ferramentas/Guia_Visual_Studio.md) ([PDF](Ferramentas/Guia_Visual_Studio.pdf)) | Criar, executar e '
          'depurar os programas |',
          '| [Git](Ferramentas/Guia_Git.md) ([PDF](Ferramentas/Guia_Git.pdf)) | Guardar as versões do trabalho |', '',
          'Os guias podem ser entregues aos alunos.', '',
          '## Documentos da unidade curricular', '',
          '- [Plano de ensino aprovado](Plano_de_Ensino/Plano_de_Ensino_LOG.md)',
          '- [Folha complementar das Aulas 1 a 9](Folha_Complementar_Aulas_01_a_09.md) '
          '([PDF](Folha_Complementar_Aulas_01_a_09.pdf)): adequações e temas de Educação para o Trabalho',
          '- [Verificação com o Plano de Curso](../../08_Validacao_Pedagogica/Verificacao_LOG_x_Plano_de_Curso.md): cada '
          'capacidade e cada conhecimento, com a aula em que aparece',
          '- [Relatório de consolidação](../../08_Validacao_Pedagogica/Relatorio_de_Consolidacao_LOG.md): a auditoria da '
          'unidade inteira, os ajustes feitos e a lista de testes do laboratório',
          '- [Referências](Referencias.md)', '- [Cronograma](Cronograma.xlsx): extrato do cronograma mestre, com datas simuladas', '',
          f'**Objetivo da unidade curricular** (Plano de Curso, p. {e["pagina_objetivo"]}): {e["objetivo"]}']
    return '\n'.join(L) + '\n'


def pagina_inicial():
    n, h = progresso()
    U = '04_Unidades_Curriculares_AULAS'
    P = 'Planejamento_Tecnico_DS'
    L = ['# Técnico em Desenvolvimento de Sistemas — turma 2027', '',
         'Planejamento do curso e material das aulas, passo a passo, para o docente preparar, dar e registrar cada aula.', '',
         '> **Repositório privado, de uso do docente.** Ele tem gabaritos, avaliações e textos de documentos internos. Não '
         'convide alunos e não o torne público.', '',
         '## Comece aqui', '', '| Quero | Abra |', '|---|---|',
         f'| **Dar uma aula de Lógica** | [Trilha de Lógica]({P}/{U}/01_Logica_de_Programacao/README.md) |',
         f'| **Dar uma aula de Back-End** | [Programação Back-End]({P}/{U}/07_Programacao_Backend/README.md) |',
         '| Aprender a baixar, atualizar e enviar arquivos | [Como usar este repositório](COMO_USAR.md) |',
         f'| Ver se as aulas cumprem o Plano de Curso | [Verificação de Lógica]({P}/08_Validacao_Pedagogica/'
         'Verificacao_LOG_x_Plano_de_Curso.md) |',
         f'| Ver o planejamento completo | [Planejamento]({P}/README.md) |',
         f'| Ver o que mudou, e quando | [Histórico de alterações]({P}/09_Historico_de_Alteracoes/'
         'Historico_de_Alteracoes.md) |', '',
         '## Situação da trilha', '',
         f'**Lógica de Programação e Algoritmos:** {n} de {len(pl.AULAS)} aulas aprovadas.', '',
         '| Situação de aprendizagem | Aulas |', '|---|---|']
    for s in pl.SAS:
        aulas = [a[0] for a in pl.AULAS if a[1] == s['id']]
        elo = lambda k: f'[{k}]({P}/{U}/01_Logica_de_Programacao/Aula_{k:03d}/README.md)'
        grupos = [(rotulo, [elo(k) for k in aulas if situacao(k) == sit]) for sit, rotulo in
                  [('Aprovada', 'aprovadas'), ('Aguardando validação', 'em validação'), ('A produzir', 'a produzir')]]
        L.append(f'| {s["id"].replace("LOG-", "")} — {s["titulo"]} | ' +
                 '; '.join(f'{r}: ' + ' · '.join(g) for r, g in grupos if g) + ' |')
    L += ['', '## O curso inteiro', '',
          '1.200 horas em 12 unidades curriculares, na organização de 3 semestres (Plano de Curso, p. 22 e 23).', '',
          '| Unidade curricular | Horas | Semestre | Material |', '|---|---|---|---|']
    be = sum(p['status'] == 'Aprovado' for p in pb.PRODUCAO_AULAS.values())
    for sig, _, nome, _, ch, pasta in sorted(po.UCS, key=lambda u: (min(po.QUADRO_3S[u[0]]), u[1])):
        sem = ' e '.join(f'{k}º' for k in po.QUADRO_3S[sig])
        sit = (f'{n} de {len(pl.AULAS)} aulas aprovadas' if sig == 'LOG' else
               (f'Plano de ensino aprovado; {be} de {len(pb.AULAS)} aulas aprovadas' if pb.APROVACAO_PLANO else
                'Plano de ensino em validação') if sig == 'BE' else
               'A iniciar')
        L.append(f'| [{nome}]({P}/{U}/{pasta}/README.md) | {ch} | {sem} | {sit} |')
    L += ['', '## Como uma aula é organizada', '', '```text',
          'Aula_009',
          '├── README.md              <- comece por aqui: os quatro passos e o roteiro',
          '├── Material_do_Docente    <- Guia do Docente (passo a passo) e gabaritos',
          '├── Apresentacao.pptx      <- slides com as anotações do docente',
          '├── Plano_de_Aula.md       <- fundamentação, tempos e avaliação',
          '├── Avaliacao              <- critérios, instrumentos e folhas de registro',
          '├── Material_Teorico.pdf   <- para os alunos',
          '├── Atividades             <- para os alunos',
          '├── Codigo_Fonte           <- para os alunos',
          '└── Apresentacao.pdf       <- para os alunos: só os slides', '```', '',
          '## Regras deste material', '',
          '- **Aprovação:** o ramo `main` só tem aula aprovada pelo docente responsável. A aula em produção fica no ramo dela.',
          '- **Fonte:** capacidades, conhecimentos e horas vêm do Plano de Curso (SENAI-SP, 2023) e da Metodologia SENAI de '
          'Educação Profissional (2019), com a página.',
          '- **Código:** os programas foram compilados e executados; as saídas mostradas são reais. A conferência no '
          'laboratório da escola está pendente.',
          '- **Dados:** empresa, pessoas e leituras são fictícias. Não há dados de alunos.',
          '- **Datas:** são simuladas até a escola entregar o calendário oficial.', '',
          '## Pastas', '', '| Pasta | O que tem |', '|---|---|',
          f'| [`{P}`]({P}/README.md) | O planejamento, as aulas, o painel do Power BI e o histórico |',
          '| [`_fontes`](_fontes/README.md) | Os programas que geram e testam os materiais. O docente não precisa abrir |',
          '| [`_arquivo`](_arquivo/README.md) | Versões anteriores ao projeto atual, guardadas só para consulta |']
    return '\n'.join(L) + '\n'


def como_usar():
    L = ['# Como usar este repositório', '', '[← Início do repositório](README.md)', '',
         'Você pode usar tudo pelo site do GitHub, sem instalar nada, ou manter uma cópia no computador com o Git.', '',
         '## Pelo site, sem instalar nada', '', '| Para | Faça assim |', '|---|---|',
         '| Achar a aula | Na página inicial, abra a **Trilha de Lógica** e escolha a aula |',
         '| Ler o Guia do Docente | Clique no link: ele abre na própria página, com as telas |',
         '| Baixar um arquivo | Abra o arquivo e clique em **Download raw file** (a seta para baixo). Os slides `.pptx` não '
         'aparecem no site: baixe e abra no PowerPoint |',
         '| Baixar tudo | Na página inicial, botão **Code** > **Download ZIP**. Vem o ramo escolhido na página: `main` é o '
         'aprovado |', '',
         'Extraia numa pasta de caminho curto, como `C:\\Aulas`. Há arquivos com caminho de 200 caracteres, e o Windows pode '
         'recusar os que passam de 260 no total.', '',
         '## Com o Git, no computador', '', '| Para | Comando |', '|---|---|',
         '| Baixar pela primeira vez (pede o login do GitHub) | `git clone https://github.com/fabio-sudo/tecnico-ds-2027.git` |',
         '| Trazer as novidades antes de preparar a aula | `git pull` |',
         '| Ver a sequência das aprovações | `git log --oneline --graph --all` |',
         '| Ver o material como estava numa aprovação | `git switch --detach LOG-A003` (para voltar: `git switch main`) |',
         '| Ver o que entrou numa aula | `git log --oneline LOG-A008..LOG-A009` |',
         '| Enviar o que foi feito neste computador | `git push --all` e depois `git push --tags` |', '',
         '## A semana de uma aula', '',
         '1. **Uma semana antes:** abra a página da aula e faça a parte "Uma semana antes" do Guia do Docente.',
         '2. **Um dia antes:** teste os arquivos no computador do laboratório e copie para os alunos só o que a página indica '
         'em "O que entregar aos alunos".',
         '3. **No dia:** siga o roteiro da página, com o guia aberto numa tela e os slides na outra.',
         '4. **Depois:** faça o registro. As anotações com nome de aluno ficam nos sistemas da escola, **não neste '
         'repositório**.', '',
         '## O que é aprovado e o que está em produção', '',
         'O ramo `main` só tem material aprovado. Cada aula nova é feita num ramo próprio (`aula-010`, `back-end-aula-001`...). Na '
         'aprovação, o ramo é juntado ao `main` e a versão recebe uma marca, a tag. Assim, uma aula aprovada não muda sem '
         'aparecer no histórico.', '',
         '| Ordem | Etapa | Tag | Situação |', '|---|---|---|---|',
         '| 1 | Entrega 1: análise dos documentos, matriz, cronogramas e Power BI | `entrega-1` | Aprovada em 15/12/2026 |',
         '| 2 | Plano de ensino de Lógica v0.2 e as 4 situações de aprendizagem | `plano-LOG` | Aprovado em 15/12/2026 |']
    for k, (n, p) in enumerate(sorted(pl.PRODUCAO_AULAS.items()), 3):
        tema = next(a[2] for a in pl.AULAS if a[0] == n)
        ok = p['status'] == 'Aprovado'
        L.append(f'| {k} | Aula {n} {p["versao"]} — {tema} | ' + (f'`LOG-A{n:03d}`' if ok else f'ramo `{RAMO["LOG"]}{n:03d}`') + ' | ' +
                 (f'Aprovada em {date(*p["validacoes"][-1][1]):%d/%m/%Y}' if ok else situacao(n)) + ' |')
    if pb.APROVACAO_PLANO:
        k = len(pl.PRODUCAO_AULAS) + 3
        L.append(f'| {k} | Plano de ensino de Programação Back-End {pb.APROVACAO_PLANO["versao_plano"]} e as {len(pb.SAS)} situações '
                 f'de aprendizagem | `plano-BE` | Aprovado em {date(*pb.APROVACAO_PLANO["data"]):%d/%m/%Y} |')
        for k, (n, p) in enumerate(sorted(pb.PRODUCAO_AULAS.items()), k + 1):
            tema = next(a[2] for a in pb.AULAS if a[0] == n)
            ok = p['status'] == 'Aprovado'
            L.append(f'| {k} | Back-End, Aula {n} {p["versao"]} — {tema} | ' +
                     (f'`BE-A{n:03d}`' if ok else f'ramo `{RAMO["BE"]}{n:03d}`') + ' | ' +
                     (f'Aprovada em {date(*p["validacoes"][-1][1]):%d/%m/%Y}' if ok else situacao(n, 'BE')) + ' |')
    L += ['', 'As etapas 1 a 7 foram gravadas em 22/12/2026, quando o repositório foi criado; a data de cada aprovação está na '
          'mensagem do commit.', '',
          '## Quem pode entrar', '',
          'O repositório é **privado**. Quem for convidado consegue ver e também **alterar** os arquivos, porque é assim que '
          'funciona um repositório de conta pessoal. Convide só docentes da equipe. **Não convide alunos:** aqui há gabaritos, '
          'avaliações e slides com respostas nas anotações.', '',
          '## O que fica fora', '',
          '- **PDFs oficiais do SENAI** (Plano de Curso e MSEP): ficam só no computador. O texto extraído para consulta está em '
          '`_fontes/extracao`.',
          '- **Bibliotecas e testes** de `_fontes` (`node_modules` e `build`), que podem ser refeitos.',
          '- **Três repositórios Git prontos da Aula 5**: o Git não guarda um repositório dentro de outro. Eles estão em ZIP na '
          'própria aula.',
          '- **Arquivos temporários** do Office, do Windows e do Visual Studio.', '',
          'A lista exata está no arquivo `.gitignore`.', '',
          '## Observações', '',
          '- Em outro computador, o painel do Power BI pede um ajuste: os parâmetros `CaminhoBase` e `CaminhoCronograma` '
          'apontam para as pastas do computador onde ele foi gerado.',
          '- Os registros gerados por programa mudam junto com cada aula: base do Power BI, histórico e páginas da trilha.']
    return '\n'.join(L) + '\n'


def gerar():
    zipar_repositorios()
    for a in pl.AULAS:
        (LOG / f'Aula_{a[0]:03d}' / 'README.md').write_text(pagina_aula(a), encoding='utf-8')
    for a in pb.AULAS:
        if a[0] in pb.PRODUCAO_AULAS:
            (BE / f'Aula_{a[0]:03d}' / 'README.md').write_text(pagina_aula(a, 'BE'), encoding='utf-8')
    (LOG / 'README.md').write_text(pagina_log(), encoding='utf-8')
    (PROJ / 'README.md').write_text(pagina_inicial(), encoding='utf-8')
    (PROJ / 'COMO_USAR.md').write_text(como_usar(), encoding='utf-8')
    print(f'trilha: {len(pl.AULAS)} páginas de aula de LOG, {len(pb.PRODUCAO_AULAS)} de BE, a página de LOG e a página inicial')


if __name__ == '__main__':
    gerar()
