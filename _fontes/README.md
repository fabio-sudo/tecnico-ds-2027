# Programas que geram os materiais

[← Início do repositório](../README.md)

**Para dar aula, você não precisa abrir esta pasta.** Ela serve para quem produz ou corrige o material.

## Ordem para refazer os documentos

Execute com Python, nesta pasta:

| Ordem | Programa | O que refaz |
|---|---|---|
| 1 | `extrair_ementas.py` | Ementas do Plano de Curso (precisa do PDF oficial) |
| 2 | `gerar_cronograma.py` | Cronogramas |
| 3 | `gerar_matriz.py` | Matriz curricular e rastreabilidade |
| 4 | `gerar_powerbi.py` | Base de dados do Power BI |
| 5 | `gerar_pbip.py` | Projeto do painel do Power BI |
| 6 | `gerar_plano_log.py` | Plano de ensino e situações de aprendizagem de Lógica |
| 7 | `gerar_estrutura.py` | Histórico, índices, páginas das unidades curriculares e **trilha do docente** |
| 8 | `recalcular_excel.ps1` | Valores das planilhas com fórmulas (usa o Excel) |
| 9 | `conferir_links.py` | Confere todos os links das páginas |

Depois de aprovar ou produzir uma aula, atualize `proposta_log.py` (`PRODUCAO_AULAS`) e o histórico em `gerar_powerbi.py`, e rode os passos 4, 7, 8 e 9.

## Materiais de uma aula

