# BE-SA6 — O sistema que qualquer um abria

> **Status de produção:** Proposta aguardando validação do docente responsável · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresas, pessoas e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | BE-SA6 |
| Título | O sistema que qualquer um abria |
| Estratégia | Estudo de caso (MSEP p. 116-117) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Programação Back-End (BE), 225 h, PC p. 48-51.

## 3. Carga horária

22,5 h presenciais (6 encontros de 225 min); sem atividade não presencial.

## 4. Aulas relacionadas

- **BE-A047** — Estudo de caso: o sistema que qualquer um abria
- **BE-A048** — Login no painel: senha guardada com segurança
- **BE-A049** — Quem pode o quê: papéis no painel e token na API
- **BE-A050** — Publicação: preparar e colocar no servidor do laboratório
- **BE-A051** — Publicar uma versão nova sem perder os dados
- **BE-A052** — Parecer do caso, recuperação e fechamento da UC

## 5. Capacidades técnicas

- **BE-CT05** — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web *(PC p. 48)*
- **BE-CT12** — Desenvolver API (web services) para integração de dados entre plataformas *(PC p. 48)*
- **BE-CT13** — Desenvolver sistemas web de acordo com as regras de negócio estabelecidas *(PC p. 49)*
- **BE-CT14** — Publicar a aplicação web *(PC p. 49)*

## 6. Capacidades socioemocionais

- **BE-CS02** — Demonstrar pensamento analítico *(PC p. 49)*

## 7. Conhecimentos (ementa, PC p. 48-51)

- 1.3 Características
- 3.4 Cabeçalhos HTTP
- 3.4.8 Authorization
- 3.6.4 4XX - Erros originados no cliente
- 8.2 CRUD
- 8.8 Versionamento do banco de dados
- 9 Publicação da aplicação desenvolvida

## 8. Estratégia de aprendizagem desafiadora

Estudo de caso — MSEP p. 116-117. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

A Distribuidora Boa Rota (empresa fictícia) colocou no ar, às pressas, um sistema de pedidos sem login. Numa segunda-feira, 40 pedidos apareceram cancelados e ninguém sabia quem tinha feito aquilo. A senha do banco estava escrita no código, em um repositório aberto. A empresa trocou o endereço da página, criou uma senha única para todos os funcionários e considerou o caso encerrado. Três meses depois, a senha estava anotada no quadro do corredor.

## 10. Desafio

Analisem o caso: o que falhou, o que a solução adotada resolveu e o que ela deixou aberto. Concordem, discordem ou proponham outra solução, com argumentos técnicos. Procurem as mesmas falhas no sistema da Horizonte, corrijam com login e papéis e publiquem o sistema na rede do laboratório seguindo um roteiro escrito por vocês.

## 11. Resultados esperados

- Parecer técnico sobre o caso (uma a duas páginas)
- Sistema da oficina com login, papéis e API protegida
- Sistema publicado na rede local do laboratório
- Roteiro de publicação

## 12. Recursos disponíveis

- Narrativa do caso (texto do docente)
- Lista OWASP Top 10
- Sistema da SA5
- Visual Studio 2026 Community e .NET 10
- Postman
- Computador do laboratório que fará o papel de servidor

## 13. Etapas de desenvolvimento

1. Ler e analisar o caso em equipe (aula 47)
2. Corrigir o sistema: login, papéis e token (aulas 48 e 49)
3. Publicar e atualizar na rede do laboratório (aulas 50 e 51)
4. Defender o parecer, recuperar e fechar a UC (aula 52)

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| BE-SA6-CR01 | Dicotômico | BE-CT13 | O painel só abre com login, a senha não é guardada em texto puro e cada papel acessa só o que lhe cabe. |
| BE-SA6-CR02 | Dicotômico | BE-CT12 | A API recusa pedido sem token (401) e pedido sem permissão (403). |
| BE-SA6-CR03 | Dicotômico | BE-CT14, BE-CT05 | O sistema publicado abre em outro computador da rede e recebe uma versão nova sem perder dados, seguindo o roteiro. |
| BE-SA6-CR04 | Dicotômico | BE-CS02, BE-CT13 | O parecer aponta pelo menos três falhas do caso, avalia a solução adotada e propõe outra com fontes. |
| BE-SA6-CR05 | Gradual | BE-CS02 | Pensamento analítico: distingue causa de consequência e sustenta a proposta com argumentos técnicos (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Relatório: parecer técnico (MSEP p. 127-128)
- Prova prática (aula 52)
- Lista de verificação da publicação
- Ficha de observação do pensamento analítico
- Autoavaliação

## 16. Evidências

- Parecer técnico
- Coleção do Postman com as respostas 401 e 403
- Roteiro de publicação
- Registro do sistema aberto em outro computador

## 17. Orientações ao docente

- Treino antes do desafio, com exemplo do cotidiano: conta de jogo invadida por causa de senha fraca ou repetida.
- Estudo de caso (MSEP p. 116-117): apresentar a solução adotada e pedir que a turma concorde, discorde ou proponha outra com argumentos técnicos.
- Segurança (autenticação, autorização e criptografia) é recomendação do Plano (PC p. 51), não item da ementa.
- Token: usar a ferramenta de teste do .NET (dotnet user-jwts). A documentação oficial orienta a não fabricar o próprio token fora de teste.
- Publicação só na rede do laboratório, com dados fictícios. Internet ou nuvem depende de decisão e de contas (PEN-10).

## 18. Estratégias de recuperação

Contínua: lista de verificação de segurança a cada mudança. Paralela: na aula 52, plantão para os critérios em aberto das SAs 3 a 6; o que persistir segue o plano de estudos previsto no Regimento (MSEP p. 157; PEN-04).

---
*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em `09_Historico_de_Alteracoes`.*
