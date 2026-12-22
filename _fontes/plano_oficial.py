# -*- coding: utf-8 -*-
"""Dados oficiais transcritos do Plano de Curso (SENAI-SP, 2023), com a página de cada informação.

As capacidades, os conhecimentos, os ambientes e as referências de cada UC vêm de
extracao/ementas.json (gerado por extrair_ementas.py a partir do PDF). Este módulo guarda o que está
fora da ementa: perfil profissional, quadros de organização curricular e itinerário.

PC = "PC CT DESENVOLVIMENTO DE SISTEMAS_2023_FINAL.PDF". A página citada é a impressa no rodapé, que
coincide com a página do PDF; a página 23 não tem número impresso (é a página 23 do PDF).
"""
import json
from pathlib import Path

PASTA = Path(__file__).resolve().parent
DOC_PC = 'Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023)'
DOC_MSEP = 'Metodologia SENAI de Educação Profissional (SENAI/DN, 2019)'

# Ordem e pastas definidas no briefing (seção 13); nomes, módulos e cargas do itinerário (PC p. 22).
UCS = [
    # sigla, ordem, nome oficial, módulo (PC p. 22), carga horária (PC p. 22), pasta
    ('LOG', 1, 'Lógica de Programação e Algoritmos', 'Módulo Básico', 75, '01_Logica_de_Programacao'),
    ('SO', 2, 'Sistemas Operacionais', 'Módulo Básico', 90, '02_Sistemas_Operacionais'),
    ('RED', 3, 'Arquitetura de Redes com IoT', 'Módulo Básico', 75, '03_Arquitetura_de_Redes'),
    ('REQ', 4, 'Levantamento de Requisitos', 'Módulo Básico', 60, '04_Levantamento_de_Requisitos'),
    ('BD', 5, 'Banco de Dados', 'Módulo Específico I', 75, '05_Banco_de_Dados'),
    ('MAR', 6, 'Linguagem de Marcação', 'Módulo Específico I', 75, '06_Linguagem_de_Marcacao'),
    ('BE', 7, 'Programação Back-End', 'Módulo Específico I', 225, '07_Programacao_Backend'),
    ('FE', 8, 'Programação Front-End', 'Módulo Específico I', 150, '08_Programacao_Frontend'),
    ('MOB', 9, 'Programação para Dispositivos Móveis', 'Módulo Específico I', 120, '09_Programacao_Mobile'),
    ('IOT', 10, 'Internet das Coisas (IoT)', 'Módulo Específico I', 75, '10_Internet_das_Coisas'),
    ('TST', 11, 'Teste de Software', 'Módulo Específico II', 45, '11_Teste_de_Software'),
    ('PRJ', 12, 'Projetos de Software', 'Módulo Específico II', 135, '12_Projetos_de_Software'),
]

MODULOS = [
    # código, nome, carga (PC p. 22 e p. 25), ordem, funções do perfil de origem (PC p. 25-26)
    ('MB', 'Módulo Básico', 300, 1, 'Módulo comum a outros cursos da área de informação e comunicação (PC p. 25)'),
    ('ME1', 'Módulo Específico I', 720, 2, 'Funções 1 e 3 do perfil profissional (PC p. 22 e p. 25)'),
    ('ME2', 'Módulo Específico II', 180, 3, 'Função 2 do perfil profissional (PC p. 26)'),
]
MODULO_COD = {'Módulo Básico': 'MB', 'Módulo Específico I': 'ME1', 'Módulo Específico II': 'ME2'}

CURSO = {
    'CodigoCurso': 'TDS-SENAISP-2023',
    'Nome': 'Técnico em Desenvolvimento de Sistemas',
    'Eixo': 'Informação e Comunicação',
    'Area': 'Tecnologia da Informação',
    'Segmento': 'Desenvolvimento de Softwares',
    'NivelQualificacao': 3,
    'CBO': '3171 (ocupação 3171-10 Desenvolvedor de Sistemas de Tecnologia da Informação)',
    'CargaHorariaTotal': 1200,
    'Objetivo': ('Habilitar profissionais para desenvolver, testar e implantar sistemas computacionais, atendendo '
                 'normas e padrão de qualidade, usabilidade, integridade e segurança da informação.'),
    'CompetenciaGeral': ('Desenvolver, testar e implantar sistemas computacionais, atendendo normas e padrão de '
                         'qualidade, usabilidade, integridade e segurança da informação.'),
    'RequisitoAcesso': ('Estar cursando o ensino médio a partir da 2ª série ou ter concluído o ensino médio.'),
    'Turma': 'Mínimo de 16 e máximo de 40 alunos em cursos presenciais.',
    'Fonte': 'PC p. 4 (carga e duração), p. 12 (objetivo e requisitos), p. 13 (perfil), p. 64 (turmas)',
}

