Set WshShell = CreateObject("WScript.Shell")
Set oShortcut = WshShell.CreateShortcut(WshShell.SpecialFolders("Desktop") & "\SyllabusFlow AI.lnk")

oShortcut.TargetPath = "C:\Users\varsh\OneDrive\Documents\Desktop\SyllabusFlow_AI_new\start.bat"
oShortcut.WorkingDirectory = "C:\Users\varsh\OneDrive\Documents\Desktop\SyllabusFlow_AI_new"
oShortcut.Description = "Launch SyllabusFlow AI"
oShortcut.WindowStyle = 1

' Try to use a nice icon (Python icon or cmd icon)
oShortcut.IconLocation = "C:\Windows\System32\cmd.exe, 0"

oShortcut.Save

MsgBox "Shortcut created on your Desktop!" & vbCrLf & "Double-click 'SyllabusFlow AI' to launch.", 64, "Done"
