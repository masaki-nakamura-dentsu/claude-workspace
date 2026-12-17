param([string]$Job)
# D:\tts\jobs\<Job>\job.json を読み、engine に応じて実行する(Macの tts.py から呼ばれる)
$ErrorActionPreference = 'Continue'
$env:Path = "D:\tts\ffmpeg\ffmpeg-master-latest-win64-gpl-shared\bin;D:\tools\uv;" + $env:Path
$env:HF_HOME = 'D:\tts\hf'; $env:UV_CACHE_DIR = 'D:\tts\uvcache'; $env:PYTHONIOENCODING = 'utf-8'
$dir = "D:\tts\jobs\$Job"
$jp = "$dir\job.json"
$j = Get-Content $jp -Raw -Encoding UTF8 | ConvertFrom-Json
try { Invoke-RestMethod -Method Post -Uri http://127.0.0.1:11434/api/generate -Body '{"model":"qwen4:35b-a3b","keep_alive":0}' -TimeoutSec 5 | Out-Null } catch {}
switch ($j.engine) {
  'irodori' {
    Set-Location D:\tts\Irodori-TTS
    uv run --no-sync python infer.py --hf-checkpoint Aratako/Irodori-TTS-v5-Small --text $j.text --ref-wav $j.ref --output-wav $j.out 2>&1
  }
  'qwen' { & D:\tts\qwen\Scripts\python.exe D:\tts\qwen_job.py $jp 2>&1 }
  'sbv2' { & D:\tts\sbv2\Scripts\python.exe D:\tts\sbv2_job.py $jp 2>&1 }
  default { Write-Output "unknown engine: $($j.engine)"; exit 2 }
}
if (Test-Path $j.out) { Write-Output "RESULT_OK" } else { Write-Output "RESULT_NG"; exit 1 }
