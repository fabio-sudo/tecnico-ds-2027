
# Plano B — Aula 19 (BE-A019)

> **Uso exclusivo do docente.** Três saídas, testadas em 28/12/2026 com o .NET SDK 10.0.100 e o Git deste computador. A de sempre é a primeira a tentar.

## 1. Criar o projeto pelo Terminal

Use quando o Visual Studio não mostra o modelo, ou quando a caixa certa não aparece. O resultado é **o mesmo** projeto.

```text
cd C:\BE
dotnet new webapi --use-controllers --no-openapi --no-https -o ApiDoCampeonato
```

Depois, abra o arquivo `ApiDoCampeonato.csproj` no Visual Studio. Para o projeto da dupla, troque o nome por `ApiDaOficina`.

| Pedaço do comando | A caixa, no Visual Studio |
|---|---|
| `--use-controllers` | "Usar controles", marcada |
| `--no-openapi` | "Habilitar o suporte a OpenAPI", desmarcada |
| `--no-https` | "Configurar para HTTPS", desmarcada |

**Sem o `--use-controllers`, a pasta `Controllers` não vem.** O projeto nasce no outro estilo, com `app.MapGet`, o da Aula 14.

**Funciona sem internet:** com as três opções acima, o projeto não baixa nenhum pacote. **Com o OpenAPI marcado, precisa de internet**, ou o projeto não compila.

## 2. O projeto pronto, para quem perdeu o começo

A pasta `ApiDoCampeonato`, aqui ao lado, é o projeto **como ele nasce**: com a previsão do tempo, sem `Time` e sem `TimesController`. Copie para `C:\BE\Aula19` e siga da Parte B da AT04. A porta dela é a **5080**.

> Este plano B é para a **AT04**. O projeto da oficina, na AT05, cada dupla cria o seu: é o que ela vai carregar por 16 aulas.

## 3. Sem internet, ou sem conta no GitHub

### Uma pasta no lugar da nuvem

O Git aceita uma pasta comum como repositório remoto. Os comandos do aluno são **os mesmos**; muda só o endereço. É a mesma saída da Aula 15 de Lógica.

**1.** Crie a "nuvem", numa pasta fora do projeto:

```text
git init --bare -b main C:\BE\nuvem\api-da-oficina.git
```

**2.** Na pasta do projeto, a Pessoa 1 liga e envia:

```text
git remote add origin C:\BE\nuvem\api-da-oficina.git
git branch -M main
git push -u origin main
```

**3.** Para a Pessoa 2, no **mesmo** computador, em outra pasta:

```text
cd C:\BE\pessoa2
git clone C:\BE\nuvem\api-da-oficina.git
```

O `push`, o `clone` e o `pull` funcionam igual. A lista da dupla fica assim: G1 e G4 a G6, hoje; **G2 e G3, quando houver nuvem de verdade**.

**4.** Quando a internet voltar, a Pessoa 1 cria o repositório **vazio e privado** no GitHub, troca o endereço e envia. O histórico inteiro sobe:

```text
git remote set-url origin (cole o endereço do GitHub)
git push -u origin main
```

> O `-b main` é importante. Sem ele, o clone pode vir vazio.
>
> **Sem testar:** uma pasta da **rede** da escola no lugar da nuvem. O teste foi com uma pasta do próprio computador.

### Uma pessoa da dupla ainda não tem conta (PEN-10)

- O repositório fica na conta de quem **tem**.
- Quem não tem trabalha hoje no computador da dupla, com o **próprio nome** no *commit*. O nome é trocado só neste projeto:

```text
git config user.name "Nome de quem vai digitar"
git config user.email "o e-mail combinado com a pessoa"
```

- Depois, a Pessoa 1 volta o dela do mesmo jeito.
- **Ninguém usa a senha do outro.** Conta emprestada não é solução.
- Combine a conta até a Aula 20: Guia do Git, seções 21 e 26. Menor de idade ou sem e-mail? Fale com a coordenação (PEN-10).

## 4. O navegador não abre a página

| O que aparece | O que é | O que fazer |
|---|---|---|
| "Não é possível acessar esse site" | A API está desligada, ou a porta é outra | Olhar a janela preta: a porta está no `Now listening on` |
| O navegador troca para `https://` sozinho | É um hábito do navegador | Escrever `http://` na frente do endereço |
| `address already in use` | Outra API usa a mesma porta | Fechar a outra janela preta |
| Erro 404 ao abrir só `http://localhost:5080` | Não há nada combinado para `/` | Escrever o endereço inteiro, com `/api/times` |
