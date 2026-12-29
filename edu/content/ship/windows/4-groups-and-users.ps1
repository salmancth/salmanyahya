# Runs on DC1. Roles as groups, people in groups. No passwords in the file: you are asked for them.
Import-Module ActiveDirectory
$Root = (Get-ADDomain).DistinguishedName
New-ADOrganizationalUnit -Name 'Nordvik' -Path $Root
foreach ($Unit in 'Roles', 'Crew', 'Servers', 'Stations') {
    New-ADOrganizationalUnit -Name $Unit -Path "OU=Nordvik,$Root"
}
$Roles = [ordered]@{
    'NV-View'     = 'May look at everything'
    'NV-Operate'  = 'May give orders and acknowledge alarms'
    'NV-Chief'    = 'May change setpoints and alarm limits'
    'NV-Engineer' = 'May change programs and screens'
}
foreach ($Role in $Roles.Keys) {
    New-ADGroup -Name $Role -GroupScope Global -Description $Roles[$Role] -Path "OU=Roles,OU=Nordvik,$Root"
}
# One made-up person. The account must change its password at the first login.
$First = Read-Host 'First password for test.engineer' -AsSecureString
New-ADUser -Name 'Test Engineer' -SamAccountName 'test.engineer' -Path "OU=Crew,OU=Nordvik,$Root" `
    -AccountPassword $First -ChangePasswordAtLogon $true -Enabled $true
Add-ADGroupMember -Identity 'NV-Operate' -Members 'test.engineer'
