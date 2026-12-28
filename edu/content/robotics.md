title: Robotics
short: Program a robot arm in RAPID in the browser, and learn the mathematics, sensors, safety and planning behind it. From first movement to a finished cell.
intro: Move a robot arm with real RAPID code from the first level. Then you learn what happens inside: how it finds its way, how it senses and how it works safely beside people.
need: Only the browser. School mathematics is enough to begin with, and the rest is explained when it is needed.
outcomes: program an industrial robot in RAPID; explain coordinates, tools and work objects; calculate where the arm ends up and how it gets there; choose grippers, sensors and cameras for a task; assess risks around a robot; plan, build and hand over a robot cell
=== What a robot is and how you make it move. You program an arm in the browser.
+++ Meet the robot
## what-is-a-robot | What is a robot? | 15
A robot is a machine that can **sense, think and act** in the physical world. A vacuum robot, a drone and a welding arm in a car factory are all robots. A chat program is not, because it has no body.
The classic industrial robot is an arm with six joints. Compare with your own: shoulder, elbow and wrist. Six joints are needed to reach any point **from any direction**.
| Type | Good at |
| Six-axis arm | Almost everything: welding, painting, handling |
| SCARA | Fast assembly from above |
| Delta | Picking light things extremely fast |
| Collaborative robot | Working near people, slowly and with sensitive joints |
| Mobile robot (AMR) | Carrying things through a building |
Robots are good at what is dull, dirty, dangerous or requires the same precision ten thousand times. People are better at what is new, soft or unexpected.
~~~sort Good for a robot | Better for a person
Stack 800 equal boxes per hour = Good for a robot
Comfort a worried customer = Better for a person
Weld the same seam all day = Good for a robot
Untangle a knotted cable = Better for a person
Work in a room full of paint fumes = Good for a robot
~~~
? Why do many industrial robots have six joints?
- Six is a lucky number
+ Three are needed for the position and three for the direction
- Five would be too weak
= Position has x, y and z, and direction has three angles. Together that is six.
? Which robot picks chocolates from a conveyor two times a second?
+ A delta robot
- A collaborative robot
- A mobile robot
= Its light arms and motors that stand still make it extremely fast.
? What makes something a robot?
- That it looks like a person
+ That it senses, decides and acts in the physical world
- That it is made of metal
= Most robots do not look like people at all.
## coordinates | Coordinates and angles | 20
To send a robot somewhere you must be able to say where. We use three numbers: **x** forwards, **y** to the left and **z** up. This is the usual rule for robots, and you can show it with your right hand: thumb up is z, index finger forwards is x, middle finger to the left is y.
Angles tell the direction. A whole turn is 360 degrees. Positive rotation is anticlockwise, seen from above.
Suppose that an arm of length `r` points at the angle `a`. Its tip is then at:
```
x = r * cos(a)
y = r * sin(a)
```
At 0 degrees it points straight along x. At 90 degrees straight along y. The arm has not become longer, it has only turned.
~~~drill angle
~~~
~~~py Write `tip(length, degrees)`, which returns x and y for the tip of the arm, rounded to one decimal. Python calculates in radians, so use `math.radians`.
import math

def tip(length, degrees):
    return 0, 0

for a in (0, 30, 90, 180):
    print(a, tip(100, a))
--- check
for a, w in ((0, (100, 0)), (30, (86.6, 50)), (90, (0, 100)), (180, (-100, 0)), (270, (0, -100))):
    g = tip(100, a); assert abs(g[0] - w[0]) < 0.06 and abs(g[1] - w[1]) < 0.06, f'At {a} degrees the tip should be at {w}, but you got {g}.'
--- solution
import math

def tip(length, degrees):
    a = math.radians(degrees)
    return round(length * math.cos(a), 1), round(length * math.sin(a), 1)

for a in (0, 30, 90, 180):
    print(a, tip(100, a))
~~~
? An arm 100 mm long points at 90 degrees. Where is the tip?
- x = 100, y = 0
+ x = 0, y = 100
- x = 100, y = 100
= At 90 degrees it points straight along the y axis.
? What does z usually mean for a robot?
- Forwards
+ Up
- Speed
= x forwards, y to the left, z up.
? The program gives strange positions, and you wrote math.cos(90). What is wrong?
+ Python expects radians, not degrees
- cos cannot be used for robots
- 90 is too much
= Write math.cos(math.radians(90)). Confusing units has crashed real space probes.
+++ Program the arm
@old robotik 0 where-is-the-robot
@old robotik 1 movej-or-movel
@old robotik 2 grip-and-wait
#! project-draw | Project: teach a robot to draw | 90
A robot program is a list of points with a way between them. You can invent one with paper and a friend before you touch a robot.
~~~py Make the points for a regular polygon, such as a square or a hexagon, with the centre in `(cx, cy)`. The first point is at angle 0. The last must be the same as the first, so that the shape is closed. Round to one decimal.
import math

