# -*- coding: utf-8 -*-
"""Proposta do plano de ensino de Programação Back-End (BE, 225 h = 195 h presenciais + 30 h não presenciais).

STATUS: v0.1 aprovada pelo docente responsável em 24/12/2026 (MSEP 3.2.1.5, Etapa 3, p. 144).
Tudo o que está aqui é proposta pedagógica do projeto. As capacidades e os conhecimentos são citados pelos
identificadores oficiais da ementa (PC p. 48-51) e não são alterados.

Operacionalização: variante de 3 semestres, encontros de 225 min letivos, 52 encontros (12 no 1º semestre e 40 no 2º).
Empresas, pessoas e dados das situações são fictícios, criados para fins didáticos.
"""

UC = 'BE'
DURACAO_MIN = 225
HORAS_SEMESTRE = {1: (45, 10), 2: (150, 20)}      # PC p. 23: (presenciais, não presenciais)
AULAS_SEMESTRE = {1: (1, 12), 2: (13, 52)}
PREF = 'BE-'

EMPRESA = ('Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas '
           'agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial. É a mesma empresa de Lógica: '
           'lá a turma fez o Monitor de Turno; aqui ela constrói o sistema da oficina de manutenção.')


def _c(txt):
    """'CT01 CS02' -> ['BE-CT01', 'BE-CS02']"""
    return [PREF + x for x in txt.split()]


def _k(txt):
    return txt.split()


# (n, SA, tema, capacidades, conhecimentos, estratégias de ensino, atividade principal, entregável, avaliação, complexidade)
AULAS = [
    # ---------------------------------------------------------------- 1º semestre: C# orientado a objetos
    (1, 'BE-SA1', 'Classes e objetos: dos vetores soltos à ficha da máquina', _c('CT01 CS02'), _k('4 4.1 4.3 4.3.4 4.4'),
     'Dinâmica de grupo; exposição dialogada; atividade prática guiada',
     'Trocar os vetores paralelos de máquinas por uma classe Maquina e criar três objetos',
     'Projeto da oficina com a classe Maquina', 'Diagnóstica (retomada de Lógica) e formativa', 'Baixa'),
    (2, 'BE-SA1', 'Métodos e construtor: o objeto que sabe fazer', _c('CT01 CT03'), _k('4.3 4.3.5 4.4'),
     'Exposição dialogada; atividade prática guiada',
     'Dar à máquina os métodos que registram uma leitura e devolvem a situação dela',
     'Classe Maquina com construtor e métodos', 'Formativa (observação)', 'Baixa'),
    (3, 'BE-SA1', 'Encapsulamento: o dado protegido', _c('CT01 CT03'), _k('4.3.6 4.3.4'),
     'Demonstração; atividade prática; desafio',
     'Provocar um dado absurdo na máquina e impedir que ele entre, com propriedades e validação',
     'Classe Maquina que recusa dado inválido', 'Formativa (lista de verificação)', 'Média'),
    (4, 'BE-SA1', 'Enumerações e organização em pacotes: a ordem de serviço', _c('CT01 CT03'), _k('4.7 4.2 4.3'),
     'Exposição dialogada; atividade prática',
     'Criar a classe OrdemDeServico com o status em uma enumeração e separar as classes em pastas e namespaces',
     'Classe OrdemDeServico e projeto organizado', 'Formativa', 'Média'),
    (5, 'BE-SA1', 'Diagrama de classes no draw.io', _c('CT02 CT01'), _k('5 5.1 4.8'),
     'Demonstração; atividade prática; revisão em pares',
     'Desenhar no draw.io o diagrama das classes já programadas e conferir com o código do colega',
     'Diagrama de classes (versão 1)', 'Formativa (lista de verificação do diagrama)', 'Média'),
    (6, 'BE-SA1', 'Entrega da SA1: cadastro da oficina', _c('CT01 CT02 CT03 CS02'), _k('4.1 4.3 4.3.6 5.1'),
     'Atividade prática; avaliação prática; feedback',
     'Terminar o cadastro, testar com a tabela de casos e entregar com o diagrama',
     'Programa da SA1, diagrama e tabela de testes', 'Somativa da SA1 (prova prática) e autoavaliação', 'Média'),
    (7, 'BE-SA2', 'Objetos que se juntam: composição, agregação e listas', _c('CT01 CT02'), _k('4.8 4.8.2 4.8.3'),
     'Dinâmica de grupo; exposição dialogada; atividade prática guiada',
     'Ligar a ordem aos seus serviços (composição) e a equipe aos seus técnicos (agregação), usando List<T>',
     'Ordem com serviços e equipe com técnicos', 'Formativa', 'Média'),
    (8, 'BE-SA2', 'Herança e classe abstrata: prensa e torno são equipamentos', _c('CT01 CT02'), _k('4.8.1 4.3.1'),
     'Exposição dialogada; atividade prática guiada',
     'Criar a classe abstrata Equipamento e fazer Prensa e Torno herdarem dela',
     'Hierarquia de equipamentos e diagrama atualizado', 'Formativa', 'Média'),
    (9, 'BE-SA2', 'Polimorfismo e interface: o mesmo pedido, respostas diferentes', _c('CT01 CT03'), _k('4.6 4.5'),
     'Demonstração; atividade prática; desafio',
     'Pedir a inspeção de uma lista de equipamentos em que cada tipo responde do seu jeito',
     'Inspeção polimórfica com a interface IInspecionavel', 'Formativa', 'Alta'),
    (10, 'BE-SA2', 'Consultas na lista (LINQ), classe interna e tipo anônimo', _c('CT01 CT03'), _k('4.3.2 4.3.3'),
     'Demonstração; atividade prática; gameficação',
     'Responder a cinco perguntas do supervisor filtrando e agrupando a lista de ordens',
     'Consultas da oficina', 'Formativa (cartões de pergunta e resposta)', 'Média'),
    (11, 'BE-SA2', 'JSON: salvar e carregar os objetos', _c('CT01 CT03'), _k('2.3 2.3.1 2.3.2 2.3.3 2.3.4 8.6'),
     'Exposição dialogada; atividade prática guiada',
     'Ler um arquivo JSON, corrigir um arquivo com erro e gravar as ordens para não perder nada ao fechar',
     'Sistema que guarda e recupera as ordens', 'Formativa', 'Média'),
    (12, 'BE-SA2', 'Entrega da SA2, apresentação e recuperação do semestre', _c('CT01 CT02 CT03 CS03'),
     _k('4.8 4.8.1 4.5 4.6 8.6'), 'Avaliação prática; seminário (apresentações curtas); recuperação',
     'Apresentar o sistema da oficina em dupla e recuperar os critérios em aberto do semestre',
     'Sistema da oficina em console, no GitHub', 'Somativa da SA2 e recuperação das SAs 1 e 2', 'Alta'),
    # ---------------------------------------------------------------- 2º semestre: web
    (13, 'BE-SA3', 'O que acontece quando o navegador pede uma página', _c('CT04 CS04'), _k('1 1.1 1.2 1.3 3 3.1'),
     'Dinâmica de grupo; exposição dialogada; pesquisa orientada',
     'Encenar cliente e servidor, observar pedidos reais no navegador (F12) e abrir a pesquisa da SA3',
     'Mapa do caminho de um pedido e pergunta da pesquisa', 'Diagnóstica (retomada do 1º semestre) e formativa', 'Baixa'),
    (14, 'BE-SA3', 'Métodos HTTP e parâmetros: conversando com uma API pronta', _c('CT04 CT06'),
     _k('3.2 3.2.1 3.2.2 3.2.3 3.2.4 3.2.5 3.2.6 3.3 3.3.1 3.3.2 5.2.2'),
     'Demonstração; atividade prática guiada',
     'Usar o Postman para listar, criar, trocar e apagar dados da API do campeonato, entregue pronta',
     'Coleção do Postman com um pedido de cada método', 'Formativa', 'Média'),
    (15, 'BE-SA3', 'Códigos de status, cabeçalhos e tipos de mídia', _c('CT04'),
     _k('3.4 3.4.1 3.4.2 3.4.3 3.4.4 3.4.5 3.4.6 3.4.7 3.4.8 3.5 3.5.1 3.5.2 3.5.3 3.5.4 3.5.5 '
        '3.6 3.6.1 3.6.2 3.6.3 3.6.4 3.6.5 5.2.3'),
     'Gameficação; demonstração; atividade prática',
     'Provocar cada família de código de status e ler os cabeçalhos da resposta no Insomnia',
     'Quadro de consulta: código, significado e quem precisa agir', 'Formativa (jogo dos códigos)', 'Média'),
    (16, 'BE-SA3', 'Web services: REST, JSON e XML', _c('CT04 CT06'),
     _k('2 2.1 2.2 2.2.1 2.2.2 2.3 2.4 2.4.1 2.4.2 2.4.3'),
     'Exposição dialogada; trabalho em grupo; atividade prática',
     'Corrigir endereços mal desenhados e ler o mesmo dado em JSON e em XML',
     'Tabela de rotas corrigida e comparação JSON × XML', 'Formativa', 'Média'),
    (17, 'BE-SA3', 'Framework na prática: o primeiro projeto ASP.NET Core', _c('CT05 CT08'),
     _k('7 7.1 7.3 7.4 1.4 1.4.1 1.4.2 1.4.3'), 'Exposição dialogada; atividade prática guiada',
     'Preparar o ambiente, criar o projeto, rodar, instalar um pacote e reconhecer o que o framework entrega pronto',
     'Primeiro projeto web executando', 'Formativa (lista de verificação do ambiente)', 'Média'),
    (18, 'BE-SA3', 'Entrega da SA3: parecer sobre o framework', _c('CT04 CT05 CT06 CT08 CS04'), _k('7 7.1 7.2 7.3 7.4 2.1 3.1'),
     'Painel temático; avaliação prática; feedback',
     'Comparar ASP.NET Core com dois frameworks do Plano de Curso e defender a recomendação',
     'Parecer técnico com fontes e prova prática de HTTP', 'Somativa da SA3 (parecer e prova prática) e autoavaliação', 'Média'),
    (19, 'BE-SA4', 'Projeto da API: planejamento e primeira rota', _c('CT05 CT06 CT12 CS01'), _k('7.4 2.2.1 2.2.2 1.4.2'),
     'Exposição dialogada; trabalho em grupo (planejamento); atividade prática guiada',
     'Montar a tabela de entrada, processamento e saída, o quadro do projeto e a primeira rota',
     'Quadro do projeto, tabela de rotas e projeto no GitHub', 'Formativa', 'Média'),
    (20, 'BE-SA4', 'GET: listar e buscar ordens', _c('CT12 CT06'), _k('3.2.1 3.3.1 3.6.2 3.6.4'),
     'Demonstração; atividade prática guiada',
     'Listar as ordens, buscar por número, filtrar por status e responder 404 quando não existe',
     'Rotas GET testadas no Postman', 'Formativa (coleção do Postman)', 'Média'),
    (21, 'BE-SA4', 'POST: abrir uma ordem com dados validados', _c('CT12 CT06'), _k('3.2.2 3.3.2 3.4.6 3.4.7 3.6.2 3.6.4'),
     'Exposição dialogada; atividade prática',
     'Receber só os dados necessários (DTO), recusar dado inválido com 400 e responder 201',
     'Rota POST com validação', 'Formativa (coleção do Postman)', 'Média'),
    (22, 'BE-SA4', 'PUT, PATCH e DELETE: o ciclo completo da ordem', _c('CT12 CT13'), _k('3.2.3 3.2.4 3.2.5 8.2'),
     'Atividade prática; desafio',
     'Alterar, concluir e cancelar ordens, escolhendo o método certo para cada caso',
     'CRUD completo em memória', 'Formativa (coleção do Postman)', 'Média'),
    (23, 'BE-SA4', 'Regras de negócio no serviço: injeção de dependência', _c('CT13 CT07 CT03'), _k('4.5 6.3'),
     'Demonstração; atividade prática guiada; revisão em pares',
     'Tirar as regras do controller e levá-las para um serviço recebido por interface',
     'ServicoDeOrdens com a regra de conclusão', 'Formativa (revisão em pares)', 'Alta'),
    (24, 'BE-SA4', 'Padrão Repository e banco de dados de memória', _c('CT07 CT09 CT03'), _k('8 8.7 6.3 1.4.3'),
     'Exposição dialogada; atividade prática guiada',
     'Instalar o Entity Framework Core, guardar as ordens em banco de memória e trocar a lista pelo repositório',
     'Repositório de ordens em memória', 'Formativa', 'Alta'),
    (25, 'BE-SA4', 'Documentação da API: Swagger, Postman e Insomnia — Etapa 1', _c('CT12 CS01'),
     _k('5.2 5.2.1 5.2.2 5.2.3'), 'Demonstração; atividade prática; revisão em pares',
     'Publicar a documentação no Swagger do próprio projeto e testar a API de um colega só pela documentação',
     'Etapa 1: API em memória documentada', 'Formativa (portfólio, etapa 1)', 'Média'),
    (26, 'BE-SA4', 'Testes unitários das regras de negócio', _c('CT13 CT03'), _k('4.3.5 4.5'),
     'Exposição dialogada; atividade prática guiada',
     'Escrever testes com xUnit para as regras da ordem e ver um teste falhar antes de corrigir',
     'Projeto de testes com as regras da ordem', 'Formativa (testes passando)', 'Média'),
    (27, 'BE-SA4', 'A API pronta para o Front-End: erros padronizados e CORS', _c('CT12 CT03'), _k('3.2.6 3.6.4 3.6.5'),
     'Demonstração; atividade prática',
     'Padronizar as respostas de erro e liberar a página do Front-End, observando o pedido OPTIONS',
     'Respostas de erro padronizadas e CORS configurado', 'Formativa', 'Alta'),
    (28, 'BE-SA4', 'Teste de integração: a API inteira à prova', _c('CT12 CT13'), _k('3.2.1 3.2.2 3.6 5.2.2'),
     'Atividade prática guiada; desafio',
     'Completar um projeto de teste pronto, que sobe a API e confere as rotas principais',
     'Três testes de integração passando', 'Formativa (testes passando)', 'Alta'),
    (29, 'BE-SA4', 'O modelo do sistema: diagrama e relacionamentos — Etapa 2', _c('CT02 CT13 CS01'), _k('5.1 4.8 4.8.2 4.8.3'),
     'Trabalho em grupo; atividade prática; revisão em pares',
     'Atualizar o diagrama de classes e combinar as tabelas com o que a turma já fez em Banco de Dados',
     'Etapa 2: testes, erros e diagrama atualizado', 'Formativa (portfólio, etapa 2)', 'Média'),
    (30, 'BE-SA4', 'Conexão com o SQL Server', _c('CT09 CT05'), _k('8 8.1 1.4.1'),
     'Demonstração; atividade prática guiada',
     'Conectar a API ao SQL Server e guardar o endereço do banco fora do código',
     'API conectada ao banco', 'Formativa (lista de verificação do ambiente)', 'Alta'),
    (31, 'BE-SA4', 'Migrations: o banco também tem versão', _c('CT09'), _k('8.8'),
     'Exposição dialogada; atividade prática guiada',
     'Criar o banco por migrations, acrescentar uma coluna e recriar tudo do zero em outra máquina',
     'Migrations no repositório', 'Formativa', 'Alta'),
    (32, 'BE-SA4', 'CRUD no banco e chamadas assíncronas', _c('CT09 CT12'), _k('8.2 8.1'),
     'Demonstração; atividade prática',
     'Trocar o repositório de memória pelo do SQL Server, com async e await, sem mexer no controller',
     'CRUD gravando no SQL Server', 'Formativa (coleção do Postman)', 'Alta'),
    (33, 'BE-SA4', 'Relacionamentos e consultas no banco — Etapa 3', _c('CT09 CT13'), _k('8.2 4.8.2 4.8.3'),
     'Atividade prática; desafio',
     'Trazer a ordem com a máquina e o técnico e responder às perguntas do supervisor com LINQ',
     'Etapa 3: API com banco e consultas', 'Formativa (portfólio, etapa 3)', 'Alta'),
    (34, 'BE-SA4', 'Entrega e apresentação da API — Etapa 4', _c('CT02 CT03 CT05 CT06 CT07 CT09 CT12 CT13 CS01'),
     _k('2.2 3.6 5.2 8.2 8.8'), 'Seminário (apresentações); avaliação prática',
     'Clonar o projeto de outra dupla, rodar pelo README, executar a coleção e apresentar a própria API',
     'API de ordens de serviço completa', 'Somativa da SA4 (portfólio e prova prática) e autoavaliação', 'Alta'),
    (35, 'BE-SA5', 'Padrão MVC: quem faz o quê', _c('CT07 CT13'), _k('6 6.1 6.2 6.3'),
     'Dinâmica de grupo; exposição dialogada; atividade prática guiada',
     'Separar Model, View e Controller e abrir a primeira página do painel da oficina',
     'Primeira página do painel', 'Formativa', 'Média'),
    (36, 'BE-SA5', 'Views com HTML e CSS: a lista de ordens na tela', _c('CT13 CT06'), _k('6.2 6.1'),
     'Demonstração; atividade prática guiada',
     'Montar a lista de ordens com o HTML e o CSS de Linguagem de Marcação, com cor e texto para cada status',
     'Lista de ordens no painel', 'Formativa', 'Média'),
    (37, 'BE-SA5', 'Formulários: entrada, validação e redirecionamento', _c('CT06 CT13'), _k('3.6.3 3.3.2 6.1'),
     'Exposição dialogada; atividade prática',
     'Abrir uma ordem pelo formulário, mostrar o erro ao lado do campo e redirecionar depois de gravar',
     'Formulário de abertura de ordem', 'Formativa (lista de verificação)', 'Média'),
    (38, 'BE-SA5', 'O cadastro completo no painel — Etapa 1', _c('CT09 CT13 CT07'), _k('8.2 6.2 6.3'),
     'Atividade prática; desafio',
     'Completar alterar, concluir e cancelar no painel, com o mesmo serviço que a API usa',
     'Etapa 1: painel com cadastro completo', 'Formativa (portfólio, etapa 1)', 'Alta'),
    (39, 'BE-SA5', 'Envio de arquivos: a foto da máquina parada', _c('CT10'), _k('8.3 3.5 3.5.4'),
     'Demonstração; atividade prática guiada',
     'Enviar a foto da ordem para o servidor, limitando tipo e tamanho e trocando o nome do arquivo',
     'Foto anexada à ordem', 'Formativa (lista de verificação)', 'Alta'),
    (40, 'BE-SA5', 'Baixar arquivos: o tipo de mídia certo', _c('CT10'), _k('8.3 3.5.1 3.5.2 3.5.3 3.5.5 3.4.6'),
     'Atividade prática; desafio',
     'Entregar a foto, o manual e a planilha ao navegador com o tipo de mídia correto',
     'Área de arquivos da ordem', 'Formativa', 'Média'),
    (41, 'BE-SA5', 'Relatórios: o resumo do mês', _c('CT09 CT13'), _k('8.4'),
     'Exposição dialogada; atividade prática',
     'Gerar o relatório de ordens por máquina, pronto para imprimir, e a versão em CSV',
     'Relatório mensal da oficina', 'Formativa', 'Média'),
    (42, 'BE-SA5', 'JSON e XML: trocando dados com o fornecedor — Etapa 2', _c('CT10 CT12'), _k('8.5 8.6 2.4.1 2.3.1'),
     'Demonstração; atividade prática guiada',
     'Importar a lista de peças em XML enviada pelo fornecedor e exportar o pedido em JSON',
     'Etapa 2: arquivos, relatório e troca de dados', 'Formativa (portfólio, etapa 2)', 'Alta'),
    (43, 'BE-SA5', 'Notificações: o servidor que avisa', _c('CT11'), _k('1.3 1.4.3'),
     'Dinâmica de grupo; demonstração; atividade prática guiada',
     'Comparar perguntar toda hora com ser avisado e abrir o canal de avisos com SignalR',
     'Canal de avisos entre servidor e painel', 'Formativa', 'Alta'),
    (44, 'BE-SA5', 'Aviso de ordem urgente no painel', _c('CT11 CT13'), _k('1.3 2.3.4'),
     'Atividade prática; desafio',
     'Avisar todos os painéis abertos quando uma ordem urgente chega pela API',
     'Aviso de ordem urgente funcionando', 'Formativa (teste com dois navegadores)', 'Alta'),
    (45, 'BE-SA5', 'Revisão em pares e código limpo — Etapa 3', _c('CT03 CT07 CS03'), _k('6.3 5.1'),
     'Revisão em pares; atividade prática; feedback',
     'Revisar o pull request de outra dupla e melhorar o próprio código a partir dos comentários',
     'Etapa 3: avisos e código revisado', 'Formativa (portfólio, etapa 3)', 'Média'),
    (46, 'BE-SA5', 'Entrega e apresentação do painel — Etapa 4', _c('CT03 CT06 CT07 CT09 CT10 CT11 CT12 CT13 CS03'),
     _k('6 8.2 8.3 8.4'), 'Seminário (apresentações); avaliação prática',
     'Apresentar o painel a uma banca de colegas que faz o papel da oficina',
     'Painel da oficina completo', 'Somativa da SA5 (portfólio e prova prática) e autoavaliação', 'Alta'),
    (47, 'BE-SA6', 'Estudo de caso: o sistema que qualquer um abria', _c('CT13 CS02'), _k('1.3 3.4.8'),
     'Estudo de caso; trabalho em grupo; pesquisa orientada',
     'Analisar o caso, localizar as falhas na lista OWASP Top 10 e procurar as mesmas falhas no próprio sistema',
     'Quadro de análise do caso', 'Formativa', 'Média'),
    (48, 'BE-SA6', 'Login no painel: senha guardada com segurança', _c('CT13'), _k('3.4 8.2'),
     'Demonstração; atividade prática guiada',
     'Guardar a senha embaralhada (hash), entrar, sair e fechar o painel para quem não entrou',
     'Painel com login', 'Formativa (lista de verificação)', 'Alta'),
    (49, 'BE-SA6', 'Quem pode o quê: papéis no painel e token na API', _c('CT12 CT13'), _k('3.4.8 3.6.4'),
     'Exposição dialogada; atividade prática guiada',
     'Separar técnico e supervisor e proteger a API com token de teste, observando 401 e 403',
     'Rotas protegidas por papel', 'Formativa (coleção do Postman)', 'Alta'),
    (50, 'BE-SA6', 'Publicação: preparar e colocar no servidor do laboratório', _c('CT14 CT05'), _k('9'),
     'Exposição dialogada; demonstração; atividade prática guiada',
     'Gerar a versão publicada, configurar o ambiente e abrir o sistema de outro computador da rede',
     'Sistema aberto pela rede do laboratório', 'Formativa (lista de verificação da publicação)', 'Alta'),
    (51, 'BE-SA6', 'Publicar uma versão nova sem perder os dados', _c('CT14 CT13'), _k('9 8.8'),
     'Atividade prática; trabalho em grupo',
     'Publicar uma correção com migration, conferir os dados e escrever o roteiro de publicação',
     'Segunda versão publicada e roteiro', 'Formativa', 'Alta'),
    (52, 'BE-SA6', 'Parecer do caso, recuperação e fechamento da UC', _c('CT05 CT12 CT13 CT14 CS02'), _k('9 3.4.8'),
     'Painel temático; avaliação prática; recuperação',
     'Defender o parecer, demonstrar o sistema protegido e recuperar os critérios em aberto',
     'Parecer técnico e sistema publicado na rede local',
     'Somativa da SA6; recuperação paralela; autoavaliação da UC', 'Média'),
]

