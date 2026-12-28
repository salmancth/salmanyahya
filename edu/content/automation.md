title: Automation
short: Electrical design, PLC programming with WAGO, Beckhoff and Siemens, and SCADA. From the first relay to a commissioned plant, with simulators in the browser.
intro: Automation makes machines do the right thing at the right moment, thousands of times a day. You draw, program and test in simulators, and learn the way of working used in real plants.
need: Only the browser for the simulators. Later it helps to have CODESYS or TwinCAT, which are free to try.
outcomes: read and draw electrical schematics; program PLCs from WAGO, Beckhoff and Siemens; build state machines that can be understood at three in the morning; scale signals, tune controllers and handle alarms; build SCADA displays that help the operator; test, commission and hand over a plant safely
=== What automation is, how logic works and what a PLC does. No earlier knowledge is needed.
+++ First steps
## what-is-automation | What is automation? | 15
You meet automation every day. A lift, a traffic light and a dishwasher all do the same three things, again and again:
1. **Sense.** A sensor tells what is happening. Is the door closed? How warm is the water?
2. **Think.** A controller compares it with what should happen.
3. **Act.** A motor, a valve or a lamp does something.
In a factory the thinking is done by a **PLC**, a computer that is made to endure heat, dust and vibration, and to work for twenty years.
There are two kinds of control. In **open loop** you do something without checking, like a toaster on a timer. In **closed loop** you measure the result and correct it, like a thermostat.
~~~sort Sense | Think | Act
Photocell at the garage door = Sense
PLC = Think
Electric motor = Act
Temperature sensor = Sense
Hydraulic valve = Act
Warning horn = Act
~~~
? A thermostat measures the temperature and turns the heat on and off. What is it?
- Open loop
+ Closed loop
- No automation
= It measures the result and corrects itself. That is feedback.
? What does a sensor do?
+ It tells the controller what is happening
- It decides what should happen
- It moves the machine
= Sensors are the eyes and ears. The controller is the brain and the motors are the muscles.
? Why is a PLC used in a factory and not an ordinary computer?
- It is prettier
+ It is made to run for years in tough surroundings, always at the same pace
- It has a better screen
= Reliability and predictable timing are worth more than raw speed.
## logic | Logic: AND, OR and NOT | 20
All control rests on questions with the answer yes or no, TRUE or FALSE. They are connected with three words.
| A | B | A AND B | A OR B | NOT A |
| 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 |
In an electrical circuit, two contacts **in series** are AND: both must be closed. Two **in parallel** are OR: one is enough. A contact that opens when you press it is NOT.
A machine often says something like this: "Run if the start button is pressed AND the door is closed AND NOT the emergency stop is pressed."
~~~py A microwave oven. `run` should be true when start is on, the door is closed and it is not too hot. `lamp` should be lit when it runs or when the door is open.
def oven(start, door_closed, too_hot):
    run = start
    lamp = False
    return run, lamp

print(oven(True, True, False))
--- check
for s in (0, 1):
    for d in (0, 1):
        for h in (0, 1):
            r, l = oven(bool(s), bool(d), bool(h)); w = bool(s and d and not h)
            assert bool(r) == w, f'With start={bool(s)}, door_closed={bool(d)}, too_hot={bool(h)}, run should be {w}.'
            assert bool(l) == (w or not d), f'With start={bool(s)}, door_closed={bool(d)}, too_hot={bool(h)}, the lamp should be {bool(w or not d)}.'
--- solution
def oven(start, door_closed, too_hot):
    run = start and door_closed and not too_hot
    lamp = run or not door_closed
    return run, lamp

print(oven(True, True, False))
~~~
? Two buttons must be pressed at the same time to start a press. Which logic is it?
+ AND
- OR
- NOT
= Both must be true. In reality a certified two-hand control is used, which also checks that they are pressed almost together.
? Three doorbell buttons ring the same bell. How are they connected?
- In series
+ In parallel
= One is enough, so it is OR.
? NOT (A OR B) is the same as
- NOT A OR NOT B
+ NOT A AND NOT B
- A AND B
= If neither may be on, both must be off. The rule is called De Morgan's law.
+++ Electricity
@old elkonstruktion 0 read-a-schematic
@old elkonstruktion 1 latching-circuit
+++ The PLC
@old wago 0 plc-cycle
@old wago 1 start-stop-motor
#! project-traffic-light | Project: the traffic light | 60
A pedestrian crossing is a small but complete automation. It has inputs, outputs, times and rules that must never be broken.
~~~py The light changes one step at a time. Write `next_step(state, button)`. The states come in the order `car green`, `car yellow`, `all red`, `walk`, `all red 2`, `car green`. The light stays at `car green` until someone presses the button. The other states go on by themselves.
def next_step(state, button):
    return state

