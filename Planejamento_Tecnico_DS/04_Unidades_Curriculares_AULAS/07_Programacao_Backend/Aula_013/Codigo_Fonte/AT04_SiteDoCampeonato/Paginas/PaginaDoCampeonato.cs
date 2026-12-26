using AT04_SiteDoCampeonato.Jogos;

namespace AT04_SiteDoCampeonato.Paginas
{
    public class PaginaDoCampeonato
    {
        public static string Montar(List<Jogo> jogos, int visitas)
        {
            string linhas = "";

            foreach (Jogo jogo in jogos)
            {
                linhas = linhas + MontarJogo(jogo);
            }

            return $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>Campeonato do Bairro</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                  <h1>Campeonato do Bairro</h1>
                  <h2>Placar da rodada</h2>
                {linhas}
                  <p class="rodape">Pedidos desta página desde que o servidor ligou: {visitas}</p>
                </body>
                </html>
                """;
        }

        static string MontarJogo(Jogo jogo)
        {
            string casa = Texto.Limpar(jogo.Casa);
            string visitante = Texto.Limpar(jogo.Visitante);

            return $"""
                  <div class="jogo">
                    <img src="/escudos/{casa.ToLower()}.svg" alt="Escudo do {casa}">
                    <span class="time">{casa}</span>
                    <b>{jogo.GolsCasa}</b> x <b>{jogo.GolsVisitante}</b>
                    <span class="time">{visitante}</span>
                    <img src="/escudos/{visitante.ToLower()}.svg" alt="Escudo do {visitante}">
                  </div>

                """;
        }
    }
}