| O que | Programas |
|---|---|
| Programas em C# testados | `codigo_a003.py` a `codigo_a009.py` |
| Diagramas do draw.io | `drawio_a001.py` e os seguintes, com `drawio_fluxo.py` |
| Telas reais das ferramentas | `capturas_*.py`, `telas_*.py` e `capturar_janela.ps1` |
| Slides de Lógica | `slides_log_a001.js` a `slides_log_a020.js` (Node com pptxgenjs; `npm install` na primeira vez) |
| Slides de Back-End | `slides_be_a001.js` a `slides_be_a021.js`, com a base comum `slides_base.js` |
| Programas, planilha, figuras e telas da Aula 1 de Back-End | `codigo_be_a001.py`, `planilha_be_a001.py`, `figuras_be_a001.py` e `telas_be_a001.py` |
| Programas, figuras e telas da Aula 2 de Back-End | `codigo_be_a002.py`, com a base comum `codigo_be_base.py`; `figuras_be_a002.py` e `telas_be_a002.py` |
| Programas, figuras e telas da Aula 3 de Back-End | `codigo_be_a003.py`, com a base comum `codigo_be_base.py`; `figuras_be_a003.py` e `telas_be_a003.py` |
| Programas, figuras e telas da Aula 4 de Back-End | `codigo_be_a004.py`, com a base comum `codigo_be_base.py`; `figuras_be_a004.py` e `telas_be_a004.py` |
| Programas, diagramas, figuras e telas da Aula 5 de Back-End | `codigo_be_a005.py`, com a base comum `codigo_be_base.py`; `drawio_be_a005.py` (os `.drawio` saem do código), `capturas_be_a005.py` (telas do draw.io) e `figuras_be_a005.py` |
| Programas, diagramas, figuras e telas da Aula 6 de Back-End | `codigo_be_a006.py` (também testa os erros da prova e o conferidor), `drawio_be_a006.py`, `capturas_be_a006.py` e `figuras_be_a006.py` |
| Programas, diagramas, figuras e telas da Aula 7 de Back-End | `codigo_be_a007.py` (também executa o roteiro de Git da dupla), `drawio_be_a007.py`, `capturas_be_a007.py`, `telas_be_a007.py` e `figuras_be_a007.py` |
| Programas, diagramas, figuras e telas da Aula 8 de Back-End | `codigo_be_a008.py` (também executa o roteiro de Git da dupla), `drawio_be_a008.py`, `capturas_be_a008.py`, `telas_be_a008.py` e `figuras_be_a008.py` |
| Programas, diagramas, figuras e telas da Aula 9 de Back-End | `codigo_be_a009.py` (também executa o roteiro de Git da dupla), `drawio_be_a009.py`, `telas_be_a009.py` e `figuras_be_a009.py` |
| Programas, figuras, cartas e telas da Aula 10 de Back-End | `codigo_be_a010.py` (também executa o roteiro de Git da dupla), `telas_be_a010.py` e `figuras_be_a010.py` |
| Programas, figuras e telas da Aula 11 de Back-End | `codigo_be_a011.py` (também executa o roteiro de Git da dupla), `telas_be_a011.py` e `figuras_be_a011.py` |
| Programas, diagramas, figuras, telas e conferidor da Aula 12 de Back-End | `codigo_be_a012.py` (também executa o roteiro de Git da dupla e testa o conferidor), `drawio_be_a012.py`, `figuras_be_a012.py` e `capturas_be_a012.py` |
| Servidores, figuras, kit, cartões e telas do navegador da Aula 13 de Back-End | `codigo_be_a013.py` (gera, compila e testa os dois servidores), `figuras_be_a013.py` (figuras, kit da lanchonete e cartões da linha do tempo), `navegador_f12.py` e `capturas_be_a013.py` (ligam o servidor e fotografam o navegador com o F12 aberto) |
| API, figuras, kit e telas do Postman da Aula 14 de Back-End | `codigo_be_a014.py` (gera, compila e testa a API e os arquivos `.http`), `figuras_be_a014.py` (figuras e kit da secretaria), `postman_sem_conta.py` e `capturas_be_a014.py` (abrem o Postman num perfil vazio, **sem conta**, enviam os pedidos e fotografam) |
| Portal, arquivos, figuras, jogo e telas do Insomnia da Aula 15 de Back-End | `arquivos_be_a015.py` (escudo, vídeo, PDF e planilha fictícios), `codigo_be_a015.py` (gera, compila e testa o portal), `figuras_be_a015.py` (figuras, kit do jogo e quadro de consulta), `insomnia_sem_conta.py` e `capturas_be_a015.py` (abrem o Insomnia num perfil vazio, **sem conta**, e o Edge com o F12) |
| API de duas portas, fichas XML, figuras, kit e telas da Aula 16 de Back-End | `codigo_be_a016.py` (gera, compila e testa a API; `conferir` testa a AT08 e a recuperação), `figuras_be_a016.py` (figuras e kit Monte o Pedido) e `capturas_be_a016.py` (Insomnia num perfil vazio, **sem conta**, e o Edge) |
| Projetos ASP.NET Core, figuras, kit e telas da Aula 17 de Back-End | `codigo_be_a017.py` (compila, liga e testa os projetos; `laboratorio` provoca os erros comuns; `gerar` escreve as pastas da aula), `figuras_be_a017.py` (figuras e kit Quem Cuida Disso?) e `capturas_be_a017.py` (Visual Studio, Terminal, Edge e Insomnia, **sem conta**) |
| API da prova, parecer, figuras, cartões e telas da Aula 18 de Back-End | `codigo_be_a018.py` (compila, liga e faz os seis cartões da prova; provoca os erros comuns; `gerar` escreve as pastas da aula), `parecer_be_a018.py` (modelo, folha e parecer de exemplo em Word e PDF), `figuras_be_a018.py` (figuras, kit e cartões) e `capturas_be_a018.py` (Edge e Insomnia, **sem conta**) |
| APIs, figuras, kit e telas da Aula 19 de Back-End | `codigo_be_a019.py` (cria os projetos pelo modelo, compila, liga, envia os pedidos, provoca os erros comuns e faz o caminho do Git com duas pessoas; `gerar` escreve as pastas da aula), `figuras_be_a019.py` (figuras e kit do quadro) e `capturas_be_a019.py` (Visual Studio, Edge e janela do servidor) |
| APIs, figuras, kit e telas da Aula 20 de Back-End | `codigo_be_a020.py` (compila, liga, envia os pedidos, provoca os erros comuns e faz o revezamento no Git com duas pessoas; `gerar` escreve as pastas da aula), `figuras_be_a020.py` (figuras e kit do método) e `capturas_be_a020.py` (Postman sem conta) |
| APIs, figuras, kit e telas da Aula 21 de Back-End | `codigo_be_a021.py` (compila, liga, envia os pedidos, provoca os erros comuns e faz o revezamento no Git com duas pessoas; `gerar` escreve as pastas da aula), `figuras_be_a021.py` (figuras e kit do balcão) e `capturas_be_a021.py` (Postman sem conta) |
| Conferência das telas citadas nos textos de Back-End com as execuções reais | `confere_textos_be.py` |
| PDF dos slides sem anotações | `exportar_pptx_pdf.ps1` (usa o PowerPoint) |
| PDF dos textos | `gerar_pdfs_aula.py <pasta da aula> <arquivos .md>` (usa o Microsoft Edge) |

Os textos `.md` das aulas são escritos à mão. Depois de editar um deles, refaça o PDF.

## Painel do Power BI

Abra `Planejamento_Tecnico_DS/07_Power_BI/Dashboard/Painel_Planejamento_DS.pbip` no Power BI Desktop e clique em **Atualizar**. Os parâmetros `CaminhoBase` e `CaminhoCronograma` guardam o caminho completo das planilhas: se a pasta do projeto mudar de lugar, ajuste-os em **Transformar dados > Editar parâmetros** ou rode `gerar_pbip.py` de novo.
