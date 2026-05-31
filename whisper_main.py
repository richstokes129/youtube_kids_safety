import ssl
import whisper

ssl._create_default_https_context = ssl._create_unverified_context

# load audio and pad/trim it to fit 30 seconds
model = whisper.load_model("large")
result = model.transcribe("audio.mp3")

with (open("output.txt", "w") as f):
    f.write(result["text"])