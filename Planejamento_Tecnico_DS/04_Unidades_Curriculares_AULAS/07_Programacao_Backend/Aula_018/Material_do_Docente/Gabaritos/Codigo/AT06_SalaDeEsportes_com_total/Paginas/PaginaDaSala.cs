using AT04_SalaDeEsportes.Materiais;
using AT04_SalaDeEsportes.Prova;

namespace AT04_SalaDeEsportes.Paginas
{
    public class PaginaDaSala
    {
        public static string Montar(Comprovante comprovante, List<Material> materiais)
        {
            if (comprovante.Nome == "")
            {
                return Texto.Pagina("Sala de esportes", """
                    <h1>Sala de esportes</h1>
                    <form method="post" action="/comecar">
                      <label>O seu nome <input name="nome" required maxlength="60" autocomplete="off" autofocus></label>
                      <label>O seu cartão <select name="cartao" required><option value="">escolha</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option></select></label>
                      <button>Começar</button>
                    </form>
                    <p class="rodape">O nome vai para o comprovante da prova, num arquivo deste computador.</p>
                    """);
            }

            string linhas = "";

            foreach (Material material in materiais)
            {
                linhas = linhas + $"<tr><td>{material.Id}</td><td>{Texto.Limpar(material.Nome)}</td><td>{Mostrar(material.Esporte)}</td>"
                    + $"<td>{material.Armario}</td><td class=\"numero\">{material.Quantidade}</td></tr>\n";
            }

            return Texto.Pagina("Sala de esportes", $"""
                <h1>Sala de esportes</h1>
                <p class="quem">{Texto.Limpar(comprovante.Nome)} · Cartão {Texto.Limpar(comprovante.Cartao)} · <a href="/comprovante" target="_blank">ver o meu comprovante</a></p>
                <table>
                <tr><th>Ficha</th><th>Nome</th><th>Esporte</th><th>Armário</th><th>Quantidade</th></tr>
                {linhas}</table>
                <p class="rodape">{materiais.Count} fichas. Mudou alguma coisa pela API? Aperte F5.</p>
                """);
        }

        static string Mostrar(string texto)
        {
            return texto == "" ? "(vazio)" : Texto.Limpar(texto);
        }
    }
}
