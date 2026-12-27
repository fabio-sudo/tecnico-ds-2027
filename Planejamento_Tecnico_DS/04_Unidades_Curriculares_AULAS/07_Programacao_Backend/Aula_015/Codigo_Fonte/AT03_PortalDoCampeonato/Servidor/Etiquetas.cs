using System.Text;
using Microsoft.Net.Http.Headers;
using AT03_PortalDoCampeonato.Jogadores;

namespace AT03_PortalDoCampeonato.Servidor
{
    // Lê as etiquetas (cabeçalhos) do pedido.
    public class Etiquetas
    {
        static string[] Conhecidas = ["Host", "User-Agent", "Accept", "Accept-Language", "Content-Type", "Authorization"];

        // O que chegou, sem mudar nada. As etiquetas que não são assunto de hoje só entram na conta.
        public static Dictionary<string, string> Espelhar(HttpRequest pedido)
        {
            Dictionary<string, string> espelho = new Dictionary<string, string>();
            espelho["Método"] = pedido.Method;

            foreach (string nome in Conhecidas)
            {
                espelho[nome] = pedido.Headers.ContainsKey(nome) ? pedido.Headers[nome].ToString() : "(não veio)";
            }

            espelho["Outras"] = pedido.Headers.Keys.Count(nome => !Conhecidas.Contains(nome, StringComparer.OrdinalIgnoreCase)).ToString();
            return espelho;
        }

        // Accept: text/csv
        public static bool QuerPlanilha(HttpRequest pedido)
        {
            return pedido.GetTypedHeaders().Accept.Any(tipo => tipo.MediaType == "text/csv");
        }

        public static string FazerCsv(List<Jogador> jogadores)
        {
            StringBuilder texto = new StringBuilder("ficha;nome;time;posicao;gols\n");

            foreach (Jogador jogador in jogadores)
            {
                texto.Append($"{jogador.Id};{jogador.Nome};{jogador.Time};{jogador.Posicao};{jogador.Gols}\n");
            }

            return texto.ToString();
        }

        // Accept-Language: o primeiro idioma da lista que nós sabemos. Se não souber nenhum, português.
        public static string EscolherIdioma(HttpRequest pedido)
        {
            foreach (StringWithQualityHeaderValue pedida in pedido.GetTypedHeaders().AcceptLanguage.OrderByDescending(pedida => pedida.Quality ?? 1))
            {
                string idioma = pedida.Value.ToString().Split('-')[0].ToLower();

                if (idioma == "pt" || idioma == "en" || idioma == "es")
                {
                    return idioma;
                }
            }

            return "pt";
        }

        public static string Aviso(string idioma)
        {
            if (idioma == "en") return "The Saturday games start at 9 am.";
            if (idioma == "es") return "Los partidos del sábado empiezan a las 9.";
            return "Os jogos de sábado começam às 9h.";
        }
    }
}
