# -*- coding: utf-8 -*-
"""Gera o cronograma (xlsx), a base de BI com 20 alunos fictícios (xlsx) e o JSON do painel.
Uso: python gerar.py  (rodar dentro da pasta _fontes)"""
import datetime as dt, json, math, random, os, sys
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter
from curriculo import UCS, CORES, SEMESTRES, FERIADOS, BLOCOS, EAD, PLANO_HORAS

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "_arquivo"))
DIAS = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
D = dt.date.fromisoformat

# ---------- 1. aulas por bloco ----------
blocos = {}
for uc, sem, hp, he, sas in BLOCOS:
    aulas = []
    for sa in sas:
        sid, tit, estr, entreg, socio, crit, lst = sa
        for s in lst:
            p = [x.strip() for x in s.split(" ; ")]
            h = int(p[3]) if len(p) > 3 else 4
            aulas.append(dict(sa=sid, tema=p[0], atividade=p[1], tipo=p[2], horas=h))
    tot = sum(a["horas"] for a in aulas)
    assert tot == hp == PLANO_HORAS[(uc, sem)][0], (uc, sem, tot, hp)
    assert he == PLANO_HORAS[(uc, sem)][1]
    blocos[(uc, sem)] = dict(uc=uc, sem=sem, hp=hp, he=he, sas=sas, aulas=aulas, prox=0)

# ---------- 2. agenda ----------
rows = []  # cronograma
def agenda(sem):
    cfg = SEMESTRES[sem]
    d = D(cfg["inicio"]); seg0 = d - dt.timedelta(days=d.weekday())
    pend = {k: v for k, v in blocos.items() if k[1] == sem}
    while any(b["prox"] < len(b["aulas"]) for b in pend.values()):
        if d.weekday() < 5:
            sem_n = (d - seg0).days // 7 + 1
            if d.isoformat() in FERIADOS:
                rows.append(dict(sem=sem, per=cfg["periodo"], semana=sem_n, data=d, uc="", sa="", n="", tema="Feriado: " + FERIADOS[d.isoformat()],
                                 atividade="Sem aula", tipo="Feriado", horas=0, mod="—"))
            else:
                opcoes = [u for u in cfg["grade"][d.weekday()] if pend[(u, sem)]["prox"] < len(pend[(u, sem)]["aulas"])]
                if not opcoes:
                    rest = sorted(((sum(a["horas"] for a in b["aulas"][b["prox"]:]), k[0]) for k, b in pend.items()
                                   if b["prox"] < len(b["aulas"])), reverse=True)
                    opcoes = [rest[0][1]]
                b = pend[(opcoes[0], sem)]
                a = b["aulas"][b["prox"]]; b["prox"] += 1
                rows.append(dict(sem=sem, per=cfg["periodo"], semana=sem_n, data=d, uc=b["uc"], sa=a["sa"], n=b["prox"], tema=a["tema"],
                                 atividade=a["atividade"], tipo=a["tipo"], horas=a["horas"], mod="Presencial"))
                if a["horas"] < 4:
                    rows.append(dict(sem=sem, per=cfg["periodo"], semana=sem_n, data=d, uc=b["uc"], sa=a["sa"], n="", tema="Atendimento individual e recuperação contínua",
                                     atividade="Plantão de dúvidas e reforço com quem precisa", tipo="Recuperação contínua", horas=4 - a["horas"], mod="Complementar"))
        d += dt.timedelta(days=1)
    # não presenciais
    for uc, s, semana, h, txt in EAD:
        if s != sem: continue
        dd = seg0 + dt.timedelta(weeks=semana - 1)
        sa_alvo = next(a["sa"] for a in blocos[(uc, s)]["aulas"])
        rows.append(dict(sem=sem, per=cfg["periodo"], semana=semana, data=dd, uc=uc, sa=sa_alvo, n="", tema=txt, atividade="Atividade no ambiente virtual com entrega registrada",
                         tipo="Não presencial", horas=h, mod="Não presencial"))
for s in (1, 2, 3): agenda(s)
rows.sort(key=lambda r: (r["data"], {"Presencial": 0, "Complementar": 1, "Não presencial": 2, "—": 0}[r["mod"]]))
for i, r in enumerate(rows, 1): r["id"] = i

# SAs: período
sa_info = {}
for (uc, sem), b in blocos.items():
    for sid, tit, estr, entreg, socio, crit, lst in b["sas"]:
        ds = [r["data"] for r in rows if r["sa"] == sid and r["mod"] == "Presencial"]
        sa_info[sid] = dict(id=sid, uc=uc, sem=sem, titulo=tit, estrategia=estr, entregavel=entreg, socio=socio, crit=crit,
                            inicio=min(ds), fim=max(ds), horas=sum(r["horas"] for r in rows if r["sa"] == sid and r["mod"] == "Presencial"), aulas=len(ds))

# ---------- 3. Excel do cronograma ----------
F = "Arial"
H = Font(name=F, bold=True, color="FFFFFF", size=10); N = Font(name=F, size=10); B = Font(name=F, size=10, bold=True)
HF = PatternFill("solid", fgColor="111418"); thin = Side(style="thin", color="D0D3D8")
def fill(c): return PatternFill("solid", fgColor=c)
def tabela(ws, nome, ncols, nrows, estilo="TableStyleLight1"):
    ref = f"A1:{get_column_letter(ncols)}{nrows + 1}"
    t = Table(displayName=nome, ref=ref); t.tableStyleInfo = TableStyleInfo(name=estilo, showRowStripes=False)
    ws.add_table(t)