state = "car green"
for button in [False, True, False, False, False, False]:
    state = next_step(state, button)
    print(state)
--- check
O = ["car green", "car yellow", "all red", "walk", "all red 2"]
assert next_step("car green", False) == "car green", 'Without a press the cars keep their green light.'
assert next_step("car green", True) == "car yellow", 'A press should lead to car yellow.'
for i in range(1, 5):
    for b in (False, True):
        w = O[(i + 1) % 5]; g = next_step(O[i], b); assert g == w, f'After {O[i]} comes {w}, but the function gives {g}.'
--- solution
def next_step(state, button):
    after = {"car yellow": "all red", "all red": "walk", "walk": "all red 2", "all red 2": "car green"}
    if state == "car green":
        return "car yellow" if button else "car green"
    return after[state]

state = "car green"
for button in [False, True, False, False, False, False]:
    state = next_step(state, button)
    print(state)
~~~
~~~do Take it further
- Draw the states as circles with arrows, and write on every arrow what is needed to move on
- Make a table with every state and which lamps are lit in it
- Decide the times. How long does an old person need to cross the street?
- What should happen if a lamp breaks? If the power fails?
- Time a real crossing and compare with your model
~~~
? Why is there a step where everybody has red?
- To save electricity
+ So that the last car has time to leave the crossing
- It is a fault
= Safety is about the change between states, not only about the states themselves.
? What must never be lit at the same time?
- Red and yellow for cars
+ Green for cars and green for pedestrians
- Two red lights
= Rules like this are called interlocks. In real traffic lights a separate part monitors it.
=== Electrical design and PLC programming in three environments. You build and test small machines.
+++ Electrical design
@old elkonstruktion 2 size-a-motor-feed
@old elkonstruktion 3 schematic-to-cabinet
@old elkonstruktion 4 voltage-drop
@old elkonstruktion 5 forward-and-reverse
@old elkonstruktion 6 fault-with-the-meter
+++ Signals
## signals | Digital and analogue signals | 25
A **digital** signal is on or off, usually 24 V or 0 V. An **analogue** signal says how much, for example 4–20 mA or 0–10 V.
Why does it begin at 4 mA and not 0? Because then 0 mA always means a fault: a broken wire or a sensor without power. The current is also the same along the whole cable, so long distances do not matter as they do with voltage.
The value is calculated with a straight line:
```
value = low + (mA - 4) / 16 * (high - low)
```
A sensor for 0–10 bar that gives 12 mA is exactly halfway: 5 bar. The PLC turns the current into a whole number. In a Siemens S7, 4–20 mA becomes 0–27648.
| Sensor | Good for |
| Inductive | Metal, a few millimetres away |
| Photocell | Almost anything that breaks or reflects light |
| Capacitive | Also liquid, plastic and grain |
| Pt100 | Temperature |
~~~drill analog
~~~
~~~drill ohm
~~~
~~~py Write `scale(ma, low, high)`. Return `None` if the current is below 3.6 or above 21 mA, because then something is broken. Values between 3.6 and 4 count as 4, and values between 20 and 21 as 20.
def scale(ma, low, high):
    return ma

print(scale(12, 0, 10))
--- check
assert scale(12, 0, 10) == 5, f'12 mA on 0–10 should be 5, but it is {scale(12, 0, 10)}.'
assert abs(scale(8, -50, 150) - 0) < 1e-9, '8 mA on −50 to 150 is 0. Do not forget to add low.'
assert scale(0, 0, 10) is None and scale(3.5, 0, 10) is None, 'Below 3.6 mA it is a broken wire. Return None.'
assert scale(22, 0, 10) is None, 'Above 21 mA it is a short circuit. Return None.'
assert scale(3.8, 0, 10) == 0 and scale(20.5, 0, 10) == 10, 'Limit the current to 4–20 before you calculate.'
--- solution
def scale(ma, low, high):
    if ma < 3.6 or ma > 21:
        return None
    ma = min(20, max(4, ma))
    return low + (ma - 4) / 16 * (high - low)

