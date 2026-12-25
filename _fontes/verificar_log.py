# -*- coding: utf-8 -*-
"""Compara a UC de Lógica com o Plano de Curso e grava 08_Validacao_Pedagogica/Verificacao_LOG_x_Plano_de_Curso.md.

As tabelas saem das ementas extraídas do PDF oficial, do plano de ensino e dos planos de aula; elas se atualizam a cada
aula aprovada. Os textos das seções 4 a 7 são a leitura feita em 24/12/2026. Uso: python verificar_log.py
"""
import re

import plano_oficial as po
import proposta_log as pl
from estilo import RAIZ
from gerar_trilha import CAP, CON, EM, LOG, ler, numero, progresso, situacao

VERIFICADO = '24/12/2026'
TRILHA = '../04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao'
CAP = {c: v for c, v in CAP.items() if c.startswith('LOG-')}   # a trilha também tem as capacidades de BE
CON = CON['LOG']
APROVADAS = [a[0] for a in pl.AULAS if situacao(a[0]) == 'Aprovada']


def aula(n):
    return f'[{n}]({TRILHA}/Aula_{n:03d}/README.md)'


def aulas(lista):
    return ', '.join(aula(n) for n in lista) or '—'


def como_aparece():
    """Das tabelas de conhecimentos dos planos aprovados: {código: [(aula, como aparece)]}."""
    r = {}
    for n in APROVADAS:
        for l in ler(LOG / f'Aula_{n:03d}' / 'Plano_de_Aula.md').splitlines():
            m = re.match(r'^\| *([1-7](?:\.\d+)*) *\|', l)
            if m and m.group(1) in CON:
                r.setdefault(m.group(1), []).append((n, re.split(r'(?<!\\)\|', l)[-2].strip()))
    return r


def situacao_item(previstas):
    feitas = [n for n in previstas if n in APROVADAS]
    if not feitas:
        return 'A produzir'
    return 'Pronto' if len(feitas) == len(previstas) else 'Pronto; volta adiante'


def dados():
    onde = como_aparece()
    con = {k: [a[0] for a in pl.AULAS if k in a[4]] for k in CON}
    cap = {c: [a[0] for a in pl.AULAS if c in a[3]] for c in CAP}
    crit = {c: [] for c in CAP}
    for s in pl.SAS:
        for i, x in enumerate(s['criterios'], 1):
            for c in x[1]:
                crit[c].append(f'{s["id"][4:]}-CR{i:02d}')
    ativ = {c: sorted({n for n, p in pl.PRODUCAO_AULAS.items() if n in APROVADAS for at in p['atividades'] if c in at[3]})
            for c in CAP}
    # Conferências: nada do Plano fica sem aula, sem critério ou só no papel
    assert all(con.values()) and all(cap.values()) and all(crit.values())
    for k, v in con.items():
        faltam = [n for n in v if n in APROVADAS and n not in {x[0] for x in onde.get(k, [])}]
        assert not faltam, (k, faltam)
    for c, v in cap.items():
        faltam = [n for n in v if n in APROVADAS and n not in ativ[c]]
        assert not faltam, (c, faltam)
    return onde, con, cap, crit, ativ


