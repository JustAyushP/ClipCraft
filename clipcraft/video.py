def trim_video(input_file, start, end, output_file):
    from .utils import parse_timestamp
    start_time = parse_timestamp(start)
    end_time = parse_timestamp(end)

    import ffmpeg 
    (
        ffmpeg
        .input(input_file, ss=start_time, to=end_time)
        .output(output_file, vcodec="libx264", acodec="aac")
        .run(quiet=True)
    )

def merge_videos(input_files, output_file):
    import ffmpeg
    import tempfile
    import os

    if not input_files:
        raise ValueError("No input files provided")

    for f in input_files:
        if not os.path.exists(f):
            raise FileNotFoundError(f"File not found: {f}")
        if not f.lower().endswith((".mp4")):
            raise ValueError(f"Invalid file type: {f}")

    temp_file = tempfile.NamedTemporaryFile(delete=False, mode = "w", suffix=".txt")

    for f in input_files:
        temp_file.write(f"file '{f}'\n")
    
    temp_file.close()

    (
        ffmpeg
        .input(temp_file.name, format="concat", safe=0)
        .output(output_file, c = "copy")
        .run(quiet=True)
    )

    os.remove(temp_file.name)