print(scale(12, 0, 10))
~~~
? A 4–20 mA sensor gives 0 mA. What does it mean?
- The lowest value
+ A fault, such as a broken wire
- The highest value
= The lowest value is 4 mA. That is the point of starting at 4.
? Which sensor sees a glass bottle best?
- Inductive
+ A photocell made for transparent objects
- Pt100
= An inductive sensor only sees metal.
? Why is a stop button wired as normally closed (NC)?
- It is cheaper
+ A broken wire then stops the machine by itself
- It lasts longer
= A fault should lead to the safe side. If it were normally open, a broken wire would only be noticed when you need to stop.
+++ WAGO and CODESYS
@old wago 2 code-to-terminals
@old wago 3 own-function-block
@old wago 4 fan-that-runs-on
@old wago 5 two-pumps
+++ Beckhoff and TwinCAT
@old beckhoff 0 how-twincat-is-built
@old beckhoff 1 variables-and-io
@old beckhoff 2 delay-with-ton
@old beckhoff 3 state-machine
@old beckhoff 4 drilling-machine
@old beckhoff 5 blink
+++ Siemens and TIA Portal
@old siemens 0 first-tia-project
@old siemens 1 ob-fc-fb-db
@old siemens 2 count-boxes
@old siemens 3 fault-online
@old siemens 4 one-button
@old siemens 5 analogue-values
#! project-sorting-line | Project: the sorting line | 240
A conveyor carries boxes. High ones are pushed to the side, low ones go straight on. After ten boxes on a pallet the conveyor stops and calls for a truck. Choose WAGO, Beckhoff or Siemens.
~~~do Design
- A list of inputs and outputs: name, address, type and what the signal means when it is 1
- A sequence with states, and for every state: what is on, and what is needed to move on
- What happens if a box gets stuck, the photocell is dirty or the air disappears? Give every fault an alarm with a time
- A schematic with power supply, fuses, PLC, two sensors, motor and valve
~~~
~~~do Program and test
- Build it with one block per function, and clear names
- Use the simulator in the software. Test every step of the sequence, and every alarm
- Test restart in the middle of a box
- Let another person run it without instructions, and note where they hesitate
- Save it in version control with a description of what each version changes
~~~
? The box should be pushed 0.4 seconds after the photocell. The conveyor gets a new speed. What is a better solution than a fixed time?
- A longer time
+ To count pulses from an encoder, so the distance decides
- A second photocell anywhere
= The distance is the same whatever the speed is.
=== Drives, servo, SCADA, control loops and commissioning. The work as it looks at a customer.
+++ Drives and motion
@old wago 6 variable-speed-drive
@old beckhoff 6 servo-axis
@old beckhoff 7 too-fast-to-see
+++ Networks and changes
@old siemens 6 profinet-and-hmi
@old wago 7 change-without-losing-values
@old siemens 7 compare-save-protect
+++ SCADA
@old scada 0 sensor-to-screen
@old scada 1 tags-and-protocols
@old scada 2 level-in-the-tank
@old scada 3 displays-that-help
@old scada 4 alarms
@old scada 5 store-the-right-amount
@old scada 6 who-may-do-what
@old scada 7 when-the-server-dies
+++ Control and commissioning
## pid | Tune a PID controller | 35
A thermostat that is only on or off makes the temperature swing. A **PID controller** gives exactly as much as is needed. It has three parts:
- **P** looks at the error **now**. A large error gives a large output.
- **I** looks at the error **over time**. It removes the small error that P leaves behind.
- **D** looks at how fast the error is **changing**, and brakes in time.
Tune a real process carefully. Begin with P only. Raise it until the process answers quickly without swinging. Then add I until the error disappears. Most loops in industry manage without D, because D amplifies noise.
**Integral windup** is a common trap. When the valve is already fully open but the error remains, the I part keeps growing. Afterwards the value shoots far past the target. The cure is to stop the I part when the output has reached its limit.
~~~py Finish the controller. Limit the output to 0–100, and let the I part grow only when the output is not limited. The simulation is an oven that should reach 60 degrees.
class PI:
    def __init__(self, kp, ki):
        self.kp, self.ki, self.total = kp, ki, 0

    def step(self, target, value, dt):
        error = target - value
        self.total += error * dt
        return self.kp * error + self.ki * self.total

