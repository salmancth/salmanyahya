# Salman Yahya: brand sheet

**Idea.** One engineer for machines and cloud. The robot arm stacks PLC, robotics, SCADA, Linux, cybersecurity and cloud in that order.

**Mark.** SY in even strokes. The orange dot is the joint where the arms of the Y meet. Files: `site/images/mark.svg`, `icon-180.png`, `share.png`.

| Colour | Hex | Use |
|---|---|---|
| Light grey | #E4E9EB | Page background |
| Petrol | #0B2530 | Text, buttons, dark sections |
| Robot orange | #FF5B14 | The arm, joints, active signals, contact. Never small text on grey |
| Steel | #AEBDC3 | Secondary surfaces |
| White | #F6F8F9 | Fields and one project panel |

**Type.** Archivo only, except terminal text, which uses the computer's own monospace font. Wide and semibold for headings, normal width for text.

**Motion.** Something moves because it works: the arm lifts, current flows, a signal goes high. Everything stops for visitors who prefer reduced motion. The robot is a real 3D scene in `site/js/robot.js`, without libraries. When a stack is finished, a signal runs up through the blocks.

**Robot lab.** `/robot` runs RAPID code on the same arm. `site/js/rapid.js` reads the language, `site/js/play.js` moves the robot and writes code from hand control. The example programs are in `build.py`.

**Learning portal.** `/larportal` lists the courses as rungs in a ladder diagram. The coil fills as lessons are finished. Course text is in `courses.py`, the practice (PLC, relay circuit, terminal) in `site/js/learn.js`.

**Voice.** Plain and concrete. Name the machine, the tool or the result. No buzzwords, no emojis.

**Editing.** Text is in `build.py` as (Swedish, English) pairs. Run `python build.py`. Colours are at the top of `site/css/site.css`.
Preview: `php -S 127.0.0.1:4187 preview.php`. Only the contents of `site/` belong on the server.
