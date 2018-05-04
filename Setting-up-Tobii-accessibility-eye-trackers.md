Many of the more recent Tobii accessibility eye trackers such as the Tobii REX, Tobii PCEye Go, Tobii PcEye Mini, Tobii X2-30, Tobii X2-60 are supported by EyeMine using the EyeX engine. The PCEyeGo requires a minimum firmware version, see the bottom of this page for more information. 

If you want to use an older Tobii PCEye (i.e. not the PCEyeGo) then you will have to use windows control to do mouse emulation, following the instructions at [Using Tobii eye trackers with Windows control](Using-Tobii-eye-trackers-with-Windows-control). Your gameplay will be slightly more limited  in advanced features compared to the officially supported eye trackers, but as a beginner you won't miss out.

> **## Warning for PCEyeGo users 04/05/2018**: We have had reports that the PCEyeGo is not working with the latest Tobii software as detailed below. We are looking into this. For now we recommend you use mouse emulation instead, as described at [Using Tobii eye trackers with Windows control](Using-Tobii-eye-trackers-with-Windows-control). 

## Install the EyeX software
Download and install the latest software from the Tobii website: [Tobii downloads](https://tobiigaming.com/getstarted/). This was previously called the "EyeX engine" and is now branded "Tobii Eyetracking Core software". You will need to launch/turn on the "Tobii Eye Tracking" app (previously called "EyeX") each time you want to play EyeMine. 

Follow the instructions to setup your display and calibrate the eye tracker for the user.

## Turn off Windows control
We are using the EyeX engine to talk directly to EyeMine. It's important that Tobii Windows Control is **not** also controlling your mouse, otherwise this will interfere with EyeMine. When you want to play EyeMine, turn the EyeX engine on and Windows control off. 

## Set up EyeMine
* The first time you use your eye tracker with EyeMine you will need to tell EyeMine which device to use. Open EyeMine Settings (by right clicking on EyeMine and clicking "Settings") and select the "Pointing & Selecting" tab.
* Change the "Source" (under "Pointing") to the name of your tracking device (or 'EyeX' if your specific camera isn't listed). 
* Click "OK" to save your changes. EyeMine may need to restart, but your changes will be saved.
* When EyeMine starts up again it will be listening to your eye tracker so try looking around rather than using the mouse cursor to make key selections.

## PCEyeGo firmware requirements
The PCEyeGo requires a minimum firmware of version 1.1.5 or later in order to work with the EyeX engine (and hence EyeMine)

To check your firmware version, open **Gaze Interaction Settings** and go to System Information. It should list the Eye tracker firmware version. If this is less than 1.1.5, you may be able to upgrade by clicking the "Upgrade" button. If the button is not enabled, run the **PCEyeGo Update Notifier**. If you still can't upgrade, email support@tobii.com, or check out the forum discussions below:

1. http://developer.tobii.com/community/forums/topic/is-eyex-controller-same-as-tobii-pceye-go/
2. http://developer.tobii.com/community/forums/topic/tobii-gaze-sdk-with-pceye-go/
3. http://developer.tobii.com/community/forums/topic/eye-x-with-tobii-pceye-go/