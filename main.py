import librosa
import numpy as np
import matplotlib.pyplot as plt

audio, sr = librosa.load("voice.wav", sr=None)

rms = librosa.feature.rms(
    y=audio,
    frame_length=2048,
    hop_length=512
)

rms_values = rms[0]

times = librosa.frames_to_time(
    np.arange(len(rms_values)),
    sr=sr,
    hop_length=512
)

plt.figure(figsize=(10, 4))
plt.plot(times, rms_values)

plt.title("RMS Energy Over Time")
plt.xlabel("Time (seconds)")
plt.ylabel("RMS Energy")

plt.grid()
plt.show()