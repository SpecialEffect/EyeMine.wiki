When you first launch EyeMine, it will be configured to use the mouse as an input (you can select keys by moving the mouse over a key and waiting for the progress to complete). For full functionality, it's important to change this so that EyeMine uses your eye tracker directly instead. 

## Eyetracker-specific instructions
For the Tobii EyeX, Tobii Eye Tracker 4C and Steelseries Sentry Eye Tracker see [Setting up Tobii gaming eye trackers](Setting-up-Tobii-gaming-eye-trackers)

For the Tobii PCEyeGo PCEye Mini and PCEye Plus see [Setting up Tobii accessibility eye trackers](Setting-up-Tobii-accessibility-eye-trackers)

For the SMI MyGaze eye tracker see [Setting up MyGaze eye trackers](Setting-up-MyGaze-eye-trackers)

For other eye trackers that use mouse emulation (e.g. MyGaze, EyeTech TM5 Mini or any other unsupported eyetracker) see [Setting up eyetrackers with mouse emulation](Setting-up-eyetrackers-with-mouse-emulation)

For any other supported eye trackers, the general process for setting up an eye tracker is given below. 

For any other fully-supported eye tracker, see below for a general setup process

## General process for setting up a new eye tracker

1. Connect your tracker and start the tracker's application(s) as required (e.g. for TheEyeTribe you would start the client and server applications).

2. Complete any initial setup to get the tracker up and running. Usually this involves getting yourself/your tracker/your screen in the correct position and competing a calibration. Some trackers (such as the Tobii EyeX) store user profiles so you do not need to complete a calibration every time.

3. Once it's tracking your eyes reliably start EyeMine.

4. If this is the first time you have used your eye tracker with EyeMine you will need to tell EyeMine which device you want to use. Open EyeMine Settings (by right clicking on EyeMine and clicking "Settings") and select the "Pointing & Selecting" tab.

5. Change the "Source" (under "Pointing") to your tracking device.

6. Leave the "Key selection source" and "Point selection source" set to "Fixation" for now. 

7. Click "OK" to save your changes. EyeMine may need to restart, but your changes will be saved.

8. When EyeMine starts up again it will be listening to your eye tracker so try looking around rather than using the mouse cursor to make key selections.

N.B. EyeMine will attempt to use your eye tracking device every time you run it from now on (unless you change the Pointing source back to the mouse). The eye tracking device must be connected, the engine (software) must be running and it must be calibrated and ready to be used before EyeMine is started each time.
