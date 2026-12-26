#!/usr/bin/env bash
# Encodes the three Kelas Claude seasons to web size (540x960, CRF 30) + poster jpg.
cd "$(dirname "$0")/videos"
enc(){ s=$1; src=$2; mkdir -p s$s; for f in $src/E*.mp4; do :; done; for i in $(seq -w 1 13); do
  in=$(ls $src/*_E$i.mp4); out=s$s/e$i.mp4
  [ -f $out ] || ffmpeg -v error -y -i "$in" -vf scale=540:960 -c:v libx264 -crf 30 -preset slow -movflags +faststart -c:a aac -b:a 96k $out
  ffmpeg -v error -y -ss 6 -i $out -frames:v 1 -q:v 4 s$s/e$i.jpg; done; }
enc 1 /g/kodok-kelas-claude/renders; enc 2 /g/kodok-kelas-claude-2/renders; enc 3 /g/kodok-kelas-claude-3/renders
du -sh .; ls s1 | wc -l
# Musim 4 · Kelas AI Agent (renders named Averroes-Kelas-AI-Agent_P0N.mp4, not *_E0N)
mkdir -p s4; for i in 1 2 3 4 5 6; do n=0$i; out=s4/e$n.mp4
  [ -f $out ] || ffmpeg -v error -y -i /g/averroes-kelas-video/renders/Averroes-Kelas-AI-Agent_P$n.mp4 -vf scale=540:960 -c:v libx264 -crf 30 -preset slow -movflags +faststart -c:a aac -b:a 96k $out
  ffmpeg -v error -y -ss 6 -i $out -frames:v 1 -q:v 4 s4/e$n.jpg; done
