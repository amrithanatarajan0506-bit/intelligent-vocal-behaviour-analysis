
import librosa
import numpy as np
import matplotlib.pyplot as plt


def analyze_zcr(audio_path="voice.wav"):

    audio, sr = librosa.load(audio_path, sr=None)

    zcr = librosa.feature.zero_crossing_rate(
        y=audio,
        frame_length=2048,
        hop_length=512
    )

    zcr_values = zcr[0]

    print("\nZero Crossing Rate Analysis")
    print("---------------------------")
    print("Average ZCR:", round(float(np.mean(zcr_values)), 4))
    print("Maximum ZCR:", round(float(np.max(zcr_values)), 4))
    print("Minimum ZCR:", round(float(np.min(zcr_values)), 4))

    times = librosa.frames_to_time(
        np.arange(len(zcr_values)),
        sr=sr,
        hop_length=512
    )

    plt.figure(figsize=(10, 4))
    plt.plot(times, zcr_values)

    plt.title("Zero Crossing Rate Over Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Zero Crossing Rate")

    plt.grid()
    plt.show()
