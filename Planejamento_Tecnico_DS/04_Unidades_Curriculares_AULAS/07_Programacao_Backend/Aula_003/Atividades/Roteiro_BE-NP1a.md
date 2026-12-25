# BE-NP1a — Minha ficha: um cadastro com o meu tema

**Programação Back-End (BE) · SA1 · Atividade não presencial · 5 horas**

> Você faz esta atividade **fora da aula**, entre a Aula 3 e a Aula 5. Não tem computador em casa? Combine com o docente um horário no laboratório ou na biblioteca. Os dados do seu cadastro são **inventados**: não use nome completo, telefone nem foto de ninguém.

- **Contextualização:** até aqui, os temas foram nossos: jogadoras, personagens e prensas. Agora o tema é **seu**: um time, um jogo, uma coleção, uma banda, uma academia, uma loja de tênis.
- **Objetivo:** criar um programa com **duas classes protegidas** sobre o seu tema e desenhar as duas.
- **Tempo estimado:** 5 h (ler o roteiro e escolher o tema 1 h; programar 3 h; desenhar 1 h).
- **Recursos:** este roteiro; Material Teórico das Aulas 1, 2 e 3; o projeto `NP1a_Exemplo_Filmes`; Visual Studio; papel ou draw.io; GitHub.
- **Conhecimentos envolvidos:** 4.3 Classes (PC p. 49); 4.3.6 Modificadores de acesso (encapsulamento); 4.4 Objetos; 5.1 Diagrama de classes (PC p. 50): hoje, só o desenho das duas fichas, que é a base do diagrama da Aula 5.
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** Aulas 1, 2 e 3 de Back-End.
- **Entregáveis:** o projeto num repositório **privado** no GitHub (ou num pen drive, se combinado) e o desenho das duas classes.
- **Critérios de avaliação:** formativa. Lista N1 a N6, no fim do roteiro.
- **Evidências esperadas:** o programa executando, uma recusa mostrada na tela e o desenho igual ao código.

<div style="break-before: page"></div>

## Hora 1 — Ler e escolher

1. Execute o projeto `NP1a_Exemplo_Filmes` e leia o código. A tela é esta:

```text
A viagem (110 min): nota 9
O robô da escola (95 min): nota 7
Caio: 1 filme(s) para devolver
```

2. Escolha o seu tema. Ele precisa ter **duas coisas diferentes** que você queira cadastrar:

| Tema | Uma classe | Outra classe |
|---|---|---|
| Filmes (o exemplo) | `Filme` | `Amigo`, que pegou emprestado |
| Time | `Equipe` | `Partida` |
| Jogo | `Fase` | `Item` |
| Academia | `Exercicio` | `Treino` |
| O meu: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

As duas classes **não precisam conversar** uma com a outra. Isso chega na Aula 4.

3. Para cada classe, preencha:

| | Classe 1: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Classe 2: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
|---|---|---|
| Os dados (2 ou 3) | | |
| O que ela sabe fazer (1 ou 2 verbos) | | |
| Que valor não faz sentido? | | |

## Horas 2 a 4 — Programar

Faça uma classe de cada vez. Só comece a segunda quando a primeira executar.

1. Crie um projeto de console em `BE\NP1a_MeuTema`.
2. Escreva a classe com os dados trancados: `{ get; private set; }`.
3. Escreva o construtor.
4. Escreva um método que **faz** e o `Apresentar`, que **responde**.
5. Escreva **pelo menos uma recusa** em cada classe, com o motivo na mensagem. No exemplo:

```csharp
    public void Avaliar(int nota)
    {
        if (nota < 0 || nota > NotaMaxima)
        {
            throw new ArgumentException($"Nota inválida: {nota}. Use de 0 a {NotaMaxima}.");
        }

        Nota = nota;
    }
```

6. Teste a recusa: peça um valor errado, copie a mensagem para a tabela abaixo e volte ao valor certo.

| O valor errado que testei | A mensagem que apareceu |
|---|---|
| | |
| | |

7. No programa, crie dois ou três objetos, use os métodos e mostre cada um na tela.
8. Grave um commit para cada classe e envie para um repositório **privado** no GitHub (Guia do Git, seções 20 a 22).

## Hora 5 — Desenhar

Desenhe as duas classes, à mão ou no draw.io, no formato da ficha que usamos na aula: em cima, os dados; embaixo, o que ela sabe fazer. Ao lado de cada dado, escreva os valores que ele aceita.

<img src="img/desenho_np1a.png" alt="O desenho do exemplo: a ficha Filme, com Titulo, Minutos e Nota, e o que sabe fazer; a ficha Amigo, com Nome e FilmesEmprestados, e o que sabe fazer" width="560">

**Traga o desenho na Aula 5.** Ele vira o seu primeiro diagrama de classes.

## Confira antes de entregar

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| N1 | Tenho duas classes sobre o mesmo tema, e não copiei os exemplos da aula (a classe `Jogador`, a oficina e os filmes). | | |
| N2 | Todos os dados estão trancados com `{ get; private set; }`. | | |
| N3 | Cada classe tem um construtor, um método que faz e um que responde. | | |
| N4 | Cada classe recusa pelo menos um valor sem sentido, com o motivo na mensagem. Testei e anotei. | | |
| N5 | O desenho mostra os mesmos nomes que estão no código. | | |
| N6 | O projeto executa e está no meu repositório privado (ou no pen drive combinado). | | |

**Quando você recebe a devolutiva:** na Aula 5. Se travar antes disso, traga a dúvida para o começo da Aula 4.
