# -*- coding: utf-8 -*-
"""Proposta do plano de ensino de Lógica de Programação e Algoritmos (LOG, 75 h).

STATUS: PROPOSTA — aguardando validação da coordenação (MSEP 3.2.1.5, Etapa 3, p. 144).
Tudo o que está aqui é proposta pedagógica do projeto. As capacidades e os conhecimentos são citados pelos
identificadores oficiais da ementa (PC p. 29-31) e não são alterados.

Hipótese de operacionalização: 3 semestres, encontros de 3 h 45 min (225 min letivos), 20 encontros para a UC.
As horas de cada SA são múltiplas de 15 h para que a mesma estrutura possa ser convertida em encontros de
3 h (operacionalização em 4 semestres) sem mudar a distribuição: 15 h = 4 encontros de 225 min = 5 de 180 min.

Empresa e dados das situações são fictícios, criados para fins didáticos.
"""

UC = 'LOG'
DURACAO_MIN = 225            # hipótese — pendente do calendário oficial

EMPRESA = ('Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de '
           'máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial.')

# Critério: (tipo D=dicotômico/G=gradual, capacidades avaliadas, texto). MSEP 3.2.1.4 p. 129-133 e 3.2.1.5 f) p. 141.
SAS = [
    {
        'id': 'LOG-SA1', 'titulo': 'Fechamento do turno na linha de estampagem', 'estrategia': 'Situação-problema',
        'horas': 15, 'aulas': (1, 4),
        'capacidades': ['LOG-CB01', 'LOG-CB04', 'LOG-CB05', 'LOG-CB06', 'LOG-CB09', 'LOG-CB12', 'LOG-CB13'],
        'socio': ['LOG-CS01'],
        'conhecimentos': ['1', '1.1', '1.2', '1.2.1', '1.3', '2', '2.1', '2.2', '2.3', '2.3.1', '2.3.2',
                          '3', '3.1', '3.2', '3.3', '3.3.1', '3.3.2', '4', '4.1', '4.3'],
        'contextualizacao': (
            'Na Metalúrgica Horizonte, a linha de estampagem trabalha em três turnos. Ao final de cada turno, o '
            'líder anota em papel as peças produzidas, as peças refugadas, os minutos de parada e a meta por hora. '
            'Os indicadores do turno (produção líquida, percentual de refugo, produção por hora efetiva e '
            'atingimento da meta) são calculados à mão e chegam com erros à reunião diária de produção. O '
            'supervisor pediu à equipe de TI industrial uma ferramenta simples, que rode em qualquer computador '
            'da fábrica.'),
        'desafio': (
            'Como desenvolvedor(a) júnior da equipe de TI industrial, descreva o algoritmo do fechamento do turno '
            'em passos e em fluxograma e implemente um programa console em C# que leia os dados do turno e exiba '
            'os quatro indicadores. O programa deve ser testado com os três casos reais que o líder separou '
            '(fornecidos pelo docente) antes da entrega.'),
        'resultados': ['Algoritmo em passos (pseudocódigo) e fluxograma do fechamento do turno',
                       'Programa console em C# que calcula os quatro indicadores',
                       'Tabela de casos de teste com valores esperados e obtidos'],
        'recursos': ['Computador por aluno com .NET SDK e Visual Studio (PC p. 30: laboratório com um '
                     'computador/notebook por aluno)', 'draw.io (diagrams.net) para o fluxograma',
                     'Ficha do turno e casos de teste fornecidos pelo docente', 'Projetor e quadro'],
        'etapas': ['Compreender o problema: identificar entradas, processamento e saídas',
                   'Escrever o algoritmo em passos na ordem correta',
                   'Representar o algoritmo em fluxograma',
                   'Criar o projeto console e declarar as variáveis e constantes',
                   'Implementar os cálculos e a exibição formatada dos indicadores',
                   'Testar com os três casos e corrigir divergências',
                   'Entregar e apresentar o resultado ao docente'],
        'criterios': [
            ('D', ['LOG-CB01'], 'Os passos do algoritmo estão na ordem que produz o resultado: todas as entradas '
                                'antes dos cálculos e os cálculos antes da exibição.'),
            ('D', ['LOG-CB04'], 'O fluxograma usa os símbolos convencionais de início/fim, entrada/saída e processo, '
                                'com conexões que levam do início ao fim sem passos desconectados.'),
            ('D', ['LOG-CB05', 'LOG-CB12'], 'Cada dado do turno está em variável de tipo adequado (inteiro para '
                                            'contagens; real para percentuais e tempos) e a meta por hora está '
                                            'declarada como constante.'),
            ('D', ['LOG-CB06', 'LOG-CB09'], 'Os quatro indicadores coincidem com os valores esperados nos três '
                                            'casos de teste fornecidos.'),
            ('D', ['LOG-CB13'], 'O projeto é criado, compilado e executado na IDE sem erros de compilação.'),
            ('G', ['LOG-CS01'], 'Autogestão: organiza as etapas da SA e cumpre o prazo de entrega '
                                '(rubrica de 4 níveis).'),
        ],
        'instrumentos': ['Prova prática: execução do programa com os casos de teste e lista de verificação '
                         '(MSEP p. 128)', 'Lista de verificação do fluxograma',
                         'Ficha de observação da autogestão (MSEP p. 127)', 'Autoavaliação (MSEP p. 129)'],
        'evidencias': ['Arquivo .drawio e imagem do fluxograma', 'Projeto C# (Program.cs) executando',
                       'Tabela de testes preenchida', 'Ficha de observação registrada pelo docente'],
        'orientacoes': [
            'Começar pelo problema do líder do turno e só depois apresentar termos técnicos.',
            'Na aula 1, usar o resultado da avaliação diagnóstica para formar duplas de apoio.',
            'Antes de corrigir, pedir ao aluno que explique o próprio fluxograma (mediação, MSEP p. 152).',
            'Preparar casos de teste com divisão por zero evitada (turno sem parada e turno com parada total) para '
            'discutir validação de dados.',
            'Verificar com a área de SO a instalação do .NET SDK e do Visual Studio no laboratório antes da aula 3.'],
        'recuperacao': (
            'Contínua: durante as aulas 2 a 4, revisão imediata dos passos e do fluxograma em pequenos grupos a '
            'partir dos erros observados. Paralela: novo caso com os mesmos critérios (fechamento do turno do setor '
            'de embalagem), com roteiro de estudo e atendimento individual, conforme o Regimento da unidade '
            '(MSEP p. 157-158).'),
    },
    {
        'id': 'LOG-SA2', 'titulo': 'Alerta de condição da prensa P-07', 'estrategia': 'Situação-problema',
        'horas': 15, 'aulas': (5, 8),
        'capacidades': ['LOG-CB02', 'LOG-CB04', 'LOG-CB07', 'LOG-CB08', 'LOG-CB09', 'LOG-CB13', 'LOG-CB14'],
        'socio': ['LOG-CS02'],
        'conhecimentos': ['1.2.2', '1.3', '3.3.3', '3.4', '3.4.1', '3.4.2', '3.4.3', '4.3',
                          '6', '6.1', '6.2', '6.2.1', '6.2.2', '6.2.3', '6.2.4', '6.2.5', '6.2.6'],
        'contextualizacao': (
            'A prensa hidráulica P-07 tem sensores de temperatura do óleo e de vibração. A manutenção definiu, '
            'para esta situação didática, três faixas: CRÍTICO quando a temperatura é maior ou igual a 85 °C ou a '
            'vibração é maior ou igual a 11 mm/s; ATENÇÃO quando a temperatura é maior ou igual a 70 °C ou a '
            'vibração é maior ou igual a 7 mm/s; NORMAL nos demais casos. Os operadores consultam uma tabela '
            'impressa e já interpretaram leituras de forma errada, o que causou uma parada não programada.'),
        'desafio': (
            'Elabore o algoritmo e o fluxograma da classificação e implemente um programa que leia as duas '
            'leituras, recuse valores inválidos e informe a faixa. A equipe recebeu também uma versão antiga do '
            'programa que classifica errado alguns valores: encontre o defeito com o depurador. Todo o trabalho '
            'deve ficar versionado em um repositório Git local, com um commit por etapa.'),
        'resultados': ['Fluxograma com decisões coerente com o código', 'Programa classificador em C#',
                       'Teste de mesa com os valores-limite (70; 85; 7; 11)', 'Relato do defeito encontrado',
                       'Repositório Git local com histórico de commits'],
        'recursos': ['Visual Studio com depurador', 'Git instalado no laboratório', 'draw.io',
                     'Bateria de casos de teste e versão defeituosa fornecidas pelo docente'],
        'etapas': ['Colocar a solução da SA1 sob controle de versão (git init, add, commit)',
                   'Decompor a regra em condições e montar a tabela-verdade',
                   'Desenhar o fluxograma com decisões',
                   'Implementar a classificação com if/else e operadores lógicos',
                   'Fazer o teste de mesa com os valores-limite',
                   'Depurar a versão defeituosa e registrar a causa',
                   'Entregar com o histórico de commits'],
        'criterios': [
            ('D', ['LOG-CB02', 'LOG-CB08'], 'Classifica corretamente todos os casos da bateria, inclusive os '
                                            'valores-limite 70 °C, 85 °C, 7 mm/s e 11 mm/s.'),
            ('D', ['LOG-CB07'], 'Combina as condições de temperatura e vibração com o operador lógico adequado '
                                '(qualquer um dos sensores aciona a faixa).'),
            ('D', ['LOG-CB04'], 'O fluxograma usa o símbolo de decisão com saídas rotuladas e corresponde à ordem '
                                'dos testes no código.'),
            ('D', ['LOG-CB13'], 'Usa ponto de interrupção e inspeção de variáveis para localizar o defeito da '
                                'versão fornecida e registra a linha e a causa.'),
            ('D', ['LOG-CB14'], 'O repositório local tem pelo menos quatro commits cujas mensagens descrevem a '
                                'mudança feita.'),
            ('G', ['LOG-CS02'], 'Pensamento analítico: decompõe a regra em condições e justifica a ordem dos '
                                'testes (rubrica de 4 níveis).'),
        ],
        'instrumentos': ['Prova prática com bateria de casos de teste', 'Lista de verificação do repositório '
                         '(saída do git log)', 'Ficha de observação do pensamento analítico',
                         'Autoavaliação'],
        'evidencias': ['Fluxograma', 'Código-fonte e saída dos casos de teste', 'Tabela do teste de mesa',
                       'Registro do defeito (linha, causa, correção)', 'Histórico do git log'],
        'orientacoes': [
            'Os limites 70/85 °C e 7/11 mm/s são didáticos: deixar claro aos alunos que não são norma técnica.',
            'Explorar a ordem das condições: testar ATENÇÃO antes de CRÍTICO é o erro mais comum.',
            'O defeito da versão antiga deve ser de comparação (> em vez de >=) para exigir o uso do depurador.',
            'Operadores relacionais não aparecem nominalmente no item 3.3 da ementa; tratá-los como conhecimento '
            'instrumental para 3.4 (condicionais).'],
        'recuperacao': (
            'Contínua: correção comentada do teste de mesa em duplas. Paralela: nova regra (compressor de ar com '
            'pressão e temperatura) com os mesmos critérios, conforme o Regimento da unidade.'),
    },
    {
        'id': 'LOG-SA3', 'titulo': 'Monitor de turno: histórico de leituras das prensas', 'estrategia': 'Projeto',
        'horas': 30, 'aulas': (9, 16),
        'capacidades': ['LOG-CB03', 'LOG-CB06', 'LOG-CB09', 'LOG-CB10', 'LOG-CB11', 'LOG-CB12', 'LOG-CB13',
                        'LOG-CB14'],
        'socio': ['LOG-CS04'],
        'conhecimentos': ['1.2.3', '3.5', '3.5.1', '3.5.2', '3.6', '3.7', '3.8', '4.2', '5', '5.1', '5.2',
                          '7', '7.1', '7.1.1'],
        'contextualizacao': (
            'A manutenção quer entender o comportamento das prensas durante o turno. Um coletor grava, a cada hora, '
            'as leituras de temperatura e vibração de cada máquina em um arquivo CSV, mas ninguém consegue '
            'analisar os dados. O supervisor pediu uma ferramenta que mostre estatísticas por máquina e por hora, '
            'destaque os alertas e gere um relatório do turno.'),
        'desafio': (
            'Desenvolva, em quatro etapas com entregas parciais, o Monitor de Turno: (1) menu e entrada validada '
            'com laços; (2) estatísticas com vetores e a tabela máquina × hora em matriz; (3) leitura do CSV do '
            'coletor e gravação do relatório; (4) código limpo, README e publicação no GitHub, seguida de '
            'apresentação do produto.'),
        'resultados': ['Aplicação console Monitor de Turno', 'Arquivo relatorio_turno.txt gerado pelo programa',
                       'Repositório remoto no GitHub com README', 'Apresentação de 5 minutos'],
        'recursos': ['Visual Studio', 'Git e conta no GitHub (criada pelo próprio aluno)',
                     'Arquivo leituras_turno.csv fornecido pelo docente', 'Quadro Kanban simples da turma'],
        'etapas': ['Etapa 1 (aula 10): menu e validação de entrada com while e for',
                   'Etapa 2 (aula 12): vetores de leituras e matriz máquina × hora com totais',
                   'Etapa 3 (aula 14): leitura do CSV, tratamento de erros e gravação do relatório',
                   'Etapa 4 (aulas 15 e 16): refatoração com código limpo, README, publicação e apresentação'],
        'criterios': [
            ('D', ['LOG-CB03'], 'Usa laço de repetição para validar a entrada e para percorrer as leituras, sem '
                                'repetir blocos de código.'),
            ('D', ['LOG-CB10', 'LOG-CB06'], 'Armazena as leituras em vetor e a tabela máquina × hora em matriz e '
                                            'calcula média, máxima, mínima e totais corretamente nos dados de '
                                            'teste.'),
            ('D', ['LOG-CB12', 'LOG-CB09'], 'Lê o CSV fornecido e grava o relatório; trata arquivo ausente e linha '
                                            'inválida sem encerrar o programa de forma abrupta.'),
            ('G', ['LOG-CB11'], 'Código limpo: nomes significativos, métodos curtos com uma responsabilidade e sem '
                                'números mágicos (rubrica de 4 níveis).'),
            ('D', ['LOG-CB14'], 'O repositório remoto no GitHub tem README e commits correspondentes às quatro '
                                'etapas.'),
            ('G', ['LOG-CS04'], 'Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda '
                                '(rubrica de 4 níveis).'),
        ],
        'instrumentos': ['Portfólio das entregas por etapa (MSEP p. 128)',
                         'Prova prática: execução e apresentação do produto', 'Rubrica de código limpo',
                         'Ficha de observação da autonomia', 'Autoavaliação'],
        'evidencias': ['Commits de cada etapa', 'Saída do programa com os dados de teste',
                       'relatorio_turno.txt', 'README publicado', 'Registro da apresentação'],
        'orientacoes': [
            'Projeto (MSEP p. 118): manter entregas e prazos espaçados e acompanhar cada etapa no quadro Kanban.',
            'Métodos (funções) não constam nominalmente da ementa de LOG: tratá-los como meio para o código limpo '
            '(conhecimento 3.8) sem aprofundar parâmetros por referência.',
            'Usar cultura invariante ao converter números do CSV (ponto decimal) e discutir o problema com a '
            'cultura pt-BR.',
            'Em 4.2 (gerenciamento de dependências), demonstrar o NuGet com um pacote simples, sem torná-lo '
            'obrigatório no projeto.'],
        'recuperacao': (
            'Contínua: revisão da etapa entregue antes da etapa seguinte, com devolutiva por critério. Paralela: '
            'plano de estudos com novo conjunto de dados e entregas por etapa, negociado com o aluno '
            '(MSEP p. 158).'),
    },
    {
        'id': 'LOG-SA4', 'titulo': 'A semana perdida da equipe de manutenção', 'estrategia': 'Estudo de caso',
        'horas': 15, 'aulas': (17, 20),
        'capacidades': ['LOG-CB09', 'LOG-CB11', 'LOG-CB13', 'LOG-CB14'],
        'socio': ['LOG-CS03'],
        'conhecimentos': ['3.8', '6.1', '7', '7.1', '7.1.1', '7.1.2', '7.1.3', '7.2', '7.3'],
        'contextualizacao': (
            'Três técnicos mantinham o programa de monitoramento trocando arquivos por e-mail e pendrive. Em uma '
            'sexta-feira, uma versão antiga sobrescreveu as correções da semana e a linha ficou cinco dias sem '
            'alertas confiáveis. Houve discussão e acusações na equipe. A empresa adotou um serviço de '
            'versionamento em nuvem, um fluxo com branches e pull requests e uma regra de revisão de código. O caso '
            'é narrado com a solução adotada e os resultados dos três meses seguintes.'),
        'desafio': (
            'Em equipes, analisem o caso: causas técnicas e comportamentais, a solução adotada e alternativas. '
            'Comparem GitHub, Bitbucket e Azure Repos para o contexto da empresa. Reproduzam o fluxo com o Monitor '
            'de Turno da SA3: cada integrante abre um pull request com uma melhoria, revisa o de um colega e '
            'resolve um conflito provocado. Concluam com um parecer técnico e um acordo de trabalho da equipe.'),
        'resultados': ['Parecer técnico (1 a 2 páginas) sobre o caso', 'Pull requests revisados e mesclados',
                       'Conflito resolvido e documentado', 'Acordo de trabalho da equipe'],
        'recursos': ['Narrativa do caso (texto do docente)', 'Repositórios no GitHub da SA3',
                     'Documentação oficial dos três serviços', 'Lista de verificação de revisão de código'],
        'etapas': ['Leitura e análise do caso em equipe',
                   'Pesquisa comparativa orientada dos três serviços',
                   'Branches e pull requests com revisão',
                   'Conflito provocado e resolução',
                   'Redação do parecer técnico e do acordo de trabalho'],
        'criterios': [
            ('D', ['LOG-CB14'], 'Abre pull request com título e descrição da mudança e responde aos comentários da '
                                'revisão.'),
            ('D', ['LOG-CB14', 'LOG-CB13'], 'Resolve o conflito de mesclagem preservando as duas alterações '
                                            'corretas e o programa volta a compilar e passar nos casos de teste.'),
            ('D', ['LOG-CB09'], 'O parecer compara os três serviços em pelo menos três critérios e cita as fontes '
                                'consultadas.'),
            ('G', ['LOG-CB11'], 'A revisão de código aponta problemas de código limpo com sugestões concretas '
                                '(rubrica de 4 níveis).'),
            ('G', ['LOG-CS03'], 'Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o '
                                'conflito sem atribuir culpa (rubrica de 4 níveis).'),
        ],
        'instrumentos': ['Relatório: parecer técnico (MSEP p. 127-128)', 'Lista de verificação do pull request '
                         'e da mesclagem', 'Ficha de observação da inteligência emocional',
                         'Autoavaliação e avaliação por pares'],
        'evidencias': ['Links dos pull requests', 'Commit de mesclagem com o conflito resolvido',
                       'Parecer técnico', 'Acordo de trabalho assinado pela equipe'],
        'orientacoes': [
            'Estudo de caso (MSEP p. 116-117): apresentar a solução adotada e pedir que os alunos concordem, '
            'discordem ou proponham outra com argumentos técnicos.',
            'Branch, push, pull e clone não constam nominalmente da ementa; são conhecimentos instrumentais para '
            '7.2 (pull requests) e 7.3 (conflitos).',
            'Preparar o conflito com antecedência (duas alterações na mesma linha do método de classificação).',
            'Fechar a UC com a ponte para Programação Back-End e Projetos de Software.'],
        'recuperacao': (
            'Contínua: acompanhamento do fluxo de PR em cada equipe. Paralela: na aula 20, plantão de recuperação '
            'dos critérios ainda não atingidos nas SAs 1 a 4, enquanto os demais alunos realizam o desafio '
            'complementar; casos que persistirem seguem para o plano de estudos previsto no Regimento.'),
    },
]

