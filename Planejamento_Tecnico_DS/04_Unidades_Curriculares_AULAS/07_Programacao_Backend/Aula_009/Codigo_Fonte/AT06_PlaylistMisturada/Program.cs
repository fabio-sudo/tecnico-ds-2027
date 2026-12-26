using AT06_PlaylistMisturada.Faixas;

// AT06 - A playlist misturada

List<Faixa> playlist = new List<Faixa>();
playlist.Add(new Faixa("Chuva no telhado", "música"));
playlist.Add(new Faixa("Histórias do vestiário", "podcast"));
playlist.Add(new Faixa("Recado da Nina", "áudio"));

foreach (Faixa faixa in playlist)
{
    Console.WriteLine($"{faixa.Titulo}: {faixa.Tocar()}");
}
