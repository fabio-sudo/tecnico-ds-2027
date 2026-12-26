namespace SA1_CadastroDaOficina.Maquinas
{
    public class Torno : Equipamento
    {
        const int RotacaoMaxima = 3000;   // em rpm: o que o contador consegue medir
        const int DesgasteMaximo = 80;   // em %: passou disso, a ferramenta de corte é trocada
        public int Desgaste { get; private set; }   // em %: 0 é ferramenta nova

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

        public void RegistrarDesgaste(int desgaste)
        {
            if (desgaste < 0 || desgaste > 100)
            {
                throw new ArgumentException($"Desgaste inválido no {Nome}: {desgaste}%. Use de 0 a 100.");
            }

            Desgaste = desgaste;
        }

        public override bool PrecisaDeAtencao()
        {
            return UltimaRotacao > LimiteDeRotacao || Desgaste > DesgasteMaximo;
        }

        public override string Inspecionar()
        {
            string medidas = $"{UltimaRotacao} rpm (até {LimiteDeRotacao}), ferramenta {Desgaste}% gasta (até {DesgasteMaximo})";

            if (PrecisaDeAtencao())
            {
                return $"ACIMA DO LIMITE: {medidas}";
            }
            else
            {
                return $"Dentro do limite: {medidas}";
            }
        }
    }
}
