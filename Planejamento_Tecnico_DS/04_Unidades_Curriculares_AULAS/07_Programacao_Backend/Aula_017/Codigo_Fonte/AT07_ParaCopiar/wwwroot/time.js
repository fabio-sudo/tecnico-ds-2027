// A página pede os dados aos endereços que VOCÊ criou: /placar e /jogadores.
async function montar() {
  const placar = await fetch("/placar");
  document.getElementById("placar").textContent = await placar.text();

  const resposta = await fetch("/jogadores");
  for (const jogador of await resposta.json()) {
    const linha = document.getElementById("elenco").insertRow();
    for (const dado of [jogador.nome, jogador.posicao, jogador.gols]) linha.insertCell().textContent = dado;
  }
}
montar();
