let
    Fonte = DimStatus,
    Filtra = Table.SelectRows(Fonte, each [TipoStatus] = "Execução")
in
    Filtra
