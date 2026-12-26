namespace AT01_ProjetoParaLer.Personagens
{
    public class Chef : Personagem
    {
        public string Prato { get; private set; }

        public Chef(string nome, string prato) : base(nome)
        {
            Prato = prato;
        }

        public override string Agir()
        {
            GastarEnergia(30);
            return $"prepara {Prato} e prova o sal";
        }
    }
}
