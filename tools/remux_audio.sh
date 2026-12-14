# re-render only the audio of a composition and swap it into the finished video
C=$1; F=$2
npx remotion render src/index.ts $C out/aud_$C.wav --codec=wav --browser-executable=/usr/bin/google-chrome --gl=swangle >/dev/null 2>&1 || { echo "audio fail $C"; exit 1; }
ffmpeg -y -loglevel error -i out/$F -i out/aud_$C.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/tmp_$F && mv out/tmp_$F out/$F && echo "remuxed $F"
