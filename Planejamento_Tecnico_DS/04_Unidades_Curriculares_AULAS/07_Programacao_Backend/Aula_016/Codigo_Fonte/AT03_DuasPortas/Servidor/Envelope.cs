using System.Xml.Linq;
using AT03_DuasPortas.Campeonato;

namespace AT03_DuasPortas.Servidor
{
    // Uma amostra de SOAP: o pedido e a resposta são cartas em XML, dentro de um envelope. A ação está escrita na carta.
    public class Envelope
    {
        static XNamespace Soap = "http://schemas.xmlsoap.org/soap/envelope/";

        public static XElement Abrir(string texto)
        {
            XElement envelope = Xml.Abrir(texto);

            return envelope.Element(Soap + "Body")?.Elements().FirstOrDefault()
                ?? throw new ErroDoPedido(400, "Isto não é um envelope: falta o Body com uma ação dentro.");
        }

        public static XElement Atender(XElement pedido, Cadastro cadastro)
        {
            if (pedido.Name.LocalName == "ListarTimes")
            {
                return new XElement("ListarTimesResposta", Xml.Montar(cadastro.ListarTimes()));
            }

            if (pedido.Name.LocalName == "BuscarTime")
            {
                int.TryParse(pedido.Element("numero")?.Value, out int numero);
                return new XElement("BuscarTimeResposta", Xml.Montar(cadastro.BuscarTime(numero)));
            }

            throw new ErroDoPedido(400, $"Não conheço a ação {pedido.Name.LocalName}. Conheço ListarTimes e BuscarTime.");
        }

        public static XElement Falha(string motivo)
        {
            return new XElement(Soap + "Fault", new XElement("faultcode", "soap:Client"), new XElement("faultstring", motivo));
        }

        public static string Fechar(XElement resposta)
        {
            return Xml.Escrever(new XElement(Soap + "Envelope", new XAttribute(XNamespace.Xmlns + "soap", Soap), new XElement(Soap + "Body", resposta)));
        }
    }
}
