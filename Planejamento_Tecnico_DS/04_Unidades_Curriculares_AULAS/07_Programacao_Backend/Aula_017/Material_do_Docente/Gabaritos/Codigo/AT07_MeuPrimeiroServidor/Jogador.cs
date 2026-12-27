// Um jogador do time. É a mesma ideia das fichas que você já escreveu.
public class Jogador
{
    public string Nome { get; private set; }
    public string Posicao { get; private set; }
    public int Gols { get; private set; }

    public Jogador(string nome, string posicao, int gols)
    {
        Nome = nome;
        Posicao = posicao;
        Gols = gols;
    }
}
