# BE-NP1b — Personagens: cada um do seu jeito

**Programação Back-End (BE) · SA2 · Atividade não presencial · 5 horas**

> Você faz esta atividade **fora da aula**, entre a Aula 9 e a Aula 11. Não tem computador em casa? Combine com o docente um horário no laboratório ou na biblioteca. Os personagens são **inventados**: não use o nome nem o jeito de alguém da turma.

- **Contextualização:** na aula, os personagens foram nossos: guerreiro, mago, arqueiro e curandeira. Agora o elenco é **seu**: uma banda, um time, uma cozinha, uma série, um jogo.
- **Objetivo:** criar **três tipos** de personagem que respondem ao mesmo pedido, cada um do seu jeito, e explicar o que é comum e o que é próprio.
- **Tempo estimado:** 5 h (ler o roteiro e escolher o elenco 1 h; programar 3 h; explicar por escrito 1 h).
- **Recursos:** este roteiro; Material Teórico das Aulas 8 e 9; o projeto `NP1b_CadaUmDoSeuJeito`; Visual Studio; GitHub.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo; 4.8.1 Herança (PC p. 50); 4.3.1 Classe abstrata (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Utilizar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** Aulas 8 e 9 de Back-End.
- **Entregáveis:** o projeto num repositório **privado** no GitHub (ou num pen drive, se combinado) e a explicação de meia página.
- **Critérios de avaliação:** formativa. Lista N1 a N6, no fim do roteiro.
- **Evidências esperadas:** a tela com os três personagens agindo e a explicação escrita com as suas palavras.

<div style="break-before: page"></div>

## Hora 1 — Ler e escolher

1. Copie o projeto `NP1b_CadaUmDoSeuJeito` para `BE\NP1b` e execute. A tela é esta:

```text
HORA DE AGIR
- Téo acerta o ollie na terceira tentativa

ENERGIA QUE SOBROU
- Téo: 80
```

2. Leia as duas classes prontas. A `Personagem` é a base: tem `Nome`, `Energia` e o método `GastarEnergia`. Ela **promete** `Agir`. O `Skatista` é o modelo: mostra como responder.

```csharp
public class Skatista : Personagem
{
    public string Manobra { get; private set; }

    public Skatista(string nome, string manobra) : base(nome)
    {
        Manobra = manobra;
    }

    public override string Agir()
    {
        GastarEnergia(20);
        return $"acerta o {Manobra} na terceira tentativa";
    }
}
```

3. Escolha o tema do seu elenco e os três tipos. Teste a frase: "todo ______ **é um** personagem".

| Tema | Três tipos |
|---|---|
| Uma banda | Baterista, vocalista, roadie |
| Um time | Goleira, atacante, técnico |
| Uma cozinha | Chef, confeiteira, garçom |
| Uma série | Detetive, cientista, vilão |
| O meu: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

<div style="break-before: page"></div>

4. Preencha antes de programar:

| | Tipo 1: \_\_\_\_\_\_\_\_\_\_ | Tipo 2: \_\_\_\_\_\_\_\_\_\_ | Tipo 3: \_\_\_\_\_\_\_\_\_\_ |
|---|---|---|---|
| O dado que só ele tem | | | |
| O que ele faz no `Agir` | | | |
| Quanta energia ele gasta | | | |

## Horas 2 a 4 — Programar

Faça um tipo de cada vez. Só comece o próximo quando o programa executar.

1. Na pasta `Personagens`, crie a classe do primeiro tipo. Olhe o `Skatista` ao lado.
2. Ponha o dado que é só dele, com `{ get; private set; }`, e o construtor com `: base(nome)`.
3. Escreva o `Agir`, com `override`. Ele gasta energia e responde uma frase **com o dado dele** dentro.
4. No `Program.cs`, crie um personagem desse tipo e ponha no `elenco`. Execute.
5. Repita para os outros dois. Depois, tire o Skatista do elenco: ele era o modelo.
6. Grave um commit para cada tipo e envie para um repositório **privado** no GitHub (Guia do Git, seções 20 a 22).

**Duas regras do jogo**

- **Não mude** a classe `Personagem` nem os dois `foreach`. Se precisou mudar, pare e pense: isso é comum a todos?
- **Nenhum `if`** pergunta que tipo é.

**Um teste para fazer:** apague o `Agir` de um dos seus tipos e execute. Copie o código do erro e ponha o método de volta: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Terminou antes?** Um dos tipos pode recusar um valor sem sentido no construtor, com `throw`. Ou o elenco pode ter um **objeto** que também age, como um robô de palco, sem ser personagem. Que sinal de hoje resolve isso?

<div style="break-before: page"></div>

## Hora 5 — Explicar

Escreva **meia página**, à mão ou no computador, com as suas palavras. Responda na ordem que quiser:

- O que é **comum** aos três, e onde está escrito?
- O que é **próprio** de cada um?
- Como o `foreach` consegue fazer o mesmo pedido para tipos diferentes?
- Se chegar um quarto tipo amanhã, o que você escreve e o que você **não** toca?

Guarde o texto no repositório, com o nome `Explicacao.md`, ou traga no papel.

**Traga na Aula 11.** Você vai trocar de projeto com uma pessoa da turma: cada um lê o código do outro e conta o que entendeu.

## Confira antes de entregar

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| N1 | Tenho três tipos meus, e não copiei os da aula nem o Skatista. | | |
| N2 | Cada tipo herda de `Personagem` e passa o nome para a base. | | |
| N3 | Cada tipo tem um dado só dele, e esse dado aparece na resposta do `Agir`. | | |
| N4 | Nenhum `if` pergunta o tipo, e não mudei a classe `Personagem` nem os dois `foreach`. | | |
| N5 | A explicação diz o que é comum e o que é próprio, com as minhas palavras. | | |
| N6 | O projeto executa e está no meu repositório privado (ou no pen drive combinado). | | |

**Quando você recebe a devolutiva:** na Aula 11, em conversa em duplas. Se travar antes disso, traga a dúvida para o começo da Aula 10.
