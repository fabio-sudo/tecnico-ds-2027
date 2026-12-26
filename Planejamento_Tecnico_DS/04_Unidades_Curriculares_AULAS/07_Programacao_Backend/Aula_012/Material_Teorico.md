# Aula 12 — Material teórico: entregar o que a dupla construiu

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 26/12/2026. As telas do draw.io são as reais.

## 1. O que é entregar, agora em dupla

Na Aula 6, você aprendeu que entregar é mostrar três coisas: o programa acerta, outra pessoa entende e você sabe por que fez assim. Hoje vale tudo isso, e mais uma: **o programa aguenta uma novidade**.

Um time bem treinado não se desmonta quando entra um jogador novo. Cada um continua fazendo o seu, e o novo encontra o lugar dele. Um programa bem dividido é igual: chega um tipo novo de equipamento, e o que já funcionava **continua fechado**.

Hoje não há nada novo para programar. Você junta o que aprendeu em seis aulas.

## 2. A SA2 em seis aulas

<img src="img/seis_aulas_sa2.png" alt="Seis degraus. Aula 7, juntar: ordem com serviços, equipe com técnicos. Aula 8, o comum: prensa e torno são equipamentos. Aula 9, do seu jeito: cada um responde à inspeção. Aula 10, perguntar: o que o supervisor quer saber. Aula 11, guardar: as ordens ficam no arquivo. Aula 12, a entrega: o equipamento surpresa" width="600">

Na Aula 6, a oficina só conhecia prensas, e as ordens sumiam quando a janela fechava. Hoje ela conhece tipos diferentes, responde a perguntas e lembra.

## 3. Chegou um tipo novo

O programa do time de futsal já tinha a classe `Goleira`. Agora entrou uma **ala**, que treina de outro jeito. Execute:

<!-- programa: chegou_a_ala -->
```csharp
List<Atleta> time = new List<Atleta>();
time.Add(new Goleira("Duda"));
time.Add(new Ala("Iara"));

foreach (Atleta atleta in time)
{
    Console.WriteLine($"{atleta.Nome}: {atleta.Treinar()}");
}

abstract class Atleta
{
    public string Nome { get; private set; }

    public Atleta(string nome)
    {
        Nome = nome;
    }

    public abstract string Treinar();
}

class Goleira : Atleta
{
    public Goleira(string nome) : base(nome) { }

    public override string Treinar()
    {
        return "30 defesas";
    }
}

class Ala : Atleta
{
    public Ala(string nome) : base(nome) { }

    public override string Treinar()
    {
        return "15 corridas pela lateral";
    }
}
```

```text
Duda: 30 defesas
Iara: 15 corridas pela lateral
```

O que foi escrito quando a ala chegou? **A classe `Ala`** e **a linha do `Add`**. O `foreach` não mudou. Ele não pergunta "você é uma ala?". Ele só pede: "treine". Quem sabe treinar é cada classe.

São quatro perguntas, sempre nesta ordem:

1. **É um?** A ala *é uma* atleta? Então herda: `class Ala : Atleta`.
2. **O que já vem de graça?** O nome, e a promessa de treinar.
3. **O que é só dela?** Os dados que os outros tipos não têm.
4. **Como ela responde?** O `override` do método que a base prometeu.

Se a resposta da primeira pergunta é "não", não herde. Um **drone** que filma o treino não é uma atleta. Se ele também precisa entrar numa lista, use um contrato (`interface`), como na Aula 9.

Compare com o jeito antigo, da fila de `if`:

<img src="img/chegou_um_tipo_novo.png" alt="À esquerda, com a fila de if: o arquivo Personagem.cs, com if, else if, else no Atacar, no Defender e no próximo método; abre e muda tudo, e se você esquecer um, ninguém avisa. À direita, cada classe com a sua resposta: Ninja.cs é novo, Program.cs muda duas linhas, e Personagem, Guerreiro, Mago e Arqueiro continuam fechados" width="600">

Quem muda **uma** classe só corre o risco de estragar **aquela** classe.

## 4. O Git conta o que mudou

"Só mexi em dois arquivos." Será? O Git sabe. Digite, na pasta do projeto, **antes** do `git add`:

```text
> git status --short
 M Program.cs
?? Personagens/Ninja.cs
```

| Sinal | O que quer dizer |
|---|---|
| `M` | *Modified*: o arquivo já existia e **mudou** |
| `??` | O arquivo é **novo**, e o Git ainda não o conhece |
| Não aparece | Está **igual** ao último commit |

O `--short` ("curto") é o mesmo `git status` de sempre, em uma linha por arquivo. O silêncio também informa: se `Guerreiro.cs` não aparece, ninguém mexeu nele.

