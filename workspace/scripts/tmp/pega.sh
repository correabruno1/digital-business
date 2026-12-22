#!/bin/bash
# uso: pega.sh <nome destino>  -> copia o MP3 do ElevenLabs mais recente de Downloads
D="D:/IdeaProjects/digital-business/workspace/media/historia/_vozes/historia-quem-liga-mais"
f=$(ls -t "C:/Users/User/Downloads"/ElevenLabs_*.mp3 | head -1)
cp "$f" "$D/$1" && echo "$1 <- $(basename "$f") ($(stat -c%s "$f") bytes)"