# Aulas: (número, SA, tema, capacidades, conhecimentos, estratégias de ensino, atividade principal,
#         entregável, avaliação, complexidade)
AULAS = [
    (1, 'LOG-SA1', 'Acolhimento, diagnóstico e algoritmos na indústria',
     ['LOG-CB01', 'LOG-CB09'], ['1', '1.1', '1.2', '1.2.1'],
     'Exposição dialogada; dinâmica de grupo; atividade prática',
     'Ordenar os passos do setup de uma prensa e escrever o algoritmo do fechamento do turno',
     'Questionário diagnóstico e algoritmo em passos (versão 1)', 'Diagnóstica', 'Baixa'),
    (2, 'LOG-SA1', 'Pseudocódigo e fluxograma do fechamento do turno',
     ['LOG-CB01', 'LOG-CB04'], ['1.2.1', '1.3'],
     'Exposição dialogada; atividade prática',
     'Desenhar no draw.io o fluxograma do fechamento do turno',
     'Fluxograma (versão 1)', 'Formativa (lista de verificação do fluxograma)', 'Baixa'),
    (3, 'LOG-SA1', 'Do algoritmo ao programa: linguagens, .NET e Visual Studio',
     ['LOG-CB13', 'LOG-CB09'], ['2', '2.1', '2.2', '2.3', '2.3.1', '2.3.2', '4', '4.1', '4.3'],
     'Exposição dialogada; demonstração; atividade prática guiada',
     'Criar, compilar e executar o primeiro projeto console (Visual Studio e .NET CLI)',
     'Programa de boas-vindas do turno executando', 'Formativa (observação)', 'Média'),
    (4, 'LOG-SA1', 'Variáveis, tipos e cálculos do turno — entrega da SA1',
     ['LOG-CB05', 'LOG-CB06', 'LOG-CB12', 'LOG-CB09', 'LOG-CB13', 'LOG-CS01'],
     ['3', '3.1', '3.2', '3.3', '3.3.1', '3.3.2'],
     'Exposição dialogada; atividade prática; avaliação prática',
     'Implementar e testar os quatro indicadores do turno',
     'Programa da SA1 e tabela de casos de teste', 'Somativa da SA1 (prova prática) e autoavaliação', 'Média'),
    (5, 'LOG-SA2', 'Git local: versionando o trabalho; apresentação da SA2',
     ['LOG-CB14', 'LOG-CB02', 'LOG-CB12'],
     ['6', '6.1', '6.2', '6.2.1', '6.2.2', '6.2.3', '6.2.4', '6.2.5', '6.2.6'],
     'Exposição dialogada; atividade prática guiada',
     'Versionar a solução da SA1 e registrar os primeiros commits; ler o contexto da P-07',
     'Repositório local com commits', 'Formativa (git log)', 'Média'),
    (6, 'LOG-SA2', 'Decisões: if/else, operadores lógicos e tabela-verdade',
     ['LOG-CB02', 'LOG-CB07', 'LOG-CB08', 'LOG-CB04'], ['1.2.2', '1.3', '3.3.3', '3.4', '3.4.1', '3.4.2'],
     'Exposição dialogada; gameficação (tabela-verdade); atividade prática',
     'Montar a tabela-verdade e o fluxograma com decisões da regra da P-07',
     'Fluxograma com decisões', 'Formativa', 'Média'),
    (7, 'LOG-SA2', 'Decisões encadeadas, teste de mesa e depuração',
     ['LOG-CB08', 'LOG-CB09', 'LOG-CB13'], ['3.4.3', '4.3'],
     'Demonstração; atividade prática; desafio',
     'Implementar o classificador e depurar a versão defeituosa',
     'Teste de mesa e relato do defeito', 'Formativa', 'Média'),
    (8, 'LOG-SA2', 'Entrega da SA2: classificador da P-07',
     ['LOG-CB02', 'LOG-CB07', 'LOG-CB08', 'LOG-CB09', 'LOG-CB14', 'LOG-CS02'], ['3.4', '6.2'],
     'Atividade prática; avaliação prática; feedback',
     'Finalizar, testar com a bateria e entregar com o histórico de commits',
     'Programa da SA2 e git log', 'Somativa da SA2 (prova prática) e autoavaliação', 'Média'),
    (9, 'LOG-SA3', 'Projeto Monitor de Turno: planejamento e laço while',
     ['LOG-CB03', 'LOG-CB09'], ['1.2.3', '3.5', '3.5.2'],
     'Exposição dialogada; trabalho em grupo (planejamento); atividade prática',
     'Planejar as etapas no Kanban e criar o menu com validação de entrada',
     'Quadro de etapas e menu funcionando', 'Formativa', 'Média'),
    (10, 'LOG-SA3', 'Laço for, contadores e acumuladores — Etapa 1',
     ['LOG-CB03', 'LOG-CB06'], ['3.5', '3.5.1'],
     'Atividade prática; desafio',
     'Calcular média, máxima e mínima de leituras digitadas',
     'Etapa 1 do projeto', 'Formativa (portfólio, etapa 1)', 'Média'),
    (11, 'LOG-SA3', 'Vetores: as leituras do turno',
     ['LOG-CB10', 'LOG-CB03'], ['3.6'],
     'Exposição dialogada; atividade prática',
     'Armazenar as leituras em vetor, buscar extremos e contar alertas',
     'Funções de estatística com vetores', 'Formativa', 'Média'),
    (12, 'LOG-SA3', 'Matrizes: máquinas × horas — Etapa 2',
     ['LOG-CB10', 'LOG-CB12'], ['3.7'],
     'Atividade prática; desafio',
     'Montar a tabela máquina × hora com totais por linha e coluna',
     'Etapa 2 do projeto', 'Formativa (portfólio, etapa 2)', 'Alta'),
    (13, 'LOG-SA3', 'Lendo o arquivo do coletor (CSV) e gerenciando dependências',
     ['LOG-CB12', 'LOG-CB09', 'LOG-CB13'], ['4.2', '5', '5.2'],
     'Demonstração; atividade prática guiada',
     'Ler leituras_turno.csv, converter valores e tratar arquivo ausente',
     'Leitura do CSV funcionando', 'Formativa', 'Alta'),
    (14, 'LOG-SA3', 'Gerando o relatório e limpando o código — Etapa 3',
     ['LOG-CB11', 'LOG-CB09'], ['3.8', '5.1'],
     'Exposição dialogada; atividade prática; revisão em pares',
     'Gravar relatorio_turno.txt e refatorar em métodos com nomes claros',
     'Etapa 3 do projeto', 'Formativa (portfólio, etapa 3)', 'Alta'),
    (15, 'LOG-SA3', 'Versionamento em nuvem: publicando no GitHub',
     ['LOG-CB14', 'LOG-CB11'], ['7', '7.1', '7.1.1'],
     'Demonstração; atividade prática guiada',
     'Criar o repositório remoto, enviar o histórico e escrever o README',
     'Repositório publicado', 'Formativa', 'Média'),
    (16, 'LOG-SA3', 'Entrega e apresentação do Monitor de Turno — Etapa 4',
     ['LOG-CB03', 'LOG-CB10', 'LOG-CB11', 'LOG-CB14', 'LOG-CB09', 'LOG-CS04'], ['3.5', '3.6', '3.7', '3.8', '5'],
     'Seminário (apresentações); avaliação prática',
     'Apresentar o produto e executar com os dados de teste',
     'Produto final e apresentação', 'Somativa da SA3 (portfólio e prova prática) e autoavaliação', 'Alta'),
    (17, 'LOG-SA4', 'Estudo de caso: a semana perdida',
     ['LOG-CB14', 'LOG-CB09', 'LOG-CS03'], ['6.1', '7', '7.1', '7.1.1', '7.1.2', '7.1.3'],
     'Estudo de caso; trabalho em grupo; pesquisa orientada',
     'Analisar causas e comparar GitHub, Bitbucket e Azure Repos',
     'Quadro de análise do caso', 'Formativa', 'Média'),
    (18, 'LOG-SA4', 'Branches e pull requests com revisão de código',
     ['LOG-CB14', 'LOG-CB11'], ['7.2', '3.8'],
     'Demonstração; trabalho em grupo; revisão em pares',
     'Abrir, revisar e mesclar pull requests no repositório da equipe',
     'Pull requests revisados', 'Formativa', 'Média'),
    (19, 'LOG-SA4', 'Conflitos: provocar, entender e resolver',
     ['LOG-CB14', 'LOG-CB13'], ['7.3'],
     'Demonstração; atividade prática; trabalho em grupo',
     'Resolver o conflito provocado e iniciar o parecer técnico',
     'Commit de mesclagem e rascunho do parecer', 'Formativa', 'Média'),
    (20, 'LOG-SA4', 'Parecer técnico, recuperação e fechamento da UC',
     ['LOG-CB14', 'LOG-CB09', 'LOG-CS03'], ['7.2', '7.3'],
     'Painel temático; atividade prática; recuperação',
     'Entregar o parecer e o acordo de equipe; plantão de recuperação e desafio complementar',
     'Parecer técnico e acordo de trabalho', 'Somativa da SA4; recuperação paralela; autoavaliação da UC', 'Média'),
]

