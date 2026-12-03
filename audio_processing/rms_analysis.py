
import librosa
import numpy as np
import matplotlib.pyplot as plt


def analyze_rms(audio_path="voice.wav"):

    audio, sr = librosa.load(audio_path, sr=None)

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

    print("RMS Energy Analysis")
    print("-------------------")
    print("Average RMS:", round(float(np.mean(rms_values)), 4))
    print("Maximum RMS:", round(float(np.max(rms_values)), 4))
    print("Minimum RMS:", round(float(np.min(rms_values)), 4))

    plt.figure(figsize=(10, 4))
    plt.plot(times, rms_values)

    plt.title("RMS Energy Over Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("RMS Energy")

    plt.grid()
    plt.show()