SAS = [
    {
        'id': 'BE-SA1', 'titulo': 'Da planilha ao objeto: o cadastro da oficina', 'estrategia': 'Situação-problema',
        'semestre': 1, 'aulas': (1, 6), 'np': ['BE-NP1a'], 'peso': 12,
        'treino': 'Ficha de um jogador de futebol ou de um personagem de videogame',
        'contextualizacao': (
            'A oficina de manutenção controla máquinas e ordens de serviço em uma planilha. Na semana passada alguém ordenou '
            'só uma das colunas: o limite da PRENSA-02 foi parar na linha da PRENSA-05 e uma ordem foi dada como concluída '
            'sem que ninguém soubesse quem fez o serviço. O programa antigo tem o mesmo defeito, porque guarda nome, limite e '
            'status em vetores separados. O supervisor quer um cadastro em que os dados de cada máquina e de cada ordem '
            'andem juntos e em que não se consiga gravar um dado sem sentido.'),
        'desafio': (
            'Construa um programa de console em que cada máquina e cada ordem de serviço seja um objeto que protege os '
            'próprios dados. Decida quais dados cada classe guarda, o que ela sabe fazer e o que ela deve recusar. Registre '
            'as decisões em um diagrama de classes e prove, com uma tabela de testes, que o programa não aceita dado '
            'inválido.'),
        'resultados': ['Programa de console com as classes Maquina e OrdemDeServico',
                       'Diagrama de classes no draw.io, coerente com o código', 'Tabela de casos de teste preenchida'],
        'recursos': ['Visual Studio 2026 Community e .NET 10', 'draw.io', 'Git e repositório do aluno no GitHub',
                     'Projeto inicial com o cadastro em vetores paralelos (entregue pronto)',
                     'Planilha da oficina com dados fictícios'],
        'etapas': ['Ler a planilha, achar o defeito e propor as classes (aula 1)',
                   'Dar comportamento e proteção à máquina (aulas 2 e 3)',
                   'Criar a ordem de serviço com status e organizar o projeto (aula 4)',
                   'Desenhar e conferir o diagrama de classes (aula 5)', 'Testar e entregar (aula 6)'],
        'criterios': [
            ('D', _c('CT01'), 'As classes Maquina e OrdemDeServico reúnem os dados e os métodos do assunto, e o programa usa '
                              'objetos no lugar dos vetores paralelos.'),
            ('D', _c('CT01'), 'Os dados estão protegidos: a tentativa de gravar valor inválido é recusada em todos os casos da '
                              'tabela de testes.'),
            ('D', _c('CT02'), 'O diagrama mostra classes, atributos, métodos e visibilidade e corresponde ao código entregue.'),
            ('G', _c('CT03'), 'Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica de '
                              '4 níveis).'),
            ('G', _c('CS02'), 'Pensamento analítico: separa o problema em partes e explica por que cada dado ficou em cada '
                              'classe (rubrica de 4 níveis).')],
        'instrumentos': ['Prova prática (aula 6)', 'Lista de verificação do diagrama', 'Rubrica de código limpo',
                         'Ficha de observação do pensamento analítico', 'Autoavaliação'],
        'evidencias': ['Projeto no repositório, com commits por aula', 'Arquivo do diagrama e a imagem exportada',
                       'Tabela de casos de teste'],
        'orientacoes': [
            'A aula 1 ainda não usa métodos: no cronograma simulado, Lógica chega aos métodos na LOG-A014, entre a aula 1 e a '
            'aula 2 de Back-End.',
            'Apresentar um conceito por vez, sempre primeiro no treino e depois na oficina.',
            'Em C#, "pacote" corresponde a namespace e a projeto; mostrar a palavra da ementa e a palavra da linguagem.',
            'Exceções entram como meio para recusar dado inválido, sem virar assunto próprio.'],
        'recuperacao': (
            'Contínua: conferência do objeto no fim de cada aula, com devolutiva na hora. Paralela: reconstruir o cadastro com '
            'outro tema (biblioteca ou loja de jogos), em passos menores, até o critério não atingido ser demonstrado '
            '(MSEP p. 157).'),
    },
    {
        'id': 'BE-SA2', 'titulo': 'Uma oficina, muitos equipamentos', 'estrategia': 'Situação-problema',
        'semestre': 1, 'aulas': (7, 12), 'np': ['BE-NP1b'], 'peso': 12,
        'treino': 'Personagens de um jogo em que todos atacam, cada um do seu jeito',
        'contextualizacao': (
            'A Horizonte comprou tornos e a oficina passou a cuidar de prensas e tornos. Cada equipamento tem a sua inspeção: na '
            'prensa se confere temperatura e vibração; no torno, a rotação e o desgaste da ferramenta. Quem programou tratou '
            'tudo com uma sequência de if que cresce a cada compra e ninguém mais entende. Para piorar, o programa perde as '
            'ordens quando é fechado.'),
        'desafio': (
            'Em dupla, reorganize o sistema para aceitar um novo tipo de equipamento sem mexer no que já funciona. Decida o que '
            'é comum a todos, o que é próprio de cada um e como os objetos se juntam. O sistema deve responder às perguntas do '
            'supervisor sobre as ordens e guardar tudo em arquivo. Na entrega, a dupla recebe um equipamento novo e mostra '
            'quanto precisou mudar para incluí-lo.'),
        'resultados': ['Sistema da oficina em console, com pelo menos dois tipos de equipamento',
                       'Arquivo JSON com as ordens gravadas', 'Diagrama de classes atualizado',
                       'Apresentação curta da dupla'],
        'recursos': ['Visual Studio 2026 Community e .NET 10', 'draw.io', 'Git e repositório da dupla no GitHub',
                     'Projeto com a sequência de if (entregue pronto)', 'Arquivos JSON de exemplo, um deles com erro',
                     'Cartões com as perguntas do supervisor'],
        'etapas': ['Ligar ordens, serviços, equipes e técnicos (aula 7)', 'Separar o que é comum em Equipamento (aula 8)',
                   'Fazer cada tipo responder à inspeção do seu jeito (aula 9)', 'Consultar a lista de ordens (aula 10)',
                   'Gravar e recuperar em JSON (aula 11)', 'Incluir o equipamento surpresa, apresentar e entregar (aula 12)'],
        'criterios': [
            ('D', _c('CT01'), 'Herança, interface e polimorfismo são usados onde o problema pede: incluir o equipamento '
                              'surpresa não exige mudar as classes que já existiam.'),
            ('D', _c('CT01'), 'As ordens gravadas em JSON voltam iguais quando o programa é aberto de novo, e o arquivo com '
                              'erro não derruba o programa.'),
            ('D', _c('CT02'), 'O diagrama diferencia herança, agregação e composição e corresponde ao código.'),
            ('G', _c('CT03'), 'Código limpo: sem repetição, sem sequência de if por tipo e com nomes que explicam (rubrica de '
                              '4 níveis).'),
            ('G', _c('CS03'), 'Inteligência emocional: ouve, divide as tarefas e resolve as divergências da dupla com '
                              'respeito (rubrica de 4 níveis).')],
        'instrumentos': ['Prova prática com o equipamento surpresa (aula 12)', 'Lista de verificação do diagrama',
                         'Rubrica de código limpo', 'Ficha de observação da inteligência emocional',
                         'Autoavaliação e avaliação por pares'],
        'evidencias': ['Repositório da dupla com commits dos dois integrantes', 'Arquivo JSON gerado pelo programa',
                       'Diagrama atualizado', 'Registro da apresentação'],
        'orientacoes': [
            'Classe anônima (4.3.3): em C# existe o tipo anônimo, que só reúne dados. A classe anônima que implementa uma '
            'interface é de linguagens como Java. Mostrar a diferença, sem cobrar decoração.',
            'Classe interna (4.3.2): em C# o nome é classe aninhada. Um exemplo curto basta.',
            'Polimorfismo e interface ficam na mesma aula porque respondem à mesma pergunta: como pedir a mesma coisa a '
            'objetos diferentes.',
            'Reservar a segunda metade da aula 12 para a recuperação do semestre.'],
        'recuperacao': (
            'Contínua: a dupla mostra o diagrama antes de programar cada mudança. Paralela: na aula 12, recuperação dos critérios '
            'em aberto das SAs 1 e 2, com roteiro individual (MSEP p. 157).'),
    },
    {
        'id': 'BE-SA3', 'titulo': 'Qual framework a Horizonte deve adotar?', 'estrategia': 'Pesquisa aplicada',
        'semestre': 2, 'aulas': (13, 18), 'np': ['BE-NP2a'], 'peso': 12,
        'treino': 'Pedir um lanche no balcão (cliente, garçom e cozinha) e consultar a API de um campeonato',
        'contextualizacao': (
            'O sistema da oficina funciona, mas só no computador onde foi instalado. O supervisor quer abrir pelo navegador, o '
            'Front-End quer consumir os dados e a TI não quer escolher uma ferramenta "porque está na moda". A equipe já '
            'programa em C#, os servidores são Windows e o sistema precisa ter suporte por vários anos.'),
        'desafio': (
            'Investigue como a web funciona e responda, com base em fontes confiáveis: qual framework back-end a Horizonte deve '
            'adotar? Compare o ASP.NET Core com dois dos frameworks citados no Plano de Curso (Django, Laravel, Spring Boot ou '
            'Rails) usando critérios definidos pela equipe. Diga também em que situação você recomendaria outro. Teste a '
            'escolha criando e rodando um primeiro projeto.'),
        'resultados': ['Parecer técnico de uma a duas páginas, com critérios, comparação, recomendação e fontes',
                       'Coleção do Postman usada para explorar uma API pronta', 'Primeiro projeto ASP.NET Core rodando'],
        'recursos': ['API do campeonato (entregue pronta, roda no computador do aluno)', 'Postman e Insomnia',
                     'Ferramentas do desenvolvedor do navegador (F12)', 'Visual Studio 2026 Community e .NET 10',
                     'Documentação oficial dos frameworks', 'Biblioteca e ambiente de coworking'],
        'etapas': ['Entender o pedido e a resposta e formular a pergunta da pesquisa (aula 13)',
                   'Explorar uma API pronta: métodos, status, cabeçalhos e formatos (aulas 14 a 16)',
                   'Coletar informações em fontes oficiais (atividade não presencial)',
                   'Preparar o ambiente e testar o framework (aula 17)', 'Analisar, escrever e defender o parecer (aula 18)'],
        'criterios': [
            ('D', _c('CT04 CT06'), 'Envia à API pronta os pedidos solicitados e explica a entrada, o processamento, a saída e o '
                                   'código de status de cada um.'),
            ('D', _c('CT05'), 'O ambiente está pronto: o projeto ASP.NET Core é criado, roda e recebe um pacote sem ajuda.'),
            ('D', _c('CT08'), 'O parecer compara três frameworks em pelo menos quatro critérios e recomenda um deles com '
                              'argumentos ligados ao contexto da empresa.'),
            ('D', _c('CT08 CS04'), 'Toda afirmação do parecer tem fonte identificada, com preferência para a documentação oficial.'),
            ('G', _c('CS04'), 'Autonomia: busca, seleciona e confere as informações antes de pedir a resposta (rubrica de 4 '
                              'níveis).')],
        'instrumentos': ['Relatório: parecer técnico (MSEP p. 127-128)', 'Prova prática de HTTP (aula 18)',
                         'Lista de verificação do ambiente', 'Ficha de observação da autonomia', 'Autoavaliação'],
        'evidencias': ['Parecer com as fontes', 'Ficha de coleta da pesquisa', 'Coleção do Postman',
                       'Projeto ASP.NET Core no repositório'],
        'orientacoes': [
            'Pesquisa aplicada (MSEP p. 114-115): há pergunta, critérios, coleta, análise e aplicação. O parecer pode '
            'recomendar outro framework, desde que os argumentos sustentem a recomendação. O curso segue com ASP.NET Core '
            'nos dois casos.',
            'A aula 15 tem muitos itens da ementa. Eles são reconhecidos em um quadro de consulta e praticados aos poucos nas '
            'SAs seguintes; não devem ser decorados.',
            'SOAP é citado nas recomendações do Plano (PC p. 51): na aula 16, só comparar com REST, sem desenvolver.',
            'Verificar com antecedência se o Postman e o Insomnia abrem no laboratório sem exigir conta. A alternativa são os '
            'arquivos .http do Visual Studio.'],
        'recuperacao': (
            'Contínua: conferência da ficha de coleta antes da análise. Paralela: refazer a exploração da API com outro conjunto '
            'de pedidos e reescrever a parte do parecer que não atingiu o critério (MSEP p. 157).'),
    },
    {
        'id': 'BE-SA4', 'titulo': 'API de ordens de serviço', 'estrategia': 'Projeto',
        'semestre': 2, 'aulas': (19, 34), 'np': ['BE-NP2b', 'BE-NP2c'], 'peso': 32,
        'treino': 'API de um campeonato, com times, partidas e placares',
        'contextualizacao': (
            'Com o framework escolhido, a Horizonte aprovou o projeto. A primeira entrega é a API da oficina: o serviço que '
            'guarda as ordens e atende o painel do supervisor, as páginas feitas em Front-End e, no próximo semestre, o '
            'aplicativo dos técnicos. Uma regra é inegociável: nenhuma ordem pode ser concluída sem técnico e sem data.'),
        'desafio': (
            'Desenvolva, em quatro etapas com entregas parciais, a API de ordens de serviço: (1) rotas funcionando com os dados '
            'em memória e documentadas; (2) regras testadas, erros padronizados e modelo do banco; (3) dados no SQL Server, '
            'com o banco versionado; (4) entrega, em que outra dupla baixa, roda e testa a API usando só o que está escrito.'),
        'resultados': ['API de ordens de serviço com CRUD, regras de negócio e SQL Server', 'Documentação no Swagger e coleção do '
                       'Postman', 'Projeto de testes', 'Migrations e README no repositório', 'Diagrama de classes do sistema',
                       'Apresentação da dupla'],
        'recursos': ['Visual Studio 2026 Community e .NET 10', 'ASP.NET Core e Entity Framework Core 10',
                     'SQL Server e SQL Server Management Studio', 'Swagger, Postman e Insomnia', 'xUnit', 'draw.io',
                     'Git e repositório da dupla no GitHub', 'Quadro Kanban do projeto',
                     'Projeto de teste de integração (entregue pronto, para completar)'],
        'etapas': ['Etapa 1 (aulas 19 a 25): API em memória, com regras no serviço e documentação',
                   'Etapa 2 (aulas 26 a 29): testes, erros padronizados e modelo do sistema',
                   'Etapa 3 (aulas 30 a 33): SQL Server, migrations, CRUD e consultas',
                   'Etapa 4 (aula 34): teste cruzado entre duplas e apresentação'],
        'criterios': [
            ('D', _c('CT12'), 'Todas as rotas da coleção respondem com o código de status e o formato combinados.'),
            ('D', _c('CT06'), 'A tabela de entrada, processamento e saída corresponde à API, e dado inválido é recusado com 400.'),
            ('D', _c('CT13'), 'As regras de negócio são cumpridas e têm teste: não se conclui ordem sem técnico e sem data.'),
            ('D', _c('CT09'), 'O banco é criado do zero só com as migrations do repositório, e os dados continuam lá depois de '
                              'reiniciar a API.'),
            ('D', _c('CT05'), 'Outra dupla baixa o projeto e o coloca para rodar seguindo apenas o README.'),
            ('D', _c('CT02'), 'O diagrama de classes corresponde ao modelo do sistema e às tabelas.'),
            ('G', _c('CT07 CT03'), 'Controller, serviço e repositório têm cada um a sua responsabilidade, com nomes claros e sem '
                                   'repetição (rubrica de 4 níveis).'),
            ('G', _c('CS01'), 'Autogestão: mantém o quadro em dia, cumpre as entregas parciais e replaneja quando atrasa '
                              '(rubrica de 4 níveis).')],
        'instrumentos': ['Portfólio das entregas por etapa (MSEP p. 128)', 'Prova prática e teste cruzado (aula 34)',
                         'Lista de verificação da API', 'Rubrica de organização do código',
                         'Ficha de observação da autogestão', 'Autoavaliação'],
        'evidencias': ['Commits e entregas das quatro etapas', 'Coleção do Postman com o resultado da execução',
                       'Resultado dos testes', 'Pasta de migrations', 'Quadro do projeto', 'Registro da apresentação'],
        'orientacoes': [
            'Depende de Banco de Dados: até a aula 32, a turma precisa ter criado tabelas com chaves e feito SELECT, INSERT, '
            'UPDATE e DELETE naquela unidade. Se atrasar, adiantar as aulas 35 e 36 e voltar.',
            'O banco de memória do Entity Framework Core é passo didático. A documentação oficial diz para não usá-lo fora de teste '
            'e, mesmo em teste, recomenda outras opções. Isso deve ser dito à turma.',
            'Testes, injeção de dependência e programação assíncrona não estão nominalmente na ementa. Entram como meio, por '
            'exigência do briefing; os testes unitários também estão no perfil profissional (padrão 1.2.2, PC p. 14).',
            'A senha do banco nunca vai para o repositório.'],
        'recuperacao': (
            'Contínua: cada etapa é revista antes da seguinte, com devolutiva por critério. Paralela: roteiro individual para '
            'refazer a etapa não atingida em um projeto menor, com prazo combinado (MSEP p. 157).'),
    },
    {
        'id': 'BE-SA5', 'titulo': 'Painel da oficina', 'estrategia': 'Projeto',
        'semestre': 2, 'aulas': (35, 46), 'np': ['BE-NP2d'], 'peso': 22,
        'treino': 'Painel do campeonato, com tabela, foto do time e aviso de gol',
        'contextualizacao': (
            'A API está pronta, mas a oficina não trabalha com JSON: precisa de tela. Hoje as fotos das máquinas paradas ficam '
            'espalhadas nos celulares, o relatório do mês é digitado de novo e uma ordem urgente só é percebida quando alguém '
            'olha a lista. O fornecedor de peças ainda manda a tabela de itens em XML.'),
        'desafio': (
            'Desenvolva, em quatro etapas, o painel web da oficina, usando o padrão MVC e as mesmas regras da API: (1) lista e '
            'cadastro completo; (2) fotos, relatório e troca de dados com o fornecedor; (3) avisos de ordem urgente e revisão '
            'de código entre duplas; (4) apresentação a uma banca que faz o papel da oficina. Decida o que aparece primeiro '
            'na tela e por quê.'),
        'resultados': ['Painel web da oficina com cadastro completo', 'Envio e entrega de arquivos', 'Relatório mensal e troca de '
                       'dados em XML e JSON', 'Aviso de ordem urgente em tempo real', 'Pull request revisado por outra dupla'],
        'recursos': ['Visual Studio 2026 Community e .NET 10', 'ASP.NET Core MVC e SignalR', 'API e banco da SA4',
                     'HTML e CSS produzidos em Linguagem de Marcação', 'Arquivo XML do fornecedor (fictício)',
                     'Imagens de teste (fictícias)', 'Git e repositório da dupla no GitHub', 'Quadro Kanban do projeto'],
        'etapas': ['Etapa 1 (aulas 35 a 38): páginas, formulários e cadastro completo',
                   'Etapa 2 (aulas 39 a 42): arquivos, relatório, XML e JSON',
                   'Etapa 3 (aulas 43 a 45): avisos e revisão em pares', 'Etapa 4 (aula 46): apresentação à banca'],
        'criterios': [
            ('D', _c('CT13 CT09'), 'O painel lista, abre, altera, conclui e cancela ordens no banco, obedecendo às mesmas regras '
                                   'da API.'),
            ('D', _c('CT06'), 'Os formulários mostram a mensagem de erro no campo certo e não gravam dado inválido.'),
            ('D', _c('CT10'), 'A foto é enviada, guardada e exibida; arquivo de tipo ou tamanho não permitido é recusado.'),
            ('D', _c('CT11'), 'Uma ordem urgente aberta pela API aparece nos painéis abertos sem recarregar a página.'),
            ('D', _c('CT12'), 'O sistema importa o XML do fornecedor e exporta o pedido em JSON com os dados corretos.'),
            ('G', _c('CT07 CT03'), 'As responsabilidades estão separadas em Model, View e Controller, e o código melhorou depois da '
                                   'revisão (rubrica de 4 níveis).'),
            ('G', _c('CS03'), 'Inteligência emocional: dá e recebe a revisão com respeito e defende as escolhas sem se fechar às '
                              'críticas (rubrica de 4 níveis).')],
        'instrumentos': ['Portfólio das entregas por etapa (MSEP p. 128)', 'Prova prática e apresentação à banca (aula 46)',
                         'Lista de verificação do painel', 'Rubrica de organização do código',
                         'Ficha de observação da inteligência emocional', 'Autoavaliação e avaliação por pares'],
        'evidencias': ['Commits e entregas das quatro etapas', 'Pull request com os comentários da revisão',
                       'Relatório gerado pelo sistema', 'Arquivos importado e exportado', 'Registro da apresentação'],
        'orientacoes': [
            'O painel fica no mesmo projeto da API e usa o mesmo serviço: a turma vê que a regra está escrita em um lugar só.',
            'Front-End trata de JavaScript em paralelo. Na aula 43, o trecho de JavaScript do aviso é entregue pronto e '
            'comentado.',
            'Fotos: usar só as imagens fictícias do material, sem fotos de pessoas.',
            'Seguir as recomendações oficiais de envio de arquivos: limitar tipo e tamanho, trocar o nome e guardar fora da '
            'pasta do programa.'],
        'recuperacao': (
            'Contínua: conferência de cada etapa com a dupla antes da seguinte. Paralela: refazer, no painel do campeonato, a '
            'função que não atingiu o critério (MSEP p. 157).'),
    },
    {
        'id': 'BE-SA6', 'titulo': 'O sistema que qualquer um abria', 'estrategia': 'Estudo de caso',
        'semestre': 2, 'aulas': (47, 52), 'np': [], 'peso': 10,
        'treino': 'Conta de jogo invadida por causa de senha fraca ou repetida',
        'contextualizacao': (
            'A Distribuidora Boa Rota (empresa fictícia) colocou no ar, às pressas, um sistema de pedidos sem login. Numa '
            'segunda-feira, 40 pedidos apareceram cancelados e ninguém sabia quem tinha feito aquilo. A senha do banco estava '
            'escrita no código, em um repositório aberto. A empresa trocou o endereço da página, criou uma senha única para '
            'todos os funcionários e considerou o caso encerrado. Três meses depois, a senha estava anotada no quadro do '
            'corredor.'),
        'desafio': (
            'Analisem o caso: o que falhou, o que a solução adotada resolveu e o que ela deixou aberto. Concordem, discordem ou '
            'proponham outra solução, com argumentos técnicos. Procurem as mesmas falhas no sistema da Horizonte, corrijam '
            'com login e papéis e publiquem o sistema na rede do laboratório seguindo um roteiro escrito por vocês.'),
        'resultados': ['Parecer técnico sobre o caso (uma a duas páginas)', 'Sistema da oficina com login, papéis e API protegida',
                       'Sistema publicado na rede local do laboratório', 'Roteiro de publicação'],
        'recursos': ['Narrativa do caso (texto do docente)', 'Lista OWASP Top 10', 'Sistema da SA5',
                     'Visual Studio 2026 Community e .NET 10', 'Postman',
                     'Computador do laboratório que fará o papel de servidor'],
        'etapas': ['Ler e analisar o caso em equipe (aula 47)', 'Corrigir o sistema: login, papéis e token (aulas 48 e 49)',
                   'Publicar e atualizar na rede do laboratório (aulas 50 e 51)',
                   'Defender o parecer, recuperar e fechar a UC (aula 52)'],
        'criterios': [
            ('D', _c('CT13'), 'O painel só abre com login, a senha não é guardada em texto puro e cada papel acessa só o que lhe '
                              'cabe.'),
            ('D', _c('CT12'), 'A API recusa pedido sem token (401) e pedido sem permissão (403).'),
            ('D', _c('CT14 CT05'), 'O sistema publicado abre em outro computador da rede e recebe uma versão nova sem perder '
                                   'dados, seguindo o roteiro.'),
            ('D', _c('CS02 CT13'), 'O parecer aponta pelo menos três falhas do caso, avalia a solução adotada e propõe outra com '
                                   'fontes.'),
            ('G', _c('CS02'), 'Pensamento analítico: distingue causa de consequência e sustenta a proposta com argumentos técnicos '
                              '(rubrica de 4 níveis).')],
        'instrumentos': ['Relatório: parecer técnico (MSEP p. 127-128)', 'Prova prática (aula 52)',
                         'Lista de verificação da publicação', 'Ficha de observação do pensamento analítico', 'Autoavaliação'],
        'evidencias': ['Parecer técnico', 'Coleção do Postman com as respostas 401 e 403', 'Roteiro de publicação',
                       'Registro do sistema aberto em outro computador'],
        'orientacoes': [
            'Estudo de caso (MSEP p. 116-117): apresentar a solução adotada e pedir que a turma concorde, discorde ou proponha '
            'outra com argumentos técnicos.',
            'Segurança (autenticação, autorização e criptografia) é recomendação do Plano (PC p. 51), não item da ementa.',
            'Token: usar a ferramenta de teste do .NET (dotnet user-jwts). A documentação oficial orienta a não fabricar o '
            'próprio token fora de teste.',
            'Publicação só na rede do laboratório, com dados fictícios. Internet ou nuvem depende de decisão e de contas '
            '(PEN-10).'],
        'recuperacao': (
            'Contínua: lista de verificação de segurança a cada mudança. Paralela: na aula 52, plantão para os critérios em '
            'aberto das SAs 3 a 6; o que persistir segue o plano de estudos previsto no Regimento (MSEP p. 157; PEN-04).'),
    },
]

