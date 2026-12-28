title: Python
short: Learn Python from the first line to tested, documented programs. Write and run real code on every page, with automatic checks.
intro: Python reads almost like English and is used for everything from school projects to factory data. You write real code from the first lesson, and the page checks it for you.
need: Only the browser. From the Professional level it helps to install Python on your own computer as well.
outcomes: write programs that solve a problem you describe in your own words; read, clean and summarise data from files and sensors; find and fix errors without guessing; test your code so others dare to change it; use databases and web services; plan, build and hand over a small system
=== Your first programs. No earlier knowledge is needed, only curiosity.
## first-program | Your first program | 15
A program is a list of instructions. The computer follows them from top to bottom, one line at a time, exactly as they are written.
`print()` shows something on the screen. Text goes inside quotation marks, so that Python can tell it apart from commands.
```
print("Hello!")
print("I am learning Python.")
```
A **variable** is a name for a value. You choose the name, and `=` puts the value there. After that you can use the name instead of the value.
```
robot = "Rosie"
print("My robot is called", robot)
```
~~~py Give your own robot a name in the variable `robot`, and print a line that says hello to it. The name must be in the printed text.
robot = ""
print("Hello")
--- check
assert isinstance(robot, str) and robot.strip(), 'Put a name between the quotation marks after robot ='
assert robot in out, 'The name is not printed yet. Add a comma and the word robot inside print().'
--- solution
robot = "Rosie"
print("Hello", robot)
~~~
### When it goes wrong
You will see error messages every day, and so do people who have programmed for twenty years. An error message is help: it says which line and what Python did not understand. Take away a quotation mark above, press Run and read what it says.
? What does the line age = 12 do?
- It asks whether age is 12
+ It stores the value 12 under the name age
- It prints 12
= One equals sign means "store this value under this name".
? Why does print(Hello) give an error, but not print("Hello")?
- Hello is too short
- print only works with numbers
+ Without quotation marks Python looks for a variable called Hello
= Text needs quotation marks. Without them Python believes it is a name you have made up earlier.
? In which order does Python run the lines?
+ From top to bottom
- The shortest line first
- In any order
= Top to bottom, one line at a time. That is why a variable must be given a value before it is used.
## numbers-and-text | Numbers and text | 15
Python calculates with `+`, `-`, `*` and `/`. Two more are useful: `//` divides and throws away the decimals, and `%` gives what is left over.
```
print(17 / 5)     # 3.4
print(17 // 5)    # 3
print(17 % 5)     # 2
```
Every value has a **type**. `12` is a whole number (`int`), `3.5` a decimal number (`float`) and `"12"` is text (`str`), even though it looks like a number. `int("12")` turns text into a number.
An **f-string** puts values into text. Write `f` before the quotation mark and the name inside curly brackets.
```
name = "Alex"
points = 7
print(f"{name} has {points} points and needs {10 - points} more.")
```
~~~py A film is 135 minutes long. Work out `hours` and `minutes` with `//` and `%`, and print `2 h 15 min`.
length = 135
hours = 0
minutes = 0
print(f"{hours} h {minutes} min")
--- check
assert hours == 2, 'hours should be 2. Use // to see how many whole times 60 goes into the length.'
assert minutes == 15, 'minutes should be 15. Use % to get what is left over.'
assert '2 h 15 min' in out, 'Print the answer as 2 h 15 min.'
assert '//' in src and '%' in src, 'Let Python work it out with // and %, so it works for any film.'
--- solution
length = 135
hours = length // 60
minutes = length % 60
print(f"{hours} h {minutes} min")
~~~
? What is 23 % 10?
- 2
+ 3
- 2.3
= 10 goes into 23 two times, and 3 is left over.
? What is "2" + "3" in Python?
- 5
+ "23"
- An error
= Both are text, and + joins text together. Write int("2") + int("3") to calculate.
? You want to print the value of the variable temp in a sentence. Which line works?
- print("It is {temp} degrees")
+ print(f"It is {temp} degrees")
- print("It is temp degrees")
= The f before the quotation mark makes Python replace {temp} with the value.
## decisions | Making decisions | 15
A program becomes interesting when it can choose. `if` runs the indented lines only when the condition is true. `elif` tries another condition, and `else` takes everything that is left.
```
temperature = 31
if temperature > 30:
    print("Too hot")
elif temperature < 10:
    print("Too cold")
else:
    print("Just right")
```
The spaces at the start of the line matter. They show what belongs to the `if`. Use four spaces.
Compare with `==` (equal), `!=` (not equal), `<`, `>`, `<=` and `>=`. Join conditions with `and`, `or` and `not`.
~~~py A ride at the fair needs you to be at least 140 cm tall, or at least 120 cm together with an adult. Set `allowed` to `True` or `False` for any values.
height = 125
with_adult = True

allowed = False
print(allowed)
--- check
def _try(h, w):
    import io, contextlib, re
    code = re.sub(r'(?m)^height\s*=.*$', f'height = {h}', re.sub(r'(?m)^with_adult\s*=.*$', f'with_adult = {w}', src))
    n = {}
    with contextlib.redirect_stdout(io.StringIO()): exec(code, n)
    return n['allowed']
for h, w, r in ((125, True, True), (125, False, False), (140, False, True), (119, True, False), (120, True, True), (180, True, True)):
    assert bool(_try(h, w)) == r, f'With height {h} and with_adult {w} the answer should be {r}.'
--- solution
height = 125
with_adult = True

if height >= 140:
    allowed = True
elif height >= 120 and with_adult:
    allowed = True
else:
    allowed = False
print(allowed)
~~~
? What is the difference between = and == ?
+ = stores a value, == asks whether two values are equal
- There is no difference
- == is only for text
= Mixing them up is one of the most common mistakes in all programming.
? age = 15. What is age >= 13 and age < 18?
+ True
- False
- 15
= Both conditions are true, so the whole expression is true.
? Several elif conditions are true at the same time. What runs?
- All of them
+ Only the first one that is true
- The last one
= Python stops at the first match, so put the most specific condition first.
## loops | Repeating things | 20
A **loop** repeats lines. Use `for` when you know what to go through, and `while` when you repeat until something happens.
```
for n in range(1, 4):
    print("Lap", n)       # Lap 1, Lap 2, Lap 3

battery = 100
while battery > 20:
    battery = battery - 30
print("Time to charge:", battery)
```
`range(1, 4)` gives 1, 2 and 3. The end is not included. A very common pattern is to start with a total of zero and add to it on every lap.
~~~py Add up all numbers from 1 to 100 in the variable `total`. Legend says that the mathematician Gauss did it in his head as a child.
total = 0

print(total)
--- check
assert total != 4950, 'Almost! range stops before the end number, so 100 is not included yet.'
assert total == 5050, 'The total should be 5050. Go through range(1, 101) and add every number to total.'
assert 'for' in src or 'while' in src, 'Use a loop, so the program can handle any end number.'
--- solution
total = 0
for n in range(1, 101):
    total = total + n
