namespace AT03_DuasPortas.Paginas
{
    // A lista de endereços da API antiga. Repare: um clique num link é sempre um GET.
    public class PaginaDaApiAntiga
    {
        public static string Montar(int fichas)
        {
            return $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>API antiga do campeonato</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                  <h1>API antiga do campeonato</h1>
                  <table>
                    <tr><th></th><th>O que faz</th><th>Endereço</th></tr>
                    <tr><td>1</td><td>Mostra os times</td><td><a href="/antiga/listarTimes">/antiga/listarTimes</a></td></tr>
                    <tr><td>2</td><td>Mostra o time 1</td><td><a href="/antiga/time?numero=1">/antiga/time?numero=1</a></td></tr>
                    <tr><td>3</td><td>Mostra os jogadores do time 1</td><td><a href="/antiga/jogadoresDoTime1">/antiga/jogadoresDoTime1</a></td></tr>
                    <tr><td>4</td><td>Mostra quem joga no gol</td><td><a href="/antiga/buscarGoleiros">/antiga/buscarGoleiros</a></td></tr>
                    <tr><td>5</td><td>Cria um jogador</td><td>POST /antiga/salvarJogador</td></tr>
                    <tr><td>6</td><td>Muda a posição do jogador 3</td><td><a href="/antiga/mudarPosicao?jogador=3&amp;posicao=Ala">/antiga/mudarPosicao?jogador=3&amp;posicao=Ala</a></td></tr>
                    <tr><td>7</td><td>Apaga o jogador 4</td><td><a href="/antiga/apagarJogador?numero=4">/antiga/apagarJogador?numero=4</a></td></tr>
                    <tr><td>8</td><td>Mostra os times, em XML</td><td><a href="/antiga/timesEmXml">/antiga/timesEmXml</a></td></tr>
                  </table>
                  <p class="contador">Fichas no cadastro: <b>{fichas}</b></p>
                  <p class="rodape">Campeonato, times e pessoas fictícios.</p>
                </body>
                </html>
                """;
        }
    }
}