# Perfil profissional de conclusão: funções, subfunções e padrões de desempenho (PC p. 13 a 17).
FUNCOES = [
    ('F1', 'Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, '
           'integridade e segurança.', 13),
    ('F2', 'Testar sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, '
           'integridade e segurança.', 13),
    ('F3', 'Implantar sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, '
           'integridade e segurança.', 13),
]
SUBFUNCOES = [
    # código, função, texto, página, [(código do padrão, texto, página)]
    ('1.1', 'F1', 'Realizar interação com banco de dados', 14, [
        ('1.1.1', 'Utilizando linguagem de definição e manipulação de dados de acordo com as especificações técnicas', 14),
        ('1.1.2', 'Seguindo procedimentos de preparação de ambiente (SGBD)', 14),
        ('1.1.3', 'Seguindo procedimento de modelagem de dados de acordo com a necessidade do negócio', 14),
        ('1.1.4', 'Seguindo procedimentos de normalização e padronização de dados', 14),
        ('1.1.5', 'Considerando características e funcionalidades do banco de dados', 14)]),
    ('1.2', 'F1', 'Codificar programas', 14, [
        ('1.2.1', 'Utilizando linguagens de programação', 14),
        ('1.2.2', 'Aplicando testes unitários de acordo com as especificações técnicas', 14),
        ('1.2.3', 'Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, '
                  'documentação de sistemas, versionamento, repositório, rastreabilidade)', 14),
        ('1.2.4', 'Seguindo procedimentos de preparação de ambiente (IDE), em conformidade com as especificações técnicas', 14),
        ('1.2.5', 'Considerando arquitetura de sistemas em conformidade com requisitos de qualidade, integridade, '
                  'usabilidade e segurança da informação', 14),
        ('1.2.6', 'Considerando as especificidades do ambiente', 14)]),
    ('1.3', 'F1', 'Programar sistemas computacionais com tecnologia IOT', 15, [
        ('1.3.1', 'Considerando especificações técnicas da tecnologia IOT para coleta de dados em plantas industriais', 15),
        ('1.3.2', 'Considerando especificações técnicas da tecnologia IOT para sensoriamento e parametrização de robôs', 15),
        ('1.3.3', 'Considerando especificações técnicas da tecnologia IOT para integração de dispositivos de comunicação de dados', 15)]),
    ('1.4', 'F1', 'Modelar sistemas', 15, [
        ('1.4.1', 'Considerando especificações técnicas da linguagem de modelagem unificada na modelagem de sistemas', 15),
        ('1.4.2', 'Considerando requisitos funcionais e não funcionais na modelagem de sistemas', 15),
        ('1.4.3', 'Considerando necessidades de conectividade e interoperabilidade na modelagem de sistemas', 15),
        ('1.4.4', 'Considerando a necessidade do cliente mediante ao preenchimento do brifieng [sic]', 15)]),
    ('1.5', 'F1', 'Manter sistemas computacionais', 15, [
        ('1.5.1', 'Adotando métodos e processos de manutenção e atualização do sistema de acordo com as falhas documentadas', 15),
        ('1.5.2', 'Considerando as demandas de manutenção (tipo, procedimento, registro)', 15),
        ('1.5.3', 'Seguindo procedimentos de prestação de suporte técnico de acordo com as especificações técnicas '
                  '(documentação e classificação de falhas)', 15)]),
    ('2.1', 'F2', 'Elaborar cenários de testes', 16, [
        ('2.1.1', 'Considerando métodos, normas e procedimentos', 16),
        ('2.1.2', 'Criando plano de execução de teste (roteiro, modelo/tipo e funcionalidade, ferramenta)', 16),
        ('2.1.3', 'Considerando planejamento de testes automatizados', 16)]),
    ('2.2', 'F2', 'Executar plano de testes', 16, [
        ('2.2.1', 'Considerando métodos, normas e procedimentos de teste para correção e implementação', 16),
        ('2.2.2', 'Considerando plano de execução de teste (roteiro, modelo/tipo e funcionalidade, ferramenta)', 16),
        ('2.2.3', 'Documentando testes em conformidade com as especificações técnicas', 16),
        ('2.2.4', 'Preparando o ambiente de teste para a execução.', 16)]),
    ('3.1', 'F3', 'Validar a implantação de sistemas computacionais', 16, [
        ('3.1.1', 'Considerando as especificações do sistema (ambiente de produção)', 16),
        ('3.1.2', 'Estabelecendo configuração e parametrização e monitoramento do sistema de acordo com as especificações do sistema', 16),
        ('3.1.3', 'Seguindo procedimentos de implantação (compatibilidade, instalação, migração de dados)', 16),
        ('3.1.4', 'Documentando procedimento técnico de implantação', 17),
        ('3.1.5', 'Seguindo procedimentos de treinamento ao cliente/usuário', 17),
        ('3.1.6', 'Considerando plano de implantação do sistema (cronograma de instalação e operação)', 17),
        ('3.1.7', 'Utilizando ferramentas de CI/CD', 17)]),
    ('3.2', 'F3', 'Treinar usuários no sistema', 17, [
        ('3.2.1', 'Considerando características do público-alvo', 17),
        ('3.2.2', 'Observando as especificidades do UI e UX', 17),
        ('3.2.3', 'Produzindo a documentação do treinamento (manual, cronograma)', 17),
        ('3.2.4', 'Monitorando uso do sistema por parte do usuário', 17)]),
]

