# Aula 16 — Web services: REST, JSON e XML

[← Aula 15](../Aula_015/README.md) · [Programação Back-End](../README.md) · [Aula 17 →](../Aula_017/README.md)

**Aprovada** · v0.1 · 27/12/2026 · BE-A016 · aula 4 de 6 da [SA3](../Situacoes_de_Aprendizagem/BE-SA3.md) (Qual framework a Horizonte deve adotar?)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** o que é um *web service* e o que é um recurso, com um exemplo do dia a dia;
- **corrigir** um endereço que tem uma ação dentro, escolhendo o método, o caminho e o filtro;
- **provar**, no Insomnia, que o endereço corrigido faz o mesmo trabalho;
- **dizer** o que entra e o que sai de cada rota;
- **pedir** o mesmo dado em JSON e em XML e comparar os dois;
- **consertar** um XML com as quatro regras e escrever um do zero;
- **reconhecer** um pedido SOAP e dizer onde está a ação.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Alguns dias antes](Material_do_Docente/Guia_do_Docente.md#alguns-dias-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_016.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | O caminho de hoje e a dúvida da Aula 15 (3); AT01 (12) | [abrir (slides 1 a 6)](Material_do_Docente/Guia_do_Docente.md#e1--o-que-este-endereço-faz-15-min--slides-1-a-6) |
| E2 | 30 | Serviço, coisa e ação (10); AT02: recortar (3), montar (12), conferir (5) | [abrir (slides 7 a 14)](Material_do_Docente/Guia_do_Docente.md#e2--monte-o-pedido-30-min--slides-7-a-14) |
| E3 | 50 | O link que apaga (8); AT03: preparar (4), consertar (28), conferência (10) | [abrir (slides 15 a 22)](Material_do_Docente/Guia_do_Docente.md#e3--conserte-os-endereços-50-min--slides-15-a-22) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 35 | Como se lê um XML (5); AT04: Parte A (10), Parte B (10), conferência (10) | [abrir (slides 24 a 30)](Material_do_Docente/Guia_do_Docente.md#e4--o-mesmo-dado-em-duas-roupas-35-min--slides-24-a-30) |
| E5 | 40 | As quatro regras (8); AT05: Parte A (14), Parte B (10), conferência (8) | [abrir (slides 31 a 37)](Material_do_Docente/Guia_do_Docente.md#e5--conserte-o-xml-40-min--slides-31-a-37) |
| E6 | 30 | AT06: rotas (14), XML e comparação (10), conferência (6) | [abrir (slides 38 a 41)](Material_do_Docente/Guia_do_Docente.md#e6--as-rotas-da-oficina-30-min--slides-38-a-41) |
| E7 | 10 | REST e SOAP (5); a carta, ao vivo (5) | [abrir (slides 42 e 43)](Material_do_Docente/Guia_do_Docente.md#e7--outro-jeito-soap-10-min--slides-42-e-43) |
| E8 | 15 | O combinado da equipe (3); a pesquisa em casa (5); onde estamos (1); antes de sair (5); próxima aula (1) | [abrir (slides 44 a 48)](Material_do_Docente/Guia_do_Docente.md#e8--fechamento-15-min--slides-44-a-48) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_016.md).

| Atividade | Tipo |
|---|---|
| AT01 — O que este endereço faz? Seis endereços para adivinhar só pela leitura | Atividade individual |
| AT02 — Monte o pedido: oito missões com cartões e a regra dos cartões pretos | Atividade em dupla ou equipe |
| AT03 — Conserte os endereços: a tabela de rotas da API antiga para a nova, no Insomnia | Atividade prática guiada |
| AT04 — O mesmo time, em duas roupas: comparar JSON e XML | Atividade em dupla ou equipe |
| AT05 — Conserte o XML: quatro fichas com um erro cada e uma ficha escrita do zero | Atividade em dupla ou equipe |
| AT06 — As rotas da oficina: corrigir quatro rotas, dizer o que entra e o que sai e escrever a ordem em XML | Desafio profissional |
| AT07 — A carta do serviço antigo: ler um pedido SOAP e comparar com o REST | Atividade complementar (alunos avançados) |
| AT08 — A AT03 com pistas: respostas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_016.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_016.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_016.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_016.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_Monte_o_Pedido_AT02.pdf` (um por grupo), a pasta `Codigo_Fonte/AT03_DuasPortas`, `Material_Teorico.pdf` (no intervalo, depois da AT03, porque traz um modelo das respostas dela), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | p. 48 |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | p. 48 |

**Conhecimentos:** 2 Web Services; 2.1 Definição; 2.2 REST; 2.2.1 Recursos; 2.2.2 Semântica da URL REST; 2.3 Padrão JSON; 2.4 XML; 2.4.1 Sintaxe básica; 2.4.2 Tipos de dados; 2.4.3 Formatação.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_016.md`
- `Atividades/Atividades_Aula_016.pdf`
- `Atividades/Kit_Monte_o_Pedido_AT02.pdf`
- `Atividades/img/tela_01_pedir_xml.png`
- `Atividades/img/tela_02_corpo_xml.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_016.md`
- `Avaliacao/Criterios_e_Instrumentos_Aula_016.pdf`
- `Codigo_Fonte/AT03_DuasPortas/AT03_DuasPortas.csproj`
- `Codigo_Fonte/AT03_DuasPortas/Campeonato/Cadastro.cs`
- `Codigo_Fonte/AT03_DuasPortas/Campeonato/FichaRecebida.cs`
- `Codigo_Fonte/AT03_DuasPortas/Campeonato/Jogador.cs`
- `Codigo_Fonte/AT03_DuasPortas/Campeonato/Time.cs`
- `Codigo_Fonte/AT03_DuasPortas/Dados/jogadores.json`
- `Codigo_Fonte/AT03_DuasPortas/Dados/times.json`
- `Codigo_Fonte/AT03_DuasPortas/Fichas/carta_soap.xml`
- `Codigo_Fonte/AT03_DuasPortas/Fichas/ficha_1.xml`
- `Codigo_Fonte/AT03_DuasPortas/Fichas/ficha_2.xml`
- `Codigo_Fonte/AT03_DuasPortas/Fichas/ficha_3.xml`
- `Codigo_Fonte/AT03_DuasPortas/Fichas/ficha_4.xml`
- `Codigo_Fonte/AT03_DuasPortas/Paginas/PaginaDaApiAntiga.cs`
- `Codigo_Fonte/AT03_DuasPortas/Program.cs`
- `Codigo_Fonte/AT03_DuasPortas/Properties/launchSettings.json`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/Avisos.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/Corpo.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/Envelope.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/ErroDoPedido.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/Filtros.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/Formato.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/Json.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/ListaDePedidos.cs`
- `Codigo_Fonte/AT03_DuasPortas/Servidor/Xml.cs`
- `Codigo_Fonte/AT03_DuasPortas/wwwroot/estilo.css`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/ficha_1_consertada.xml`
- `Material_do_Docente/Gabaritos/Codigo/ficha_2_consertada.xml`
- `Material_do_Docente/Gabaritos/Codigo/ficha_3_consertada.xml`
- `Material_do_Docente/Gabaritos/Codigo/ficha_4_consertada.xml`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_016.md`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_016.pdf`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/Plano_B/Pedidos_da_Aula_016.http`
- `Material_do_Docente/img/duas_roupas_do_time.png`
- `Material_do_Docente/img/kit_cartoes.png`
- `Material_do_Docente/img/kit_missoes.png`
- `Material_do_Docente/img/kit_tabuleiro.png`
- `Material_do_Docente/img/tela_01_antiga.png`
- `Material_do_Docente/img/tela_02_nova.png`
- `Material_do_Docente/img/tela_03_antiga_99.png`
- `Material_do_Docente/img/tela_04_nova_99.png`
- `Material_do_Docente/img/tela_05_singular_404.png`
- `Material_do_Docente/img/tela_06_filtro_400.png`
- `Material_do_Docente/img/tela_07_time_em_xml.png`
- `Material_do_Docente/img/tela_08_fichas_em_xml.png`
- `Material_do_Docente/img/tela_09_ficha_1_erro.png`
- `Material_do_Docente/img/tela_10_ficha_1_certa.png`
- `Material_do_Docente/img/tela_11_ficha_4_certa.png`
- `Material_do_Docente/img/tela_12_carta.png`
- `Material_do_Docente/img/tela_13_carta_500.png`
- `Material_do_Docente/img/tela_14_clique_apagou.png`
- `Plano_de_Aula.md`
- `Plano_de_Aula.pdf`
- `Referencias.md`
- `Referencias.pdf`
- `img/dois_formatos.png`
- `img/duas_roupas_do_jogo.png`
- `img/janela_do_servidor.png`
- `img/json_no_navegador.png`
- `img/pagina_da_api_antiga.png`
- `img/partes_do_xml.png`
- `img/pecas_do_endereco.png`
- `img/quatro_regras.png`
- `img/rest_e_soap.png`
- `img/seis_aulas_sa3.png`
- `img/um_endereco_quatro_acoes.png`

</details>
