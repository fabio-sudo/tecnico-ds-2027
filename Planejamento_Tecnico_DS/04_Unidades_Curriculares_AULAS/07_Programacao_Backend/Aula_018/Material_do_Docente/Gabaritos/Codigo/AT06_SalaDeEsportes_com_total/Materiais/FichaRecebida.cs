namespace AT04_SalaDeEsportes.Materiais
{
    // O que chega no corpo do pedido. O "?" quer dizer: pode não ter vindo.
    // Não existe Id aqui: quem escolhe o número da ficha é o servidor.
    public class FichaRecebida
    {
        public string? Nome { get; set; }
        public string? Esporte { get; set; }
        public int? Armario { get; set; }
        public int? Quantidade { get; set; }

        public bool Vazia => Nome == null && Esporte == null && Armario == null && Quantidade == null;
    }
}
