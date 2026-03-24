def conversion(frames):
    fps = 24 

    seconds = 60
    minutes = seconds * 60
    hours = minutes * 60


    totalSeconds = frames / fps
    hourFrames = int(totalSeconds // minutes) 
    minuteFrames = int((totalSeconds % minutes) // 60)
    secondFrames = int(totalSeconds % seconds)
    remainingSeconds = totalSeconds - (hourFrames * 3600 + minuteFrames * 60 + secondFrames)
    frameFrames = int(remainingSeconds * fps)

    return f"{hourFrames:02d}:{minuteFrames:02d}:{secondFrames:02d}:{frameFrames:02d}"

print("67 Frames has a timecode of: " + conversion(67))
print("6767 Frames has a timecode of: " + conversion(6767))
print("676767 Frames has a timecode of: " + conversion(676767))