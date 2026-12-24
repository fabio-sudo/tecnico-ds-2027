# Relatório de consolidação — Lógica de Programação e Algoritmos

[← Trilha de Lógica](../04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/README.md) · [Verificação com o Plano de Curso](Verificacao_LOG_x_Plano_de_Curso.md)

**Status:** Ajustes autorizados e feitos; o parecer da coordenação está pendente (PEN-13) · v0.2 · 24/12/2026 · Etapa 6 do briefing do projeto

**PC** = Plano de Curso (SENAI-SP, 2023). **MSEP** = Metodologia SENAI de Educação Profissional.

## 1. Resultado

**A unidade está completa: 20 aulas aprovadas, 75 horas, sem nada da ementa de fora.** A auditoria achou cinco ajustes pequenos, já feitos (seção 2).

### O currículo

| O que foi auditado | O que foi conferido | Resultado |
|---|---|---|
| Carga horária | A soma das etapas nos 20 planos e os 20 encontros do cronograma | 225 min em cada aula; 75 h no total, como no PC p. 22 |
| Capacidades | As 14 básicas e as 4 socioemocionais (PC p. 29 e 30) | 18 de 18 com aula, atividade e critério |
| Conhecimentos | Os 53 itens da ementa (PC p. 29 e 30) | 53 de 53 desenvolvidos em aula |
| Critérios de avaliação | Os 23 critérios das quatro situações de aprendizagem | 23 de 23 com instrumento e registro previstos |
| Citações do Plano de Curso | 146 linhas de tabela e 20 trechos entre aspas | Todos na página indicada |
| Páginas da MSEP | Os 20 assuntos citados com página | 19 certos; 1 corrigido (item 1 da seção 2) |

O detalhe de cada capacidade e de cada conhecimento está na [verificação com o Plano de Curso](Verificacao_LOG_x_Plano_de_Curso.md).

### O material

| O que foi auditado | O que foi conferido | Resultado |
|---|---|---|
| Programas | Os 171 projetos em C#, compilados de novo em 24/12/2026 com o .NET 10 | 169 compilam. Os outros 2 têm erro de propósito (Aula 3: caça aos erros e lacunas) |
| Slides | 953 slides | Todos com anotações para o docente. Os guias cobrem do primeiro ao último slide de cada aula |
| Atividades | 140 atividades, sete por aula | Todas com desafio, apoio e complementar |
| PDFs | Os PDFs que têm um texto de origem, comparados com ele | Em dia com o texto |
| Respostas | Os nomes dos arquivos que vão para o aluno | Nenhum gabarito nas pastas do aluno |
| Dados pessoais | Nome, e-mail e pastas do computador, em textos, slides, PDFs e programas | Nenhum encontrado |
| Links internos | Todos os links entre os documentos do projeto | Nenhum quebrado |
| Endereços da internet | 193 endereços | 183 abriram; 7 são exemplos com `SEU-USUARIO`; 3 precisam ser abertos à mão (seção 4) |
| Base do Power BI | As 20 aulas, os 180 materiais e as 140 atividades | Tudo como "Aprovado", sem erro de fórmula |

## 2. Ajustes feitos

Autorizados pelo docente responsável em 24/12/2026 e registrados no [histórico](../09_Historico_de_Alteracoes/Historico_de_Alteracoes.md) (ALT-0065). Atividades, tempos e critérios das aulas não mudaram.

| Nº | Onde | O que a auditoria achou | O que foi feito |
|---|---|---|---|
| 1 | Planos e critérios das 20 aulas, plano de ensino, SA1 e SA3 | A recuperação de estudos citava também a página seguinte da MSEP, que trata de outro assunto | A citação agora é só da **p. 157** |
| 2 | Critérios da Aula 16, seção 8 | Um trecho da LOG-SA3 parecia ser citação da MSEP | O texto diz de quem é o trecho |
| 3 | Aula 5, slide 27 | Código em letra 11 e comando em cinza-claro | Letra 14 a 16, e o comando em preto |
| 4 | Aula 15, `Material_Teorico.pdf`, p. 3 | Uma imagem 11% esticada | PDF gerado de novo, com 14 páginas. As 396 imagens dos PDFs foram medidas: nenhuma está esticada |
| 5 | Aulas 1 a 9 | Sem o registro das adequações nem de Educação para o Trabalho (PC p. 28) | [Folha complementar](../04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Folha_Complementar_Aulas_01_a_09.md) única. O texto dela aguarda a validação do docente |