def simulate(controller, target=60, seconds=600):
    temp, history = 20, []
    for _ in range(seconds):
        power = max(0, min(100, controller.step(target, temp, 1)))
        temp += (power * 0.02 - (temp - 20) * 0.01)
        history.append(temp)
    return history

h = simulate(PI(8, 0.1))
print("highest", round(max(h), 1), " final", round(h[-1], 1))
--- check
c = PI(8, 0.1); o = c.step(60, 20, 1)
assert 0 <= o <= 100, f'The output is {o}. Limit it to 0–100 in step().'
h = simulate(PI(8, 0.1))
assert abs(h[-1] - 60) < 0.5, f'The oven should end near 60 degrees, but it is {h[-1]:.1f}.'
assert max(h) < 62, f'The temperature shoots up to {max(h):.1f}. Do not let the I part grow while the output is limited.'
--- solution
class PI:
    def __init__(self, kp, ki):
        self.kp, self.ki, self.total = kp, ki, 0

    def step(self, target, value, dt):
        error = target - value
        total = self.total + error * dt
        out = self.kp * error + self.ki * total
        if 0 <= out <= 100:
            self.total = total
        return max(0, min(100, out))

def simulate(controller, target=60, seconds=600):
    temp, history = 20, []
    for _ in range(seconds):
        power = max(0, min(100, controller.step(target, temp, 1)))
        temp += (power * 0.02 - (temp - 20) * 0.01)
        history.append(temp)
    return history

h = simulate(PI(8, 0.1))
print("highest", round(max(h), 1), " final", round(h[-1], 1))
~~~
? The temperature settles at 58 degrees when it should be 60. Which part is missing?
- P
+ I
- D
= P needs an error to give an output. The I part continues until the error is gone.
? The value swings back and forth without stopping. What do you try first?
+ Lower the gain
- Raise the gain
- Add more D
= Too strong a reaction gives swings. Also check for a sticking valve, which looks the same in a chart.
? Why is D seldom used on a noisy flow signal?
- It is slow
+ It reacts to every little jump, and the valve wears out
- It is expensive
= Noise changes quickly, and that is exactly what D amplifies.
## commissioning | Commissioning and FAT | 35
A machine that works at the workshop does not automatically work at the customer. Commissioning is a ladder, and you do not skip any step.
1. **FAT** at the workshop: test everything that is possible to test with the customer present, before it is transported.
2. **Cold checks** on site, without voltage: tightening, polarity, protective earth, insulation.
3. **I/O test:** every signal from the sensor to the program and to the screen, one by one. Tick it off.
4. **Hand operation:** one motor at a time. Right direction? Does the limit switch stop it?
5. **Automatic without product,** then with product, then at full speed.
6. **SAT:** the customer approves on site.
Never force a signal without writing it down, and remove all forcing before you leave. No one works alone inside the guard. Lock and tag the main switch.
~~~py Write `ready(tests)` that says if the machine may be handed over. Return a list with the names of the tests that stop it: critical tests that have not passed, and forced signals that remain. An empty list means ready.
tests = [
    {"name": "emergency stop", "critical": True, "result": "pass", "forced": False},
    {"name": "limit switch B3", "critical": True, "result": "fail", "forced": False},
    {"name": "lamp H2", "critical": False, "result": "fail", "forced": False},
    {"name": "level B7", "critical": False, "result": "pass", "forced": True},
    {"name": "door switch S4", "critical": True, "result": None, "forced": False},
]

def ready(tests):
    return []

print(ready(tests))
--- check
r = ready(tests)
assert "limit switch B3" in r, 'A critical test has failed and should stop the handover.'
assert "door switch S4" in r, 'A critical test that has not been run (None) has not passed either.'
assert "level B7" in r, 'A forced signal remains. That must always stop a handover.'
assert r == ["limit switch B3", "level B7", "door switch S4"], f'Only those three should stop it, in the same order as in the list. You got {r}.'
--- solution
tests = [
    {"name": "emergency stop", "critical": True, "result": "pass", "forced": False},
    {"name": "limit switch B3", "critical": True, "result": "fail", "forced": False},
    {"name": "lamp H2", "critical": False, "result": "fail", "forced": False},
    {"name": "level B7", "critical": False, "result": "pass", "forced": True},
    {"name": "door switch S4", "critical": True, "result": None, "forced": False},
]

