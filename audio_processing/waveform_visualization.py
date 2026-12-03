
import librosa
import matplotlib.pyplot as plt


def visualize_waveform(audio_path="voice.wav"):

    audio, sr = librosa.load(audio_path, sr=None)

    duration = len(audio) / sr

    print("Audio Information")
    print("-----------------")
    print("Sample Rate:", sr)
    print("Audio Duration:", round(duration, 2), "seconds")

    plt.figure(figsize=(10, 4))
    plt.plot(audio)

    plt.title("Audio Waveform")
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")

    plt.grid()
    plt.show()
