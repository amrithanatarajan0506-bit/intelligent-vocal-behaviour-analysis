
import librosa


def analyze_pauses(audio_path="voice.wav"):

    audio, sr = librosa.load(audio_path, sr=None)

    intervals = librosa.effects.split(audio, top_db=25)

    pauses = []

    for i in range(len(intervals) - 1):

        pause_start = intervals[i][1] / sr
        pause_end = intervals[i + 1][0] / sr

        pause_duration = pause_end - pause_start

        if pause_duration >= 0.3:
            pauses.append(pause_duration)

    print("\nPause Analysis Report")
    print("---------------------")

    print("Number of pauses:", len(pauses))

    if pauses:

        total_pause = sum(pauses)
        average_pause = total_pause / len(pauses)
        longest_pause = max(pauses)

        print("Total pause duration:", round(total_pause, 2), "seconds")
        print("Average pause duration:", round(average_pause, 2), "seconds")
        print("Longest pause:", round(longest_pause, 2), "seconds")

    else:
        print("No pauses detected above the threshold.")