def ready(tests):
    return [t["name"] for t in tests if t["forced"] or (t["critical"] and t["result"] != "pass")]

print(ready(tests))
~~~
> Write a fault list from the first day, with an owner and a date, and go through it with the customer every afternoon. Trust grows from open lists, not from promises.
? Why is every signal tested all the way to the screen?
- The customer pays for it
+ A swapped cable or tag is otherwise discovered only when the machine is running
- It is a tradition
= A swapped limit switch can destroy a machine on the first cycle.
? The motor turns the wrong way at the first test. What do you do?
- Change it in the program
+ Switch off and lock, check with the schematic and swap two phases in the right place
- Leave it
= If it is hidden in the program, the drawing is wrong, and the next electrician walks into the trap. With a drive you set the direction there and document it.
? What do you do before you go inside a guard?
- Press stop on the screen
+ Switch off, lock with your own padlock and check that it is dead
- Ask a colleague to keep watch
= A stop on the screen is only a request to a program. Your own lock is physical.
@old elkonstruktion 7 emergency-stop
#! project-tank-plant | Project: tank with SCADA and handover | 480
Build a small process as a complete delivery: a tank with a pump, a valve, a level sensor and a heater. Simulate the process in the PLC if you have no hardware.
~~~do Deliver
- A description of functions that the customer can approve, without code
- PLC program with hand and automatic, interlocks and alarms with delay
- Level or temperature control with a tuned PI controller, and a trend that shows the response
- Three displays: overview, operation and trend. Follow the lesson about displays that help
- Users with different permissions, and storage of history
- A FAT protocol with at least 25 tests, signed by someone else
- Backup of all projects, a manual of four pages and a list of spare parts
~~~
~~~do Practise the difficult part
- Break the connection between PLC and SCADA. What does the operator see?
- Pull the power in the middle of filling. Is the restart safe?
- Give the sensor a false value. Does your program notice it?
~~~
=== Architecture, data, functional safety and modernisation. For those who lead projects.
+++ Structure and data
## program-architecture | Program structure for large machines | 35
A machine with 40 motors cannot be a single long program. Divide it in the same way as the machine is built, which is the idea in the standard ISA-88:
- **Unit:** the whole machine, with its operating modes
- **Equipment module:** a function, such as "infeed"
- **Control module:** one motor, one valve
Every level only talks to its nearest neighbours. The infeed asks the motor to run. It never writes directly to the output.
Let all machines have **the same states**. The PackML model is widely used: `Stopped`, `Resetting`, `Idle`, `Starting`, `Execute`, `Completing`, `Complete`, `Holding`, `Held`, `Aborting`, `Aborted` and more. The operator recognises every machine, and the SCADA system can count time in each state without special code.
```
TYPE E_State : (Stopped, Resetting, Idle, Starting, Execute, Stopping, Aborted); END_TYPE

CASE eState OF
  E_State.Idle:     IF bStart THEN eState := E_State.Starting; END_IF
  E_State.Starting: IF bAllReady THEN eState := E_State.Execute; END_IF
END_CASE
IF bEmergency THEN eState := E_State.Aborted; END_IF
```
~~~py Write `move(state, command)` for a simplified machine. Allowed: `reset` from Stopped to Idle, `start` from Idle to Execute, `stop` from Idle or Execute to Stopped, `clear` from Aborted to Stopped, and `abort` from **every** state to Aborted. Everything else leaves the state unchanged.
def move(state, command):
    return state

s = "Stopped"
for c in ["start", "reset", "start", "abort", "reset", "clear"]:
    s = move(s, c)
    print(c, "->", s)
--- check
S = ["Stopped", "Idle", "Execute", "Aborted"]
W = {("Stopped", "reset"): "Idle", ("Idle", "start"): "Execute", ("Idle", "stop"): "Stopped", ("Execute", "stop"): "Stopped", ("Aborted", "clear"): "Stopped"}
for s in S:
    for c in ("reset", "start", "stop", "clear", "abort"):
        w = "Aborted" if c == "abort" else W.get((s, c), s); g = move(s, c); assert g == w, f'{c} in {s} should give {w}, but gives {g}.'
