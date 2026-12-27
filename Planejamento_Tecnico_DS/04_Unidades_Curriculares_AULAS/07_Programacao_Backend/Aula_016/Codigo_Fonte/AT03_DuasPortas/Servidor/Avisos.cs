using System.Diagnostics;
using Microsoft.AspNetCore.Diagnostics;

namespace AT03_DuasPortas.Servidor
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
            catch (Exception erro)
            {
                // Um erro do nosso código. Quem pediu recebe só um aviso; o detalhe fica nesta janela, para quem cuida do servidor.
                StackFrame? onde = new StackTrace(erro, true).GetFrames().FirstOrDefault(passo => passo.GetFileName() != null);
                conversa.Items["fez"] = $"ERRO NOSSO: {erro.GetType().Name} em {Path.GetFileName(onde?.GetFileName())}, linha {onde?.GetFileLineNumber()}";
                await Responder(conversa, 500, "O servidor teve um problema. Não foi o seu pedido: quem cuida do portal já foi avisado.");
            }
        }

        public static async Task Escrever(StatusCodeContext aviso)
        {
            HttpContext conversa = aviso.HttpContext;
            int codigo = conversa.Response.StatusCode;
            string mensagem = codigo == 405
                ? $"Este endereço não aceita {conversa.Request.Method}. Ele aceita: {conversa.Response.Headers.Allow}."
                : $"Não temos o endereço {conversa.Request.Path}. As coisas daqui são times e jogadores.";
            await Responder(conversa, codigo, mensagem);
        }

        static async Task Responder(HttpContext conversa, int codigo, string mensagem)
        {
            conversa.Response.StatusCode = codigo;
            await conversa.Response.WriteAsJsonAsync(new { erro = mensagem });
        }
    }
}