# Competências socioemocionais do perfil (PC p. 21).
SOCIOEMOCIONAIS_PERFIL = ['Demonstrar autogestão', 'Demonstrar pensamento analítico', 'Demonstrar inteligência emocional',
                          'Demonstrar autonomia', 'Demonstrar resiliência emocional', 'Trabalhar em equipe',
                          'Demonstrar criatividade e inovação']

# Relação proposta (NÃO explícita no Plano) entre UC e subfunções do perfil. O Plano só relaciona módulos a
# funções (p. 25-26). A relação abaixo é inferência da equipe, a partir das capacidades de cada UC, e precisa
# ser validada pela coordenação. Formato: sigla -> [(subfunção, justificativa)].
UC_SUBFUNCAO_PROPOSTA = {
    'LOG': [('1.2', 'Capacidades 9, 11, 13 e 14: lógica, código limpo, IDE e versionamento (padrões 1.2.1, 1.2.3, 1.2.4)')],
    'SO': [('1.2', 'Preparação e configuração do ambiente (padrão 1.2.6)'),
           ('3.1', 'Configuração e segurança do ambiente de produção (padrões 3.1.1 e 3.1.2)')],
    'RED': [('1.3', 'Capacidade 4: arquitetura de hardware em IoT'),
            ('1.4', 'Conectividade e interoperabilidade (padrão 1.4.3)')],
    'REQ': [('1.4', 'Requisitos funcionais e não funcionais e briefing (padrões 1.4.2 e 1.4.4)')],
    'BD': [('1.1', 'Todas as capacidades técnicas da UC (padrões 1.1.1 a 1.1.5)')],
    'MAR': [('1.2', 'Codificação de páginas web (padrão 1.2.1)'),
            ('3.2', 'Leiautes e ferramentas gráficas de interface (padrão 3.2.2)')],
    'BE': [('1.2', 'POO, clean code, frameworks e API (padrões 1.2.1 a 1.2.5)'),
           ('1.4', 'Diagramas de classe (padrão 1.4.1)'),
           ('1.1', 'Interação com base de dados (capacidade 9)'),
           ('3.1', 'Publicação da aplicação web (capacidade 14)')],
    'FE': [('1.2', 'Interfaces web interativas e consumo de API (padrão 1.2.1)'),
           ('3.2', 'UX e UI (padrão 3.2.2)')],
    'MOB': [('1.2', 'Codificação mobile e testes unitários (padrões 1.2.1 e 1.2.2)'),
            ('3.1', 'Publicação do aplicativo (capacidade 10)')],
    'IOT': [('1.3', 'Todas as capacidades técnicas da UC (padrões 1.3.1 a 1.3.3)')],
    'TST': [('2.1', 'Capacidades 1 e 2: técnicas e cenários de teste'),
            ('2.2', 'Capacidades 3 a 6: ambiente, execução, validação e relatório')],
    'PRJ': [('1.4', 'Projeto dos componentes do sistema (capacidade 3)'),
            ('1.5', 'Documentação técnica (capacidade 9)'),
            ('3.1', 'Dependências e implantação (capacidade 8)')],
}

