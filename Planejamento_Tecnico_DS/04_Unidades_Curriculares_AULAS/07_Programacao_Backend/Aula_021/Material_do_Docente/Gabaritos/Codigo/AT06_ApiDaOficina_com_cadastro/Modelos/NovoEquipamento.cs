using System.ComponentModel.DataAnnotations;

namespace ApiDaOficina.Modelos
{
    // O que se escreve para cadastrar uma máquina
    public class NovoEquipamento
    {
        [Required(ErrorMessage = "Escreva o nome da máquina.")]
        public string Nome { get; set; } = "";

        [Required(ErrorMessage = "Escreva o tipo.")]
        public string Tipo { get; set; } = "";

        [Range(1950, 2027, ErrorMessage = "O ano vai de 1950 a 2027.")]
        public int Ano { get; set; }
    }
}
