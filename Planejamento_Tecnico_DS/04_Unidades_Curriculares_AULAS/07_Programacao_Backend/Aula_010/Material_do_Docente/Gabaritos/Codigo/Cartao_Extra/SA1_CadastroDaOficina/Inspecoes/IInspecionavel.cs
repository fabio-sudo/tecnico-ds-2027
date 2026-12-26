namespace SA1_CadastroDaOficina.Inspecoes
{
    public interface IInspecionavel
    {
        string Nome { get; }
        string Inspecionar();
        bool PrecisaDeAtencao();
    }
}
