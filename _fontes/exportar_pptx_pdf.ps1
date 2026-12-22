# Exporta uma apresentação para PDF pelo PowerPoint, só com os slides (sem as anotações do docente).
# Uso: powershell -File exportar_pptx_pdf.ps1 <arquivo.pptx>   (o PDF é gravado ao lado, com o mesmo nome)
param([Parameter(Mandatory = $true)][string]$Arquivo)
$caminho = (Resolve-Path $Arquivo).Path
$pdf = [System.IO.Path]::ChangeExtension($caminho, '.pdf')
$pp = New-Object -ComObject PowerPoint.Application
try {
    $apres = $pp.Presentations.Open($caminho, $true, $false, $false)  # somente leitura, sem janela
    $apres.SaveAs($pdf, 32)  # 32 = ppSaveAsPDF: slides, sem anotações
    $apres.Close()
    Write-Output "PDF: $pdf"
}
finally {
    $pp.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($pp) | Out-Null
}
