namespace ApiDaOficina.Modelos
{
    // O que o operador escreve para abrir uma ordem. O resto é com a API
    public class NovaOrdem
    {
        public string Equipamento { get; set; } = "";
        public string Problema { get; set; } = "";
    }
}
