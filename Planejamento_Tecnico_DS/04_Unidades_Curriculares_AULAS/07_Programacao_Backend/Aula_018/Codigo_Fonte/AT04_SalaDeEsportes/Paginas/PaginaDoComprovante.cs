using AT04_SalaDeEsportes.Prova;

namespace AT04_SalaDeEsportes.Paginas
{
    public class PaginaDoComprovante
    {
        public static string Montar(Comprovante comprovante)
        {
            string linhas = "";

            foreach (Anotacao anotacao in comprovante.Anotacoes)
            {
                linhas = linhas + $"<tr><td>{anotacao.Hora}</td><td><b>{anotacao.Metodo}</b> {Texto.Limpar(anotacao.Endereco)}<br><small>{Texto.Limpar(anotacao.Corpo)}</small></td>"
                    + $"<td class=\"numero\">{anotacao.Codigo}</td></tr>\n";
            }

            string dono = comprovante.Nome == "" ? "Falta o seu nome: volte para a página inicial." : $"{comprovante.Nome} · Cartão {comprovante.Cartao}";
            string arquivo = comprovante.Nome == "" ? "" : $"O arquivo está na pasta do projeto: {comprovante.Arquivo}";

            return Texto.Pagina("Comprovante", $"""
                <h1>Comprovante da prova de HTTP</h1>
                <p class="quem">{Texto.Limpar(dono)}</p>
                <table>
                <tr><th>Hora</th><th>O pedido e o corpo</th><th>Código</th></tr>
                {linhas}</table>
                <p class="rodape">Pedidos desde que o servidor foi ligado: {comprovante.Anotacoes.Count}. {Texto.Limpar(arquivo)}</p>
                """);
        }
    }
}
