import librosa.display
from audio_processing.mfcc_analysis import analyze_mfcc
from audio_processing.zcr_analysis import analyze_zcr
from audio_processing.audio_loader import load_audio
from audio_processing.rms_analysis import analyze_rms
from audio_processing.waveform_visualization import visualize_waveform
from audio_processing.pause_analysis import analyze_pauses


if __name__ == "__main__":
    print("\n--- Audio Loading ---")
    load_audio("voice.wav")

    print("\n--- Waveform Analysis ---")
    visualize_waveform("voice.wav")

    print("\n--- RMS Energy Analysis ---")
    analyze_rms("voice.wav")

    print("\n--- Pause Analysis ---")
    analyze_pauses("voice.wav")

    print("\n--- Zero Crossing Rate Analysis ---")
    analyze_zcr("voice.wav")

    print("\n--- MFCC Analysis ---")
    analyze_mfcc("voice.wav")