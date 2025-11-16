import click

@click.group()
def cli():
    """ClipCraft - Video Editing Tool"""
    pass

@cli.command()
@click.argument("input_files", nargs=-1)
@click.option("--output", "-o", default="output.mp4")
def merge(input_files, output):
    from .video import merge_videos
    merge_videos(input_files, output)

@cli.command()
@click.argument("input_file")
@click.option("--start", "-s", required=True)
@click.option("--end", "-e", required=True)
@click.option("--output", "-o", default="trimmed.mp4")
def trim(input_file, start, end, output):
    from .video import trim_video
    trim_video(input_file, start, end, output)
