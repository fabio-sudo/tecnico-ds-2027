namespace Clube_ComIf_solucao.Conferencias
{
    public class Placar : IConferivel
    {
        public string Nome { get; private set; }
        public int Lampadas { get; private set; }
        public int Acesas { get; private set; }

        public Placar(string nome, int lampadas)
        {
            Nome = nome;
            Lampadas = lampadas;
        }

        public void RegistrarAcesas(int acesas)
        {
            Acesas = acesas;
        }

        public string Conferir()
        {
            if (Acesas < Lampadas)
            {
                return $"COM DEFEITO: {Acesas} de {Lampadas} lâmpadas acesas";
            }
            else
            {
                return $"Tudo certo: {Lampadas} lâmpadas acesas";
            }
        }
    }
}
