param([switch]$Smoke,[switch]$Preview)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
$cases=foreach($h in 1..10){
 foreach($d in 35,40){
  [pscustomobject]@{D=$d;P=(110-2*$d);H=$h}
 }
}
if($Preview){$cases | Select-Object D,P,@{Name="Replicate";Expression={$_.H}};return}
if($Smoke){$cases=@($cases[0])}
New-Item -Type Directory -Force candidate20 | Out-Null
$i=0
$failed=0
foreach($case in $cases){
 $i++
 $name="d$($case.D)_p$($case.P)_L200_r$($case.H)_h65.json"
 Write-Host "[$i/$($cases.Count)] $name"

 $ErrorActionPreference='Continue'
 & wsl.exe -d Ubuntu-24.04 -- env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 candidate20.py $case.D $case.P $case.H 2>&1 | Tee-Object -FilePath candidate20/run.log -Append
 $code=$LASTEXITCODE
 $ErrorActionPreference='Stop'
 if($code -ne 0 -or !(Test-Path "candidate20/$name")){
  Add-Content candidate20/errors.log "$(Get-Date -Format s) $name exit=$code"
  if($code -in 75,137,-1,143){throw 'Memory guard or SIGKILL. Resume after checking memory.'}
  $failed++
  Write-Warning "$name failed"
 }
}
if($failed){throw "$failed incomplete. Check candidate20/run.log"}
Write-Host "Verified $i cases"
