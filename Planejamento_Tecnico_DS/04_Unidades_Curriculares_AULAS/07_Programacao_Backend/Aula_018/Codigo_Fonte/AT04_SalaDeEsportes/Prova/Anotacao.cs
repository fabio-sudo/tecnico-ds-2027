namespace AT04_SalaDeEsportes.Prova
{
    // Um pedido que chegou à API, como vai para o comprovante.
    public class Anotacao
    {
        public string Hora { get; private set; }
        public string Metodo { get; private set; }
        public string Endereco { get; private set; }
        public string Corpo { get; private set; }
        public int Codigo { get; private set; }

        public Anotacao(string metodo, string endereco, string corpo, int codigo)
        {
            Hora = DateTime.Now.ToString("HH:mm:ss");
            Metodo = metodo;
            Endereco = endereco;
            Corpo = corpo;
            Codigo = codigo;
        }
    }
}
