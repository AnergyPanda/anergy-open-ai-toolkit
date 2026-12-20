# Video to 3D motion: beginner lesson

For anyone from about age 12. No coding. Time: about 60 minutes.

**After this lesson you can**
1. Say what AI motion capture does.
2. Turn a 10-second video into a moving 3D figure.
3. Find one mistake in the result and explain it.

![Original video, body points, 3D figure](../pictures/three_steps.jpg)

![Cartoon science professor in a white coat](../pictures/professor.jpg)

*Your guide, the Science Professor. Picture made with AI.*

## 1. What is AI motion capture?

Motion capture records how a person moves, not how they look. Film studios use special suits and many cameras. AI motion capture uses one ordinary video. The computer looks at the picture and works out where the body is.

Think of a stick figure drawn over every picture of the video. The stick figure is the motion. You can then give that motion to a 3D figure.

## 2. How does the computer find the body?

This step is called **pose estimation**. The AI has learned from many pictures of people. For each picture in your video it:

1. finds the person,
2. marks 33 points, such as nose, shoulders, elbows, knees and toes,
3. says how sure it is about each point.

When an arm is behind the body, the AI cannot see it. It guesses.

## 3. How do points become movement?

Points alone are only dots. The tool joins them like bones: shoulder to elbow, elbow to wrist. Then it uses three simple rules:

- A bone never gets longer or shorter.
- A foot on the floor does not slide.
- A body moves smoothly and does not jump.

These rules remove many small mistakes.

## 4. How does the 3D figure copy you?

Each part of the figure follows one bone. When your upper arm turns, the figure's upper arm turns by the same angle. The figure does not need your face, your clothes or your name.

![A cartoon panda and fox with drawn bones and joints](../pictures/bones_idea.jpg)

*Idea picture made with AI. It shows bones and joints inside two characters. It is not a result of this tool.*

## 5. CPU and GPU

| | CPU | GPU |
|---|---|---|
| Like | One skilled cook doing every job in turn | A thousand helpers each painting one small dot |
| Good at | Thinking steps, one after another | The same simple job many times at once |
| In this tool | Finds the body and works out the motion | Draws the pictures and saves the video |
| Time for a 10-second video | About 40 to 75 seconds | About 30 seconds |

The motion is the same in both modes.

## 6. Why does the sound still match?

The tool cuts the sound and the picture at the same start and the same length. It makes 30 pictures for every second. Picture number 60 therefore always belongs to second 2 of the sound.

## 7. Try it

1. Open the QuickStart notebook and sign in with your own Google account.
2. Press **Run** and wait. The first run uses our sample video.
3. Press **Play** under the preview.
4. Read the notes under the video. They say which part was hidden, and when.
5. Change **video_source** to *My own video* and run again.
6. Press **Download results**. Open the 3D viewer and turn the figure.
7. Choose **Runtime > Disconnect and delete runtime**.

## 8. Film a good video

One person. Whole body and both feet. Steady camera. Good light. No cuts. Not more than 4 metres away. Ask before you film anyone.

## Check yourself

1. What are the 33 points?
2. Why are hidden arms often wrong?
3. Which steps use the GPU?
4. Whose permission do you need before you publish a video of a friend?

**Answers.** 1: places on the body that the AI marks in every picture. 2: the camera cannot see them, so the tool estimates. 3: drawing the pictures and saving the video. 4: your friend's; for a child, also a parent's.
