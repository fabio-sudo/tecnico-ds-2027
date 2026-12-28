using System.Text.Json;
using AT04_SalaDeEsportes.Servidor;

namespace AT04_SalaDeEsportes.Materiais
{
    public class Cadastro
    {
        List<Material> Fichas;
        int Proximo;

        public Cadastro(string caminho)
        {
            string texto = File.ReadAllText(caminho);
            Fichas = JsonSerializer.Deserialize<List<Material>>(texto, JsonSerializerOptions.Web) ?? new List<Material>();
            Proximo = Fichas.Count == 0 ? 1 : Fichas.Max(ficha => ficha.Id) + 1;
        }

        public List<Material> Listar(string? esporte, string? armario)
        {
            return Fichas.Where(ficha => Combina(ficha.Esporte, esporte) && Combina(ficha.Armario.ToString(), armario)).ToList();
        }

        public Material Buscar(int id)
        {
            return Fichas.FirstOrDefault(ficha => ficha.Id == id) ?? throw new ErroDoPedido(404, $"Não temos a ficha {id}.");
        }

        public Material Criar(FichaRecebida ficha)
        {
            Conferir(ficha, true);
            Material novo = new Material { Id = Proximo };
            Preencher(novo, ficha);
            Fichas.Add(novo);
            Proximo = Proximo + 1;   // um número apagado não volta a ser usado
            return novo;
        }

        public Material TrocarTudo(int id, FichaRecebida ficha)
        {
            Material material = Buscar(id);
            Conferir(ficha, true);
            Preencher(material, ficha);
            return material;
        }

        public Material TrocarParte(int id, FichaRecebida ficha)
        {
            Material material = Buscar(id);
            Conferir(ficha, false);
            material.Nome = ficha.Nome ?? material.Nome;
            material.Esporte = ficha.Esporte ?? material.Esporte;
            material.Armario = ficha.Armario ?? material.Armario;
            material.Quantidade = ficha.Quantidade ?? material.Quantidade;
            return material;
        }

        public void Apagar(int id)
        {
            Fichas.Remove(Buscar(id));
        }

        // a ficha inteira: o que não veio fica vazio, ou zero
        static void Preencher(Material material, FichaRecebida ficha)
        {
            material.Nome = ficha.Nome ?? "";
            material.Esporte = ficha.Esporte ?? "";
            material.Armario = ficha.Armario ?? 0;
            material.Quantidade = ficha.Quantidade ?? 0;
        }

        static void Conferir(FichaRecebida ficha, bool inteira)
        {
            if (!inteira && ficha.Vazia)
            {
                throw new ErroDoPedido(400, "O corpo não tem nenhum campo da ficha: nome, esporte, armario ou quantidade.");
            }

            if (inteira && ficha.Nome == null || ficha.Nome != null && ficha.Nome.Trim() == "")
            {
                throw new ErroDoPedido(400, "Falta o nome. Sem nome, não há ficha.");
            }

            if (ficha.Quantidade < 0)
            {
                throw new ErroDoPedido(400, "A quantidade não pode ser menor que zero.");
            }
        }

        static bool Combina(string valor, string? filtro)
        {
            return string.IsNullOrWhiteSpace(filtro) || valor.Equals(filtro.Trim(), StringComparison.CurrentCultureIgnoreCase);
        }
    }
}
