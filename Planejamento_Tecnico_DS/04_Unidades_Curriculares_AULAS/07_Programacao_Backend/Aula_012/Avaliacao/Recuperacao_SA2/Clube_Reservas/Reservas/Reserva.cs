namespace Clube_Reservas.Reservas
{
    public class Reserva
    {
        public int Numero { get; private set; }
        public string Espaco { get; private set; }
        public string Pessoa { get; private set; }
        public bool Paga { get; private set; }

        public Reserva(int numero, string espaco, string pessoa)
        {
            Numero = numero;
            Espaco = espaco;
            Pessoa = pessoa;
        }

        public void Pagar()
        {
            Paga = true;
        }
    }
}
