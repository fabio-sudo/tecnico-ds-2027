# Análise do Plano de Curso

**Documento:** *Plano de Curso para Habilitação de Técnico em Desenvolvimento de Sistemas* (SENAI-SP, 2023), 76 páginas, aqui "PC". A página citada é a impressa no rodapé, que coincide com a do PDF; a p. 23 não tem número impresso.
**Situação:** aguardando validação. Este documento registra o que o Plano **determina**. As propostas da equipe estão nos outros documentos e aparecem marcadas como tal.

## 1. Identificação do curso

| Item | O que o Plano determina | Página |
|---|---|---|
| Habilitação | Técnico em Desenvolvimento de Sistemas, eixo Informação e Comunicação | p. 4 |
| Carga horária e duração | 1.200 h, "com duração de um ano e meio" (CNCT) | p. 4 |
| Atividades a distância | Na modalidade presencial, até 20% da carga horária em atividades EAD | p. 4 |
| Ocupação | CBO 3171-10 Desenvolvedor de Sistemas de Tecnologia da Informação (família 3171) | p. 4 |
| Objetivo | Habilitar profissionais para desenvolver, testar e implantar sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, integridade e segurança da informação | p. 12 |
| Requisito de acesso | Estar cursando o ensino médio a partir da 2ª série ou tê-lo concluído | p. 12 |
| Tamanho da turma | 16 a 40 alunos em cursos presenciais | p. 64 |
| Estágio | Supervisionado, **não obrigatório** | p. 65 |
| Aprendizes | Regras de prática profissional na empresa (PPE) | p. 65-68 |
| Aproveitamento de estudos | Por comissão de docentes e especialistas, conforme a proposta pedagógica da unidade | p. 69 |
| Avaliação, promoção, recuperação e retenção | Definidas pelo Regimento Comum das Unidades Escolares do SENAI-SP (Resolução RE 20/22, de 06/12/2022) e pela Proposta Pedagógica da unidade | p. 69 |
| Instalações | Descrição dos ambientes feita pela GIS e disponível no SGSET | p. 70 |
| Diploma | Exige a conclusão do ensino médio; prazo máximo de 5 anos para concluir a habilitação | p. 71 |

**Implicações para o planejamento:**

- As 75 h não presenciais do quadro de 3 semestres representam 6,25% de 1.200 h, abaixo do limite de 20% (p. 4).
- O Plano não define nota mínima, frequência mínima nem forma de recuperação. Esses critérios estão no Regimento, que não foi fornecido (DIV-07, PEN-04).
- A lista de equipamentos e softwares do laboratório está no SGSET (PEN-05).

## 2. Perfil profissional de conclusão (p. 13-21)

A competência geral é "desenvolver, testar e implantar sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, integridade e segurança da informação" (p. 13). Ela se desdobra em três funções (p. 13), nove subfunções e os padrões de desempenho (p. 14-17).

| Função | Subfunções | Páginas |
|---|---|---|
| F1 — Desenvolver sistemas computacionais | 1.1 Interação com banco de dados; 1.2 Codificar programas; 1.3 Programar com tecnologia IoT; 1.4 Modelar sistemas; 1.5 Manter sistemas | p. 14-15 |
| F2 — Testar sistemas computacionais | 2.1 Elaborar cenários de testes; 2.2 Executar plano de testes | p. 16 |
| F3 — Implantar sistemas computacionais | 3.1 Validar a implantação (inclui o padrão 3.1.7 "Utilizando ferramentas de CI/CD"); 3.2 Treinar usuários | p. 16-17 |

**Competências socioemocionais do perfil (p. 21):**

- demonstrar autogestão;
- demonstrar pensamento analítico;
- demonstrar inteligência emocional;
- demonstrar autonomia;
- demonstrar resiliência emocional;
- trabalhar em equipe;
- demonstrar criatividade e inovação.

A transcrição completa dos 39 padrões de desempenho está na aba `Perfil_Profissional` da matriz.

## 3. Organização curricular (p. 22-26)

### 3.1 Itinerário e módulos (p. 22 e 25)

| Módulo | Carga | UCs | Origem |
|---|---|---|---|
| Básico | 300 h | LOG 75, SO 90, RED 75, REQ 60 | Comum a outros cursos da área (p. 25) |
| Específico I | 720 h | BD 75, MAR 75, BE 225, FE 150, MOB 120, IoT 75 | Funções 1 e 3 (p. 22 e 25) |
| Específico II | 180 h | TST 45, PRJ 135 | Função 2 (p. 26) |

- **Pré-requisito.** A p. 25 diz que os módulos são "sendo um pré-requisito do outro".
- **Visão de conjunto.** A p. 26 pede que o curso seja "visto como um todo pelos docentes", sem fragmentar o currículo.
- **Divergência sobre IoT.** A posição da UC Internet das Coisas diverge entre as p. 22/58 e a p. 26 (DIV-01).

### 3.2 Operacionalização por semestre (p. 23 e 24)

O Plano traz duas operacionalizações, ambas com 1.200 h:

- **3 semestres (p. 23):** 400 h por semestre (375 h presenciais + 25 h não presenciais). É coerente com "um ano e meio" (p. 4).
- **4 semestres (p. 24):** 300 h por semestre, sem divisão entre presencial e não presencial.

As duas variantes estão nas abas `Carga_Horaria_3S` e `Carga_Horaria_4S`, com fórmulas que conferem cada UC contra o itinerário e cada semestre contra a linha de total do quadro. **Todas as conferências resultaram "OK".**

**Hipótese de duração do encontro (a confirmar, PEN-02 e PEN-03).**

