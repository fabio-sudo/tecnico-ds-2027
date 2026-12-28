using System.ComponentModel.DataAnnotations;

namespace AT07_CompleteOPost.Modelos
{
    // A ficha de inscrição: só o que a pessoa escreve. Id e gols são com a API
    public class NovoJogador
    {
        [Required(ErrorMessage = "Escreva o nome do jogador.")]
        public string Nome { get; set; } = "";

        [Required(ErrorMessage = "Escreva o time.")]
        public string Time { get; set; } = "";

        [Required(ErrorMessage = "Escreva a posição.")]
        public string Posicao { get; set; } = "";
    }
}
