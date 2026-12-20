# Video to 3D motion: teacher guide

## Lesson plan, 90 minutes

| Time | Activity | Material |
|---|---|---|
| 0–10 | Play the before-and-after video. Ask: how does the computer do this? | `sample_before_after_16x9.mp4` |
| 10–25 | Explain points, bones and figure | Beginner lesson, sections 1 to 4 |
| 25–40 | Everyone runs the QuickStart with the sample | QuickStart notebook |
| 40–60 | Film in pairs and run an own video | Phones, good light |
| 60–75 | Find one mistake and explain it to the class | Quality notes, 3D viewer |
| 75–85 | CPU and GPU, sound | Beginner lesson, sections 5 and 6 |
| 85–90 | Questions. Everyone deletes the runtime | |

**For a 3-hour technical class:** add the Tutorial notebook cell by cell, then exercises 1 to 5 of the technical guide.

## Before the class

- [ ] Run the QuickStart yourself on the day. Keep a finished result in case Colab is busy.
- [ ] Each learner has a Google account that can open Colab. Check the age rules for school accounts.
- [ ] Permission to film is agreed. For children, written permission from a parent.
- [ ] Learners who do not want to be filmed use the sample video.
- [ ] Tell learners that free Colab time is not guaranteed.

## Practical exercises

**A. Good film, bad film.** Film one move twice: once well, once with the feet cut off. Compare the results.
*Look for:* missing feet, more notes, sliding.

**B. Hide an arm.** Turn sideways for three seconds. Find the same seconds in the notes.
*Look for:* "Hidden, too fast or blurred" at those seconds.

**C. Clap test.** Clap three times. Check that the sound and both pictures match.
*Look for:* clap and sound together. Then set another **start_second** and check again.

**D. View from behind.** Open the 3D viewer and turn the figure. Which parts look wrong only from the side?
*Look for:* depth mistakes that the front view hides.

**E. Use it.** Plan a use: sport, dance, animation or safety training. Say what the tool may not be used for.
*Look for:* no surveillance, no identification, no medical use.

**F. Draw a character that could move.** On paper, draw a whole body from the front with the arms away from the sides. Mark 17 points, such as shoulders, elbows, hips and knees.
*Look for:* joints where the body really bends. Ask why arms that touch the body make the job harder.

## Marking guide

| | Beginning | Good | Excellent |
|---|---|---|---|
| Result | Sample runs | Own video runs | Own video with few notes |
| Explanation | Names the steps | Explains points and bones | Explains one mistake with its cause |
| Responsibility | Asks permission | Also deletes the runtime | Also explains the limits to others |

## Common problems and solutions

| Problem | Solution |
|---|---|
| Nothing happens after Run | Press Run again. The first press can only select the box |
| *No backends available* | Google has no free computer now. Wait a few minutes. Use your finished result meanwhile |
| *Too many sessions* | Choose **Manage sessions** and end the old one |
| No clear person was found | One person, whole body, good light |
| It is slow | Choose fewer seconds, or GPU Mode |
| No sound | Press **Sound on**. Check that the original has sound |
| Download does nothing | Open the folder icon on the left. The ZIP is in `mov2rig-tool/jobs` |
| An arm jumps | It was hidden or blurred. More light, looser framing |
| iPhone video is refused | Export it as MP4 or MOV first |

## Credit to show in class

Motion capture by MOV2RIG, (c) 2026 DEXTUNE, MIT. Body model: Google MediaPipe Pose, Apache-2.0. 3D viewer: three.js, MIT. Figure, notebooks and lessons: Anergy Academy, MIT.
