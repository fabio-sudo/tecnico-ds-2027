namespace Exemplo_RedeSocial.Publicacoes
{
    public class Video : Publicacao
    {
        public int Segundos { get; private set; }

        public Video(string autor, int segundos) : base(autor)
        {
            if (segundos < 1)
            {
                throw new ArgumentException($"Duração inválida: {segundos} s. Use 1 ou mais.");
            }

            Segundos = segundos;
        }
    }
}
