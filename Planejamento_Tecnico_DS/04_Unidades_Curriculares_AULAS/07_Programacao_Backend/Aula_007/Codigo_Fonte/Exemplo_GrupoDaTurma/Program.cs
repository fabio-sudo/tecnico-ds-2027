using Exemplo_GrupoDaTurma.Conversas;

// Exemplo: o grupo da turma tem pessoas (agregação) e mensagens (composição)

Pessoa duda = new Pessoa("Duda");
Pessoa rafa = new Pessoa("Rafa");

Grupo turma = new Grupo("Turma de DS");
turma.Entrar(duda);
turma.Entrar(rafa);
turma.Enviar(duda, "Alguém fez o diagrama?");
turma.Enviar(rafa, "Fiz, mando já.");

Grupo futebol = new Grupo("Futebol de sábado");
futebol.Entrar(rafa);

List<Grupo> grupos = new List<Grupo>();
grupos.Add(turma);
grupos.Add(futebol);

foreach (Grupo grupo in grupos)
{
    Console.WriteLine($"{grupo.Nome}: {grupo.Pessoas.Count} pessoa(s), {grupo.Mensagens.Count} mensagem(ns)");

    foreach (Mensagem mensagem in grupo.Mensagens)
    {
        Console.WriteLine($"- {mensagem.Autor.Nome}: {mensagem.Texto}");
    }
}
