# Sylvia Voice Assistant

A smart, always-listening voice assistant for Windows that lets you control your computer naturally with your voice.

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Sylvia:**
   ```bash
   python main.py
   ```

3. **Try it out:**
   - Say "Hey Sylvia, what can you do" to hear all commands
   - Say "Hey Sylvia, open notepad" to test app launching
   - Say "Hey Sylvia, volume up" to test system controls

## 🎯 Current Features (v0.1)

### App Control
- **open notepad** - Launch Windows Notepad
- **open chrome** - Launch Google Chrome
- **open calculator** - Launch Windows Calculator  
- **open discord** - Launch Discord
- **open file explorer** - Launch Windows Explorer

### Window Management
- **minimize window** - Minimize the current window
- **maximize window** - Maximize the current window
- **close window** - Close the current window
- **switch window** - Switch between open windows

### System Controls
- **volume up** / **volume down** - Control system volume
- **mute** - Toggle system mute
- **lock computer** - Lock your Windows session
- **show desktop** - Show/hide desktop

### Media Controls
- **play pause** - Toggle media playback
- **next track** / **previous track** - Skip media tracks

### Discord Integration
- **mute myself** - Toggle Discord microphone (Ctrl+Shift+M)
- **deafen** - Toggle Discord audio (Ctrl+Shift+D)
- **end call** - Hang up Discord call (Ctrl+Shift+H)
- **turn on camera** / **turn off camera** - Toggle Discord camera

### Utility Commands
- **what can you do** - List all available commands
- **stop listening** - Exit Sylvia
- **restart** - Restart Sylvia

## 🎮 How to Use

1. **Wake Word**: Always start with "Hey Sylvia" or just "Sylvia"
2. **Command**: Follow with any command from the list above
3. **Feedback**: Sylvia will respond with "Yes?" when she hears you, then "Done!" when the command executes

### Example Usage
```
You: "Hey Sylvia, open chrome"
Sylvia: "Yes?"
Sylvia: "Done!" (Chrome opens)

You: "Hey Sylvia, what can you do"
Sylvia: "Yes?"
Sylvia: "Here's what I can do:" (lists all commands)
```

## 🔧 Technical Details

- **Speech Recognition**: Google Speech Recognition API
- **Text-to-Speech**: Windows SAPI (pyttsx3)
- **Wake Word Detection**: Continuous listening with keyword spotting
- **System Integration**: Windows APIs via pyautogui and subprocess

## 📋 Requirements

- **OS**: Windows 10/11
- **Python**: 3.7+
- **Microphone**: Any working microphone
- **Internet**: Required for speech recognition

## 🚧 Known Limitations

- Requires internet connection for speech recognition
- Works best in quiet environments
- Some commands may need Discord/Chrome to be running
- Currently English only

## 🛣️ Development Roadmap

### Week 2-3: Enhanced Functionality
- [ ] Offline speech recognition option
- [ ] Better noise handling during calls
- [ ] Custom command creation
- [ ] File system navigation

### Week 4-6: Advanced Features  
- [ ] Natural language processing
- [ ] Context awareness
- [ ] System tray integration
- [ ] Settings GUI

### Week 7-10: Distribution Ready
- [ ] Windows installer
- [ ] Auto-updates
- [ ] Plugin system
- [ ] Community features

## 🤝 Contributing

This is an early prototype! Ideas and feedback welcome.

## 📝 License

MIT License - Feel free to use and modify!

---

**Created with ❤️ for easier computer control**