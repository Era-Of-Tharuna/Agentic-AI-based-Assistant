import queue
import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer

class PerceptionAgent:
    def __init__(self):
        self.model = Model("vosk_model")
        self.recognizer = KaldiRecognizer(self.model, 16000)
        self.q = queue.Queue()

    def callback(self, indata, frames, time, status):
        self.q.put(bytes(indata))

    def listen(self):
        with sd.RawInputStream(
            samplerate=16000,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=self.callback
        ):
            while True:
                data = self.q.get()
                if self.recognizer.AcceptWaveform(data):
                    text = json.loads(self.recognizer.Result()).get("text", "")
                    return text.strip()
