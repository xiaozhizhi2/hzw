' Launch watchdog.ps1 with no visible window (0 = hidden)
Set fso = CreateObject("Scripting.FileSystemObject")
base = fso.GetParentFolderName(WScript.ScriptFullName)
cmd = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File """ & base & "\watchdog.ps1"""
CreateObject("WScript.Shell").Run cmd, 0, False
