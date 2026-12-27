using System.Text.Json;
using AT03_DuasPortas.Servidor;

namespace AT03_DuasPortas.Campeonato
{
    public class Cadastro
    {
        List<Time> Times;
        List<Jogador> Fichas;
        int Proximo;

        public int Quantos => Fichas.Count;

        public Cadastro(string pasta)
        {
            Times = Carregar<Time>(Path.Combine(pasta, "times.json"));
            Fichas = Carregar<Jogador>(Path.Combine(pasta, "jogadores.json"));
            Proximo = Fichas.Count == 0 ? 1 : Fichas.Max(ficha => ficha.Id) + 1;
        }

        static List<T> Carregar<T>(string caminho)
        {
            return JsonSerializer.Deserialize<List<T>>(File.ReadAllText(caminho), JsonSerializerOptions.Web) ?? new List<T>();
        }

        public List<Time> ListarTimes()
        {
            return Times;
        }

        public Time BuscarTime(int id)
        {
            return Times.FirstOrDefault(time => time.Id == id) ?? throw new ErroDoPedido(404, $"Não temos o time {id}.");
        }

        public List<Jogador> JogadoresDoTime(int id, string? posicao)
        {
            return Listar(BuscarTime(id).Nome, posicao);
        }

        public List<Jogador> Listar(string? time, string? posicao)
        {
            return Fichas.Where(ficha => Combina(ficha.Time, time) && Combina(ficha.Posicao, posicao)).ToList();
        }

        public Jogador Buscar(int id)
        {
            return Fichas.FirstOrDefault(ficha => ficha.Id == id) ?? throw new ErroDoPedido(404, $"Não temos a ficha {id}.");
        }

        // Confere todas antes de criar a primeira: ou entram todas, ou nenhuma
        public List<Jogador> CriarTodos(List<FichaRecebida> fichas)
        {
            fichas.ForEach(ficha => Conferir(ficha, true));
            return fichas.Select(Criar).ToList();
        }

        public Jogador Criar(FichaRecebida ficha)
        {
            Conferir(ficha, true);
            Jogador novo = new Jogador { Id = Proximo };
            Preencher(novo, ficha);
            Fichas.Add(novo);
            Proximo = Proximo + 1;   // um número apagado não volta a ser usado
            return novo;
        }

        public Jogador TrocarTudo(int id, FichaRecebida ficha)
        {
            Jogador jogador = Buscar(id);
            Conferir(ficha, true);
            Preencher(jogador, ficha);
            return jogador;
        }

        public Jogador TrocarParte(int id, FichaRecebida ficha)
        {
            Jogador jogador = Buscar(id);
            Conferir(ficha, false);
            jogador.Nome = ficha.Nome ?? jogador.Nome;
            jogador.Time = ficha.Time ?? jogador.Time;
            jogador.Posicao = ficha.Posicao ?? jogador.Posicao;
            jogador.Gols = ficha.Gols ?? jogador.Gols;
            return jogador;
        }

        public void Apagar(int id)
        {
            Fichas.Remove(Buscar(id));
        }

        // a ficha inteira: o que não veio fica vazio, ou zero
        static void Preencher(Jogador jogador, FichaRecebida ficha)
        {
            jogador.Nome = ficha.Nome ?? "";
            jogador.Time = ficha.Time ?? "";
            jogador.Posicao = ficha.Posicao ?? "";
            jogador.Gols = ficha.Gols ?? 0;
        }

        static void Conferir(FichaRecebida ficha, bool inteira)
        {
            if (!inteira && ficha.DizerCampos() == "")
            {
                throw new ErroDoPedido(400, "O corpo não tem nenhum campo da ficha: nome, time, posicao ou gols.");
            }

            if (inteira && ficha.Nome == null || ficha.Nome != null && ficha.Nome.Trim() == "")
            {
                throw new ErroDoPedido(400, "Falta o nome. Sem nome, não há ficha.");
            }

            if (ficha.Gols < 0)
            {
                throw new ErroDoPedido(400, "Os gols não podem ser menores que zero.");
            }
        }

        static bool Combina(string valor, string? filtro)
        {
            return string.IsNullOrWhiteSpace(filtro) || valor.Equals(filtro.Trim(), StringComparison.CurrentCultureIgnoreCase);
        }
    }
}