print(total)
~~~
~~~py Print the numbers 1 to 15, one per line. But write `Fizz` instead of numbers divisible by 3, `Buzz` for those divisible by 5 and `FizzBuzz` when both are true.
for n in range(1, 16):
    print(n)
--- check
w = ['FizzBuzz' if n % 15 == 0 else 'Fizz' if n % 3 == 0 else 'Buzz' if n % 5 == 0 else str(n) for n in range(1, 16)]
g = out.split()
assert len(g) == 15, f'There should be 15 lines, but there are {len(g)}.'
for i, (a, b) in enumerate(zip(g, w), 1): assert a == b, f'Line {i} should be {b}, but it is {a}.'
--- solution
for n in range(1, 16):
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)
~~~
? Which numbers does range(5) give?
- 1, 2, 3, 4, 5
+ 0, 1, 2, 3, 4
- 0, 1, 2, 3, 4, 5
= It starts at 0 and stops before 5. That makes five numbers.
? A while loop never stops. What is the usual reason?
- The computer is too fast
+ Nothing inside the loop changes the condition
- The loop has too many lines
= Something inside must make the condition false sooner or later.
? You want to do something once for every name in a list. Which loop fits best?
+ for
- while
= for goes through the names by itself, so there is no counter to forget.
## functions | Building your own commands | 20
A **function** is a piece of code with a name. You write it once and use it many times. Values go in through the brackets, and `return` sends the answer back.
```
def area(width, height):
    return width * height

print(area(3, 4))       # 12
print(area(10, 2.5))    # 25.0
```
`print` and `return` are not the same. `print` shows something to a person. `return` gives the value to the rest of the program, which can go on calculating with it.
A good function does one thing and has a name that says what. Then the program can be read almost like a text.
~~~py Write the function `fahrenheit(c)` that turns Celsius into Fahrenheit. Multiply by 1.8 and add 32.
def fahrenheit(c):
    pass

print(fahrenheit(20))
--- check
r = fahrenheit(20)
assert r is not None, 'The function gives nothing back. Use return.'
assert abs(r - 68) < 1e-9, f'20 °C is 68 °F, but the function gives {r}.'
assert abs(fahrenheit(-40) + 40) < 1e-9, 'Minus 40 is the same in both scales. Check the formula.'
--- solution
def fahrenheit(c):
    return c * 1.8 + 32

print(fahrenheit(20))
~~~
? What does a function without return give back?
- 0
+ None
- An error
= None means "no value". It is a common surprise when return has been forgotten.
? Why put code in a function instead of copying it?
- It runs faster
+ An error only has to be fixed in one place
- Python demands it
= Copies drift apart. With one function there is one truth.
? def greet(name): … What is name called?
+ A parameter
- A loop
- A comment
= The parameter is the name inside the function. The value you send in is called an argument.
#! project-guessing-game | Project: the guessing game | 45
Now you put everything together: variables, decisions, loops and functions. The computer thinks of a number and gives hints until the player finds it.
In the browser the player is a list of guesses, so that you can test the game again and again with the same values. On your own computer you can use `input()` instead.
~~~py Finish `play(secret, guesses)`. Print `higher` when the guess is too low, `lower` when it is too high and `right` when it is correct. Stop at the right guess and return the number of guesses. Return `0` if the player never finds it.
def play(secret, guesses):
    for guess in guesses:
        print(guess)
    return 0

print(play(7, [5, 9, 7, 1]))
--- check
import io, contextlib
def _p(s, g):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): r = play(s, g)
    return r, [w for w in b.getvalue().split() if w in ('higher', 'lower', 'right')]
r, w = _p(7, [5, 9, 7, 1])
assert w[:2] == ['higher', 'lower'], 'The hints for 5 and 9 should be higher and then lower.'
assert w == ['higher', 'lower', 'right'], 'The game should print right and then stop.'
assert r == 3, f'Three guesses were used, but the function returned {r}.'
assert _p(4, [1, 2])[0] == 0, 'When nobody finds the number, return 0.'
--- solution
def play(secret, guesses):
    count = 0
    for guess in guesses:
        count += 1
        if guess < secret:
            print("higher")
        elif guess > secret:
            print("lower")
        else:
            print("right")
            return count
    return 0

print(play(7, [5, 9, 7, 1]))
~~~
~~~do Make it yours
- Install Python from python.org, or use a school computer that has it
- Save the game as `game.py` and run it with `python game.py`
- Let the computer pick the number with `random.randint(1, 100)` and the player guess with `int(input("Your guess: "))`
- Let somebody else play while you watch in silence. Write down where they get stuck
- Change one thing that made the game better, and say why
~~~
=== Collect data, read files and find errors. This is the everyday Python that everyone who programs uses.
## lists-and-dictionaries | Lists and dictionaries | 25
A **list** keeps many values in order. A **dictionary** keeps values under names, called keys. With these two you can describe most things in the real world.
```
temps = [21.5, 22.0, 19.8]
temps.append(23.1)
print(temps[0], temps[-1], len(temps))   # 21.5 23.1 4

machine = {"name": "Pump 3", "running": True}
machine["hours"] = 1250
print(machine["name"], machine.get("owner", "unknown"))
```
Positions start at 0, and `-1` is the last one. `machine["owner"]` would give an error, because the key is missing. `get` gives a spare value instead.
A **list comprehension** builds a new list on one line. Read it from the middle: for every `t`, if it is above 21, take it.
```
warm = [t for t in temps if t > 21]
```
~~~py Count how many times every word occurs. `count_words("a b a")` should give `{"a": 2, "b": 1}`. Upper and lower case count as the same word.
def count_words(text):
    result = {}

    return result

print(count_words("To be or not to be"))
--- check
assert count_words("a b a") == {"a": 2, "b": 1}, 'a b a should give a: 2 and b: 1. Go through text.split().'
assert count_words("To be or not to be") == {"to": 2, "be": 2, "or": 1, "not": 1}, 'To and to are the same word. Use lower().'
assert count_words("") == {}, 'An empty text should give an empty dictionary.'
--- solution
def count_words(text):
    result = {}
    for word in text.lower().split():
        result[word] = result.get(word, 0) + 1
    return result

print(count_words("To be or not to be"))
~~~
? When is a dictionary better than a list?
- When the order is the most important thing
+ When you look things up by name
- When there are only numbers
= A dictionary finds the value directly from the key, no matter how many there are.
? a = [1, 2]; b = a; b.append(3). What is a?
- [1, 2]
+ [1, 2, 3]
= a and b are two names for the same list. Use a.copy() when you want a separate one.
? What does [x * 2 for x in [1, 2, 3]] give?
+ [2, 4, 6]
- [1, 2, 3, 1, 2, 3]
- 12
= Every value is doubled and put in a new list.
## files-and-data | Read and clean data from files | 25
Data from the real world is untidy. There are empty lines, wrong characters and values that are missing. Most of the work in a data project is cleaning.
`with open(...)` opens a file and closes it again when you are finished, even if something goes wrong halfway.
```
with open("log.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```
`strip()` removes spaces and line breaks at the ends. `split(";")` cuts the line into parts. For real CSV files there is the module `csv`, which also handles quotation marks correctly, and for JSON there is `json`.
~~~py The file has readings as `time;value`. Return the average of the values that can be read. Skip empty lines and lines where the value is not a number.
with open("temp.csv", "w", encoding="utf-8") as f:
    f.write("time;value\n08:00;20.5\n09:00;error\n\n10:00;21.5\n11:00;24.0\n")

