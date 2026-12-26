# Aula 11 — JSON: salvar e carregar os objetos

[← Aula 10](../Aula_010/README.md) · [Programação Back-End](../README.md) · [Aula 12 →](../Aula_012/README.md)

**Aprovada** · v0.1 · 26/12/2026 · BE-A011 · aula 5 de 6 da [SA2](../Situacoes_de_Aprendizagem/BE-SA2.md) (Uma oficina, muitos equipamentos)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **ler** o projeto de outra pessoa e dizer o que é comum e o que é próprio de cada tipo;
- **reconhecer** as partes de um JSON e **apontar** a regra quebrada num arquivo com defeito;
- **gravar** uma lista de objetos num arquivo e **carregar** de volta;
- **explicar** por que um dado não voltou do arquivo, olhando o construtor;
- **tratar** o arquivo com erro com `try` e `catch`, sem perder os dados;
- **transformar** um objeto com regras numa ficha só com dados, e a ficha no objeto;
- **entregar**, em dupla, uma oficina que guarda e recupera as ordens.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_011.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 25 | O caminho de hoje (2); a frase com mais vermelhos (3); AT01, ler o projeto de outra pessoa (18); o programa esquece (2) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--ler-o-projeto-de-outra-pessoa-25-min--slides-1-a-7) |
| E2 | 27 | O que é um JSON (7); AT02, o fiscal de JSON (18); onde a gente tropeçou (2) | [abrir (slides 8 a 14)](Material_do_Docente/Guia_do_Docente.md#e2--o-fiscal-de-json-27-min--slides-8-a-14) |
| E3 | 33 | AT03, o jogo que lembra (30); dois programas, um arquivo (3) | [abrir (slides 15 a 22)](Material_do_Docente/Guia_do_Docente.md#e3--o-jogo-que-lembra-33-min--slides-15-a-22) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 30 | AT04, o save estragado (28); a regra do dia (2) | [abrir (slides 24 a 31)](Material_do_Docente/Guia_do_Docente.md#e4--o-save-estragado-30-min--slides-24-a-31) |
| E5 | 88 | O pedido (2); do treino para a oficina (2); a ordem vira ficha (2); quem cuida do arquivo e quem digita (2); AT05 (80) | [abrir (slides 32 a 47)](Material_do_Docente/Guia_do_Docente.md#e5--a-oficina-não-esquece-em-dupla-88-min--slides-32-a-47) |
| E6 | 22 | Passa ou não passa? (5); resumo (4); semáforo da aula e da dupla (6); próxima aula (4); sair da conta (3) | [abrir (slides 48 a 52)](Material_do_Docente/Guia_do_Docente.md#e6--passa-ou-não-passa-e-o-fechamento-22-min--slides-48-a-52) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_011.md).

| Atividade | Tipo |
|---|---|
| AT01 — Devolutiva da BE-NP1b: ler o projeto de outra pessoa e contar o que entendeu | Atividade em dupla ou equipe |
| AT02 — O jogo do fiscal de JSON: achar a regra quebrada em seis arquivos (papel e Visual Studio) | Atividade em dupla ou equipe |
| AT03 — O jogo que lembra: gravar uma lista de objetos em JSON e carregar de volta | Atividade prática guiada |
| AT04 — O save estragado: tratar o arquivo com erro e descobrir o que volta dele | Atividade prática guiada |
| AT05 — A oficina não esquece: guardar e recuperar as ordens, em dupla | Desafio profissional |
| AT06 — A tabela que veio de outro programa: criar a classe que combina com um JSON pronto | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com o código para completar | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_011.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_011.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_011.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_011.pdf`, `Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 10 é entregue só à dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | p. 48 |

**Conhecimentos:** 2.3 Padrão JSON; 2.3.1 Sintaxe básica; 2.3.2 Tipos de dados; 2.3.3 Formatação; 2.3.4 Coleção de objetos JSON; 8.6 Manipulação de dados utilizando JSON.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_011.md`
- `Atividades/Atividades_Aula_011.pdf`
- `Avaliacao/Criterios_e_Instrumentos_Aula_011.md`
- `Codigo_Fonte/AT01_ProjetoParaLer/AT01_ProjetoParaLer.csproj`
- `Codigo_Fonte/AT01_ProjetoParaLer/Personagens/Chef.cs`
- `Codigo_Fonte/AT01_ProjetoParaLer/Personagens/Confeiteira.cs`
- `Codigo_Fonte/AT01_ProjetoParaLer/Personagens/Garcom.cs`
- `Codigo_Fonte/AT01_ProjetoParaLer/Personagens/Personagem.cs`
- `Codigo_Fonte/AT01_ProjetoParaLer/Program.cs`
- `Codigo_Fonte/AT02_FiscalDeJson/AT02_FiscalDeJson.csproj`
- `Codigo_Fonte/AT02_FiscalDeJson/Program.cs`
- `Codigo_Fonte/AT02_FiscalDeJson/saves/A.json`
- `Codigo_Fonte/AT02_FiscalDeJson/saves/B.json`
- `Codigo_Fonte/AT02_FiscalDeJson/saves/C.json`
- `Codigo_Fonte/AT02_FiscalDeJson/saves/D.json`
- `Codigo_Fonte/AT02_FiscalDeJson/saves/E.json`
- `Codigo_Fonte/AT02_FiscalDeJson/saves/F.json`
- `Codigo_Fonte/AT03_JogoSalvo/AT03_JogoSalvo.csproj`
- `Codigo_Fonte/AT03_JogoSalvo/Program.cs`
- `Codigo_Fonte/AT03_JogoSalvo/Saves/JogoSalvo.cs`
- `Codigo_Fonte/AT03_JogoSalvo/exemplos/tres_jogos.json`
- `Codigo_Fonte/AT03_JogoSalvo/exemplos/tres_jogos_sem_virgula.json`
- `Codigo_Fonte/AT05_Arquivos/Arquivos/ArquivoDeOrdens.cs`
- `Codigo_Fonte/AT05_Arquivos/Arquivos/OrdemGravada.cs`
- `Codigo_Fonte/AT06_TabelaDoCampeonato/AT06_TabelaDoCampeonato.csproj`
- `Codigo_Fonte/AT06_TabelaDoCampeonato/Program.cs`
- `Codigo_Fonte/AT06_TabelaDoCampeonato/campeonato.json`
- `Codigo_Fonte/Exemplo_LeiturasDaPrensa/Exemplo_LeiturasDaPrensa.csproj`
- `Codigo_Fonte/Exemplo_LeiturasDaPrensa/Program.cs`
- `Codigo_Fonte/Exemplo_LeiturasDaPrensa/Sensores/Leitura.cs`
- `Codigo_Fonte/Exemplo_LeiturasDaPrensa/leituras.json`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/AT02_FiscalDeJson_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/saves/A.json`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/saves/B.json`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/saves/C.json`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/saves/D.json`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/saves/E.json`
- `Material_do_Docente/Gabaritos/Codigo/AT02_FiscalDeJson_solucao/saves/F.json`
- `Material_do_Docente/Gabaritos/Codigo/AT03_JogoSalvo_solucao/AT03_JogoSalvo_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_JogoSalvo_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_JogoSalvo_solucao/Saves/JogoSalvo.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_JogoSalvo_solucao/saves.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SaveEstragado_solucao/AT04_SaveEstragado_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SaveEstragado_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SaveEstragado_solucao/Saves/JogoSalvo.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SaveEstragado_solucao/saves.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_TabelaDoCampeonato_solucao/AT06_TabelaDoCampeonato_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_TabelaDoCampeonato_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_TabelaDoCampeonato_solucao/Times/TimeNaTabela.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_TabelaDoCampeonato_solucao/campeonato.json`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Arquivos/ArquivoDeOrdens.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Arquivos/OrdemGravada.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Inspecoes/IInspecionavel.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Inspecoes/QuadroDeFerramentas.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/ordens.json`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Arquivos/ArquivoDeOrdens.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Arquivos/OrdemGravada.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Inspecoes/IInspecionavel.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Inspecoes/QuadroDeFerramentas.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/ordens.json`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_011.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Inspecoes/IInspecionavel.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Inspecoes/QuadroDeFerramentas.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula10/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/arquivo_com_erro.png`
- `img/esquece_e_lembra.png`
- `img/ida_e_volta.png`
- `img/o_que_volta.png`
- `img/ordem_vira_ficha.png`
- `img/partes_do_json.png`
- `img/seis_aulas_sa2.png`
- `img/tres_pastas.png`
- `img/vs_arquivo_no_projeto.png`
- `img/vs_excecao_json.png`
- `img/vs_virgula_esquecida.png`

</details>
