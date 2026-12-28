using System.ComponentModel.DataAnnotations;

namespace ApiDaOficina.Modelos
{
    // O que o operador escreve para abrir uma ordem. O resto é com a API
    public class NovaOrdem
    {
        [Required(ErrorMessage = "Escreva o equipamento.")]
        public string Equipamento { get; set; } = "";

        [Required(ErrorMessage = "Escreva o problema.")]
        public string Problema { get; set; } = "";
    }
}
