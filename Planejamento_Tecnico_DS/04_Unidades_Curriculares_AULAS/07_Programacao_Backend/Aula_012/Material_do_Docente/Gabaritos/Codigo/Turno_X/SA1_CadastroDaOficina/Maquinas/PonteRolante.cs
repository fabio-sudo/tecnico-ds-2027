namespace SA1_CadastroDaOficina.Maquinas
{
    public class PonteRolante : Equipamento
    {
        const int CargaMaxima = 10000;   // em kg: o que a balança consegue medir

        public int LimiteDeCarga { get; private set; }   // em kg
        public int UltimaCarga { get; private set; }   // em kg

        public PonteRolante(string nome, int limite, int ano) : base(nome, ano)
        {
            if (limite < 1 || limite > CargaMaxima)
            {
                throw new ArgumentException($"Limite inválido na {nome}: {limite} kg. Use de 1 a {CargaMaxima}.");
            }

            LimiteDeCarga = limite;
        }

        public void RegistrarCarga(int carga)
        {
            if (carga < 0 || carga > CargaMaxima)
            {
                throw new ArgumentException($"Carga inválida na {Nome}: {carga} kg. Use de 0 a {CargaMaxima}.");
            }

            UltimaCarga = carga;
        }

        public override string Inspecionar()
        {
            string medidas = $"{UltimaCarga} kg (até {LimiteDeCarga})";

            if (UltimaCarga > LimiteDeCarga)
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
