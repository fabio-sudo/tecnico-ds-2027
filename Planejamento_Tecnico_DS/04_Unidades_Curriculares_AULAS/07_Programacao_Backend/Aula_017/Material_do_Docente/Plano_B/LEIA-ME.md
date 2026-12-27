# Plano B da Aula 17 (BE-A017)

> **Uso do docente.** Tudo aqui foi testado em 27/12/2026, com o .NET SDK 10.0.100.

| O problema | O que usar |
|---|---|
| O Visual Studio não mostra o modelo web | Seção 1: criar pelo Terminal |
| Alguém não conseguiu criar o projeto até T+80 | A pasta `MeuPrimeiroServidor`, pronta. Atende na porta 5080. A pessoa cria o dela na AT06, com você por perto |
| Sem internet, ou o NuGet está bloqueado | Seção 2: a pasta `Pacotes` |
| O Humanizer responde em inglês | Seção 3 |

## 1. Criar pelo Terminal

Na pasta `BE\Aula17`:

```text
dotnet new web --no-https -o MeuPrimeiroServidor
cd MeuPrimeiroServidor
dotnet run
```

A porta aparece na linha `Now listening on`. Para desligar, **Ctrl + C**. O navegador não abre sozinho.

## 2. A pasta Pacotes

O projeto não traz os pacotes: são arquivos de outras pessoas, e o caminho certo é o NuGet. **Prepare a pasta num computador com internet**, no dia anterior:

1. Crie um projeto qualquer e instale o pacote: `dotnet add package Humanizer.Core.pt-BR --version 3.0.10`.
2. Crie uma pasta `Pacotes` no pen drive ou na rede da escola.
3. Copie **os dois** arquivos `.nupkg`. Eles estão na pasta do seu usuário, em `.nuget\packages`:

| De | Arquivo | Tamanho |
|---|---|---|
| `humanizer.core.pt-br\3.0.10` | `humanizer.core.pt-br.3.0.10.nupkg` | 93.610 bytes |
| `humanizer.core\3.0.10` | `humanizer.core.3.0.10.nupkg` | 1.927.272 bytes |

Na sala, com a pasta em `C:\BE\Pacotes`:

```text
dotnet add package Humanizer.Core.pt-BR --version 3.0.10 --source C:\BE\Pacotes
```

- **Copie os dois.** Só com o primeiro, a instalação para em `NU1101: Não é possível encontrar o pacote Humanizer.Core`: falta a dependência. É um bom momento para falar dela.
- A primeira compilação sem internet demora uns **20 segundos** e mostra o aviso `NU1900` (ele não conseguiu procurar problemas de segurança conhecidos). O projeto funciona.
- Num computador que já baixou o pacote uma vez, o comando normal funciona **sem** internet.

## 3. Windows em inglês

O Humanizer usa o idioma do Windows. Para forçar o português, estas linhas vão no começo do `Program.cs`, depois dos `using`:

```csharp
using System.Globalization;

CultureInfo.DefaultThreadCurrentCulture = new CultureInfo("pt-BR");
CultureInfo.DefaultThreadCurrentUICulture = new CultureInfo("pt-BR");
```

## 4. Demonstração "Quem chama quem?"

O projeto está em `../Demonstracao_QuemChama`. Atende em `http://localhost:5080`. Abra `/placar` e olhe a janela preta: a cada pedido, uma linha nova. O roteiro está no Guia do Docente, seção 5.
