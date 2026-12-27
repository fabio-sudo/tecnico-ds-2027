using System.Text.RegularExpressions;
using System.Xml;
using System.Xml.Linq;
using AT03_DuasPortas.Campeonato;

namespace AT03_DuasPortas.Servidor
{
    // Escreve os objetos como XML e lê o XML que chega no corpo do pedido.
    public class Xml
    {
        public static string Escrever(XElement raiz)
        {
            return "<?xml version=\"1.0\" encoding=\"utf-8\"?>" + Environment.NewLine + raiz;
        }

        public static XElement Montar(object dado)
        {
            if (dado is Time time)
            {
                return new XElement("time",
                    new XAttribute("id", time.Id),
                    new XElement("nome", time.Nome),
                    new XElement("pontos", time.Pontos),
                    new XElement("inscrito", time.Inscrito),
                    new XElement("cores", time.Cores.Select(cor => new XElement("cor", cor))));
            }

            if (dado is Jogador jogador)
            {
                return new XElement("jogador",
                    new XAttribute("id", jogador.Id),
                    new XElement("nome", jogador.Nome),
                    new XElement("time", jogador.Time),
                    new XElement("posicao", jogador.Posicao),
                    new XElement("gols", jogador.Gols));
            }

            if (dado is List<Time> times) return new XElement("times", times.Select(Montar));
            if (dado is List<Jogador> jogadores) return new XElement("jogadores", jogadores.Select(Montar));
            throw new ArgumentException("Não sei escrever este dado em XML.");
        }

        // Um <jogador>, ou vários dentro de <jogadores>
        public static List<FichaRecebida> LerFichas(string texto)
        {
            XElement raiz = Abrir(texto);

            if (raiz.Name == "jogador") return [LerFicha(raiz)];
            if (raiz.Name == "jogadores" && raiz.Elements("jogador").Any()) return raiz.Elements("jogador").Select(LerFicha).ToList();
            throw new ErroDoPedido(400, $"A tag de fora é <{raiz.Name}>. Aqui ela deve ser <jogador>, ou <jogadores> com as fichas dentro.");
        }

        static FichaRecebida LerFicha(XElement jogador)
        {
            string? gols = jogador.Element("gols")?.Value.Trim();

            // No XML, tudo chega como texto. Quem confere se é número é o programa.
            if (gols != null && !int.TryParse(gols, out _))
            {
                throw new ErroDoPedido(400, $"A tag <gols> traz \"{gols}\", e isso não é um número inteiro.");
            }

            return new FichaRecebida
            {
                Nome = jogador.Element("nome")?.Value.Trim(),
                Time = jogador.Element("time")?.Value.Trim(),
                Posicao = jogador.Element("posicao")?.Value.Trim(),
                Gols = gols == null ? null : int.Parse(gols)
            };
        }

        public static XElement Abrir(string texto)
        {
            try
            {
                return XDocument.Parse(texto.Trim()).Root!;
            }
            catch (XmlException erro)
            {
                throw new ErroDoPedido(400, Explicar(erro));
            }
        }

        // As mensagens do .NET vêm em inglês. Aqui, os erros mais comuns ganham uma frase em português.
        static string Explicar(XmlException erro)
        {
            Match tags = Regex.Match(erro.Message, "'(.+?)' start tag on line (\\d+) .*end tag of '(.+?)'");

            if (tags.Success)
            {
                string abriu = tags.Groups[1].Value, linha = tags.Groups[2].Value, fechou = tags.Groups[3].Value;

                return abriu.ToLower() == fechou.ToLower()
                    ? $"Linha {linha}: abriu <{abriu}> e fechou </{fechou}>. No XML, maiúscula e minúscula são diferentes."
                    : $"A tag <{abriu}> abriu na linha {linha} e não fechou.";
            }

            if (erro.Message.Contains("multiple root")) return $"Linha {erro.LineNumber}: começou outra tag de fora. Um XML tem uma só, que abraça todo o resto.";
            if (erro.Message.Contains("EntityName") || erro.Message.Contains("entity")) return $"Linha {erro.LineNumber}: há um & solto. No XML, ele se escreve &amp;.";
            if (erro.Message.Contains("not closed")) return "O texto acabou, e ainda há tag aberta.";
            if (erro.Message.Contains("expected token is '\"'")) return $"Linha {erro.LineNumber}: o valor de um atributo vai sempre entre aspas.";
            return $"O XML tem um erro na linha {erro.LineNumber}. Confira se toda tag que abre também fecha.";
        }
    }
}
