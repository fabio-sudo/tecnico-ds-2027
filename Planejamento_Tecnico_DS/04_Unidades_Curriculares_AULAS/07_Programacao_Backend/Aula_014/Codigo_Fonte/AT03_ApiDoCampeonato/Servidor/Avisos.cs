using Microsoft.AspNetCore.Diagnostics;

namespace AT03_ApiDoCampeonato.Servidor
{
    // Todo erro volta como JSON, com uma frase que ajuda quem pediu.
    public class Avisos
    {
        public static async Task TratarErros(HttpContext conversa, RequestDelegate proximo)
        {
            try
            {
                await proximo(conversa);
            }
            catch (ErroDoPedido erro)
            {
                await Responder(conversa, erro.Codigo, erro.Message);
            }
        }

        public static async Task Escrever(StatusCodeContext aviso)
        {
            HttpContext conversa = aviso.HttpContext;
            int codigo = conversa.Response.StatusCode;
            string mensagem = codigo == 405
                ? $"Este endereço não aceita {conversa.Request.Method}. Ele aceita: {conversa.Response.Headers.Allow}."
                : $"Não temos o endereço {conversa.Request.Path}.";
            await Responder(conversa, codigo, mensagem);
        }

        static async Task Responder(HttpContext conversa, int codigo, string mensagem)
        {
            conversa.Response.StatusCode = codigo;
            await conversa.Response.WriteAsJsonAsync(new { erro = mensagem });
        }
    }
}
