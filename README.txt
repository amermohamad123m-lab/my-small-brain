MY SMALL BRAIN — Android project

Files:
- main.py: Kivy application
- buildozer.spec: Android packaging configuration

Important:
This is a small example-memory program, not a trained neural network or a general language model.
It stores exact question/answer pairs that the user teaches, in brain_memory.json.
The memory file is created by the app when it first saves an example.

To build an APK, use a Linux environment with Buildozer installed and run:
    buildozer android debug

The first Android build can take a long time and requires internet access.
Some online build services may not accept ZIP uploads or may require a Git repository.
