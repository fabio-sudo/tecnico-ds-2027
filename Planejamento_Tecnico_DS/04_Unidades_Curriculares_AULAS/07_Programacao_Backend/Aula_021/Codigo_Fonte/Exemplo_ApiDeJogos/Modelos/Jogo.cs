namespace Exemplo_ApiDeJogos.Modelos
{
    // Um jogo da coleção
    public class Jogo
    {
        public int Id { get; private set; }
        public string Nome { get; private set; }
        public string Estilo { get; private set; }
        public int Horas { get; private set; }

        public Jogo(int id, string nome, string estilo, int horas)
        {
            Id = id;
            Nome = nome;
            Estilo = estilo;
            Horas = horas;
        }
    }
}
