namespace Clube_ComIf.Espacos
{
    public class Espaco
    {
        public string Nome { get; private set; }
        public string Tipo { get; private set; }   // "quadra" ou "piscina"
        public int Limite { get; private set; }    // na quadra, pessoas; na piscina, a temperatura mínima
        public int Medida { get; private set; }

        public Espaco(string nome, string tipo, int limite)
        {
            Nome = nome;
            Tipo = tipo;
            Limite = limite;
        }

        public void Registrar(int medida)
        {
            Medida = medida;
        }

        public string Conferir()
        {
            if (Tipo == "quadra")
            {
                if (Medida > Limite)
                {
                    return $"LOTADA: {Medida} pessoas (até {Limite})";
                }
                else
                {
                    return $"Tudo certo: {Medida} pessoas (até {Limite})";
                }
            }
            else
            {
                if (Medida < Limite)
                {
                    return $"FRIA: {Medida} °C (mínimo {Limite})";
                }
                else
                {
                    return $"Tudo certo: {Medida} °C (mínimo {Limite})";
                }
            }
        }
    }
}
