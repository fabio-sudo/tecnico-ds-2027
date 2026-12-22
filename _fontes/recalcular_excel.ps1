# Recalcula e salva pastas de trabalho no Excel (grava os valores das fórmulas para o Power BI e para conferência).
# Uso: powershell -File recalcular_excel.ps1 <arquivo1.xlsx> [<arquivo2.xlsx> ...]
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Arquivos)
$excel = New-Object -ComObject Excel.Application
$excel.Visible = $false
$excel.DisplayAlerts = $false
try {
    foreach ($a in $Arquivos) {
        $caminho = (Resolve-Path $a).Path
        $wb = $excel.Workbooks.Open($caminho)
        $excel.CalculateFull()
        $wb.Save()
        $wb.Close($false)
        Write-Output "Recalculado: $caminho"
    }
}
finally {
    $excel.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($excel) | Out-Null
}