**Apareceu um arquivo que você não esperava?** Olhe o que mudou nele, com `git diff` e o nome do arquivo. Pode ser só um espaço. Pode ser uma mudança que você esqueceu.

## 5. Os sinais do diagrama

<img src="img/seis_sinais.png" alt="Seis linhas. Triângulo vazio com linha cheia: herança, o torno é um equipamento. Triângulo vazio com linha tracejada: contrato, o quadro cumpre o contrato da inspeção. Seta aberta com linha cheia: associação, a ordem guarda um equipamento. Losango vazio: agregação, a equipe guarda técnicos que já existiam. Losango cheio: composição, a ordem cria e guarda os seus serviços. Seta aberta tracejada com a palavra usa: uso, o arquivo usa a ficha da ordem" width="560">

Os cinco primeiros você já usou. O sexto é novo, e **só para ler**: a linha tracejada com «usa» diz que uma classe trabalha com a outra, sem guardar nada dela. A `ArquivoDeOrdens` faz fichas e lê fichas, mas não tem nenhuma `OrdemGravada` entre os dados dela.

Na dúvida entre os dois losangos, **não olhe o desenho: olhe o construtor**.

| No código | A parte... | Losango |
|---|---|---|
| `Elenco.Add(jogador);` e o jogador veio de fora | já existia, e continua sem o time | Vazio (agregação) |
| `Mensagens.Add(new Mensagem(...));` | nasceu ali dentro, e some junto | Cheio (composição) |
| O construtor recebe uma lista pronta: `Itens = itens;` | já existia | Vazio (agregação) |

> **Confira contando.** O número de linhas da caixa é o número de dados e métodos do código. Contou diferente? Falta uma linha, ou sobra uma.

## 6. Um dado escrito à mão

Às vezes, o jeito mais rápido de incluir um dado é abrir o arquivo. Chegou a Nina no `saves.json`:

```json
[
  {
    "Jogador": "Rafa",
    "Fase": 9
  },
  {
    "Jogador": "Nina",
    "Fase": 1
  }
]
```

Três cuidados:

1. **A vírgula muda de lugar.** O Rafa era o último, e não tinha vírgula depois do `}`. Agora tem.
2. **Os nomes são os da classe.** Copie um item que já funciona e troque só os valores.
3. **O valor de uma lista fechada** (`enum`) é escrito igual ao código: `"EmAndamento"`, sem espaço.

Errou? O programa avisa em que linha parou. Olhe essa linha **e a de cima** (Aula 11, seção 3).

## 7. Ouvir, dividir, discordar

Trabalhar em dupla também se aprende. São três gestos, e dá para ver cada um deles:

| Gesto | O que se vê | O que atrapalha |
|---|---|---|
| **Ouvir** | Espera a pessoa terminar. Repete com as próprias palavras: "então você acha que..." | Responder antes do fim; olhar o celular |
| **Dividir** | Os dois digitam. Quem não digita lê, confere e pergunta | Uma pessoa faz tudo, "para adiantar" |
| **Discordar com respeito** | Fala da ideia, e dá uma razão. "Se for assim, o que acontece com...?" | Falar da pessoa; "porque sim"; desistir calado |

Discordar **não é brigar**. Duas pessoas que pensam diferente acham mais erros do que uma sozinha. O que decide é um jeito combinado:

1. Cada um diz a sua ideia **e a razão**.
2. **Dá para testar?** Então testem as duas. O computador não toma partido.
3. **Não dá para testar?** Escolham a mais simples de mudar depois.
4. Travou por 5 minutos? Chamem uma terceira pessoa. Pedir ajuda faz parte.

Frases que destravam:

- "Me explica de novo? Eu não entendi a parte do..."
- "Eu faria diferente, porque... O que você acha?"
- "Você digita agora, e eu vou lendo."
- "Eu errei aqui. Vou voltar."

## 8. Código limpo: a rubrica da SA2

Na SA1, a rubrica olhava nome, método curto e um assunto por classe. Com herança e listas, os sinais da SA2 são estes:

| Sinal | Pergunta para o seu código |
|---|---|
| **Sem repetição** | A mesma conta, tabela ou regra aparece em dois lugares? |
| **Sem `if` por tipo** | Alguém pergunta "você é uma prensa?" antes de decidir? |
| **Nomes que explicam** | Quem nunca viu o projeto entende o que cada nome guarda? |

