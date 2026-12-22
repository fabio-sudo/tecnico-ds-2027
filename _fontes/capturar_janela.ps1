# Salva a imagem de uma janela visível do Windows (PrintWindow), pelo trecho do título ou pelo nome do processo.
# Uso: powershell -File capturar_janela.ps1 -Titulo "Visual Studio" -Arquivo C:\caminho\tela.png [-Processo devenv]
param(
    [string]$Titulo = '',
    [string]$Processo = '',
    [Parameter(Mandatory = $true)][string]$Arquivo
)
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Text;
using System.Runtime.InteropServices;
public static class Janela {
    public delegate bool EnumProc(IntPtr h, IntPtr p);
    [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr p);
    [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
    [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
    [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int n);
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
}
'@
[void][Janela]::SetProcessDPIAware()
$alvo = [IntPtr]::Zero
$cb = [Janela+EnumProc]{
    param($h, $p)
    if (-not [Janela]::IsWindowVisible($h)) { return $true }
    $sb = New-Object System.Text.StringBuilder 512
    [void][Janela]::GetWindowText($h, $sb, 512)
    $t = $sb.ToString()
    if (-not $t) { return $true }
    $okTitulo = (-not $Titulo) -or $t.Contains($Titulo)
    $okProc = $true
    if ($Processo) {
        $procId = [uint32]0
        [void][Janela]::GetWindowThreadProcessId($h, [ref]$procId)
        $nome = (Get-Process -Id $procId -ErrorAction SilentlyContinue).ProcessName
        $okProc = ($nome -eq $Processo)
    }
    if ($okTitulo -and $okProc) { $script:alvo = $h; return $false }
    return $true
}
[void][Janela]::EnumWindows($cb, [IntPtr]::Zero)
if ($alvo -eq [IntPtr]::Zero) { throw "Janela não encontrada: titulo='$Titulo' processo='$Processo'" }
$r = New-Object Janela+RECT
[void][Janela]::GetWindowRect($alvo, [ref]$r)
$w = $r.Right - $r.Left; $h = $r.Bottom - $r.Top
$bmp = New-Object System.Drawing.Bitmap $w, $h
$g = [System.Drawing.Graphics]::FromImage($bmp)
$hdc = $g.GetHdc()
[void][Janela]::PrintWindow($alvo, $hdc, 2)   # 2 = PW_RENDERFULLCONTENT (janelas WPF/DirectX)
$g.ReleaseHdc($hdc); $g.Dispose()
# Recorta a borda invisível que o Windows 10/11 acrescenta em volta da janela
$f = New-Object Janela+RECT
if ([Janela]::DwmGetWindowAttribute($alvo, 9, [ref]$f, 16) -eq 0) {
    $rect = New-Object System.Drawing.Rectangle ($f.Left - $r.Left), ($f.Top - $r.Top), ($f.Right - $f.Left), ($f.Bottom - $f.Top)
    if ($rect.Width -gt 0 -and $rect.Height -gt 0 -and $rect.Right -le $w -and $rect.Bottom -le $h) { $bmp = $bmp.Clone($rect, $bmp.PixelFormat) }
}
$bmp.Save($Arquivo, [System.Drawing.Imaging.ImageFormat]::Png)
"Salvo: $Arquivo ($($bmp.Width)x$($bmp.Height))"
