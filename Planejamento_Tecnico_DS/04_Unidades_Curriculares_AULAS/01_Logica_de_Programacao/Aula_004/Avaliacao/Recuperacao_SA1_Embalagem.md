# Recuperação da SA1 — Fechamento do turno do setor de embalagem

**Lógica de Programação e Algoritmos (LOG) · SA1 · Recuperação paralela (MSEP p. 157-158)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Material entregue pelo docente só aos alunos que vão fazer a recuperação. A data e o horário seguem o Regimento da unidade e o calendário da escola.

Nome: ______________________________________ Data: ____/____/______

## 1. O caso

O setor de embalagem da Metalúrgica Horizonte monta as caixas onde as peças estampadas são enviadas aos clientes. No fim de cada turno, o líder do setor anota as caixas montadas, as caixas com defeito e os minutos de parada. A equipe de TI quer o mesmo programa do fechamento do turno da estampagem, agora para a embalagem.

**Regras do setor de embalagem:**

| Regra | Valor |
|---|---|
| Duração programada do turno | 480 min (8 h) |
| Meta de produção | 200 caixas boas por hora (meta do turno: 200 × 8 = 1600 caixas) |

1. **Caixas boas** = caixas montadas − caixas com defeito.
2. **Percentual de defeito** = caixas com defeito ÷ caixas montadas × 100.
3. **Horas efetivas** = (480 − minutos de parada) ÷ 60.
4. **Caixas por hora efetiva** = caixas boas ÷ horas efetivas.
5. **Atingimento da meta** = caixas boas ÷ 1600 × 100.

## 2. Roteiro de estudo (antes da recuperação)

Faça na ordem. Leve as dúvidas para o atendimento com o docente.

1. Releia o Material Teórico da Aula 4, seções 2 a 4 (variáveis, tipos e constantes) e 8 (divisão de inteiros).
2. Abra e execute o `Exemplo_TreinoCorrida`. Explique, com as suas palavras, o que faz cada linha.
3. Refaça a AT03 (pontuação na corrida) sem olhar o seu projeto antigo. Confira os dois casos.
4. Refaça a AT04 (campanha do time): calcule os esperados à mão e encontre os dois erros.
5. Releia a correção do seu `SA1_FechamentoTurno` com o docente: qual critério não foi atendido e por quê.

## 3. A tarefa

1. Crie um projeto de console chamado `Recuperacao_SA1_Embalagem`, na pasta `LOG\Aula04`.
2. Na primeira linha, um comentário com o nome do programa.
3. Declare como constantes a duração do turno e a meta por hora.
4. Mostre o título `FECHAMENTO DO TURNO - SETOR DE EMBALAGEM`.
5. Leia do teclado, nesta ordem: caixas montadas, caixas com defeito e minutos de parada.
6. Calcule e mostre os quatro indicadores, com uma casa decimal nos que têm casas decimais.
7. Teste com os três casos e preencha a tabela.

**Tabela de casos de teste:**

| Caso | Montadas | Com defeito | Parada (min) | Indicador | Esperado | Obtido | Confere? |
|---|---|---|---|---|---|---|---|
| 1 | 1500 | 30 | 60 | Caixas boas | 1470 | | |
| | | | | Defeito | 2,0 % | | |
| | | | | Caixas por hora | 210,0 caixas/h | | |
| | | | | Meta | 91,9 % | | |
| 2 | 1800 | 90 | 0 | Caixas boas | 1710 | | |
| | | | | Defeito | 5,0 % | | |
| | | | | Caixas por hora | 213,8 caixas/h | | |
| | | | | Meta | 106,9 % | | |
| 3 | 600 | 48 | 180 | Caixas boas | 552 | | |
| | | | | Defeito | 8,0 % | | |
| | | | | Caixas por hora | 110,4 caixas/h | | |
| | | | | Meta | 34,5 % | | |

## 4. Critérios (os mesmos da prova da SA1)

| Critério | Atende quando... |
|---|---|
| CR03 | Cada dado do turno está em variável de tipo adequado (inteiro para contagens; real para percentuais e tempos) e a meta por hora está declarada como constante. |
| CR04 | Os quatro indicadores coincidem com os valores esperados nos três casos de teste fornecidos. |
| CR05 | O projeto é criado, compilado e executado na IDE sem erros de compilação. |