def cab(ws, heads, larg):
    ws.append(heads)
    for i, c in enumerate(ws[1], 1):
        c.font = H; c.fill = HF; c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(i)].width = larg[i - 1]
    ws.freeze_panes = "A2"; ws.row_dimensions[1].height = 30

wb = Workbook()
ws = wb.active; ws.title = "Leia-me"
leia = [
 ("Cronograma do Técnico em Desenvolvimento de Sistemas — turma 2027-1", True),
 ("Projeto integrador: Metalúrgica Horizonte (empresa fictícia). Material em C#/.NET 10, SQL Server, Docker, Cosmos DB e Azure.", False),
 ("", False),
 ("Premissas (ajuste conforme a escola)", True),
 ("• Início: 1º semestre 01/02/2027 · 2º semestre 02/08/2027 · 3º semestre 01/02/2028.", False),
 ("• 4 h por dia, segunda a sexta; uma UC por dia conforme a aba Grade.", False),
 ("• Cargas presenciais e não presenciais do quadro de 3 semestres do Plano de Curso SENAI-SP 2023.", False),
 ("• Feriados nacionais e estaduais de SP. Quarta-feira de Cinzas tratada como dia sem aula. Confirmar no calendário escolar SENAI-SP e feriados municipais.", False),
 ("• Aulas de 3 h deixam 1 h de atendimento e recuperação contínua (linha 'Complementar'), fora da carga do Plano.", False),
 ("• Quando a UC do dia termina, o dia passa para a UC com mais horas restantes.", False),
 ("", False),
 ("Abas", True),
 ("Grade — UC de cada dia da semana por semestre.", False),
 ("Cronograma — uma linha por aula, feriado ou atividade não presencial. Colunas Status e Observações são para você preencher.", False),
 ("Calendário S1, S2, S3 — visão semana a semana, colorida por UC.", False),
 ("Situações de Aprendizagem — as 23 SAs com estratégia, período, entregável e critérios.", False),
 ("Resumo por UC — horas planejadas (fórmulas sobre o Cronograma) comparadas ao Plano de Curso.", False),
 ("Feriados — datas consideradas.", False),
 ("", False),
 ("Como usar", True),
 ("Preencha a coluna Status do Cronograma (Planejado, Realizado, Remanejado). As fórmulas da aba Resumo recalculam ao abrir no Excel.", False),
 ("Exemplo: aula realizada → Status = Realizado; aula trocada de dia → Status = Remanejado e anote a nova data em Observações.", False),
]
for t, neg in leia:
    ws.append([t]); ws.cell(ws.max_row, 1).font = Font(name=F, size=12 if neg else 10, bold=neg)
ws.column_dimensions["A"].width = 130

# Grade
ws = wb.create_sheet("Grade")
cab(ws, ["Semestre", "Período", "Segunda", "Terça", "Quarta", "Quinta", "Sexta"], [10, 10, 30, 30, 30, 30, 30])
for s, cfg in SEMESTRES.items():
    ws.append([f"{s}º", cfg["periodo"]] + [" → ".join(UCS[u][0] for u in cfg["grade"][i]) for i in range(5)])
for r in ws.iter_rows(min_row=2):
    for c in r: c.font = N; c.alignment = Alignment(wrap_text=True, vertical="top")
ws.append([]); ws.append(["A seta indica a ordem: quando a primeira UC termina, o dia passa para a seguinte."])
ws.cell(ws.max_row, 1).font = Font(name=F, size=10, italic=True)

# Cronograma
ws = wb.create_sheet("Cronograma")
heads = ["ID", "Semestre", "Período", "Semana", "Data", "Dia", "Sigla", "Unidade curricular", "SA", "Aula nº", "Tema", "Atividade", "Tipo", "Horas", "Modalidade", "Status", "Observações"]
cab(ws, heads, [6, 9, 9, 8, 11, 6, 7, 30, 10, 8, 60, 46, 18, 7, 14, 13, 28])
for r in rows:
    ws.append([r["id"], r["sem"], r["per"], r["semana"], r["data"], DIAS[r["data"].weekday()], r["uc"], UCS[r["uc"]][0] if r["uc"] else "",
               r["sa"], r["n"], r["tema"], r["atividade"], r["tipo"], r["horas"], r["mod"], "Planejado" if r["mod"] != "—" else "", ""])
    i = ws.max_row
    cor = CORES.get(r["uc"], "ECECEC") if r["tipo"] != "Feriado" else "ECECEC"
    for c in ws[i]:
        c.font = B if r["tipo"] == "Avaliação" else N
        c.alignment = Alignment(vertical="top", wrap_text=c.column in (11, 12))
    ws.cell(i, 5).number_format = "dd/mm/yyyy"
    for col in (7, 8): ws.cell(i, col).fill = fill(cor)
    if r["tipo"] == "Feriado":
        for c in ws[i]: c.fill = fill("ECECEC")
tabela(ws, "tCronograma", len(heads), len(rows))

