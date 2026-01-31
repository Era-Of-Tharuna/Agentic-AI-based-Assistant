import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer

MIC_DEVICE_ID = 12  # Intel Microphone (WASAPI)

class VoiceListener:
    def __init__(self, model_path="vosk_model"):
        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, 16000)
        self.q = queue.Queue()

    def callback(self, indata, frames, time, status):
        if status:
            print("⚠️", status)
        self.q.put(bytes(indata))

    def listen(self):
        print("🎤 Listening... Speak slowly and clearly")

        device_info = sd.query_devices(MIC_DEVICE_ID, "input")
        samplerate = int(device_info["default_samplerate"])

        with sd.RawInputStream(
            samplerate=samplerate,     # ✅ use device native rate
            blocksize=8000,
            dtype="int16",
            channels=1,
            device=MIC_DEVICE_ID,
            callback=self.callback
        ):
            while True:
                data = self.q.get()
                if self.recognizer.AcceptWaveform(data):
                    result = json.loads(self.recognizer.Result())
                    text = result.get("text", "").strip()
                    if text:
                        print("🗣 You said:", text)
                        return text
