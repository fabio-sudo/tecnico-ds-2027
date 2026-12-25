namespace Exemplo_GrupoDaTurma.Conversas
{
    public class Grupo
    {
        public string Nome { get; private set; }
        public List<Pessoa> Pessoas { get; private set; }
        public List<Mensagem> Mensagens { get; private set; }

        public Grupo(string nome)
        {
            Nome = nome;
            Pessoas = new List<Pessoa>();
            Mensagens = new List<Mensagem>();
        }

        public void Entrar(Pessoa pessoa)
        {
            Pessoas.Add(pessoa);   // agregação: a pessoa chega pronta
        }

        public void Enviar(Pessoa autor, string texto)
        {
            Mensagens.Add(new Mensagem(autor, texto));   // composição: a mensagem nasce aqui
        }
    }
}
