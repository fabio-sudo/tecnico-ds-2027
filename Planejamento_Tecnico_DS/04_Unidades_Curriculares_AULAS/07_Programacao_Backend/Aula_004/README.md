# Aula 4 — Enumerações e organização em pacotes: a ordem de serviço

[← Aula 3](../Aula_003/README.md) · [Programação Back-End](../README.md) · [Aula 5 →](../Aula_005/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A004 · aula 4 de 6 da [SA1](../Situacoes_de_Aprendizagem/BE-SA1.md) (Da planilha ao objeto: o cadastro da oficina)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **criar** uma lista fechada de valores (`enum`) e usar no lugar de um texto livre;
- **mostrar** na tela um texto com acento para cada valor da lista;
- **guardar** um objeto dentro de outro e chegar aos dados dele;
- **recusar** um pedido feito na hora errada, com o motivo;
- **organizar** o projeto em pastas e namespaces, com um arquivo para cada classe;
- **criar** a classe `OrdemDeServico`, com o status em lista fechada e o técnico obrigatório.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_004.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 12 | O caminho de hoje e a frase do semáforo (2); a prensa que sumiu da conta (4); pasta `BE\Aula04` (6) | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--a-prensa-que-sumiu-da-conta-12-min--slides-1-a-5) |
| E2 | 21 | AT01, quem joga no gol? (13); o ajuste da Aula 3 (8) | [abrir (slides 6 a 10)](Material_do_Docente/Guia_do_Docente.md#e2--o-que-ficou-da-aula-3-21-min--slides-6-a-10) |
| E3 | 22 | AT02, o quadro de missões (15); lista fechada, dois motivos para recusar (7) | [abrir (slides 11 a 15)](Material_do_Docente/Guia_do_Docente.md#e3--o-quadro-de-missões-22-min--slides-11-a-15) |
| E4 | 34 | Escrever, usar e mostrar a lista (7); AT03, a lista fechada (27) | [abrir (slides 16 a 25)](Material_do_Docente/Guia_do_Docente.md#e4--a-lista-fechada-no-código-34-min--slides-16-a-25) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 40 | Uma ficha dentro da outra, a hora certa, as gavetas e a demonstração do show (10); AT04, o quadro no código e nas gavetas (30) | [abrir (slides 27 a 36)](Material_do_Docente/Guia_do_Docente.md#e5--a-hora-certa-e-as-gavetas-40-min--slides-27-a-36) |
| E6 | 78 | A ordem 102, o caminho da ordem e a correspondência com o treino (5); AT05, a ordem de serviço (73) | [abrir (slides 37 a 48)](Material_do_Docente/Guia_do_Docente.md#e6--a-ordem-de-serviço-78-min--slides-37-a-48) |
| E7 | 18 | Quem fez o serviço? (6); resumo (3); semáforo (4); próxima aula e a BE-NP1a (5) | [abrir (slides 49 a 52)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-18-min--slides-49-a-52) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_004.md).

| Atividade | Tipo |
|---|---|
| AT01 — Retomada: quem joga no gol? (papel e Visual Studio) | Atividade de fixação |
| AT02 — Dinâmica: o quadro de missões, em grupos de quatro (quadro, cartões, regras e pedidos impressos) | Atividade em dupla ou equipe |
| AT03 — A lista fechada: trocar o texto por uma enumeração (Visual Studio) | Atividade prática guiada |
| AT04 — O quadro de missões, no código e nas gavetas: a recusa fora de hora e as classes em pastas (Visual Studio) | Atividade prática guiada |
| AT05 — A ordem de serviço: a segunda classe do cadastro, cinco casos de teste e o projeto em pastas | Desafio profissional |
| AT06 — A Lia em dois lugares | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_004.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_004.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_004.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_004.pdf`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e `Referencias.md`. O quadro, os cartões, as regras e os pedidos da AT02 são entregues em papel, na hora da dinâmica. O ponto de partida da Aula 3 é entregue só a quem está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | p. 48 |

**Conhecimentos:** 4.7 Enumerações; 4.2 Pacotes; 4.3 Classes.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_004.md`
- `Atividades/Atividades_Aula_004.pdf`
- `Atividades/Cartas_O_Quadro_de_Missoes_AT02.pdf`
- `Atividades/img/cartas_at02.png`
- `Atividades/img/planilha_ordens.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_004.md`
- `Codigo_Fonte/AT01_QuemJogaNoGol/AT01_QuemJogaNoGol.csproj`
- `Codigo_Fonte/AT01_QuemJogaNoGol/Program.cs`
- `Codigo_Fonte/AT03_ListaFechada/AT03_ListaFechada.csproj`
- `Codigo_Fonte/AT03_ListaFechada/Program.cs`
- `Codigo_Fonte/AT04_QuadroDeMissoes/AT04_QuadroDeMissoes.csproj`
- `Codigo_Fonte/AT04_QuadroDeMissoes/Program.cs`
- `Codigo_Fonte/AT05_BlocoDasOrdens.txt`
- `Codigo_Fonte/AT06_HeroiOcupado/AT06_HeroiOcupado.csproj`
- `Codigo_Fonte/AT06_HeroiOcupado/Missoes/Missao.cs`
- `Codigo_Fonte/AT06_HeroiOcupado/Missoes/StatusDaMissao.cs`
- `Codigo_Fonte/AT06_HeroiOcupado/Personagens/Personagem.cs`
- `Codigo_Fonte/AT06_HeroiOcupado/Program.cs`
- `Codigo_Fonte/Exemplo_CopoDeAcai/Exemplo_CopoDeAcai.csproj`
- `Codigo_Fonte/Exemplo_CopoDeAcai/Program.cs`
- `Codigo_Fonte/Exemplo_ShowOrganizado/Bandas/Banda.cs`
- `Codigo_Fonte/Exemplo_ShowOrganizado/Exemplo_ShowOrganizado.csproj`
- `Codigo_Fonte/Exemplo_ShowOrganizado/Program.cs`
- `Codigo_Fonte/Exemplo_ShowOrganizado/Shows/Show.cs`
- `Codigo_Fonte/Exemplo_ShowOrganizado/Shows/StatusDoShow.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_ShowNumArquivoSo/Demonstracao_ShowNumArquivoSo.csproj`
- `Material_do_Docente/Demonstracao_ShowNumArquivoSo/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ListaFechada_solucao/AT03_ListaFechada_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ListaFechada_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_QuadroDeMissoes_solucao/AT04_QuadroDeMissoes_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_QuadroDeMissoes_solucao/Missoes/Missao.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_QuadroDeMissoes_solucao/Missoes/StatusDaMissao.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_QuadroDeMissoes_solucao/Personagens/Personagem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_QuadroDeMissoes_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_HeroiOcupado_solucao/AT06_HeroiOcupado_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_HeroiOcupado_solucao/Missoes/Missao.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_HeroiOcupado_solucao/Missoes/StatusDaMissao.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_HeroiOcupado_solucao/Personagens/Personagem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_HeroiOcupado_solucao/Personagens/StatusDoHeroi.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_HeroiOcupado_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula04/Maquinas/Maquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula04/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula04/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula04/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula04/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula04/SA1_CadastroDaOficina_aula04.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_004.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula3/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula3/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/caminho_do_status.png`
- `img/ficha_dentro_da_ficha.png`
- `img/gavetas_do_projeto.png`
- `img/lista_aberta_e_fechada.png`
- `img/partes_da_lista.png`
- `img/partes_do_arquivo.png`
- `img/quadro_e_codigo.png`
- `img/vs_falta_o_using.png`
- `img/vs_fora_da_lista.png`
- `img/vs_gavetas.png`

</details>