def polygon(sides, radius, cx, cy):
    points = []
    return points

for p in polygon(6, 50, 300, 0):
    print(p)
--- check
p = polygon(4, 10, 100, 50)
assert len(p) == 5, f'A square needs 5 points: four corners and back to the first. You got {len(p)}.'
w = [(110, 50), (100, 60), (90, 50), (100, 40), (110, 50)]
for i, (a, b) in enumerate(zip(p, w), 1): assert abs(a[0] - b[0]) < 0.06 and abs(a[1] - b[1]) < 0.06, f'Point {i} should be {b}, but it is {tuple(a)}.'
assert len(polygon(6, 5, 0, 0)) == 7, 'It should work with any number of sides.'
--- solution
import math

def polygon(sides, radius, cx, cy):
    points = []
    for i in range(sides + 1):
        a = 2 * math.pi * i / sides
        points.append((round(cx + radius * math.cos(a), 1), round(cy + radius * math.sin(a), 1)))
    return points

for p in polygon(6, 50, 300, 0):
    print(p)
~~~
~~~do Without a robot
- Draw a house on squared paper and write down the points in order
- Add "pen down" and "pen up"
- Let a friend be the robot, with closed eyes, and read the program aloud
- Find the instruction that was unclear and improve it
- Try the same program in the robot playground at salmanyahya.com
~~~
? Why must the robot lift the pen between two shapes?
+ Otherwise it draws a line there
- To rest
- To go faster
= A robot does exactly what you say, including what you forgot to say.
? You want a circle, but the robot only draws straight lines. What do you do?
- It cannot be done
+ Use many short lines, so that the eye sees a circle
- Raise the speed
= A polygon with 60 sides looks round. Real robots also have a command for arcs.
? Your friend followed the program and drew a mirrored house. What is the most likely reason?
+ You did not agree on which way is positive
- The friend was careless
- The paper was too small
= Always say where the origin is and which way the axes point. It is the most common mistake with new robots too.
? Which is best to do before a robot runs a new program at full speed?
- Nothing, if the code looks right
+ Run it slowly, step by step, with a hand on the stop
- Ask it to be careful
= Reduced speed in manual mode is the rule in industry, and it has saved many tools and fingers.
=== Safe programs, frames, grippers and sensors. The robot handles real tasks.
+++ RAPID in practice
@old robotik 3 loops-and-safety
@old robotik 4 do-not-run-into
@old robotik 5 block-missing
@old robotik 6 stack-on-a-pallet
+++ Frames and sensors
## frames | Frames: tool, world and work object | 30
"100 mm forwards" means nothing until you have said **from what**. A robot uses several coordinate systems, called **frames**.
- **World:** the corner of the cell
- **Base:** the foot of the robot
- **Work object** (`wobj`): the table or the fixture
- **Tool** (`tooldata`), with the **TCP** at the tip of the tool
Program all points in the work object. If the table is moved, you measure the table again, and all 200 points follow. If you have programmed in the base, you must teach all of them again.
Going from one frame to another is a rotation followed by a move:
```
x_world = tx + x*cos(a) - y*sin(a)
y_world = ty + x*sin(a) + y*cos(a)
```
~~~py The table is at `(tx, ty)` and turned `a` degrees. Write `to_world` and also the way back, `to_table`. Round to two decimals.
import math

def to_world(x, y, tx, ty, a):
    return x, y

def to_table(x, y, tx, ty, a):
    return x, y

w = to_world(100, 50, 600, 200, 30)
print(w, to_table(*w, 600, 200, 30))
--- check
def near(g, w): return all(abs(a - b) < 0.03 for a, b in zip(g, w))
assert near(to_world(100, 0, 600, 200, 90), (600, 300)), f'A table that is turned 90 degrees: the point (100, 0) should be at (600, 300), not {to_world(100, 0, 600, 200, 90)}.'
assert near(to_world(100, 50, 600, 200, 30), (661.6, 293.3)), 'Check the signs in the formula.'
for a in (0, 30, 90, 200):
    g = to_table(*to_world(120, -40, 500, 100, a), 500, 100, a); assert near(g, (120, -40)), f'Out and back should give the same point, but at {a} degrees it became {g}. Subtract the position first, then turn the other way.'
--- solution
import math

def to_world(x, y, tx, ty, a):
    a = math.radians(a)
    return round(tx + x * math.cos(a) - y * math.sin(a), 2), round(ty + x * math.sin(a) + y * math.cos(a), 2)

def to_table(x, y, tx, ty, a):
    a = math.radians(a)
    dx, dy = x - tx, y - ty
    return round(dx * math.cos(a) + dy * math.sin(a), 2), round(-dx * math.sin(a) + dy * math.cos(a), 2)