def average(path):
    values = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            pass
    return 0

print(average("temp.csv"))
--- check
assert abs(average("temp.csv") - 22) < 1e-9, f'The average should be 22.0, but the function gives {average("temp.csv")}.'
open("b.csv", "w").write("time;value\n1;4\n2;-\n3;8\n")
assert average("b.csv") == 6, 'It does not work with another file. Use path, not the name of the first file.'
open("c.csv", "w").write("time;value\n1;x\n")
try: z = average("c.csv")
except ZeroDivisionError: raise AssertionError('A file without any readable value makes the program divide by zero. Decide what to return then, for example None.')
--- solution
with open("temp.csv", "w", encoding="utf-8") as f:
    f.write("time;value\n08:00;20.5\n09:00;error\n\n10:00;21.5\n11:00;24.0\n")

def average(path):
    values = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(";")
            if len(parts) != 2:
                continue
            try:
                values.append(float(parts[1]))
            except ValueError:
                continue
    if not values:
        return None
    return sum(values) / len(values)

print(average("temp.csv"))
~~~
> Never throw away data in silence. Count how many lines you skipped and show it. Ten skipped lines of a million is normal, but half of them means that something is broken.
? Why write encoding="utf-8" when you open a file?
- The file becomes smaller
+ Letters such as å, ö and é are read correctly on every computer
- It is required for numbers
= Without it Python may use the computer's own default, and the same program then behaves differently on another machine.
? A value is missing in a measurement series. What is the worst choice?
- To skip it and count how many are skipped
- To mark it as missing
+ To replace it with 0
= Zero is a real reading. It pulls down the average without anyone noticing.
? What does the with statement do?
+ It closes the file by itself, even after an error
- It makes the file read-only
- It reads the file twice
= Open files that are never closed can lose data and block other programs.
## errors-and-debugging | Find errors without guessing | 25
Professionals do not write perfect code. They are fast at finding out what is wrong. The method is the same every time:
1. **Read the error message from the bottom.** The last line says what happened, the lines above say where.
2. **Make it happen again** with as little code and data as possible.
3. **Form one idea** about the cause, and test it. Print the values you believe you know.
4. **Change one thing at a time**, and check that the error is really gone.
| Error | What it usually means |
| `NameError` | A misspelled name, or a value that is used before it exists |
| `TypeError` | Two types that do not fit together, such as text plus a number |
| `IndexError` | A position after the end of the list |
| `KeyError` | A key that is missing in the dictionary |
`try` and `except` catch errors that you **expect**, such as a file that is missing. Catch the exact type. A bare `except:` also hides the errors you did not think of.
~~~py This function should return the highest value, but it is wrong for some lists. Find out for which ones, and correct it.
def highest(values):
    best = 0
    for v in values:
        if v > best:
            best = v
    return best

print(highest([3, 9, 4]))
print(highest([-5, -2, -8]))
--- check
assert highest([-5, -2, -8]) == -2, 'With only negative values the answer is still 0. Where does the 0 come from?'
assert highest([3, 9, 4]) == 9 and highest([7]) == 7, 'It should still work for ordinary lists.'
--- solution
def highest(values):
    best = values[0]
    for v in values:
        if v > best:
            best = v
    return best

print(highest([3, 9, 4]))
print(highest([-5, -2, -8]))
~~~
? Where do you start reading a long error message in Python?
- At the top
+ At the bottom
- In the middle
= The last line names the error. Then go upwards until you find a line in your own code.
? Why is except: pass dangerous?
- It is slow
+ It hides every error, also the ones you did not expect
- It only works once
= The program goes on with wrong data and fails much later, where nobody understands why.
? An error disappeared after you changed three things. What do you know?
- That all three were needed
+ Almost nothing about the cause
- That the error cannot come back
= Undo and change one thing at a time. An error you do not understand usually returns.
## modules | Use what others have built | 20
Python comes with a large **standard library**, and hundreds of thousands of packages can be installed. `import` makes them available.
```
from datetime import date, timedelta
from collections import Counter
from pathlib import Path

print(date(2026, 3, 1) - timedelta(days=1))    # 2026-02-28
print(Counter("banana").most_common(1))        # [('a', 3)]
print(Path("data/log.csv").suffix)             # .csv
```
Your own file is also a module. If the file is called `tools.py`, another file can write `import tools`. Code under `if __name__ == "__main__":` runs only when the file is started directly, not when it is imported.
Every project should have its own **virtual environment**, so that packages in one project do not disturb another.
```
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux and Mac
pip install requests
pip freeze > requirements.txt
```
~~~py Use `Counter` to return the `n` most common error codes, most common first, as a list of codes only.
from collections import Counter

def top(codes, n):
    return codes[:n]

print(top(["E4", "E7", "E4", "E1", "E7", "E4"], 2))
--- check
assert top(["E4", "E7", "E4", "E1", "E7", "E4"], 2) == ["E4", "E7"], 'The answer should be ["E4", "E7"]. most_common(n) gives pairs of code and count.'
assert top(["B", "A", "A"], 1) == ["A"], 'It should be the most common one, not the first in the list.'
--- solution
from collections import Counter

def top(codes, n):
    return [code for code, count in Counter(codes).most_common(n)]

print(top(["E4", "E7", "E4", "E1", "E7", "E4"], 2))
~~~
> Look before you install. Who maintains the package, when was it last updated, and is the name spelled exactly right? False packages with almost the same name as a well-known one are a real way to attack companies.
? What is a virtual environment for?
- To run Python in the cloud
+ To keep the packages of each project apart
- To make the code faster
= Two projects can then use different versions of the same package.
? When does the code under if __name__ == "__main__": run?
+ When the file is started directly
- Always
- When the file is imported
= That makes it possible to import the functions without starting the whole program.
? What belongs in requirements.txt?
- The requirements from the customer
+ The packages the program needs, with versions
- All the code
= Then a colleague can recreate the same environment with one command.
## classes | Describe things with classes | 25
When data and the functions that use it belong together, a **class** is a good tool. The class is the drawing, and every **object** is a thing built from it.
```
from dataclasses import dataclass

@dataclass
class Tank:
    name: str
    capacity: float
    level: float = 0

    def fill(self, litres):
        if litres < 0:
            raise ValueError("litres must be positive")
        self.level = min(self.capacity, self.level + litres)

    @property
    def percent(self):
        return 100 * self.level / self.capacity

t = Tank("Water", 200)
t.fill(50)
print(t.percent)      # 25.0
```
`self` is the object itself. `@dataclass` writes the boring parts for you. Let the class protect its own rules: the tank above can never hold more than it has room for, whoever uses it.
~~~py Build the class `Account` with the method `withdraw(amount)`. It must raise `ValueError` if the amount is not above zero or is more than the balance.
from dataclasses import dataclass

