# Tabela de rotas da API da oficina

É o combinado entre a API e quem vai usar a API. Mudou o combinado? Mude esta tabela **antes** do código.

## As regras

- Todo endereço começa com `/api`.
- O endereço diz a coisa, no plural. O método diz a ação.
- Uma só: o número vai no caminho. Algumas: o filtro vai depois do `?`.
- O status de uma ordem é `Aberta`, `EmAndamento` ou `Concluida`.

## As rotas

| Para... | Método e endereço | Entra | O que a API faz | Sai | Situação |
|---|---|---|---|---|---|
| ver os equipamentos | `GET /api/equipamentos` | nada | lista todos | 200 e a lista | pronta |
| ver as ordens | `GET /api/ordens` | nada | lista todas | 200 e a lista | combinada |
| ver só as ordens abertas | ______ | ______ | ______ | ______ | combinada |
| ver uma ordem, a 12 | ______ | ______ | ______ | ______ | combinada |
| abrir uma ordem | ______ | ______ | ______ | ______ | combinada |
| corrigir a ordem 12 inteira | ______ | ______ | ______ | ______ | combinada |
| concluir a ordem 12 | ______ | ______ | ______ | ______ | combinada |
| apagar a ordem 15, aberta por engano | ______ | ______ | ______ | ______ | combinada |
