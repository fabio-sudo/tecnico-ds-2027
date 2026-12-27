namespace AT03_PortalDoCampeonato.Paginas
{
    // A página abre uma conversa (WebSocket) com o servidor e escreve cada lance que chega.
    public class PaginaAoVivo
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
                  <h1>Ao vivo</h1>
                  <ul id="lances" class="menu"></ul>
                  <p class="rodape">Os lances chegam sozinhos. Ninguém aperta F5.</p>
                  <script>
                    const canal = new WebSocket("ws://localhost:5080/ao-vivo/canal");
                    canal.onmessage = aviso => {
                      const linha = document.createElement("li");
                      linha.textContent = aviso.data;
                      document.getElementById("lances").prepend(linha);
                    };
                  </script>
                </body>
                </html>
                """;
        }
    }
}