@dataclass
class Account:
    owner: str
    balance: float = 0

    def deposit(self, amount):
        self.balance += amount

a = Account("Kim", 100)
a.deposit(50)
print(a)
--- check
a = Account("Test", 100)
assert hasattr(a, 'withdraw'), 'The method withdraw is missing. Write it below deposit, with the same indentation.'
a.withdraw(30)
assert a.balance == 70, f'100 minus 30 is 70, but the balance is {a.balance}.'
for v in (71, 0, -5):
    try: a.withdraw(v)
    except ValueError: pass
    else: raise AssertionError(f'withdraw({v}) should raise ValueError when the balance is 70.')
assert a.balance == 70, 'A withdrawal that is refused must not change the balance.'
--- solution
from dataclasses import dataclass

@dataclass
class Account:
    owner: str
    balance: float = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be above zero")
        if amount > self.balance:
            raise ValueError("not enough money")
        self.balance -= amount

a = Account("Kim", 100)
a.withdraw(30)
print(a)
~~~
? What is the difference between a class and an object?
+ The class is the drawing, the object is a thing made from it
- They are the same thing
- An object can only hold numbers
= From one class Tank you can make as many tanks as you like, each with its own level.
? Why check the values inside the class?
- It looks better
+ Then no part of the program can put the object in an impossible state
- Python requires it
= The rule lives in one place and applies to everyone.
? When is a class not needed?
- When there is a lot of data
+ When a simple function does the job
- When several people work together
= Do not build a class around a single function. Simple code is easier to change.
#! project-energy-report | Project: the energy report | 90
A property manager has given you a file with readings from electricity meters. They want to know which meter uses the most, and if any reading looks wrong. This is a typical first task at a job.
~~~py Write `report(rows)`. Every row is `(meter, kwh)`. Return a dictionary with `total`, the name of the `biggest` user and `strange`, a list of the rows where the value is negative or above 1000. Strange values must not be part of the total.
rows = [("A", 120), ("B", 340), ("A", 130), ("C", -4), ("B", 9999), ("C", 210)]

def report(rows):
    return {"total": 0, "biggest": None, "strange": []}

print(report(rows))
--- check
r = report([("A", 120), ("B", 340), ("A", 130), ("C", -4), ("B", 9999), ("C", 210)])
assert r['strange'] == [("C", -4), ("B", 9999)], 'The strange rows should be ("C", -4) and ("B", 9999).'
assert r['total'] == 800, f'The total should be 800, but it is {r["total"]}.'
assert r['biggest'] == 'B', 'B uses the most: 340. Add up per meter first.'
r = report([("X", 100), ("Y", 60), ("Y", 60)])
assert r['biggest'] == 'Y', 'Y has two readings of 60, which is more than one of 100. Add up per meter.'
e = report([]); assert e['total'] == 0 and e['biggest'] is None, 'An empty file should give total 0 and biggest None.'
--- solution
rows = [("A", 120), ("B", 340), ("A", 130), ("C", -4), ("B", 9999), ("C", 210)]

def report(rows):
    use, strange = {}, []
    for meter, kwh in rows:
        if kwh < 0 or kwh > 1000:
            strange.append((meter, kwh))
            continue
        use[meter] = use.get(meter, 0) + kwh
    biggest = max(use, key=use.get) if use else None
    return {"total": sum(use.values()), "biggest": biggest, "strange": strange}

print(report(rows))
~~~
~~~do Build the whole thing on your own computer
- Read the rows from a CSV file with the module `csv`
- Take the file name from the command line with `argparse`
- Write the result to a new file, and never overwrite the original
- Show how many rows were read and how many were strange
- Write a short README: what it does, how to start it and one example
- Ask somebody to run it with only the README as help
~~~
=== Code that others trust: tests, types, databases and web services.
## testing | Tests that let you dare to change | 30
A **test** is code that checks other code. The point is not to prove that it works today. The point is that you find out within seconds when somebody breaks it next year.
At work `pytest` is the usual tool. A test is a function whose name begins with `test_`, and `assert` says what must be true.
```
# test_price.py
import pytest
from price import with_vat

def test_adds_25_percent():
    assert with_vat(100) == 125

def test_refuses_negative_price():
    with pytest.raises(ValueError):
        with_vat(-1)
```
Test the **edges**: empty, zero, one, the limit itself and just past it. Errors seldom live in the middle.
~~~py Somebody else has written `grade(points)`: 0–49 is `F`, 50–79 is `C`, 80–100 is `A`, and everything else should raise `ValueError`. Write `test_grade(grade)` that finds errors. The page tries your test on one correct version and four broken ones.
def grade(points):
    if not 0 <= points <= 100:
        raise ValueError("0 to 100")
    return "A" if points >= 80 else "C" if points >= 50 else "F"

def test_grade(grade):
    assert grade(60) == "C"

test_grade(grade)
print("The correct version passes")
--- check
def _v(a, c, lo=0, hi=100, strict=True):
    def g(p):
        if strict and not lo <= p <= hi: raise ValueError
        return "A" if a(p) else "C" if c(p) else "F"
    return g
ok = _v(lambda p: p >= 80, lambda p: p >= 50)
try: test_grade(ok)
except BaseException as e: raise AssertionError(f'Your test fails on the correct version ({type(e).__name__}).')
B = [(_v(lambda p: p > 80, lambda p: p >= 50), 'exactly 80 points gives the wrong grade'), (_v(lambda p: p >= 80, lambda p: p > 50), 'exactly 50 points gives the wrong grade'), (_v(lambda p: p >= 80, lambda p: p >= 50, strict=False), 'impossible points are accepted'), (_v(lambda p: p >= 80, lambda p: p >= 50, hi=99), '100 points is refused')]
for g, why in B:
    try: test_grade(g)
    except BaseException: continue
    raise AssertionError(f'Your test does not notice the version where {why}.')
--- solution
def grade(points):
    if not 0 <= points <= 100:
        raise ValueError("0 to 100")
    return "A" if points >= 80 else "C" if points >= 50 else "F"

def test_grade(grade):
    for points, want in [(0, "F"), (49, "F"), (50, "C"), (79, "C"), (80, "A"), (100, "A")]:
        assert grade(points) == want
    for points in (-1, 101):
        try:
            grade(points)
        except ValueError:
            continue
        raise AssertionError(f"{points} was accepted")

