/* The ten PLCs of M/S Nordvik, a made-up ferry: signals, programs and alarms. Everything else (I/O list, alarm list, simulator, tests) is made from this file.
   Signal: [name, type, way, English, Swedish, unit, tag on board]. Ways: in = from the process, op = order from SCADA, set = setpoint, net = from another PLC, out = to the process, st = status to SCADA. */
(root => {
const P = [];
const plc = (id, key, cpu, cat, en, sv, place, io, code) => P.push({ id, key, cpu, cat, name: [en, sv], place, io, code: code.trim() });
plc('PLC01', 'pms', 'redundant pair', 'III', 'Power management', 'Kraftstyrning', ['Engine control room', 'Maskinkontrollrum'], [
 ['xAuto', 'BOOL', 'op', 'automatic mode', 'automatisk drift', '', 1], ['nReserve', 'INT', 'set', 'generators asked for by the operator', 'generatorer som operatören begärt', '', 1],
 ['xBusLive', 'BOOL', 'in', 'voltage on the main switchboard', 'spänning på huvudtavlan'], ['rLoad', 'REAL', 'in', 'total load', 'total last', 'kW'],
 ['xReady1', 'BOOL', 'in', 'generator 1 has voltage', 'generator 1 har spänning'], ['xReady2', 'BOOL', 'in', 'generator 2 has voltage', 'generator 2 har spänning'], ['xReady3', 'BOOL', 'in', 'generator 3 has voltage', 'generator 3 har spänning'],
 ['xSync1', 'BOOL', 'in', 'generator 1 in phase with the board', 'generator 1 i fas med tavlan'], ['xSync2', 'BOOL', 'in', 'generator 2 in phase with the board', 'generator 2 i fas med tavlan'], ['xSync3', 'BOOL', 'in', 'generator 3 in phase with the board', 'generator 3 i fas med tavlan'],
 ['xFault1', 'BOOL', 'in', 'generator 1 has tripped', 'generator 1 har löst ut'], ['xFault2', 'BOOL', 'in', 'generator 2 has tripped', 'generator 2 har löst ut'], ['xFault3', 'BOOL', 'in', 'generator 3 has tripped', 'generator 3 har löst ut'],
 ['yStart1', 'BOOL', 'out', 'run generator 1', 'kör generator 1'], ['yStart2', 'BOOL', 'out', 'run generator 2', 'kör generator 2'], ['yStart3', 'BOOL', 'out', 'run generator 3', 'kör generator 3'],
 ['yBrk1', 'BOOL', 'out', 'breaker 1 closed', 'brytare 1 till'], ['yBrk2', 'BOOL', 'out', 'breaker 2 closed', 'brytare 2 till'], ['yBrk3', 'BOOL', 'out', 'breaker 3 closed', 'brytare 3 till'], ['yShed', 'BOOL', 'out', 'disconnect galley and air conditioning', 'koppla bort kök och luftkonditionering'],
 ['nOnline', 'INT', 'st', 'generators on the board', 'generatorer på tavlan'], ['xBlackout', 'BOOL', 'st', 'blackout', 'strömlöst']], `
VAR
  fbHigh, fbLow, fbBlack, fbShed : TON;
  nWant, nLeft, i : INT;
  aFault, aReady, aSync, aStart, aBrk : ARRAY[1..3] OF BOOL;
  xClosing : BOOL;
  rCap : REAL;
END_VAR
aFault[1] := xFault1; aFault[2] := xFault2; aFault[3] := xFault3;
aReady[1] := xReady1; aReady[2] := xReady2; aReady[3] := xReady3;
aSync[1] := xSync1; aSync[2] := xSync2; aSync[3] := xSync3;
rCap := INT_TO_REAL(MAX(nOnline, 1)) * 1200.0;

// how many are needed? ¦ hur många behövs?
fbHigh(IN := xAuto AND rLoad > 0.85 * rCap AND NOT fbHigh.Q, PT := T#3s);
fbLow(IN := xAuto AND nOnline > 1 AND rLoad < 0.7 * (rCap - 1200.0) AND NOT fbLow.Q, PT := T#20s);
IF fbHigh.Q THEN nWant := nOnline + 1; END_IF
IF fbLow.Q THEN nWant := nOnline - 1; END_IF
nWant := LIMIT(MAX(nReserve, 1), nWant, 3);

// start the first healthy ones ¦ starta de första friska
nLeft := nWant;
FOR i := 1 TO 3 DO
  aStart[i] := (nLeft > 0 AND NOT aFault[i]);
  IF aStart[i] THEN nLeft := nLeft - 1; END_IF
END_FOR

// one breaker at a time, and only on a dead board or in phase ¦ en brytare i taget, och bara på död tavla eller i fas
xClosing := FALSE;
nOnline := 0;
FOR i := 1 TO 3 DO
  IF NOT aStart[i] OR NOT aReady[i] THEN
    aBrk[i] := FALSE;
  ELSIF NOT aBrk[i] AND NOT xClosing AND (aSync[i] OR NOT xBusLive) THEN
    aBrk[i] := TRUE;
    xClosing := TRUE;
  END_IF
  IF aBrk[i] THEN nOnline := nOnline + 1; END_IF
  IF aBrk[i] THEN xClosing := xClosing OR NOT xBusLive; END_IF
END_FOR
fbBlack(IN := NOT xBusLive, PT := T#500ms);
xBlackout := fbBlack.Q;
fbShed(IN := rLoad > 1.05 * rCap, PT := T#500ms);
yShed := fbShed.Q OR (yShed AND rLoad > 0.7 * rCap);

yStart1 := aStart[1]; yStart2 := aStart[2]; yStart3 := aStart[3];
yBrk1 := aBrk[1]; yBrk2 := aBrk[2]; yBrk3 := aBrk[3];
`);
const prop = `
VAR
  rWant : REAL;
  fbLub, fbHot, fbLost : TON;
  fbReset : R_TRIG;
END_VAR
// always active, on top of the engine's own safety system ¦ alltid aktivt, utöver motorns eget säkerhetssystem
fbReset(CLK := xReset);
fbLub(IN := xRunning AND rLubBar < 2.0, PT := T#2s);
IF fbLub.Q THEN xTrip := TRUE; END_IF
IF fbReset.Q AND rLubBar >= 2.0 THEN xTrip := FALSE; END_IF
fbHot(IN := rHtTemp > 95.0, PT := T#3s);
xSlowdown := fbHot.Q OR (xSlowdown AND rHtTemp > 88.0);

// the engine ¦ motorn
xStartOk := rStartAir > 15.0 AND rLubBar >= 2.0 AND NOT xTrip;
IF xStart AND xStartOk THEN yRun := TRUE; END_IF
fbLost(IN := yRun AND NOT xRunning, PT := T#8s);   // no start, or stopped by itself ¦ ingen start, eller stannade av sig själv
IF xStop OR xTrip OR fbLost.Q THEN yRun := FALSE; END_IF

// the propeller blades follow the lever, slowly ¦ propellerbladen följer spaken, långsamt
rWant := SEL(xBridge, rLeverEcr, rLeverBridge);
IF NOT xRunning THEN rWant := 0.0; END_IF
IF xSlowdown THEN rWant := LIMIT(-40.0, rWant, 40.0); END_IF
rPitch := rPitch + LIMIT(-0.08, rWant - rPitch, 0.08);
`;
const propIo = [
 ['xStart', 'BOOL', 'op', 'start order', 'startorder'], ['xStop', 'BOOL', 'op', 'stop order', 'stopporder'], ['xReset', 'BOOL', 'op', 'reset after a trip', 'återställ efter utlösning'], ['xBridge', 'BOOL', 'op', 'the bridge has control', 'bryggan har kontrollen', '', 1],
 ['rLeverBridge', 'REAL', 'op', 'lever on the bridge', 'spak på bryggan', '%'], ['rLeverEcr', 'REAL', 'op', 'lever in the control room', 'spak i kontrollrummet', '%'],
 ['xRunning', 'BOOL', 'in', 'engine running', 'motorn går'], ['rLubBar', 'REAL', 'in', 'lubricating oil pressure', 'smörjoljetryck', 'bar'], ['rHtTemp', 'REAL', 'in', 'cooling water out of the engine', 'kylvatten ut ur motorn', '°C'], ['rStartAir', 'REAL', 'net', 'starting air (from PLC10)', 'startluft (från PLC10)', 'bar'],
 ['yRun', 'BOOL', 'out', 'run the engine', 'kör motorn'], ['rPitch', 'REAL', 'out', 'propeller pitch', 'propellerstigning', '%'],
 ['xStartOk', 'BOOL', 'st', 'ready to start', 'klar för start'], ['xTrip', 'BOOL', 'st', 'tripped', 'utlöst'], ['xSlowdown', 'BOOL', 'st', 'reduced power', 'sänkt effekt']];
plc('PLC02', 'mep', 'standard', 'III', 'Main engine, port', 'Huvudmotor, babord', ['Engine room, port', 'Maskinrum, babord'], propIo, prop);
plc('PLC03', 'mes', 'standard', 'III', 'Main engine, starboard', 'Huvudmotor, styrbord', ['Engine room, starboard', 'Maskinrum, styrbord'], propIo, prop);
plc('PLC04', 'fuel', 'standard', 'II', 'Fuel oil', 'Bränsleolja', ['Separator room', 'Separatorrum'], [
 ['xAuto', 'BOOL', 'op', 'automatic mode', 'automatisk drift', '', 1], ['rDayTank', 'REAL', 'in', 'level in the day tank', 'nivå i dagtanken', '%'], ['rFuelBar', 'REAL', 'in', 'pressure to the engines', 'tryck till motorerna', 'bar'], ['xRun1', 'BOOL', 'in', 'pump 1 running', 'pump 1 går'], ['xRun2', 'BOOL', 'in', 'pump 2 running', 'pump 2 går'], ['xBusLive', 'BOOL', 'net', 'power available (from PLC01)', 'kraft finns (från PLC01)'],
 ['yTransfer', 'BOOL', 'out', 'transfer pump to the day tank', 'överföringspump till dagtanken'], ['yPump1', 'BOOL', 'out', 'booster pump 1', 'matarpump 1'], ['yPump2', 'BOOL', 'out', 'booster pump 2', 'matarpump 2'], ['xStandby', 'BOOL', 'st', 'the reserve pump has taken over', 'reservpumpen har tagit över']], `
VAR
  fbWeak : TON;
  fbAuto : F_TRIG;
END_VAR
// fill between 60 and 90 percent ¦ fyll mellan 60 och 90 procent
IF rDayTank < 60.0 THEN yTransfer := TRUE; END_IF
IF rDayTank > 90.0 OR rDayTank < -2.0 OR NOT xAuto THEN yTransfer := FALSE; END_IF

// the reserve starts when the pressure is low for 2 s ¦ reserven startar när trycket är lågt i 2 s
fbWeak(IN := xAuto AND xBusLive AND rFuelBar < 5.0, PT := T#2s);
IF fbWeak.Q AND NOT xRun1 THEN xStandby := TRUE; END_IF
fbAuto(CLK := xAuto);
IF fbAuto.Q THEN xStandby := FALSE; END_IF   // manual and back to auto resets it ¦ manuell och tillbaka till auto nollställer
yPump1 := xAuto AND NOT xStandby;
yPump2 := xAuto AND xStandby;
`);
plc('PLC05', 'cool', 'standard', 'II', 'Cooling water', 'Kylvatten', ['Engine room, aft', 'Maskinrum, akter'], [
 ['xAuto', 'BOOL', 'op', 'automatic mode', 'automatisk drift', '', 1], ['rSet', 'REAL', 'set', 'wanted temperature', 'önskad temperatur', '°C', 36], ['rLtTemp', 'REAL', 'in', 'low-temperature circuit', 'lågtemperaturkrets', '°C'], ['rSwBar', 'REAL', 'in', 'sea water pressure', 'sjövattentryck', 'bar'], ['xRun1', 'BOOL', 'in', 'sea water pump 1 running', 'sjövattenpump 1 går'], ['xRun2', 'BOOL', 'in', 'sea water pump 2 running', 'sjövattenpump 2 går'], ['xBusLive', 'BOOL', 'net', 'power available (from PLC01)', 'kraft finns (från PLC01)'],
 ['yPump1', 'BOOL', 'out', 'sea water pump 1', 'sjövattenpump 1'], ['yPump2', 'BOOL', 'out', 'sea water pump 2', 'sjövattenpump 2'], ['rValve', 'REAL', 'out', 'three-way valve to the cooler', 'trevägsventil till kylaren', '%'], ['xStandby', 'BOOL', 'st', 'the reserve pump has taken over', 'reservpumpen har tagit över']], `
VAR
  fbWeak : TON;
  fbAuto : F_TRIG;
  rI, rErr : REAL;
END_VAR
fbWeak(IN := xAuto AND xBusLive AND rSwBar < 1.0, PT := T#2s);
IF fbWeak.Q AND NOT xRun1 THEN xStandby := TRUE; END_IF
fbAuto(CLK := xAuto);
IF fbAuto.Q THEN xStandby := FALSE; END_IF
yPump1 := xAuto AND NOT xStandby;
yPump2 := xAuto AND xStandby;

// PI controller with a limited integral ¦ PI-regulator med begränsad I-del
IF rLtTemp < -5.0 OR rLtTemp > 120.0 THEN
  rValve := 100.0;            // broken sensor: full cooling ¦ trasig givare: full kylning
ELSE
  rErr := rLtTemp - rSet;
  rI := LIMIT(0.0, rI + rErr * 0.01, 100.0);
  rValve := LIMIT(0.0, 6.0 * rErr + rI, 100.0);
END_IF
`);
plc('PLC06', 'bilge', 'standard', 'II', 'Bilge and heeling', 'Länsning och krängning', ['Pump room, forward', 'Pumprum, för'], [
 ['xAuto', 'BOOL', 'op', 'automatic mode', 'automatisk drift', '', 1], ['xHeelOn', 'BOOL', 'op', 'heeling control on', 'krängningsreglering på', '', 1], ['rBilge1', 'REAL', 'in', 'bilge well forward', 'länsbrunn för', 'cm'], ['rBilge2', 'REAL', 'in', 'bilge well aft', 'länsbrunn akter', 'cm'], ['rHolding', 'REAL', 'in', 'bilge holding tank', 'länsvattentank', '%'], ['rHeel', 'REAL', 'in', 'list, plus is starboard', 'slagsida, plus är styrbord', '°'],
 ['yValve1', 'BOOL', 'out', 'suction valve forward', 'sugventil för'], ['yValve2', 'BOOL', 'out', 'suction valve aft', 'sugventil akter'], ['yPump', 'BOOL', 'out', 'bilge pump to the holding tank', 'länspump till tanken'], ['yHeelPort', 'BOOL', 'out', 'move water to port', 'flytta vatten till babord'], ['yHeelStbd', 'BOOL', 'out', 'move water to starboard', 'flytta vatten till styrbord'],
 ['xHigh1', 'BOOL', 'st', 'high level forward', 'hög nivå för'], ['xHigh2', 'BOOL', 'st', 'high level aft', 'hög nivå akter'], ['xLongRun', 'BOOL', 'st', 'the pump runs unusually long', 'pumpen går ovanligt länge']], `
VAR
  fbH1, fbH2, fbLong : TON;
END_VAR
// the ship moves: the alarm waits 3 s so that waves do not trigger it ¦ fartyget rör sig: larmet väntar 3 s så att vågor inte utlöser det
fbH1(IN := rBilge1 > 40.0, PT := T#3s); xHigh1 := fbH1.Q;
fbH2(IN := rBilge2 > 40.0, PT := T#3s); xHigh2 := fbH2.Q;

IF rBilge1 > 30.0 THEN yValve1 := TRUE; END_IF
IF rBilge1 < 8.0 THEN yValve1 := FALSE; END_IF
IF rBilge2 > 30.0 THEN yValve2 := TRUE; END_IF
IF rBilge2 < 8.0 THEN yValve2 := FALSE; END_IF
IF NOT xAuto THEN yValve1 := FALSE; yValve2 := FALSE; END_IF
// only to the holding tank, never straight into the sea ¦ bara till tanken, aldrig rakt ut i havet
yPump := (yValve1 OR yValve2) AND rHolding < 95.0;
fbLong(IN := yPump, PT := T#40s); xLongRun := fbLong.Q;

IF rHeel > 1.0 THEN yHeelPort := TRUE; END_IF
IF rHeel < 0.2 THEN yHeelPort := FALSE; END_IF
IF rHeel < -1.0 THEN yHeelStbd := TRUE; END_IF
IF rHeel > -0.2 THEN yHeelStbd := FALSE; END_IF
IF NOT xHeelOn THEN yHeelPort := FALSE; yHeelStbd := FALSE; END_IF
`);
plc('PLC07', 'vent', 'standard', 'II', 'Vehicle deck ventilation', 'Bildäcksventilation', ['Vehicle deck, casing', 'Bildäck, ruff'], [
 ['xLoading', 'BOOL', 'op', 'loading or unloading', 'lastning eller lossning'], ['rCo', 'REAL', 'in', 'carbon monoxide', 'kolmonoxid', 'ppm'], ['xFire', 'BOOL', 'net', 'confirmed fire (from PLC08)', 'bekräftad brand (från PLC08)'], ['xRunS', 'BOOL', 'in', 'supply fans running', 'tilluftsfläktar går'], ['xRunE', 'BOOL', 'in', 'exhaust fans running', 'frånluftsfläktar går'],
 ['rSupply', 'REAL', 'out', 'supply fans', 'tilluftsfläktar', '%'], ['rExhaust', 'REAL', 'out', 'exhaust fans', 'frånluftsfläktar', '%'], ['yDampers', 'BOOL', 'out', 'fire dampers open', 'brandspjäll öppna'], ['xHighCo', 'BOOL', 'st', 'high carbon monoxide', 'hög kolmonoxid']], `
VAR
  rWant : REAL;
END_VAR
rWant := 30.0;
IF xLoading THEN rWant := 80.0; END_IF
IF rCo > 25.0 THEN rWant := 100.0; END_IF
xHighCo := rCo > 35.0 OR (xHighCo AND rCo > 25.0);

IF xFire THEN                  // no air to a fire ¦ ingen luft till en brand
  rExhaust := 0.0;
  yDampers := FALSE;
ELSE
  yDampers := TRUE;
  rExhaust := rExhaust + LIMIT(-0.1, rWant - rExhaust, 0.1);
END_IF
rSupply := MAX(0.0, rExhaust - 10.0);   // slight negative pressure ¦ svagt undertryck
IF xFire THEN rSupply := 0.0; END_IF
`);
plc('PLC08', 'safe', 'fail-safe', 'III', 'Fire and watertight doors, monitoring', 'Brand och vattentäta dörrar, övervakning', ['Safety centre', 'Säkerhetscentral'], [
 ['xDet1', 'BOOL', 'in', 'detector A on the vehicle deck', 'detektor A på bildäck'], ['xDet2', 'BOOL', 'in', 'detector B on the vehicle deck', 'detektor B på bildäck'], ['xConfirm', 'BOOL', 'op', 'the officer confirms a fire', 'befälet bekräftar brand'], ['xReset', 'BOOL', 'op', 'reset', 'återställ'], ['nWtdOpen', 'INT', 'in', 'open watertight doors', 'öppna vattentäta dörrar'], ['rSpeed', 'REAL', 'net', 'speed of the ship', 'fartygets fart', 'knop'],
 ['xFire', 'BOOL', 'out', 'confirmed fire: stop the fans', 'bekräftad brand: stoppa fläktarna'], ['xPre', 'BOOL', 'st', 'one detector: go and look', 'en detektor: gå och titta'], ['xWtdWarn', 'BOOL', 'st', 'watertight door open at sea', 'vattentät dörr öppen till sjöss']], `
VAR
  fbLate, fbDoor : TON;
  fbReset : R_TRIG;
END_VAR
// fire = two detectors, a person, or 60 s without an answer ¦ brand = två detektorer, en människa eller 60 s utan svar
fbReset(CLK := xReset);
xPre := (xDet1 OR xDet2) AND NOT xFire;
fbLate(IN := xPre, PT := T#60s);
IF (xDet1 AND xDet2) OR (xConfirm AND xPre) OR fbLate.Q THEN xFire := TRUE; END_IF
IF fbReset.Q AND NOT xDet1 AND NOT xDet2 THEN xFire := FALSE; END_IF
fbDoor(IN := nWtdOpen > 0 AND rSpeed > 3.0, PT := T#5s);
xWtdWarn := fbDoor.Q;
`);
plc('PLC09', 'door', 'fail-safe', 'III', 'Bow door and stern ramp', 'Bogport och akterramp', ['Mooring deck, forward', 'Förtöjningsdäck, för'], [
 ['xOpen', 'BOOL', 'op', 'open the stern ramp', 'öppna akterrampen'], ['xClose', 'BOOL', 'op', 'close the stern ramp', 'stäng akterrampen'], ['xStopCmd', 'BOOL', 'op', 'stop', 'stopp'], ['rSpeed', 'REAL', 'net', 'speed of the ship', 'fartygets fart', 'knop'], ['xMoored', 'BOOL', 'in', 'moored', 'förtöjd'], ['rPos', 'REAL', 'in', 'position of the ramp', 'rampens läge', '%'], ['xLocked', 'BOOL', 'in', 'locking pins in', 'låskolvar inne'], ['xBowShut', 'BOOL', 'in', 'bow door closed and locked', 'bogport stängd och låst', '', 1],
 ['yLower', 'BOOL', 'out', 'lower the ramp', 'sänk rampen'], ['yRaise', 'BOOL', 'out', 'raise the ramp', 'höj rampen'], ['yPins', 'BOOL', 'out', 'pins in', 'kolvar in', '', 1], ['xSeaReady', 'BOOL', 'st', 'all openings closed and locked', 'alla öppningar stängda och låsta'], ['xDoorAlarm', 'BOOL', 'st', 'opening not secured at speed', 'öppning ej säkrad i fart'], ['xStuck', 'BOOL', 'st', 'movement takes too long', 'rörelsen tar för lång tid']], `
VAR
  nStep : INT;        // 0 still, 10 pins out, 20 lower, 30 raise, 40 pins in ¦ 0 stilla, 10 kolvar ut, 20 sänk, 30 höj, 40 kolvar in
  xSafe : BOOL;
  fbLong, fbAlarm : TON;
END_VAR
xSafe := xMoored AND rSpeed < 0.5;
IF xOpen AND xSafe AND nStep = 0 AND rPos < 100.0 THEN nStep := 10; END_IF
IF xClose AND rPos > 0.0 THEN nStep := 30; END_IF
CASE nStep OF
  10: yPins := FALSE; IF NOT xLocked THEN nStep := 20; END_IF
  20: IF rPos >= 100.0 THEN nStep := 0; END_IF
  30: IF rPos <= 0.0 THEN nStep := 40; END_IF
  40: yPins := TRUE; IF xLocked THEN nStep := 0; END_IF
END_CASE
fbLong(IN := nStep <> 0, PT := T#30s);
IF fbLong.Q THEN xStuck := TRUE; END_IF
IF xStopCmd THEN xStuck := FALSE; END_IF
IF xStopCmd OR xStuck OR (nStep = 20 AND NOT xSafe) THEN nStep := 0; END_IF
yLower := nStep = 20;
yRaise := nStep = 30;
xSeaReady := xBowShut AND xLocked AND rPos <= 0.0;
fbAlarm(IN := rSpeed > 0.5 AND NOT xSeaReady, PT := T#1s);
xDoorAlarm := fbAlarm.Q;
`);
plc('PLC10', 'air', 'standard', 'II', 'Air, fresh water and engineer call', 'Luft, färskvatten och maskinistkallelse', ['Engine control room', 'Maskinkontrollrum'], [
 ['xAuto', 'BOOL', 'op', 'automatic mode', 'automatisk drift', '', 1], ['xUnmanned', 'BOOL', 'op', 'unattended engine room', 'obemannat maskinrum'], ['xAck', 'BOOL', 'op', 'the engineer answers', 'maskinisten svarar'], ['xAnyAlarm', 'BOOL', 'net', 'unacknowledged machinery alarm (from SCADA)', 'okvitterat maskinlarm (från SCADA)'], ['rStartAir', 'REAL', 'in', 'starting air', 'startluft', 'bar'], ['rFresh', 'REAL', 'in', 'pressure in the fresh water system', 'tryck i färskvattnet', 'bar'], ['xBusLive', 'BOOL', 'net', 'power available (from PLC01)', 'kraft finns (från PLC01)'],
 ['yComp1', 'BOOL', 'out', 'compressor 1', 'kompressor 1'], ['yComp2', 'BOOL', 'out', 'compressor 2', 'kompressor 2'], ['yFresh', 'BOOL', 'out', 'fresh water pump', 'färskvattenpump'], ['yCallCabin', 'BOOL', 'out', 'call the engineer on duty', 'kalla på vakthavande maskinist'], ['yCallAll', 'BOOL', 'out', 'call all engineers', 'kalla på alla maskinister']], `
VAR
  fbCall : TON;
  fbNew : R_TRIG;
END_VAR
IF rStartAir < 24.0 THEN yComp1 := TRUE; END_IF
IF rStartAir < 20.0 THEN yComp2 := TRUE; END_IF
IF rStartAir >= 30.0 THEN yComp1 := FALSE; yComp2 := FALSE; END_IF
IF NOT xAuto OR NOT xBusLive THEN yComp1 := FALSE; yComp2 := FALSE; END_IF
IF rFresh < 3.0 THEN yFresh := TRUE; END_IF
IF rFresh > 5.0 OR NOT xAuto THEN yFresh := FALSE; END_IF

// the engineer on duty first, everybody after 20 s without an answer ¦ först vakthavande, alla efter 20 s utan svar
fbNew(CLK := xAnyAlarm);
IF fbNew.Q AND xUnmanned THEN yCallCabin := TRUE; END_IF
IF xAck THEN yCallCabin := FALSE; yCallAll := FALSE; END_IF
fbCall(IN := yCallCabin, PT := T#20s);
IF fbCall.Q THEN yCallAll := TRUE; END_IF
`);
/* Alarms: [PLC, signal, limit, priority 1-3, English, Swedish, what to do en, sv] */
const A = [
 [0, 'xBlackout', 1, 1, 'Blackout', 'Strömlöst', 'Watch the automatic restart. Check which generator tripped and why.', 'Följ den automatiska återstarten. Kontrollera vilken generator som löste ut och varför.'],
 [0, 'xFault1', 1, 1, 'Generator 1 tripped', 'Generator 1 utlöst', 'Read the cause on the engine panel. Do not reset before it is known.', 'Läs orsaken på motorpanelen. Återställ inte innan den är känd.'], [0, 'xFault2', 1, 1, 'Generator 2 tripped', 'Generator 2 utlöst', 'Read the cause on the engine panel. Do not reset before it is known.', 'Läs orsaken på motorpanelen. Återställ inte innan den är känd.'], [0, 'xFault3', 1, 1, 'Generator 3 tripped', 'Generator 3 utlöst', 'Read the cause on the engine panel. Do not reset before it is known.', 'Läs orsaken på motorpanelen. Återställ inte innan den är känd.'],
 [0, 'yShed', 1, 2, 'Load shedding active', 'Lastbortkoppling aktiv', 'Start one more generator or reduce the load.', 'Starta en generator till eller minska lasten.'],
 ...[1, 2].flatMap(i => { const e = i === 1 ? 'port' : 'starboard', s = i === 1 ? 'babord' : 'styrbord'; return [[i, 'xTrip', 1, 1, `Main engine ${e} tripped`, `Huvudmotor ${s} utlöst`, 'Tell the bridge. Check the oil pressure and the pump before reset.', 'Meddela bryggan. Kontrollera oljetryck och pump före återställning.'], [i, 'xSlowdown', 1, 1, `Main engine ${e}: reduced power, hot cooling water`, `Huvudmotor ${s}: sänkt effekt, varmt kylvatten`, 'Tell the bridge. Look at the cooling water picture.', 'Meddela bryggan. Titta på kylvattenbilden.']]; }),
 [3, 'rDayTank', '<40', 2, 'Day tank low', 'Dagtank låg', 'Check the transfer pump and the storage tank.', 'Kontrollera överföringspumpen och förrådstanken.'], [3, 'xStandby', 1, 2, 'Fuel: reserve pump has taken over', 'Bränsle: reservpumpen har tagit över', 'Find out why pump 1 stopped.', 'Ta reda på varför pump 1 stannade.'],
 [4, 'xStandby', 1, 2, 'Sea water: reserve pump has taken over', 'Sjövatten: reservpumpen har tagit över', 'Find out why pump 1 stopped.', 'Ta reda på varför pump 1 stannade.'], [4, 'rLtTemp', '>45', 2, 'Cooling water hot', 'Kylvatten varmt', 'Check the sea water pumps, the valve and the strainer.', 'Kontrollera sjövattenpumpar, ventil och filter.'], [4, 'rLtTemp', '<-5', 2, 'Cooling water: temperature sensor broken', 'Kylvatten: temperaturgivare trasig', 'Read the local thermometer. The valve stands at full cooling.', 'Läs av den lokala termometern. Ventilen står på full kylning.'], [4, 'rSwBar', '<1', 2, 'Sea water pressure low', 'Lågt sjövattentryck', 'Is a pump running? Is the strainer blocked?', 'Går någon pump? Är filtret igensatt?'],
 [5, 'xHigh1', 1, 1, 'Bilge forward: high level', 'Länsbrunn för: hög nivå', 'Go and look. Find the leak.', 'Gå och titta. Hitta läckan.'], [5, 'xHigh2', 1, 1, 'Bilge aft: high level', 'Länsbrunn akter: hög nivå', 'Go and look. Find the leak.', 'Gå och titta. Hitta läckan.'], [5, 'xLongRun', 1, 2, 'Bilge pump runs unusually long', 'Länspumpen går ovanligt länge', 'More water than normal is coming in. Find out from where.', 'Det kommer in mer vatten än vanligt. Ta reda på varifrån.'], [5, 'rHolding', '>85', 3, 'Bilge holding tank nearly full', 'Länsvattentank nästan full', 'Plan for delivery ashore.', 'Planera för lämning i land.'],
 [6, 'xHighCo', 1, 1, 'Carbon monoxide on the vehicle deck', 'Kolmonoxid på bildäck', 'Stop engines on the deck. Get people out.', 'Stoppa motorer på däcket. Få ut människor.'],
 [7, 'xFire', 1, 1, 'FIRE on the vehicle deck', 'BRAND på bildäck', 'Follow the fire plan. Fans and dampers have been closed.', 'Följ brandplanen. Fläktar och spjäll är stängda.'], [7, 'xPre', 1, 1, 'Fire detector, vehicle deck: go and look', 'Branddetektor bildäck: gå och titta', 'Send someone at once. Confirm or reset.', 'Skicka någon direkt. Bekräfta eller återställ.'], [7, 'xWtdWarn', 1, 1, 'Watertight door open at sea', 'Vattentät dörr öppen till sjöss', 'Close the door.', 'Stäng dörren.'],
 [8, 'xDoorAlarm', 1, 1, 'Opening not secured, ship under way', 'Öppning ej säkrad, fartyget gör fart', 'Reduce speed. Tell the bridge at once.', 'Minska farten. Meddela bryggan direkt.'], [8, 'xStuck', 1, 2, 'Stern ramp: movement takes too long', 'Akterramp: rörelsen tar för lång tid', 'Check the hydraulics on site. Press stop to reset.', 'Kontrollera hydrauliken på plats. Tryck stopp för att återställa.'],
 [9, 'rStartAir', '<18', 2, 'Starting air low', 'Startluft låg', 'Are the compressors running? Look for a leak.', 'Går kompressorerna? Leta efter läckage.'], [9, 'yCallAll', 1, 1, 'Engineer on duty does not answer', 'Vakthavande maskinist svarar inte', 'Send someone to the engine room.', 'Skicka någon till maskinrummet.']];
root.SHIP = { P, A, name: 'M/S Nordvik' };

})(typeof window === 'undefined' ? globalThis : window);
