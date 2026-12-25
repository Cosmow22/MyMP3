import mutagen
from mutagen.id3 import ID3

from pathlib import Path

import json


def save_cover(audio, output_path=""):
    audio = ID3(audio.filename)

    cover = audio.getall("APIC")

    if cover:
        with open(Path(output_path) / "cover.jpg", "wb") as image:
            image.write(cover[0].data)

def save(metadata, output_path=""):
    with open(Path(output_path) / "metadata.json", "w") as f:
        json.dump(metadata, f, indent=4, ensure_ascii=False)

def split_values(metadata):
    return "".join(metadata.split()).split(";")

def get_metadata(audio):
    metadata = {
        "title": audio.get("title", [])[0],
        "artist": split_values(audio.get("artist", [])[0]),
        "album": audio.get("album", [None])[0],
        "genre": split_values(audio.get("genre", [None])[0]),
        "year": audio.get("date", [None])[0],
        "track_number": audio.get("tracknumber", [None])[0],
    }

    return metadata


def print_metadata(audio):
    metadata = get_metadata(audio)
    print(json.dumps(metadata, indent=4, ensure_ascii=False))


def get_audio(file_path):
    return mutagen.File(file_path, easy=True)


audio = get_audio("/home/marchal/Musique/aupinard texto.mp3")
print_metadata(audio)
