# Exporta diapositiva.html a PNG y PDF de 1920 x 1080 con Edge en modo sin ventana.
# Uso: .\exportar_diapositiva.ps1 -Salida <carpeta> [-Nombre 03-pitch-diapositiva]
# Necesita las fuentes Literata y Montserrat instaladas: el PDF las lleva incrustadas.
param(
  [string]$Salida = (Split-Path $PSScriptRoot),   # por defecto, la carpeta 4-challenge
  [string]$Nombre = "03-pitch-diapositiva"
)
$candidatos = @(
  "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
  "C:\Program Files\Microsoft\Edge\Application\msedge.exe",
  "C:\Program Files\Google\Chrome\Application\chrome.exe"
)
$nav = $candidatos | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $nav) { throw "No se encontro Edge ni Chrome." }
$url = "file:///" + ((Join-Path $PSScriptRoot "diapositiva.html") -replace '\\', '/')
$perfil = Join-Path $env:TEMP "perfil-diapositiva-headless"   # perfil aparte, para no tocar el del usuario
$comunes = @("--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--user-data-dir=`"$perfil`"", "--virtual-time-budget=3000")
$png = Join-Path $Salida "$Nombre.png"
$pdf = Join-Path $Salida "$Nombre.pdf"
foreach ($paso in @(
    @{ Archivo = $png; Args = @("--window-size=1920,1080", "--screenshot=`"$png`"") },
    @{ Archivo = $pdf; Args = @("--no-pdf-header-footer", "--print-to-pdf=`"$pdf`"") })) {
  if (Test-Path $paso.Archivo) { Remove-Item $paso.Archivo }
  $p = Start-Process -FilePath $nav -ArgumentList ($comunes + $paso.Args + "`"$url`"") -PassThru -WindowStyle Hidden
  if (-not $p.WaitForExit(60000)) { $p.Kill(); throw "El navegador no termino a tiempo." }
  # Edge puede devolver el control antes de escribir el archivo: se espera hasta 30 s a que aparezca.
  for ($i = 0; $i -lt 60 -and -not (Test-Path $paso.Archivo); $i++) { Start-Sleep -Milliseconds 500 }
  if (-not (Test-Path $paso.Archivo)) { throw "No se genero $($paso.Archivo)." }
  Start-Sleep -Milliseconds 500   # deja que termine de escribirse
  Get-Item $paso.Archivo | Select-Object Name, Length
}
