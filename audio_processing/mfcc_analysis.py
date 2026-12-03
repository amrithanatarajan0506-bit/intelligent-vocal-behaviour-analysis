
import librosa
import numpy as np
import matplotlib.pyplot as plt


def analyze_mfcc(audio_path="voice.wav"):

    audio, sr = librosa.load(audio_path, sr=None)

    mfcc = librosa.feature.mfcc(
        y=audio,
        sr=sr,
        n_mfcc=13
    )

    print("\nMFCC Analysis")
    print("-------------")
    print("MFCC Shape:", mfcc.shape)
    print("Number of MFCC Coefficients:", mfcc.shape[0])

    print("Average MFCC Values:")
    print(np.round(np.mean(mfcc, axis=1), 3))

    plt.figure(figsize=(10, 4))

    librosa.display.specshow(
        mfcc,
        sr=sr,
        x_axis="time"
    )

    plt.colorbar(format="%+2.0f")
    plt.title("MFCC Feature Visualization")
    plt.xlabel("Time")
    plt.ylabel("MFCC Coefficients")

    plt.tight_layout()
    plt.show()
