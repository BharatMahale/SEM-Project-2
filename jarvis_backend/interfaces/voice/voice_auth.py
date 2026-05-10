from resemblyzer import VoiceEncoder
import librosa
import numpy as np

encoder = VoiceEncoder()

# Load your saved voice embedding
def load_voice_embedding():
    return np.load("jarvis_backend/interfaces/voice/my_voice.npy")

# Save your voice (run once)
def register_voice(audio_path):
    wav, sr = librosa.load(audio_path, sr=16000)
    embedding = encoder.embed_utterance(wav)
    np.save("jarvis_backend/interfaces/voice/my_voice.npy", embedding)
    print("✅ Voice registered successfully")

# Authenticate voice
def authenticate(audio_path):
    try:
        saved_embedding = load_voice_embedding()

        wav, sr = librosa.load(audio_path, sr=16000)
        new_embedding = encoder.embed_utterance(wav)

        similarity = np.dot(saved_embedding, new_embedding)

        print(f"🔍 Similarity Score: {similarity}")

        return similarity > 0.55   # threshold (tune later)

    except:
        print("❌ Voice not registered")
        return False