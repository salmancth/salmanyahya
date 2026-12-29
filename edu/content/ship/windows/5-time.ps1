# DC1 gets the time from the clock of the ship (a GPS time server at 10.20.99.5). The domain gets it from DC1.
w32tm /config /manualpeerlist:"10.20.99.5,0x8" /syncfromflags:manual /reliable:yes /update
Restart-Service w32time
w32tm /resync
# Check on any computer in the domain. The source should be a domain controller:
w32tm /query /status
