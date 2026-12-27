# Aula 15 — Códigos de status, cabeçalhos e tipos de mídia

[← Aula 14](../Aula_014/README.md) · [Programação Back-End](../README.md) · [Aula 16 →](../Aula_016/README.md)

**Aprovada** · v0.1 · 27/12/2026 · BE-A015 · aula 3 de 6 da [SA3](../Situacoes_de_Aprendizagem/BE-SA3.md) (Qual framework a Horizonte deve adotar?)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **dizer** de quem é a vez de agir, pelo primeiro número do código, inclusive com um código que nunca viu;
- **provocar** uma resposta de cada família e ler o código e o corpo;
- **explicar** a diferença entre um erro do pedido (4XX) e um erro do servidor (5XX);
- **ler** as etiquetas de um pedido e mudar uma delas para obter outro formato, outro idioma ou acesso;
- **separar** `Accept` (o que quero receber) de `Content-Type` (o que está dentro);
- **achar** o tipo de mídia de um arquivo e explicar o que acontece quando ele está errado;
- **montar** o próprio quadro de consulta: código, significado e quem precisa agir.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Alguns dias antes](Material_do_Docente/Guia_do_Docente.md#alguns-dias-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) · [No Insomnia](Material_do_Docente/Guia_do_Docente.md#no-insomnia) · [No navegador](Material_do_Docente/Guia_do_Docente.md#no-navegador) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_015.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | O caminho de hoje e a dúvida da Aula 14 (3); AT01 (12) | [abrir (slides 1 a 6)](Material_do_Docente/Guia_do_Docente.md#e1--de-quem-é-a-vez-15-min--slides-1-a-6) |
| E2 | 30 | AT02, o jogo: preparar (5), separar (12), descobrir (5), testar (8) | [abrir (slides 7 a 12)](Material_do_Docente/Guia_do_Docente.md#e2--jogo-dos-códigos-30-min--slides-7-a-12) |
| E3 | 50 | O portal e o Insomnia (10); AT03 (30) e conferência (10) | [abrir (slides 13 a 22)](Material_do_Docente/Guia_do_Docente.md#e3--provocar-cada-família-50-min--slides-13-a-22) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 45 | A etiqueta (8); AT04, Parte A (9) e Parte B (18); conferência (10) | [abrir (slides 24 a 30)](Material_do_Docente/Guia_do_Docente.md#e4--as-etiquetas-do-pacote-45-min--slides-24-a-30) |
| E5 | 35 | Os tipos de mídia e o F12 (7); AT05 (20) e conferência (8) | [abrir (slides 31 a 36)](Material_do_Docente/Guia_do_Docente.md#e5--que-tipo-é-este-arquivo-35-min--slides-31-a-36) |
| E6 | 15 | AT06: terminar o quadro (7), usar (5), conferir (3) | [abrir (slides 37 e 38)](Material_do_Docente/Guia_do_Docente.md#e6--meu-quadro-de-consulta-15-min--slides-37-e-38) |
| E7 | 20 | AT02, a final: regras (2), dez rodadas (15), o código que não existe (3) | [abrir (slides 39 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--a-final-20-min--slides-39-a-50) |
| E8 | 15 | Relatar um erro (3); a pesquisa em casa (5); onde estamos (1); antes de sair (5); próxima aula (1) | [abrir (slides 51 a 55)](Material_do_Docente/Guia_do_Docente.md#e8--fechamento-15-min--slides-51-a-55) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_015.md).

| Atividade | Tipo |
|---|---|
| AT01 — De quem é a vez? Cinco respostas de um balcão e os sete códigos da Aula 14 | Atividade individual |
| AT02 — Jogo dos códigos: dezesseis cartas, a regra do primeiro número e a final em dez rodadas | Atividade em dupla ou equipe |
| AT03 — Provocar cada família: oito pedidos no Insomnia e dois endereços no navegador | Atividade prática guiada |
| AT04 — Mude uma etiqueta: idioma, formato, crachá e o corpo certo com a etiqueta errada | Atividade em dupla ou equipe |
| AT05 — Que tipo é este arquivo? Seis arquivos e o Content-Type de cada um | Atividade em dupla ou equipe |
| AT06 — Meu quadro de consulta: código, significado e quem precisa agir | Atividade individual |
| AT07 — Conserte o servidor: achar a linha do erro 500 e tratar a lista vazia | Atividade complementar (alunos avançados) |
| AT08 — A AT03 com pistas: respostas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_015.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_015.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_015.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_015.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_do_Jogo_dos_Codigos_AT02.pdf` (um por grupo), `Atividades/Quadro_de_Consulta_AT06.pdf` (um por pessoa), a pasta `Codigo_Fonte/AT03_PortalDoCampeonato`, `Material_Teorico.pdf` (depois do primeiro tempo da AT02, porque traz as respostas dela), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | p. 48 |

**Conhecimentos:** 3.4 Cabeçalhos HTTP; 3.4.1 Host; 3.4.2 Accept; 3.4.3 User-Agent; 3.4.4 Request Method; 3.4.5 Accept-Language; 3.4.6 Content-Type; 3.4.7 application/json; 3.4.8 Authorization; 3.5 Media Types; 3.5.1 application; 3.5.2 text; 3.5.3 video; 3.5.4 image; 3.5.5 vnd; 3.6 Códigos de status; 3.6.1 1XX - Informacionais; 3.6.2 2XX - Códigos de sucesso; 3.6.3 3XX - Redirecionamento; 3.6.4 4XX - Erros originados no cliente; 3.6.5 5XX - Erros originados no servidor; 5.2.3 Insomnia.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_015.md`
- `Atividades/Atividades_Aula_015.pdf`
- `Atividades/Kit_do_Jogo_dos_Codigos_AT02.pdf`
- `Atividades/Quadro_de_Consulta_AT06.pdf`
- `Atividades/img/tela_01_sem_conta.png`
- `Atividades/img/tela_02_criar.png`
- `Atividades/img/tela_03_pedido_e_resposta.png`
- `Atividades/img/tela_04_escrever_etiqueta.png`
- `Atividades/img/tela_05_corpo.png`
- `Atividades/img/tela_06_f12_tipo.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_015.md`
- `Avaliacao/Criterios_e_Instrumentos_Aula_015.pdf`
- `Codigo_Fonte/AT03_PortalDoCampeonato/AT03_PortalDoCampeonato.csproj`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Arquivos/escudo.png`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Arquivos/gol.mp4`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Arquivos/regulamento.pdf`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Arquivos/regulamento.txt`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Arquivos/tabela.xlsx`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Jogadores/Cadastro.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Jogadores/FichaRecebida.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Jogadores/Jogador.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Paginas/PaginaAoVivo.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Paginas/PaginaDaArtilharia.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Paginas/PaginaDosArquivos.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Paginas/Portal.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Paginas/Texto.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Program.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Properties/launchSettings.json`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/Arquivos.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/Avisos.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/CanalAoVivo.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/Corpo.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/Cracha.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/ErroDoPedido.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/Etiquetas.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/Json.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/Servidor/ListaDePedidos.cs`
- `Codigo_Fonte/AT03_PortalDoCampeonato/jogadores.json`
- `Codigo_Fonte/AT03_PortalDoCampeonato/wwwroot/escudos/azul.svg`
- `Codigo_Fonte/AT03_PortalDoCampeonato/wwwroot/escudos/laranja.svg`
- `Codigo_Fonte/AT03_PortalDoCampeonato/wwwroot/escudos/roxo.svg`
- `Codigo_Fonte/AT03_PortalDoCampeonato/wwwroot/escudos/verde.svg`
- `Codigo_Fonte/AT03_PortalDoCampeonato/wwwroot/estilo.css`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/Cadastro_consertado.cs`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_015.md`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_015.pdf`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/Plano_B/Pedidos_da_Aula_015.http`
- `Material_do_Docente/img/kit_cartas.png`
- `Material_do_Docente/img/kit_placas.png`
- `Material_do_Docente/img/tela_01_criar_201.png`
- `Material_do_Docente/img/tela_02_sumula_401.png`
- `Material_do_Docente/img/tela_03_media_500.png`
- `Material_do_Docente/img/tela_04_ficha_404.png`
- `Material_do_Docente/img/tela_05_console_301.png`
- `Material_do_Docente/img/tela_06_espelho_insomnia.png`
- `Material_do_Docente/img/tela_07_aviso_en.png`
- `Material_do_Docente/img/tela_08_planilha.png`
- `Material_do_Docente/img/tela_09_sumula_200.png`
- `Material_do_Docente/img/tela_10_texto_415.png`
- `Material_do_Docente/img/tela_11_desligado.png`
- `Material_do_Docente/img/tela_12_ranking_301.png`
- `Material_do_Docente/img/tela_13_ao_vivo_101.png`
- `Material_do_Docente/img/tela_14_escudo_trocado.png`
- `Material_do_Docente/img/tela_15_video.png`
- `Material_do_Docente/img/tela_16_planilha.png`
- `Material_do_Docente/img/tela_17_espelho_navegador.png`
- `Material_do_Docente/img/tela_18_sem_nome_400.png`
- `Plano_de_Aula.md`
- `Plano_de_Aula.pdf`
- `Referencias.md`
- `Referencias.pdf`
- `img/cinco_familias.png`
- `img/dois_lados.png`
- `img/erros_do_pedido.png`
- `img/etiqueta_trocada.png`
- `img/etiquetas.png`
- `img/janela_do_portal.png`
- `img/pagina_do_portal.png`
- `img/quadro_de_consulta.png`
- `img/seis_aulas_sa3.png`
- `img/tipos_de_midia.png`

</details>
