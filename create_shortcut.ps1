$WshShell = New-Object -comObject WScript.Shell
$DesktopPath = [System.Environment]::GetFolderPath('Desktop')
$Shortcut = $WshShell.CreateShortcut("$DesktopPath\Face Recognition System.lnk")
$Shortcut.TargetPath = "C:\Users\Riya Mewada\Downloads\Face-Recognition-Based-Attendance-main\Face-Recognition-Based-Attendance-main\dist\Face Recognition Attendance-win32-x64\Face Recognition Attendance.exe"
$Shortcut.Save()
