$date = Get-Date -Format 'yyyy-MM-dd'
$backupDir = "C:/Users/mohan/AppData/LocalLow/Whispering Wilds Studios/The Whispering Wilds/Backups/$date"
New-Item -ItemType Directory -Force -Path $backupDir | Out-Null

Write-Host "=== BUILD REPORT ==="
$p1 = "D:/Games/The Whispering Wilds/BUILD_REPORT.json"
if (Test-Path $p1) { Copy-Item $p1 $backupDir; Get-Content $p1 } else { Write-Host "Not found" }

Write-Host "=== BENCHMARK REPORT ==="
$p2 = "C:/Users/mohan/AppData/LocalLow/Whispering Wilds Studios/The Whispering Wilds/benchmark_report.json"
if (Test-Path $p2) { Copy-Item $p2 $backupDir; Get-Content $p2 } else { Write-Host "Not found" }

Write-Host "=== SMOKE TEST ==="
$p3 = "C:/Users/mohan/AppData/LocalLow/Whispering Wilds Studios/The Whispering Wilds/automated_runtime_smoke_test.json"
if (Test-Path $p3) { Copy-Item $p3 $backupDir; Get-Content $p3 } else { Write-Host "Not found" }

Write-Host "=== ECOLOGY TEST ==="
$p4 = "C:/Users/mohan/AppData/LocalLow/Whispering Wilds Studios/The Whispering Wilds/automated_runtime_ecology_test.json"
if (Test-Path $p4) { Copy-Item $p4 $backupDir; Get-Content $p4 } else { Write-Host "Not found" }

Write-Host "=== WORLD STATE ==="
$p5 = "C:/Users/mohan/AppData/LocalLow/Whispering Wilds Studios/The Whispering Wilds/whispering_wilds_world_state.json"
if (Test-Path $p5) { Copy-Item $p5 $backupDir; Write-Host "Backed up successfully" } else { Write-Host "Not found" }

Write-Host "=== PLAYER LOG CHECK ==="
$p6 = "C:/Users/mohan/AppData/LocalLow/Whispering Wilds Studios/The Whispering Wilds/Player.log"
if (Test-Path $p6) {
    $lines = Get-Content $p6
    $issues = @($lines | Where-Object { $_ -match 'Exception|Error|Crash|unrigged' })
    Write-Host "Total lines: $($lines.Count), Matching issues: $($issues.Count)"
    $issues | Select-Object -First 20
} else { Write-Host "Not found" }