# Composição proposta da menção da UC, proporcional às horas de cada SA. A conversão em nota ou conceito e o
# critério de aprovação dependem do Regimento Comum do SENAI-SP (PC p. 69), ainda não disponibilizado.
PESOS_SA = {'LOG-SA1': 20, 'LOG-SA2': 20, 'LOG-SA3': 40, 'LOG-SA4': 20}

# Aprovação do docente responsável (Etapa 4 do briefing). Registro de 15/12/2026, resposta "Sim aprovo" ao plano v0.2
# apresentado com as quatro decisões abaixo. A ciência das coordenações técnica e pedagógica segue pendente (PEN-13).
APROVACAO_PLANO = {
    'data': (2026, 12, 15), 'responsavel': 'Docente responsável', 'versao_plano': 'v0.2', 'versao_sas': 'v0.1',
    'parecer': ('Aprovado sem ajustes: 4 SAs e estratégias; Visual Studio 2026 Community como IDE principal '
                '(VS Code como alternativa); pesos 20/20/40/20; mesma empresa fictícia em todas as SAs. '
                'Ciência das coordenações pendente (PEN-13).'),
}


# Produção das aulas (Etapa 5 do briefing). Uma entrada por aula produzida; as demais seguem "Não iniciado".
# Status de produção conforme o briefing; nenhuma aula recebe "Aprovado" sem o registro da validação do responsável.
# 'atividades': (nº, tipo da seção F do briefing, descrição, capacidades). 'materiais': observação por tipo de material
# (DimTipoMaterial); 'nao_aplicavel': tipos que não se aplicam à aula, com o motivo.
PRODUCAO_AULAS = {
    1: {
        'status': 'Aprovado', 'versao': 'v0.3', 'data': (2026, 12, 17), 'responsavel': 'Equipe (Claude)',
        # Histórico de validação da aula, em ordem: (versão, data, status, responsável, parecer).
        'validacoes': [
            ('v0.1', (2026, 12, 15), 'Aguardando validação', None, None),
            ('v0.1', (2026, 12, 15), 'Necessita ajustes', 'Docente responsável',
             '"Achei muito complexo para primeira aula, tem que ser algo mais simples para os alunos." Pontos marcados: '
             'contas do desafio, muitos conceitos, etapas e atividades, diagnóstica longa. Caminho escolhido: cotidiano e '
             'fábrica. Pedido adicional: "Quero ferramentas para desenvolver e o que for proposto já desenvolvido para ter '
             'material de embasamento."'),
            ('v0.2', (2026, 12, 17), 'Aguardando validação', None, None),
            ('v0.2', (2026, 12, 17), 'Necessita ajustes', 'Docente responsável',
             'Exemplos aprovados. Pedidos: "Quero mais exemplos do cotidiano dos alunos relacionado praticar um esporte, '
             'jogar videogame"; nos slides, uma sequência didática com cada atividade mostrando o que vai ser ensinado, a '
             'ferramenta a ser utilizada e o que esperar do aluno; tutorial para o docente aplicar e conduzir a aula.'),
            ('v0.3', (2026, 12, 17), 'Aguardando validação', None, None),
            ('v0.3', (2026, 12, 17), 'Aprovado', 'Docente responsável', 'Aprovado sem ajustes ("Aprovo a v0.3").'),
        ],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Preciso ou ambíguo?', ['LOG-CB01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Dinâmica "Só faço o que está escrito"', ['LOG-CB01']),
            (3, 'Atividade prática guiada', 'AT03 — No draw.io: o café da equipe', ['LOG-CB01']),
            (4, 'Atividade individual', 'AT04 — Setup da prensa: pôr os passos em ordem', ['LOG-CB01']),
            (5, 'Desafio profissional', 'AT05 — O diagrama das peças boas (draw.io)', ['LOG-CB01', 'LOG-CB09']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O percentual de refugo', ['LOG-CB09']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Peças boas com as caixas prontas',
             ['LOG-CB01', 'LOG-CB09']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf. Guia do draw.io com 12 telas reais em '
                      '../Ferramentas/Guia_drawio (md e pdf)',
            'MAT-03': '40 slides em sequência didática (abertura de cada atividade: o que vai ser ensinado, ferramenta, o que '
                      'esperar do aluno), com notas; Apresentacao.pdf (sem notas) para os alunos; gerado por '
                      '_fontes/slides_log_a001.js',
            'MAT-04': 'AT01 a AT07, ficha do turno e folha do setup, em .md e .pdf; 7 arquivos .drawio prontos '
                      '(4 exemplos resolvidos, entre eles esporte e videogame, e 3 arquivos iniciais)',
            'MAT-06': 'Avaliação diagnóstica de 20 min (.md e .pdf) e critérios e instrumentos da aula',
            'MAT-07': 'Gabarito com as soluções prontas no draw.io (AT03, AT05/AT07, AT06) e as imagens',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com telas do draw.io; figuras da AT02, registro da diagnóstica (.xlsx, fórmulas testadas) e '
                      'demonstração em C# testada',
        },
        'nao_aplicavel': {
            'MAT-05': 'Sem código-fonte para o aluno nesta aula (C# começa na Aula 3); o algoritmo é desenhado no '
                      'draw.io (Atividades/drawio). Ver Codigo_Fonte/LEIA-ME.md.',
        },
    },
    2: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 18), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 18), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 18), 'Aprovado', 'Docente responsável', 'Aprovado sem ajustes ("Aprovo a v0.1").')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Qual é o símbolo?', ['LOG-CB04']),
            (2, 'Atividade prática guiada', 'AT02 — Transformar em fluxograma (draw.io)', ['LOG-CB04']),
            (3, 'Atividade individual', 'AT03 — Pseudocódigo da pontuação no videogame (Bloco de Notas)', ['LOG-CB01']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Caça aos erros: inspeção da primeira peça',
             ['LOG-CB01', 'LOG-CB04']),
            (5, 'Desafio profissional', 'AT05 — Fluxograma e pseudocódigo do fechamento do turno (versão 1)',
             ['LOG-CB01', 'LOG-CB04']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — As quatro contas do turno', ['LOG-CB01', 'LOG-CB04']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Fechamento do turno com os símbolos prontos',
             ['LOG-CB01', 'LOG-CB04']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf. Guia do draw.io com a nova seção 11 (símbolos)',
            'MAT-03': '31 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para '
                      'os alunos; gerado por _fontes/slides_log_a002.js',
            'MAT-04': 'AT01 a AT07 e ficha do turno, em .md e .pdf; 7 arquivos .drawio (legenda, 2 exemplos, 4 '
                      'iniciais) e 3 pseudocódigos .txt (2 exemplos, 1 com lacunas)',
            'MAT-06': 'Critérios e instrumentos da aula (lista de verificação C1 a C4)',
            'MAT-07': 'Gabarito com as soluções prontas no draw.io e em .txt (AT02 a AT07) e as imagens',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com telas do draw.io',
        },
        'nao_aplicavel': {
            'MAT-05': 'Sem código-fonte para o aluno (C# começa na Aula 3); fluxograma no draw.io e pseudocódigo no '
                      'Bloco de Notas. Ver Codigo_Fonte/LEIA-ME.md.',
        },
    },
    3: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 18), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 18), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 18), 'Aprovado', 'Docente responsável', 'Aprovado sem ajustes ("Aprovo a v0.1").')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Compilada ou interpretada?', ['LOG-CB09']),
            (2, 'Atividade prática guiada', 'AT02 — Meu primeiro projeto no Visual Studio', ['LOG-CB13']),
            (3, 'Atividade individual', 'AT03 — O placar do jogo (Visual Studio)', ['LOG-CB09', 'LOG-CB13']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Caça aos erros: o aviso da linha de estampagem', ['LOG-CB13']),
            (5, 'Desafio profissional', 'AT05 — A tela de boas-vindas do fechamento do turno (Visual Studio)',
             ['LOG-CB13', 'LOG-CB09']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O placar pelo terminal (dotnet new e dotnet run)',
             ['LOG-CB13']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Boas-vindas com lacunas',
             ['LOG-CB13', 'LOG-CB09']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf. Novo Guia do Visual Studio com 11 telas reais em '
                      '../Ferramentas/Guia_Visual_Studio (md e pdf)',
            'MAT-03': '37 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para '
                      'os alunos; gerado por _fontes/slides_log_a003.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com as telas esperadas (capturas reais do console)',
            'MAT-05': '4 projetos C# (.NET 10) para o aluno: 2 exemplos resolvidos (videogame e esporte) e 2 iniciais '
                      '(AT04 com erros, AT07 com lacunas); compilados em 18/12/2026; gerados por _fontes/codigo_a003.py',
            'MAT-06': 'Critérios e instrumentos da aula (lista de verificação C1 a C4 e registro rápido da turma)',
            'MAT-07': 'Gabarito com 4 projetos de solução (AT03, AT04, AT05, AT07) compilados e executados, e as telas '
                      'reais',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com as telas do Visual Studio e do '
                      'Terminal; projeto da demonstração',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, a pasta '
                         '`Codigo_Fonte` (projetos C#), `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do '
                         'Visual Studio (`../Ferramentas/Guia_Visual_Studio.pdf`). São do docente: `Plano_de_Aula.md`, '
                         '`Apresentacao.pptx` (as anotações do apresentador trazem respostas), `Avaliacao/` (lista de '
                         'verificação e registro da turma) e `Material_do_Docente/`; os gabaritos '
                         '(`Material_do_Docente/Gabaritos/`) e o projeto da demonstração não acompanham o material do '
                         'aluno.'),
    },
    4: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 22), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 22), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 22), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da prova (valores esperados na tabela, '
                        'consulta ao material, interpretação do CR03, AT07 com os mesmos critérios).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Que tipo de variável?', ['LOG-CB05', 'LOG-CB12']),
            (2, 'Atividade prática guiada', 'AT02 — O aproveitamento no futsal (Visual Studio)', ['LOG-CB06', 'LOG-CB12']),
            (3, 'Atividade individual', 'AT03 — A pontuação na corrida do videogame (Visual Studio)',
             ['LOG-CB05', 'LOG-CB06', 'LOG-CB12']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Caça aos erros de cálculo: a campanha do time',
             ['LOG-CB06', 'LOG-CB09']),
            (5, 'Desafio profissional', 'AT05 — Prova prática da SA1: o fechamento do turno (Visual Studio)',
             ['LOG-CB05', 'LOG-CB06', 'LOG-CB09', 'LOG-CB12', 'LOG-CB13', 'LOG-CS01']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — E se a linha ficou parada o turno todo?',
             ['LOG-CB09']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da entrega passo a passo',
             ['LOG-CB05', 'LOG-CB06', 'LOG-CB09', 'LOG-CB12', 'LOG-CB13', 'LOG-CS01']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com 3 exemplos resolvidos (videogame e esporte) e '
                      'telas reais do Visual Studio. Guia do Visual Studio da Aula 3, sem alteração',
            'MAT-03': '42 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para '
                      'os alunos; sem o código da solução da prova; gerado por _fontes/slides_log_a004.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = prova prática da SA1, com a tabela de casos de teste) e a '
                      'folha de autoavaliação da SA1',
            'MAT-05': '4 projetos C# (.NET 10) para o aluno: 3 exemplos resolvidos (personagem, basquete, corrida) e o '
                      'inicial da AT04 (compila, com 2 erros de cálculo), mais SA1_ponto_de_partida.txt; compilados em '
                      '18/12/2026 e 22/12/2026; gerados por _fontes/codigo_a004.py',
            'MAT-06': 'Critérios e instrumentos da SA1 (lista de verificação da prova, lista do fluxograma, rubrica do '
                      'CR06, registro vazio) e o caso da recuperação paralela (setor de embalagem), em .md e .pdf',
            'MAT-07': 'Gabarito com 5 projetos de solução (AT02, AT03, AT04, SA1, recuperação) compilados e executados, '
                      'saídas reais e tabela de erros típicos conferida',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com as telas do Visual Studio e a '
                      'condução da prova',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/` (caderno de '
                         'atividades e folha de autoavaliação), a pasta `Codigo_Fonte` (projetos C#), '
                         '`Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Visual Studio '
                         '(`../Ferramentas/Guia_Visual_Studio.pdf`). São do docente: `Plano_de_Aula.md`, '
                         '`Apresentacao.pptx` (as anotações do apresentador trazem respostas), `Avaliacao/` (listas, '
                         'rubrica e registro da SA1) e `Material_do_Docente/`; os gabaritos '
                         '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. O caso da recuperação '
                         '(`Avaliacao/Recuperacao_SA1_Embalagem.pdf`) é entregue só aos alunos que precisam dela.'),
    },
    5: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 22), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 22), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 22), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (git config sem '
                        '--global, LOG-CS02 sem nível na Aula 5, casos de dúvida de R1 a R6, commits no Terminal, '
                        'AT05 no papel).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Cópias, servidor ou Git?', ['LOG-CB14']),
            (2, 'Atividade prática guiada', 'AT02 — O treino de Git com a ficha do jogador (Terminal)', ['LOG-CB14']),
            (3, 'Atividade individual', 'AT03 — A SA1 sob controle de versão (Terminal e Visual Studio)', ['LOG-CB14']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O repositório do colega (Terminal)', ['LOG-CB14']),
            (5, 'Desafio profissional', 'AT05 — Desafio da SA2: a tabela das faixas da P-07 (papel)',
             ['LOG-CB02', 'LOG-CB12', 'LOG-CS02']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O que mudou? (git diff)', ['LOG-CB14']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT03 com as telas esperadas',
             ['LOG-CB14']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o exemplo resolvido do placar do futsal e o '
                      'histórico real. Novo Guia do Git com 12 telas reais do Terminal e 2 do Visual Studio em '
                      '../Ferramentas/Guia_Git (md e pdf)',
            'MAT-03': '43 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para '
                      'os alunos; tabela de correção da AT05 vazia (preenchida ao vivo); gerado por '
                      '_fontes/slides_log_a005.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = desafio da SA2 no papel), com o semáforo de autoavaliação',
            'MAT-05': '3 projetos para o aluno: TreinoGit_FichaJogador (sem repositório), Exemplo_PlacarFutsal '
                      '(repositório com 3 commits) e AT04_RepositorioDoColega (4 commits e trabalho pendente); 6 '
                      'roteiros testados com o Git 2.51.2 e o .NET 10 em 22/12/2026; gerados por _fontes/codigo_a005.py',
            'MAT-06': 'Critérios e instrumentos da aula (lista de verificação R1 a R6 do repositório, conferência da '
                      'AT05, observação do pensamento analítico sem nível, semáforo, devolutiva da SA1, registro vazio)',
            'MAT-07': 'Gabarito com as saídas reais do Git de todas as atividades, as correções testadas (bin e obj no '
                      'commit, git init na pasta errada) e o repositório do treino concluído',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com as telas reais do Terminal e do Visual '
                      'Studio, a demonstração com as saídas do Git e a conferência do laboratório; projeto da '
                      'demonstração',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, a pasta '
                         '`Codigo_Fonte` em `.zip` (os repositórios prontos levam a pasta escondida `.git`), '
                         '`Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Git '
                         '(`../Ferramentas/Guia_Git.pdf`). São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as '
                         'anotações do apresentador trazem respostas), `Avaliacao/` (lista R1 a R6, observação e '
                         'registro) e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                         'acompanham o material do aluno. A recuperação da SA1 '
                         '(`../Aula_004/Avaliacao/Recuperacao_SA1_Embalagem.pdf`) é entregue só aos alunos que precisam '
                         'dela.'),
    },
    6: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 22), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 22), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 22), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (respostas só nas '
                        'anotações, projeto da SA2 criado no Terminal, dois commits, leitura 6 NÃO CRÍTICO até a Aula 7, '
                        'LOG-CS02 sem nível, casos de dúvida de S1 a S6, placar da AT01 sem nota).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Jogo: verdadeiro ou falso? (cartões V, F, E e OU, por equipe)',
             ['LOG-CB07']),
            (2, 'Atividade prática guiada', 'AT02 — O bônus do artilheiro (if, || e else no Visual Studio)',
             ['LOG-CB08', 'LOG-CB07']),
            (3, 'Atividade individual', 'AT03 — O fluxograma do bônus do artilheiro (draw.io)', ['LOG-CB04']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Fim da partida de basquete 3x3: caça aos erros',
             ['LOG-CB07', 'LOG-CB08', 'LOG-CS02']),
            (5, 'Desafio profissional', 'AT05 — Desafio da SA2: CRÍTICO ou não (etapas 2 a 4, com 2 commits)',
             ['LOG-CB02', 'LOG-CB07', 'LOG-CB08', 'LOG-CB04', 'LOG-CS02']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — Quando a prensa está NORMAL?', ['LOG-CB07']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB02', 'LOG-CB07', 'LOG-CB08', 'LOG-CB04']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com os exemplos resolvidos da barra de energia, do '
                      '"Passa de fase?" e dos cartões do futsal (saídas reais e fluxogramas reais do draw.io). Seções '
                      'novas nos guias de ferramentas: draw.io 12 (losango), Visual Studio 13 (projeto de '
                      'inicialização) e Git 17 (projeto novo na mesma solução), com telas reais (md e pdf)',
            'MAT-03': '54 slides em sequência didática (abertura de cada atividade), com notas; as respostas das 10 '
                      'rodadas da AT01 e da correção da AT05 ficam só nas anotações; Apresentacao.pdf para os alunos; '
                      'gerado por _fontes/slides_log_a006.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = desafio da SA2, etapas 2 a 4), com os cartões V, F, E e OU '
                      'para recortar e o semáforo de autoavaliação; arquivos iniciais do draw.io em Atividades/drawio',
            'MAT-05': '5 projetos para o aluno (Exemplo_BarraDeEnergia, Exemplo_PassaDeFase, Exemplo_CartoesFutsal, '
                      'AT02_BonusArtilheiro, AT04_FimDePartida) e o ponto de partida da SA2; 15 programas (exemplos, '
                      'soluções e variantes com erro) compilados sem avisos e executados com o .NET 10 em 22/12/2026; '
                      'erros comuns testados (_fontes/erros_a006.py); gerados por _fontes/codigo_a006.py',
            'MAT-06': 'Critérios e instrumentos da aula (LOG-SA2-CR01 a CR06 hoje e na avaliação, lista S1 a S6 com '
                      'casos de dúvida, gameficação da AT01 sem nota, segunda observação do pensamento analítico sem '
                      'nível, semáforo, devolutiva da Aula 5, registro vazio)',
            'MAT-07': 'Gabarito com as respostas das rodadas da AT01, as saídas reais das atividades, as soluções da '
                      'AT03 e da AT05 no draw.io, o histórico real do Git da SA2 e os erros testados (CS0029, CS0642, '
                      'CS8641, CS1513)',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com as telas reais do draw.io, do Terminal '
                      'e do Visual Studio, a demonstração "Passa de fase?" (projeto em Material_do_Docente) e as '
                      'saídas reais; tabela de problemas comuns',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/` (imprima uma folha '
                         'de cartões por equipe: a última página do caderno), as pastas `Codigo_Fonte` e '
                         '`Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e os '
                         'guias das ferramentas (`../Ferramentas/Guia_drawio.pdf`, seção 12; '
                         '`../Ferramentas/Guia_Visual_Studio.pdf`, seção 13; `../Ferramentas/Guia_Git.pdf`, seção 17). '
                         'São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem '
                         'as respostas das rodadas e da correção), `Avaliacao/` (lista S1 a S6, observação e registro) '
                         'e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o '
                         'material do aluno.'),
    },
    7: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 22), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 22), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 22), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (respostas só nas '
                        'anotações, telas do depurador na versão antiga só no gabarito, três commits, relato do defeito no '
                        'papel e recolhido, bateria do docente na Aula 8, letras ainda param o programa, LOG-CS02 sem '
                        'nível, casos de dúvida de C1 a C7, placar da AT01 sem nota).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Jogo: qual caminho? (1, 2 ou 3 dedos, por equipe)', ['LOG-CB08']),
            (2, 'Atividade prática guiada', 'AT02 — O nível do jogador (else if no Visual Studio)',
             ['LOG-CB08', 'LOG-CB09']),
            (3, 'Atividade individual', 'AT03 — Teste de mesa: as estrelas da fase (papel)', ['LOG-CB09']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O depurador nas estrelas da fase (Visual Studio)',
             ['LOG-CB13', 'LOG-CB09']),
            (5, 'Desafio profissional', 'AT05 — Desafio da SA2: três faixas, recusa, teste de mesa e o defeito da '
             'versão antiga (etapas 4 a 6, com 3 commits)',
             ['LOG-CB08', 'LOG-CB09', 'LOG-CB13', 'LOG-CB04', 'LOG-CB07', 'LOG-CS02']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O nível do jogador com recusa', ['LOG-CB08']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB08', 'LOG-CB09', 'LOG-CB13']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com os exemplos resolvidos da barra de energia '
                      'completa e do resultado da partida, um teste de mesa resolvido e a ficha didática do sensor '
                      '(fictícia). Seções novas nos guias de ferramentas: draw.io 13 (losangos em cascata), Visual '
                      'Studio 14 (depurador) e Git 18 (commits da Aula 7), com telas reais (md e pdf)',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; as respostas das 10 '
                      'rodadas da AT01, do teste de mesa e do defeito da versão antiga ficam só nas anotações; '
                      'Apresentacao.pdf para os alunos; gerado por _fontes/slides_log_a007.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = desafio da SA2, etapas 4 a 6), com as tabelas do teste de '
                      'mesa, o relato do defeito e o semáforo de autoavaliação; fluxogramas dos exemplos em '
                      'Atividades/drawio',
            'MAT-05': '5 projetos para o aluno (Exemplo_BarraCompleta, Exemplo_ResultadoDaPartida, '
                      'AT02_NivelDoJogador, Treino_EstrelasDaFase, SA2_VersaoAntiga_P07); 25 programas testados com o '
                      '.NET 10 em 22/12/2026: 24 compilaram sem avisos e 1 não compila de propósito (CS8641); gerados '
                      'por _fontes/codigo_a007.py',
            'MAT-06': 'Critérios e instrumentos da aula (LOG-SA2-CR01 a CR06 hoje e na avaliação, lista C1 a C7 com '
                      'casos de dúvida, gameficação da AT01 sem nota, terceira observação do pensamento analítico sem '
                      'nível, semáforo, devolutiva da Aula 6, registro vazio)',
            'MAT-07': 'Gabarito com as respostas das rodadas da AT01, os testes de mesa, a sequência do depurador, as '
                      'saídas reais, as soluções da AT02 e da AT05 no draw.io, o histórico real do Git da SA2 e as '
                      'versões com erro testadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com as telas reais do draw.io, do Terminal '
                      'e do depurador do Visual Studio, a demonstração da barra completa (projeto em '
                      'Material_do_Docente) e as saídas reais; tabela de problemas comuns',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas '
                         '`Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), '
                         '`Referencias.md` e os guias das ferramentas (`../Ferramentas/Guia_drawio.pdf`, seção 13; '
                         '`../Ferramentas/Guia_Visual_Studio.pdf`, seção 14; `../Ferramentas/Guia_Git.pdf`, seção 18). '
                         'São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem '
                         'as respostas das rodadas, do teste de mesa e do defeito), `Avaliacao/` (lista C1 a C7, '
                         'observação e registro) e `Material_do_Docente/`; os gabaritos '
                         '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.'),
    },
    8: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 22), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 22), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 22), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (12 casos certos no '
                        'CR01, correção até o fim da prova, prova com consulta, explicação escrita na Parte C, commit da '
                        'entrega, AT07 pelos mesmos critérios, conferidor opcional, casos de dúvida da lista de '
                        'verificação, compressor fictício na recuperação).')],
        'atividades': [
            (1, 'Atividade prática guiada', 'AT01 — A parada nos boxes (Visual Studio)',
             ['LOG-CB02', 'LOG-CB07', 'LOG-CB08']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: detetive do código (1 a 5 dedos, por equipe)',
             ['LOG-CB07', 'LOG-CB08', 'LOG-CB09']),
            (3, 'Atividade em dupla ou equipe', 'AT03 — Correção comentada do teste de mesa (papel)',
             ['LOG-CB08', 'LOG-CB09']),
            (4, 'Atividade individual', 'AT04 — O que falta no meu trabalho? (Terminal)', ['LOG-CB14']),
            (5, 'Desafio profissional', 'AT05 — Prova prática da SA2: a entrega do classificador da P-07 (etapa 7)',
             ['LOG-CB02', 'LOG-CB07', 'LOG-CB08', 'LOG-CB09', 'LOG-CB14', 'LOG-CS02']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A parada diz o que fazer',
             ['LOG-CB07', 'LOG-CB08']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB02', 'LOG-CB07', 'LOG-CB08', 'LOG-CB09', 'LOG-CB14', 'LOG-CS02']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a revisão em quatro ideias, o exemplo resolvido '
                      'do controle do videogame, os defeitos que se parecem, a bateria de casos e o commit da entrega. '
                      'Guias das ferramentas da Aula 7, sem alteração',
            'MAT-03': '44 slides em sequência didática (abertura de cada atividade), com notas; as respostas das 7 '
                      'rodadas da AT02, da AT03 e da Parte B ficam só nas anotações, e o código da P-07 não aparece; '
                      'Apresentacao.pdf para os alunos; gerado por _fontes/slides_log_a008.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = prova prática da SA2, em quatro partes) e a folha de '
                      'autoavaliação da SA2; fluxograma do exemplo em Atividades/drawio',
            'MAT-05': '2 projetos para o aluno (Exemplo_ControleDoVideogame, AT01_ParadaNosBoxes); 28 programas testados '
                      'com o .NET 10 em 22/12/2026, sem erros nem avisos; gerados por _fontes/codigo_a008.py',
            'MAT-06': 'Critérios e instrumentos da SA2 (bateria do docente com 12 casos, tabela de erros, lista de '
                      'verificação, rubrica do CR06, registro vazio), o conferidor opcional Conferir_SA2.ps1 e o caso da '
                      'recuperação paralela (compressor de ar), em .md e .pdf',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT01, da AT06, da SA2 e '
                      'da recuperação, os fluxogramas no draw.io, o histórico real do Git e as versões com erro testadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com a rota da prova, a conversa de 4 minutos '
                      'com cada aluno, o uso do conferidor e a tabela de problemas comuns',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas '
                         '`Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides) e '
                         '`Referencias.md`. Os guias das ferramentas são os da Aula 7. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` (bateria, conferidor, rubrica, registro e recuperação) e `Material_do_Docente/`; '
                         'os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. A folha da '
                         'recuperação é entregue só a quem precisa dela.'),
    },
    9: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 22), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 22), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 22), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (pasta e repositório '
                        'próprios do Monitor de Turno, um padrão só de laço, menu começando em -1 e escrito primeiro sem '
                        'while, opções 1 e 2 em construção, quadro de papel por grupo, cartão em Feito só com o teste de '
                        'todos, seta reta aceita, letras ainda param o programa, LOG-CS04 sem nível, placar sem nota, '
                        'casos de dúvida da lista M1 a M6).')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — A senha da fase (papel, draw.io e conferência no Visual Studio)',
             ['LOG-CB03', 'LOG-CB09']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: quantas vezes? (dedos, por equipe)', ['LOG-CB03']),
            (3, 'Atividade prática guiada', 'AT03 — O narrador da partida, com o programa que nunca para (Visual Studio)',
             ['LOG-CB03', 'LOG-CB09']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O quadro do Monitor de Turno (papel e post-it)', ['LOG-CB09']),
            (5, 'Desafio profissional', 'AT05 — O menu que volta até Sair e o primeiro commit do projeto da SA3',
             ['LOG-CB03', 'LOG-CB09']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — Adivinhe a camisa do craque', ['LOG-CB03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB03', 'LOG-CB09']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a ideia de repetição pelas vidas do jogo, a seta '
                      'que volta, o while em três peças, o programa que nunca para e a abertura da SA3. Seções novas nos '
                      'guias: draw.io (14), Visual Studio (15) e Git (19), com telas reais',
            'MAT-03': '49 slides em sequência didática (abertura de cada atividade), com notas; as respostas da AT01 e '
                      'das 7 rodadas da AT02 ficam só nas anotações, e o código pronto do menu não aparece; '
                      'Apresentacao.pdf para os alunos; gerado por _fontes/slides_log_a009.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; 3 arquivos do draw.io em Atividades/drawio (2 '
                      'exemplos prontos e as caixas da AT01, sem as setas)',
            'MAT-05': '4 projetos para o aluno (Exemplo_Vidas, Exemplo_VoltasNaPista, AT01_SenhaDaFase, '
                      'AT03_NarradorDaPartida); 29 programas testados com o .NET 10 em 22/12/2026: 27 compilam e 2 falham '
                      'de propósito (CS0136 e CS0029); gerados por _fontes/codigo_a009.py',
            'MAT-06': 'Critérios formativos (lista M1 a M6, conferência Q1 a Q4 do quadro, primeira observação da '
                      'autonomia sem nível, registro vazio) e a folha Devolutiva_SA2, em branco, em .md e .pdf',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03, da AT05 e da AT06, '
                      '3 fluxogramas no draw.io e as versões com erro testadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com o projeto Demonstracao_Vidas para '
                      'escrever o while ao vivo, perguntas para ajudar sem dar a resposta e a tabela de problemas comuns',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas '
                         '`Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), '
                         '`Referencias.md` e os guias atualizados da pasta `Ferramentas`. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                         'acompanham o material do aluno. A folha `Devolutiva_SA2`, preenchida pelo docente, é entregue '
                         'a cada aluno em particular.'),
    },
    10: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 23), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 23), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 23), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (resumo do turno na '
                        'Etapa 1, leituras não guardadas uma a uma, só temperatura, laço com nome, x++ só na linha do for, '
                        'máxima começa em 0 e mínima em 150, registrar de novo zera, quantidade sem recusa, folha do '
                        'portfólio única para as quatro etapas, LOG-CS04 sem nível, placar sem nota, campos Educação para o '
                        'Trabalho e Adequações, casos de dúvida da lista P1 a P6).')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — A contagem da largada, do while para o for (papel, draw.io e Visual Studio)',
             ['LOG-CB03']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: o placar vivo, com contador e acumulador (cartões, por equipe)',
             ['LOG-CB03', 'LOG-CB06']),
            (3, 'Atividade prática guiada', 'AT03 — O campeonato: contar, somar e calcular a média (Visual Studio)',
             ['LOG-CB03', 'LOG-CB06']),
            (4, 'Atividade prática guiada', 'AT04 — O recorde do videogame: o maior valor (papel e Visual Studio)',
             ['LOG-CB03']),
            (5, 'Desafio profissional', 'AT05 — A Etapa 1 do Monitor de Turno: leituras com recusa, resumo e commit',
             ['LOG-CB03', 'LOG-CB06']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A disputa de pênaltis', ['LOG-CB03', 'LOG-CB06']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB03', 'LOG-CB06']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o for a partir do while, contador, acumulador, média, '
                      'maior valor e a leitura que insiste. Seção nova no Guia do Git (20), com telas reais',
            'MAT-03': '51 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades '
                      'e o código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; '
                      'gerado por _fontes/slides_log_a010.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; 3 arquivos do draw.io em Atividades/drawio (2 '
                      'exemplos prontos e as caixas da AT01, sem as setas)',
            'MAT-05': '8 projetos para o aluno (5 exemplos resolvidos e os pontos de partida da AT01, da AT03 e da AT04); 44 '
                      'programas testados com o .NET 10 em 23/12/2026: 41 compilam e 3 falham de propósito (CS0103, '
                      'CS0642 e CS1002); gerados por _fontes/codigo_a010.py',
            'MAT-06': 'Critérios formativos (lista P1 a P6, observação da autonomia sem nível, registro vazio) e a folha '
                      'Portfolio_SA3, em branco, para as quatro etapas, em .md e .pdf',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT01, da AT03, da AT04, da '
                      'AT05 e da AT06, 3 fluxogramas no draw.io e as versões com erro testadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com o projeto Demonstracao_Aquecimento para '
                      'escrever o for ao vivo, o PontoDePartida_Menu para quem não terminou a Aula 9, perguntas para ajudar '
                      'sem dar a resposta e a tabela de problemas comuns',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas '
                         '`Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), '
                         '`Referencias.md` e o Guia do Git atualizado da pasta `Ferramentas`. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                         'acompanham o material do aluno. A folha `Portfolio_SA3` é impressa, uma por aluno, e fica com o '
                         'docente entre as etapas.'),
    },
    11: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 23), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 23), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 23), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (contas sem métodos até a '
                        'Aula 14, quantidade de 1 a 8, alerta a partir de 70 °C, só temperatura e só a P-07, posição com i e '
                        'i + 1 na tela, vetor vazio antes do menu, contas da opção 1 para a opção 2, foreach, List e Max() não '
                        'ensinados, palavra "matriz" reservada para a Aula 12, sem folha nova do portfólio, LOG-CS04 sem '
                        'nível, placar sem nota, casos de dúvida da lista V1 a V6).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Os baús do jogo: posição, valor e percorrer (papel)', ['LOG-CB10']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: o vetor humano (cartões, por equipe)', ['LOG-CB10', 'LOG-CB03']),
            (3, 'Atividade prática guiada', 'AT03 — Os gols jogo a jogo, com a posição que não existe (Visual Studio)',
             ['LOG-CB10', 'LOG-CB03']),
            (4, 'Atividade prática guiada', 'AT04 — O ranking da rodada: o maior valor e a posição dele (papel e Visual '
             'Studio)', ['LOG-CB10', 'LOG-CB03']),
            (5, 'Desafio profissional', 'AT05 — As leituras do turno num vetor: lista, alertas, resumo e commit',
             ['LOG-CB10', 'LOG-CB03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O artilheiro do time, com dois vetores',
             ['LOG-CB10', 'LOG-CB03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB10', 'LOG-CB03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o vetor como fileira de armários, posição e valor, '
                      'percorrer com o for, contar, guardar a posição do melhor e a posição que não existe. Seção nova no '
                      'Guia do Visual Studio (16), com tela real',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades '
                      'e o código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; '
                      'gerado por _fontes/slides_log_a011.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; os cartões da AT02 para recortar '
                      '(Cartoes_AT02.pdf) e 1 fluxograma pronto do draw.io em Atividades/drawio',
            'MAT-05': '7 projetos para o aluno (5 exemplos resolvidos e os pontos de partida da AT03 e da AT04); 64 '
                      'programas testados com o .NET 10 em 23/12/2026: 57 compilam, 8 deles param de propósito com exceção, '
                      'e 7 não compilam de propósito (CS0029, CS0136, CS0165, CS0270, CS0650, CS1061 e CS1955); gerados por '
                      '_fontes/codigo_a011.py',
            'MAT-06': 'Critérios formativos (lista V1 a V6 com casos de dúvida, visto do ajuste da Etapa 1 na folha '
                      'Portfolio_SA3 da Aula 10, observação da autonomia sem nível, registro vazio)',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03, da AT04, da AT05 e da '
                      'AT06, 2 fluxogramas no draw.io e as versões com erro testadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com o projeto Demonstracao_Camisas para '
                      'escrever o vetor ao vivo, o PontoDePartida_Etapa1 para quem não terminou a Aula 10, perguntas para '
                      'ajudar sem dar a resposta e a tabela de problemas comuns',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas '
                         '`Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), '
                         '`Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                         'acompanham o material do aluno. Os cartões `Cartoes_AT02.pdf` são impressos, uma folha por '
                         'equipe. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.'),
    },
    12: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 23), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G '
                        'do plano (dados das três prensas escritos no código, totais são os alertas, linha é prensa e '
                        'coluna é hora, tamanho em variáveis, opções 1 a 3 sem mudança, alerta a partir de 70 °C nas '
                        'três prensas, foreach e métodos prontos não ensinados, LOG-SA3-CR02 conferido na folha do '
                        'portfólio, LOG-CS04 sem nível, placar sem nota).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — O mapa do jogo: linha, coluna e valor (papel)', ['LOG-CB10']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: batalha naval, dupla contra dupla (folha impressa)', ['LOG-CB10']),
            (3, 'Atividade prática guiada', 'AT03 — A tabela do campeonato, com a linha trocada com a coluna (Visual Studio)',
             ['LOG-CB10', 'LOG-CB12']),
            (4, 'Atividade prática guiada', 'AT04 — O placar das fases: o total de cada coluna (papel e Visual Studio)',
             ['LOG-CB10']),
            (5, 'Desafio profissional', 'AT05 — A tabela das prensas: médias, alertas e a entrega da Etapa 2',
             ['LOG-CB10', 'LOG-CB12']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A batalha naval no computador', ['LOG-CB10']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB10', 'LOG-CB12']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a matriz como tabela, primeiro a linha e depois a '
                      'coluna, um laço dentro do outro, total por linha, total por coluna e a linha trocada com a coluna. '
                      'Seção nova no Guia do Visual Studio (17), com tela real',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades '
                      'e o código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; '
                      'gerado por _fontes/slides_log_a012.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; a folha do jogo da AT02 '
                      '(Folha_BatalhaNaval_AT02.pdf) e 1 fluxograma pronto do draw.io em Atividades/drawio',
            'MAT-05': '7 projetos para o aluno (5 exemplos resolvidos e os pontos de partida da AT03 e da AT04); 55 '
                      'programas testados com o .NET 10 em 23/12/2026: 48 compilam, 8 deles param de propósito com exceção, '
                      'e 7 não compilam de propósito (CS0022, CS0103, CS0136, CS0623 e CS0847); gerados por '
                      '_fontes/codigo_a012.py',
            'MAT-06': 'Critérios formativos (lista V1 a V6 com casos de dúvida, critério LOG-SA3-CR02 conferido na folha '
                      'Portfolio_SA3 da Aula 10, Etapa 2, observação da autonomia sem nível, registro vazio)',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03, da AT04, da AT05 e da '
                      'AT06, 2 fluxogramas no draw.io e as versões com erro testadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com o projeto Demonstracao_Cestas para '
                      'escrever a matriz ao vivo, o PontoDePartida_Aula11 para quem não terminou a Aula 11, perguntas para '
                      'ajudar sem dar a resposta e a tabela de problemas comuns',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas '
                         '`Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), '
                         '`Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                         'acompanham o material do aluno. A folha `Folha_BatalhaNaval_AT02.pdf` é impressa, uma por '
                         'dupla. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.'),
    },
    13: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G '
                        'do plano (linha inválida só na Aula 14, File.Exists no lugar de try/catch, ponto e vírgula e '
                        'ponto decimal, copiar sempre, prensa achada pelo nome, vibração ainda sem uso, pacote só '
                        'como demonstração, portfólio sem etapa nova, LOG-CS04 sem nível, resultado do bingo sem '
                        'nota).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — A mochila do jogo: linhas, campos e conversão (papel)', ['LOG-CB12']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: bingo do CSV, em dupla (cartelas impressas)', ['LOG-CB12']),
            (3, 'Atividade prática guiada', 'AT03 — O placar que vem do arquivo: ler, cortar, converter e guardar na matriz '
             '(Visual Studio)', ['LOG-CB12', 'LOG-CB09', 'LOG-CB13']),
            (4, 'Atividade prática guiada', 'AT04 — O ponto, o arquivo que falta e o pacote (Visual Studio)',
             ['LOG-CB12', 'LOG-CB13']),
            (5, 'Desafio profissional', 'AT05 — O Monitor de Turno lê o arquivo do coletor, com quatro testes e commit',
             ['LOG-CB12', 'LOG-CB09', 'LOG-CB13']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O placar em JSON, com um pacote do NuGet', ['LOG-CB13']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB12', 'LOG-CB09', 'LOG-CB13']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o arquivo CSV por dentro, ler as linhas, cortar os '
                      'campos, converter o número com ponto, perguntar se o arquivo existe e o que é uma dependência. Seções '
                      'novas no Guia do Visual Studio (18 e 19), com telas reais e um desenho identificado',
            'MAT-03': '58 slides em sequência didática (abertura de cada atividade; as 16 chamadas do bingo aparecem uma por '
                      'clique), com notas; as respostas das atividades e o código pronto da AT05 ficam só nas anotações e no '
                      'gabarito; Apresentacao.pdf para os alunos; gerado por _fontes/slides_log_a013.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; as 16 cartelas do jogo da AT02 '
                      '(Cartelas_Bingo_AT02.pdf) e 1 fluxograma pronto do draw.io em Atividades/drawio',
            'MAT-05': '8 projetos para o aluno (6 exemplos resolvidos e os pontos de partida da AT03 e da AT04) e a pasta '
                      'Arquivos_CSV, com o placar e os turnos A e B (dados fictícios); 56 programas testados com o .NET 10 em '
                      '23 e 24/12/2026: 47 compilam, 15 deles param de propósito com exceção em algum teste, e 9 não compilam '
                      'de propósito (CS0029, CS0103, CS0117, CS0246, CS1009 e CS1529); gerados por _fontes/codigo_a013.py',
            'MAT-06': 'Critérios formativos (lista V1 a V6 com casos de dúvida, observação da autonomia sem nível, registro '
                      'vazio); o critério LOG-SA3-CR03 é conferido na Aula 14, com a entrega da Etapa 3',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03, da AT04, da AT05 e da '
                      'AT06, 1 fluxograma no draw.io e as versões com erro testadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com os projetos Demonstracao_Elenco e '
                      'Demonstracao_Pacote para escrever ao vivo, o PontoDePartida_Etapa2 para quem não terminou a Etapa 2, o '
                      'plano B do pacote sem internet, perguntas para ajudar sem dar a resposta e a tabela de problemas comuns. '
                      'A janela do NuGet e a janela Propriedades não foram capturadas: conferir no laboratório (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas '
                         '`Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), '
                         '`Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                         'acompanham o material do aluno. As cartelas `Cartelas_Bingo_AT02.pdf` são impressas, uma por '
                         'dupla. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.'),
    },
    14: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G '
                        'do plano (TryParse no lugar de try/catch, métodos no fim do Program.cs, três regras de '
                        'código limpo, leitura que falta aparece como 0,0, relatório gravado por cima na pasta do '
                        'programa, LOG-SA3-CR03 com V1, V3 e V4, LOG-SA3-CR04 sem nível até a Aula 16, revisão em '
                        'pares e jogo sem nota, LOG-CS04 sem nível).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — A súmula do jogo: o que vai parar no arquivo (papel)', ['LOG-CB09']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: a caixa misteriosa, em duplas (cartas impressas)',
             ['LOG-CB11', 'LOG-CB09']),
            (3, 'Atividade prática guiada', 'AT03 — O placar sujo fica limpo: nomes, constante, método e gravação '
             '(Visual Studio)', ['LOG-CB11', 'LOG-CB09']),
            (4, 'Atividade prática guiada', 'AT04 — A largada queimada: a linha com defeito, a média certa e a letra no menu '
             '(Visual Studio)', ['LOG-CB09']),
            (5, 'Desafio profissional', 'AT05 — O relatório do turno, com cinco testes, revisão em pares e commit (entrega da '
             'Etapa 3)', ['LOG-CB11', 'LOG-CB09']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A linha passa na inspeção? Um método que responde sim ou '
             'não', ['LOG-CB11', 'LOG-CB09']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB11', 'LOG-CB09']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com gravar um vetor num arquivo, o texto que cresce, o '
                      'método que devolve e o que só faz, três regras de código limpo, a linha com defeito, a média que mente e '
                      'a letra no menu. Seções novas no Guia do Visual Studio (20 e 21), sem telas capturadas',
            'MAT-03': '54 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades e o '
                      'código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_log_a014.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com a ficha da revisão em pares e o semáforo da aula; as 8 cartas do jogo da '
                      'AT02 (Cartas_Caixa_Misteriosa_AT02.pdf) e 1 fluxograma pronto do draw.io em Atividades/drawio',
            'MAT-05': '8 projetos para o aluno (6 exemplos resolvidos e os pontos de partida da AT03 e da AT04) e a pasta '
                      'Arquivos_CSV, com quatro arquivos do coletor: turnos A e B, turno com defeito e vários defeitos (dados '
                      'fictícios); 69 programas testados com o .NET 10 em 24/12/2026: 56 compilam, 9 deles param de propósito '
                      'com exceção em algum teste, e 13 não compilam de propósito; gerados por _fontes/codigo_a014.py',
            'MAT-06': 'Critérios formativos (lista V1 a V6 com casos de dúvida, observação da autonomia sem nível, registro '
                      'vazio). O critério LOG-SA3-CR03 é conferido nesta aula, com V1, V3 e V4; o LOG-SA3-CR04 fica sem nível '
                      'até a Aula 16; a revisão em pares não vira nota',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03, da AT04, da AT05 e da '
                      'AT06, 1 fluxograma no draw.io e 26 situações de erro testadas, cada uma com uma pergunta para o aluno',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com os projetos Demonstracao_Sumula e '
                      'Demonstracao_LetraNoMenu para escrever ao vivo, o PontoDePartida_Aula13 para quem não terminou a Aula 13, '
                      'perguntas para ajudar sem dar a resposta e a tabela de problemas comuns. As janelas das seções 20 e 21 do '
                      'Guia do Visual Studio não foram capturadas: conferir no laboratório (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf` e `Atividades/Atividades_Aula_014.pdf`, as '
                         'pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), '
                         '`Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                         'acompanham o material do aluno. As cartas `Cartas_Caixa_Misteriosa_AT02.pdf` são impressas, um jogo '
                         'para cada quatro alunos, e não vão no `.zip`: elas mostram o código das caixas. A folha '
                         '`Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.'),
    },
    15: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G '
                        'do plano (repositórios privados com o docente convidado, conta própria criada antes da aula, '
                        'README escrito no computador, HTTPS com a janela do Git, dois métodos que perguntam até '
                        'valer, clone como prova final, sair da conta no fim da aula, LOG-SA3-CR05 registrado na Aula '
                        '16, nada publicado como aplicação ou site, LOG-CS04 sem nível, resultado do jogo sem nota).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — O save do jogo: o que está no computador e o que está na nuvem (papel)',
             ['LOG-CB14']),
            (2, 'Atividade de fixação', 'AT02 — Jogo: caça ao README, em duplas (cartas impressas)', ['LOG-CB14']),
            (3, 'Atividade prática guiada', 'AT03 — O placar de vôlei vai para o GitHub (GitHub, Terminal e Visual Studio)',
             ['LOG-CB14']),
            (4, 'Atividade prática guiada', 'AT04 — Uma melhoria e mais um envio; o que pode ir para a nuvem',
             ['LOG-CB14', 'LOG-CB11']),
            (5, 'Desafio profissional', 'AT05 — O Monitor de Turno publicado, com README e o histórico das quatro etapas '
             '(primeira parte da Etapa 4)', ['LOG-CB14', 'LOG-CB11']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A tela do programa no README', ['LOG-CB14']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['LOG-CB14', 'LOG-CB11']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com repositório local e remoto, commit e push, clone, README, '
                      'Markdown, o método que pergunta até valer, o que não vai para a nuvem e o código dos outros. Seções novas '
                      'no Guia do Git (21 a 28) e no Guia do Visual Studio (22)',
            'MAT-03': '56 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades e o '
                      'README pronto do Monitor ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_log_a015.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula, e as 4 cartas do jogo da AT02 '
                      '(Cartas_Caca_ao_README_AT02.pdf, um jogo por dupla)',
            'MAT-05': '2 projetos para o aluno (o exemplo do método que pergunta até valer e o ponto de partida da AT03) e o '
                      'modelo de README; 15 programas testados com o .NET 10 em 24/12/2026: 5 prontos e 10 versões com erro, das '
                      'quais 5 não compilam de propósito; envio, clone e endereço errado testados no GitHub, num repositório '
                      'privado de teste; gerados por _fontes/codigo_a015.py e publicar_a015.py',
            'MAT-06': 'Critérios formativos (lista V1 a V6 com casos de dúvida, observação da autonomia sem nível, registro '
                      'vazio). O critério LOG-SA3-CR05 tem a primeira conferência nesta aula, com V3 e V4, e o registro na Aula '
                      '16; o LOG-SA3-CR04 e o LOG-SA3-CR06 ficam sem nível até a Aula 16',
            'MAT-07': 'Gabarito com as respostas das atividades, as respostas reais do Git e do GitHub, as soluções da AT04 e da '
                      'AT05, os dois README de exemplo e 21 situações de erro testadas (10 no programa e 11 no Git)',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com o preparo do repositório da demonstração, o '
                      'PontoDePartida_Aula14 para quem não terminou a Aula 14, o plano para a falta de internet ou de conta '
                      '(testado), perguntas para ajudar sem dar a resposta e a tabela de problemas comuns. Não foram vistas a '
                      'criação da conta, a autorização no navegador e a janela do convite: conferir no laboratório (PEN-05). O '
                      'uso de contas pessoais pelos alunos depende da coordenação (PEN-10)',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf` e `Atividades/Atividades_Aula_015.pdf`, a '
                         'pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e os guias do Git e '
                         'do Visual Studio atualizados da pasta `Ferramentas`. São do docente: `Plano_de_Aula.md`, '
                         '`Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e '
                         '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do '
                         'aluno. As cartas `Cartas_Caca_ao_README_AT02.pdf` são impressas, um jogo por dupla, e não vão no '
                         '`.zip`. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.'),
    },
    16: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (bancas de '
                        'quatro ao mesmo tempo, um turno diferente por pessoa, oratória fora dos critérios, opinião '
                        'dos colegas sem nota, prova sem código novo com os turnos X e Y, consulta liberada, correção '
                        'até o fim da prova, rubrica do LOG-SA3-CR04 na AT05, LOG-SA3-CR06 com oito observações, um '
                        'número errado é "não atende" no LOG-SA3-CR02, recuperação com a estufa de pintura, nenhuma '
                        'menção dita em sala).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Jogo: que nível é este código? (rubrica de código limpo, com cartas)',
             ['LOG-CB11']),
            (2, 'Atividade individual', 'AT02 — O meu código na rubrica e o último ajuste (Visual Studio e Terminal)',
             ['LOG-CB11', 'LOG-CB14']),
            (3, 'Atividade individual', 'AT03 — O meu roteiro de 5 minutos, com um turno novo', ['LOG-CB09']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Seminário: a apresentação do Monitor de Turno, em bancas de quatro',
             ['LOG-CB09']),
            (5, 'Desafio profissional', 'AT05 — Prova prática da SA3: o turno novo, os casos difíceis, a explicação do código e '
             'a versão entregue (fim da Etapa 4)',
             ['LOG-CB03', 'LOG-CB09', 'LOG-CB10', 'LOG-CB11', 'LOG-CB14', 'LOG-CS04']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — Quem é o cestinha?', ['LOG-CB10', 'LOG-CB11']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 em passos menores',
             ['LOG-CB03', 'LOG-CB09', 'LOG-CB10', 'LOG-CB11', 'LOG-CB14', 'LOG-CS04']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o caminho das oito aulas, as três perguntas da entrega, as '
                      'rubricas de código limpo e de autonomia comentadas, o achado (dado, informação e decisão), o roteiro de 5 '
                      'minutos, a prova por dentro e o commit de entrega. Seção nova no Guia do Visual Studio (23)',
            'MAT-03': '45 slides em sequência didática (abertura de cada atividade), com notas; os níveis das cartas, os achados '
                      'dos turnos e as respostas da prova ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; '
                      'gerado por _fontes/slides_log_a016.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = prova prática da SA3, em quatro partes e em folhas próprias), a ficha da '
                      'banca, a folha de autoavaliação da SA3 e as 4 cartas da AT01 (Cartas_da_Rubrica_AT01.pdf, um jogo por '
                      'equipe)',
            'MAT-05': '2 projetos para o aluno (o exemplo apresentado pelo docente e o ponto de partida da AT06) e 4 turnos em CSV '
                      'para as bancas; 25 programas compilados e executados com o .NET 10 em 24/12/2026, sem avisos: 13 prontos e '
                      '12 versões do Monitor com um erro cada; gerados por _fontes/codigo_a016.py',
            'MAT-06': 'Critérios e instrumentos da SA3 (bateria com 10 casos para dois turnos, X e Y, tabela de erros, lista de '
                      'verificação, rubricas do CR04 e do CR06 com 4 níveis, registro vazio), os arquivos da prova, o conferidor '
                      'opcional Conferir_SA3.ps1 e a recuperação paralela (estufa de pintura), em .md e .pdf',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais dos turnos, as quatro cartas, as soluções da '
                      'AT06, da SA3 e da recuperação e os 12 erros testados, com o que o conferidor aponta em cada um',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com a fala da apresentação de exemplo, a rota da '
                      'prova, a conversa de 3 minutos com cada aluno, o uso do conferidor e a tabela de problemas comuns. Os '
                      'tempos das bancas e da prova são estimativas; o conferidor precisa ser testado no laboratório (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf`, `Atividades/Atividades_Aula_016.pdf` e '
                         '`Atividades/Autoavaliacao_SA3.pdf`, a pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os '
                         'slides), `Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: '
                         '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), '
                         '`Avaliacao/` (bateria, arquivos da prova, conferidor, rubricas, registro e recuperação) e '
                         '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do '
                         'aluno. As cartas `Cartas_da_Rubrica_AT01.pdf` são impressas, um jogo por equipe. Os turnos da prova '
                         '(`Avaliacao/Arquivos_da_Prova`) são entregues só na hora da AT05, e a folha da recuperação, só a quem '
                         'precisa dela.'),
    },
    17: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (trios fixos até '
                        'a Aula 20, o problema vivido antes do caso, as pistas antes do texto, o caso sem dizer o '
                        'serviço escolhido, git diff --no-index, só páginas dos próprios serviços e sem cadastro, um '
                        'serviço por pessoa, três cenários sem resposta única, gabarito dos serviços com data, '
                        'devolutiva da SA3 em particular, usuário do GitHub recolhido para a Aula 18, LOG-CS03 sem '
                        'nível).')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — O arquivo do time: quem salva por último ganha', ['LOG-CB14']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — As pistas e o caso (cartas e leitura)', ['LOG-CB09', 'LOG-CS03']),
            (3, 'Atividade prática guiada', 'AT03 — O que a linha deixou de ver (Visual Studio e git diff --no-index)', ['LOG-CB09']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Por que aconteceu, e a solução da empresa (Quadro de análise)',
             ['LOG-CS03', 'LOG-CB14']),
            (5, 'Desafio profissional', 'AT05 — Que serviço esta empresa deve usar? (GitHub, Bitbucket ou Azure Repos)',
             ['LOG-CB14', 'LOG-CB09', 'LOG-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O painel que diz o que está fazendo', ['LOG-CB09']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — A pesquisa passo a passo', ['LOG-CB14']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o arquivo de várias pessoas, a recusa do push, os quatro '
                      'jeitos de guardar versões, o programa que executa e está errado, causa técnica e de comportamento, de '
                      'acusação para fato, os três serviços e a comparação com critérios. Seção nova no Guia do Git (29)',
            'MAT-03': '53 slides em sequência didática (abertura de cada atividade), com notas; a ordem das pistas, o número de '
                      'alertas, as linhas perdidas e os dados dos três serviços ficam só nas anotações e no gabarito; '
                      'Apresentacao.pdf para os alunos; gerado por _fontes/slides_log_a017.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, o texto do caso (Caso_A_Semana_Perdida), as 8 cartas de pistas e as 3 cartas de '
                      'cenário (Cartas_A_Semana_Perdida.pdf, um jogo por trio), o Quadro de análise do caso (a entrega do trio) '
                      'e os Links da pesquisa',
            'MAT-05': 'A pasta do arquivo do time (AT01) e 2 versões do Painel de Alertas (AT03); 16 programas compilados e '
                      'executados com o .NET 10 em 24/12/2026: as duas versões, a corrigida, a da AT06 e 12 variações; gerados '
                      'por _fontes/codigo_a017.py',
            'MAT-06': 'Lista Q1 a Q6 do Quadro de análise, casos de dúvida, primeira observação da LOG-CS03 (sem nível), registro '
                      'vazio por trio e por aluno e orientação para a devolutiva da SA3',
            'MAT-07': 'Gabarito com a ordem das pistas, as saídas reais dos programas e do Git, um Quadro preenchido de exemplo e '
                      'os dados dos três serviços lidos nas páginas oficiais em 24/12/2026 (reabrir na véspera: preço e plano '
                      'mudam)',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, o preparador da demonstração (dois computadores e '
                      'uma nuvem, sem internet), também com os comandos à mão, e a Ficha de Reserva dos Serviços para a aula '
                      'sem internet. Ninguém criou conta no Bitbucket nem no Azure Repos; acesso aos sites no laboratório: '
                      'PEN-05',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf`, `Atividades/Atividades_Aula_017.pdf` e '
                         '`Atividades/Links_da_Pesquisa.pdf`, a pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os '
                         'slides, depois da aula), `Referencias.md` e o Guia do Git atualizado da pasta `Ferramentas`. As '
                         'cartas (`Cartas_A_Semana_Perdida.pdf`), o caso (`Caso_A_Semana_Perdida.pdf`) e o Quadro '
                         '(`Quadro_de_Analise_do_Caso.pdf`) são impressos, um por trio, e entregues na hora de cada atividade: '
                         'antes disso, contam a resposta da investigação. São do docente: `Plano_de_Aula.md`, '
                         '`Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e '
                         '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do '
                         'aluno, e a `Ficha_de_Reserva_dos_Servicos.pdf` só é usada se faltar internet.'),
    },
    18: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (branch primeiro '
                        'num arquivo de texto, programa novo e curto para o trio, melhorias prontas com problemas de '
                        'propósito e a turma avisada, cada melhoria num método, revisão em anel, treino com cartas '
                        'antes, juntar um de cada vez, um repositório privado por trio, LOG-SA4-CR01 registrado hoje, '
                        'rubrica do LOG-SA4-CR04 nas Aulas 18 a 20, quarta melhoria para grupos de quatro, seções 30 '
                        'a 40 do Guia do Git).')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — A jogada de treino: criar, trocar e juntar branches', ['LOG-CB14']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — O repositório do trio', ['LOG-CB14']),
            (3, 'Atividade individual', 'AT03 — A minha melhoria e o meu pull request', ['LOG-CB14']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O VAR do código: treino de revisor (cartas)', ['LOG-CB11', 'LOG-CS03']),
            (5, 'Desafio profissional', 'AT05 — Revisar o colega, responder e juntar', ['LOG-CB14', 'LOG-CB11', 'LOG-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A quarta melhoria', ['LOG-CB14', 'LOG-CB11']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — O caminho em passos menores', ['LOG-CB14']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a branch, a pasta que muda, o pull request, o bom pedido, a '
                      'leitura do verde e do vermelho, o comentário com Vi, Por quê e Sugestão, a revisão do código e não da '
                      'pessoa, juntar e trazer. Seções novas no Guia do Git (30 a 40), com telas reais do GitHub',
            'MAT-03': '48 slides em sequência didática (abertura de cada atividade), com notas; os três montes das cartas e os '
                      'problemas dos rascunhos ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_log_a018.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, as cartas (Cartas_O_VAR_do_Codigo.pdf, um jogo por trio), a Lista do Revisor '
                      '(Lista_do_Revisor.pdf) e a Folha do Pull Request, para o dia sem internet',
            'MAT-05': 'O plano de jogo (AT01), o Monitor do Trio, as três melhorias em rascunho e o modelo do pull request; 26 '
                      'programas compilados com o .NET 10 em 24/12/2026 e as 12 ordens de junção das três melhorias, todas sem '
                      'conflito; gerados por _fontes/codigo_a018.py',
            'MAT-06': 'Lista P1 a P5 do pull request (LOG-SA4-CR01), rubrica da revisão com nível provisório (LOG-SA4-CR04), segunda '
                      'observação da LOG-CS03 (sem nível) e registro vazio por aluno',
            'MAT-07': 'Gabarito com os montes das cartas, os problemas de cada rascunho, as versões revisadas, as saídas reais e o '
                      'grupo de quatro pessoas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, a demonstração da cantina do time com roteiro, a '
                      'quarta melhoria para grupos de quatro e o plano sem internet. O caminho no site foi testado com uma conta '
                      'só: Approve com uma segunda conta e o aceite do convite não foram testados; acesso ao GitHub no '
                      'laboratório: PEN-05; contas dos alunos: PEN-10',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf` e `Atividades/Atividades_Aula_018.pdf`, a '
                         'pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os slides, depois da aula), `Referencias.md` e o '
                         'Guia do Git atualizado da pasta `Ferramentas`. As cartas (`Cartas_O_VAR_do_Codigo.pdf`) e a Lista do '
                         'Revisor (`Lista_do_Revisor.pdf`) são impressas e entregues na AT04; a `Folha_do_Pull_Request.pdf` só é '
                         'usada se faltar internet. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do '
                         'apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos '
                         '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.'),
    },
    19: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (primeiro '
                        'conflito num arquivo de texto, conflito preparado entre dois pedidos certos, tabela do '
                        'README como especificação, os três do trio resolvem o mesmo conflito cada um na sua branch, '
                        'ninguém envia antes de os três verem o conflito, palavra OBSERVAR, resolver no computador e '
                        'não no site, Editor de Mesclagem só no guia, parecer em três arquivos sem pull request, '
                        'LOG-SA4-CR02 registrado nesta aula com nova oportunidade na Aula 20, quarto pedido para '
                        'grupos de quatro, seções 41 a 46 do Guia do Git).')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — Duas ideias para a mesma falta: provocar e resolver um conflito', ['LOG-CB14']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Quem fica? Decidir sem computador (cartas)', ['LOG-CB14', 'LOG-CS03']),
            (3, 'Atividade em dupla ou equipe', 'AT03 — Três pedidos, e um conflito marcado', ['LOG-CB14']),
            (4, 'Desafio profissional', 'AT04 — Resolver o conflito do trio', ['LOG-CB14', 'LOG-CB13']),
            (5, 'Atividade individual', 'AT05 — O rascunho do parecer técnico', ['LOG-CB14']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O conflito que o Git não vê', ['LOG-CB14', 'LOG-CB13']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — A AT04 em passos menores', ['LOG-CB14', 'LOG-CB13']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o conflito, as três marcas, os quatro passos, um conflito '
                      'resolvido do começo ao fim, o commit com dois pais, como decidir, como desistir e a conversa sem culpa. '
                      'Seções novas no Guia do Git (41 a 46), com telas reais do Visual Studio e do GitHub',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; os montes das cartas, a resolução do '
                      'conflito do trio e os casos de teste preenchidos ficam só nas anotações e no gabarito; Apresentacao.pdf para '
                      'os alunos; gerado por _fontes/slides_log_a019.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, as cartas (Cartas_Quem_Fica.pdf, um jogo por trio) e a Lista da Mesclagem '
                      '(Lista_da_Mesclagem.pdf, uma por aluno)',
            'MAT-05': 'O plano de jogo (AT01), os três pedidos da AT03, os modelos do parecer e o texto da AT06; 19 programas '
                      'compilados com o .NET 10 em 24/12/2026, 42 ordens de junção dos pedidos e o plano sem internet '
                      'executados; gerados por _fontes/codigo_a019.py',
            'MAT-06': 'Lista M1 a M5 da mesclagem (LOG-SA4-CR02), nova oportunidade do LOG-SA4-CR01, terceira observação da LOG-CS03 '
                      '(sem nível) e registro vazio por trio e por aluno',
            'MAT-07': 'Gabarito com os montes das cartas, a resolução do conflito, o que cada resolução errada mostra na tela, um '
                      'exemplo de cada parte do parecer e o grupo de quatro pessoas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, a demonstração da cantina em conflito com roteiro, o '
                      'ponto de partida para o trio que precisar, o quarto pedido para grupos de quatro e o plano sem internet. '
                      'Não testados: Approve com uma segunda conta e resolver só pelo Editor de Mesclagem do Visual Studio; '
                      'acesso ao GitHub no laboratório: PEN-05; contas dos alunos: PEN-10',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf` e `Atividades/Atividades_Aula_019.pdf`, a '
                         'pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os slides, depois da aula), `Referencias.md` e o '
                         'Guia do Git atualizado da pasta `Ferramentas`. As cartas (`Cartas_Quem_Fica.pdf`) e a Lista da Mesclagem '
                         '(`Lista_da_Mesclagem.pdf`) são impressas. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as '
                         'anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos '
                         '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.'),
    },
    20: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 24), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 24), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 24), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (exemplo de '
                        'parecer do time com dois problemas plantados, parecer nas branches da Aula 19 com um arquivo '
                        'por pessoa, LOG-SA4-CR03 com quatro itens do trio e um individual, qualidade da recomendação '
                        'fora do critério, painel temático sem critério de oratória, acordo assinado no pull request, '
                        'plantão com até dois critérios por aluno e plano de estudos, Folha do Aluno individual, '
                        'desafio complementar com uma fase por situação de aprendizagem, rubrica do LOG-SA4-CR05, '
                        'revisão do parecer fora do CR04, níveis 1 e 2 na recuperação).')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Onde o time treina? Ler um parecer e achar os dois problemas', ['LOG-CB09']),
            (2, 'Atividade prática guiada', 'AT02 — A minha segunda parte do parecer', ['LOG-CB09', 'LOG-CB14']),
            (3, 'Desafio profissional', 'AT03 — Revisar e juntar o parecer', ['LOG-CB14', 'LOG-CS03']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O painel: três serviços, um cenário por trio', ['LOG-CB09', 'LOG-CS03']),
            (5, 'Atividade em dupla ou equipe', 'AT05 — O acordo de trabalho da equipe', ['LOG-CB14', 'LOG-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O Campeonato da escola, em quatro fases', ['LOG-CB09', 'LOG-CB14']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — A minha parte, frase por frase', ['LOG-CB09']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com as cinco peças do parecer, a comparação com critérios iguais, '
                      'o caminho do dado à recomendação, as fontes, a revisão de texto, o painel, o acordo de trabalho, a unidade em '
                      'uma página e onde cada assunto continua no curso',
            'MAT-03': '48 slides em sequência didática (abertura de cada atividade), com notas; os dois problemas do exemplo, um '
                      'parecer pronto e a solução do desafio ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; '
                      'gerado por _fontes/slides_log_a020.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, o Exemplo de Parecer, a Lista do Parecer, os Cartões do Painel, o Acordo de Trabalho '
                      'e a Autoavaliação da UC (todos em PDF, para imprimir)',
            'MAT-05': 'Os modelos do parecer, o acordo de trabalho e o Campeonato da escola (quatro fases, uma por SA); 19 programas '
                      'compilados com o .NET 10 em 24/12/2026, o caminho das branches com três cópias do repositório e a '
                      'recuperação da SA4 executados; gerados por _fontes/codigo_a020.py',
            'MAT-06': 'Lista D1 a D5 do parecer (LOG-SA4-CR03), nova oportunidade do LOG-SA4-CR01 e do CR02, nível final do CR04 e do '
                      'CR05, regras do plantão de recuperação das quatro SAs, Folha do Aluno, recuperação da SA4 (estoque da '
                      'cantina) e registro final da UC, vazio',
            'MAT-07': 'Gabarito com as respostas, um parecer inteiro de exemplo, a solução do campeonato, o que cada erro mostra na '
                      'tela e as respostas da recuperação da SA4',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo, com a mediação do painel, o plantão em paralelo com o '
                      'desafio e o plano sem internet. Não testados: o caminho no site do GitHub nesta aula (é o mesmo testado nas '
                      'Aulas 18 e 19) e Approve com uma segunda conta; acesso no laboratório: PEN-05; menção ou nota: PEN-04',
        },
        'nao_aplicavel': {},
        'distribuicao': ('**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf` e `Atividades/Atividades_Aula_020.pdf`, a '
                         'pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O '
                         'Exemplo de Parecer, a Lista do Parecer, os Cartões do Painel e a Autoavaliação da UC são impressos. A '
                         'Folha do Aluno (`Avaliacao/Folha_do_Aluno.pdf`) é individual: o docente preenche e entrega na mão de cada '
                         'um. A recuperação da SA4 vai só para quem precisa. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` '
                         '(as anotações do apresentador trazem as respostas), o restante de `Avaliacao/` e `Material_do_Docente/`; os '
                         'gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.'),
    },
}


