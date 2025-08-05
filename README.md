# Sylvia Voice Assistant

A smart, always-listening voice assistant for Windows that lets you control your computer naturally with your voice.

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pip install psutil
   ```

2. **Run Sylvia:**
   ```bash
   python main.py
   ```

3. **Try it out:**
   - Say "Hey Sylvia, what can you do" to hear all commands
   - Say "Hey Sylvia, open notepad" to test app launching
   - Say "Hey Sylvia, volume up" to test system controls

## ✅ Currently Working Commands (v0.2)

### App Control
- **open notepad** ✅ - Launch Windows Notepad
- **open chrome** ✅ - Launch Google Chrome
- **open calculator** ✅ - Launch Windows Calculator  
- **open file explorer** ✅ - Launch Windows Explorer
- **open discord** ⚠️ - Detects Discord but focus needs refinement

### Window Management
- **minimize window** ✅ - Minimize the current window
- **maximize window** ✅ - Maximize the current window
- **close window** ✅ - Close the current window
- **switch window** ⚠️ - Command too vague, needs improvement

### System Controls
- **volume up** / **volume down** ✅ - Control system volume
- **mute** ✅ - Toggle system mute
- **lock computer** ✅ - Lock your Windows session
- **show desktop** ✅ - Show/hide desktop

### Media Controls
- **play pause** ✅ - Toggle media playback
- **next track** / **previous track** ✅ - Skip media tracks

### Discord Integration
- **mute myself** ⚠️ - Discord shortcut (needs Discord focus)
- **deafen** ⚠️ - Discord shortcut (needs Discord focus)
- **end call** ⚠️ - Discord shortcut (needs Discord focus)
- **turn on camera** / **turn off camera** ⚠️ - Discord shortcut (needs Discord focus)

### Utility Commands
- **what can you do** ✅ - List all available commands
- **stop listening** ✅ - Exit Sylvia
- **restart** ✅ - Restart Sylvia

## 🎮 How to Use

1. **Wake Word**: Always start with "Hey Sylvia" or just "Sylvia"
2. **Command**: Follow with any command from the list above
3. **Feedback**: Sylvia will respond with "Yes?" when she hears you, then "Done!" when the command executes

### Example Usage
```
You: "Hey Sylvia, open calculator"
Sylvia: "Yes?"
Sylvia: "Done!" (Calculator opens)

You: "Hey Sylvia, what can you do"
Sylvia: "Yes?"
Sylvia: "Here's what I can do:" (lists all commands)
```

## ⚡ Performance Notes

- **Recognition Delay**: 3-5 seconds from wake word to response (being optimized)
- **Accuracy**: ~90% wake word detection, ~85% command recognition
- **Best Environment**: Quiet room, clear speech, close to microphone
- **Internet Required**: Uses Google Speech Recognition API

## 🔧 Known Issues & Fixes in Progress

### Issues
- **Discord commands**: Detection works but window focusing needs improvement
- **Response speed**: Slower than commercial assistants (3-5s vs 1-2s)
- **Command variations**: Limited synonyms and variations
- **Background noise**: Can interfere with recognition

### Next Updates (v0.3)
- [ ] Offline speech recognition for faster response
- [ ] Better Discord integration with window management
- [ ] More command variations and synonyms
- [ ] System tray integration
- [ ] Custom command creation

## 🛠️ Technical Details

- **Speech Recognition**: Google Speech Recognition API
- **Text-to-Speech**: Windows SAPI (pyttsx3)
- **Wake Word Detection**: Continuous listening with keyword spotting
- **System Integration**: Windows APIs via pyautogui and subprocess
- **Discord Detection**: Process monitoring via psutil

## 📋 Requirements

- **OS**: Windows 10/11
- **Python**: 3.7+
- **Microphone**: Any working microphone
- **Internet**: Required for speech recognition
- **Dependencies**: See requirements.txt + psutil

## 🚧 Development Status

**Current Progress: 70% to MVP**

### ✅ Completed (Week 1)
- [x] Basic speech recognition engine
- [x] Wake word detection
- [x] Core system commands (volume, apps, windows)
- [x] Professional project structure
- [x] Git repository and documentation
- [x] Debug output for troubleshooting

### 🔄 In Progress (Week 2)
- [ ] Discord integration refinement
- [ ] Performance optimization
- [ ] Command accuracy improvements
- [ ] Response speed optimization

### 📅 Planned (Week 3-4)
- [ ] Offline speech recognition
- [ ] System tray integration
- [ ] Custom command creation
- [ ] Better natural language processing
- [ ] File system navigation

## 🤝 Contributing

This is an active development project! Current focus areas:
- Discord window management
- Speech recognition speed optimization
- Command accuracy improvements

## 📝 License

MIT License - Feel free to use and modify!

## 🎯 Project Goals

**Vision**: Create the most reliable and fast voice assistant for Windows desktop control that actually works during Discord calls and daily computer use.

**Current Status**: Solid foundation with working core features. Ready for performance optimization and feature expansion.

---

**Created with ❤️ for easier computer control**

*Last updated: Day 1 - Core functionality working, optimization in progress*