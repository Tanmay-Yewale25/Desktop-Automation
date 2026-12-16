
import sounddevice as sd
import queue
import json
import time

from vosk import Model, KaldiRecognizer


MODEL_PATH = "work/vosk-model-small-en-us-0.15/vosk-model-small-en-us-0.15"
SAMPLE_RATE = 16000

audio_queue = queue.Queue()

# Load model once
model = Model(MODEL_PATH)


def audio_callback(indata, frames, time_info, status):

    if status:
        print("Audio status:", status)

    audio_queue.put(bytes(indata))



def speech_to_text(timeout=10):

    while not audio_queue.empty():
        try:
            audio_queue.get_nowait()
        except queue.Empty:
            break

    recognizer = KaldiRecognizer(model, SAMPLE_RATE)

    print("Speak something...")

    start_time = time.monotonic()

    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=4000,
        dtype="int16",
        channels=1,
        callback=audio_callback
    ):

        while time.monotonic() - start_time < timeout:

            try:
                data = audio_queue.get(
                    timeout=max(0.1, timeout - (time.monotonic() - start_time))
                )
            except queue.Empty:
                break

            recognizer.AcceptWaveform(data)

            partial = json.loads(
                recognizer.PartialResult()
            )

            text = partial.get("partial", "").strip()

            if "record" in text.lower():
                print("Record command detected!")
                return text

        final_result = json.loads(recognizer.FinalResult())

        return final_result.get("text", "").strip()



#Example
# if __name__ == "__main__":

#     result = speech_to_text(timeout=10)

#     print("Recognized:", result)
#     print("Data type:", type(result))
