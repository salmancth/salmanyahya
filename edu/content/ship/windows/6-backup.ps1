# Runs on DC2 every night: the system state (the domain) to a disk with the letter E: that is stored in the other room.
Install-WindowsFeature Windows-Server-Backup
$Policy = New-WBPolicy
Add-WBSystemState -Policy $Policy
Add-WBBackupTarget -Policy $Policy -Target (New-WBBackupTarget -VolumePath 'E:')
Set-WBSchedule -Policy $Policy -Schedule 02:30
Set-WBPolicy -Policy $Policy
# The question that matters every morning: when did the last one succeed?
Get-WBSummary | Select-Object LastSuccessfulBackupTime, LastBackupResultHR