w = to_world(100, 50, 600, 200, 30)
print(w, to_table(*w, 600, 200, 30))
~~~
? The fixture has been moved 12 mm. What do you do in a well-made program?
- Teach all the points again
+ Measure the work object again
- Add 12 everywhere
= That is why points belong to the work object.
? The gripper is replaced by a longer one. What must be updated?
- The work object
+ The tool data: TCP, weight and centre of gravity
- Nothing
= With the wrong TCP it crashes into the table. With the wrong weight it moves badly and collision detection reacts at the wrong time.
? What is the TCP?
- The robot's network protocol
+ The point on the tool that the program moves
- The centre of the base
= Tool centre point. In robotics it has nothing to do with networks.
## grippers-and-sensors | Grippers and sensors | 25
The gripper is what meets reality. Choose it from the part, not from the catalogue.
| Gripper | Suits | Watch out for |
| Two-finger, pneumatic | Hard parts of a known size | Loses air: does it drop the part? |
| Electric | Adjustable force and opening | Slower, more expensive |
| Vacuum | Flat, sealed surfaces: boxes, glass, sheet metal | Dust, holes, oil |
| Magnet | Steel | Picks up two sheets at once |
How strong must it be? With two fingers, friction must hold the weight, also when the robot accelerates:
```
F = m * (g + a) * safety / (2 * friction)      force per finger
```
Always **check** that the gripper really has the part, with a vacuum switch or a sensor in the finger. Without it the robot goes on happily with nothing.
~~~calc
Part 2 kg, acceleration 5 m/s², g = 9.8, friction 0.4, safety 2. Force per finger? = 74 ± 1 N
The same part, but with rubber on the fingers: friction 0.8. Force per finger? = 37 ± 1 N
A suction cup with an area of 20 cm² and an under-pressure of 0.6 bar lifts how much, in theory? 1 bar = 10 N per cm². = 120 ± 2 N
~~~
? The robot often drops cardboard boxes when it goes fast. What do you check first?
- The colour of the boxes
+ The vacuum, the cups and the acceleration
- The language of the program
= Dust and worn cups are the most common reasons. A lower acceleration with the part in the gripper often solves the rest.
? The air disappears while the gripper holds a part of 15 kg. What must happen?
- The part falls
+ The gripper keeps its hold, for example with a spring or a check valve
- The robot goes on
= Losing energy must not create a danger. It is part of the risk assessment.
? How does the robot know that it got the part?
- It feels it
+ Through a sensor that the program waits for, with a time limit
- It always gets it
= Wait for the signal, and handle the case where it does not come.
#! project-pick-and-place | Project: pick and place with fault handling | 240
A pick-and-place station is the most common robot job in the world. You will build one that can handle reality.
~~~do Program in the playground or in the free part of RobotStudio
- Pick from two places and put on a pallet with 3 × 2 parts in two layers
- All points belong to a work object. Move it, and show that everything follows
- Approach and leave straight up, with a low speed near the part
- If the part is missing: try again once, then raise an alarm and go to a safe position
- The program can be stopped anywhere and started again without crashing
- Count the cycle time, and make it ten percent shorter without higher top speed
~~~
~~~calc
The cycle is 7.5 seconds. How many parts per hour? = 480 ± 1 parts
The robot runs 16 hours a day with 85 percent availability. How many parts per day? = 6528 ± 15 parts
~~~
? How do you shorten the cycle without higher speed?
- Remove the safety height completely
+ Use zones, so that the robot does not stop at every intermediate point
- Shorten the wait for the gripper to zero
= Fly past the points where accuracy is not needed, such as with z50.
? The part is missing, and the robot raises an alarm. What should the operator see?
- Error 4711
+ Which part is missing, where, and what to do before pressing start
- Nothing, the robot just stops
= A good alarm lets the operator solve the problem without calling you.
? Why approach the part from straight above, slowly for the last centimetres?
+ The gripper does not push the part away, and small errors in position do less harm
- It looks more careful
- The robot can only move vertically
= Go fast in free air and slowly near things. You lose little time and gain a lot of reliability.
=== The mathematics of the arm, smooth movement, integration and safety. You take responsibility for a cell.
+++ How the arm works
## forward-kinematics | Forward kinematics | 35
**Forward kinematics** answers the question: if the joints have these angles, where is the tool?
For an arm with two links in a plane, you walk along the arm. Each new angle is added to the previous ones, because the elbow follows when the shoulder turns:
```
x = L1*cos(t1) + L2*cos(t1 + t2)
y = L1*sin(t1) + L2*sin(t1 + t2)
```
For six joints it is done with 4 × 4 matrices, one per joint, which are multiplied. The idea is the same. There is always exactly one answer.
~~~py Write `forward(lengths, angles)` for an arm with **any number** of links in a plane. The angles are in degrees and relative to the previous link. Return x, y and the total direction in degrees, rounded to two decimals.
import math

def forward(lengths, angles):
    return 0, 0, 0

