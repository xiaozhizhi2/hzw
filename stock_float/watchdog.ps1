# Watchdog: restart stock float ball if its process is not running.
$root = 'D:\cbc\hzw\stock_float'
$log = Join-Path $root 'watchdog.log'
$stamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
$running = Get-CimInstance Win32_Process -Filter "Name like '%python%'" |
    Where-Object { $_.CommandLine -like '*stock_float*' }
if (-not $running) {
    Start-Process -FilePath "$root\.venv\Scripts\pythonw.exe" -ArgumentList 'main.py' -WorkingDirectory $root -WindowStyle Hidden
    "$stamp restarted" | Add-Content -LiteralPath $log -Encoding UTF8
}
