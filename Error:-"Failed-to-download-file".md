As of December 2019, the Minecraft launcher has a bug which prevents you from running the forge version required for EyeMine. This will only affect new installations of EyeMine - if you have already played without a problem you should be fine. 

If this is happening to you, you will get an error similar to this when launching Minecraft (forge-1.11.2 version) with the big green PLAY button in the Minecraft launcher.

![Screenshot of error launching Minecraft](images/jopt-error.PNG)

Error message: `Failed to download file, the file contents differ from what was expected.
Name: jopt-simple-4.6.jar
URL: https://libraries.minecraft.net/net/sf/jopt-simple/jopt-simple/4.6/jopt-simple-4.6.jar
Filename on disk: jopt-simple-4.6.jar
Path: C:\Users\Kirsty\AppData\Roaming\.minecraft\libraries\net\sf\jopt-simple\jopt-simple\4.6\jopt-simple-4.6.jar
Exists: File`

The fix is relatively simple:
1) Copy the **path** given in your error message, and go to this folder in Windows Explorer
2) Rename the file _jopt-simple-4.6.jar_ to _jopt-simple-4.6-backup.jar_
3) Copy the **URL** given in your error message, and go to it in your web browser, and allow it to download (save) the file
4) Copy the new file _jopt-simple-4.6.jar_ from your Downloads folder to the folder you opened in part (2)
5) Restart Minecraft and try again!

