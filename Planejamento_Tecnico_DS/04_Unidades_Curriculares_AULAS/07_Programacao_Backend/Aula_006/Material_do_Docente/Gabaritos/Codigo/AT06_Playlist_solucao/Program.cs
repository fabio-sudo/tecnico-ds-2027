using AT06_Playlist_solucao.Artistas;
using AT06_Playlist_solucao.Musicas;

// AT06 - A playlist do treino: agora dá para pular uma música

Artista mare = new Artista("Banda Maré Alta");
Artista nina = new Artista("Nina Prado");

Musica aquecimento = new Musica("Primeira Volta", mare);
Musica corrida = new Musica("Quilômetro Cinco", nina);
Musica final = new Musica("Última Subida", mare);

aquecimento.Tocar();
aquecimento.Terminar();
final.Tocar();
corrida.Pular();

Musica[] playlist = { aquecimento, corrida, final };

for (int i = 0; i < playlist.Length; i++)
{
    Console.WriteLine(playlist[i].Apresentar());
}