# Atividades não presenciais: 10 h no 1º semestre e 20 h no 2º (PC p. 23). Blocos de 5 h, cada um ligado a uma SA.
NAO_PRESENCIAIS = [
    {'id': 'BE-NP1a', 'sa': 'BE-SA1', 'semestre': 1, 'horas': 5, 'quando': 'Entre as aulas 3 e 5',
     'titulo': 'Minha ficha: um cadastro com o meu tema', 'capacidades': _c('CT01 CT02'), 'conhecimentos': _k('4.3 4.3.6 4.4 5.1'),
     'tarefa': 'Ler o roteiro (1 h), criar duas classes protegidas sobre um tema escolhido, como time, jogo ou coleção (3 h), e '
               'desenhar as duas classes à mão ou no draw.io (1 h).',
     'evidencia': 'Projeto no repositório e desenho das classes', 'devolutiva': 'Aula 5: o desenho é a base do diagrama'},
    {'id': 'BE-NP1b', 'sa': 'BE-SA2', 'semestre': 1, 'horas': 5, 'quando': 'Entre as aulas 9 e 11',
     'titulo': 'Personagens: cada um do seu jeito', 'capacidades': _c('CT01 CT03'), 'conhecimentos': _k('4.6 4.8.1 4.3.1'),
     'tarefa': 'Ler o roteiro (1 h), completar um projeto com três tipos de personagem que respondem de formas diferentes (3 h) '
               'e explicar por escrito o que é comum e o que é próprio (1 h).',
     'evidencia': 'Projeto no repositório e explicação de meia página', 'devolutiva': 'Aula 11: conversa em duplas'},
    {'id': 'BE-NP2a', 'sa': 'BE-SA3', 'semestre': 2, 'horas': 5, 'quando': 'Entre as aulas 14 e 17',
     'titulo': 'Coleta da pesquisa sobre frameworks', 'capacidades': _c('CT08 CS04'), 'conhecimentos': _k('7.1 7.2'),
     'tarefa': 'Escolher dois frameworks do Plano (1 h), preencher a ficha de coleta com dados das páginas oficiais (3 h) e '
               'registrar as fontes com data de acesso (1 h).',
     'evidencia': 'Ficha de coleta com as fontes', 'devolutiva': 'Aula 17: a ficha é conferida antes do parecer'},
    {'id': 'BE-NP2b', 'sa': 'BE-SA4', 'semestre': 2, 'horas': 5, 'quando': 'Entre as aulas 22 e 25',
     'titulo': 'A coleção de testes da minha API', 'capacidades': _c('CT12 CT06'), 'conhecimentos': _k('5.2.2 3.2 3.6'),
     'tarefa': 'Escrever os casos certos e errados de cada rota (2 h), montar a coleção do Postman (2 h) e anotar os defeitos '
               'encontrados (1 h).',
     'evidencia': 'Coleção exportada no repositório e lista de defeitos', 'devolutiva': 'Aula 25: a coleção entra na Etapa 1'},
    {'id': 'BE-NP2c', 'sa': 'BE-SA4', 'semestre': 2, 'horas': 5, 'quando': 'Entre as aulas 31 e 34',
     'titulo': 'README e perguntas do supervisor', 'capacidades': _c('CT09 CT05'), 'conhecimentos': _k('8.2 8.8'),
     'tarefa': 'Escrever o README de instalação (2 h), seguir o próprio README em uma pasta limpa (1 h) e responder a três '
               'perguntas do supervisor com consultas (2 h).',
     'evidencia': 'README e consultas no repositório', 'devolutiva': 'Aula 34: outra dupla testa o README'},
    {'id': 'BE-NP2d', 'sa': 'BE-SA5', 'semestre': 2, 'horas': 5, 'quando': 'Entre as aulas 41 e 45',
     'titulo': 'Uma tela a mais para a oficina', 'capacidades': _c('CT13 CT06'), 'conhecimentos': _k('6.2 8.4'),
     'tarefa': 'Escolher uma necessidade da oficina (1 h), desenhar a tela no papel (1 h) e programá-la no painel (3 h).',
     'evidencia': 'Tela funcionando e desenho', 'devolutiva': 'Aula 45: entra na revisão em pares'},
]

