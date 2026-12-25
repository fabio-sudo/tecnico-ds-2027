# Aula 2 — Métodos e construtor: o objeto que sabe fazer

[← Aula 1](../Aula_001/README.md) · [Programação Back-End](../README.md) · [Aula 3 →](../Aula_003/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A002 · aula 2 de 6 da [SA1](../Situacoes_de_Aprendizagem/BE-SA1.md) (Da planilha ao objeto: o cadastro da oficina)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **dizer** quem trabalha numa chamada como `bia.MarcarGol();`;
- **diferenciar** o método que faz do método que responde;
- **escrever** métodos dentro da classe, usando os dados do próprio objeto;
- **escrever** um construtor, para o objeto nascer com todos os dados;
- **decidir** se um valor deve ser guardado ou calculado, dizendo por quê;
- **testar** uma regra no limite: um antes, o próprio limite e um depois;
- **melhorar** o cadastro da oficina com um construtor e quatro métodos na classe `Maquina`.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_002.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 12 | O caminho de hoje e a frase do semáforo (2); quem muda o status? (4); pasta `BE\Aula02` (6) | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--quem-muda-o-status-12-min--slides-1-a-5) |
| E2 | 23 | AT01, o método longe da ficha (15); o ajuste da Aula 1 (8) | [abrir (slides 6 a 10)](Material_do_Docente/Guia_do_Docente.md#e2--o-que-ficou-da-aula-1-23-min--slides-6-a-10) |
| E3 | 25 | AT02, a ficha que responde (15); atributo e método, faz ou responde (10) | [abrir (slides 11 a 15)](Material_do_Docente/Guia_do_Docente.md#e3--a-ficha-que-responde-25-min--slides-11-a-15) |
| E4 | 40 | O método dentro da classe (10); AT03, a ficha que sabe fazer (30) | [abrir (slides 16 a 24)](Material_do_Docente/Guia_do_Docente.md#e4--o-método-dentro-da-classe-40-min--slides-16-a-24) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 40 | O construtor (7); AT04, a batalha do castelo (28); demonstração "Quem está trabalhando?" (5) | [abrir (slides 26 a 34)](Material_do_Docente/Guia_do_Docente.md#e5--a-ficha-nasce-completa-40-min--slides-26-a-34) |
| E6 | 70 | A tela do supervisor, guardar ou calcular e a correspondência com o treino (6); AT05, a máquina que sabe fazer (64) | [abrir (slides 35 a 46)](Material_do_Docente/Guia_do_Docente.md#e6--a-máquina-que-sabe-fazer-70-min--slides-35-a-46) |
| E7 | 15 | Quem faz o quê na oficina? (4); resumo (4); semáforo (4); próxima aula (3) | [abrir (slides 47 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-47-a-50) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_002.md).

| Atividade | Tipo |
|---|---|
| AT01 — Retomada: o método longe da ficha (papel e Visual Studio) | Atividade de fixação |
| AT02 — Dinâmica: a ficha que responde, em grupos de quatro (fichas e chamadas impressas) | Atividade em dupla ou equipe |
| AT03 — A ficha que sabe fazer: três métodos na classe (Visual Studio) | Atividade prática guiada |
| AT04 — A batalha do castelo: o construtor e a regra dentro da ficha (Visual Studio) | Atividade prática guiada |
| AT05 — A máquina que sabe fazer: construtor, quatro métodos e dois commits | Desafio profissional |
| AT06 — A máquina que ninguém mediu | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_002.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_002.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_002.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_002.pdf`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e `Referencias.md`. As fichas e as chamadas da AT02 são entregues em papel, na hora da dinâmica. O ponto de partida da Aula 1 é entregue só a quem está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | p. 48 |

**Conhecimentos:** 4.3 Classes; 4.3.5 Métodos; 4.4 Objetos.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_002.md`
- `Atividades/Atividades_Aula_002.pdf`
- `Atividades/Cartas_A_Ficha_que_Responde_AT02.pdf`
- `Atividades/img/cartas_at02.png`
- `Atividades/img/ficha_da_maquina.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_002.md`
- `Codigo_Fonte/AT01_MetodoLongeDaFicha/AT01_MetodoLongeDaFicha.csproj`
- `Codigo_Fonte/AT01_MetodoLongeDaFicha/Program.cs`
- `Codigo_Fonte/AT03_FichaQueSabeFazer/AT03_FichaQueSabeFazer.csproj`
- `Codigo_Fonte/AT03_FichaQueSabeFazer/Program.cs`
- `Codigo_Fonte/AT04_BatalhaDoCastelo/AT04_BatalhaDoCastelo.csproj`
- `Codigo_Fonte/AT04_BatalhaDoCastelo/Program.cs`
- `Codigo_Fonte/AT06_MaquinaQueNinguemMediu/AT06_MaquinaQueNinguemMediu.csproj`
- `Codigo_Fonte/AT06_MaquinaQueNinguemMediu/Program.cs`
- `Codigo_Fonte/Exemplo_Construtor/Exemplo_Construtor.csproj`
- `Codigo_Fonte/Exemplo_Construtor/Program.cs`
- `Codigo_Fonte/Exemplo_FazOuResponde/Exemplo_FazOuResponde.csproj`
- `Codigo_Fonte/Exemplo_FazOuResponde/Program.cs`
- `Codigo_Fonte/Exemplo_GuardarOuCalcular/Exemplo_GuardarOuCalcular.csproj`
- `Codigo_Fonte/Exemplo_GuardarOuCalcular/Program.cs`
- `Codigo_Fonte/Exemplo_MarcarGol/Exemplo_MarcarGol.csproj`
- `Codigo_Fonte/Exemplo_MarcarGol/Program.cs`
- `Codigo_Fonte/Exemplo_TimeQueSabeFazer/Exemplo_TimeQueSabeFazer.csproj`
- `Codigo_Fonte/Exemplo_TimeQueSabeFazer/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_QuemTrabalha/Demonstracao_QuemTrabalha.csproj`
- `Material_do_Docente/Demonstracao_QuemTrabalha/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_FichaQueSabeFazer_solucao/AT03_FichaQueSabeFazer_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_FichaQueSabeFazer_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_BatalhaDoCastelo_solucao/AT04_BatalhaDoCastelo_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_BatalhaDoCastelo_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_MaquinaQueNinguemMediu_solucao/AT06_MaquinaQueNinguemMediu_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_MaquinaQueNinguemMediu_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_QuemTrabalha_pronta/Demonstracao_QuemTrabalha_pronta.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_QuemTrabalha_pronta/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula02/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula02/SA1_CadastroDaOficina_aula02.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_002.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula1/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula1/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/construtor_preenche.png`
- `img/faz_ou_responde.png`
- `img/ficha_que_sabe_fazer.png`
- `img/guardar_ou_calcular.png`
- `img/partes_do_construtor.png`
- `img/partes_do_metodo.png`
- `img/quem_esta_antes_do_ponto.png`
- `img/vs_faltou_um_dado.png`
- `img/vs_quem_trabalha.png`

</details>