## 3. O que depende da escola

| Pendência | O que falta | O que muda quando chegar |
|---|---|---|
| PEN-01 e PEN-06 | Calendário oficial e feriados | As datas das 20 aulas, que hoje são simuladas |
| PEN-03 | Horário real e intervalo | A posição do intervalo em cada roteiro |
| PEN-04 | Regimento Comum e Proposta Pedagógica | A conversão dos critérios em nota ou menção (PC p. 69) |
| PEN-05 | Programas autorizados no laboratório | Veja a seção 4 |
| PEN-07 | Perfil da turma | As adequações de cada aluno (PC p. 28) |
| PEN-10 | Contas dos alunos no GitHub | As Aulas 15 a 20. Todas dizem o que fazer sem internet |
| PEN-12 | Livros na biblioteca | A lista de referências de cada aula |
| PEN-13 | Nome de quem valida pela coordenação | O parecer da coordenação sobre a unidade |

## 4. Testar no laboratório antes da turma

O material foi testado num computador só, com a edição Enterprise do Visual Studio. Uma visita ao laboratório resolve esta lista:

| ☐ | Teste | Aulas |
|---|---|---|
| ☐ | O draw.io abre no navegador e salva no computador | 1, 2 e 6 a 9 |
| ☐ | O Visual Studio **Community** abre os projetos, executa e para no ponto de interrupção | 3 a 20 |
| ☐ | O Git funciona no Terminal, e o nome de cada aluno fica gravado | 5 a 20 |
| ☐ | O conferidor em PowerShell não é bloqueado | 8 e 16 |
| ☐ | O pacote do NuGet instala na rede da escola | 13 |
| ☐ | O GitHub abre; dá para criar conta, confirmar o e-mail e entrar pelo Visual Studio | 15 a 20 |
| ☐ | Uma segunda conta aceita o convite do repositório e usa o botão **Approve** | 18 a 20 |
| ☐ | As páginas do Bitbucket e do Azure Repos abrem | 17 e 20 |
| ☐ | Os três endereços que não responderam ao teste automático abrem à mão: `github.com/signup` (recusa programas de teste) e os dois do *Computação Desplugada*, fora do ar em 24/12/2026 | 1, 15 e 17 |

## 5. O que só a primeira turma vai mostrar

- **Os tempos são estimativas.** Nenhuma aula foi dada ainda. Os maiores riscos: a conversa individual da Aula 8 (4 min por aluno), as apresentações da Aula 16, e a escrita do parecer e o plantão da Aula 20.
- **A dificuldade das atividades.** Anote no registro de cada aula o tempo real e onde a turma travou. É com isso que se faz a próxima versão.
- **O resultado dos alunos.** A tabela de avaliações da base está vazia e deve continuar assim até haver dados reais.

## 6. Como foi conferido, e o que não foi

- Os números vêm dos arquivos finais (planos, slides, PDFs e programas), e não da base que os gerou.
- Os programas foram compilados numa cópia temporária. As pastas das aulas não foram tocadas.
- O texto dos critérios foi comparado com o plano de ensino. Em sete critérios da SA1 e da SA2, a aula traz a exigência em itens de lista de verificação: as palavras são outras, e o pedido é o mesmo.
- As páginas da MSEP foram conferidas por assunto, e não frase por frase.
- **O painel do Power BI não foi aberto de novo.** A base está atualizada, mas a última abertura testada foi em 15/12/2026. Para ver os números novos, abra o painel no Power BI Desktop e clique em **Atualizar**.
- Esta auditoria foi feita pela própria equipe que escreveu o material. Ela não substitui o parecer do docente nem o da coordenação.

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão, enviada para validação |
| v0.2 | 24/12/2026 | Os cinco ajustes da seção 2, autorizados pelo docente, foram feitos |
