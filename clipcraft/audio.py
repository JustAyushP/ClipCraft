import ffmpeg
import re

def detect_silence(input_file, threshold=-40dB, min_silence=0.3):
    silence_filer = f"silencedetect=n={threshold}dB:d={min_silence}"

    out, err = (
        ffmpeg
        .input(input_file)
        .output("null", f = "null", af=silence_filter)
        .run(capture_stdout=True, capture_stderr=True)
    )

    log_text = out.decode("utf-8")

    silence_starts = re.findall(r"silence_start: (\d+\.\d+)", log_text)
    silence_ends = re.findall(r"silence_end: (\d+\.\d+)", log_text)

    silence_starts = [float(start) for start in silence_starts]
    silence_ends = [float(end) for end in silence_ends]

    silence_ranges = list(zip(silence_starts, silence_ends))

    return silence_ranges

def compute_keep_ranges(silences, duration):
    keep_ranges = []
    last_end = 0

    for (start, end) in silences:
        keep_ranges.append((last_end, start))
        last_end = end

    if last_end < duration:
        keep_ranges.append((last_end, duration))
    
    return keep_ranges


import tempfile
import os

def trim_keep_segments(input_file, keep_ranges):
    temp_dir = tempfile.mkdtemp(prefix="clipcraft_")
    output_files = []

    from .video import trim_video

    for i, (start, end) in enumerate(keep_ranges):
        out_path = os.path.join(temp_dir, f"segment_{i}.mp4")
        trim_video(input_file, start, end, out_path)
        output_files.append(out_path)
    
    return output_files

def autosilence(input_file, output_file):
    # 1. prevent input == output
    if os.path.abspath(input_file) == os.path.abspath(output_file):
        raise ValueError("Input and output files cannot be the same")

    # 2. detect silence
    silences = detect_silence(input_file)

    if not silences:
        import shutil
        shutil.copy2(input_file, output_file)
        return

    # 3. merge overlapping silences
    from .utils import merge_overlapping_ranges
    silences = merge_overlapping_ranges(silences)

    # 4. get duration
    from .utils import get_video_duration
    duration = get_video_duration(input_file)

    # 5. compute keep ranges
    keep_ranges = compute_keep_ranges(silences, duration)

    # 6. filter short keep ranges
    keep_ranges = [(s, e) for (s, e) in keep_ranges if (e - s) >= 0.25]
    if not keep_ranges:
        import shutil
        shutil.copy2(input_file, output_file)
        return

    # 7. trim segments to temp files
    part_files, temp_dir = trim_keep_segments(input_file, keep_ranges)

    # 8. merge segments
    from .video import merge_videos
    try:
        merge_videos(part_files, output_file)
    finally:
        import shutil
        shutil.rmtree(temp_dir, ignore_errors=True)
