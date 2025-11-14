import click
from .video import trim_video, merge_videos

@click.group()
def cli():
    """ClipCraft - Video Editing Tool"""
    pass

@click.command()
@click.argument("input_files", nargs=-1)
@click.option("--output", "-o", default="output.mp4", required=True)
def merge(input_files, output):
    merge_videos(input_files, output)