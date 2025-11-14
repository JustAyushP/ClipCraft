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

        