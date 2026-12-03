$WshShell = New-Object -ComObject WScript.Shell
$desktop = [Environment]::GetFolderPath('Desktop')
$s = $WshShell.CreateShortcut("$desktop\SyllabusFlow AI.lnk")
$s.TargetPath = 'C:\Users\varsh\OneDrive\Documents\Desktop\SyllabusFlow_AI_new\start.bat'
$s.WorkingDirectory = 'C:\Users\varsh\OneDrive\Documents\Desktop\SyllabusFlow_AI_new'
$s.Description = 'Launch SyllabusFlow AI'
$s.IconLocation = 'C:\Windows\System32\cmd.exe,0'
$s.Save()
Write-Host "Shortcut created on Desktop!"
