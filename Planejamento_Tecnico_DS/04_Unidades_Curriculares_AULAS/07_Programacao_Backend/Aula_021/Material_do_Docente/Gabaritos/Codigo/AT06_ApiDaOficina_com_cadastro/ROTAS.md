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
| ver as ordens | `GET /api/ordens` | nada | lista todas | 200 e a lista | pronta |
| ver só as ordens abertas | `GET /api/ordens?status=Aberta` | o status, no filtro | separa as que têm esse status | 200 e a lista, mesmo vazia; 400 se o status não existe | pronta |
| ver uma ordem, a 12 | `GET /api/ordens/12` | o número, no caminho | procura pelo número | 200 e a ordem; 404 se não existe | pronta |
| abrir uma ordem | `POST /api/ordens` | o equipamento e o problema, no corpo | confere os dados, dá o número e guarda como Aberta | 201, a ordem criada e o endereço dela; 400 e a mensagem se falta dado | pronta |
| corrigir a ordem 12 inteira | `PUT /api/ordens/12` | o número, no caminho; a ordem inteira, no corpo | confere e troca os dados | 200 e a ordem; 400 se falta dado; 404 se não existe | combinada |
| concluir a ordem 12 | `PATCH /api/ordens/12` | o número, no caminho; status, técnico e data, no corpo | só conclui se há técnico e data | 200 e a ordem; 400 se falta técnico ou data; 404 se não existe | combinada |
| apagar a ordem 15, aberta por engano | `DELETE /api/ordens/15` | o número, no caminho | procura e tira da lista | 204, sem corpo; 404 se não existe | combinada |
