# bash join.sh : segments + renders/mix.wav -> renders/godavari-reel.mp4 (Instagram: H.264, yuv420p, 1080x1920, 30 fps, AAC 48 kHz)
cd "$(dirname "$0")/renders"; ls seg-*.mkv | sed "s/^/file '/;s/$/'/" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 17 -maxrate 16M -bufsize 24M -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -t 30 -movflags +faststart godavari-reel.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,pix_fmt,sample_rate:format=duration,size -of compact godavari-reel.mp4
