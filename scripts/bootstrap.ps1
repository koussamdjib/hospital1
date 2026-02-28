$ErrorActionPreference = "Stop"
$services = @(
  "identity_service",
  "patient_service",
  "clinical_service",
  "pharmacy_service",
  "laboratory_service",
  "billing_service",
  "reporting_service"
)
docker compose up -d --build
foreach ($s in $services) {
  Write-Host "== MIGRATE $s =="
  docker compose exec $s python manage.py migrate --noinput
}
foreach ($s in $services) {
  Write-Host "== SEED $s =="
  docker compose exec $s python manage.py seed_system
}
Write-Host "== SMOKE =="
$ports = 8000..8006
foreach ($p in $ports) {
  try {
    $r = Invoke-WebRequest -UseBasicParsing "http://localhost:$p/" -TimeoutSec 5
    Write-Host "OK $p -> HTTP $($r.StatusCode)"
  } catch {
    Write-Host "FAIL $p -> $($_.Exception.Message)"
  }
}
