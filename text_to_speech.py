import os
import pyttsx3

# Initialize engine once (important)
# engine = pyttsx3.init()

#  Optional: tweak voice settings (rough equivalent)
# engine.setProperty('rate', 180)     # speed (default ~200)
# engine.setProperty('volume', 1.0)   # 0.0 to 1.0

def text_to_speech_file(text: str, folder: str) -> str:
    save_file_path = os.path.join(f"user_uploads/{folder}", "audio.mp3")
    # Ensure folder exists
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 180)     # speed (default ~200)
        engine.setProperty('volume', 1.0) 
        # save_file_path = os.path.join(f"user_uploads/{folder}", "audio.wav")

        # Save speech to file
        engine.save_to_file(text, save_file_path)
        engine.runAndWait()
        engine.stop()

        if os.path.exists(save_file_path)and os.path.getsize(save_file_path)>0:
            print(f"{save_file_path}: A new audio file was saved successfully!")
        else:
            print("Audio file not created or empty.")
    except Exception as e:
        print("TTS Error",e)

    return save_file_path

#   Test
text_to_speech_file(
    "Hey this is practice line",
    "2e194905-3989-11f1-a894-8cdb2e5ac986"
)