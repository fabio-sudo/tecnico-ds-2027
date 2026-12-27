# Aula 14 — Métodos HTTP e parâmetros: conversando com uma API pronta

[← Aula 13](../Aula_013/README.md) · [Programação Back-End](../README.md) · [Aula 15 →](../Aula_015/README.md)

**Aprovada** · v0.1 · 27/12/2026 · BE-A014 · aula 2 de 6 da [SA3](../Situacoes_de_Aprendizagem/BE-SA3.md) (Qual framework a Horizonte deve adotar?)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **escolher** o método certo para ver, criar, trocar um pedaço, trocar tudo, apagar e perguntar o que pode;
- **enviar** pedidos no Postman e ler o código e o corpo da resposta;
- **dizer** se o dado vai no caminho, na query ou no corpo, e por quê;
- **explicar** a diferença entre `PATCH` e `PUT`, com o que acontece com os campos que não vieram;
- **separar**, no papel, a entrada, o processamento e a saída de um pedido;
- **guardar** um pedido de cada método num arquivo do projeto;
- **anotar** um dado de framework com o endereço e o dia da página oficial.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Alguns dias antes](Material_do_Docente/Guia_do_Docente.md#alguns-dias-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_014.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 20 | O caminho de hoje e a dúvida da Aula 13 (4); AT01 (12); a pergunta do dia (4) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--do-objeto-ao-json-20-min--slides-1-a-7) |
| E2 | 35 | AT02, a secretaria: papéis (5), cartões (18), conversa (7), os nomes certos (5) | [abrir (slides 8 a 13)](Material_do_Docente/Guia_do_Docente.md#e2--a-secretaria-do-campeonato-35-min--slides-8-a-13) |
| E3 | 55 | A API e o Postman (10); AT03 (20) e conferência (5); um pedido com corpo (5); AT04, Parte A (15) | [abrir (slides 14 a 28)](Material_do_Docente/Guia_do_Docente.md#e3--ver-e-criar-no-postman-55-min--slides-14-a-28) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 35 | AT04, Parte B (15), Parte C (12) e conferência (8) | [abrir (slides 29 a 33)](Material_do_Docente/Guia_do_Docente.md#e4--trocar-e-apagar-35-min--slides-29-a-33) |
| E5 | 35 | O arquivo de pedidos (6); AT05 (24); guardar e trocar com outra dupla (5) | [abrir (slides 34 a 37)](Material_do_Docente/Guia_do_Docente.md#e5--dia-de-transferência-35-min--slides-34-a-37) |
| E6 | 15 | AT06 (10) e correção (5) | [abrir (slides 38 a 40)](Material_do_Docente/Guia_do_Docente.md#e6--entrada-processamento-e-saída-15-min--slides-38-a-40) |
| E7 | 20 | O que é um framework (5); escolher dois (4); a primeira linha, juntos (8); combinar dia e lugar (3) | [abrir (slides 41 a 45)](Material_do_Docente/Guia_do_Docente.md#e7--a-pesquisa-em-casa-20-min--slides-41-a-45) |
| E8 | 10 | Cinco perguntas (4); onde estamos (1); antes de sair (4); próxima aula (1) | [abrir (slides 46 a 49)](Material_do_Docente/Guia_do_Docente.md#e8--fechamento-10-min--slides-46-a-49) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_014.md).

| Atividade | Tipo |
|---|---|
| AT01 — Aquecimento, do objeto ao JSON: os dados de cada objeto, a ficha escrita à mão e dois erros | Atividade individual |
| AT02 — A secretaria do campeonato: oito cartões, três papéis e os seis tipos de pedido | Atividade em dupla ou equipe |
| AT03 — Ver, no Postman: a lista, uma ficha, os filtros e a diferença entre 404 e lista vazia | Atividade prática guiada |
| AT04 — Criar, trocar e apagar: o corpo do pedido, PATCH e PUT, DELETE duas vezes e OPTIONS | Atividade em dupla ou equipe |
| AT05 — Dia de transferência: um pedido de cada método, guardado num arquivo .http do projeto | Desafio profissional |
| AT06 — Entrada, processamento e saída: três pedidos planejados no papel | Atividade individual |
| AT07 — E se eu mandar duas vezes? Quais pedidos podem ser repetidos | Atividade complementar (alunos avançados) |
| AT08 — A AT04 com pistas: respostas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_014.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_014.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_014.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_014.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_da_Secretaria_AT02.pdf`, a pasta `Codigo_Fonte/AT03_ApiDoCampeonato`, `Material_Teorico.pdf` (depois da AT02, porque traz as respostas dela), `Atividades/Roteiro_BE-NP2a.pdf` (na E7), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | p. 48 |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | p. 48 |

**Conhecimentos:** 3.2 Métodos HTTP; 3.2.1 GET; 3.2.2 POST; 3.2.3 PUT; 3.2.4 DELETE; 3.2.5 PATCH; 3.2.6 OPTIONS; 3.3 Tipos de passagem de parâmetros; 3.3.1 Query parameters; 3.3.2 Body parameters; 5.2.2 Postman.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_014.md`
- `Atividades/Atividades_Aula_014.pdf`
- `Atividades/Kit_da_Secretaria_AT02.pdf`
- `Atividades/Roteiro_BE-NP2a.md`
- `Atividades/Roteiro_BE-NP2a.pdf`
- `Atividades/img/tela_01_sem_conta.png`
- `Atividades/img/tela_02_primeiro_pedido.png`
- `Atividades/img/tela_03_params.png`
- `Atividades/img/tela_04_corpo.png`
- `Atividades/img/tela_05_options_onde.png`
- `Atividades/img/tela_06_arquivo_http.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_014.md`
- `Codigo_Fonte/AT03_ApiDoCampeonato/AT03_ApiDoCampeonato.csproj`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Jogadores/Cadastro.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Jogadores/FichaRecebida.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Jogadores/Jogador.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Paginas/PaginaDaArtilharia.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Paginas/Texto.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Pedidos.http`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Program.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Properties/launchSettings.json`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Servidor/Avisos.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Servidor/Corpo.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Servidor/ErroDoPedido.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Servidor/Json.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Servidor/ListaDePedidos.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/jogadores.json`
- `Codigo_Fonte/AT03_ApiDoCampeonato/wwwroot/escudos/azul.svg`
- `Codigo_Fonte/AT03_ApiDoCampeonato/wwwroot/escudos/laranja.svg`
- `Codigo_Fonte/AT03_ApiDoCampeonato/wwwroot/escudos/roxo.svg`
- `Codigo_Fonte/AT03_ApiDoCampeonato/wwwroot/escudos/verde.svg`
- `Codigo_Fonte/AT03_ApiDoCampeonato/wwwroot/estilo.css`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/Pedidos_exemplo.http`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_014.md`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_014.pdf`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/img/kit_cartoes.png`
- `Material_do_Docente/img/kit_da_secretaria.png`
- `Material_do_Docente/img/tela_01_ficha_99.png`
- `Material_do_Docente/img/tela_02_filtro.png`
- `Material_do_Docente/img/tela_03_escolher_json.png`
- `Material_do_Docente/img/tela_04_post.png`
- `Material_do_Docente/img/tela_05_patch.png`
- `Material_do_Docente/img/tela_06_put.png`
- `Material_do_Docente/img/tela_07_put_pela_metade.png`
- `Material_do_Docente/img/tela_08_delete.png`
- `Material_do_Docente/img/tela_09_delete_de_novo.png`
- `Material_do_Docente/img/tela_10_options.png`
- `Material_do_Docente/img/tela_11_linhas_trocadas.png`
- `Material_do_Docente/img/tela_12_ficou_em_text.png`
- `Material_do_Docente/img/tela_13_api_desligada.png`
- `Material_do_Docente/img/tela_14_sugestao_em_cima.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/artilharia_antes.png`
- `img/artilharia_depois.png`
- `img/duas_vezes.png`
- `img/entrada_processamento_saida.png`
- `img/janela_da_api.png`
- `img/onde_vai_o_dado.png`
- `img/pedaco_ou_tudo.png`
- `img/postman_metodos.png`
- `img/seis_aulas_sa3.png`
- `img/seis_metodos.png`
- `img/tres_clientes.png`

</details>
