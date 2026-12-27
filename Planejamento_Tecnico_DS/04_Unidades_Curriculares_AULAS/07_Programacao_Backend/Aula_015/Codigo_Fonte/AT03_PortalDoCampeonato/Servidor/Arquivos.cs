namespace AT03_PortalDoCampeonato.Servidor
{
    // Cada arquivo sai com uma etiqueta: Content-Type. É ela que diz ao navegador o que ele recebeu.
    public class Arquivos
    {
        public static string DizerTipo(string nome)
        {
            if (nome == "regulamento.txt") return "text/plain; charset=utf-8";
            if (nome == "regulamento.pdf") return "application/pdf";
            if (nome == "escudo.png") return "image/png";
            if (nome == "gol.mp4") return "video/mp4";
            if (nome == "tabela.xlsx") return "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
            if (nome == "escudo-trocado.png") return "text/plain";   // a imagem, com a etiqueta de texto
            throw new ErroDoPedido(404, $"Não temos o arquivo {nome}.");
        }

        public static string DizerArquivo(string nome)
        {
            return nome == "escudo-trocado.png" ? "escudo.png" : nome;
        }
    }
}
