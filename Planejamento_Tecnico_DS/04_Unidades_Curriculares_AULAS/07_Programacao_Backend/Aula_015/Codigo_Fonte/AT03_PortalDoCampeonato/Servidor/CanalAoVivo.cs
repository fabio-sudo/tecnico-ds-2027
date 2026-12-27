using System.Net.WebSockets;
using System.Text;

namespace AT03_PortalDoCampeonato.Servidor
{
    // Manda um lance a cada 3 segundos, enquanto a página estiver aberta.
    public class CanalAoVivo
    {
        static string[] Lances = ["Começou: Laranja x Roxo", "Falta para o Roxo", "Iara chuta, e Enzo defende", "GOL do Roxo! Iara", "Fim do primeiro tempo"];

        public static async Task Contar(WebSocket canal)
        {
            try
            {
                for (int i = 0; canal.State == WebSocketState.Open; i++)
                {
                    string lance = Lances[i % Lances.Length];
                    await canal.SendAsync(Encoding.UTF8.GetBytes(lance), WebSocketMessageType.Text, true, CancellationToken.None);
                    await Task.Delay(3000);
                }
            }
            catch (WebSocketException)
            {
                // a página foi fechada: a conversa acabou
            }
        }
    }
}