test_grade(grade)
print("The correct version passes")
~~~
> When an error is reported: first write a test that fails because of it, then fix the code. The test proves that you understood the error, and it can never return unnoticed.
? Which values are the most important to test for the rule "18 years or older"?
- 5 and 50
+ 17 and 18
- 18 and 80
= The limit itself and the value just before it reveal if someone wrote > instead of >=.
? What does it mean that 100 percent of the lines are covered by tests?
- There are no errors
+ Every line has been run, but not that the result was checked
- The code is finished
= Coverage shows what has not been tested. It says nothing about the quality of the rest.
? A test sometimes passes and sometimes fails. What do you do?
- Run it again until it passes
+ Find out why, or remove it
- Ignore it
= A test nobody trusts teaches the team to ignore red. The cause is often time, order or shared data.
## readable-code | Code that others can read | 25
Code is read many more times than it is written. The next reader is often yourself, six months later.
- **Names** carry the meaning. `wait_seconds` beats `t`, and `is_open` beats `flag`.
- **Small functions** do one thing. If you need the word "and" to describe it, split it.
- **Return early.** Handle the exceptions first, so the normal case is not five levels deep.
- **Comments say why.** What the code does should be visible in the code.
**Type hints** tell what goes in and what comes out. Python does not check them when the program runs, but your editor and tools such as `mypy` find mistakes before that.
```
def mean(values: list[float]) -> float | None:
    """Return the mean, or None when there are no values."""
    if not values:
        return None
    return sum(values) / len(values)
```
~~~py The function works, but nobody dares to touch it. Rewrite it as `shipping_cost(weight_kg, express)` with the same result, no nested `if` and type hints on both parameters and the result.
def f(w, e):
    if w > 0:
        if w <= 2:
            if e:
                return 99
            else:
                return 49
        else:
            if e:
                return 199
            else:
                return 99
    else:
        raise ValueError("weight")

print(f(1, False), f(5, True))
--- check
import ast, inspect
assert 'shipping_cost' in globals(), 'The function should be called shipping_cost.'
for w, e, r in ((1, False, 49), (2, True, 99), (2, False, 49), (2.1, False, 99), (5, True, 199)):
    assert shipping_cost(w, e) == r, f'shipping_cost({w}, {e}) should still be {r}.'
for w in (0, -1):
    try: shipping_cost(w, False)
    except ValueError: pass
    else: raise AssertionError('A weight of zero or less should still raise ValueError.')
h = shipping_cost.__annotations__
assert len(h) == 3 and 'return' in h, 'Add type hints to weight_kg, express and the result (->).'
fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'shipping_cost')
def nested(n): return any(isinstance(c, ast.If) and any(isinstance(x, ast.If) for b in c.body for x in ast.walk(b)) for c in ast.walk(n))
assert not nested(fn), 'There is still an if inside an if. Check the weight first and return early.'
--- solution
def shipping_cost(weight_kg: float, express: bool) -> int:
    if weight_kg <= 0:
        raise ValueError("weight must be above zero")
    small = weight_kg <= 2
    if express:
        return 99 if small else 199
    return 49 if small else 99

print(shipping_cost(1, False), shipping_cost(5, True))
~~~
? Which comment is useful?
- # add 1 to n
+ # the sensor sends its first value twice after a restart
- # loop
= It explains something that cannot be seen in the code.
? Does Python stop a function that gets the wrong type compared with its type hint?
- Yes, always
+ No, the hints are for people and tools
= Use mypy or your editor to check them. Check data from outside in the code itself.
? In a code review you see a difficult line. What is the best comment?
- This is bad
+ I do not follow this line. What happens if the list is empty?
- Say nothing
= Ask about the code, not the person, and be concrete. That is how reviews help.
## databases | Databases with SQL | 30
When data must survive, be searched and be shared by many, it belongs in a **database**. SQL is the language almost all of them understand. SQLite is included in Python and keeps everything in one file.
```
import sqlite3
db = sqlite3.connect("plant.db")
db.execute("CREATE TABLE reading (sensor TEXT, value REAL, at TEXT)")
db.execute("INSERT INTO reading VALUES (?, ?, ?)", ("T1", 21.5, "2026-03-01 08:00"))
db.commit()
for row in db.execute("SELECT sensor, AVG(value) FROM reading GROUP BY sensor"):
    print(row)
```
Always use `?` for values. If you build the question by joining text, somebody can write SQL in a form field and read or delete everything. It is called **SQL injection**, and it has been one of the most common security holes for decades.
Put data that belongs together in its own table, and connect the tables with a key. `JOIN` brings them together again.
~~~py Write one SQL question in `question` that gives the room name and the highest temperature per room, warmest room first.
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE room (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE reading (room_id INTEGER, temp REAL);
INSERT INTO room VALUES (1, 'Kitchen'), (2, 'Server room'), (3, 'Office');
INSERT INTO reading VALUES (1, 21), (1, 24), (2, 29), (2, 31), (3, 22), (3, 20);
""")

question = "SELECT * FROM room"

for row in db.execute(question):
    print(row)
--- check
want = [('Server room', 31.0), ('Kitchen', 24.0), ('Office', 22.0)]
got = db.execute(question).fetchall()
assert len(got) == 3, f'There should be one row per room, but there are {len(got)}. Use GROUP BY.'
assert all(len(r) == 2 for r in got), 'Every row should have two values: the name and the highest temperature.'
assert sorted(got) == sorted(want), 'The values are wrong. Join reading.room_id with room.id and use MAX(temp).'
assert got == want, 'The warmest room should come first. Use ORDER BY ... DESC.'
--- solution
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE room (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE reading (room_id INTEGER, temp REAL);
INSERT INTO room VALUES (1, 'Kitchen'), (2, 'Server room'), (3, 'Office');
INSERT INTO reading VALUES (1, 21), (1, 24), (2, 29), (2, 31), (3, 22), (3, 20);
""")

question = """
SELECT room.name, MAX(reading.temp) AS highest
FROM reading JOIN room ON room.id = reading.room_id
GROUP BY room.id
ORDER BY highest DESC
"""

for row in db.execute(question):
    print(row)
~~~
? Why use ? instead of putting the value straight into the SQL text?
- It is shorter
+ The value can then never be read as SQL
- SQLite requires it
= The database gets the question and the value separately, so an attacker cannot change the question.
? What does a transaction do?
+ Either all the changes are saved, or none of them
- It makes the database faster
- It copies the database
= If the power fails between two steps, you never end up with half a transfer.
? A search in a table with ten million rows is slow. What do you try first?
- Buy a faster server
+ An index on the column you search in
- Delete rows
= Without an index the database reads every row. Check with EXPLAIN what it really does.
## web-services | Talk to web services | 30
An **API** lets programs talk to each other. Over the web you send a request to an address and usually get JSON back.
| Method | Used to | Code | Means |
| GET | Read | 200 | All is well |
| POST | Create | 201 | Created |
| PUT, PATCH | Change | 400, 404 | You asked wrongly, or it does not exist |
| DELETE | Remove | 429, 500, 503 | Too many requests, or an error at their end |
```
import requests
r = requests.get("https://api.example.com/v1/readings", params={"sensor": "T1"}, timeout=10)
r.raise_for_status()
data = r.json()
```
Three rules for real use. Always set a **timeout**, or the program can wait for ever. **Try again** only for errors that can pass, and wait longer each time. Never trust the answer: **check** that the fields are there.
~~~py `fetch()` fails sometimes. Write `with_retry(fetch, tries, wait)` that tries again on `ConnectionError`, waits 1, 2, 4 … seconds between the attempts by calling `wait(seconds)`, and lets the last error through.
def with_retry(fetch, tries=4, wait=lambda s: None):
    return fetch()

calls = []
def shaky():
    calls.append(1)
    if len(calls) < 3:
        raise ConnectionError("no answer")
    return {"temp": 21.5}