| Nível | O que se vê no código |
|---|---|
| 4 — Plenamente desenvolvida | Os três sinais valem no projeto inteiro, e a pessoa **explica por que** uma parte ficou assim |
| 3 — Desenvolvida | Os três valem, com um ou dois deslizes pequenos. Outra pessoa lê e entende |
| 2 — Em desenvolvimento | Um dos três falta, ou os deslizes são muitos. Quem lê precisa perguntar |
| 1 — Não desenvolvida | Faltam dois ou três. Só quem escreveu entende |

**Nem todo `if` é ruim.** "A medida passou do limite?" é uma regra: pode. "O tipo é igual a torno?" é a fila de `if`: aí falta uma classe.

## 9. Apresentar em dois minutos

Quem apresenta conhece o projeto há seis semanas. Quem ouve conhece há dez segundos. Por isso, pouca coisa e nesta ordem:

<img src="img/dois_minutos.png" alt="Três cartões. 1, Mostre, 40 segundos: o programa aberto, com o equipamento novo no cadastro e na inspeção. 2, Prove, 40 segundos: que arquivo é novo, qual mudou e quais ficaram como estavam. 3, Conte, 40 segundos: uma hora em que vocês discordaram e como resolveram" width="560">

- **Comece pela tela**, e não pelo código. Aumente a letra (Ctrl e a roda do mouse).
- **Fale para quem não estava lá:** "a oficina recebeu..." é melhor do que "o `override` do método".
- **Combinem a passagem.** Quem termina diz o nome da outra pessoa.
- **Deu erro na hora?** Diga o que devia aparecer e siga. Todo mundo já passou por isso.

## 10. A vitrine: o README

O `README.md` é o que o GitHub mostra quando alguém abre a página do projeto. Você fez um em Lógica. Agora, o projeto tem mais para mostrar. Um bom README responde, em um minuto:

1. **O que é?** Uma frase, para quem não programa.
2. **O que faz?** Três ou quatro linhas, com verbos.
3. **Como executo?** Os passos, um embaixo do outro.
4. **Como é por dentro?** O diagrama. A linha é `![Diagrama](Diagramas/Diagrama_de_Classes.png)`: o texto entre colchetes descreve a imagem para quem não a vê.
5. **Quem fez?** O primeiro nome de cada pessoa.

Não ponha telefone, endereço nem senha. O README é a parte **mais lida** do projeto.

## 11. O semestre em doze aulas

<img src="img/semestre.png" alt="O semestre em doze aulas. SA1, cadastro da oficina: 1 classe e objeto, 2 método e construtor, 3 proteger e recusar, 4 lista de valores, 5 diagrama de classes, 6 entrega e código limpo. SA2, uma oficina, muitos equipamentos: 7 listas e ligações, 8 herança, 9 polimorfismo e contrato, 10 perguntas à lista, 11 arquivo JSON, 12 entrega e surpresa. Próximo semestre: a oficina sai da tela preta e responde pela internet" width="600">

As aulas se apoiam umas nas outras. Sem a classe da Aula 1, não há o que herdar na Aula 8. Por isso, quem tem algo aberto começa pelo degrau **mais baixo**.

## 12. Recuperar é refazer uma fase

<img src="img/caminho_da_recuperacao.png" alt="Quatro passos: 1, ache o critério aberto, no seu roteiro. 2, releia só a parte que o roteiro indica. 3, refaça em outro tema, a loja ou o clube. 4, explique o que mudou, em um minuto" width="560">

A recuperação faz parte do curso: não é castigo nem prova surpresa. O tema muda (uma loja de jogos, um clube) para você usar a **ideia**, e não copiar o que já fez. O critério é o mesmo.

Um jeito de estudar que funciona: leia uma seção, **feche** o material e escreva, com as suas palavras, o que ela diz. Travou? É exatamente aí que falta estudar.

## 13. Erros comuns

| O que aparece | Por quê | O que fazer |
|---|---|---|
| `CS0534`: não implementa membro abstrato herdado | Faltou o método que a base prometeu, ou a palavra `override` | Escreva o método, com `override` |
| `CS7036`: não há argumento fornecido que corresponda ao parâmetro | O construtor não entrega à base o que ela pede | `: base(...)`, com os dados da base |
| `Sequence contains no matching element` | O nome que está no arquivo não existe na lista | Compare letra por letra. O objeto entrou na lista **antes** de carregar? |
| "parou na linha..." e a lista vazia | O arquivo JSON tem um defeito | Veja a linha indicada e a de cima. A cópia tem os dados |
| `FileNotFoundException`, com o `ordens.json` no lugar | O programa foi executado com `dotnet run`, e o caminho `../../../` começou em outra pasta | Execute pelo Visual Studio, com **Ctrl + F5** |
| O objeto novo não aparece na tela | Foi criado, mas não entrou na lista | Falta o `Add` |
| `[rejected]`, com `(fetch first)` | A outra pessoa enviou antes | `git pull --no-edit` e depois `git push` |
| O `git pull` diz que as mudanças locais seriam perdidas | O programa gravou de novo o `ordens.json` | Se foi só um teste: `git restore ordens.json` |

