namespace Exemplo_QuemPassouDoLimite.Maquinas
{
    public class Prensa
    {
        public string Nome { get; private set; }
        public int Limite { get; private set; }    // em °C
        public int Leitura { get; private set; }   // em °C
        public int Ano { get; private set; }

        public Prensa(string nome, int limite, int leitura, int ano)
        {
            Nome = nome;
            Limite = limite;
            Leitura = leitura;
            Ano = ano;
        }

        public int CalcularExcesso()
        {
            return Leitura - Limite;
        }
    }
}