print(with_retry(shaky, 4, lambda s: print("waiting", s, "s")))
--- check
def _mk(n, err=ConnectionError):
    c = []
    def f():
        c.append(1)
        if len(c) <= n: raise err("x")
        return 'data'
    return f, c
w = []; f, c = _mk(3)
assert with_retry(f, 4, w.append) == 'data', 'The fourth attempt works, and its answer should be returned.'
assert w == [1, 2, 4], f'The waits should be 1, 2 and 4 seconds, but they were {w}.'
w = []; f, c = _mk(9)
try: with_retry(f, 3, w.append)
except ConnectionError: pass
else: raise AssertionError('When every attempt fails, the last error should be let through.')
assert len(c) == 3, f'With tries=3 there should be three attempts, but there were {len(c)}.'
assert len(w) == 2, 'Do not wait after the last attempt.'
f, c = _mk(9, ValueError)
try: with_retry(f, 4, w.append)
except ValueError: pass
assert len(c) == 1, 'Only ConnectionError should be tried again. A ValueError will not go away by waiting.'
--- solution
def with_retry(fetch, tries=4, wait=lambda s: None):
    for attempt in range(tries):
        try:
            return fetch()
        except ConnectionError:
            if attempt == tries - 1:
                raise
            wait(2 ** attempt)

calls = []
def shaky():
    calls.append(1)
    if len(calls) < 3:
        raise ConnectionError("no answer")
    return {"temp": 21.5}

print(with_retry(shaky, 4, lambda s: print("waiting", s, "s")))
~~~
? Which error should you not try again?
- 503 Service Unavailable
+ 404 Not Found
- A timeout
= The address is wrong, and it will be just as wrong in ten seconds.
? Where does the API key belong?
- In the code
- In the README
+ In an environment variable or a secret store
= Keys in code end up in Git, and there they stay in the history even when you delete them.
? Why wait longer and longer between the attempts?
+ So that a service that is already overloaded gets a chance to recover
- To save electricity
- Because Python is slow
= If a thousand clients all try again at once, they keep the service down.
## data-analysis | Draw conclusions from data | 30
Analysis is about asking a question, and then being honest about what the data can answer.
The **mean** is pulled by extreme values. The **median**, the value in the middle, is not. If five people earn 30 and one earns 3000, the mean says 525 and the median 30. Which one describes the group?
The **standard deviation** says how much the values spread. A value more than three standard deviations from the mean is worth a look, but it is not necessarily wrong.
At work `pandas` is the usual tool for tables. The same questions look like this there:
```
import pandas as pd
df = pd.read_csv("readings.csv", parse_dates=["time"])
print(df.groupby("machine")["temp"].agg(["mean", "median", "std", "count"]))
```
~~~py Write `moving_average(values, n)`, which gives the mean of each value and those before it, at most `n` values. It is the most common way to calm a noisy sensor. Then find the first index where the value differs more than `limit` from the average of the `n` values **before** it with `first_jump(values, n, limit)`. Return `None` if there is none.
def moving_average(values, n):
    return values

def first_jump(values, n, limit):
    return None

readings = [20, 21, 20, 22, 21, 35, 21, 20]
print(moving_average(readings, 3))
print(first_jump(readings, 3, 5))
--- check
r = moving_average([2, 4, 6, 8], 2)
assert len(r) == 4, 'The answer should be as long as the list.'
assert [round(x, 6) for x in r] == [2, 3, 5, 7], f'moving_average([2, 4, 6, 8], 2) should be [2, 3, 5, 7], not {r}.'
assert first_jump([20, 21, 20, 22, 21, 35, 21, 20], 3, 5) == 5, 'The jump to 35 is at index 5.'
assert first_jump([1, 1, 1, 1, 1], 3, 5) is None, 'Without a jump the answer should be None.'
assert first_jump([50, 10, 10, 10, 10], 3, 5) is None or first_jump([50, 10, 10, 10, 10], 3, 5) in (1, 3), 'Compare with the n values before.'
--- solution
def moving_average(values, n):
    result = []
    for i in range(len(values)):
        window = values[max(0, i - n + 1):i + 1]
        result.append(sum(window) / len(window))
    return result

def first_jump(values, n, limit):
    for i in range(n, len(values)):
        before = values[i - n:i]
        if abs(values[i] - sum(before) / n) > limit:
            return i
    return None

readings = [20, 21, 20, 22, 21, 35, 21, 20]
print(moving_average(readings, 3))
print(first_jump(readings, 3, 5))
~~~
> Finish every analysis with three sentences: what we asked, what we saw and what we do not know. The third one is what separates a professional from a beginner.
? One house in a street costs ten times more than the others. Which measure best describes a typical price?
- The mean
+ The median
- The highest
= The median is not moved by a single extreme value.
? Ice cream sales and drowning accidents rise at the same time. What does that show?
- Ice cream causes drowning
+ That something else, such as heat, can cause both
- That the data is wrong
= Two things that move together do not need to cause each other.
? What is the drawback of a long moving average?
- It uses a lot of memory
+ It reacts late to a real change
- It becomes more noisy
= Calmer signal, later alarm. Choose the length after what you need to notice.
#! project-api-client | Project: the reliable collector | 180
You build a program that collects data from a web service every hour, stores it and never loses a value. Programs like this run in thousands of companies.
Choose an open service without a key, for example weather data from a public authority. Read its terms, and do not ask more often than they allow.
~~~do What the program must do
- Fetch the data with a timeout and try again with growing waits
- Check that all fields exist and have a reasonable value before they are stored
- Store in SQLite, with a rule that makes it impossible to store the same reading twice
- Write a log with time, level and what happened, using the module `logging`
- Read address and file names from environment variables or a settings file
- Have at least eight tests, among them: no network, an empty answer and a missing field
- Run by itself every hour with cron or Task Scheduler
~~~
~~~do How an experienced colleague would judge it
- It can be stopped at any time and started again without damage
- A stranger can install it in ten minutes with the README
- When it fails at night, the log says why
- No function is longer than one screen
- There is no key or password in the Git history
~~~
? The program collects the same hour twice after a restart. What is the best protection?
- Remember not to restart
+ A unique key on sensor and time in the database
- Delete duplicates by hand
= The database then refuses duplicates, whatever the program does.
=== Speed, concurrency, design and running programs in production. For those who take responsibility for a system.
## generators | Large data in little memory | 30
A list with a hundred million rows does not fit in the memory. A **generator** gives one value at a time and forgets it afterwards. `yield` hands over a value and pauses the function until the next one is asked for.
```
def readings(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            sensor, value = line.split(";")
            yield sensor, float(value)

highest = max(v for s, v in readings("huge.csv") if s == "T1")
```
Here only one line at a time is in memory, whether the file is one kilobyte or one hundred gigabytes. Generators can be linked, so each step does one thing, like stations along a conveyor.
~~~py Write the generator `batches(items, size)` that hands out lists of at most `size` items. It must work with an endless source, so it may not read everything first.
def batches(items, size):
    return [list(items)]

