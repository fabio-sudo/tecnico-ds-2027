# Verificação técnica do painel — 24/12/2026

**Motivo:** a base recebeu os dados do plano de ensino de Programação Back-End, aprovado em 24/12/2026.

**Escopo:** conferir se o painel carrega os dados novos e calcula o esperado. Não é validação pedagógica.

## Como foi feito

1. O projeto foi **copiado** para uma pasta temporária. O original não foi aberto nem salvo.
2. A cópia foi aberta no Power BI Desktop 2.161.851.0 e atualizada por completo no motor local, em 7 s, sem erro.
3. As medidas foram consultadas em DAX, sem filtro e com filtro de Back-End (BE) e de Lógica (LOG).

## Resultados (variante 3S)

| Medida | Geral | BE | LOG | Esperado |
|---|---|---|---|---|
| Horas Oficiais | 1.200 | 225 | 75 | PC p. 22 |
| Horas Planejadas | 1.200 | 225 | 75 | Iguais às oficiais |
| Aulas Planejadas | 300 | 52 | 20 | Cronograma mestre |
| Capacidades Contempladas | 36 de 164 | 18 de 18 | 18 de 18 | Planos aprovados |
| Conhecimentos Contemplados | 151 de 700 | 98 de 98 | 53 de 53 | Planos aprovados |
| SAs Propostas | 10 | 6 | 4 | Planos aprovados |
| Atividades Planejadas | 192 | 52 | 140 | BE: uma por aula, até a aula ser produzida |
| Materiais Previstos | 2.698 | 468 | 178 | 300 aulas × 9 tipos, menos 2 que não se aplicam em LOG |
| Materiais Aprovados | 178 | 0 | 178 | Só LOG tem aulas aprovadas |
| Aulas Validadas | 20 | 0 | 20 | Só LOG tem aulas aprovadas |
| Aprovações sem Responsável | 0 | 0 | 0 | 0 |
| Registros de Avaliação | 0 | 0 | 0 | Sem dados de alunos |

Nenhuma medida, coluna ou tabela apresentou erro, e nenhuma aula de BE ficou sem situação de aprendizagem.

## O que não foi testado

- **Aparência das páginas:** não foram vistas uma a uma nesta verificação. Os visuais são os mesmos de 15/12/2026; só mudou o subtítulo da página de capacidades, que citava apenas LOG.
- **Dados de execução e de avaliação:** continuam vazios.

## O que o docente precisa fazer

Ao abrir o painel, clicar em **Atualizar** e salvar. O arquivo guarda os dados da última atualização feita neste computador.
