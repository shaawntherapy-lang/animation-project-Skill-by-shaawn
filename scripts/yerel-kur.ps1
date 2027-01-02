# Bevira bulut oturumunu bu Windows bilgisayara tasir. PowerShell'de calistir:
#   irm https://raw.githubusercontent.com/shaawntherapy-lang/animation-project-Skill-by-shaawn/main/scripts/yerel-kur.ps1 | iex
# Yaptigi: Git ve Claude Code yoksa kurar, projeyi bulur veya indirir, ozel notu yerine koyar, sohbeti acar. Hicbir sey silmez.
& {
  $oturum = 'session_01FagAahGCZ5JftddxtjdfEs'
  $adres  = 'https://github.com/shaawntherapy-lang/animation-project-Skill-by-shaawn.git'
  $ErrorActionPreference = 'Continue'
  function Yaz($m) { Write-Host "`n>> $m" -ForegroundColor Green }
  function Dur($m) { Write-Host "`n!! $m" -ForegroundColor Yellow }
  function Var($k) { [bool](Get-Command $k -ErrorAction SilentlyContinue) }
  $ayrac = [IO.Path]::PathSeparator

  if (-not (Var git)) {
    Yaz 'Git kuruluyor (Windows izin sorarsa Evet de)'
    if (-not (Var winget)) { Dur 'winget yok. Git''i https://git-scm.com/download/win adresinden kur, sonra bu komutu yeniden calistir.'; return }
    winget install --id Git.Git -e --source winget --accept-package-agreements --accept-source-agreements
    $env:Path += "$ayrac$env:ProgramFiles\Git\cmd$ayrac$env:LOCALAPPDATA\Programs\Git\cmd"
    if (-not (Var git)) { Dur 'Git kuruldu ama henuz gorunmuyor. PowerShell''i kapatip ac, komutu yeniden calistir.'; return }
  }

  if (-not (Var claude)) {
    Yaz 'Claude Code kuruluyor'
    Invoke-RestMethod https://claude.ai/install.ps1 | Invoke-Expression
    $env:Path += "$ayrac$(Join-Path $HOME '.local/bin')"
    if (-not (Var claude)) { Dur 'Claude Code kuruldu ama henuz gorunmuyor. PowerShell''i kapatip ac, komutu yeniden calistir.'; return }
  }

  Yaz 'Proje klasoru araniyor'
  $yerler = @($HOME, (Join-Path $HOME 'Documents'), (Join-Path $HOME 'Desktop'), (Join-Path $HOME 'Downloads'), $env:OneDrive) | Where-Object { $_ -and (Test-Path $_) }
  $klasor = $null
  foreach ($d in (Get-ChildItem $yerler -Directory -Recurse -Depth 2 -Filter '*animation*project*' -ErrorAction SilentlyContinue)) {
    if (Test-Path (Join-Path $d.FullName '.git')) {
      $r = git -C $d.FullName remote get-url origin 2>$null
      if ($r -match 'shaawntherapy-lang/animation-project-skill-by-shaawn') { $klasor = $d.FullName; break }
    }
  }
  if ($klasor) {
    Yaz "Bulundu: $klasor"
    if (git -C $klasor status --porcelain) { Dur 'Klasorde kaydedilmemis degisiklik var, dokunmadim. Once onlari kaydet, sonra komutu yeniden calistir.'; return }
    git -C $klasor pull --ff-only origin main
    if ($LASTEXITCODE -ne 0) { Dur 'Klasor guncellenemedi; yukaridaki hatayi Claude''a gonder.'; return }
  } else {
    $klasor = Join-Path $HOME 'animation-project-skill-by-shaawn'
    if (Test-Path $klasor) { Dur "$klasor var ama bu proje degil; dokunmadim. Adini degistirip komutu yeniden calistir."; return }
    Yaz "Bulunamadi, indiriliyor: $klasor"
    git clone -c core.longpaths=true -c core.autocrlf=false $adres $klasor
    if ($LASTEXITCODE -ne 0) { Dur 'Indirme olmadi; yukaridaki hatayi Claude''a gonder.'; return }
  }

  $hedef = Join-Path $klasor 'CLAUDE.local.md'
  $not = Get-ChildItem (Join-Path $HOME 'Downloads') -Filter 'CLAUDE.local*.md' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
  if (Test-Path $hedef) { Yaz 'Ozel not zaten yerinde' }
  elseif ($not) { Copy-Item $not.FullName $hedef; Yaz 'Ozel not yerine kondu' }
  else { Dur 'CLAUDE.local.md Indirilenler klasorunde yok. Sohbet yine acilacak; dosyayi sonra proje klasorune koy.' }

  Set-Location $klasor
  Yaz 'Sohbet aciliyor. Giris isterse buluttaki ile AYNI Claude hesabiyla gir.'
  claude --teleport $oturum
}
