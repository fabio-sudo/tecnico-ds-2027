# Gabarito — Aula 3 (LOG-A003) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.** Os projetos de solução estão em `Codigo/`. As telas abaixo são capturas reais do Visual Studio e do console, feitas em 18/12/2026 com os projetos desta pasta (imagens em `../img/`).

Validação técnica: todos os projetos de solução foram compilados com o .NET SDK 10.0.100 (0 erros, 0 avisos) e executados em 18/12/2026; as saídas abaixo são as reais.

---

## 1. AT01 — Compilada ou interpretada?

| Item | Resposta | Comentário para a correção |
|---|---|---|
| 1 | C | Traduz tudo antes, como o compilador. |
| 2 | I | Traduz aos poucos, enquanto acontece, como o interpretador. |
| 3 | C | O código todo é conferido antes; com erro, o programa não é gerado. |
| 4 | I | Lido e executado aos poucos. |
| 5 | V | Sintaxe rígida. |
| 6 | F | O Visual Studio é a **IDE** (a ferramenta). A linguagem é o C#. |
| 7 | V | O C# é compilado. |
| 8 | V | O .NET compila e executa os programas em C#. |

Erro mais comum: confundir Visual Studio com C# (item 6). Use a comparação: o Visual Studio é o "caderno com corretor", o C# é a "língua" em que se escreve.

---

## 2. AT02 — Meu primeiro projeto

Resultado esperado: projeto `LOG\Aula03\BoasVindas`, com:

```csharp
Console.WriteLine("Olá, turma de Desenvolvimento de Sistemas!");
Console.WriteLine("Meu esporte ou jogo favorito é: futsal");
```

A segunda linha muda de aluno para aluno. O console mostra as duas linhas. A demonstração do docente está em `../Demonstracao_BoasVindas` e nas telas 7 e 8 do Guia do Visual Studio.

---

## 3. AT03 — O placar do jogo

Projeto de solução: `Codigo/AT03_Placar`.

![Solução da AT03 no editor](../img/tutorial_03_at03_solucao_codigo.png)

Saída:

![Saída da AT03](../img/tutorial_04_at03_solucao_execucao.png)

Erros típicos: esquecer o acento de "Próximo" e "sábado" (atende o código, mas não a tela esperada); trocar a ordem das linhas; escrever `"=== Final de jogo ==="` sem as aspas.

---

## 4. AT04 — Caça aos erros

Código entregue (com os erros) e a Lista de Erros no Visual Studio:

![Código da AT04 com os erros sublinhados](../img/tutorial_05_at04_inicio_codigo.png)

![Lista de Erros da AT04 com os três erros](../img/tutorial_06_at04_inicio_lista_de_erros.png)

| Linha | Código | O que estava errado | Correção |
|---|---|---|---|
| 3 | CS1002 | Faltou o `;` no fim da linha. | `Console.WriteLine("=== Metalúrgica Horizonte ===");` |
| 5 | CS0117 | `Writeline` com **l** minúsculo. | `Console.WriteLine("Bom trabalho, equipe do turno A!");` |
| 6 | CS1026 | Faltou o `)` antes do `;`. | `Console.WriteLine("Lembre: segurança em primeiro lugar.");` |

> **Atenção:** no Visual Studio a Lista de Erros mostra os **três** erros juntos (filtro "Compilação + IntelliSense"). Se a dupla compilar pelo terminal (`dotnet build`), aparecem primeiro só os dois erros de pontuação (CS1002 e CS1026); o CS0117 aparece depois que eles são corrigidos. Conferido nos dois jeitos em 18/12/2026.

Solução (`Codigo/AT04_CacaAosErros_corrigido`), com a Lista de Erros vazia:

![Solução da AT04 no editor](../img/tutorial_07_at04_solucao_codigo.png)

![Lista de Erros vazia](../img/tutorial_08_at04_solucao_lista_vazia.png)

![Saída da AT04 corrigida](../img/tutorial_09_at04_solucao_execucao.png)

---

## 5. AT05 e AT07 — A tela de boas-vindas do fechamento do turno

