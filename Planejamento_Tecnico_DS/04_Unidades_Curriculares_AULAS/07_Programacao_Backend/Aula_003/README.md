# Aula 3 — Encapsulamento: o dado protegido

[← Aula 2](../Aula_002/README.md) · [Programação Back-End](../README.md) · [Aula 4 →](../Aula_004/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A003 · aula 3 de 6 da [SA1](../Situacoes_de_Aprendizagem/BE-SA1.md) (Da planilha ao objeto: o cadastro da oficina)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **diferenciar** ler e gravar um dado;
- **trancar** os dados de uma classe com `{ get; private set; }`;
- **escrever** métodos e construtores que conferem o valor e recusam o que não faz sentido, com o motivo;
- **explicar** a diferença entre o erro que impede de executar e a recusa durante a execução;
- **testar** uma regra dos dois lados do limite;
- **provar**, com uma tabela de testes, que a classe `Maquina` do cadastro da oficina está protegida.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_003.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 12 | O caminho de hoje e a frase do semáforo (2); o cadastro que aceita tudo (4); pasta `BE\Aula03` (6) | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--o-cadastro-que-aceita-tudo-12-min--slides-1-a-5) |
| E2 | 21 | AT01, o placar maluco (13); o ajuste da Aula 2 (8) | [abrir (slides 6 a 10)](Material_do_Docente/Guia_do_Docente.md#e2--o-que-ficou-da-aula-2-21-min--slides-6-a-10) |
| E3 | 25 | AT02, o porteiro da ficha (15); ler e gravar, dois jeitos de dizer não (10) | [abrir (slides 11 a 15)](Material_do_Docente/Guia_do_Docente.md#e3--o-porteiro-da-ficha-25-min--slides-11-a-15) |
| E4 | 40 | A linha trancada, os três níveis de acesso e o porteiro no código (10); AT03, a ficha que se protege (30) | [abrir (slides 16 a 25)](Material_do_Docente/Guia_do_Docente.md#e4--trancar-e-conferir-40-min--slides-16-a-25) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 38 | Duas portas, uma regra (7); AT04, o personagem impossível (25); demonstração "Quatro pedidos" (6) | [abrir (slides 27 a 34)](Material_do_Docente/Guia_do_Docente.md#e5--o-construtor-também-é-uma-porta-38-min--slides-27-a-34) |
| E6 | 70 | Impossível ou alto, a tabela que prova e a correspondência com o treino (5); AT05, a máquina que se protege (65) | [abrir (slides 35 a 45)](Material_do_Docente/Guia_do_Docente.md#e6--a-máquina-que-se-protege-70-min--slides-35-a-45) |
| E7 | 19 | A BE-NP1a (7); o que a ficha não consegue saber (4); resumo (2); semáforo (3); próxima aula (3) | [abrir (slides 46 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-19-min--slides-46-a-50) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_003.md).

| Atividade | Tipo |
|---|---|
| AT01 — Retomada: o placar maluco (papel e Visual Studio) | Atividade de fixação |
| AT02 — Dinâmica: o porteiro da ficha, em grupos de quatro (ficha, regras e pedidos impressos) | Atividade em dupla ou equipe |
| AT03 — A ficha que se protege: trancar, conferir e testar no limite (Visual Studio) | Atividade prática guiada |
| AT04 — O personagem impossível: o construtor também confere (Visual Studio) | Atividade prática guiada |
| AT05 — A máquina que se protege: dados trancados, nove casos de teste e o projeto no GitHub | Desafio profissional |
| AT06 — O cofrinho que recusa | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_003.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_003.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_003.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_003.pdf`, `Atividades/Roteiro_BE-NP1a.pdf`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e `Referencias.md`. A ficha, as regras e os pedidos da AT02 são entregues em papel, na hora da dinâmica. O ponto de partida da Aula 2 é entregue só a quem está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | p. 48 |

**Conhecimentos:** 4.3.6 Modificadores de acesso (encapsulamento); 4.3.4 Atributos.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_003.md`
- `Atividades/Atividades_Aula_003.pdf`
- `Atividades/Cartas_O_Porteiro_da_Ficha_AT02.pdf`
- `Atividades/Roteiro_BE-NP1a.md`
- `Atividades/Roteiro_BE-NP1a.pdf`
- `Atividades/img/cartas_at02.png`
- `Atividades/img/desenho_np1a.png`
- `Atividades/img/ficha_da_maquina.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_003.md`
- `Codigo_Fonte/AT01_PlacarMaluco/AT01_PlacarMaluco.csproj`
- `Codigo_Fonte/AT01_PlacarMaluco/Program.cs`
- `Codigo_Fonte/AT03_FichaQueSeProtege/AT03_FichaQueSeProtege.csproj`
- `Codigo_Fonte/AT03_FichaQueSeProtege/Program.cs`
- `Codigo_Fonte/AT04_PersonagemImpossivel/AT04_PersonagemImpossivel.csproj`
- `Codigo_Fonte/AT04_PersonagemImpossivel/Program.cs`
- `Codigo_Fonte/AT06_CofrinhoQueRecusa/AT06_CofrinhoQueRecusa.csproj`
- `Codigo_Fonte/AT06_CofrinhoQueRecusa/Program.cs`
- `Codigo_Fonte/Exemplo_BauComSegredo/Exemplo_BauComSegredo.csproj`
- `Codigo_Fonte/Exemplo_BauComSegredo/Program.cs`
- `Codigo_Fonte/Exemplo_FichaTrancada/Exemplo_FichaTrancada.csproj`
- `Codigo_Fonte/Exemplo_FichaTrancada/Program.cs`
- `Codigo_Fonte/Exemplo_PortaQueConfere/Exemplo_PortaQueConfere.csproj`
- `Codigo_Fonte/Exemplo_PortaQueConfere/Program.cs`
- `Codigo_Fonte/Exemplo_TimeProtegido/Exemplo_TimeProtegido.csproj`
- `Codigo_Fonte/Exemplo_TimeProtegido/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Codigo_Fonte/NP1a_Exemplo_Filmes/NP1a_Exemplo_Filmes.csproj`
- `Codigo_Fonte/NP1a_Exemplo_Filmes/Program.cs`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_QuatroPedidos/Demonstracao_QuatroPedidos.csproj`
- `Material_do_Docente/Demonstracao_QuatroPedidos/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_FichaQueSeProtege_solucao/AT03_FichaQueSeProtege_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_FichaQueSeProtege_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PersonagemImpossivel_solucao/AT04_PersonagemImpossivel_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PersonagemImpossivel_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_CofrinhoQueRecusa_solucao/AT06_CofrinhoQueRecusa_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_CofrinhoQueRecusa_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_QuatroPedidos_pronta/Demonstracao_QuatroPedidos_pronta.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_QuatroPedidos_pronta/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula03/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula03/SA1_CadastroDaOficina_aula03.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_003.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula2/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula2/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/dois_jeitos_de_dizer_nao.png`
- `img/duas_portas_uma_regra.png`
- `img/ficha_aberta_e_trancada.png`
- `img/partes_da_propriedade.png`
- `img/partes_da_recusa.png`
- `img/vs_porta_nao_existe.png`
- `img/vs_porteiro_recusou.png`

</details>