# Calendários
for s, cfg in SEMESTRES.items():
    ws = wb.create_sheet(f"Calendário S{s}")
    ws.append([f"{s}º semestre · {cfg['periodo']}", "", "", "", "", ""]); ws["A1"].font = Font(name=F, size=13, bold=True)
    ws.append(["Semana", "Segunda", "Terça", "Quarta", "Quinta", "Sexta"])
    for c in ws[2]: c.font = H; c.fill = HF
    ws.column_dimensions["A"].width = 14
    for col in "BCDEF": ws.column_dimensions[col].width = 34
    pres = [r for r in rows if r["sem"] == s and r["mod"] in ("Presencial", "—")]
    sems = sorted({r["semana"] for r in pres})
    for w in sems:
        dias = {r["data"].weekday(): r for r in pres if r["semana"] == w}
        seg = min(r["data"] for r in pres if r["semana"] == w); seg = seg - dt.timedelta(days=seg.weekday())
        linha = [f"Sem. {w}\n{seg.strftime('%d/%m')}"]
        for i in range(5):
            r = dias.get(i)
            if not r: linha.append("")
            elif r["tipo"] == "Feriado": linha.append(f"{(seg + dt.timedelta(days=i)).strftime('%d/%m')} · {r['tema']}")
            else: linha.append(f"{r['data'].strftime('%d/%m')} · {r['uc']} aula {r['n']} · {r['sa']}\n{r['tema']}")
        ws.append(linha); i = ws.max_row; ws.row_dimensions[i].height = 62
        ws.cell(i, 1).font = B; ws.cell(i, 1).alignment = Alignment(wrap_text=True, vertical="top")
        for k in range(5):
            r = dias.get(k); c = ws.cell(i, k + 2)
            c.font = Font(name=F, size=9, bold=bool(r and r["tipo"] == "Avaliação")); c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = Border(left=thin, right=thin, top=thin, bottom=thin)
            if r: c.fill = fill("ECECEC" if r["tipo"] == "Feriado" else CORES[r["uc"]])
    ws.append([]); ws.append(["Legenda:"] + [f"{u} = {UCS[u][0]}" for u in sorted({k[0] for k in blocos if k[1] == s})][:5])
    leg = sorted({k[0] for k in blocos if k[1] == s})
    for k, u in enumerate(leg[:5]): ws.cell(ws.max_row, k + 2).fill = fill(CORES[u]); ws.cell(ws.max_row, k + 2).font = Font(name=F, size=9)
    if len(leg) > 5:
        ws.append([""] + [f"{u} = {UCS[u][0]}" for u in leg[5:]])
        for k, u in enumerate(leg[5:]): ws.cell(ws.max_row, k + 2).fill = fill(CORES[u]); ws.cell(ws.max_row, k + 2).font = Font(name=F, size=9)
    ws.append(["Negrito = aula de avaliação (entrega da SA)."]); ws.cell(ws.max_row, 1).font = Font(name=F, size=9, italic=True)
    ws.freeze_panes = "B3"

# SAs
ws = wb.create_sheet("Situações de Aprendizagem")
heads = ["SA", "Semestre", "Sigla", "Unidade curricular", "Título", "Estratégia", "Início", "Entrega", "Horas", "Aulas", "Entregável", "Capacidade socioemocional", "Critérios de avaliação (tipo · peso)"]
cab(ws, heads, [10, 9, 7, 28, 34, 16, 11, 11, 7, 7, 46, 28, 90])
for sid, s in sa_info.items():
    crit = "\n".join(f"{i}. {t} ({'dicotômico' if k == 'D' else 'gradual'} · {p})" for i, (t, k, p) in enumerate(s["crit"], 1))
    crit += f"\n5. {s['socio']} (gradual, socioemocional · 10)"
    ws.append([sid, s["sem"], s["uc"], UCS[s["uc"]][0], s["titulo"], s["estrategia"], s["inicio"], s["fim"], s["horas"], s["aulas"], s["entregavel"], s["socio"], crit])
    i = ws.max_row
    for c in ws[i]: c.font = N; c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(i, 7).number_format = ws.cell(i, 8).number_format = "dd/mm/yyyy"
    ws.cell(i, 3).fill = fill(CORES[s["uc"]])
tabela(ws, "tSAs", len(heads), len(sa_info))

