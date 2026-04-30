# This file will loook foe new folder inside the user uploads and converts them to the reel. If the folder is already processed then it will add them to the done.txt file
import os
from text_to_speech import text_to_speech_file
import time 
import subprocess

def text_to_speech(folder):
    print("TTS - ", folder)
    with open (f"user_uploads/{folder}/desc.txt") as f:
       text = f.read()
    # print(text,folder)
    text_to_speech_file(text,folder) 

def create_reel(folder):
    command = f'''ffmpeg -f concat -safe 0 \
-i "user_uploads/{folder}/input.txt" \
-i "user_uploads/{folder}/audio.mp3" \
-filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,\
pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black,format=yuv420p[v]" \
-map "[v]" -map 1:a \
-c:v libx264 -preset slow -crf 18 \
-c:a aac -b:a 192k \
-r 30 -shortest -movflags +faststart \
"static/reels/{folder}.mp4"'''
    subprocess.run(command, shell=True, check=True)
   
    print("CR - ", folder)

if __name__=="__main__":
    while True:
        print("Queue processing in progress......")
        with open("done.txt","r") as f:
            done_folders = f.readlines()

        done_folders = [f.strip() for f in done_folders]
        folders = os.listdir("user_uploads")
        for folder in folders:
            if (folder not in done_folders):
                text_to_speech(folder)
                create_reel(folder)
                with open("done.txt", "a")as f:
                    f.write(folder + "\n")
        time.sleep(4)