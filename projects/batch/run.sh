#!/bin/bash
B=/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/batch
v=$1; cd $B
python3 -I gen.py $v full || exit 1
read DUR < out/$v/dur.txt; CUTS=$(sed -n 2p out/$v/dur.txt)
SONG=$(python3 -I -c "import sys;sys.path.insert(0,'.');from concepts import V;print(V['$v']['song'])")
python3 -I sfx.py out/$v/sfx.wav $DUR $CUTS
FO=$(python3 -I -c "print($DUR-1.5)")
ffmpeg -y -loglevel error -ss $SONG -t $DUR -i ../mpl/song.mp3 -i out/$v/sfx.wav -filter_complex "[0:a]aformat=sample_rates=44100:channel_layouts=stereo,afade=t=in:d=0.2,afade=t=out:st=$FO:d=1.5,volume=0.85[m];[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.6[s];[m][s]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.0:LRA=11,aresample=44100[a]" -map "[a]" out/$v/mix.wav
ffmpeg -y -loglevel error -i out/$v/noaudio.mp4 -i out/$v/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart /home/user/kiko_satoru/FINAL/HARIAN_${v}.mp4
echo done $v
