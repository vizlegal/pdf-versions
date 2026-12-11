# Get-PdfVersions: count the saved versions (incremental updates) in a PDF, and optionally write each one out.
# Usage: paste this function into a PowerShell window, then run
#   Get-PdfVersions C:\path\to\file.pdf            # count
#   Get-PdfVersions C:\path\to\file.pdf -Extract   # also write file_version1.pdf, file_version2.pdf, ...
function Get-PdfVersions($File, [switch]$Extract) {
  $File = (Resolve-Path -LiteralPath $File).Path
  $b = [IO.File]::ReadAllBytes($File)
  $t = [Text.Encoding]::GetEncoding(28591).GetString($b)  # Latin-1: one char per byte, so indexes match
  $ends = @([regex]::Matches($t, '%%EOF[\r\n]*') | ForEach-Object { $_.Index + $_.Length })
  # A linearised ("fast web view") file has an extra %%EOF near the start that is not a version.
  if ($t.Substring(0, [Math]::Min(1024, $t.Length)) -match '/Linearized' -and $ends.Count -gt 1) {
    $ends = @($ends | Select-Object -Skip 1)
  }
  '{0}: {1} saved version(s)' -f (Split-Path $File -Leaf), $ends.Count
  if ($Extract -and $ends.Count -gt 1) {
    for ($i = 0; $i -lt $ends.Count; $i++) {
      $out = Join-Path (Split-Path $File) ('{0}_version{1}.pdf' -f [IO.Path]::GetFileNameWithoutExtension($File), ($i + 1))
      $s = [IO.File]::Create($out); $s.Write($b, 0, $ends[$i]); $s.Close()
      "  wrote $out"
    }
  }
}
