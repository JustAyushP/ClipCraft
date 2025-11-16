# 🎬 ClipCraft — Automated Video Clipping & Silence Removal

**ClipCraft** is a lightweight, developer-friendly toolkit for automated video clipping, silence detection, and segment merging.  
It uses **FFmpeg** under the hood with a clean Python interface and a flexible command-line tool powered by **Click**.

ClipCraft can:
- Detect silent parts of a video  
- Remove silence and create jump-cut style edits  
- Trim specific segments with frame-accurate precision  
- Merge multiple clips seamlessly  
- Generate clean temporary files and handle all edge cases safely  

Perfect for content creators, editors, students, or anyone who wants fast, scriptable video processing.

---

## 🚀 Features

- 🎯 **Autosilence Editing**  
  Automatically removes silent sections and merges the active parts into a clean, fast-paced final video.

- ✂️ **Frame-Accurate Trimming**  
  Re-encodes only when necessary for precision.

- 🔗 **Smart Merging**  
  Uses codec copy to avoid unnecessary recompression and preserve quality.

- 🛡 **Safe & Robust Pipeline**  
  Handles overlapping silences, tiny keep ranges, temp directories, accidental overwrites, and more.

- 🧩 **Modular Design**  
  Each feature (silence detection, trimming, merging) is a standalone helper you can call directly in Python.

- 🖥 **CLI Included (Powered by Click)**  
  Simple commands like:
  ```bash
  clipcraft autosilence input.mp4 -o output.mp4
  clipcraft trim input.mp4 -s 00:00:05 -e 00:00:12 -o clip.mp4
  clipcraft merge clip1.mp4 clip2.mp4 -o final.mp4


## 💡 Why I Built ClipCraft

I've always been passionate about **video editing**

I grew up editing videos in Adobe Premiere Pro and After Effects, constantly tweaking timelines, trimming clips, and polishing timing by hand. Later, as I got deeper into programming, I realized something: most of the repetitive editing work I was doing manually could be automated.

ClipCraft started as a way to bridge those two worlds.

Instead of treating video editing as a slow, timeline-dragging process, I wanted a tool that approached it like a **developer** would:

- precise  
- scriptable  
- automatable  
- predictable  
- and fast  

Autosilence removal, trimming, merging, splitting — these are things I’ve done manually hundreds of times when editing gameplay videos, school projects, short films, or content for friends. Writing a tool that does it intelligently and reliably wasn’t just a coding challenge — it felt natural.

ClipCraft lets me combine the creativity of editing with the logic and structure of programming.  
It’s the type of tool I always wished existed while editing — so I built it.
