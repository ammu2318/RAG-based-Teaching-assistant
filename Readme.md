# How to use this RAG based assistant
## Step 1 -Collect your videos
Move all your videos in one folder 

## Step 2 - Convert to mp3
Conver all video files to mp3 by running video_to_mp3.py

## Step 3 - Convert mp3 to json
Convert all the mp3 files to files to json by running mp3_to_json.py

## Step 4 - Convert the json files to vectors
Use the file jsons_to_embeddings.py to convert json files to dataframe with Embeddings and save it using joblib

## Step 5 - Prompt generation and give it to LLM 
Read the  joblib file and load it into the memory. Then create a relevent  prompt as per the user query and feed it to LLM. 
