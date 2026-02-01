import whisper
import os 
import json
import torch
torch.set_num_threads(4)
mp3s=os.listdir("audios")
model = whisper.load_model("base")   # or "small"
audios=os.listdir("audios")
for audio in audios:
   
    number=audio.split("_")[0]
    title=audio.split("_")[1][:-4]
    print(number,title)
    result = model.transcribe(
        audio=f"audios/{audio}",
        language="hi",
        task="translate"
    )
    chunks=[]
    for segment in result["segments"]:
        chunks.append({"number":number,"title":title,"start":segment["start"],"end":segment["end"],"text":segment["text"]})
    chunks_with_metadata={"chunks":chunks,"text":result["text"]}

    with open(f"jsons/{audio}.json","w",encoding="utf-8") as f :
        json.dump(chunks_with_metadata, f, ensure_ascii=False, indent=4)