### AT05

Projeto de solução: `Codigo/AT05_BoasVindasTurno`.

![Solução da AT05 no editor](../img/tutorial_10_at05_solucao_codigo.png)

Saída (é a tela esperada do caderno):

![Saída da AT05](../img/tutorial_11_at05_solucao_execucao.png)

O pseudocódigo no fim do código é o da solução da AT05 da Aula 2 (`../../../Aula_002/Material_do_Docente/Gabaritos/pseudocodigo/AT05_fechamento_solucao.txt`). O aluno copia o **dele**: pode copiar o arquivo inteiro, com `algoritmo`, `inicio` e `fim`, ou só as linhas de leitura, conta e saída. Os dois jeitos atendem C4.

### AT07

Projeto do aluno: `AT07_BoasVindas_Lacunas`. Ao abrir, o Visual Studio mostra **5 mensagens** na Lista de Erros, todas causadas pelas duas lacunas de código (linha 5 e linha 6). A lacuna da linha 4 fica dentro das aspas: não dá erro, só aparece errada na tela.

![AT07 com as lacunas e a Lista de Erros](../img/tutorial_12_at07_inicio_codigo.png)

![Lista de Erros da AT07](../img/tutorial_13_at07_inicio_lista_de_erros.png)

| Lacuna | Linha | Resposta |
|---|---|---|
| Nome da empresa | 4 | `HORIZONTE` |
| Comando que escreve uma linha | 5 | `WriteLine` |
| Sinal que termina a linha | 6 | `;` |

Solução (`Codigo/AT07_BoasVindas_completo`):

![Solução da AT07 no editor](../img/tutorial_14_at07_solucao_codigo.png)

![Saída da AT07](../img/tutorial_15_at07_solucao_execucao.png)

### Orientações de correção (lista C1 a C4)

| Situação | Como registrar | O que dizer |
|---|---|---|
| Projeto criado em `source\repos` (pasta padrão) | C1 não atende | "Onde está o seu projeto? Mova para `LOG\Aula03`." (Guia, problemas comuns) |
| Lista de Erros com erro, mas o aluno executou a versão antiga | C2 não atende | "O que a Lista de Erros diz? Qual linha?" |
| Quantidade de `=` diferente da tela | C3 atende | O foco é texto e ordem. Comente, sem descontar. |
| Faltou a linha em branco antes de "Em breve" | C3 não atende | "Compare linha por linha com a tela esperada." |
| Sem acento ("METALURGICA", "pecas") | C3 não atende | "Os acentos aparecem na tela? O que está entre aspas sai igual." |
| Pseudocódigo colado sem `//` | C2 não atende (não compila) | "O compilador entende português? Como avisar que é só para pessoas?" |

---

## 6. AT06 — O placar pelo terminal

Comandos e saídas reais (pasta de teste `L:\LOG\Aula03`, 18/12/2026):

![Terminal: dotnet --version, dotnet new console, cd e dotnet run](../../../Ferramentas/img/vs_10_terminal_dotnet.png)

Depois de trocar o `Program.cs` pelo placar da AT03:

![Terminal: type Program.cs e dotnet run com o placar](../img/tutorial_16_at06_solucao_terminal.png)

Resposta do item 6: o `dotnet run` **compila** o código (confere e traduz) e depois **executa** o programa. É o mesmo que o botão **Executar** do Visual Studio faz.

---

## 7. Material Teórico — "Verifique o que aprendeu"

1. Porque o C# é **compilado**: o compilador confere o código todo antes de rodar; com um erro, o programa não é gerado.
2. O Visual Studio é a **IDE** (a ferramenta onde se escreve, compila e executa); o C# é a **linguagem**.
3. Exemplo: `Console.WriteLine("Time: Azul Futsal");` e `Console.WriteLine("Posição: ala");`. Aceite qualquer texto, com aspas, parênteses e `;`.
4. `console` com **c** minúsculo: o C# diferencia maiúsculas (erro CS0103). Certo: `Console.WriteLine("Oi");`.
