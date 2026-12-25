using AT06_Playlist_solucao.Artistas;

namespace AT06_Playlist_solucao.Musicas
{
    public class Musica
    {
        public string Titulo { get; private set; }
        public Artista Artista { get; private set; }
        public StatusDaMusica Status { get; private set; }

        public Musica(string titulo, Artista artista)
        {
            Titulo = titulo;
            Artista = artista;
            Status = StatusDaMusica.NaFila;
        }

        public void Tocar()
        {
            if (Status != StatusDaMusica.NaFila)
            {
                throw new InvalidOperationException($"A música {Titulo} está {Status}. Só dá para tocar uma música NaFila.");
            }

            Status = StatusDaMusica.Tocando;
        }

        public void Terminar()
        {
            if (Status != StatusDaMusica.Tocando)
            {
                throw new InvalidOperationException($"A música {Titulo} está {Status}. Só dá para terminar uma música Tocando.");
            }

            Status = StatusDaMusica.Tocada;
        }

        public void Pular()
        {
            if (Status != StatusDaMusica.NaFila)
            {
                throw new InvalidOperationException($"A música {Titulo} está {Status}. Só dá para pular uma música NaFila.");
            }

            Status = StatusDaMusica.Pulada;
        }

        public string Apresentar()
        {
            return $"{Titulo} ({Artista.Nome}): {Status}";
        }
    }
}
