
import librosa


def load_audio(audio_path="voice.wav"):

    audio, sr = librosa.load(audio_path, sr=None)

    duration = len(audio) / sr

    print("Audio Loading Report")
    print("--------------------")
    print("Audio loaded successfully!")
    print("Sample Rate:", sr)
    print("Duration:", round(duration, 2), "seconds")
    print("Total Samples:", len(audio))

    return audio, sr