print(list(batches([1, 2, 3, 4, 5], 2)))
--- check
import itertools, types
r = batches(iter([1, 2, 3, 4, 5]), 2)
assert isinstance(r, types.GeneratorType), 'Use yield, so that the function becomes a generator.'
assert list(r) == [[1, 2], [3, 4], [5]], 'The batches should be [1, 2], [3, 4] and [5].'
assert list(batches([], 3)) == [], 'An empty source should give no batches at all.'
seen = []
def src_(): 
    for n in range(1000): seen.append(n); yield n
g = batches(src_(), 3); assert next(g) == [0, 1, 2]
assert len(seen) <= 4, f'{len(seen)} items were read to get the first batch of 3. Read only what is needed.'
assert list(batches([1, 2, 3, 4], 2)) == [[1, 2], [3, 4]], 'There should be no empty batch at the end.'
--- solution
def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch

print(list(batches([1, 2, 3, 4, 5], 2)))
~~~
? What happens when you call a function that contains yield?
- It runs to the end
+ You get a generator, and nothing runs until you ask for the first value
- It gives an error
= The work is done step by step, when someone asks for the next value.
? You loop over the same generator twice. What happens the second time?
- The same values again
+ Nothing, it is empty
- An error
= A generator can only be used once. Make a new one, or save the values in a list.
? When is a list better than a generator?
+ When you need the values several times or by position
- When the data is endless
- When memory is short
= A generator has no length and no positions.
## performance | Measure before you optimise | 30
Guesses about what is slow are usually wrong. **Measure**, change the slowest part and measure again.
```
python -m cProfile -s cumulative program.py
python -m timeit -s "d = set(range(10000))" "9999 in d"
```
The largest gains come from the right **data structure** and the right **algorithm**, not from clever details. Big O describes how the time grows with the amount of data.
| What | Time grows | A million items |
| Look up in `dict` or `set` | O(1) | one step |
| Binary search in a sorted list | O(log n) | about 20 steps |
| Search in a list | O(n) | up to a million |
| A loop inside a loop | O(n²) | a million millions |
~~~py `common(a, b)` finds the values that are in both lists, sorted and without duplicates. It takes far too long with 20 000 values. Give the same answer, but at least a hundred times faster.
def common(a, b):
    result = []
    for x in a:
        if x in b and x not in result:
            result.append(x)
    return sorted(result)

print(common([3, 1, 2, 3], [2, 3, 4]))
--- check
import time
assert common([3, 1, 2, 3], [2, 3, 4]) == [2, 3], 'The answer should still be [2, 3].'
assert common([], [1]) == [], 'An empty list should give an empty answer.'
class N(int):
    c = 0
    def __eq__(s, o): N.c += 1; return int(s) == int(o)
    __hash__ = int.__hash__
common([N(i) for i in range(400)], [N(i) for i in range(200, 600)])
assert N.c < 4000, f'With 400 values there were {N.c} comparisons. Look for x in b, where b is a list. What if it were a set?'
--- solution
def common(a, b):
    return sorted(set(a) & set(b))

print(common([3, 1, 2, 3], [2, 3, 4]))
~~~
> Agree on a goal before you start, such as "the report should be ready in 30 seconds". Without a goal you never know when to stop, and fast code that is hard to read costs money every year.
? A program takes 100 seconds: 90 in one function and 10 in the rest. You make the rest twice as fast. How long does it take now?
- 50 seconds
+ 95 seconds
- 90 seconds
= You only gain 5 seconds. Always start with the largest part.
? Looking for a value in a set instead of a list is faster because
- a set is smaller
+ a set goes directly to the right place
- a set is sorted
= The place is calculated from the value, so the size hardly matters.
? The amount of data becomes ten times larger. How much longer does an O(n²) algorithm take?
- 10 times
- 20 times
+ 100 times
= Ten times ten. It works in the test and stops the factory in production.
## concurrency | Do several things at once | 35
There are two kinds of waiting. A program that **waits for others**, such as networks and disks, gains from doing something else in the meantime. A program that **calculates** needs more processor cores.
| Problem | Tool |
| Hundreds of network calls | `asyncio` |
| A few blocking calls | `ThreadPoolExecutor` |
| Heavy calculation | `ProcessPoolExecutor` |
With `asyncio` one single thread switches between tasks every time one of them waits at an `await`.
```
import asyncio

async def read(sensor):
    await asyncio.sleep(1)          # stands for a network call
    return sensor, 21.5

async def main():
    print(await asyncio.gather(read("T1"), read("T2"), read("T3")))

asyncio.run(main())                 # about one second, not three
```
In a file you start with `asyncio.run(main())`. On this page Python is already running such a loop, so here you write `await main()` instead.
~~~py Fetch all addresses at the same time, but never more than `limit` at once, so you do not overload the server. Give the answers in the same order as the addresses. Tip: `asyncio.Semaphore(limit)`.
import asyncio

async def fetch_all(urls, fetch, limit):
    return [await fetch(u) for u in urls]

async def fake(url):
    await asyncio.sleep(0.05)
    return url.upper()

print(await fetch_all(["a", "b", "c"], fake, 2))
--- check
import asyncio, time
now = top_ = 0
async def _f(u):
    global now, top_
    now += 1; top_ = max(top_, now)
    await asyncio.sleep(0.03 if u % 2 else 0.01); now -= 1
    return u * 10
t = time.perf_counter(); r = await fetch_all(list(range(12)), _f, 4)
assert r == [i * 10 for i in range(12)], 'The answers are not in the same order as the addresses. asyncio.gather keeps the order.'
assert top_ > 1, 'Only one address at a time is fetched. Start all of them with asyncio.gather.'
assert top_ <= 4, f'{top_} were running at once, but the limit was 4. Use async with on a semaphore.'
--- solution
import asyncio

async def fetch_all(urls, fetch, limit):
    gate = asyncio.Semaphore(limit)
    async def one(url):
        async with gate:
            return await fetch(url)
    return await asyncio.gather(*(one(u) for u in urls))

async def fake(url):
    await asyncio.sleep(0.05)
    return url.upper()

print(await fetch_all(["a", "b", "c"], fake, 2))
~~~
? Two threads run count = count + 1 on the same variable. What can happen?
- Nothing, it is safe
+ Some of the additions disappear
- The program always stops
= Both read the old value before either has written. Use a lock, or let a queue hand over the work.
? You resize 10 000 images. Which tool fits?
- asyncio
+ Several processes
- One thread per image
= It is calculation, so you need more cores. Waiting for the network is something else.
? What happens if you call time.sleep(5) inside an async function?
- Only that task waits
+ Everything stops for five seconds
- Python gives an error
= There is only one thread. Use await asyncio.sleep(5), or run blocking code in a thread.
## design | Design that survives change | 35
Large programs become difficult when everything depends on everything. Good design is about where the borders go.
- **Keep the rules in the middle and the outside world at the edge.** Calculations should not know if the data came from a file, a database or a sensor.
- **Send in what the function needs** instead of letting it fetch it by itself. It is called dependency injection, and it makes the code easy to test.
- **Depend on behaviour.** `Protocol` describes what something must be able to do, not what it is.
```
from typing import Protocol

class Store(Protocol):
    def save(self, reading: dict) -> None: ...

def collect(source, store: Store) -> int:
    count = 0
    for reading in source:
        store.save(reading)
        count += 1
    return count
```
`collect` works with a database today, a cloud service tomorrow and a list in the test.
~~~py `alarm` reads the clock and sends e-mail by itself, so it cannot be tested. Rewrite it as `check(temp, now, send)`. It should call `send(text)` when the temperature is above 80, but at night, before 6 or from 22, already above 70. Return `True` if it sent something.
from datetime import datetime

