# Monta a imagem das janelas visíveis de um ou mais processos (ex.: devenv e o console de depuração), na posição
# e na ordem em que estão na tela, sem as janelas de outros programas que estejam por cima (PrintWindow).
# Uso: powershell -File capturar_processo.ps1 -Processos devenv,WindowsTerminal -Arquivo C:\caminho\tela.png
param(
    [Parameter(Mandatory = $true)][string[]]$Processos,
    [Parameter(Mandatory = $true)][string]$Arquivo
)
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Text;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public static class Jn {
    public delegate bool EnumProc(IntPtr h, IntPtr p);
    [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr p);
    [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
    [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
    [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
    [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int n);
    [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out int v, int n);
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
    public static List<IntPtr> Todas() {
        var l = new List<IntPtr>();
        EnumWindows((h, p) => { l.Add(h); return true; }, IntPtr.Zero);
        return l;
    }
}
'@
[void][Jn]::SetProcessDPIAware()
$janelas = @()
foreach ($h in [Jn]::Todas()) {   # ordem z: do topo para o fundo
    if (-not [Jn]::IsWindowVisible($h) -or [Jn]::IsIconic($h)) { continue }
    $cloaked = 0; [void][Jn]::DwmGetWindowAttribute($h, 14, [ref]$cloaked, 4); if ($cloaked -ne 0) { continue }
    $procId = [uint32]0; [void][Jn]::GetWindowThreadProcessId($h, [ref]$procId)
    $nome = (Get-Process -Id $procId -ErrorAction SilentlyContinue).ProcessName
    if ($Processos -notcontains $nome) { continue }
    $r = New-Object Jn+RECT; [void][Jn]::GetWindowRect($h, [ref]$r)
    $f = New-Object Jn+RECT
    if ([Jn]::DwmGetWindowAttribute($h, 9, [ref]$f, 16) -ne 0) { $f = $r }
    if (($f.Right - $f.Left) -lt 8 -or ($f.Bottom - $f.Top) -lt 8) { continue }
    $janelas += [pscustomobject]@{ H = $h; R = $r; F = $f; Area = ($f.Right - $f.Left) * ($f.Bottom - $f.Top) }
}
if (-not $janelas) { throw "Nenhuma janela visível de: $($Processos -join ', ')" }
$base = ($janelas | Sort-Object Area -Descending)[0].F   # a maior janela define a área da imagem
$W = $base.Right - $base.Left; $H = $base.Bottom - $base.Top
$tela = New-Object System.Drawing.Bitmap $W, $H
$gt = [System.Drawing.Graphics]::FromImage($tela); $gt.Clear([System.Drawing.Color]::Black)
[array]::Reverse($janelas)   # desenha do fundo para o topo
foreach ($j in $janelas) {
    $w = $j.R.Right - $j.R.Left; $hh = $j.R.Bottom - $j.R.Top
    $bmp = New-Object System.Drawing.Bitmap $w, $hh
    $g = [System.Drawing.Graphics]::FromImage($bmp); $hdc = $g.GetHdc()
    [void][Jn]::PrintWindow($j.H, $hdc, 2); $g.ReleaseHdc($hdc); $g.Dispose()
    $src = New-Object System.Drawing.Rectangle ($j.F.Left - $j.R.Left), ($j.F.Top - $j.R.Top), ($j.F.Right - $j.F.Left), ($j.F.Bottom - $j.F.Top)
    $dst = New-Object System.Drawing.Rectangle ($j.F.Left - $base.Left), ($j.F.Top - $base.Top), $src.Width, $src.Height
    $gt.DrawImage($bmp, $dst, $src, [System.Drawing.GraphicsUnit]::Pixel)
    $bmp.Dispose()
}
$gt.Dispose()
$tela.Save($Arquivo, [System.Drawing.Imaging.ImageFormat]::Png)
"Salvo: $Arquivo ($W x $H, $($janelas.Count) janela(s))"
