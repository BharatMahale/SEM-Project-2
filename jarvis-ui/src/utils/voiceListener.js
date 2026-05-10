export const startWakeWordListener = (onCommand) => {
  const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();

  recognition.continuous = true;
  recognition.interimResults = false;
  recognition.lang = "en-US";

  recognition.onresult = (event) => {
    const transcript = event.results[event.results.length - 1][0].transcript.toLowerCase();

    console.log("Heard:", transcript);

    // 🎯 WAKE WORD
    if (transcript.includes("jarvis")) {
      console.log("Wake word detected");

      // Remove "jarvis" and send rest as command
      const command = transcript.replace("jarvis", "").trim();

      if (command) {
        onCommand(command);
      }
    }
  };

  recognition.onerror = (err) => {
    console.log("Voice error:", err);
  };

  recognition.start();

  return recognition;
};