def send_mail(text):
    raise OSError("no mail server here")

def alarm(temp):
    if temp > 80:
        send_mail(f"Too hot: {temp}")

alarm(20)
--- check
from datetime import datetime as D
assert 'check' in globals(), 'The function should be called check and have the parameters temp, now and send.'
def _t(temp, h):
    s = []; r = check(temp, D(2026, 3, 1, h, 0), s.append); return r, s
for temp, h, want in ((81, 12, True), (80, 12, False), (75, 12, False), (75, 23, True), (75, 22, True), (75, 5, True), (75, 6, False), (70, 23, False)):
    r, s = _t(temp, h)
    assert bool(s) == want, f'At {h}:00 with {temp} degrees it should {"" if want else "not "}send.'
    assert bool(r) == want, f'The function should return {want} at {h}:00 with {temp} degrees.'
assert '75' in _t(75, 23)[1][0], 'The message should contain the temperature.'
--- solution
from datetime import datetime

def check(temp, now, send):
    night = now.hour < 6 or now.hour >= 22
    limit = 70 if night else 80
    if temp <= limit:
        return False
    send(f"Too hot: {temp}")
    return True

check(75, datetime(2026, 3, 1, 23, 0), print)
~~~
> Do not build for a future you are guessing about. Wait until you have two or three real cases before you make something general. The wrong abstraction costs more than a little repetition.
? Why is a function that calls datetime.now() by itself hard to test?
+ The result depends on when the test runs
- datetime is slow
- It cannot be imported
= Send in the time as a parameter, and the test decides what the clock shows.
? What does it mean that code is loosely coupled?
- It has few comments
+ One part can be replaced without changing the others
- It is badly written
= That is the goal of clear borders between the parts.
? Three places in the code look alike but change for different reasons. What do you do?
- Merge them into one function
+ Leave them, they only happen to look alike
= If they are joined you will soon need special cases, and the function becomes a tangle.
## production | From your computer to production | 35
"It works on my machine" is where the work begins. In production someone else runs the program, at night, without you.
- **Package it.** `pyproject.toml` describes the name, version and dependencies. Lock the exact versions, so that the same thing is installed everywhere.
- **Settings come from outside.** The same package runs in test and in production, with different environment variables.
- **Log events, not essays.** Time, level, what happened and an identity to follow. Never log passwords or personal data.
- **Say if you are well.** A small health check lets the monitoring discover problems before the customers do.
- **Shut down properly.** Finish the work in progress when the system asks you to stop.
```
import logging, os
logging.basicConfig(level=os.environ.get("LOG_LEVEL", "INFO"),
                    format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("collector")
log.info("stored readings=%d sensor=%s", 120, "T1")
```
~~~py Write `load_settings(env)` that reads `HOST` (required), `PORT` (a whole number, 8080 if missing) and `DEBUG` (true only for the text `true`, in any case). Collect **all** errors and raise one `ValueError` that names every bad setting, so nobody has to restart five times.
def load_settings(env):
    return {"host": env["HOST"], "port": env["PORT"], "debug": env["DEBUG"]}

print(load_settings({"HOST": "db1", "PORT": "5000", "DEBUG": "True"}))
--- check
try: load_settings({"HOST": "db1"})
except KeyError as e: raise AssertionError(f'{e} is missing in the settings and should have a standard value. Use env.get().')
assert load_settings({"HOST": "db1"}) == {"host": "db1", "port": 8080, "debug": False}, 'With only HOST the answer should be port 8080 and debug False.'
assert load_settings({"HOST": "x", "PORT": "5000", "DEBUG": "TRUE"}) == {"host": "x", "port": 5000, "debug": True}, 'PORT should become a number, and TRUE should count as true.'
assert load_settings({"HOST": "x", "DEBUG": "false"})["debug"] is False, 'The text false is not empty, so bool("false") is True. Compare the text.'
try: load_settings({"PORT": "abc"})
except ValueError as e: t = str(e)
except KeyError: raise AssertionError('A missing HOST should give a ValueError that explains, not a KeyError.')
else: raise AssertionError('A missing HOST and a bad PORT should raise ValueError.')
assert 'HOST' in t and 'PORT' in t, f'The message should name both HOST and PORT. It says: {t}'
--- solution
def load_settings(env):
    errors = []
    host = env.get("HOST", "")
    if not host:
        errors.append("HOST is missing")
    port = 8080
    try:
        port = int(env.get("PORT", "8080"))
    except ValueError:
        errors.append(f"PORT is not a number: {env['PORT']}")
    if errors:
        raise ValueError("; ".join(errors))
    return {"host": host, "port": port, "debug": env.get("DEBUG", "").lower() == "true"}

print(load_settings({"HOST": "db1", "PORT": "5000", "DEBUG": "True"}))
~~~
? Why lock the exact versions of the packages?
+ The same code then behaves the same everywhere and every time
- Newer versions cost money
- pip demands it
= Update them deliberately, with tests, and often enough to get security fixes.
? A setting is missing when the program starts. What is best?
- Guess a value and go on
+ Stop at once with a clear message
- Log it at debug level
= A program that refuses to start is noticed immediately. One that guesses writes wrong data for months.
? What must never be in a log?
- Error codes
- Times
+ Passwords and personal data
= Logs are copied, sent and kept for long, and many people can read them.
#! project-system | Final project: a system somebody relies on | 900
Build something that a real person or group uses for at least two weeks. A sports club, a workshop, a shop or your own family. The hard part is not the code but understanding what they need.
Ideas: a booking list, a stock count with warnings, a dashboard for sensors, or a report that somebody makes by hand today.
~~~do Plan and build
- Interview the users: what do they do today, and what takes the most time?
- Write one page: the problem, who it is for, what is not included and how you know that it has succeeded
- Release a first version that does one thing within a week
- Keep the code in Git, with small commits and a review of every change, by a friend or by yourself the next day
- Have automatic tests that run at every change
- Take a backup every night, and restore it once for real
- Write a manual on one page for the users, and one for the person who takes over
~~~
~~~do Show that you can take responsibility
- Keep a list of reported errors with cause, fix and the test you added
- Measure something before and after, such as minutes per week
- Let somebody else install it from scratch without your help
- Hold a ten-minute demonstration for someone who cannot program
- Write down three things you would do differently
~~~
? The users ask for ten new functions after the first week. What do you do first?
- Build all of them
+ Ask what problem each one solves, and take the most valuable first
- Say no to all of them
= A wish is often a suggestion for a solution. The problem behind it may have a simpler one.