print(forward([400, 300], [30, 45]))
--- check
def near(g, w): return all(abs(a - b) < 0.02 for a, b in zip(g, w))
assert near(forward([100], [90]), (0, 100, 90)), 'One link straight up should give (0, 100, 90).'
assert near(forward([100, 100], [0, 90]), (100, 100, 90)), f'Shoulder 0 and elbow 90 should give (100, 100, 90), but you got {forward([100, 100], [0, 90])}. Add up the angles along the way.'
assert near(forward([400, 300], [30, 45]), (424.06, 489.78, 75)), 'Check the sum of the angles.'
assert near(forward([10, 10, 10], [90, -90, -90]), (10, 0, -90)), 'It should work with three links as well.'
--- solution
import math

def forward(lengths, angles):
    x = y = total = 0
    for length, angle in zip(lengths, angles):
        total += angle
        x += length * math.cos(math.radians(total))
        y += length * math.sin(math.radians(total))
    return round(x, 2), round(y, 2), round(total, 2)

print(forward([400, 300], [30, 45]))
~~~
? How many answers does forward kinematics have?
+ Exactly one
- Two
- Any number
= The angles determine the position completely. The other way round is worse.
? A joint near the base is 0.1 degrees wrong, and the arm is 1 metre long. How large is the error at the tip, roughly?
- 0.1 mm
+ 1.7 mm
- 17 mm
= 1000 mm × 0.1 × π / 180 = 1.7 mm. Errors near the base count the most.
? Why are the angles added along the arm?
- To make it easier
+ Each link follows when the ones before it turn
- It is a rounding
= The elbow angle is measured from the upper arm, not from the floor.
## inverse-kinematics | Inverse kinematics | 40
Now the other way round: the tool should be **there**. Which angles are needed? This is what the robot works out a thousand times a second when you write `MoveL`.
For two links the law of cosines is enough:
```
cos(t2) = (x² + y² - L1² - L2²) / (2*L1*L2)
t1 = atan2(y, x) - atan2(L2*sin(t2), L1 + L2*cos(t2))
```
Three things can happen:
- **Two solutions.** Elbow up or elbow down. A six-axis robot can have eight. This is why a RAPID point also contains a **configuration**.
- **No solution.** The point is out of reach.
- **Singularity.** The arm is stretched out, or two axes are in line. Then a small movement of the tool can require an enormous speed in a joint, and the robot stops with an error.
~~~py Write `inverse(x, y, l1, l2)`. Return the angles in degrees for the solution where the elbow angle `t2` is positive or zero, or `None` when the point cannot be reached.
import math

def inverse(x, y, l1, l2):
    return 0, 0

print(inverse(424.06, 489.78, 400, 300))
--- check
def fk(a, l1, l2):
    t1, t2 = map(math.radians, a); return l1 * math.cos(t1) + l2 * math.cos(t1 + t2), l1 * math.sin(t1) + l2 * math.sin(t1 + t2)
assert inverse(800, 0, 400, 300) is None, 'The arm reaches 700 mm. A point at 800 should give None.'
assert inverse(50, 0, 400, 300) is None, 'The point is too close: the difference between the links is 100 mm. Return None there too.'
for x, y in ((424.06, 489.78), (300, 0), (0, 500), (-200, 350), (100, -600)):
    a = inverse(x, y, 400, 300); assert a is not None, f'({x}, {y}) can be reached.'
    assert a[1] >= -1e-6, 'Choose the solution where t2 is positive.'
    g = fk(a, 400, 300); assert math.dist(g, (x, y)) < 0.5, f'Your angles for ({x}, {y}) take the arm to ({g[0]:.1f}, {g[1]:.1f}).'
--- solution
import math

