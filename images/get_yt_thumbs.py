import json
from PIL import Image, ImageDraw, ImageFont
import requests
import urllib.request,io
import os
from subprocess import call

import subprocess

def safeProcess( cmd ):
    "Run command, return boolean for success"
    print(cmd);
    try:
        out = subprocess.check_output(cmd, shell=True)
        print(out.decode("utf-8").replace("\\\n", "\n"))
        return True;
    except subprocess.CalledProcessError as e:                                                                                                   
        print("Status : FAIL", e.returncode, e.output)
        return False;

def get_title(video_id):
    response = requests.get(
        f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={video_id}"
    )

    return response.json()["title"]


def get_image_path(video_id):
    url = "https://img.youtube.com/vi/{}/maxresdefault.jpg".format(video_id)
    return io.BytesIO(urllib.request.urlopen(url).read())


video_ids = [
    "YgibEGdjt9Y",
]

for vid in video_ids:

    #Load fonts
    fnt = ImageFont.truetype("resources/fontm.ttf", 14)
    fnt_b = ImageFont.truetype("resources/fontm.ttf", 18)

    # Load images    
    img = Image.open(get_image_path(vid))
    w, h = img.size
    img = img.resize(((int)(w/h*480), 480))
    w, h = img.size

    play = Image.open("resources/play.png")
    controls_h = (int)(w*55/854)
    controls = Image.open("resources/controls.png").resize((w, controls_h))
    shadow = Image.open("resources/shadow.png").resize((w, h * 2))
    name = Image.open("resources/name.png")

    draw = ImageDraw.Draw(img)

    # Add overlays
    img.paste(play, (int((w - 68) / 2), int((h - 48) / 2)), play)
    img.paste(shadow, (0, 0), shadow)
    img.paste(name, (20, 10 + 15), name)
    img.paste(controls, (0, h - controls_h))

    # clock = Image.open("resources/clock.png")
    # img.paste(clock, (w - 160, 10), clock)
    # s = "Watch later"
    # draw.text(
    #     (w - 160 - int(len(s) / 2) - 15, 10 + 36 + 5), s, font=fnt, fill=(255, 255, 255)
    # )

    # arrow = Image.open("resources/arrow.png")
    # img.paste(arrow, (w - 70, 10), arrow)
    # s = "Share"
    # draw.text(
    #     (w - 70 - int(len(s) / 2) + 2, 10 + 36 + 5), s, font=fnt, fill=(255, 255, 255)
    # )

    name = Image.open("resources/name.png")
    img.paste(name, (20, 10 + 15), name)
    s = get_title(vid)
    draw.text((75, 10 + int((36 + 5) / 2)), s, font=fnt_b, fill=(255, 255, 255))

    img.save('yt/{}.png'.format(vid))
    # img.show()

    safeProcess("git add yt/{}.png".format(vid))

    print("[![DESCRIPTION](https://github.com/SpecialEffect/EyeMine/wiki/images/yt/{0}.png)](https://www.youtube.com/watch?v={0}&vq=hd1080 \"DESCRIPTION\")\n".format(vid))

