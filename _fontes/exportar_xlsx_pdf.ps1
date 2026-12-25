# Exporta uma pasta de trabalho do Excel para PDF, uma aba por página, com as letras e os números das células.
# Uso: powershell -File exportar_xlsx_pdf.ps1 <arquivo.xlsx> <saida.pdf>
param([Parameter(Mandatory = $true)][string]$Arquivo, [Parameter(Mandatory = $true)][string]$Saida)
$excel = New-Object -ComObject Excel.Application
$excel.Visible = $false
$excel.DisplayAlerts = $false
try {
    $wb = $excel.Workbooks.Open((Resolve-Path $Arquivo).Path, 0, $true)
    $wb.ExportAsFixedFormat(0, $Saida)
    $wb.Close($false)
    Write-Output "PDF: $Saida"
}
finally {
    $excel.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($excel) | Out-Null
}