PESOS_SA = {s['id']: s['peso'] for s in SAS}

# Exigências do briefing (seção 5, Programação Back-End) × aulas
BRIEFING = [
    ('C# e .NET em versão LTS suportada', 'Todas (.NET 10, com suporte oficial até 14/11/2028)'),
    ('Programação orientada a objetos; classes, objetos, propriedades e métodos', 'A01 a A06'),
    ('Encapsulamento, herança, abstração e polimorfismo', 'A03, A08 e A09'),
    ('Collections', 'A07'), ('LINQ', 'A10 e A33'), ('Tratamento de exceções', 'A03, A11 e A27'),
    ('Programação assíncrona', 'A32'), ('ASP.NET Core', 'A17 em diante'), ('APIs REST', 'A16 e A19 a A34'),
    ('Entity Framework Core', 'A24 e A30 a A33'), ('Injeção de dependência', 'A23 e A24'), ('DTOs', 'A21'),
    ('Validação de dados', 'A03, A21 e A37'), ('Autenticação e autorização', 'A48 e A49'), ('OpenAPI', 'A25'),
    ('Princípios SOLID', 'A09 e A23, na prática e sem decorar siglas'),
    ('Boas práticas de arquitetura', 'A23, A24, A35 e A45'), ('Testes unitários e de integração', 'A26 e A28'),
    ('Segurança e documentação de aplicações', 'A25 e A47 a A49'),
]

# Dependências de outras UCs. Datas do cronograma simulado (PEN-01).
DEPENDENCIAS = [
    ('Lógica (LOG)', 'Vetores e leitura de arquivo antes da A01; métodos (LOG-A014) antes da A02; GitHub (LOG-A015) antes da A03',
     'Atendido no cronograma simulado: BE-A001 em 07/05/2027, depois da LOG-A013'),
    ('Linguagem de Marcação (MAR)', 'HTML e CSS básicos antes da A36',
     'Atendido: MAR abre no 1º semestre e termina antes da A31'),
    ('Banco de Dados (BD)', 'Criar tabelas com chaves e fazer SELECT, INSERT, UPDATE e DELETE até a A32 (06/10/2027)',
     'BD terá 9 aulas dadas até essa data. Vira requisito do plano de ensino de BD, ainda não elaborado'),
    ('Front-End (FE)', 'Consome a API a partir da A27 (20/09/2027)',
     'FE terá 7 aulas dadas até essa data. Vira ponto de encontro dos dois planos'),
    ('Projetos de Software (PRJ)', 'Usa a API e o painel como base do projeto integrador',
     'PRJ começa por volta da A31. Combinar o uso no plano de PRJ'),
]

# Aprovação do docente responsável: resposta "Aprovo a v0.1", em 24/12/2026, ao plano apresentado com as seis decisões
# abaixo. A ciência das coordenações técnica e pedagógica segue pendente (PEN-13).
APROVACAO_PLANO = {
    'data': (2026, 12, 24), 'responsavel': 'Docente responsável', 'versao_plano': 'v0.1', 'versao_sas': 'v0.1',
    'parecer': ('Aprovado sem ajustes: 6 SAs e estratégias; um sistema só, da oficina, do console à publicação; '
                'ASP.NET Core, Entity Framework Core com SQL Server, SignalR, Swagger, Postman e Insomnia; pesos '
                '12/12/12/32/22/10; seis atividades não presenciais de 5 h; publicação só na rede do laboratório. '
                'Ciência das coordenações pendente (PEN-13).'),
}

