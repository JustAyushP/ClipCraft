def parse_timestamp(ts: str) -> float:
    parts = ts.split(":")
    nums = [float(p) for p in parts]
    if len(nums) == 3:
        return nums[0] * 3600 + nums[1] * 60 + nums[2]
    elif len(nums) == 2:
        return nums[0] * 60 + nums[1]
    elif len(nums) == 1:
        return nums[0]
    else:
        raise ValueError(f"Invalid timestamp: {ts}")

def get_video_duration(input_file):
    import ffmpeg
    probe = ffmpeg.probe(input_file)
    duration = float(probe["fomrat"]["duration"])
    return duration


def merge_overlapping_ranges(ranges):
    if not ranges:
        return []

    merged = [ranges[0]]
    for start, end in ranges[1:]:
        last_start, last_end = merged[-1]

        if start <= last_end:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged