# DC1: name, fixed address and DNS. Run as administrator, on a training machine only.
# Look first which network card you have: Get-NetAdapter
$Card = 'Ethernet'
New-NetIPAddress -InterfaceAlias $Card -IPAddress 10.20.20.11 -PrefixLength 24 -DefaultGateway 10.20.20.1
Set-DnsClientServerAddress -InterfaceAlias $Card -ServerAddresses 10.20.20.11, 10.20.20.12
Rename-Computer -NewName 'NV-DC1' -Restart