# Resumo por UC (fórmulas)
ws = wb.create_sheet("Resumo por UC")
heads = ["Semestre", "Sigla", "Unidade curricular", "Plano: presencial (h)", "Plano: não presencial (h)", "Planejado: presencial (h)", "Planejado: não presencial (h)", "Diferença presencial (h)", "Primeira aula", "Última aula", "Aulas presenciais", "Realizadas", "% realizado"]
cab(ws, heads, [9, 7, 32, 12, 13, 13, 14, 12, 12, 12, 10, 10, 11])
for (uc, sem), b in sorted(blocos.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    ws.append([sem, uc, UCS[uc][0], b["hp"], b["he"]])
    i = ws.max_row
    crit = f'tCronograma[Semestre],$A{i},tCronograma[Sigla],$B{i}'
    ws.cell(i, 6, f'=SUMIFS(tCronograma[Horas],{crit},tCronograma[Modalidade],"Presencial")')
    ws.cell(i, 7, f'=SUMIFS(tCronograma[Horas],{crit},tCronograma[Modalidade],"Não presencial")')
    ws.cell(i, 8, f"=F{i}-D{i}")
    ws.cell(i, 9, f'=_xlfn.MINIFS(tCronograma[Data],{crit},tCronograma[Modalidade],"Presencial")')
    ws.cell(i, 10, f'=_xlfn.MAXIFS(tCronograma[Data],{crit},tCronograma[Modalidade],"Presencial")')
    ws.cell(i, 11, f'=COUNTIFS({crit},tCronograma[Modalidade],"Presencial")')
    ws.cell(i, 12, f'=COUNTIFS({crit},tCronograma[Modalidade],"Presencial",tCronograma[Status],"Realizado")')
    ws.cell(i, 13, f"=IF(K{i}=0,0,L{i}/K{i})")
    for c in ws[i]: c.font = N
    for col in (4, 5): ws.cell(i, col).font = Font(name=F, size=10, color="0000FF")
    ws.cell(i, 9).number_format = ws.cell(i, 10).number_format = "dd/mm/yyyy"; ws.cell(i, 13).number_format = "0%"
    ws.cell(i, 2).fill = fill(CORES[uc])
last = ws.max_row
ws.append(["Total", "", "", f"=SUM(D2:D{last})", f"=SUM(E2:E{last})", f"=SUM(F2:F{last})", f"=SUM(G2:G{last})", f"=SUM(H2:H{last})"])
for c in ws[ws.max_row]: c.font = B
ws.append([]); ws.append(["Valores em azul: carga do quadro de 3 semestres do Plano de Curso SENAI-SP 2023 (p. 23). Demais colunas são fórmulas sobre a aba Cronograma."])
ws.cell(ws.max_row, 1).font = Font(name=F, size=9, italic=True)

# Feriados
ws = wb.create_sheet("Feriados")
cab(ws, ["Data", "Dia", "Feriado", "Cai em dia útil"], [12, 8, 40, 14])
for k, v in sorted(FERIADOS.items()):
    d = D(k); ws.append([d, DIAS[d.weekday()], v, "Sim" if d.weekday() < 5 else "Não"])
    ws.cell(ws.max_row, 1).number_format = "dd/mm/yyyy"
    for c in ws[ws.max_row]: c.font = N
wb.calculation.fullCalcOnLoad = True
wb.save(os.path.join(OUT, "Cronograma_DS_2027-2028.xlsx"))

# ---------- 4. simulação de 20 alunos (fictícios) ----------
rnd = random.Random(2027)
AL = [  # nome, habilidade, frequência, pontualidade, experiência, idade, escolaridade, trabalho, cidade
 ("Ana Beatriz Moreira", .78, .95, .90, "Básica", 17, "Cursando 3ª série do EM", "Não trabalha", "Sertãozinho"),
 ("Lucas Henrique Prado", .62, .90, .75, "Nenhuma", 18, "EM concluído", "Aprendiz", "Sertãozinho"),
 ("Mariana Costa Lima", .90, .97, .95, "Intermediária", 19, "EM concluído", "Trabalha na área", "Ribeirão Preto"),
 ("Gabriel Augusto Nunes", .55, .86, .60, "Nenhuma", 16, "Cursando 2ª série do EM", "Não trabalha", "Pontal"),
 ("Júlia Ferreira Campos", .72, .93, .88, "Básica", 17, "Cursando 3ª série do EM", "Não trabalha", "Sertãozinho"),
 ("Pedro Henrique Salles", .58, .74, .55, "Nenhuma", 20, "EM concluído", "Trabalha fora da área", "Barrinha"),
 ("Larissa Gomes Duarte", .68, .92, .85, "Nenhuma", 17, "Cursando 3ª série do EM", "Não trabalha", "Sertãozinho"),
 ("Matheus Ribeiro Alves", .64, .88, .70, "Básica", 18, "EM concluído", "Aprendiz", "Sertãozinho"),
 ("Isabela Martins Rocha", .88, .96, .93, "Intermediária", 18, "EM concluído", "Não trabalha", "Ribeirão Preto"),
 ("Guilherme Souza Teles", .60, .89, .65, "Básica", 16, "Cursando 2ª série do EM", "Não trabalha", "Pontal"),
 ("Beatriz Oliveira Pinto", .42, .91, .80, "Nenhuma", 17, "Cursando 3ª série do EM", "Não trabalha", "Sertãozinho"),
 ("Rafael Carvalho Dias", .70, .87, .70, "Básica", 21, "EM concluído", "Trabalha fora da área", "Jardinópolis"),
 ("Camila Andrade Freitas", .75, .94, .90, "Nenhuma", 17, "Cursando 3ª série do EM", "Aprendiz", "Sertãozinho"),
 ("Vinícius Barbosa Lopes", .50, .80, .50, "Nenhuma", 19, "EM concluído", "Trabalha fora da área", "Barrinha"),
 ("Letícia Mendes Farias", .66, .90, .82, "Nenhuma", 16, "Cursando 2ª série do EM", "Não trabalha", "Sertãozinho"),
 ("João Vitor Araújo", .85, .93, .85, "Intermediária", 18, "EM concluído", "Aprendiz", "Sertãozinho"),
 ("Yasmin Rodrigues Paiva", .63, .91, .78, "Nenhuma", 17, "Cursando 3ª série do EM", "Não trabalha", "Pontal"),
 ("Enzo Gabriel Cardoso", .57, .84, .60, "Básica", 18, "EM concluído", "Não trabalha", "Sertãozinho"),
 ("Sophia Lacerda Mota", .73, .92, .86, "Básica", 17, "Cursando 3ª série do EM", "Não trabalha", "Ribeirão Preto"),
 ("Felipe Antunes Moura", .60, .85, .40, "Básica", 19, "EM concluído", "Trabalha fora da área", "Sertãozinho"),
]
SAIDA = {14: ("2027-04-09", "Emprego em horário incompatível"), 18: ("2027-09-17", "Mudança de cidade")}
PROG = {"LOG", "BE", "BD", "MOB", "TST", "FE"}
EXPB = {"Nenhuma": 0, "Básica": .04, "Intermediária": .08}
alunos = []
for i, (nome, a, e, c, exp, idade, esc, trab, cid) in enumerate(AL, 1):
    sd = SAIDA.get(i)
    alunos.append(dict(ra=f"2027DS{i:03d}", nome=nome, a=a, e=e, c=c, exp=exp, idade=idade, esc=esc, trab=trab, cid=cid,
                       github=nome.split()[0].lower().replace("ú", "u").replace("í", "i").replace("ã", "a").replace("é", "e") + f"-ds{i:02d}",
                       status="Evadido" if sd else "Concluinte (simulado)", saida=D(sd[0]) if sd else None, motivo=sd[1] if sd else ""))
afin = {(al["ra"], k): rnd.gauss(0, .06) for al in alunos for k in UCS}
def ativo(al, d): return al["saida"] is None or d <= al["saida"]
def skill(al, uc): return al["a"] + afin[(al["ra"], uc)] + (EXPB[al["exp"]] if uc in PROG else 0)
def sig(x): return 1 / (1 + math.exp(-x))
def nivel(x, cortes): return 1 + sum(x >= k for k in cortes)
FRAC = {1: 0, 2: 1 / 3, 3: 2 / 3, 4: 1}

enc = [r for r in rows if r["mod"] == "Presencial"]
freq = []
for r in enc:
    for al in alunos:
        if not ativo(al, r["data"]): continue
        p = min(.985, al["e"] + .03) - (0.03 if r["sem"] == 3 and al["c"] < .6 else 0)
        pres = r["horas"] if rnd.random() < p else 0
        if pres and rnd.random() < .05: pres = r["horas"] - 1
        freq.append(dict(ra=al["ra"], id=r["id"], data=r["data"], sem=r["sem"], uc=r["uc"], sa=r["sa"], semana=r["semana"], prev=r["horas"], pres=pres))

crit_rows, nota_sa, quiz, entrega = [], [], [], []
for sid, s in sa_info.items():
    dif = .48 + rnd.random() * .1
    for al in alunos:
        if not ativo(al, s["fim"]): continue
        sk = skill(al, s["uc"])
        # entrega
        atraso = 0; st = "No prazo"
        if rnd.random() < (1 - al["c"]) * .65:
            atraso = rnd.randint(1, 7); st = "Atrasada"
        if al["c"] < .5 and rnd.random() < .06: st = "Não entregue"; atraso = None
        commits = max(0, int(rnd.gauss(al["c"] * 14 + al["a"] * 10, 3))) if st != "Não entregue" else 0
        entrega.append(dict(ra=al["ra"], sa=sid, prazo=s["fim"], status=st, atraso=atraso, commits=commits))
        def avaliar(bonus, tent, anteriores=None):
            out = []
            for j, (t, k, p) in enumerate(s["crit"], 1):
                cid = f"{sid}-C{j}"
                if anteriores and anteriores[cid]["pontos"] == p:
                    out.append(dict(anteriores[cid], tent=tent)); continue
                x = sk + bonus + rnd.gauss(0, .08)
                if st == "Não entregue" and tent == "Regular": x = -1
                if k == "D":
                    ok = rnd.random() < sig(8 * (x - dif)) * .97 + .02
                    out.append(dict(cid=cid, tipo="Dicotômico", peso=p, res="Atingiu" if ok else "Não atingiu", niv=None, pontos=p if ok else 0, tent=tent))
                else:
                    nv = nivel(x, (dif - .06, dif + .1, dif + .27))
                    out.append(dict(cid=cid, tipo="Gradual", peso=p, res=f"Nível {nv}", niv=nv, pontos=round(p * FRAC[nv], 2), tent=tent))
            cid = f"{sid}-C5"
            v = (al["e"] + al["c"]) / 2 + rnd.gauss(0, .04) + (bonus / 2)
            nv = nivel(v, (.7, .8, .89))
            out.append(dict(cid=cid, tipo="Gradual (socioemocional)", peso=10, res=f"Nível {nv}", niv=nv, pontos=round(10 * FRAC[nv], 2), tent=tent))
            return out
        r1 = avaliar(0, "Regular"); n1 = round(sum(x["pontos"] for x in r1), 1)
        r2 = None; n2 = None
        if n1 < 50:
            r2 = avaliar(.17, "Recuperação", {x["cid"]: x for x in r1}); n2 = round(sum(x["pontos"] for x in r2), 1)
        for x in r1 + (r2 or []): crit_rows.append(dict(x, ra=al["ra"], sa=sid, data=s["fim"]))
        nota_sa.append(dict(ra=al["ra"], sa=sid, uc=s["uc"], sem=s["sem"], horas=s["horas"], n1=n1, n2=n2, nf=max(n1, n2 or 0), rec="Sim" if r2 else "Não"))
        ac = sum(rnd.random() < min(.97, max(.1, .2 + .75 * (sk + rnd.gauss(0, .05)))) for _ in range(10))
        dq = s["inicio"] + (s["fim"] - s["inicio"]) / 2
        quiz.append(dict(ra=al["ra"], sa=sid, data=dq, quiz=f"Quiz {sid}", ac=ac, tot=10))

# situação por UC/semestre
ucres = []
for (uc, sem), b in sorted(blocos.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    fim = max(s["fim"] for sid, s in sa_info.items() if s["uc"] == uc and s["sem"] == sem)
    for al in alunos:
        fr = [f for f in freq if f["ra"] == al["ra"] and f["uc"] == uc and f["sem"] == sem]
        if not fr: continue
        total_prev = sum(r["horas"] for r in enc if r["uc"] == uc and r["sem"] == sem)
        pres = sum(f["pres"] for f in fr)
        pf = pres / total_prev
        ns = [n for n in nota_sa if n["ra"] == al["ra"] and n["uc"] == uc and n["sem"] == sem]
        nota = round(sum(n["nf"] * n["horas"] for n in ns) / sum(n["horas"] for n in ns), 1) if ns else None
        if not ativo(al, fim): sit = "Evadido"
        elif pf < .75: sit = "Reprovado por frequência"
        elif nota is None or nota < 50: sit = "Reprovado por nota"
        else: sit = "Aprovado"
        ucres.append(dict(ra=al["ra"], uc=uc, sem=sem, freq=round(pf, 4), nota=nota, sit=sit))

# ---------- 5. Excel da base de BI ----------
wb = Workbook(); ws = wb.active; ws.title = "Leia-me"
txt = [
 ("Base de BI — Técnico em Desenvolvimento de Sistemas, turma 2027-1 (DADOS FICTÍCIOS)", True),
 ("20 alunos fictícios com o curso inteiro simulado (3 semestres) sobre o cronograma real do material. Substitua pelos dados reais da turma mantendo as colunas.", False),
 ("", False),
 ("Modelo (estrela) para o Power BI", True),
 ("Dimensões: dAluno[RA] · dUC[Chave UC] · dSA[SA] · dCriterio[Critério] · dEncontro[ID encontro]", False),
 ("Fatos: fFrequencia, fAvaliacao, fNotaSA, fQuiz, fEntrega, fSituacaoUC", False),
 ("Relações (1:N): dAluno[RA] → RA de todos os fatos · dSA[SA] → fAvaliacao, fNotaSA, fQuiz, fEntrega · dCriterio[Critério] → fAvaliacao · dEncontro[ID encontro] → fFrequencia · dUC[Chave UC] → dSA, dEncontro, fSituacaoUC", False),
 ("Crie uma tabela de datas (CALENDARAUTO) e relacione com dEncontro[Data] para análises por semana e mês.", False),
 ("", False),
 ("Medidas DAX sugeridas", True),
 ("Frequência % = DIVIDE(SUM(fFrequencia[Horas presentes]), SUM(fFrequencia[Horas previstas]))", False),
 ("Nota média SA = AVERAGE(fNotaSA[Nota final])", False),
 ("Critérios atingidos % = DIVIDE(CALCULATE(COUNTROWS(fAvaliacao), fAvaliacao[Resultado] = \"Atingiu\", fAvaliacao[Tentativa] = \"Regular\"), CALCULATE(COUNTROWS(fAvaliacao), fAvaliacao[Tipo] = \"Dicotômico\", fAvaliacao[Tentativa] = \"Regular\"))", False),
 ("Nível médio socioemocional = CALCULATE(AVERAGE(fAvaliacao[Nível]), fAvaliacao[Tipo] = \"Gradual (socioemocional)\", fAvaliacao[Tentativa] = \"Regular\")", False),
 ("Quiz % = DIVIDE(SUM(fQuiz[Acertos]), SUM(fQuiz[Questões]))", False),
 ("Entregas no prazo % = DIVIDE(CALCULATE(COUNTROWS(fEntrega), fEntrega[Status] = \"No prazo\"), COUNTROWS(fEntrega))", False),
 ("Aprovação % = DIVIDE(CALCULATE(COUNTROWS(fSituacaoUC), fSituacaoUC[Situação] = \"Aprovado\"), CALCULATE(COUNTROWS(fSituacaoUC), fSituacaoUC[Situação] <> \"Evadido\"))", False),
 ("Alunos em atenção = COUNTROWS(FILTER(VALUES(dAluno[RA]), [Frequência %] < 0.75 || [Nota média SA] < 50))", False),
 ("Evasão % = DIVIDE(CALCULATE(COUNTROWS(dAluno), dAluno[Status] = \"Evadido\"), COUNTROWS(dAluno))", False),
 ("", False),
 ("Regras usadas na simulação", True),
 ("Nota da SA de 0 a 100: critérios dicotômicos somam o peso se atingidos; graduais e socioemocional valem 0, 1/3, 2/3 ou o peso inteiro nos níveis 1 a 4 (MSEP, tradução de desempenho em notas).", False),
 ("Nota abaixo de 50 gera recuperação paralela (Tentativa = Recuperação); vale a maior nota. Aprovação na UC: nota ≥ 50 e frequência ≥ 75%. Confirme os limites no regimento SENAI-SP.", False),
 ("Nomes, RAs, cidades e resultados são fictícios.", False),
]
for t, neg in txt:
    ws.append([t]); ws.cell(ws.max_row, 1).font = Font(name=F, size=12 if neg else 10, bold=neg)
ws.column_dimensions["A"].width = 150

def folha(nome, heads, larg, dados, fmt=None):
    w = wb.create_sheet(nome); cab(w, heads, larg)
    for d in dados:
        w.append(d)
    for row in w.iter_rows(min_row=2):
        for c in row: c.font = N
    for col, f in (fmt or {}).items():
        for c in w[col][1:]: c.number_format = f
    tabela(w, nome, len(heads), len(dados), "TableStyleLight9")
    return w

folha("dAluno", ["RA", "Nome", "Idade", "Escolaridade", "Situação de trabalho", "Experiência prévia", "Cidade", "GitHub", "Status", "Data de saída", "Motivo da saída"],
      [11, 26, 7, 24, 22, 16, 14, 18, 20, 12, 30],
      [[a["ra"], a["nome"], a["idade"], a["esc"], a["trab"], a["exp"], a["cid"], a["github"], a["status"], a["saida"], a["motivo"]] for a in alunos], {"J": "dd/mm/yyyy"})
folha("dUC", ["Chave UC", "Sigla", "Unidade curricular", "Módulo", "Semestre", "Período", "Horas presenciais", "Horas não presenciais"],
      [10, 7, 34, 13, 9, 9, 10, 12],
      [[f"{uc}-S{sem}", uc, UCS[uc][0], UCS[uc][1], sem, SEMESTRES[sem]["periodo"], b["hp"], b["he"]] for (uc, sem), b in sorted(blocos.items(), key=lambda kv: (kv[0][1], kv[0][0]))])
folha("dSA", ["SA", "Chave UC", "Sigla", "Semestre", "Título", "Estratégia", "Início", "Entrega", "Horas", "Capacidade socioemocional"],
      [10, 10, 7, 9, 36, 16, 11, 11, 7, 30],
      [[s["id"], f"{s['uc']}-S{s['sem']}", s["uc"], s["sem"], s["titulo"], s["estrategia"], s["inicio"], s["fim"], s["horas"], s["socio"]] for s in sa_info.values()], {"G": "dd/mm/yyyy", "H": "dd/mm/yyyy"})
dc = []
for s in sa_info.values():
    for j, (t, k, p) in enumerate(s["crit"], 1): dc.append([f"{s['id']}-C{j}", s["id"], j, t, "Dicotômico" if k == "D" else "Gradual", "Técnica", p])
    dc.append([f"{s['id']}-C5", s["id"], 5, s["socio"], "Gradual (socioemocional)", "Socioemocional", 10])
folha("dCriterio", ["Critério", "SA", "Nº", "Descrição", "Tipo", "Capacidade", "Peso"], [13, 10, 5, 80, 22, 14, 7], dc)
folha("dEncontro", ["ID encontro", "Chave UC", "Sigla", "SA", "Semestre", "Semana", "Data", "Tema", "Tipo", "Horas"],
      [11, 10, 7, 10, 9, 8, 11, 60, 18, 7],
      [[r["id"], f"{r['uc']}-S{r['sem']}", r["uc"], r["sa"], r["sem"], r["semana"], r["data"], r["tema"], r["tipo"], r["horas"]] for r in enc], {"G": "dd/mm/yyyy"})
folha("fFrequencia", ["RA", "ID encontro", "Data", "Chave UC", "Semana", "Horas previstas", "Horas presentes"],
      [11, 11, 11, 10, 8, 10, 10],
      [[f["ra"], f["id"], f["data"], f"{f['uc']}-S{f['sem']}", f["semana"], f["prev"], f["pres"]] for f in freq], {"C": "dd/mm/yyyy"})
folha("fAvaliacao", ["RA", "SA", "Critério", "Data", "Tentativa", "Tipo", "Resultado", "Nível", "Peso", "Pontos"],
      [11, 10, 13, 11, 13, 22, 12, 7, 7, 8],
      [[x["ra"], x["sa"], x["cid"], x["data"], x["tent"], x["tipo"], x["res"], x["niv"], x["peso"], x["pontos"]] for x in crit_rows], {"D": "dd/mm/yyyy"})
folha("fNotaSA", ["RA", "SA", "Chave UC", "Nota regular", "Nota recuperação", "Nota final", "Fez recuperação"],
      [11, 10, 10, 11, 13, 10, 13],
      [[n["ra"], n["sa"], f"{n['uc']}-S{n['sem']}", n["n1"], n["n2"], n["nf"], n["rec"]] for n in nota_sa])
folha("fQuiz", ["RA", "SA", "Quiz", "Data", "Acertos", "Questões"], [11, 10, 16, 11, 8, 9],
      [[q["ra"], q["sa"], q["quiz"], q["data"], q["ac"], q["tot"]] for q in quiz], {"D": "dd/mm/yyyy"})
folha("fEntrega", ["RA", "SA", "Prazo", "Status", "Dias de atraso", "Commits"], [11, 10, 11, 13, 12, 9],
      [[e["ra"], e["sa"], e["prazo"], e["status"], e["atraso"], e["commits"]] for e in entrega], {"C": "dd/mm/yyyy"})
folha("fSituacaoUC", ["RA", "Chave UC", "Frequência", "Nota final UC", "Situação"], [11, 10, 11, 12, 24],
      [[u["ra"], f"{u['uc']}-S{u['sem']}", u["freq"], u["nota"], u["sit"]] for u in ucres], {"C": "0.0%"})
wb.save(os.path.join(OUT, "BI_DS2027_base_ficticia.xlsx"))

# ---------- 6. arquivos do painel (JSON {rows, meta}) ----------
AQUI = os.path.dirname(os.path.abspath(__file__))
PDIR = os.path.join(AQUI, "painel"); os.makedirs(PDIR, exist_ok=True)
META = [dict(label="gerar.py", value=open(os.path.join(AQUI, "gerar.py"), encoding="utf-8").read(), type="code", lang="python"),
        dict(label="curriculo.py", value=open(os.path.join(AQUI, "curriculo.py"), encoding="utf-8").read(), type="code", lang="python"),
        dict(label="Observação", value="Alunos, frequências, notas, quizzes e entregas simulados com random.Random(2027) sobre o cronograma do curso. Dados fictícios.")]
def salvar(nome, linhas):
    with open(os.path.join(PDIR, nome), "w", encoding="utf-8") as fh:
        json.dump(dict(rows=linhas, meta=META), fh, ensure_ascii=False, separators=(",", ":"))
salvar("alunos.json", [dict(ra=a["ra"], nome=a["nome"], status=a["status"], data_saida=a["saida"].isoformat() if a["saida"] else None,
                            motivo_saida=a["motivo"] or None, experiencia=a["exp"], trabalho=a["trab"], escolaridade=a["esc"], cidade=a["cid"]) for a in alunos])
salvar("situacao_uc.json", [dict(ra=u["ra"], chave_uc=f"{u['uc']}-S{u['sem']}", semestre=u["sem"], sigla=u["uc"], uc=UCS[u["uc"]][0],
                                 frequencia=u["freq"], nota_final_uc=u["nota"], situacao=u["sit"]) for u in ucres])
cs = defaultdict(lambda: [0, 0]); so = {}
for x in crit_rows:
    if x["tent"] != "Regular": continue
    if x["tipo"] == "Dicotômico": c = cs[(x["ra"], x["sa"])]; c[0] += x["res"] == "Atingiu"; c[1] += 1
    elif x["tipo"].startswith("Gradual (socio"): so[(x["ra"], x["sa"])] = x["niv"]
qz = {(q["ra"], q["sa"]): q for q in quiz}; en = {(e["ra"], e["sa"]): e for e in entrega}
lin = []
for n in nota_sa:
    k = (n["ra"], n["sa"]); s = sa_info[n["sa"]]
    lin.append(dict(ra=n["ra"], sa=n["sa"], titulo_sa=s["titulo"], chave_uc=f"{n['uc']}-S{n['sem']}", semestre=n["sem"], sigla=n["uc"],
                    data_entrega=s["fim"].isoformat(), nota_regular=n["n1"], nota_final=n["nf"], recuperacao=n["rec"],
                    criterios_atingidos=cs[k][0], criterios_dicotomicos=cs[k][1], nivel_socio=so.get(k),
                    quiz_acertos=qz[k]["ac"], quiz_questoes=qz[k]["tot"], entrega=en[k]["status"], dias_atraso=en[k]["atraso"], commits=en[k]["commits"]))
salvar("notas_sa.json", lin)
fw = defaultdict(lambda: [0, 0])
for f in freq: x = fw[(f["ra"], f["sem"], f["semana"])]; x[0] += f["pres"]; x[1] += f["prev"]
salvar("freq_semana.json", [dict(ra=k[0], semestre=k[1], semana=k[2], horas_presentes=v[0], horas_previstas=v[1]) for k, v in sorted(fw.items())])

# ---------- relatório ----------
for s in (1, 2, 3):
    pr = [r for r in rows if r["sem"] == s and r["mod"] == "Presencial"]
    print(f"S{s}: {len(pr)} aulas, {sum(r['horas'] for r in pr)} h, {min(r['data'] for r in pr)} a {max(r['data'] for r in pr)}")
for (uc, sem), b in sorted(blocos.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    pr = [r for r in rows if r["uc"] == uc and r["sem"] == sem and r["mod"] == "Presencial"]
    print(f"  {uc}-S{sem}: {len(pr)} aulas {min(r['data'] for r in pr)} → {max(r['data'] for r in pr)}")
print("linhas cronograma", len(rows), "freq", len(freq), "aval", len(crit_rows), "notasSA", len(nota_sa))
from collections import Counter
print(Counter(u["sit"] for u in ucres))
print({f: os.path.getsize(os.path.join(PDIR, f)) for f in os.listdir(PDIR)})