# Produção das aulas (Etapa 5 do briefing), no mesmo formato de proposta_log.py. As demais seguem "Não iniciado".
PRODUCAO_AULAS = {
    1: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (classe no fim do '
                        'Program.cs, atributos públicos até a Aula 3, a palavra "ficha" ao lado de "objeto", programa antigo no '
                        'primeiro commit, repositório local e nenhum critério da SA1 fechado nesta aula)')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Diagnóstico: o elenco em três vetores (papel e Visual Studio)', ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Dinâmica: soltos ou em ficha?, em grupos de quatro (cartas impressas)',
             ['BE-CT01', 'BE-CS02']),
            (3, 'Atividade prática guiada', 'AT03 — A ficha do jogador: a classe, o new e o ponto (Visual Studio)', ['BE-CT01']),
            (4, 'Atividade prática guiada', 'AT04 — Os personagens do jogo: um vetor de fichas (Visual Studio)', ['BE-CT01']),
            (5, 'Desafio profissional', 'AT05 — O cadastro da oficina: o defeito da planilha, a classe Maquina e dois commits',
             ['BE-CT01', 'BE-CS02']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — Duas variáveis, uma ficha só', ['BE-CT01']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['BE-CT01', 'BE-CS02']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a ficha, a classe, o new, o ponto, a ficha em branco, o '
                      'vetor de fichas, a ficha por dentro no depurador, de quem é cada dado e guardar só o dado necessário (LGPD)',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades e o '
                      'código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a001.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; as cartas e as fichas da AT02 '
                      '(Cartas_Soltos_ou_em_Ficha_AT02.pdf) e a Planilha_da_Oficina.xlsx (dados fictícios)',
            'MAT-05': '10 projetos para o aluno (6 exemplos e os pontos de partida da AT01, da AT04, da AT05 e da AT06); 54 '
                      'programas testados com o .NET 10 em 25/12/2026: 37 compilam, 2 deles param de propósito com exceção, e 17 '
                      'não compilam de propósito; gerados por _fontes/codigo_be_a001.py',
            'MAT-06': 'Diagnóstico de entrada com tabela de decisão, sem nota; critérios formativos (lista V1 a V6 com casos de '
                      'dúvida); primeira observação do pensamento analítico, sem nível; registro vazio. Nenhum critério da SA1 é '
                      'fechado nesta aula',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03 à AT06, a demonstração '
                      'pronta e 27 situações de erro testadas, cada uma com uma pergunta para o aluno',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o projeto '
                      'Demonstracao_TrocaDeLugar para escrever ao vivo, as telas reais do Visual Studio, perguntas para ajudar '
                      'sem dar a resposta e a tabela de problemas de laboratório',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_001.pdf`, '
                        '`Atividades/Planilha_da_Oficina.xlsx`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e '
                        '`Referencias.md`. As cartas da AT02 são entregues em papel, na hora da dinâmica. São do docente: '
                        '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do '
                        'aluno.',
    },
    2: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (métodos antes do '
                        'construtor, "faz ou responde", situação calculada e status guardado, dados públicos até a Aula 3, this '
                        'só no depurador, repositório local e nenhum critério da SA1 fechado nesta aula)')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Retomada: o método longe da ficha (papel e Visual Studio)', ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Dinâmica: a ficha que responde, em grupos de quatro (fichas e chamadas '
             'impressas)', ['BE-CT01']),
            (3, 'Atividade prática guiada', 'AT03 — A ficha que sabe fazer: três métodos na classe (Visual Studio)',
             ['BE-CT01', 'BE-CT03']),
            (4, 'Atividade prática guiada', 'AT04 — A batalha do castelo: o construtor e a regra dentro da ficha (Visual Studio)',
             ['BE-CT01', 'BE-CT03']),
            (5, 'Desafio profissional', 'AT05 — A máquina que sabe fazer: construtor, quatro métodos e dois commits',
             ['BE-CT01', 'BE-CT03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A máquina que ninguém mediu', ['BE-CT01']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['BE-CT01', 'BE-CT03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o método dentro da classe, quem está antes do ponto, faz ou '
                      'responde, o construtor, a regra dentro da ficha, guardar ou calcular, o this no depurador e código limpo',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades e o '
                      'código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a002.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; as fichas e as chamadas da AT02 '
                      '(Cartas_A_Ficha_que_Responde_AT02.pdf)',
            'MAT-05': '9 projetos para o aluno (5 exemplos e os pontos de partida da AT01, da AT03, da AT04 e da AT06); 64 '
                      'programas testados com o .NET 10 em 25/12/2026: 44 compilam, 1 deles para de propósito com exceção, e 20 '
                      'não compilam de propósito; gerados por _fontes/codigo_be_a002.py',
            'MAT-06': 'Retomada com tabela de decisão, sem nota; critérios formativos (lista V1 a V6 com casos de dúvida); primeira '
                      'observação do código limpo (BE-CT03), sem nível; registro vazio. Nenhum critério da SA1 é fechado nesta aula',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03 à AT06, a demonstração '
                      'pronta e 34 situações de erro testadas, cada uma com uma pergunta para o aluno',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o projeto Demonstracao_QuemTrabalha, '
                      'o ponto de partida para quem está sem o projeto da Aula 1, as telas reais do Visual Studio, perguntas para '
                      'ajudar sem dar a resposta e a tabela de problemas de laboratório',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_002.pdf`, a pasta '
                        '`Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e `Referencias.md`. As fichas e as chamadas da AT02 são '
                        'entregues em papel, na hora da dinâmica. O ponto de partida da Aula 1 é entregue só a quem está sem o '
                        'projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), '
                        '`Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o '
                        'material do aluno.',
    },
    3: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano ({ get; private set; }, '
                        'recusa com exceção, try/catch só lidos, faixa fictícia de 0 a 150 °C, status ainda em texto, nove casos de '
                        'teste, projeto no repositório privado do aluno e nenhum critério da SA1 fechado nesta aula)')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Retomada: o placar maluco (papel e Visual Studio)', ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Dinâmica: o porteiro da ficha, em grupos de quatro (ficha, regras e '
             'pedidos impressos)', ['BE-CT01']),
            (3, 'Atividade prática guiada', 'AT03 — A ficha que se protege: trancar, conferir e testar no limite (Visual Studio)',
             ['BE-CT01', 'BE-CT03']),
            (4, 'Atividade prática guiada', 'AT04 — O personagem impossível: o construtor também confere (Visual Studio)',
             ['BE-CT01', 'BE-CT03']),
            (5, 'Desafio profissional', 'AT05 — A máquina que se protege: dados trancados, nove casos de teste e o projeto no '
             'GitHub', ['BE-CT01', 'BE-CT03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O cofrinho que recusa', ['BE-CT01', 'BE-CT03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['BE-CT01', 'BE-CT03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com ler e gravar, a linha trancada, aberto/trancado/secreto, o '
                      'método que recusa e diz o motivo, o teste no limite, o construtor que confere, quem recusa e quem decide, e '
                      'código limpo',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades e o '
                      'código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a003.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; a ficha, as regras e os pedidos da AT02 '
                      '(Cartas_O_Porteiro_da_Ficha_AT02.pdf); o roteiro da atividade não presencial BE-NP1a (Roteiro_BE-NP1a.pdf)',
            'MAT-05': '9 projetos para o aluno (5 exemplos, um deles para a BE-NP1a, e os pontos de partida da AT01, da AT03, da '
                      'AT04 e da AT06); 80 programas testados com o .NET 10 em 25/12/2026: 63 compilam, 25 deles param de '
                      'propósito com exceção, e 17 não compilam de propósito; gerados por _fontes/codigo_be_a003.py',
            'MAT-06': 'Retomada com tabela de decisão, sem nota; critérios formativos (lista V1 a V6 com casos de dúvida); tabela '
                      'de testes com nove casos; instrumento da BE-NP1a (N1 a N6); registro vazio. Nenhum critério da SA1 é '
                      'fechado nesta aula',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03 à AT06, a demonstração '
                      'pronta e 25 situações de erro testadas, cada uma com uma pergunta para o aluno',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o projeto Demonstracao_QuatroPedidos, '
                      'o ponto de partida para quem está sem o projeto da Aula 2, as telas reais do Visual Studio, perguntas para '
                      'ajudar sem dar a resposta e a tabela de problemas de laboratório',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_003.pdf`, '
                        '`Atividades/Roteiro_BE-NP1a.pdf`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e '
                        '`Referencias.md`. A ficha, as regras e os pedidos da AT02 são entregues em papel, na hora da dinâmica. O '
                        'ponto de partida da Aula 2 é entregue só a quem está sem o projeto. São do docente: `Plano_de_Aula.md`, '
                        '`Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos '
                        '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    4: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (enum com o método '
                        'DescreverStatus, InvalidOperationException para a hora errada, caminho Aberta, Em andamento e Concluída com '
                        'o técnico obrigatório, pastas com namespace, bloco das ordens entregue pronto e nenhum critério da SA1 '
                        'fechado nesta aula)')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Retomada: quem joga no gol? (papel e Visual Studio)', ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Dinâmica: o quadro de missões, em grupos de quatro (quadro, cartões, '
             'regras e pedidos impressos)', ['BE-CT01']),
            (3, 'Atividade prática guiada', 'AT03 — A lista fechada: trocar o texto por uma enumeração (Visual Studio)',
             ['BE-CT01', 'BE-CT03']),
            (4, 'Atividade prática guiada', 'AT04 — O quadro de missões, no código e nas gavetas: a recusa fora de hora e as '
             'classes em pastas (Visual Studio)', ['BE-CT01', 'BE-CT03']),
            (5, 'Desafio profissional', 'AT05 — A ordem de serviço: a segunda classe do cadastro, cinco casos de teste e o projeto '
             'em pastas', ['BE-CT01', 'BE-CT03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A Lia em dois lugares', ['BE-CT01', 'BE-CT03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com as telas esperadas',
             ['BE-CT01', 'BE-CT03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a lista aberta e a lista fechada, as partes da enumeração, o '
                      'nome no código e o texto na tela, uma ficha dentro da outra, a recusa fora de hora, um arquivo para cada '
                      'classe, o namespace, o using e o public',
            'MAT-03': '52 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades e o '
                      'código pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a004.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com o semáforo da aula; o quadro, os cartões, as regras e os pedidos da AT02 '
                      '(Cartas_O_Quadro_de_Missoes_AT02.pdf)',
            'MAT-05': '6 projetos para o aluno (2 exemplos e os pontos de partida da AT01, da AT03, da AT04 e da AT06) e o bloco das '
                      'ordens em texto, para copiar e colar; 81 programas testados com o .NET 10 em 25/12/2026: 51 compilam, 14 '
                      'deles param de propósito com exceção, e 30 não compilam de propósito; gerados por _fontes/codigo_be_a004.py',
            'MAT-06': 'Retomada com tabela de decisão, sem nota; critérios formativos (lista V1 a V6 com casos de dúvida); a tabela de '
                      'testes da Aula 3 continua, com os casos 10 a 14; registro vazio. Nenhum critério da SA1 é fechado nesta aula',
            'MAT-07': 'Gabarito com as respostas das atividades, as saídas reais, as soluções da AT03 à AT06 e 32 situações de erro '
                      'testadas, cada uma com uma pergunta para o aluno',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o projeto '
                      'Demonstracao_ShowNumArquivoSo, o ponto de partida para quem está sem o projeto da Aula 3, as telas reais do '
                      'Visual Studio, perguntas para ajudar sem dar a resposta e a tabela de problemas de laboratório',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_004.pdf`, a pasta '
                        '`Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e `Referencias.md`. O quadro, os cartões, as regras e os '
                        'pedidos da AT02 são entregues em papel, na hora da dinâmica. O ponto de partida da Aula 3 é entregue só a '
                        'quem está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem '
                        'respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                        'acompanham o material do aluno.',
    },
    5: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (só os sinais + e -, private set '
                        'fora do desenho, lista sem seta, números da seta prontos na peça, revisão de um colega antes do docente, '
                        '.drawio e imagem no repositório e nenhum critério da SA1 fechado nesta aula)')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Retomada: no código ou na página? (Visual Studio e diagrama impresso, em duplas)',
             ['BE-CT02']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Dinâmica: monte o diagrama, em grupos de quatro (diagrama vazio, código e '
             'tiras impressos)', ['BE-CT02']),
            (3, 'Atividade prática guiada', 'AT03 — O quadro de missões no draw.io: as caixas, a lista e a seta',
             ['BE-CT02', 'BE-CT01']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Ache os seis erros: conferir um diagrama com o código (draw.io e Visual Studio)',
             ['BE-CT02']),
            (5, 'Desafio profissional', 'AT05 — O diagrama da oficina, versão 1: desenho, revisão de um colega, imagem e commit',
             ['BE-CT02', 'BE-CT01']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A reserva da quadra: do diagrama para o código',
             ['BE-CT01', 'BE-CT02']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — A oficina para completar, com as caixas começadas',
             ['BE-CT02', 'BE-CT01']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com as três partes da caixa, os sinais + e -, a tradução de cada '
                      'linha do código, a lista fechada, a seta e os números das pontas, os gestos do draw.io e o cuidado de mudar o '
                      'diagrama junto com o código',
            'MAT-03': '48 slides em sequência didática (abertura de cada atividade), com notas; as respostas das atividades e o '
                      'diagrama pronto da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a005.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, com a lista D1 a D7 e o semáforo da aula; 7 arquivos do draw.io para o aluno, com as '
                      'peças prontas; o diagrama vazio, o código e as tiras da AT02 (Pecas_Monte_o_Diagrama_AT02.pdf)',
            'MAT-05': '5 projetos para o aluno (1 exemplo e os da AT01, da AT03, da AT04 e da AT06); 18 programas testados com o .NET '
                      '10 em 25/12/2026: 10 compilam e 8 não compilam de propósito; gerados por _fontes/codigo_be_a005.py. Os '
                      'diagramas saem do mesmo código, por _fontes/drawio_be_a005.py',
            'MAT-06': 'Retomada com tabela de decisão, sem nota; critérios formativos (lista D1 a D7 com casos de dúvida), primeira '
                      'verificação do BE-SA1-CR03; devolutiva da BE-NP1a; registro vazio. Nenhum critério da SA1 é fechado nesta aula',
            'MAT-07': 'Gabarito com as respostas das atividades, os diagramas prontos da AT02 à AT05 em .drawio, o código da AT06 e o '
                      'que costuma dar errado no draw.io, com situações reproduzidas na tela',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o ponto de partida para quem está sem o '
                      'projeto da Aula 4, as telas reais do draw.io, perguntas para ajudar sem dar a resposta e a tabela de problemas '
                      'de laboratório',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Material_Teorico.pdf` (depois da AT02), `Atividades/Atividades_Aula_005.pdf`, a '
                        'pasta `Atividades/drawio`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides, depois da aula) e '
                        '`Referencias.md`. O diagrama vazio, o código e as tiras da AT02 são entregues em papel, na hora da dinâmica. O '
                        'ponto de partida da Aula 4 é entregue só a quem está sem o projeto. São do docente: `Plano_de_Aula.md`, '
                        '`Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos '
                        '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    6: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (prova sem '
                        'classe nova, cartões X e Y, consulta liberada, correção até o fim do tempo, tabela inteira no BE-SA1-CR02, '
                        'BE-SA1-CR03 pelos itens D1 a D5, envio ao GitHub sem decidir critério, VAR fora do registro, recuperação com a '
                        'loja de jogos e nenhuma menção dita em sala)')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Jogo: que nível é este código? (rubrica de código limpo com classes, em cartas)',
             ['BE-CT03']),
            (2, 'Atividade individual', 'AT02 — O meu código na rubrica e o último ajuste (Visual Studio e Terminal)',
             ['BE-CT03']),
            (3, 'Atividade individual', 'AT03 — A minha conferência: os 14 casos de teste e o diagrama comparado com o código',
             ['BE-CT01', 'BE-CT02']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O VAR: um colega confere quatro casos e uma classe do diagrama',
             ['BE-CT01', 'BE-CT02']),
            (5, 'Desafio profissional', 'AT05 — Prova prática da SA1: a máquina e a ordem novas, os testes, a explicação e a versão '
             'entregue', ['BE-CT01', 'BE-CT02', 'BE-CT03', 'BE-CS02']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A música pulada: um status e um método novos',
             ['BE-CT01', 'BE-CT02']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 em passos menores',
             ['BE-CT01', 'BE-CT02', 'BE-CT03', 'BE-CS02']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a oficina em seis aulas, a rubrica de código limpo com '
                      'classes, o objeto novo em três lugares, o teste com a tabela, a comparação do diagrama com o código, a '
                      'conferência de um colega e a pergunta "de quem é este dado?"',
            'MAT-03': '44 slides em sequência didática (abertura de cada atividade), com notas; os níveis das cartas e as respostas da '
                      'prova ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a006.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = prova prática da SA1, em quatro partes e em folhas próprias), a folha de '
                      'autoavaliação da SA1 e as 4 cartas da AT01 (Cartas_da_Rubrica_AT01.pdf, um jogo por equipe)',
            'MAT-05': '2 projetos para o aluno (o exemplo do controle sem fio e o ponto de partida da AT06), com os diagramas; 82 '
                      'programas testados com o .NET 10 em 25/12/2026: 71 compilam e 11 não compilam de propósito; gerados por '
                      '_fontes/codigo_be_a006.py. Os diagramas saem do mesmo código, por _fontes/drawio_be_a006.py',
            'MAT-06': 'Critérios e instrumentos da SA1 (cartões X e Y, seis testes, lista de verificação, casos de dúvida, rubricas do '
                      'CR04 e do CR05 com 4 níveis, registro vazio), os cartões da prova em .pdf, o conferidor opcional '
                      'Conferir_SA1.ps1 e a recuperação paralela (loja de jogos), em .md e .pdf, com os projetos de partida',
            'MAT-07': 'Gabarito com as respostas das atividades, as telas reais dos cartões X e Y, as quatro cartas, as mensagens dos '
                      '14 casos, as soluções da AT06 e da recuperação e os erros testados, com o que cada um mostra na tela',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com as três cenas da demonstração, a rota da '
                      'prova, os 3 minutos com cada aluno, o uso do conferidor e a tabela de problemas comuns. Os tempos do VAR e da '
                      'prova são estimativas; o conferidor precisa ser testado no laboratório (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_006.pdf` (o treino, páginas 1 a 8, no começo; a prova, '
                        'páginas 9 a 13, só na hora dela), as cartas da AT01, `Material_Teorico.pdf` (depois da AT01), '
                        '`Atividades/Autoavaliacao_SA1.pdf`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides, depois da aula) e '
                        '`Referencias.md`. Os cartões da prova são entregues em papel, um por aluno. O ponto de partida da Aula 5 é '
                        'entregue só a quem está sem o projeto, e a recuperação, só a quem vai fazê-la. São do docente: '
                        '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    7: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (lista antes dos '
                        'relacionamentos, foreach, uma pergunta só, quem faz o new, o combinado do Add, um repositório por dupla, uma '
                        'troca de quem digita, técnico da ordem como texto, blocos prontos da tela, diagrama até a Aula 8, dados '
                        'fictícios e nenhum critério da SA2 fechado na aula')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — A mochila cheia: do vetor de tamanho fixo para a lista que cresce (papel e Visual Studio)',
             ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — E se o todo sumir? Nove cartas e um tabuleiro, em grupos de quatro',
             ['BE-CT02']),
            (3, 'Atividade prática guiada', 'AT03 — O time e o elenco: a classe que guarda uma lista de fichas prontas (agregação)',
             ['BE-CT01']),
            (4, 'Atividade prática guiada', 'AT04 — A partida e os gols: a classe que cria as suas partes (composição) e as três ligações '
             'no draw.io', ['BE-CT01', 'BE-CT02']),
            (5, 'Desafio profissional', 'AT05 — A ordem com serviços e a equipe com técnicos, em dupla, num repositório só',
             ['BE-CT01', 'BE-CT02', 'BE-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — As séries para assistir: do diagrama com losangos para o código',
             ['BE-CT01', 'BE-CT02']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com o código para completar',
             ['BE-CT01', 'BE-CT02', 'BE-CS03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a lista, o foreach, as três peças da classe que guarda vários, a '
                      'agregação e a composição no código e no diagrama, o ciclo da dupla no Git e 2 telas do Visual Studio e 3 do draw.io, '
                      'capturadas em 25/12/2026',
            'MAT-03': '53 slides em sequência didática (abertura de cada atividade), com notas; as respostas das cartas e o código da AT05 '
                      'ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por _fontes/slides_be_a007.js, com a '
                      'base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = desafio da SA2, em dupla), o semáforo da aula e da dupla, e as nove cartas com o '
                      'tabuleiro da AT02 (Cartas_e_Tabuleiro_AT02.pdf, 2 páginas por grupo)',
            'MAT-05': '5 projetos para o aluno, os três blocos de código da AT05 e 4 arquivos do draw.io; 42 programas testados com o .NET '
                      '10 em 25/12/2026: 33 compilam e 9 não compilam de propósito; o roteiro de Git com duas pessoas foi executado; gerados '
                      'por _fontes/codigo_be_a007.py e _fontes/drawio_be_a007.py',
            'MAT-06': 'Critérios e instrumentos: como entregar a devolutiva da SA1, a leitura da AT01, a lista de verificação V1 a V8, os '
                      'casos de dúvida, a ficha de observação da dupla (BE-CS03, sem nível) e o registro vazio',
            'MAT-07': 'Gabarito com as respostas, as telas reais dos cartões X e Y, os testes T1 a T4, os diagramas da AT04 e da AT05, a '
                      'solução da AT06, os erros testados e as perguntas que podem surgir',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com a dinâmica das cartas, os gestos do draw.io, a '
                      'rota da AT05, o plano B sem internet ou sem conta e a tabela de problemas comuns. O convite entre duas contas do '
                      'GitHub precisa ser ensaiado (PEN-10), e os tempos da AT05 são estimativas',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_007.pdf`, as cartas e o tabuleiro da AT02 (um jogo por '
                        'grupo), `Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, a pasta `Atividades/drawio`, '
                        '`Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 6 é entregue só à '
                        'dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem '
                        'respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o '
                        'material do aluno.',
    },
    8: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (a herança que nasce de um '
                        'defeito de copiar e colar, a frase todo ___ é um ___, o base() que nasce de um erro planejado, Maquina que '
                        'vira Prensa com o Renomear, papéis invertidos, blocos prontos da tela, CalcularSituacao repetido até a '
                        'Aula 9, diagrama até a Aula 9, tornos e limites fictícios e nenhum critério da SA2 fechado na aula')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — O guerreiro e o mago: achar o que está escrito duas vezes (papel e Visual Studio)',
             ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — É um ou tem? Dez frases e três placas, em grupos de quatro',
             ['BE-CT02']),
            (3, 'Atividade prática guiada', 'AT03 — Os personagens do jogo: a classe base, as duas peças da derivada e o abstract',
             ['BE-CT01']),
            (4, 'Atividade prática guiada', 'AT04 — Os jogos escolares: do diagrama para o código, e o triângulo da herança no draw.io',
             ['BE-CT01', 'BE-CT02']),
            (5, 'Desafio profissional', 'AT05 — A oficina recebe os tornos: separar o que é comum em Equipamento, em dupla',
             ['BE-CT01', 'BE-CT02', 'BE-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A estante de jogos: criar a classe base sem mudar a tela',
             ['BE-CT01']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com o código para completar',
             ['BE-CT01', 'BE-CT02', 'BE-CS03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o teste da frase "todo ___ é um ___", a classe base e a derivada, o '
                      'base(...), a classe abstrata, a lista que cabe todos, o triângulo no diagrama, como mudar um programa sem quebrar, '
                      '2 telas do Visual Studio e 3 do draw.io, capturadas em 25/12/2026',
            'MAT-03': '49 slides em sequência didática (abertura de cada atividade), com notas; as respostas da AT01 e das frases da AT02 e '
                      'o código da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a008.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = desafio da SA2, em dupla), o semáforo da aula e da dupla, e as três placas com o '
                      'cartão de regras da AT02 (Placas_AT02.pdf, 2 páginas por grupo)',
            'MAT-05': '5 projetos para o aluno, os blocos de texto da AT05 e 3 arquivos do draw.io; 48 programas testados com o .NET 10 em '
                      '25/12/2026: 30 compilam e 18 não compilam de propósito; o roteiro de Git com duas pessoas foi executado; gerados por '
                      '_fontes/codigo_be_a008.py e _fontes/drawio_be_a008.py',
            'MAT-06': 'Critérios e instrumentos: a leitura da AT01, a lista de verificação V1 a V8, os casos de dúvida, a ficha de '
                      'observação da dupla (BE-CS03, sem nível) e o registro vazio',
            'MAT-07': 'Gabarito com as respostas, as telas reais dos cartões X e Y, os testes T1 a T4, os diagramas da AT04 e da AT05, a '
                      'solução da AT06, os erros testados e as perguntas que podem surgir',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com a dinâmica das placas, os gestos do draw.io, a '
                      'rota da AT05, o plano B sem internet ou sem conta e a tabela de problemas comuns. O atalho Ctrl + R, Ctrl + R '
                      'precisa ser conferido no laboratório (PEN-05), e os tempos da AT05 são estimativas',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_008.pdf`, as placas da AT02 (um jogo por grupo), '
                        '`Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, a pasta `Atividades/drawio`, '
                        '`Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 7 é entregue só à '
                        'dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem '
                        'respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o '
                        'material do aluno.',
    },
    9: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 25), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (o polimorfismo que entra por '
                        'um esquecimento, as cartas antes do computador, a Lista de Erros como lista de tarefas, virtual só em '
                        'demonstração, é um ou sabe, o quadro de ferramentas como exemplo da interface, as tabelas antigas apagadas, '
                        'a segunda medida e os limites fictícios, os papéis invertidos, o diagrama até a Aula 10, a BE-NP1b com a '
                        'classe base pronta e nenhum critério da SA2 fechado na aula')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — A fila de if: prever a resposta de cada tipo e achar quem foi esquecido (papel e Visual Studio)',
             ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — O mesmo pedido: três pedidos e oito cartas, em grupos de quatro',
             ['BE-CT01']),
            (3, 'Atividade prática guiada', 'AT03 — Todos atacam, cada um do seu jeito: a promessa (abstract) e a resposta (override)',
             ['BE-CT01', 'BE-CT03']),
            (4, 'Atividade prática guiada', 'AT04 — A sala do barril: família ou habilidade, e a primeira interface',
             ['BE-CT01']),
            (5, 'Desafio profissional', 'AT05 — Façam a sua inspeção: cada tipo responde do seu jeito, com a interface IInspecionavel, em dupla',
             ['BE-CT01', 'BE-CT03', 'BE-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A playlist misturada: trocar a fila de if sem mudar a tela',
             ['BE-CT01', 'BE-CT03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com o código para completar',
             ['BE-CT01', 'BE-CT03', 'BE-CS03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a fila de if, um pedido e muitas respostas, abstract e override, '
                      'virtual, "é um" ou "sabe", a interface como contrato, os três sinais novos do diagrama, 9 figuras e diagramas e '
                      '2 telas do Visual Studio, capturadas em 25/12/2026',
            'MAT-03': '54 slides em sequência didática (abertura de cada atividade), com notas; as respostas dos pares da AT04 e o código da '
                      'AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a009.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = desafio da SA2, em dupla), o semáforo da aula e da dupla, as cartas da AT02 '
                      '(1 página por grupo), as placas da AT04 (1 página por dupla) e o roteiro da atividade não presencial BE-NP1b, de 5 h',
            'MAT-05': '6 projetos para o aluno, os três blocos de texto da AT05 e 2 arquivos do draw.io; 67 programas testados com o .NET 10 '
                      'em 25/12/2026: 39 compilam e 28 não compilam de propósito; o roteiro de Git com duas pessoas foi executado; gerados '
                      'por _fontes/codigo_be_a009.py e _fontes/drawio_be_a009.py',
            'MAT-06': 'Critérios e instrumentos: a leitura da AT01, a lista de verificação V1 a V8, os casos de dúvida, a ficha de '
                      'observação da dupla (BE-CS03, sem nível), a lista N1 a N6 da BE-NP1b e o registro vazio',
            'MAT-07': 'Gabarito com as respostas, as telas reais dos cartões X e Y, os testes T1 a T4, o diagrama versão 4, a solução da '
                      'AT06, um exemplo da BE-NP1b, os erros testados e as perguntas que podem surgir',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com a dinâmica das cartas, as placas, a rota da '
                      'AT05, o plano B sem internet ou sem conta e a tabela de problemas comuns. O atalho Ctrl + R, Ctrl + R num método '
                      'precisa ser conferido no laboratório (PEN-05), e os tempos da AT05 são estimativas',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_009.pdf`, as cartas da AT02 (um jogo por grupo), as '
                        'placas da AT04 (um par por dupla), `Atividades/Roteiro_BE-NP1b.pdf` (no fechamento), `Material_Teorico.pdf` '
                        '(depois da AT02), a pasta `Codigo_Fonte`, a pasta `Atividades/drawio`, `Apresentacao.pdf` (só os slides, depois '
                        'da aula) e `Referencias.md`. O ponto de partida da Aula 8 é entregue só à dupla que está sem o projeto. São do '
                        'docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    10: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 25), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 25), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 26), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (a consulta que entra pela '
                        'repetição, os gestos antes dos nomes em inglês, o jogo com pontos e sem nota, a seta com o nome inteiro, uma '
                        'regra para o ToList e uma para o var, o tipo anônimo pelo mural, a classe aninhada só como leitura, as cinco '
                        'ordens novas prontas, o monte sem nome de propósito, os papéis invertidos, o diagrama sem mudança e nenhum '
                        'critério da SA2 fechado na aula)')],
        'atividades': [
            (1, 'Atividade de fixação', 'AT01 — Três perguntas, três foreach: dizer o que cada bloco pergunta e o que se repete (papel e Visual Studio)',
             ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — O jogo das cartas do campeonato: separar, pôr em fila, contar, somar e fazer montes',
             ['BE-CT01']),
            (3, 'Atividade prática guiada', 'AT03 — As perguntas do campeonato: Where, Count, Sum e OrderByDescending',
             ['BE-CT01', 'BE-CT03']),
            (4, 'Atividade prática guiada', 'AT04 — Montes, mural e súmula: GroupBy, tipo anônimo e classe aninhada',
             ['BE-CT01', 'BE-CT03']),
            (5, 'Desafio profissional', 'AT05 — Os cartões do supervisor: cinco perguntas sobre a lista de ordens e uma de outra dupla, em dupla',
             ['BE-CT01', 'BE-CT03', 'BE-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A biblioteca de jogos: escolher sozinho a consulta para cada pergunta',
             ['BE-CT01', 'BE-CT03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com o código para completar',
             ['BE-CT01', 'BE-CT03', 'BE-CS03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a leitura da seta, a lista nova, contar, somar, pôr em fila, fazer '
                      'montes, o tipo anônimo, a classe aninhada, qual foreach sai e qual fica, 7 figuras e 2 telas do Visual Studio, '
                      'capturadas em 25/12/2026',
            'MAT-03': '52 slides em sequência didática (abertura de cada atividade), com notas; as respostas do jogo das cartas e o código '
                      'da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a010.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT05 = desafio da SA2, em dupla), o semáforo da aula e da dupla, as 12 cartas da AT02 '
                      '(1 página por grupo) e os cartões do supervisor da AT05 (1 página por dupla)',
            'MAT-05': '5 projetos para o aluno e o bloco de texto da AT05; 60 programas testados com o .NET 10 em 25/12/2026: 43 compilam e '
                      '17 não compilam de propósito; o roteiro de Git com duas pessoas foi executado; gerados por _fontes/codigo_be_a010.py',
            'MAT-06': 'Critérios e instrumentos: a leitura da AT01, o jogo das cartas, a lista de verificação V1 a V8 com os cartões de '
                      'pergunta e resposta, os casos de dúvida, a ficha de observação da dupla (BE-CS03, sem nível) e o registro vazio',
            'MAT-07': 'Gabarito com as respostas, as telas reais dos cartões X e Y, o teste T1, o cartão extra, a solução da AT06, os erros '
                      'testados e as perguntas que podem surgir',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o jogo das cartas, a rota da AT05, o plano B '
                      'sem internet ou sem conta e a tabela de problemas comuns. O texto que aparece com o mouse em cima do var precisa ser '
                      'conferido no laboratório (PEN-05), e os tempos da AT05 são estimativas',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_010.pdf`, as cartas da AT02 (um jogo por grupo), os '
                        'cartões da AT05 (uma folha por dupla), `Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, '
                        '`Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 9 é entregue só à '
                        'dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem '
                        'respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham '
                        'o material do aluno.',
    },
    11: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 26), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 26), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 26), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (a devolutiva da BE-NP1b como '
                        'retomada, seis arquivos no papel, o jogo salvo como treino, o arquivo na pasta do projeto, o try e o catch '
                        'escritos pela primeira vez, o programa que apaga os dados de propósito, uma regra para o dia todo, a ficha no '
                        'lugar da ordem, metade da ArquivoDeOrdens pronta, uma pergunta só no fim do turno, os papéis invertidos, o '
                        'diagrama sem mudança e nenhum critério da SA2 fechado na aula)')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — Devolutiva da BE-NP1b: ler o projeto de outra pessoa e contar o que entendeu',
             ['BE-CT01', 'BE-CT03']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — O jogo do fiscal de JSON: achar a regra quebrada em seis arquivos (papel e Visual Studio)',
             ['BE-CT01']),
            (3, 'Atividade prática guiada', 'AT03 — O jogo que lembra: gravar uma lista de objetos em JSON e carregar de volta',
             ['BE-CT01', 'BE-CT03']),
            (4, 'Atividade prática guiada', 'AT04 — O save estragado: tratar o arquivo com erro e descobrir o que volta dele',
             ['BE-CT01', 'BE-CT03']),
            (5, 'Desafio profissional', 'AT05 — A oficina não esquece: guardar e recuperar as ordens, em dupla',
             ['BE-CT01', 'BE-CT03', 'BE-CS03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — A tabela que veio de outro programa: criar a classe que combina com um JSON pronto',
             ['BE-CT01', 'BE-CT03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT05 com o código para completar',
             ['BE-CT01', 'BE-CT03', 'BE-CS03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com as regras do JSON, onde o arquivo mora, gravar e carregar, o que volta '
                      'do arquivo, o arquivo com erro, a ficha e a classe que cuida do arquivo, 7 figuras e 3 telas do Visual Studio, '
                      'capturadas em 26/12/2026',
            'MAT-03': '52 slides em sequência didática (abertura de cada atividade), com notas; as respostas do fiscal de JSON e o código '
                      'da AT05 ficam só nas anotações e no gabarito; Apresentacao.pdf para os alunos; gerado por '
                      '_fontes/slides_be_a011.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT01 = devolutiva da BE-NP1b; AT05 = desafio da SA2, em dupla) e o semáforo da aula e da dupla',
            'MAT-05': '5 projetos para o aluno e a pasta AT05_Arquivos, com duas classes; 45 programas testados com o .NET 10 em 26/12/2026: '
                      '38 compilam e 7 não compilam de propósito; o roteiro de Git com duas pessoas foi executado; gerados por '
                      '_fontes/codigo_be_a011.py',
            'MAT-06': 'Critérios e instrumentos: a lista N1 a N6 da BE-NP1b, a tabela do fiscal, a lista de verificação V1 a V8, os casos de '
                      'dúvida, a ficha de observação da dupla (BE-CS03, sem nível) e o registro vazio',
            'MAT-07': 'Gabarito com as respostas, as telas reais dos cartões X e Y, os testes T1 a T4, a solução da AT06, os erros testados e '
                      'as perguntas que podem surgir',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com a leitura do projeto do colega, a rota da AT05, '
                      'o plano B sem internet ou sem conta e a tabela de problemas comuns. O aviso do Visual Studio quando o arquivo aberto '
                      'muda precisa ser conferido no laboratório (PEN-05), e os tempos da AT05 são estimativas',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_011.pdf`, `Material_Teorico.pdf` (depois da AT02), a pasta '
                        '`Codigo_Fonte`, `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 10 '
                        'é entregue só à dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações '
                        'trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                        'acompanham o material do aluno.',
    },
    12: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 26), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 26), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 26), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (produto da dupla e critério de '
                        'cada pessoa, dois cartões da mesma dificuldade, nomes escolhidos pela dupla, ensaio com o ninja, git status '
                        'como prova do CR01, ordem 111 escrita à mão, peças prontas no diagrama, consulta livre ao próprio material, '
                        'apresentação sem nota, avaliação por pares lida só pelo docente, recuperação por critério com outro tema e '
                        'README para quem não tem critério aberto)')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — Jogo: quantos arquivos mudam? (cinco novidades no projeto do time)',
             ['BE-CT01']),
            (2, 'Desafio profissional', 'AT02 — Prova prática da SA2, em dupla: o equipamento surpresa, a ordem 111, o diagrama versão 5 e '
             'a explicação individual', ['BE-CT01', 'BE-CT02', 'BE-CT03', 'BE-CS03']),
            (3, 'Atividade em dupla ou equipe', 'AT03 — Dois minutos de oficina: apresentar o resultado e contar uma divergência',
             ['BE-CS03']),
            (4, 'Atividade individual', 'AT04 — O meu roteiro de recuperação: os critérios em aberto das SAs 1 e 2, com outro tema',
             ['BE-CT01', 'BE-CT02', 'BE-CT03']),
            (5, 'Atividade individual', 'AT05 — A vitrine do projeto: o README da oficina, com o diagrama', ['BE-CT03']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — O painel da oficina: outro programa que lê o ordens.json',
             ['BE-CT01', 'BE-CT03']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Roteiro da AT02 com o código para completar',
             ['BE-CT01', 'BE-CT02', 'BE-CT03', 'BE-CS03']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o tipo novo que não muda o resto, o git status curto, os sinais do '
                      'diagrama, o dado escrito à mão, ouvir e discordar com respeito, a rubrica de código limpo da SA2, a apresentação em '
                      'dois minutos, o README, o semestre em doze aulas e a recuperação, com 6 figuras',
            'MAT-03': '49 slides em sequência didática (abertura de cada atividade), com notas; a correção da prova está nos slides 37 a 44; '
                      'Apresentacao.pdf para os alunos, depois da aula; gerado por _fontes/slides_be_a012.js, com a base comum '
                      'slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (AT02 = prova prática da SA2, em quatro partes e em folhas próprias), a folha de '
                      'autoavaliação com a avaliação por pares e o arquivo com as peças do diagrama (AT02_Pecas_v5.drawio)',
            'MAT-05': '1 exemplo, 1 ponto de partida e o modelo do README; 40 programas testados com o .NET 10 em 26/12/2026: 37 compilam e '
                      '3 não compilam de propósito; o roteiro de Git com duas pessoas foi executado; gerados por _fontes/codigo_be_a012.py. '
                      'Os diagramas saem do mesmo código, por _fontes/drawio_be_a012.py',
            'MAT-06': 'Critérios e instrumentos da SA2 (cartões X e Y, lista de verificação, casos de dúvida, rubricas do CR04 e do CR05 com '
                      '4 níveis, ficha da apresentação, registro vazio por pessoa), os cartões da prova em .pdf, o conferidor opcional '
                      'Conferir_SA2.ps1, o roteiro individual de recuperação e a recuperação da SA2 (clube do bairro), em .md e .pdf, com os '
                      'projetos de partida',
            'MAT-07': 'Gabarito com as respostas das atividades, as telas reais dos cartões X e Y, os testes T1 a T3, os erros testados, as '
                      'soluções do painel e das cinco partes da recuperação e os três diagramas prontos',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com a demonstração do ninja, a rota da prova em '
                      'dupla, a condução da recuperação com cada um num ponto diferente, o uso do conferidor e a tabela de problemas comuns. '
                      'Os tempos da prova são estimativas; o conferidor precisa ser testado no laboratório (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_012.pdf` (páginas 1 a 3 no começo; a prova, páginas 4 a 9, '
                        'só na hora dela; páginas 10 a 14 e 18 depois), `Atividades/drawio/AT02_Pecas_v5.drawio`, '
                        '`Atividades/Autoavaliacao_SA2.pdf`, `Codigo_Fonte/AT05_Modelo_README`, `Material_Teorico.pdf` e '
                        '`Codigo_Fonte/Exemplo_ChegouONinja` (depois da AT01, porque trazem a resposta do jogo), '
                        '`Codigo_Fonte/AT06_PainelDaOficina` (depois da prova, porque traz a ordem 111 de um cartão), `Apresentacao.pdf` (só os '
                        'slides, depois da aula) e `Referencias.md`. Os cartões da prova são entregues em papel, só na E3. Quem recupera '
                        'recebe só as partes marcadas de `Avaliacao/Recuperacao_SA2` ou da loja de jogos (Aula 6). São do docente: '
                        '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), o restante de `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    13: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 26), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 26), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 26), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (ninguém digita C# no dia, a lanchonete antes da '
                        'tela, servidor pronto com a janela que mostra cada pedido, o mesmo mapa no começo e no fim, diagnóstica contada por '
                        'questão, as ordens da dupla no site, linha do tempo com a turma em pé, duplas novas formadas pelo docente, regra '
                        'dos três para a autonomia, pergunta escrita antes da pesquisa e o docente sem dizer o framework preferido)')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — O mapa do pedido: o palpite no começo da aula e o mapa completo no fim', ['BE-CT04']),
            (2, 'Atividade individual', 'AT02 — O que ficou do primeiro semestre: seis questões diagnósticas, sem nota', ['BE-CT01']),
            (3, 'Atividade em dupla ou equipe', 'AT03 — Na lanchonete: cinco rodadas com cliente, garçom, cozinha e observador',
             ['BE-CT04']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O site do campeonato por dentro: contar pedidos, ler o F12 e fazer quatro '
             'experiências', ['BE-CT04', 'BE-CS04']),
            (5, 'Atividade em dupla ou equipe', 'AT05 — A oficina no navegador: o trabalho do navegador e o do servidor',
             ['BE-CT04', 'BE-CS04']),
            (6, 'Desafio profissional', 'AT06 — A pergunta da pesquisa: fatos, critérios, pergunta e fontes (abre o parecer da SA3)',
             ['BE-CS04']),
            (7, 'Atividade complementar (alunos avançados)', 'AT07 — A resposta por escrito: o mesmo pedido, feito com o curl', ['BE-CT04']),
            (8, 'Atividade de apoio (alunos com dificuldades)', 'AT08 — A AT04 com pistas: respostas para escolher', ['BE-CT04']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a lanchonete e a web, o caminho de um pedido, o endereço por partes, '
                      'o HTTP, o F12, o 404 e o servidor desligado, a cópia e a verdade, o ambiente de desenvolvimento web, o histórico em seis '
                      'momentos, a pergunta de pesquisa e a autonomia, com 11 imagens, entre figuras e telas reais',
            'MAT-03': '53 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a013.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT08 em .md e .pdf (a AT01 tem uma parte no começo e outra no fim da aula) e o kit da lanchonete em .pdf, '
                      'com 3 folhas por grupo',
            'MAT-05': '2 servidores prontos em C# (site do campeonato e oficina na web), que mostram na janela cada pedido recebido; '
                      'compilados, executados e testados com o .NET 10 em 26/12/2026 por _fontes/codigo_be_a013.py; as telas do navegador '
                      'saem dos servidores ligados, por _fontes/capturas_be_a013.py',
            'MAT-06': 'Critérios e instrumentos: diagnóstica do 1º semestre com contagem por questão, formação das duplas novas, listas de '
                      'verificação do mapa e da pergunta, ficha de observação da autonomia sem nível e registro vazio; modelo em branco da '
                      'devolutiva individual da SA2, em .md e .pdf',
            'MAT-07': 'Gabarito com as respostas das oito atividades, da linha do tempo e do Material Teórico, com as telas reais dos dois '
                      'servidores e do curl',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o assunto em uma página, o F12 explicado com '
                      'telas reais, a condução da lanchonete e da linha do tempo, a tabela de problemas comuns e o plano B; cartões da linha do '
                      'tempo em .pdf. Falta conferir no laboratório se o navegador abre sozinho e se o F12 está liberado (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_013.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_da_Lanchonete_AT03.pdf`, as pastas `Codigo_Fonte/AT04_SiteDoCampeonato` e '
                        '`Codigo_Fonte/AT05_OficinaNaWeb`, `Material_Teorico.pdf` (depois da AT03, porque traz as respostas dela), '
                        '`Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. A devolutiva da SA2 é entregue preenchida, só à '
                        'própria pessoa. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), o restante '
                        'de `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material '
                        'do aluno.',
    },
    14: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 27), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 27), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 27), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (pedidos num arquivo .http em vez da '
                        'coleção do Postman, ninguém cria conta, a secretaria de papel antes do Postman, PATCH antes de PUT, PUT que esvazia '
                        'o que não veio, erros em português, fichas na memória, o caminho ao lado da query e do corpo, palpite antes do '
                        'envio, quatro critérios fixos na BE-NP2a, ASP.NET Core para todos, assistente de inteligência artificial não é '
                        'fonte e o pedido repetido na atividade complementar)')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — Aquecimento, do objeto ao JSON: os dados de cada objeto, a ficha escrita à mão e dois erros',
             ['BE-CT01']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — A secretaria do campeonato: oito cartões, três papéis e os seis tipos de pedido',
             ['BE-CT04', 'BE-CT06']),
            (3, 'Atividade prática guiada', 'AT03 — Ver, no Postman: a lista, uma ficha, os filtros e a diferença entre 404 e lista vazia',
             ['BE-CT04', 'BE-CS04']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Criar, trocar e apagar: o corpo do pedido, PATCH e PUT, DELETE duas vezes e OPTIONS',
             ['BE-CT04', 'BE-CT06']),
            (5, 'Desafio profissional', 'AT05 — Dia de transferência: um pedido de cada método, guardado num arquivo .http do projeto',
             ['BE-CT04', 'BE-CT06', 'BE-CS04']),
            (6, 'Atividade individual', 'AT06 — Entrada, processamento e saída: três pedidos planejados no papel', ['BE-CT06']),
            (7, 'Atividade complementar (alunos avançados)', 'AT07 — E se eu mandar duas vezes? Quais pedidos podem ser repetidos',
             ['BE-CT04']),
            (8, 'Atividade de apoio (alunos com dificuldades)', 'AT08 — A AT04 com pistas: respostas para escolher', ['BE-CT04', 'BE-CT06']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com a secretaria e a API, os seis métodos, o Postman sem conta, o dado no '
                      'caminho, na query e no corpo, PATCH e PUT, os erros que a API explica, entrada, processamento e saída, o arquivo '
                      '.http, o pedido repetido e o que é um framework, com figuras e telas reais capturadas em 27/12/2026',
            'MAT-03': '49 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a014.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT08 em .md e .pdf, o kit da secretaria em .pdf, com 3 folhas por grupo, e o roteiro da atividade não '
                      'presencial BE-NP2a, de 5 h, com três fichas de coleta',
            'MAT-05': '1 API pronta em C# (as fichas do campeonato, na memória), com página da artilharia, janela que mostra cada pedido, '
                      'erros explicados em português e o arquivo Pedidos.http; compilada, executada e testada com o .NET 10 em 27/12/2026 por '
                      '_fontes/codigo_be_a014.py; os pedidos também foram enviados pelo Postman 12.42.3, sem conta, por '
                      '_fontes/capturas_be_a014.py',
            'MAT-06': 'Critérios e instrumentos: a lista C1 a C5 do arquivo de pedidos, a lista T1 a T4 da folha individual, os casos de '
                      'dúvida, seis pedidos para a recuperação, a ficha de observação da autonomia (segunda, sem nível) e o registro vazio',
            'MAT-07': 'Gabarito com as respostas das oito atividades e do Material Teórico, as mensagens de erro da API, o arquivo '
                      'Pedidos_exemplo.http completo e o que as páginas oficiais dos cinco frameworks diziam em 27/12/2026 (BE-NP2a)',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o assunto em uma página, o Postman explicado com '
                      'telas reais e as armadilhas encontradas no teste, a condução da secretaria e da pesquisa, a tabela de problemas comuns '
                      'e o plano B sem o Postman. Falta conferir no laboratório se o Postman abre sem conta e o clique em Enviar solicitação '
                      'no Visual Studio (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_014.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_da_Secretaria_AT02.pdf`, a pasta `Codigo_Fonte/AT03_ApiDoCampeonato`, '
                        '`Material_Teorico.pdf` (depois da AT02, porque traz as respostas dela), `Atividades/Roteiro_BE-NP2a.pdf` (na E7), '
                        '`Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, '
                        '`Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos '
                        '(`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    15: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 27), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 27), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 27), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (uma regra no lugar de uma lista, o '
                        'jogo antes do computador, o quadro de consulta que cresce durante o dia, erros provocados pela turma, o erro 500 '
                        'que não conta o motivo para quem pediu, os pedidos 9 e 10 no navegador, etiqueta como nome do dia para cabeçalho, '
                        'crachá de mentira, o 403 só no material teórico e na AT07, Insomnia sem conta e jogo sem nota)')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — De quem é a vez? Cinco respostas de um balcão e os sete códigos da Aula 14', ['BE-CT04']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Jogo dos códigos: dezesseis cartas, a regra do primeiro número e a final em dez rodadas',
             ['BE-CT04']),
            (3, 'Atividade prática guiada', 'AT03 — Provocar cada família: oito pedidos no Insomnia e dois endereços no navegador',
             ['BE-CT04', 'BE-CS04']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — Mude uma etiqueta: idioma, formato, crachá e o corpo certo com a etiqueta errada',
             ['BE-CT04', 'BE-CS04']),
            (5, 'Atividade em dupla ou equipe', 'AT05 — Que tipo é este arquivo? Seis arquivos e o Content-Type de cada um', ['BE-CT04']),
            (6, 'Atividade individual', 'AT06 — Meu quadro de consulta: código, significado e quem precisa agir', ['BE-CT04']),
            (7, 'Atividade complementar (alunos avançados)', 'AT07 — Conserte o servidor: achar a linha do erro 500 e tratar a lista vazia',
             ['BE-CT04', 'BE-CS04']),
            (8, 'Atividade de apoio (alunos com dificuldades)', 'AT08 — A AT03 com pistas: respostas para escolher', ['BE-CT04']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com as cinco famílias de código, os erros do pedido e do servidor, o '
                      'Insomnia sem conta, os cabeçalhos, Accept e Content-Type, os tipos de mídia, o crachá e como investigar um erro, com '
                      'figuras e telas reais capturadas em 27/12/2026',
            'MAT-03': '55 slides em sequência didática (abertura de cada atividade e um slide por rodada da final do jogo), com notas; '
                      'Apresentacao.pdf para os alunos, depois da aula; gerado por _fontes/slides_be_a015.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT08 em .md e .pdf, o kit do jogo dos códigos em .pdf, com 3 folhas por grupo, e o quadro de consulta em .pdf, '
                      'com 1 folha por pessoa',
            'MAT-05': '1 portal pronto em C# (a API da Aula 14 com páginas, ao vivo, arquivos, uma área com crachá e um erro 500 de '
                      'propósito), com janela que mostra cada pedido; compilado, executado e testado com o .NET 10 em 27/12/2026 por '
                      '_fontes/codigo_be_a015.py; os pedidos também foram enviados pelo Insomnia 13.5.0, sem conta, e as páginas foram '
                      'abertas no Edge com o F12, por _fontes/capturas_be_a015.py',
            'MAT-06': 'Critérios e instrumentos: a lista Q1 a Q4 do quadro de consulta, as quatro situações da folha individual, os casos de '
                      'dúvida, seis situações para a recuperação, a leitura do jogo sem nota, a ficha de observação da autonomia (terceira, '
                      'sem nível) e o registro vazio',
            'MAT-07': 'Gabarito com as respostas das oito atividades, das dez rodadas do jogo e do Material Teórico, as cartas que geram '
                      'discussão, os erros comuns e o código consertado da AT07',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o assunto em uma página, o Insomnia e o F12 '
                      'explicados com telas reais e as armadilhas encontradas no teste, a condução do jogo, a tabela de problemas comuns e o '
                      'plano B com o Postman ou com o arquivo .http. Falta conferir no laboratório se o Insomnia abre sem conta (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_015.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_do_Jogo_dos_Codigos_AT02.pdf` (um por grupo), '
                        '`Atividades/Quadro_de_Consulta_AT06.pdf` (um por pessoa), a pasta `Codigo_Fonte/AT03_PortalDoCampeonato`, '
                        '`Material_Teorico.pdf` (depois do primeiro tempo da AT02, porque traz as respostas dela), `Apresentacao.pdf` (só os '
                        'slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações '
                        'trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não '
                        'acompanham o material do aluno.',
    },
    16: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 27), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 27), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 27), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (uma API com duas '
                        'portas, os cartões antes do computador, um link que apaga de verdade, o endereço escrito antes do teste, REST como '
                        'jeito de desenhar endereços, o XML pedido pelo Accept, a loja de jogos nas explicações, o material teórico no '
                        'intervalo, o SOAP só mostrado e as rotas da oficina na AT06)')],
        'atividades': [
            (1, 'Atividade individual', 'AT01 — O que este endereço faz? Seis endereços para adivinhar só pela leitura', ['BE-CT04']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Monte o pedido: oito missões com cartões e a regra dos cartões pretos', ['BE-CT04', 'BE-CT06']),
            (3, 'Atividade prática guiada', 'AT03 — Conserte os endereços: a tabela de rotas da API antiga para a nova, no Insomnia', ['BE-CT04', 'BE-CS04']),
            (4, 'Atividade em dupla ou equipe', 'AT04 — O mesmo time, em duas roupas: comparar JSON e XML', ['BE-CT04']),
            (5, 'Atividade em dupla ou equipe', 'AT05 — Conserte o XML: quatro fichas com um erro cada e uma ficha escrita do zero', ['BE-CT04', 'BE-CS04']),
            (6, 'Desafio profissional', 'AT06 — As rotas da oficina: corrigir quatro rotas, dizer o que entra e o que sai e escrever a ordem em XML',
             ['BE-CT04', 'BE-CT06']),
            (7, 'Atividade complementar (alunos avançados)', 'AT07 — A carta do serviço antigo: ler um pedido SOAP e comparar com o REST',
             ['BE-CT04', 'BE-CS04']),
            (8, 'Atividade de apoio (alunos com dificuldades)', 'AT08 — A AT03 com pistas: respostas para escolher', ['BE-CT04']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com web service, REST, as peças de um endereço, antes e depois, por que um '
                      'GET nunca apaga, JSON, as quatro regras do XML, os tipos de dados, quando usar cada formato e o SOAP só para reconhecer, '
                      'com exemplos de uma loja de jogos fictícia',
            'MAT-03': '48 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a016.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT08 em .md e .pdf e o kit Monte o Pedido em .pdf, com 3 folhas por grupo (tabuleiro, cartões e missões)',
            'MAT-05': '1 API pronta em C# com duas portas para o mesmo cadastro, a antiga (mal desenhada de propósito) e a nova (REST, em JSON e '
                      'em XML), quatro fichas XML com um erro cada e uma carta SOAP; compilada, executada e testada com o .NET 10 em 27/12/2026 '
                      'por _fontes/codigo_be_a016.py; os pedidos também foram enviados pelo Insomnia 13.5.0, sem conta, por '
                      '_fontes/capturas_be_a016.py',
            'MAT-06': 'Critérios e instrumentos: a lista R1 a R5 das rotas da oficina, os casos de dúvida, seis situações para a recuperação, a '
                      'ficha de observação da autonomia (quarta, sem nível) e o registro vazio',
            'MAT-07': 'Gabarito com as respostas das oito atividades e do Material Teórico, os erros comuns com a mensagem de cada um e as '
                      'quatro fichas consertadas',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o assunto em uma página, o Insomnia explicado com '
                      'telas reais e as armadilhas encontradas no teste, a condução do kit, a tabela de problemas comuns e o plano B com o '
                      'Postman ou com o arquivo .http. Falta conferir no laboratório se o Insomnia abre sem conta (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_016.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_Monte_o_Pedido_AT02.pdf` (um por grupo), a pasta `Codigo_Fonte/AT03_DuasPortas`, '
                        '`Material_Teorico.pdf` (no intervalo, depois da AT03, porque traz um modelo das respostas dela), `Apresentacao.pdf` '
                        '(só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as '
                        'anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) '
                        'não acompanham o material do aluno.',
    },
    17: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 27), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 27), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 27), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (modelo Vazio, HTTPS '
                        'desmarcado só no laboratório, solução e projeto na mesma pasta, o pacote Humanizer em português, a instalação pelo '
                        'Terminal, a regra do BE-SA3-CR02, a consulta livre ao próprio material na AT06, o voto provisório, o tema livre e o '
                        'Git só no computador, com o GitHub na Aula 19)')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — As três fichas na mesa: conferir as fontes da BE-NP2a, comparar três frameworks e dar '
             'um voto provisório', ['BE-CT08']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — Quem cuida disso? Doze cartões: o que já vem pronto e o que é com você', ['BE-CT08']),
            (3, 'Atividade prática guiada', 'AT03 — O primeiro servidor: conferir o ambiente, criar o projeto, ligar e criar um endereço',
             ['BE-CT05']),
            (4, 'Atividade prática guiada', 'AT04 — Os endereços do time: devolver uma lista em JSON e testar o que o framework faz sozinho',
             ['BE-CT05', 'BE-CT08']),
            (5, 'Atividade prática guiada', 'AT05 — A peça de fora: escolher, instalar e usar um pacote do NuGet', ['BE-CT05']),
            (6, 'Desafio profissional', 'AT06 — Do zero, sem ajuda: um projeto web novo, com dois endereços e um pacote',
             ['BE-CT05', 'BE-CS04']),
            (7, 'Atividade complementar (alunos avançados)', 'AT07 — Uma linha, e ele entrega arquivos: a página do time no próprio servidor',
             ['BE-CT05', 'BE-CS04']),
            (8, 'Atividade de apoio (alunos com dificuldades)', 'AT08 — Complete o servidor: a AT04 com linhas para escolher',
             ['BE-CT05', 'BE-CT08']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o que é um framework, o ambiente, o projeto criado passo a passo, as '
                      'quatro linhas, o caminho do pedido à resposta, o pacote e a dependência, biblioteca e framework e os erros comuns, com o '
                      'exemplo de um jogo de corrida fictício',
            'MAT-03': '53 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a017.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT08 em .md e .pdf e o kit Quem Cuida Disso? em .pdf, com 2 folhas por grupo (tabuleiro e doze cartões)',
            'MAT-05': 'O que não vale a pena digitar: a classe Jogador e a lista do elenco (AT04), a página do time com HTML, CSS, JavaScript e '
                      'escudo (AT07) e um projeto com linhas para escolher (AT08); compilado, executado e testado com o .NET 10 em 27/12/2026 '
                      'por _fontes/codigo_be_a017.py',
            'MAT-06': 'Critérios e instrumentos: a lista de verificação do ambiente V1 a V6 (BE-SA3-CR02), o que é e o que não é ajuda, os casos '
                      'de dúvida, a lista N1 a N6 da pesquisa, a recuperação testada, a ficha de observação da autonomia e o registro vazio',
            'MAT-07': 'Gabarito com as respostas das oito atividades e do Material Teórico, os erros comuns com a mensagem de cada um e seis '
                      'projetos ASP.NET Core prontos, um para cada momento',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o assunto em uma página, o Visual Studio e o '
                      'Terminal explicados com telas reais, a demonstração Quem chama quem?, a tabela de problemas comuns e o plano B sem '
                      'internet. Falta conferir no laboratório o modelo web, o NuGet e o idioma do Windows (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_017.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_Quem_Cuida_Disso_AT02.pdf` (um por grupo), a pasta `Codigo_Fonte/`, '
                        '`Material_Teorico.pdf` (no intervalo, depois da AT03, porque explica as quatro linhas), `Apresentacao.pdf` '
                        '(só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as '
                        'anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) '
                        'não acompanham o material do aluno.',
    },
    18: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 27), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 27), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 28), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (treino com o parecer da chuteira, '
                        'Word ou papel, a parte 5 individual, a correção até o fim do painel, a fala não avaliada, a ferramenta livre na '
                        'prova, quatro cartões e dois na recuperação, errar e corrigir sem perder o critério, a regra do BE-SA3-CR01 e o '
                        'curso com ASP.NET Core)')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — O parecer da chuteira: conferir um parecer com o catálogo, achar três defeitos e '
             'consertar duas razões', ['BE-CT08']),
            (2, 'Desafio profissional', 'AT02 — O parecer da Horizonte: comparar três frameworks e recomendar um, com fontes',
             ['BE-CT08', 'BE-CS04']),
            (3, 'Atividade em dupla ou equipe', 'AT03 — O painel: defender a escolha em um minuto e responder a um "E se..."', ['BE-CT08']),
            (4, 'Atividade individual', 'AT04 — A sala de esportes: prova prática com cinco pedidos HTTP e a explicação de cada um',
             ['BE-CT04', 'BE-CT06']),
            (5, 'Atividade de apoio (alunos com dificuldades)', 'AT05 — Recuperação: só o critério da SA3 que ficou aberto',
             ['BE-CT04', 'BE-CT05', 'BE-CT06', 'BE-CT08', 'BE-CS04']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — Por dentro do servidor da prova: achar as linhas e criar um endereço que '
             'soma', ['BE-CT04', 'BE-CT05', 'BE-CT06']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — O parecer com começos de frase, no lugar da folha em branco',
             ['BE-CT08']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com as seis partes de um parecer, fato, fonte e por isso, um parecer '
                      'inteiro sobre jogos, como comparar, como anotar uma página, o painel e a revisão de HTTP para a prova',
            'MAT-03': '44 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a018.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf, o kit do parecer da chuteira, o modelo de parecer em Word, a mesma folha em papel e a '
                      'autoavaliação da SA3',
            'MAT-05': 'A API pronta da prova (AT04_SalaDeEsportes), com página, comprovante automático e o arquivo Pedidos.http; compilada, '
                      'executada e testada com o .NET 10 em 27/12/2026 por _fontes/codigo_be_a018.py, com os seis cartões do começo ao fim',
            'MAT-06': 'Critérios BE-SA3-CR01 a CR05 com casos de dúvida, lista P1 a P8 do parecer, rubrica da autonomia, seis cartões e folha '
                      'da prova, conferidor de comprovantes, recuperação em cinco partes e devolutiva individual, com o registro vazio',
            'MAT-07': 'Gabarito das sete atividades e do Material Teórico, um parecer de exemplo em Word e PDF, os pedidos dos seis cartões e '
                      'o projeto da AT06 pronto',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com o servidor da prova e o conferidor explicados '
                      'com telas reais, os cartões do painel e o plano B (sem Word, sem fichas, sem Postman ou com poucos computadores). '
                      'Falta conferir os programas no laboratório (PEN-05)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_018.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_do_Parecer_da_Chuteira_AT01.pdf` (um por dupla), '
                        '`Atividades/Modelo_de_Parecer_AT02.docx` ou `Atividades/Folha_do_Parecer_AT02.pdf`, '
                        '`Atividades/Autoavaliacao_SA3.pdf`, a pasta `Codigo_Fonte/`, `Material_Teorico.pdf` (no começo da AT02), '
                        '`Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. Na hora da prova, o docente entrega o cartão e a '
                        '`Folha_da_Prova_AT04.pdf`; depois, a parte da recuperação que for o caso e a devolutiva. São do docente: '
                        '`Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), o resto de `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    19: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 28), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 28), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 28), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (controllers desde o primeiro dia, a '
                        'primeira metade sem computador, treino individual e projeto em dupla, /api e plural, endereço por extenso, HTTPS e '
                        'OpenAPI desmarcados, a lista provisória no controller, repositório privado por dupla, o quadro em QUADRO.md, o '
                        'projeto na pasta BE, a rubrica da autogestão e as duplas formadas pelo docente)')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — Cada um por si: escrever três pedidos sem combinar e comparar letra por letra',
             ['BE-CT06']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — A tabela de rotas da oficina: o que entra, o que a API faz e o que sai em cada rota',
             ['BE-CT06']),
            (3, 'Atividade em dupla ou equipe', 'AT03 — O quadro do projeto: doze cartões em ordem, com dono e com "pronto quando"',
             ['BE-CS01']),
            (4, 'Atividade prática guiada', 'AT04 — A primeira rota do campeonato: criar o projeto com controllers, a lista e o líder',
             ['BE-CT05', 'BE-CT12']),
            (5, 'Desafio profissional', 'AT05 — A API da oficina nasce: a rota dos equipamentos, o GitHub e a execução no segundo computador',
             ['BE-CT05', 'BE-CT06', 'BE-CT12', 'BE-CS01']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — As partidas: um segundo controller no projeto do campeonato',
             ['BE-CT06', 'BE-CT12']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Complete o controller: a AT04 com linhas para escolher',
             ['BE-CT05', 'BE-CT12']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o combinado antes do código, a tabela de rotas, o quadro do projeto, '
                      'criar um projeto de API, o controller por partes, os erros comuns e os papéis do projeto; exemplo de uma coleção de jogos',
            'MAT-03': '53 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a019.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (17 páginas), com o projeto em uma página, e o kit do quadro para recortar (12 cartões)',
            'MAT-05': 'A classe Time e as listas para copiar, os três papéis do projeto (README, ROTAS e QUADRO), o projeto da AT07 e a API de '
                      'jogos do Material Teórico; compilados e executados com o .NET 10 em 28/12/2026 por _fontes/codigo_be_a019.py',
            'MAT-06': 'Listas T1 a T5 (tabela de rotas) e G1 a G6 (primeira peça do portfólio), rubrica de autogestão do BE-SA4-CR08, '
                      'recuperação, semáforo e registro vazio; mais o Acompanhamento da SA4, para as Aulas 19 a 34',
            'MAT-07': 'Gabarito das sete atividades e do Material Teórico, com as mensagens de erro reais, e quatro projetos prontos',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com telas reais do Visual Studio 2026 e do Edge, e o '
                      'plano B (criar pelo Terminal, projeto pronto, sem internet ou sem conta no GitHub). Falta conferir o laboratório '
                      '(PEN-05) e as contas dos alunos (PEN-10)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_019.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_do_Quadro_AT03.pdf` (um por dupla), a pasta `Codigo_Fonte/`, '
                        '`Material_Teorico.pdf` (no intervalo), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do '
                        'docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    20: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 28), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 28), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 28), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (404 e lista vazia antes do código, o método montado em papel, treino individual e '
                        'projeto em dupla, um filtro só no método da lista, FirstOrDefault com o teste do null, o engano do 204 '
                        'provocado, 400 para o status errado, pedidos no arquivo .http, o revezamento, a conferência por outra dupla e '
                        'os dados das ordens prontos)')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — O álbum de figurinhas: pedir uma ou pedir algumas, 404 ou lista vazia',
             ['BE-CT06']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — O quebra-cabeça do método: seis tiras em ordem e o caminho de três pedidos',
             ['BE-CT06', 'BE-CT12']),
            (3, 'Atividade prática guiada', 'AT03 — Os jogadores do campeonato: a lista, a busca de um, o filtro e os pedidos no arquivo .http',
             ['BE-CT12']),
            (4, 'Desafio profissional', 'AT04 — As ordens da oficina: listar, buscar e filtrar, em revezamento, com a tabela de rotas',
             ['BE-CT06', 'BE-CT12', 'BE-CS01']),
            (5, 'Atividade em dupla ou equipe', 'AT05 — A outra dupla testa: oito pedidos pelo combinado, um bilhete e a correção',
             ['BE-CT06', 'BE-CT12']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — Só os tornos: filtro e busca nos equipamentos',
             ['BE-CT06', 'BE-CT12']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Complete o controller: a busca e o filtro com linhas para escolher',
             ['BE-CT12']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com uma ou algumas, o número no endereço, FirstOrDefault e null, o 404 '
                      'pelo método, o filtro, os códigos do dia, testar o certo e o errado e os erros comuns; exemplo de uma coleção de jogos',
            'MAT-03': '50 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a020.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (15 páginas) e o kit do método para recortar (nove tiras e o tabuleiro)',
            'MAT-05': 'Os jogadores e as ordens para copiar, o projeto do campeonato para quem não tem, o projeto da AT07 e a API de jogos do '
                      'Material Teórico; compilados e executados com o .NET 10 em 28/12/2026 por _fontes/codigo_be_a020.py',
            'MAT-06': 'Lista B1 a B6 (segunda peça do portfólio), casos de dúvida, fatos de autogestão do BE-SA4-CR08, recuperação, semáforo '
                      'e registro vazio',
            'MAT-07': 'Gabarito das sete atividades e do Material Teórico, com as mensagens de erro reais, e quatro projetos prontos',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com telas reais do Postman sem conta, e o plano B '
                      '(testar sem o Postman, projeto pronto, sem internet ou sem conta no GitHub). Falta conferir o laboratório (PEN-05) e '
                      'as contas dos alunos (PEN-10)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_020.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_do_Metodo_AT02.pdf` (um por dupla), a pasta `Codigo_Fonte/`, '
                        '`Material_Teorico.pdf` (no intervalo), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do '
                        'docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
    21: {
        'status': 'Aprovado', 'versao': 'v0.1', 'data': (2026, 12, 28), 'responsavel': 'Equipe (Claude)',
        'validacoes': [('v0.1', (2026, 12, 28), 'Aguardando validação', None, None),
                       ('v0.1', (2026, 12, 28), 'Aprovado', 'Docente responsável',
                        'Aprovado sem ajustes ("Aprovo a v0.1"), com as decisões da seção G do plano (quem sabe cada dado antes do código, '
                        '"formulário" como palavra da aula, o balcão de papel, a lista que esquece antes do static, a lista static '
                        'provisória, duas regras com mensagem para o operador, o dado a mais ignorado, a PRENSA-99 que entra de propósito, '
                        'o 201 com Created, o revezamento e os pedidos no arquivo .http)')],
        'atividades': [
            (1, 'Atividade em dupla ou equipe', 'AT01 — A tela do personagem: o que a pessoa escreve e o que o sistema decide',
             ['BE-CT06']),
            (2, 'Atividade em dupla ou equipe', 'AT02 — O balcão de inscrições: oito pedidos em papel, 201, 400 e 415',
             ['BE-CT06', 'BE-CT12']),
            (3, 'Atividade prática guiada', 'AT03 — A inscrição no campeonato: o formulário, o POST, a lista que esquece, a regra e os pedidos '
             'no arquivo .http',
             ['BE-CT12']),
            (4, 'Desafio profissional', 'AT04 — Abrir uma ordem: a rota POST da oficina, com validação, em revezamento',
             ['BE-CT06', 'BE-CT12', 'BE-CS01']),
            (5, 'Atividade em dupla ou equipe', 'AT05 — A outra dupla tenta enganar a API: oito pedidos, um bilhete e a correção',
             ['BE-CT06', 'BE-CT12']),
            (6, 'Atividade complementar (alunos avançados)', 'AT06 — Cadastrar uma máquina: outro POST, com a faixa do ano',
             ['BE-CT06', 'BE-CT12']),
            (7, 'Atividade de apoio (alunos com dificuldades)', 'AT07 — Complete o POST: o controller com linhas para escolher',
             ['BE-CT12']),
        ],
        'materiais': {
            'MAT-02': 'PDF para distribuição: Material_Teorico.pdf, com o formulário e a ficha, o método que cria, o 201 e o Location, a '
                      'lista static, a regra em cima do dado, o pedido com corpo, os códigos do dia e os erros comuns; exemplo de uma '
                      'coleção de jogos',
            'MAT-03': '46 slides em sequência didática (abertura de cada atividade), com notas; Apresentacao.pdf para os alunos, depois da '
                      'aula; gerado por _fontes/slides_be_a021.js, com a base comum slides_base.js',
            'MAT-04': 'AT01 a AT07 em .md e .pdf (18 páginas) e o kit do balcão para recortar (oito cartões, a conferência e o caderno)',
            'MAT-05': 'O projeto do campeonato para quem não tem, os pedidos da AT05, o projeto da AT07 e a API de jogos do Material '
                      'Teórico; compilados e executados com o .NET 10 em 28/12/2026 por _fontes/codigo_be_a021.py',
            'MAT-06': 'Lista C1 a C6 (terceira peça do portfólio), casos de dúvida, fatos de autogestão do BE-SA4-CR08, recuperação, '
                      'semáforo e registro vazio',
            'MAT-07': 'Gabarito das sete atividades e do Material Teórico, com as mensagens de erro reais, e quatro projetos prontos',
            'MAT-08': 'Guia do docente em formato de tutorial passo a passo (.md e .pdf), com telas reais do Postman sem conta, e o plano B '
                      '(testar sem o Postman, projeto pronto, sem internet ou sem conta no GitHub). Falta conferir o laboratório (PEN-05) e '
                      'as contas dos alunos (PEN-10)',
        },
        'nao_aplicavel': {},
        'distribuicao': '**Distribuição aos alunos:** `Atividades/Atividades_Aula_021.pdf` (as páginas de cada momento estão no Guia do '
                        'Docente, seção 3), `Atividades/Kit_do_Balcao_AT02.pdf` (um por grupo de quatro), a pasta `Codigo_Fonte/`, '
                        '`Material_Teorico.pdf` (no intervalo), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do '
                        'docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e '
                        '`Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.',
    },
}