# Quadro de organização curricular — operacionalização em 3 semestres (PC p. 23).
# sigla -> {semestre: (presencial, não presencial)}
QUADRO_3S = {
    'LOG': {1: (75, 0)},
    'SO': {1: (75, 15)},
    'RED': {1: (75, 0)},
    'REQ': {1: (60, 0)},
    'MAR': {1: (45, 0), 2: (30, 0)},
    'BD': {2: (75, 0)},
    'BE': {1: (45, 10), 2: (150, 20)},
    'FE': {2: (75, 5), 3: (60, 10)},
    'MOB': {3: (120, 0)},
    'IOT': {3: (75, 0)},
    'TST': {3: (45, 0)},
    'PRJ': {2: (45, 0), 3: (75, 15)},
}
TOTAIS_3S = {1: (375, 25), 2: (375, 25), 3: (375, 25)}       # linha "Carga horária" (PC p. 23)

# Quadro de organização curricular — operacionalização em 4 semestres (PC p. 24). Sem divisão presencial
# e não presencial no quadro.
QUADRO_4S = {
    'LOG': {1: 75}, 'SO': {1: 90}, 'REQ': {1: 60}, 'RED': {1: 75},
    'BD': {2: 75}, 'MAR': {2: 75}, 'BE': {2: 105, 3: 120},
    'FE': {3: 75, 4: 75}, 'MOB': {3: 60, 4: 60}, 'IOT': {4: 75},
    'TST': {4: 45}, 'PRJ': {2: 45, 3: 45, 4: 45},
}
TOTAIS_4S = {1: 300, 2: 300, 3: 300, 4: 300}                  # linha "Carga Horária Total" (PC p. 24)


def carregar_ementas():
    """Ementas extraídas do PDF, indexadas pela sigla da UC."""
    dados = json.loads((PASTA / 'extracao' / 'ementas.json').read_text(encoding='utf-8'))
    return {u['sigla']: u for u in dados}


def id_capacidade(sigla, cap):
    prefixo = {'Básica': 'CB', 'Técnica': 'CT', 'Socioemocional': 'CS'}[cap['tipo']]
    return f"{sigla}-{prefixo}{int(cap['numero']):02d}"


def id_conhecimento(sigla, con):
    return f"{sigla}-K{con['codigo']}"


def conferir():
    """Confere as somas dos quadros com o itinerário (p. 22) e as linhas de total (p. 23 e 24)."""
    erros = []
    ch = {u[0]: u[4] for u in UCS}
    for sigla, total in ch.items():
        s3 = sum(p + n for p, n in QUADRO_3S[sigla].values())
        s4 = sum(QUADRO_4S[sigla].values())
        if s3 != total:
            erros.append(f'{sigla}: quadro 3S soma {s3}, itinerário {total}')
        if s4 != total:
            erros.append(f'{sigla}: quadro 4S soma {s4}, itinerário {total}')
    for sem, (p, n) in TOTAIS_3S.items():
        sp = sum(v[sem][0] for v in QUADRO_3S.values() if sem in v)
        sn = sum(v[sem][1] for v in QUADRO_3S.values() if sem in v)
        if (sp, sn) != (p, n):
            erros.append(f'3S semestre {sem}: soma {sp}+{sn}, quadro {p}+{n}')
    for sem, t in TOTAIS_4S.items():
        s = sum(v.get(sem, 0) for v in QUADRO_4S.values())
        if s != t:
            erros.append(f'4S semestre {sem}: soma {s}, quadro {t}')
    for cod, _, carga, _, _ in MODULOS:
        s = sum(u[4] for u in UCS if MODULO_COD[u[3]] == cod)
        if s != carga:
            erros.append(f'Módulo {cod}: soma {s}, declarado {carga}')
    if sum(ch.values()) != 1200:
        erros.append(f'Total {sum(ch.values())} diferente de 1200')
    return erros


if __name__ == '__main__':
    e = conferir()
    print('Quadros conferidos sem divergência.' if not e else '\n'.join(e))
