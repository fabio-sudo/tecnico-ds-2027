using AT03_PortalDoCampeonato.Jogadores;

namespace AT03_PortalDoCampeonato.Paginas
{
    public class PaginaDaArtilharia
    {
        static string[] ComEscudo = ["azul", "verde", "laranja", "roxo"];

        public static string Montar(List<Jogador> jogadores)
        {
            string linhas = "";

            foreach (Jogador jogador in jogadores.OrderByDescending(jogador => jogador.Gols))
            {
                string time = jogador.Time.ToLower();
                string escudo = ComEscudo.Contains(time) ? $"<img src=\"/escudos/{time}.svg\" alt=\"\">" : "";
                linhas = linhas + $"    <tr><td>{jogador.Id}</td><td>{Texto.Limpar(jogador.Nome)}</td><td>{escudo}{Mostrar(jogador.Time)}</td>"
                    + $"<td>{Mostrar(jogador.Posicao)}</td><td class=\"gols\">{jogador.Gols}</td></tr>\n";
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
                  <h2>Artilharia</h2>
                  <table>
                    <tr><th>Ficha</th><th>Nome</th><th>Time</th><th>Posição</th><th>Gols</th></tr>
                {linhas}  </table>
                  <p class="rodape">{jogadores.Count} fichas. Mudou alguma coisa pela API? Aperte F5.</p>
                  <p><a href="/">Voltar ao portal</a></p>
                </body>
                </html>
                """;
        }

        static string Mostrar(string texto)
        {
            return texto == "" ? "(vazio)" : Texto.Limpar(texto);
        }
    }
}
