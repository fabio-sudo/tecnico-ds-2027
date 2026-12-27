using System.Text.Json;
using AT03_PortalDoCampeonato.Servidor;

namespace AT03_PortalDoCampeonato.Jogadores
{
    public class Cadastro
    {
        List<Jogador> Fichas;
        int Proximo;

        public int Quantos => Fichas.Count;

        public Cadastro(string caminho)
        {
            string texto = File.ReadAllText(caminho);
            Fichas = JsonSerializer.Deserialize<List<Jogador>>(texto, JsonSerializerOptions.Web) ?? new List<Jogador>();
            Proximo = Fichas.Count == 0 ? 1 : Fichas.Max(ficha => ficha.Id) + 1;
        }

        public List<Jogador> Listar(string? time, string? posicao)
        {
            return Fichas.Where(ficha => Combina(ficha.Time, time) && Combina(ficha.Posicao, posicao)).ToList();
        }

        public Jogador Buscar(int id)
        {
            return Fichas.FirstOrDefault(ficha => ficha.Id == id) ?? throw new ErroDoPedido(404, $"Não temos a ficha {id}.");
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

        // Quantos gols, em média, cada jogador do time fez
        public decimal Media(string? time)
        {
            List<Jogador> jogadores = Listar(time, null);

            if (jogadores.Count == 0)
            {
                return 0;
            }

            decimal gols = jogadores.Sum(jogador => jogador.Gols);
            return gols / jogadores.Count;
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
