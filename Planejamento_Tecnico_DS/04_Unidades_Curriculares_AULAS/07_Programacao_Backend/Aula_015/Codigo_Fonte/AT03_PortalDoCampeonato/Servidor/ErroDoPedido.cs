namespace AT03_PortalDoCampeonato.Servidor
{
    // Um pedido que não dá para atender: leva o código e a explicação.
    public class ErroDoPedido : Exception
    {
        public int Codigo { get; private set; }

        public ErroDoPedido(int codigo, string mensagem) : base(mensagem)
        {
            Codigo = codigo;
        }
    }
}