#### Compila, mas não atende

| O que se vê | Por quê |
|---|---|
| O tipo novo mostra a resposta de outro | Ele herda de um **irmão**, e não da base |
| "Acima" quando a medida é **igual** ao limite | `>=` no lugar de `>` |
| Um valor absurdo é aceito | O construtor guarda sem perguntar |
| O arquivo com erro não avisa nada | O `catch` está vazio |

## 14. Onde isso aparece na indústria

- **Catálogos que crescem.** Uma fábrica compra máquinas todo ano. O sistema que precisa de reescrita a cada compra fica caro. O que aceita um tipo novo sem mexer no resto dura.
- **Revisão de código.** Antes de juntar uma mudança, outra pessoa olha **quais arquivos** mudaram. Uma mudança pequena, em poucos arquivos, é revisada depressa.
- **Demonstração curta.** Muitas equipes mostram o que ficou pronto em poucos minutos, a cada uma ou duas semanas, para quem vai usar.
- **Dupla de programação.** Duas pessoas num computador só, uma digita e a outra confere, é uma prática conhecida: *pair programming*.

## 15. Resumo e palavras novas

- Tipo novo: classe nova e uma linha no programa. O que já funcionava continua fechado.
- `git status --short`: `M` mudou, `??` é novo, silêncio é igual.
- Na dúvida entre os losangos, olhe o construtor.
- Discordar é dar uma razão e, se der, testar as duas ideias.
- Apresentar: mostre, prove, conte.

| Palavra | O que quer dizer |
|---|---|
| Entrega | O trabalho pronto, testado e explicado |
| Uso («usa») | No diagrama: uma classe trabalha com a outra sem guardá-la |
| README | O texto de entrada do projeto no GitHub |
| *Pair programming* | Programar em dupla: uma pessoa digita, a outra confere |
| Critério aberto | O que ainda falta mostrar que sabe |

## 16. Verifique o que aprendeu

Leia o programa: é uma praça que empresta brinquedos com roda.

<!-- programa: praca -->
```csharp
Praca praca = new Praca();
praca.Receber(new Bicicleta("BICI-01", 2));
praca.Receber(new Patinete("PATINETE-02", 12));
praca.MostrarTodos();

class Praca
{
    public List<Veiculo> Veiculos { get; private set; } = new List<Veiculo>();

    public void Receber(Veiculo veiculo)
    {
        Veiculos.Add(veiculo);
    }

    public void MostrarTodos()
    {
        foreach (Veiculo veiculo in Veiculos)
        {
            Console.WriteLine($"{veiculo.Nome}: {veiculo.Conferir()}");
        }
    }
}

abstract class Veiculo
{
    public string Nome { get; private set; }

    public Veiculo(string nome)
    {
        Nome = nome;
    }

    public abstract string Conferir();
}

class Bicicleta : Veiculo
{
    public int PneusCheios { get; private set; }

    public Bicicleta(string nome, int pneusCheios) : base(nome)
    {
        PneusCheios = pneusCheios;
    }

    public override string Conferir()
    {
        if (PneusCheios < 2)
        {
            return "encher os pneus";
        }

        return "pronta";
    }
}

class Patinete : Veiculo
{
    public int Bateria { get; private set; }   // em %

    public Patinete(string nome, int bateria) : base(nome)
    {
        Bateria = bateria;
    }

    public override string Conferir()
    {
        if (Bateria < 20)
        {
            return $"carregar: bateria em {Bateria}%";
        }

        return "pronto";
    }
}
```

1. O que aparece na tela?
2. Chegou um skate elétrico. O que você **escreve**? O que você **não abre**?
3. Cada classe está num arquivo. Depois de incluir o skate, o que o `git status --short` mostra?
4. O `if` dentro do `Conferir` da `Bicicleta` é uma fila de `if` por tipo? Por quê?
5. Entre `Praca` e `Veiculo`, a ligação é composição ou agregação? Que linha do código decide?
6. A praça também quer conferir os **bancos**, que não são veículos. O que você usaria?
7. Num `saves.json`, você acrescentou um jogador no fim. Que vírgula precisa pôr?
8. Troque por uma frase que ajude: "Você sempre faz tudo errado."
9. Uma pessoa da dupla quer um método novo, e a outra acha que não precisa. Como decidir?
10. Diga, em uma frase sem palavras de programação, o que o sistema da oficina faz.
