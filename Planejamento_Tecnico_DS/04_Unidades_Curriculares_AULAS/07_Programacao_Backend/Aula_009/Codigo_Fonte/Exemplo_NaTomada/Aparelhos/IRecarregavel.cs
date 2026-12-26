namespace Exemplo_NaTomada.Aparelhos
{
    public interface IRecarregavel
    {
        string Nome { get; }
        int CalcularMinutos();   // quanto falta para a carga completa
    }
}
