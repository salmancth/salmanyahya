# DC2, in the other server room. Name NV-DC2 and address 10.20.20.12 are already set, with DC1 as DNS.
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
Install-ADDSDomainController -DomainName 'nordvik.internal' -InstallDns -Credential (Get-Credential 'NORDVIK\Administrator')
# After the restart: do the two controllers agree?
#   repadmin /replsummary
#   Get-ADDomainController -Filter * | Select-Object Name, IPv4Address, Site
