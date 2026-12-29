# DC1: creates the domain. ".internal" is reserved for private networks.
# You are asked for a recovery password. Keep it in the safe place of the owner.
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
Install-ADDSForest -DomainName 'nordvik.internal' -DomainNetbiosName 'NORDVIK' -InstallDns
# The server restarts by itself. Then check:
#   Get-ADDomain
#   Get-Service adws, kdc, netlogon, dns
