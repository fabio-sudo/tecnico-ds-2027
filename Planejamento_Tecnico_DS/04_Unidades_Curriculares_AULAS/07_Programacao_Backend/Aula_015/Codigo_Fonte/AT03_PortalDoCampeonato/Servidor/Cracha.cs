namespace AT03_PortalDoCampeonato.Servidor
{
    // Quem pede a súmula precisa mostrar um crachá na etiqueta Authorization.
    // Os dois crachás são de mentira, só para a aula. Senha de verdade nunca fica escrita no código: isso é assunto da SA6.
    public class Cracha
    {
        public static void Conferir(HttpContext conversa)
        {
            string etiqueta = conversa.Request.Headers.Authorization.ToString();

            if (etiqueta == "Bearer arbitragem-2027")
            {
                return;
            }

            if (etiqueta == "Bearer torcida-2027")
            {
                throw new ErroDoPedido(403, "Sei quem você é: torcida. Mas a súmula é só da arbitragem.");
            }

            conversa.Response.Headers.WWWAuthenticate = "Bearer";
            throw new ErroDoPedido(401, etiqueta == "" ? "Não sei quem está pedindo. Falta o crachá, na etiqueta Authorization." : "Não conheço este crachá. Confira a etiqueta Authorization.");
        }
    }
}