--- solution
def move(state, command):
    if command == "abort":
        return "Aborted"
    table = {
        ("Stopped", "reset"): "Idle",
        ("Idle", "start"): "Execute",
        ("Idle", "stop"): "Stopped",
        ("Execute", "stop"): "Stopped",
        ("Aborted", "clear"): "Stopped",
    }
    return table.get((state, command), state)

s = "Stopped"
for c in ["start", "reset", "start", "abort", "reset", "clear"]:
    s = move(s, c)
    print(c, "->", s)
~~~
? Two places in the program write to the same output. What happens?
- Both apply
+ The one that is written last in the cycle wins
- The PLC stops
= Let a single block own each output, and let the others send requests to it.
? Why have the same states in all machines?
+ Operators, technicians and systems recognise them everywhere
- It is required by law
- It gives a faster cycle
= Training, fault finding and statistics become the same for the whole factory.
? What do you do with a function that is used in 40 places?
- Copy it 40 times
+ Make a tested function block in a library with a version number
- Write it once and never change it
= One fault is corrected in one place, and you know which machines have which version.
## oee | Measure what production loses | 30
**OEE** is one number for how well a machine is used. It is built from three parts:
- **Availability** = running time / planned time. Loses to stops.
- **Performance** = (ideal time per piece × pieces) / running time. Loses to slow running and short stops.
- **Quality** = good pieces / all pieces. Loses to scrap.
OEE is the three multiplied. 90 percent of each gives only 73 percent.
The number itself is not the goal. What is valuable is to see **which** loss is the largest, and what the three most common causes are. Do not compare two different machines, and never use the number to judge people. Then it will only be polished.
~~~py Write `oee(planned, stopped, ideal, made, scrap)`. Times are in minutes, `ideal` is minutes per piece. Return the four values availability, performance, quality and OEE as fractions rounded to three decimals.
def oee(planned, stopped, ideal, made, scrap):
    return 0, 0, 0, 0

print(oee(480, 60, 0.5, 756, 21))
--- check
r = oee(480, 60, 0.5, 756, 21)
assert abs(r[0] - 0.875) < 1e-3, f'Availability is (480 − 60) / 480 = 0.875, not {r[0]}.'
assert abs(r[1] - 0.9) < 1e-3, f'Performance is 0.5 × 756 / 420 = 0.9, not {r[1]}.'
assert abs(r[2] - 0.972) < 1e-3, f'Quality is (756 − 21) / 756 = 0.972, not {r[2]}.'
assert abs(r[3] - 0.766) < 1e-3, f'OEE should be 0.766, not {r[3]}. Multiply the values before you round.'
assert oee(480, 480, 0.5, 0, 0)[3] == 0, 'A machine that stood still all day should give 0, not an error.'
--- solution
def oee(planned, stopped, ideal, made, scrap):
    run = planned - stopped
    availability = run / planned if planned else 0
    performance = ideal * made / run if run else 0
    quality = (made - scrap) / made if made else 0
    total = availability * performance * quality
    return tuple(round(x, 3) for x in (availability, performance, quality, total))

print(oee(480, 60, 0.5, 756, 21))
~~~
? Performance comes out at 115 percent. What is probably wrong?
- The operators work too fast
+ The ideal time per piece is set too long
- Nothing
= More than 100 percent of the possible cannot be made. Check the ideal time.
? A machine has many stops of 20 seconds that nobody reports. Where are they seen?
- In quality
+ In lower performance
- Nowhere
= They are not registered as stops, but fewer pieces are made than the time allows.
? What do you do with the OEE figure?
- Put it on a poster
+ Find the largest loss and work on its most common cause
- Compare the shifts and reward the best
= Measurement without action is only a cost.
## opc-ua | OPC UA and data to other systems | 35
Machines from different suppliers must be understood by the same systems. **OPC UA** is the open standard that most agree on. Unlike older protocols, it does not only send a number. It describes what the number **is**: name, unit, type, time and quality.
Quality is important. A value can be `Good`, `Uncertain` or `Bad`. A report that calculates with bad values looks right and is wrong.
Three ways of getting data:
- **Read** on request
- **Subscribe:** the server says when something changes. This is almost always better than asking every second.
- **Methods:** ask the machine to do something, with an answer
Security is built in with certificates and encryption. Choose `Sign & Encrypt`, trust each certificate by hand, and never leave anonymous access open. **MQTT** is a common partner when many small devices send to a cloud service.
Let the factory network and the office network meet in a zone in between, and let data flow outwards. The MES system should ask for a batch, not write in the PLC's memory.
~~~py Reduce the traffic. `deadband(values, limit)` should send the first value, and after that only those that differ from the **last sent** value by at least `limit`, and also every change of quality. Every value is `(number, quality)`.
def deadband(values, limit):
    return values

