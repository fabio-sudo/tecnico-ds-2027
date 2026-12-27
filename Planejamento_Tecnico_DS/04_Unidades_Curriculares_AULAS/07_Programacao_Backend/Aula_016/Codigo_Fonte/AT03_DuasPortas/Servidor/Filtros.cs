namespace AT03_DuasPortas.Servidor
{
    // O que vem depois do ? é filtro. Um filtro que não existe é avisado, e não ignorado.
    public class Filtros
    {
        public static void Conferir(HttpRequest pedido, params string[] conhecidos)
        {
            foreach (string nome in pedido.Query.Keys)
            {
                if (!conhecidos.Contains(nome, StringComparer.OrdinalIgnoreCase))
                {
                    throw new ErroDoPedido(400, $"Não existe o filtro {nome} neste endereço. Quer um só? O número vai no caminho, depois de uma barra.");
                }
            }
        }
    }
}