def conferir(ementa_log):
    """Confere horas, cobertura de capacidades e de conhecimentos da proposta contra a ementa oficial."""
    from plano_oficial import id_capacidade
    erros = []
    if sum(s['horas'] for s in SAS) != 75:
        erros.append('Soma das SAs diferente de 75 h')
    if len(AULAS) * DURACAO_MIN != 75 * 60:
        erros.append(f'{len(AULAS)} aulas × {DURACAO_MIN} min ≠ 75 h')
    for s in SAS:
        n = s['aulas'][1] - s['aulas'][0] + 1
        if n * DURACAO_MIN != s['horas'] * 60:
            erros.append(f"{s['id']}: {n} aulas não somam {s['horas']} h")
    oficiais_cap = {id_capacidade('LOG', c) for c in ementa_log['capacidades']}
    oficiais_con = {c['codigo'] for c in ementa_log['conhecimentos']}
    usadas_cap = {c for a in AULAS for c in a[3]} | {c for s in SAS for c in s['capacidades'] + s['socio']}
    usadas_con = {c for a in AULAS for c in a[4]} | {c for s in SAS for c in s['conhecimentos']}
    for c in sorted(usadas_cap - oficiais_cap):
        erros.append(f'Capacidade inexistente na ementa: {c}')
    for c in sorted(usadas_con - oficiais_con):
        erros.append(f'Conhecimento inexistente na ementa: {c}')
    for c in sorted(oficiais_cap - usadas_cap):
        erros.append(f'Capacidade sem cobertura: {c}')
    for c in sorted(oficiais_con - usadas_con):
        erros.append(f'Conhecimento sem cobertura: {c}')
    for a in AULAS:
        sa = next(s for s in SAS if s['id'] == a[1])
        if not sa['aulas'][0] <= a[0] <= sa['aulas'][1]:
            erros.append(f'Aula {a[0]} fora do intervalo de {a[1]}')
    if sum(PESOS_SA.values()) != 100:
        erros.append('Pesos das SAs não somam 100')
    return erros


if __name__ == '__main__':
    import plano_oficial
    e = conferir(plano_oficial.carregar_ementas()['LOG'])
    print('Proposta de LOG conferida: horas, capacidades e conhecimentos cobertos.' if not e else '\n'.join(e))
