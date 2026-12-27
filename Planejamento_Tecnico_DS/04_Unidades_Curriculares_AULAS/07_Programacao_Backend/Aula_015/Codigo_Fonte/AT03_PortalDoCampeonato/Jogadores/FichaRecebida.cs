namespace AT03_PortalDoCampeonato.Jogadores
{
    // O que chega no corpo do pedido. O "?" quer dizer: pode não ter vindo.
    // Não existe Id aqui: quem escolhe o número da ficha é o servidor.
    public class FichaRecebida
    {
        public string? Nome { get; set; }
        public string? Time { get; set; }
        public string? Posicao { get; set; }
        public int? Gols { get; set; }

        public string DizerCampos()
        {
            List<string> campos = new List<string>();

            if (Nome != null) campos.Add("nome");
            if (Time != null) campos.Add("time");
            if (Posicao != null) campos.Add("posicao");
            if (Gols != null) campos.Add("gols");

            return string.Join(", ", campos);
        }
    }
}
