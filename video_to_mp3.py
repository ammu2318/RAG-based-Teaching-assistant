import os
import subprocess

files = os.listdir("videos")

for file in files:


    # Split to get part after Tutorial #
    after_tutorial = file.split("Tutorial #")[1]

    # Tutorial number
    tutorial_number = after_tutorial.split(" ")[0]

    # File title (before Sigma...)
    file_title = file.split("  Sigma")[0]

    print("Tutorial Number:", tutorial_number)
    print("File Name:", file_title)
    subprocess.run(["ffmpeg","-i",f"videos/{file}",f"audios/{tutorial_number}_{file_title}.mp3"]) 
