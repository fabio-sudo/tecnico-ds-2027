using AT06_PlaylistMisturada_solucao.Faixas;

// AT06 - A playlist misturada

List<Faixa> playlist = new List<Faixa>();
playlist.Add(new Musica("Chuva no telhado"));
playlist.Add(new Podcast("Histórias do vestiário"));
playlist.Add(new Audio("Recado da Nina"));

foreach (Faixa faixa in playlist)
{
    Console.WriteLine($"{faixa.Titulo}: {faixa.Tocar()}");
}