- Na variante de 3 semestres, todas as cargas presenciais são múltiplas de 3,75 h. Isso equivale a 100 encontros de 3 h 45 min por semestre (20 semanas × 5 dias).
- Na de 4 semestres, as cargas são múltiplas de 3 h: 100 encontros de 3 h por semestre.
- O Plano não declara a duração dos encontros. A hipótese vem só da aritmética dos quadros.

### 3.3 Situações de aprendizagem (p. 27) e Educação para o Trabalho (p. 28)

- **SAs.** As SAs desafiadoras são "o fio condutor" do desenvolvimento das capacidades (p. 27).
- **Educação para o Trabalho (Portaria MTE 723/2012, p. 28).** Os conteúdos formativos (leitura e comunicação, relações socioprofissionais, cidadania e ética, saúde e segurança do trabalho, planejamento e organização do trabalho, raciocínio lógico e análise de dados) são desenvolvidos ao longo do curso por estratégias diversas: palestras, visitas técnicas, desafios e campanhas. No projeto, eles aparecem nas contextualizações industriais das SAs e nos acordos de trabalho em equipe.
- **Acessibilidade (p. 28).** O Plano assegura condições de acessibilidade com base na Lei 13.146/2015 e na LDB. O planejamento deve indicar condições e adequações. Cada plano de aula terá um campo de adaptações.

## 4. Ementas das unidades curriculares (p. 29-64)

Todas as ementas têm a mesma estrutura:

- objetivo;
- capacidades básicas ou técnicas;
- capacidades socioemocionais;
- conhecimentos numerados;
- recomendações metodológicas;
- ambiente pedagógico;
- referências básicas e complementares.

A extração foi feita do PDF por posição na página e conferida por contagem.

| UC | Páginas | Capacidades | Conhecimentos | Recomendações metodológicas (resumo) |
|---|---|---|---|---|
| LOG | 29-31 | 14 básicas + 4 socioemocionais | 53 | Campo vazio no Plano |
| REQ | 32-34 | 5 + 4 | 47 | Scrum, Miro, Kanban, Trello (p. 33) |
| RED | 35-37 | 5 + 4 | 41 | SA com protocolos, segurança e conexão de redes; o texto abre com "trilha de Jogos e Dev" (p. 36, DIV-09) |
| SO | 38-40 | 10 + 4 | 68 | Curso de Pacote Office; firewall do Windows (p. 40) |
| BD | 41-43 | 13 técnicas + 4 | 71 | MySQL, PostgreSQL, SQL Server, MariaDB (p. 43) |
| MAR | 44-48 | 9 + 4 | 106 | VS Code, Sublime, Brackets, Notepad++ (p. 47) |
| BE | 48-51 | 14 + 4 | 98 | Python, Java, JavaScript, PHP, Ruby; Django, Laravel, Spring Boot, Rails; REST e SOAP; autenticação, autorização e criptografia (p. 51, DIV-06) |
| FE | 52-54 | 9 + 4 | 60 | VS Code e editores (p. 53) |
| MOB | 55-57 | 11 + 4 | 54 | Android Studio, Visual Studio, IntelliJ, Unity (p. 56) |
| IoT | 58-60 | 6 + 4 | 43 | Arduino, Raspberry Pi, ESP8266/ESP32; Arduino IDE, PlatformIO, VS Code; C/C++, Python, Node.js (p. 59) |
| TST | 61-62 | 6 + 4 | 29 | Selenium, Ranorex, TestComplete, Appium, JUnit, Pytest, Cypress (p. 61) |
| PRJ | 63-64 | 11 + 7 | 30 | Campo vazio no Plano |
| **Total** | | **113 + 51 = 164** | **700** | |

**Observações:**

- **Natureza das recomendações.** Elas são sugestões ("recomenda-se") e não restringem a escolha de tecnologia. As capacidades é que são obrigatórias. Por isso C# em BE e .NET MAUI em MOB são classificados como **escolha do projeto compatível com a ementa** (ver `05_Sequencia_Tecnologica.md`).
- **Projetos de Software.** É a única UC com as 7 competências socioemocionais do perfil (p. 21 e 63-64).
- **Referências.** As referências de cada ementa estão em `06_Referencias/Referencias_Plano_de_Curso.md`. A disponibilidade na biblioteca ainda não foi verificada (PEN-12).

## 5. O que o planejamento deve respeitar

1. As cargas horárias por UC (p. 22) e por semestre (p. 23 ou p. 24, conforme a variante da turma).
2. As capacidades e os conhecimentos de cada ementa, sem acrescentar nem retirar itens. Conhecimentos instrumentais, usados como meio, ficam registrados como tal.
3. As SAs como fio condutor (p. 27), com as estratégias desafiadoras da MSEP.
4. As competências socioemocionais da ementa de cada UC, avaliadas.
5. A Educação para o Trabalho e a acessibilidade (p. 28).
6. Os critérios de avaliação e recuperação do Regimento (p. 69), quando o documento for recebido.
7. O ambiente pedagógico da ementa (laboratório com um computador por aluno) e a descrição GIS/SGSET (p. 70).

## 6. Divergências encontradas no Plano

Estão detalhadas em `04_Divergencias_e_Pendencias.md`:

- **DIV-01:** módulo da UC IoT.
- **DIV-02:** nota incompleta do quadro (p. 23).
- **DIV-03:** PRJ "em três semestres".
- **DIV-04:** módulos como pré-requisito × quadros semestrais.
- **DIV-05:** duração do curso.
- **DIV-06:** linguagem do Back-End.
- **DIV-07:** critérios de avaliação no Regimento.
- **DIV-09:** recomendação de RED.
