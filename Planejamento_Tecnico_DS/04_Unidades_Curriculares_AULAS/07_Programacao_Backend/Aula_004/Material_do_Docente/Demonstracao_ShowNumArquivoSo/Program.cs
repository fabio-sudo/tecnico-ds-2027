// Demonstração: o festival inteiro num arquivo só

Banda parafusos = new Banda("Os Parafusos", "rock");
Banda notaSete = new Banda("Nota Sete", "samba");

Show abertura = new Show("19h", notaSete);
Show principal = new Show("21h", parafusos);
Show despedida = new Show("23h", notaSete);

abertura.Comecar();
abertura.Encerrar();
principal.Comecar();

Console.WriteLine(abertura.Apresentar());
Console.WriteLine(principal.Apresentar());
Console.WriteLine(despedida.Apresentar());

class Banda
{
    public string Nome { get; private set; }
    public string Estilo { get; private set; }

    public Banda(string nome, string estilo)
    {
        Nome = nome;
        Estilo = estilo;
    }
}

enum StatusDoShow
{
    Marcado,
    NoPalco,
    Encerrado
}

class Show
{
    public string Horario { get; private set; }
    public Banda Banda { get; private set; }
    public StatusDoShow Status { get; private set; }

    public Show(string horario, Banda banda)
    {
        Horario = horario;
        Banda = banda;
        Status = StatusDoShow.Marcado;
    }

    public void Comecar()
    {
        if (Status != StatusDoShow.Marcado)
        {
            throw new InvalidOperationException($"O show das {Horario} está {DescreverStatus()}. Só um show Marcado pode começar.");
        }

        Status = StatusDoShow.NoPalco;
    }

    public void Encerrar()
    {
        if (Status != StatusDoShow.NoPalco)
        {
            throw new InvalidOperationException($"O show das {Horario} está {DescreverStatus()}. Só um show No palco pode ser encerrado.");
        }

        Status = StatusDoShow.Encerrado;
    }

    public string DescreverStatus()
    {
        if (Status == StatusDoShow.Marcado)
        {
            return "Marcado";
        }
        else if (Status == StatusDoShow.NoPalco)
        {
            return "No palco";
        }
        else
        {
            return "Encerrado";
        }
    }

    public string Apresentar()
    {
        return $"{Horario} - {Banda.Nome} ({Banda.Estilo}): {DescreverStatus()}";
    }
}