def aulas_da(sa_id):
    return [a for a in AULAS if a[1] == sa_id]


def np_da(sa_id):
    return [n for n in NAO_PRESENCIAIS if n['sa'] == sa_id]


def horas(sa):
    """(presenciais, não presenciais) da SA."""
    return len(aulas_da(sa['id'])) * DURACAO_MIN / 60, sum(n['horas'] for n in np_da(sa['id']))


def capacidades(sa, tipo):
    """Capacidades da SA ('CT' ou 'CS'), na ordem da ementa, somadas a partir das aulas e das atividades não presenciais."""
    usadas = {c for a in aulas_da(sa['id']) for c in a[3]} | {c for n in np_da(sa['id']) for c in n['capacidades']}
    return sorted(c for c in usadas if f'-{tipo}' in c)


def conhecimentos(sa, ordem):
    usados = {k for a in aulas_da(sa['id']) for k in a[4]} | {k for n in np_da(sa['id']) for k in n['conhecimentos']}
    return [k for k in ordem if k in usados]


def conferir(ementa):
    """Confere horas, semestres, cobertura e critérios da proposta contra a ementa e o quadro oficiais."""
    from plano_oficial import QUADRO_3S, id_capacidade
    erros = []
    if [a[0] for a in AULAS] != list(range(1, len(AULAS) + 1)):
        erros.append('Numeração das aulas com falha')
    if HORAS_SEMESTRE != QUADRO_3S['BE']:
        erros.append(f"Horas por semestre diferentes do quadro do Plano: {QUADRO_3S['BE']}")
    for sem, (pres, np) in HORAS_SEMESTRE.items():
        ini, fim = AULAS_SEMESTRE[sem]
        if (fim - ini + 1) * DURACAO_MIN != pres * 60:
            erros.append(f'{sem}º semestre: aulas não somam {pres} h')
        if sum(n['horas'] for n in NAO_PRESENCIAIS if n['semestre'] == sem) != np:
            erros.append(f'{sem}º semestre: atividades não presenciais não somam {np} h')
        if any(s['semestre'] != sem for s in SAS if ini <= s['aulas'][0] <= fim or ini <= s['aulas'][1] <= fim):
            erros.append(f'SA atravessa o {sem}º semestre')
    if sum(sum(horas(s)) for s in SAS) != ementa['carga_horaria']:
        erros.append(f"Soma das SAs diferente de {ementa['carga_horaria']} h")
    prox = 1
    for s in SAS:
        if s['aulas'][0] != prox or [a[0] for a in aulas_da(s['id'])] != list(range(s['aulas'][0], s['aulas'][1] + 1)):
            erros.append(f"{s['id']}: intervalo de aulas não confere")
        prox = s['aulas'][1] + 1
        if s['np'] != [n['id'] for n in np_da(s['id'])] or any(n['semestre'] != s['semestre'] for n in np_da(s['id'])):
            erros.append(f"{s['id']}: atividades não presenciais não conferem")
        com_criterio = {c for _, cs, _ in s['criterios'] for c in cs}
        da_sa = set(capacidades(s, 'CT') + capacidades(s, 'CS'))
        for c in sorted(da_sa ^ com_criterio):
            erros.append(f"{s['id']}: {c} " + ('sem critério' if c in da_sa else 'tem critério, mas não está nas aulas'))
        ultima = set(aulas_da(s['id'])[-1][3])
        for c in sorted(da_sa - ultima):
            erros.append(f"{s['id']}: {c} não aparece na aula de entrega")
    of_cap = {id_capacidade('BE', c) for c in ementa['capacidades']}
    of_con = {c['codigo'] for c in ementa['conhecimentos']}
    us_cap = {c for a in AULAS for c in a[3]}
    us_con = {k for a in AULAS for k in a[4]}
    extra = {k for n in NAO_PRESENCIAIS for k in n['conhecimentos']} | us_con
    erros += [f'Capacidade inexistente: {c}' for c in sorted(us_cap - of_cap)]
    erros += [f'Capacidade sem aula: {c}' for c in sorted(of_cap - us_cap)]
    erros += [f'Conhecimento inexistente: {k}' for k in sorted(extra - of_con)]
    erros += [f'Conhecimento sem aula: {k}' for k in sorted(of_con - us_con)]
    if sum(PESOS_SA.values()) != 100:
        erros.append('Pesos das SAs não somam 100')
    return erros


if __name__ == '__main__':
    import plano_oficial
    e = conferir(plano_oficial.carregar_ementas()['BE'])
    print('Proposta de BE conferida: horas, semestres, capacidades, conhecimentos e critérios.' if not e else '\n'.join(e))
