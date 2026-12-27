namespace AT03_DuasPortas.Servidor
{
    // Quem pede escolhe o formato com a etiqueta Accept. Se não escolher, recebe JSON.
    public class Formato
    {
        public static bool QuerXml(HttpRequest pedido)
        {
            string primeiro = pedido.Headers.Accept.ToString().Split(',', ';')[0].Trim().ToLower();
            return primeiro == "application/xml" || primeiro == "text/xml";
        }
    }
}
