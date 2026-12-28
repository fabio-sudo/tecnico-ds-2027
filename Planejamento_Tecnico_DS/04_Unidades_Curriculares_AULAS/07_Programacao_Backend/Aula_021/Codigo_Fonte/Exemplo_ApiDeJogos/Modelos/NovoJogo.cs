using System.ComponentModel.DataAnnotations;

namespace Exemplo_ApiDeJogos.Modelos
{
    // O que a pessoa escreve para guardar um jogo na coleção
    public class NovoJogo
    {
        [Required(ErrorMessage = "Escreva o nome do jogo.")]
        public string Nome { get; set; } = "";

        [Required(ErrorMessage = "Escreva o estilo.")]
        public string Estilo { get; set; } = "";
    }
}
