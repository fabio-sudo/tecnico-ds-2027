let
    Fonte = DimStatus,
    Filtra = Table.SelectRows(Fonte, each [TipoStatus] = "Produção")
in
    Filtra
