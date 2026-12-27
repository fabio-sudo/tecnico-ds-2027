namespace AT03_PortalDoCampeonato.Paginas
{
    public class Portal
    {
        public static string Montar()
        {
            return """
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
                  <ul class="menu">
                    <li><a href="/artilharia">Artilharia</a> quem fez mais gols</li>
                    <li><a href="/ao-vivo">Ao vivo</a> o jogo, lance por lance</li>
                    <li><a href="/arquivos">Arquivos</a> regulamento, escudo, vídeo e tabela</li>
                  </ul>
                  <p class="rodape">Campeonato, times e pessoas fictícios.</p>
                </body>
                </html>
                """;
        }
    }
}