def inverse(x, y, l1, l2):
    c = (x * x + y * y - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    if abs(c) > 1 + 1e-9:
        return None
    t2 = math.acos(max(-1, min(1, c)))
    t1 = math.atan2(y, x) - math.atan2(l2 * math.sin(t2), l1 + l2 * math.cos(t2))
    return math.degrees(t1), math.degrees(t2)

print(inverse(424.06, 489.78, 400, 300))
~~~
? The robot stops with "close to singularity" in the middle of a straight line. What do you do?
- Raise the speed
+ Move the part or change the angle of the tool slightly, or use MoveJ if the path is not important
- Turn off the message
= Joint movements are not affected, because they do not have to keep the tool on a line.
? Why does a RAPID point store a configuration as well?
+ The same position can be reached with the arm in different postures
- To save memory
- For the speed
= With the wrong posture the arm may swing around and hit something.
? What does atan2(y, x) do better than atan(y / x)?
- It is faster
+ It gives the right quadrant and manages x = 0
- It rounds
= atan cannot tell the difference between a point in front of and behind the robot.
## trajectories | Smooth movement | 35
A robot cannot go from still to full speed in an instant. It follows a **profile**: accelerate, run, brake. Drawn over time, the speed looks like a trapezium.
```
time to accelerate   ta = v / a
distance to do it    da = v² / (2*a)
```
If the way is shorter than `2*da`, it never reaches full speed, and the profile becomes a triangle. That is why higher speed does not help on short movements. **Acceleration** and shorter distances do.
Sudden changes of acceleration, called **jerk**, make the arm shake. Good robots limit it with an S-shaped curve.
~~~py Write `move_time(distance, v, a)` for a movement from still to still. Handle both the trapezium and the triangle.
import math

def move_time(distance, v, a):
    return distance / v

for d in (50, 500, 2000):
    print(d, round(move_time(d, 1000, 5000), 3))
--- check
f = move_time
assert abs(f(1200, 1000, 5000) - 1.4) < 1e-6, f'1200 mm at 1000 mm/s and 5000 mm/s²: 0.2 s up, 1.0 s at full speed and 0.2 s down is 1.4 s. You got {f(1200, 1000, 5000):.3f}.'
assert abs(f(50, 1000, 5000) - 0.2) < 1e-6, f'50 mm is too short for full speed. The time is 2 × √(distance / a) = 0.2 s, not {f(50, 1000, 5000):.3f}.'
assert abs(f(200, 1000, 5000) - 0.4) < 1e-6, 'At exactly 200 mm the two formulas should give the same answer, 0.4 s.'
assert f(0, 1000, 5000) == 0, 'No distance takes no time.'
--- solution
import math

def move_time(distance, v, a):
    if distance < v * v / a:
        return 2 * math.sqrt(distance / a)
    return distance / v + v / a

for d in (50, 500, 2000):
    print(d, round(move_time(d, 1000, 5000), 3))
~~~
? You double the top speed, but the cycle hardly gets shorter. Why?
- The robot is broken
+ The movements are so short that it never reaches the higher speed
- The program is too long
= Measure how much time each part takes. Waiting for grippers and signals is often larger than you think.
? What does jerk do to the machine?
- Nothing
+ It makes it vibrate and wears on gears and parts
- It makes it more accurate
= Softer changes often give a shorter total time, because you do not have to wait for the vibrations to stop.
+++ Integrate and protect
@old robotik 7 robot-and-plc
## robot-safety | Risk assessment of a robot cell | 40
An industrial robot weighs hundreds of kilos and does not see you. Safety is designed for the whole **cell**: robot, tool, part, conveyor and people. The standard ISO 10218 has two parts, one for the robot and one for the cell. The basis for every risk assessment is ISO 12100.
Work through it in this order:
1. **Describe the use.** Also cleaning, service, fault finding and foreseeable misuse.
2. **Find the dangers.** Crushing, cutting, thrown parts, stored energy in springs and air.
3. **Estimate:** how serious, how often, and possible to avoid?
4. **Reduce:** design away, then guard, then inform.
5. **Check and document,** and begin again if something changes.
A **light curtain** must be so far away that the machine has stopped before a hand gets there. The basic formula is distance = speed of approach × stopping time + an addition for how far a hand gets in before it is discovered.
A "collaborative robot" is not safe in itself. With a knife in the gripper it is dangerous at any speed. It is the **application** that is approved, with measured force and pressure.
~~~py Calculate the minimum distance in mm for a light curtain according to the common method S = K × T + C, where C = 8 × (d − 14) but never below 0. Begin with K = 2000 mm/s. If S becomes more than 500, calculate again with K = 1600, but the answer is then never below 500. S is never below 100. `d` is the resolution of the curtain in mm, up to 40.
def distance(stop_time, d):
    return 2000 * stop_time

print(distance(0.2, 14), distance(0.4, 30))
--- check
assert abs(distance(0.2, 14) - 400) < 1e-6, f'2000 × 0.2 + 0 = 400, but you got {distance(0.2, 14)}.'
assert abs(distance(0.4, 30) - 768) < 1e-6, f'With K = 2000 it becomes 928, over 500. Then 1600 × 0.4 + 128 = 768. You got {distance(0.4, 30)}.'
assert abs(distance(0.26, 14) - 500) < 1e-6, 'With K = 1600 it becomes 416, but then the answer is never below 500.'
assert abs(distance(0.02, 14) - 100) < 1e-6, 'S is never below 100 mm.'
assert abs(distance(0.1, 10) - 200) < 1e-6, 'C must not be negative when d is less than 14.'
--- solution
def distance(stop_time, d):
    c = max(0, 8 * (d - 14))
    s = 2000 * stop_time + c
    if s > 500:
        s = max(500, 1600 * stop_time + c)
    return max(100, s)

print(distance(0.2, 14), distance(0.4, 30))
~~~
> The number is only as good as the stopping time you put in. Measure it on the finished machine, with the heaviest load and the highest speed, and measure again every year. Use the current version of the standards, and let a qualified person approve the result.
? A supplier says: "Our robot is a cobot, so no risk assessment is needed." What do you answer?
- Great
+ The tool, the part and the task decide, so it is always needed
- Only if it is painted yellow
= The robot is one part. The danger is in the whole.
? Someone must go inside to clean the gripper. What is the right way?
- Press pause
+ Use the locked gate, and take the key along so that nobody can start
- Be quick
= The person inside must own the control over the start.
? The robot stops 0.1 seconds later after a year. What does it mean for the light curtain?
- Nothing
+ It may be too close, because the distance is calculated from the stopping time
- It becomes more sensitive
= 0.1 s is 160–200 mm. That is why the stopping time is checked regularly.
#! project-robot-cell | Project: design a robot cell | 480
A workshop wants to automate the loading of a machine. Parts of 4 kg arrive in boxes, 400 per shift. Today a person does it, and has pain in the shoulder.
~~~do Deliver a proposal
- Requirements: takt time, variants, quality, space and what happens when it stops
- Choice of robot: reach, payload including gripper, and a margin of at least 20 percent
- Drawing of the cell with gripper, fixture, fences, doors and light curtain with calculated distance
- Cycle in a time chart: robot, machine and gripper. Where is the bottleneck?
- Signal list between robot and PLC, with handshakes
- Risk assessment with at least 15 dangers, and how each one is reduced
- Calculation: cost, saving and payback time. Include the improved working environment
~~~
~~~do Simulate
- Show in simulation that it reaches everywhere and keeps the takt time
- Test five faults: no part, dropped part, open door, no air and an emergency stop in the middle of the movement
~~~
? The payload is 4 kg and the gripper weighs 3 kg. Is a robot for 7 kg enough?
- Yes, exactly
+ No, you need a margin, and must check the centre of gravity as well
- Yes, if it goes slowly
= The diagram in the data sheet shows how the permitted load falls when the centre of gravity is far out.
=== Planning, control, vision and ROS 2. For those who develop robots and lead projects.
+++ Autonomy
## path-planning | Find the way past obstacles | 40
A mobile robot in a warehouse gets a map with free and blocked squares. Which way is the shortest?
**Breadth-first search** spreads out like rings on water and always finds the shortest way when every step costs the same. **A\*** is smarter: it first tries squares where `the way so far + a guess of what remains` is the smallest. If the guess is never too high, the answer is still the shortest, but far fewer squares are examined.
For arms with six joints the space is too large for squares. There, methods such as **RRT** grow a tree of random points that do not collide.
Give the robot a margin. Make obstacles larger on the map by half the width of the robot, and you can treat it as a point.
~~~py Write `steps(grid)` that returns the number of steps in the shortest way from `S` to `G`, or `None` if there is no way. `#` is blocked. Only up, down, left and right. Use `deque` and breadth-first search.
from collections import deque

grid = ["S.#.",
        "..#G",
        "...."]

def steps(grid):
    return None

print(steps(grid))
--- check
assert steps(["S.#.", "..#G", "...."]) == 6, f'The shortest way is 6 steps, but you got {steps(["S.#.", "..#G", "...."])}.'
assert steps(["S#G", ".#.", ".#."]) is None, 'The wall is complete, so the answer should be None.'
assert steps(["SG"]) == 1, 'Next to each other is one step.'
big = ["S" + "." * 59] + ["." * 60] * 58 + ["." * 59 + "G"]
import time; t = time.perf_counter(); r = steps(big); assert r == 118, f'On an empty map 60 × 60 it is 118 steps, not {r}.'
assert time.perf_counter() - t < 3, 'It is too slow. Mark every square as visited when you put it in the queue.'
--- solution
from collections import deque

grid = ["S.#.",
        "..#G",
        "...."]

def steps(grid):
    start = next((r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "S")
    queue, seen = deque([(start, 0)]), {start}
    while queue:
        (r, c), n = queue.popleft()
        if grid[r][c] == "G":
            return n
        for r2, c2 in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= r2 < len(grid) and 0 <= c2 < len(grid[r2]) and grid[r2][c2] != "#" and (r2, c2) not in seen:
                seen.add((r2, c2))
                queue.append(((r2, c2), n + 1))
    return None

print(steps(grid))
~~~
? When does A* find the shortest way?
- Always
+ When the guess of the remaining distance is never too high
- Only without obstacles
= A guess that is too high can make it ignore the best way. The straight-line distance is always safe.
? Why are obstacles enlarged on the map?
+ So that a robot with a width can be planned as a point
- To make the map nicer
- To save memory
= Otherwise it plans through gaps where it gets stuck.
? A person steps out in front of the robot. What is responsible for the stop?
- The path planner
+ A safety function with a certified scanner, independent of the planning
- The map
= Planning is for efficiency. Protection of people must work even when the planner crashes.
## control-and-filters | Feedback and noisy sensors | 40
A robot that balances or follows a line lives on feedback. The measurements are noisy, so they are filtered first.
The simplest filter mixes the old value with the new:
```
estimate = estimate + k * (measurement - estimate)
```
A small `k` gives a calm but slow value. A large `k` is quick but noisy. A **Kalman filter** is the same idea, but it calculates the best `k` at every moment, from how uncertain the prediction is compared with the measurement.
**Sensor fusion** combines sensors that are good at different things. A gyroscope is precise in the short term but drifts. An accelerometer is noisy but never drifts. Together they become a good tilt sensor. For position, wheels, laser and camera are combined in the same way.
~~~py Write a Kalman filter for one number. Each step: the uncertainty `p` first grows with `q`. Then `k = p / (p + r)`, the estimate moves by `k` times the difference, and `p` shrinks to `(1 - k) * p`. Return all the estimates.
def kalman(measurements, start, p, q, r):
    return measurements

data = [10.4, 9.7, 10.2, 9.9, 10.3, 9.8]
print([round(x, 2) for x in kalman(data, 0, 100, 0.01, 1)])
--- check
g = kalman([10, 10], 0, 1, 0, 1)
assert abs(g[0] - 5) < 1e-9, f'With p = 1, q = 0 and r = 1, k is 0.5, and the first estimate is 5, not {g[0]}.'
assert abs(g[1] - 20 / 3) < 1e-6, f'In the second step p is 0.5 and k is 1/3. The estimate should be 6.667, not {g[1]:.3f}. Do not forget to update p.'
import random; random.seed(1); m = [10 + random.gauss(0, 1) for _ in range(200)]
e = kalman(m, 0, 100, 0.0001, 1); assert abs(e[-1] - 10) < 0.3, 'After 200 measurements the estimate should be close to 10.'
g = kalman([4], 0, 0, 1, 1); assert abs(g[0] - 2) < 1e-9, 'Add q to p before you calculate k.'
--- solution
def kalman(measurements, start, p, q, r):
    estimate, result = start, []
    for m in measurements:
        p += q
        k = p / (p + r)
        estimate += k * (m - estimate)
        p *= 1 - k
        result.append(estimate)
    return result

data = [10.4, 9.7, 10.2, 9.9, 10.3, 9.8]
print([round(x, 2) for x in kalman(data, 0, 100, 0.01, 1)])
~~~
? The sensor is very noisy (large r). What does the filter do?
- Trusts it more
+ Trusts its own prediction more
- Stops
= k becomes small, so each measurement only moves the estimate a little.
? The robot measures its position only by counting wheel turns. What happens over time?
+ The error grows, because every slip is added
- Nothing
- It becomes more accurate
= That is called drift. It must be corrected with something that sees the surroundings.
? What does a heavily filtered signal do in a control loop?
- Only good things
+ It comes late, and the delay can make the loop swing
- It uses more current
= Filtering and response time are always a trade-off.
## robot-vision | Give the robot eyes | 40
A camera makes it possible for the robot to pick parts that lie anywhere. The chain has four links, and it is as strong as the weakest:
1. **Light.** The most important part, and the most often forgotten. Fixed lighting beats a clever algorithm.
2. **Image.** Resolution: how many pixels per millimetre? Take a margin of at least three pixels on the smallest thing you must see.
3. **Find.** Threshold and shapes for simple parts, trained networks for varied ones.
4. **Calibrate.** Turn pixels into millimetres in the robot's work object.
A calibration of a flat table can be made with three known points. Always check with a **fourth** that was not used in the calculation.
Trained networks are strong but can be wrong with great confidence. Test with pictures from the real environment, count both missed and false finds, and decide what the robot does when it is unsure.
~~~py The camera is straight above the table, without rotation. Two marks are known in both pixels and millimetres. Write `calibrate(p1, w1, p2, w2)` that returns a function from pixel to millimetre. The scale may be different and even negative in x and y.
def calibrate(p1, w1, p2, w2):
    def to_mm(px, py):
        return px, py
    return to_mm

f = calibrate((100, 100), (0, 200), (500, 500), (200, 0))
print(f(300, 300))
--- check
f = calibrate((100, 100), (0, 200), (500, 500), (200, 0))
def near(g, w): return all(abs(a - b) < 1e-6 for a, b in zip(g, w))
assert near(f(100, 100), (0, 200)) and near(f(500, 500), (200, 0)), 'The two marks themselves should come out right.'
assert near(f(300, 200), (100, 150)), f'Pixel (300, 200) should be (100, 150) mm, but you got {f(300, 200)}. Note that y goes downwards in the image.'
assert near(calibrate((0, 0), (10, 10), (100, 200), (20, 50))(50, 50), (15, 20)), 'The scales in x and y can be different.'
--- solution
def calibrate(p1, w1, p2, w2):
    sx = (w2[0] - w1[0]) / (p2[0] - p1[0])
    sy = (w2[1] - w1[1]) / (p2[1] - p1[1])
    def to_mm(px, py):
        return w1[0] + (px - p1[0]) * sx, w1[1] + (py - p1[1]) * sy
    return to_mm

f = calibrate((100, 100), (0, 200), (500, 500), (200, 0))
print(f(300, 300))
~~~
? The vision works in the morning but not in the afternoon. What do you suspect?
- The robot is tired
+ Sunlight from a window changes the image
- The program is too old
= Shield the station and use your own light. It is cheaper than a better algorithm.
? How do you check a calibration?
- With the same points again
+ With a point that was not used
- By looking at the code
= The points you calculated from always come out well. They prove nothing.
? The network says "99 percent sure" and is wrong. What does it teach you?
- That it must be thrown away
+ That confidence is not the same as being right, so check with a sensor in the gripper
- That 100 percent is needed
= Build the cell so that a wrong find is noticed and does no harm.
## ros2 | ROS 2: robots built from parts | 40
**ROS 2** is a framework that lets the parts of a robot talk to each other. It is used in research and more and more in products. Four ideas are enough to begin:
- **Node:** a program that does one thing, such as reading the laser
- **Topic:** a stream of messages. Anyone can publish and anyone can listen
- **Service:** a question with a quick answer
- **Action:** a longer job with progress, which can be cancelled, such as "drive to the kitchen"
```
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class Guard(Node):
    def __init__(self):
        super().__init__("guard")
        self.pub = self.create_publisher(Float32, "speed", 10)
        self.create_subscription(Float32, "distance", self.on_distance, 10)

    def on_distance(self, msg):
        speed = Float32()
        speed.data = 0.0 if msg.data < 0.5 else 0.3
        self.pub.publish(speed)
```
**QoS** decides how messages are delivered. Sensor data may lose a message, but a command must arrive. If the two sides ask for different things, they do not hear each other at all, without an error message. It is the most common trap for beginners.
**tf2** keeps track of all frames over time, exactly the mathematics from the lesson about frames.
~~~py Build the heart of it: a small message bus. `subscribe(topic, function)` registers a listener, and `publish(topic, message)` calls everyone who listens to that topic. The return value is how many were reached.
class Bus:
    def subscribe(self, topic, function):
        pass

    def publish(self, topic, message):
        return 0

bus = Bus()
bus.subscribe("distance", lambda d: print("stop" if d < 0.5 else "go"))
bus.publish("distance", 0.3)
--- check
b = Bus(); a = []; c = []
b.subscribe("x", a.append); b.subscribe("x", c.append); b.subscribe("y", lambda m: a.append("wrong"))
n = b.publish("x", 7)
assert a == [7] and c == [7], 'Both listeners to x should get the message, and the one on y should not.'
assert n == 2, f'publish should return the number reached, 2, but gave {n}.'
assert b.publish("nobody", 1) == 0, 'A topic without listeners is not an error. Return 0.'
assert Bus().publish("x", 1) == 0, 'Every bus should have its own list. Create it in __init__, not in the class.'
--- solution
class Bus:
    def __init__(self):
        self.listeners = {}

    def subscribe(self, topic, function):
        self.listeners.setdefault(topic, []).append(function)

    def publish(self, topic, message):
        for function in self.listeners.get(topic, []):
            function(message)
        return len(self.listeners.get(topic, []))

bus = Bus()
bus.subscribe("distance", lambda d: print("stop" if d < 0.5 else "go"))
bus.publish("distance", 0.3)
~~~
? "Drive to the charger" takes two minutes and must be possible to cancel. What do you use?
- A topic
- A service
+ An action
= Actions report progress and can be cancelled. A service blocks until it is finished.
? A node publishes, but another receives nothing. Both use the right name. What do you check?
- The colour of the robot
+ That the QoS settings fit together: ros2 topic info -v
- That Python is installed
= Different demands on delivery give silence, not an error message.
? What is the gain of dividing a robot into nodes?
+ Parts can be replaced, tested and restarted one at a time
- Fewer files
- Higher top speed
= The laser can be replaced by a recording, and everything else can be tested at a desk.
#! project-autonomous-robot | Final project: an autonomous robot | 1200
Build a robot that delivers something from one room to another by itself, in simulation or for real. It must manage a chair that has been moved, and a person who gets in the way.
~~~do Build
- A model or a real robot with wheels, a distance sensor and a computer
- A map, localisation and path planning, your own or with the navigation package in ROS 2
- A state machine: waiting, driving, avoiding, stuck, charging, stopped
- A stop function that works even if the main program has crashed
- Recording of sensor data, so that faults can be replayed at a desk
~~~
~~~do Prove it
- Write the requirements first: how often must it succeed, how fast, how close to people?
- Run at least 50 deliveries and report the share that succeeded, with the causes of the failures
- Do a risk assessment, and let an outsider try to fool the robot under supervision
- Improve the most common cause and measure again
- Write a technical report of ten pages and give a demonstration
~~~
? The robot succeeds 47 times out of 50. How do you describe the result?
- It works
+ 94 percent in our test, with the three failures and their causes described
- It is a failure
= Numbers with conditions and causes let others judge if it is good enough for their use.
