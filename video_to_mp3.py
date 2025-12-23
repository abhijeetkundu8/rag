import os
import subprocess
files=os.listdir("videos")
for file in files:
    file_name=file.split("-")[0]
    if "Tutorial" not in file:
        continue

    after_tutorial = file.split("Tutorial", 1)[1].strip()
    after_tutorial = after_tutorial.lstrip(" _#")

    if "_" in after_tutorial:
        tutorial_no = after_tutorial.split("_", 1)[0]
    else:
        tutorial_no = after_tutorial.split(".", 1)[0]
    print(tutorial_no,file_name)
    subprocess.run(["ffmpeg","-i",f"videos/{file}",f"audios/{tutorial_no}_{file_name}.mp3"])
     