def relatorio():
    onde, con, cap, crit, ativ = dados()
    n, h = progresso()
    ens = [k for k in con if situacao_item(con[k]) != 'A produzir']
    falta = [k for k in con if k not in ens]
    trab = [c for c in cap if ativ[c]]
    ult = APROVADAS[-1]
    L = ['# Verificação: Lógica de Programação × Plano de Curso', '',
         f'[← Trilha de Lógica]({TRILHA}/README.md) · [Início do repositório](../../README.md)', '',
         f'Verificação de {VERIFICADO}, das Aulas 1 a {ult} aprovadas e do plano das {len(pl.AULAS)} aulas. '
         '**PC** = Plano de Curso (SENAI-SP, 2023). A validação pela coordenação está pendente (PEN-13).', '',
         '## Resultado', '',
         f'**Nada da ementa foi pulado nas Aulas 1 a {ult}.** O plano das {len(pl.AULAS)} aulas cobre tudo o que o Plano de '
         'Curso pede para Lógica, na carga horária oficial.', '',
         '| O que o Plano de Curso pede | No plano das 20 aulas | '
         f'Com aula pronta (1 a {ult}) |', '|---|---|---|',
         f'| {len(con)} conhecimentos (p. 29 e 30) | {len(con)} | {len(ens)} |',
         f'| 14 capacidades básicas (p. 29 e 30) | 14 | {sum(1 for c in trab if "CB" in c)} com atividade |',
         f'| 4 capacidades socioemocionais (p. 30) | 4 | {sum(1 for c in trab if "CS" in c)} com avaliação |',
         f'| 75 horas (p. 22) | 75 h (20 × 3,75 h) | {numero(h)} h |', '',
         '**Acessibilidade e Educação para o Trabalho (p. 28)** têm registro nas vinte aulas:', '',
         '- **Aulas 1 a 9:** na [folha complementar](../04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Folha_Complementar_Aulas_01_a_09.md), feita em '
         '24/12/2026, com autorização do docente responsável. As aulas não mudaram.',
         '- **Aulas 10 a 20:** no próprio plano de aula.', '',
         'O resumo está na [seção 5](#5-acessibilidade-e-educação-para-o-trabalho).', '',
         '> Esta verificação compara documentos. Ela não mede se a turma aprendeu, nem substitui o parecer da coordenação.', '',
         '## 1. Carga horária', '',
         '| Conferência | Oficial | Planejado | Resultado |', '|---|---|---|---|',
         '| Lógica (PC p. 22) | 75 h | 75 h | Confere |',
         '| Curso inteiro, 3 semestres (PC p. 4 e 23) | 1.200 h | 1.200 h | Confere |', '',
         'Cada aula tem 225 minutos letivos, sem contar o intervalo. O horário real depende da escola (PEN-03).', '',
         '## 2. Capacidades', '',
         f'"Pronta" quer dizer que há atividade sobre ela nas Aulas 1 a {ult}. Os critérios são os das situações de '
         'aprendizagem aprovadas.', '',
         '| Capacidade | Texto oficial | PC | Aulas com atividade | Ainda volta em | Critérios | Situação |',
         '|---|---|---|---|---|---|---|']
    for c, v in cap.items():
        prox = [x for x in v if x not in APROVADAS]
        sit = 'A produzir' if not ativ[c] else 'Pronta' if not prox else 'Pronta; continua'
        L.append(f'| {c} | {CAP[c]["texto"]} | p. {CAP[c]["pagina"]} | {aulas(ativ[c])} | {aulas(prox)} | '
                 f'{", ".join(crit[c])} | {sit} |')
    L += ['', '**Atenção à LOG-CB14:** os repositórios locais estão nas Aulas 5 e 8. A parte "remotos" está nas Aulas 15 '
          'a 20.', '',
          '## 3. Conhecimentos', '',
          'A coluna "Como aparece" vem dos planos de aula aprovados.', '',
          '| Item | Texto oficial | PC | Aulas | Como aparece | Situação |', '|---|---|---|---|---|---|']
    for k, v in con.items():
        txt = '; '.join((f'Aula {a}: ' if len(onde[k]) > 1 else '') + t for a, t in onde[k]) if k in onde else '—'
        L.append(f'| {k} | {CON[k]["texto"]} | p. {CON[k]["pagina"]} | {aulas(v)} | {txt} | {situacao_item(v)} |')
    L += ['', ('**O item que falta já tem aula marcada:**' if len(falta) == 1 else '**Nenhum item falta.**' if not falta else
               f'**Os {len(falta)} itens que faltam já têm aula marcada:**'), '']
    por_aula = {}
    for k in falta:
        por_aula.setdefault(con[k][0], []).append(f'{k} {CON[k]["texto"]}')
    L += [f'- {aula(a).replace("[", "[Aula ", 1)}: ' + '; '.join(v) + '.' for a, v in sorted(por_aula.items())]
    L += ['', '## 4. O que o Plano pede de todas as aulas', '',
          '| Exigência | PC | Como está | Situação |', '|---|---|---|---|',
          '| Situações de aprendizagem desafiadoras como fio condutor | p. 27 | Quatro situações: duas situações-problema, um '
          'projeto e um estudo de caso | Atendida |',
          '| Relacionar capacidades, conhecimentos e avaliação | p. 27 | Cada plano liga capacidade, conhecimento, atividade e '
          'critério | Atendida |',
          '| Dizer claramente o que será avaliado | p. 27 | Critérios escritos; nas provas das Aulas 4, 8 e 16, mostrados antes de '
          'começar | Atendida |',
          '| Autoavaliação do aluno | p. 27 | Folha própria nas Aulas 4, 8, 16 e 20 e fechamento com autoavaliação nas demais | '
          'Atendida |',
          '| Discutir os resultados com os alunos | p. 27 | Devolutiva no início das aulas, individual ou coletiva, e correção no fechamento | '
          'Atendida |',
          '| Avaliar em situação de trabalho, sem separar teoria e prática | p. 27 | Provas práticas com o caso da fábrica | '
          'Atendida |',
          '| Ver o curso como um todo, com interdisciplinaridade | p. 26 | O plano de ensino liga Lógica às outras unidades; '
          'ainda não há atividade em comum, porque as outras não foram planejadas | Em parte |',
          '| Educação para o Trabalho | p. 28 | Os seis temas aparecem, com registro nas vinte aulas | Atendida |',
          '| Acessibilidade e adequações | p. 28 | Propostas registradas para as vinte aulas; a adequação de cada aluno espera o perfil '
          'da turma | Em parte (PEN-07) |',
          '| Ambientes: laboratório, coworking e biblioteca | p. 30 e 31 | As vinte aulas usam o laboratório; coworking e '
          'biblioteca ainda não foram usados | Em parte |',
          '| Promoção, recuperação e retenção pelo Regimento Comum | p. 69 | A recuperação das quatro situações tem material e tempo na '
          'Aula 20; a conversão em nota '
          'espera o documento | Depende da escola (PEN-04) |', '',
          '## 5. Acessibilidade e Educação para o Trabalho', '',
          '### 5.1 Acessibilidade', '',
          'O Plano assegura as adequações de grande e pequeno porte e manda indicar as condições das capacidades que envolvem '
          'risco (p. 28). Lógica não tem atividade com máquina ou risco físico.', '',
          '**Proposta da equipe.** A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe '
          'pedagógica (PEN-07).', '',
          '| Situação nas aulas | Aulas | Possível barreira | Adequação de pequeno porte |', '|---|---|---|---|',
          '| Jogo com cartões ou dedos levantados ao sinal | 6 a 9 | Movimento das mãos, visão ou audição | Responder com '
          'cartão na mesa ou falando; dar o sinal com a voz e com a mão |',
          '| Descrever uma figura por escrito, para o colega desenhar | 1 | Visão, escrita ou coordenação motora | Ampliar a figura; '
          'ditar para alguém escrever |',
          '| Verde e vermelho no `git status` | 5 a 9 | Daltonismo | Ler o texto que acompanha a cor, como `modified` e '
          '`Untracked files` |',
          '| Arrastar caixas no draw.io | 1, 2 e 6 a 9 | Coordenação motora | Trabalhar em dupla ou completar um diagrama '
          'quase pronto |',
          '| Letra pequena no projetor e na tela | Todas | Baixa visão | Entregar o PDF dos slides antes e aumentar o zoom do '
          'programa |',
          '| Provas práticas de 80 e 100 minutos | 4, 8 e 16 | Quem precisa de mais tempo | Combinar tempo adicional antes da '
          'prova |',
          '| Apresentação de 5 minutos para colegas | 16 | Fala, audição ou ansiedade | Ler o roteiro ou apresentar só para o '
          'docente |',
          '| Leitura de caso e pesquisa em páginas longas, algumas em inglês | 17 | Ritmo de leitura, baixa visão ou inglês | '
          'Entregar o caso na véspera; traduzir a página no navegador; usar a palavra certa no Ctrl + F |',
          '| Terminal, Visual Studio e site na mesma tarefa, com botões em inglês | 18 | Atenção, leitura ou inglês | '
          'Usar a AT07, com um comando por vez, e os botões numerados do Guia do Git; traduzir a página no navegador |',
          '| Receber críticas por escrito ao próprio código | 18 | Ansiedade | Combinar antes quem revisa; ler os comentários '
          'primeiro com o docente |',
          '| Conflito no Git, com marcas parecidas e muitos passos | 19 | Ansiedade, dislexia ou memória de trabalho | Avisar '
          'antes que o conflito é o objetivo; marcar as três marcas com caneta colorida; usar a AT07 |',
          '| Escrever o parecer e falar no painel | 20 | Dificuldade com a escrita, dislexia ou ansiedade | Frases começadas '
          '(AT07); ditar para um colega; ler o roteiro ou entregar o cartão no lugar da fala |',
          '| Folha do Aluno e plantão de recuperação | 20 | Vergonha diante da turma; mobilidade reduzida | Entregar a folha '
          'virada, em mão, e conversar em particular; o docente vai até o aluno |', '',
          'As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola.', '',
          '### 5.2 Educação para o Trabalho', '',
          '| Tema (PC p. 28) | Onde já aparece | Situação |', '|---|---|---|',
          '| Leitura e Comunicação | Instruções precisas (Aula 1); boas mensagens de commit (Aula 5); o relatório do turno (Aula 14); '
          'o README (Aula 15); a apresentação do produto (Aula 16); a leitura de '
          'páginas técnicas (Aula 17); o título e a descrição do pull request (Aula 18); o rascunho do '
          'parecer, com fatos (Aula 19); o parecer completo e o painel (Aula 20) | Aparece |',
          '| Relações Socioprofissionais | Trabalho em dupla ou em equipe, nas vinte aulas; dizer o fato sem acusar o '
          'colega (Aula 17); dar e receber revisão (Aula 18); conversar sobre um conflito '
          'sem procurar culpado (Aula 19); o acordo de trabalho da equipe (Aula 20) | Aparece |',
          '| Cidadania e Ética | Não mudar o registro para esconder um alerta (Aula 13); não esconder que um dado faltou (Aula 14); o que '
          'não pode ir para a nuvem e o crédito a quem fez (Aula 15); citar a fonte (Aula 17); '
          'criticar o código com respeito, sem criticar a pessoa (Aula 18); não apagar o trabalho do '
          'colega sem avisar (Aula 19); não inventar o dado que falta e dizer o que se perde (Aula 20) | Aparece |',
          '| Saúde e Segurança do Trabalho | Ordem dos passos no setup da prensa (Aula 1); intertravamento com E e OU (Aula 6); '
          'alerta da prensa P-07 (Aulas 5 a 8) | Aparece |',
          '| Planejamento e Organização do Trabalho | Quadro de tarefas do projeto (Aula 9); autogestão (Aulas 1 a 4) | '
          'Aparece |',
          '| Raciocínio Lógico e Análise de Dados | Todas as aulas; indicadores do turno (Aula 4); da tabela para a decisão (Aula 16); do dado à '
          'recomendação (Aula 20) | Aparece |', '',
          '**Cidadania e Ética** foi proposta em 23/12/2026 para aulas que já tratam do assunto, sem mudar a carga horária:',
          '', '- **Aula 13**, leitura do arquivo do coletor: que dados de pessoas não devem ir para um arquivo. **Feita.**',
          '- **Aula 15**, publicação no GitHub: o que não pode ficar público e como dar crédito ao código de outra pessoa. '
          '**Feita.**',
          '- **Aula 18**, revisão de código: criticar o código com respeito, sem criticar a pessoa. **Feita.**', '',
          '### 5.3 Onde está o registro', '',
          '| Onde | O que foi feito | Situação |', '|---|---|---|',
          '| Aulas 10 a 20 | Incluir no plano de aula os campos "Adequações" e "Educação para o Trabalho" | **Feito**, '
          'junto com a aprovação de cada aula |',
          '| Aulas 1 a 9 | Uma [folha complementar](../04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Folha_Complementar_Aulas_01_a_09.md) única com as '
          'adequações e os temas, sem mexer nas aulas aprovadas | **Feita** em 24/12/2026; o texto aguarda a validação do docente |', '',
          '### 5.4 Observação', '',
          '- **4.1 Instalação e configuração:** está na Aula 3 e no Guia do Visual Studio, seção 1. O aluno não faz a '
          'instalação em aula, porque o laboratório já vem pronto. Se a TI permitir, vale uma demonstração.', '',
          '## 6. O que depende da escola', '', '| Pendência | O que falta | PC |', '|---|---|---|',
          '| PEN-01 | Calendário oficial: as datas são simuladas | — |',
          '| PEN-03 | Horário real e intervalo | — |',
          '| PEN-04 | Regimento Comum e Proposta Pedagógica: notas, promoção e recuperação | p. 69 |',
          '| PEN-05 | Programas instalados no laboratório | p. 70 |',
          '| PEN-07 | Perfil da turma, com as necessidades de adequação | p. 28 |',
          '| PEN-12 | Livros do Plano disponíveis na biblioteca | p. 31 |',
          '| PEN-13 | Ciência das coordenações | — |', '',
          '## 7. O curso inteiro', '',
          'Esta verificação é só de Lógica: **75 das 1.200 horas** do curso. As outras 11 unidades curriculares têm a carga '
          'horária distribuída no cronograma, mas ainda não têm plano de ensino nem aulas.', '',
          'No 1º semestre, Lógica divide o tempo com outras cinco unidades (PC p. 23):', '',
          '| Unidade curricular | Horas no 1º semestre | Plano de ensino |', '|---|---|---|']
    for u in po.UCS:
        if 1 in po.QUADRO_3S[u[0]]:
            L.append(f'| {u[2]} | {sum(po.QUADRO_3S[u[0]][1])} | {"Aprovado" if u[0] == "LOG" else "A fazer"} |')
    L += [f'| **Total** | **{sum(po.TOTAIS_3S[1])}** | |', '',
          'As divergências do próprio Plano de Curso estão em '
          '[Divergências e pendências](../01_Analise_Curricular/04_Divergencias_e_Pendencias.md).', '',
          '## Como foi conferido', '',
          '- O texto oficial das p. 22 a 31 e 69 e 70 foi relido e comparado com o plano de ensino e com os planos de aula.',
          '- O programa `_fontes/verificar_log.py` confere que nenhum conhecimento e nenhuma capacidade ficam sem aula, sem '
          'critério, ou previstos numa aula aprovada sem aparecer no plano dela.',
          '- As exigências da p. 28 foram procuradas nos planos das Aulas 10 a 20 e na folha complementar das Aulas 1 a 9.']
    return '\n'.join(L) + '\n'


def gerar():
    p = RAIZ / '08_Validacao_Pedagogica' / 'Verificacao_LOG_x_Plano_de_Curso.md'
    p.write_text(relatorio(), encoding='utf-8')
    print('verificação gravada:', p.name)


if __name__ == '__main__':
    gerar()
