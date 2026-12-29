# SignTax - An ASL Intepreter

### Objective:

Develop an application that will detect real-time ASL fingerspelling using our laptop webcame. 

### Must Haves:

* Laptop with our school webcam
* Using Python 3.13.6 (Idk)
* Reflection of you/Display what your doing
* Near-instant sign detection (Keyword near)

### Should Haves:

* Relatively high accuracy
* Captions or img of letter displayed on screen

### Could Haves:

* Text-to-Speech
* Be a website

### Won't Have:

* Full sentences

***

## Basic Info/Steps

### Things We Need:

* OpenCV - Webcam things
* MediaPipe - Hand coordinates
* Scikit-Learn - Works with MediaPipe

### Step 1:

Go look at docs folder it has what you need to do. 

### Step 2:

1. Use OpenCV to get access to your webcam
2. Use Mediapipe to recognize your hands
3. Save the hand landmarks into a csv file
4. Load the csv file and feed it into Scikit-Learn
5. Pass the live hand coordinates into the saved Scikit-Learn model and displays the predictied lettter on the screen

We are at item 3. :D