# SP-A and SP-B: remote desktop only from the engineering station, and no USB sticks.
Get-NetFirewallRule -DisplayGroup 'Remote Desktop' | Set-NetFirewallRule -RemoteAddress 10.20.20.41
Set-NetFirewallProfile -Profile Domain, Private, Public -Enabled True -LogBlocked True
# USB storage off. The keyboard and the mouse still work.
Set-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\USBSTOR' -Name Start -Value 4
# What may come in? Read the list and be able to explain every line.
Get-NetFirewallRule -Direction Inbound -Enabled True -Action Allow | Select-Object DisplayName, Profile
