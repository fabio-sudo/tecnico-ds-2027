namespace SA1_CadastroDaOficina.Maquinas
{
    public class Torno : Equipamento
    {
        const int RotacaoMaxima = 3000;   // em rpm: o que o contador consegue medir

        public int LimiteDeRotacao { get; private set; }   // em rpm
        public int UltimaRotacao { get; private set; }     // em rpm

        public Torno(string nome, int limite, int ano) : base(nome, ano)
        {
            if (limite < 1 || limite > RotacaoMaxima)
            {
                throw new ArgumentException($"Limite inválido no {nome}: {limite} rpm. Use de 1 a {RotacaoMaxima}.");
            }

            LimiteDeRotacao = limite;
        }

        public void RegistrarRotacao(int rotacao)
        {
            if (rotacao < 0 || rotacao > RotacaoMaxima)
            {
                throw new ArgumentException($"Rotação inválida no {Nome}: {rotacao} rpm. Use de 0 a {RotacaoMaxima}.");
            }

            UltimaRotacao = rotacao;
        }

        public string CalcularSituacao()
        {
            if (UltimaRotacao > LimiteDeRotacao)
            {
                return "ACIMA DO LIMITE";
            }
            else
            {
                return "Dentro do limite";
            }
        }
    }
}
