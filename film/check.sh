#!/bin/bash
# EP=n02 ./check.sh : smaller file (grain costs much), then length, loudness and a picture sheet (4 per second) of the finished film
f=build/$EP.mp4; [ -s build/${EP}_big.mp4 ] || { mv $f build/${EP}_big.mp4; ffmpeg -v error -y -i build/${EP}_big.mp4 -vf hqdn3d=3:2:5:4 -c:v libx264 -b:v 3800k -maxrate 6000k -bufsize 9000k -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart $f; }
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -of csv=p=0 $f; ls -la $f; ffmpeg -hide_banner -i $f -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"
ffmpeg -v error -y -i $f -vf "fps=4,scale=180:-1,tile=14x7" -frames:v 1 -q:v 3 build/tile.jpg
