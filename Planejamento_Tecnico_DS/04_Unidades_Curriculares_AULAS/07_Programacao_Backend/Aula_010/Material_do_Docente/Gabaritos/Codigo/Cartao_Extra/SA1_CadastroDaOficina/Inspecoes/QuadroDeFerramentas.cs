namespace SA1_CadastroDaOficina.Inspecoes
{
    public class QuadroDeFerramentas : IInspecionavel
    {
        public string Nome { get; private set; }
        public int Ganchos { get; private set; }      // um para cada ferramenta
        public int Penduradas { get; private set; }   // as que estavam no lugar

        public QuadroDeFerramentas(string nome, int ganchos)
        {
            if (ganchos < 1)
            {
                throw new ArgumentException($"Quadro inválido, {nome}: {ganchos} ganchos. Use 1 ou mais.");
            }

            Nome = nome;
            Ganchos = ganchos;
        }

        public void RegistrarContagem(int penduradas)
        {
            if (penduradas < 0 || penduradas > Ganchos)
            {
                throw new ArgumentException($"Contagem inválida no {Nome}: {penduradas} ferramentas. Use de 0 a {Ganchos}.");
            }

            Penduradas = penduradas;
        }

        public bool PrecisaDeAtencao()
        {
            return Penduradas < Ganchos;
        }

        public string Inspecionar()
        {
            if (PrecisaDeAtencao())
            {
                return $"INCOMPLETO: {Penduradas} de {Ganchos} ferramentas";
            }
            else
            {
                return $"Completo: {Penduradas} de {Ganchos} ferramentas";
            }
        }
    }
}
