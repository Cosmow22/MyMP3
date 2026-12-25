from django.shortcuts import render

import uuid
from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST


from . import metadata



def add_music(request): 
    if request.headers.get("HX-Request"):
        return render(request, "music/desktop/add_music_content.html")
    return render(request, "music/desktop/add_music.html")


@login_required
@require_POST
def upload_music(request):
    music_file = request.FILES.get("music")

    if not music_file:
        return HttpResponse("No file selected", status=400)

    upload_id = uuid.uuid4()

    temp_dir = Path(settings.MEDIA_ROOT) / "temp" / str(upload_id)
    temp_dir.mkdir(parents=True, exist_ok=True)

    file_path = temp_dir / "music.mp3"

    with open(file_path, "wb+") as destination:
        for chunk in music_file.chunks():
            destination.write(chunk)

    audio = metadata.get_audio(file_path)
    metadata.save_cover(audio, output_path=temp_dir)
    metadata.save(metadata.get_metadata(audio), output_path=temp_dir)

    return HttpResponse(f"File uploaded successfully with ID: {upload_id}")
