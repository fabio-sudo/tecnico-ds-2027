using AT05_OficinaNaWeb.Ordens;

namespace AT05_OficinaNaWeb.Paginas
{
    public class PaginaDaOficina
    {
        public static string Montar(List<Ordem> ordens)
        {
            int falta = ordens.Where(ordem => ordem.Status != "Concluida").Sum(ordem => ordem.CalcularMinutos());
            string linhas = "";

            foreach (Ordem ordem in ordens)
            {
                linhas = linhas + $"    <tr><td><a href=\"/ordens/{ordem.Numero}\">{ordem.Numero}</a></td><td>{Texto.Limpar(ordem.Equipamento)}</td>"
                    + $"<td>{ordem.DescreverStatus()}</td><td>{Texto.Limpar(ordem.Tecnico)}</td><td>{ordem.CalcularMinutos()} min</td></tr>\n";
            }

            return Moldura("Ordens de serviço", $"""
                  <p class="falta">Falta fazer: <b>{falta} min</b></p>
                  <table>
                    <tr><th>Ordem</th><th>Equipamento</th><th>Status</th><th>Técnico</th><th>Tempo</th></tr>
                {linhas}  </table>
                """);
        }

        public static string MontarOrdem(Ordem ordem)
        {
            string itens = "";

            foreach (Servico servico in ordem.Servicos)
            {
                itens = itens + $"    <li>{Texto.Limpar(servico.Descricao)}: {servico.Minutos} min</li>\n";
            }

            return Moldura($"Ordem {ordem.Numero}", $"""
                  <p>{Texto.Limpar(ordem.Equipamento)} · {ordem.DescreverStatus()} · {Texto.Limpar(ordem.Tecnico)}</p>
                  <ul>
                {itens}  </ul>
                  <p class="falta">Total: <b>{ordem.CalcularMinutos()} min</b></p>
                  <p><a href="/">Voltar</a></p>
                """);
        }

        static string Moldura(string titulo, string miolo)
        {
            return $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>Oficina Horizonte</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                  <h1><img src="/engrenagem.svg" alt=""> Oficina Horizonte</h1>
                  <h2>{titulo}</h2>
                {miolo}
                </body>
                </html>
                """;
        }
    }
}
