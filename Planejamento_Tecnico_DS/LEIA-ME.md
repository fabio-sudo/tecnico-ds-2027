# Planejamento Técnico em Desenvolvimento de Sistemas — SENAI

**Entrega 1 — análise documental e estrutura do planejamento** · 15/12/2026 · Status: **Aguardando validação**

## Itens da entrega 1

| Nº | Item | Onde está |
|---|---|---|
| 1 | Análise do Plano de Curso | `01_Analise_Curricular/01_Analise_Plano_de_Curso.md` |
| 2 | Análise das exigências pedagógicas da MSEP | `01_Analise_Curricular/02_Analise_MSEP.md` |
| 3 | Matriz curricular completa | `01_Analise_Curricular/03_Matriz_Curricular.md` e `Matriz_Curricular_e_Rastreabilidade.xlsx` |
| 4 | Mapeamento das capacidades e conhecimentos | `Matriz_Curricular_e_Rastreabilidade.xlsx` (abas Capacidades, Conhecimentos, Rastreabilidade_*) |
| 5 | Distribuição oficial das cargas horárias | `03_Matriz_Curricular.md` e abas Carga_Horaria_3S/4S |
| 6 | Proposta de sequência tecnológica | `01_Analise_Curricular/05_Sequencia_Tecnologica.md` |
| 7 | Cronograma mestre preliminar | `02_Calendario_e_Cronograma/` (3S adotado em 15/12/2026; 4S só como referência) |
| 8 | Estrutura das fontes de dados para o Power BI | `07_Power_BI/` (fontes) e `07_Power_BI/Dashboard/Painel_Planejamento_DS.pbip` (projeto do painel, testado em 15/12/2026) |
| 9 | Informações pendentes | `01_Analise_Curricular/04_Divergencias_e_Pendencias.md` |
| 10 | Proposta do plano de ensino de LOG | `04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Plano_de_Ensino/` e `Situacoes_de_Aprendizagem/` |

## Convenções

- **PC** = Plano de Curso (SENAI-SP, 2023); **MSEP** = Metodologia SENAI de Educação Profissional (2019). Toda definição pedagógica cita documento e página.
- **Categorias:** Oficial (transcrito do PC) · Orientação MSEP · Proposta da equipe · Atualização tecnológica sugerida (escolha do projeto ou enriquecimento).
- **Datas:** o cronograma tem `DataPrevista` vazia (sem calendário oficial) e `DataSimulada` (hipótese).
- **Dados de alunos:** nenhum. `FatoAvaliacoes` está vazia.
- **Gabaritos:** sempre em `Material_do_Docente/Gabaritos`, nunca no material do aluno.

## Como regenerar

Os arquivos gerados vêm dos scripts em `../_fontes` (executar com Python, nesta ordem): `extrair_ementas.py`, `gerar_cronograma.py`, `gerar_matriz.py`, `gerar_powerbi.py`, `gerar_pbip.py`, `gerar_plano_log.py`, `gerar_estrutura.py`; depois `recalcular_excel.ps1` nas planilhas com fórmulas.

**Materiais da Aula 1 de LOG.** Dados fictícios da SA1 em `sa1_dados.py`. Arquivos do draw.io: `drawio_a001.py`. Telas reais do draw.io e imagens dos diagramas: `capturas_drawio.py` (Playwright com o Edge instalado; precisa de internet). Figuras da AT02: `figuras_at02.py`. Registro da diagnóstica: `gerar_registro_diagnostico.py` (depois `recalcular_excel.ps1`). Slides: `node slides_log_a001.js` (Node com pptxgenjs; `npm install` em `_fontes` na primeira vez); PDF dos slides sem as anotações: `exportar_pptx_pdf.ps1` (PowerPoint). PDFs dos textos: `python gerar_pdfs_aula.py <pasta da aula> <arquivos .md>` (usa o Microsoft Edge). Os textos `.md` da aula são editados à mão; refaça os PDFs depois de editar.

**Painel do Power BI.** Abra `07_Power_BI/Dashboard/Painel_Planejamento_DS.pbip` no Power BI Desktop e clique em *Atualizar*. Os parâmetros `CaminhoBase` e `CaminhoCronograma` guardam o caminho completo das planilhas: se a pasta do projeto mudar de lugar, ajuste-os em *Transformar dados > Editar parâmetros* (ou rode de novo `gerar_pbip.py`). Detalhes em `07_Power_BI/Dashboard/Especificacao_e_Montagem.md`.