data = [(20.0, "Good"), (20.1, "Good"), (20.2, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")]
print(deadband(data, 0.5))
--- check
r = deadband([(20.0, "Good"), (20.1, "Good"), (20.2, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")], 0.5)
assert (20.6, "Bad") in r, 'A change of quality must always be sent, even if the number is the same.'
assert r == [(20.0, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")], f'You got {r}.'
s = deadband([(i * 0.25, "Good") for i in range(9)], 0.5)
assert len(s) == 5, 'The value creeps slowly upwards. Compare with the last value that was sent, not with the one before.'
assert deadband([], 1) == [], 'An empty list should give an empty list.'
--- solution
def deadband(values, limit):
    sent = []
    for number, quality in values:
        if not sent or quality != sent[-1][1] or abs(number - sent[-1][0]) >= limit:
            sent.append((number, quality))
    return sent

data = [(20.0, "Good"), (20.1, "Good"), (20.2, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")]
print(deadband(data, 0.5))
~~~
? A value comes with the quality Bad. What does the report do?
- Uses it as usual
+ Leaves it out and shows that data is missing
- Replaces it with zero
= Zero is a real value. Honest gaps are better than false curves.
? Why subscribe instead of asking every second?
+ Only changes are sent, and nothing is missed between the questions
- It is more secure
- The PLC requires it
= Less load and better resolution at the same time.
? The office wants to write recipes directly to addresses in the PLC. What do you suggest?
- Open the port
+ An interface where the recipe is received, checked and confirmed by the PLC
- A USB stick
= The PLC must be able to refuse unreasonable values and changes in the middle of a batch.
+++ Safety and the future
## functional-safety | Functional safety | 40
Some functions must work when everything else fails: the emergency stop, a door switch, a light curtain. They are designed according to rules of their own.
The order is fixed. First **remove** the danger by design. Then **guard** against what remains. Last **warn** and train. A sign is never the first solution.
The standard EN ISO 13849-1 gives a required level, **PLr**, from a to e, through three questions:
| Question | Low | High |
| How serious can the injury be? | S1 slight | S2 serious or death |
| How often is someone there? | F1 seldom, briefly | F2 often, long |
| Is it possible to avoid? | P1 possible | P2 hardly possible |
Then it must be **shown** by calculation and testing that the solution reaches the level. The parts have figures for reliability, and the structure (category), fault detection and protection against common causes are weighed in. The validation is written down.
A safety PLC resembles an ordinary one, but has double processors that check each other. A normal PLC must never be the only thing that protects a person.
In the EU the new Machinery Regulation, (EU) 2023/1230, replaces the older Machinery Directive from January 2027. Always work with the current text and with a qualified person. This lesson gives you the language, not the authority.
~~~py Write `plr(s, f, p)` with 1 or 2 as inputs. The ladder is: S1F1P1 a, S1F1P2 b, S1F2P1 b, S1F2P2 c, S2F1P1 c, S2F1P2 d, S2F2P1 d, S2F2P2 e. Can you do it with one line of arithmetic?
def plr(s, f, p):
    return "a"

print(plr(2, 1, 2))
--- check
W = {(1,1,1): 'a', (1,1,2): 'b', (1,2,1): 'b', (1,2,2): 'c', (2,1,1): 'c', (2,1,2): 'd', (2,2,1): 'd', (2,2,2): 'e'}
for k, w in W.items(): assert plr(*k) == w, f'S{k[0]} F{k[1]} P{k[2]} should be {w}, but the function gives {plr(*k)}.'
--- solution
def plr(s, f, p):
    return "abcde"[(s - 1) * 2 + (f - 1) + (p - 1)]

print(plr(2, 1, 2))
~~~
? What comes first when you have found a danger?
- A warning sign
+ To design it away
- Protective gloves
= A danger that does not exist cannot hurt anyone. Signs depend on somebody reading them.
? Operators tape over a door switch. What is the most likely reason?
- They are careless
+ The protection makes the work difficult, so the design needs to change
- The tape was free
= Make it easy to do the right thing. Defeating a guard must also be stopped at once and talked about.
? The machine stops with the emergency stop. What should happen when the button is pulled out again?
- It starts at once
+ Nothing, until somebody resets and starts it deliberately
- It runs slowly
= A restart must never come as a surprise to someone who is inside.
## migration | Replace an old control system | 35
A 25-year-old PLC still runs, but spare parts are only found at auctions. The change must be made in a weekend. The secret is that 90 percent of the work happens before.
1. **Take stock.** Upload the program that is really running and compare with the archive. Photograph the cabinet. Interview the operators: what does it do that is not in any document?
2. **Freeze.** Agree that no changes are made during the project, or are entered in both.
3. **Understand, do not translate.** Automatic conversion also carries over old mistakes. Describe the function first.
4. **Simulate.** Test the new program against a model of the machine.
5. **Plan the weekend hour by hour,** with a point where you decide to go back.
6. **Keep the old one** until the new one has worked for an agreed time.
~~~py Is there time? Every step has a duration, and the way back takes `rollback` hours. Return the name of the last step that may be **started** so that there is still time to finish it and then go all the way back before the stop is over. Return `None` if not even the first fits.
steps = [("dismantle", 6), ("install", 14), ("I/O test", 10), ("trial run", 12), ("fine tuning", 8)]

def last_safe_step(steps, window, rollback):
    return steps[-1][0]

print(last_safe_step(steps, 60, 16))
--- check
assert last_safe_step(steps, 60, 16) == "trial run", f'After the trial run 42 hours have passed, and 42 + 16 is less than 60. After fine tuning it is 50 + 16, which is too much. You got {last_safe_step(steps, 60, 16)}.'
assert last_safe_step(steps, 66, 16) == "fine tuning", 'With 66 hours everything fits exactly.'
assert last_safe_step(steps, 20, 16) is None, 'If not even the first step fits, return None.'
--- solution
steps = [("dismantle", 6), ("install", 14), ("I/O test", 10), ("trial run", 12), ("fine tuning", 8)]

def last_safe_step(steps, window, rollback):
    passed, last = 0, None
    for name, hours in steps:
        passed += hours
        if passed + rollback > window:
            break
        last = name
    return last

print(last_safe_step(steps, 60, 16))
~~~
? The program in the archive differs from the one in the PLC. Which one is right?
- The one in the archive
+ The one that runs, until you have understood the differences
- The newest file
= Someone has solved a real problem on site. Find out which, or you will build the fault back in.
? What is the danger of converting the program automatically?
- It takes too long
+ You carry over old faults and code that nobody understands
- It is forbidden
= The conversion is a help for understanding, but the function should be described anew.
? On Sunday at 14:00 the trial run is not finished and the decision point has come. What do you do?
- Try for two more hours
+ Follow the plan and go back
- Call the customer on Monday
= Production on Monday was the promise. You try again better prepared, with everything you have learned.
#! project-modernise-a-line | Final project: modernise a production line | 1200
You are the project manager for a line with a filler, a capper, a labeller and a packing machine. The control systems are from three decades. Production may stop for one weekend.
~~~do Preparation
- A pre-study: present state, risks, three alternatives with cost and your recommendation
- An architecture with units, modules and common states, and a naming standard of one page
- A risk assessment for one machine, with PLr for every safety function. Have it reviewed by a qualified person
- A network plan with zones, OPC UA to SCADA and data to the production system
~~~
~~~do Carry it out in simulation
- Program at least two of the machines and connect them so that a stop in one is handled by the others
- A SCADA overview with OEE and the three largest causes of stops
- A simulated FAT with a customer who is allowed to be difficult
- An hour-by-hour plan for the weekend, with a decision point and a way back
~~~
~~~do Hand over
- Documentation that a stranger can use to find a fault within 15 minutes. Test it
- Training for operators and maintenance, one hour each
- A follow-up after four weeks: did it become as we promised?
- A review with three things you would do in another way
~~~
? The customer wants to skip the FAT to save a week. What do you answer?
- Of course
+ Show what faults cost on site compared with in the workshop, and offer a shorter FAT on the critical parts
- Refuse to continue
= A fault that takes one hour in the workshop can take a day on site, with production standing still.
