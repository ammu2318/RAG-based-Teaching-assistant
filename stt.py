import whisper

model = whisper.load_model("base")   # or "small"
result = model.transcribe(
    audio="audios/1_Installing VS Code & How Websites Work.mp3",
    language="hi",
    task="translate"
)

print(result["text"])
