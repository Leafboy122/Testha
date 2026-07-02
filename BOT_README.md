# Prometheus Discord Bot

A Discord bot that obfuscates Lua code using the Prometheus obfuscator with interactive preset selection.

## Features

- **`.obf` command** - Obfuscate Lua code with button-based preset selection
- **4 Presets** - Weak, Medium, Strong, and Minify
- **File Support** - Accepts `.lua` and `.txt` file attachments
- **Interactive Buttons** - Choose preset with Discord buttons
- **Automatic file output** - Long code sent as downloadable file
- **Clean interface** - Simple and easy to use

## Prerequisites

1. **Python 3.8+** - Make sure Python is installed
2. **Lua 5.1+** - Required to run Prometheus
3. **Discord Bot Token** - Create a bot at [Discord Developer Portal](https://discord.com/developers/applications)

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install discord.py
```

### 2. Install Lua

**Windows:**
- Download Lua binaries from: https://sourceforge.net/projects/luabinaries/files/5.1.5/Tools%20Executables/
- Add Lua to your PATH

**Linux/macOS:**
```bash
sudo apt-get install lua5.1  # Ubuntu/Debian
# or
brew install lua@5.1  # macOS
```

### 3. Create a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section
4. Click "Add Bot"
5. Enable these intents under "Privileged Gateway Intents":
   - **Message Content Intent** (IMPORTANT!)
6. Copy the bot token

### 4. Configure Bot Token

Open `bot.py` and replace the token on line 9:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
```

With your actual token:

```python
BOT_TOKEN = "MTIzNDU2Nzg5MDEyMzQ1Njc4OQ.GaBcDe.FgHiJkLmNoPqRsTuVwXyZ1234567890"
```

### 5. Invite Bot to Your Server

1. Go to "OAuth2" → "URL Generator"
2. Select scopes: `bot`
3. Select bot permissions: 
   - Send Messages
   - Attach Files
   - Read Message History
4. Copy the generated URL and open it in your browser
5. Select your server and authorize

## Usage

### Start the Bot

**Windows:**
```bash
python bot.py
```
Or double-click `start_bot.bat`

**Linux/macOS:**
```bash
python3 bot.py
```
Or run `./start_bot.sh`

### Commands

**Obfuscate code:**
```
.obf print("Hello, World!")
```

Then click a preset button:
- 🟢 **Weak** - Light obfuscation, faster
- 🟡 **Medium** - Balanced obfuscation
- 🔴 **Strong** - Heavy obfuscation
- 📦 **Minify** - Minimize code size

**Using code blocks:**
```
.obf ```lua
local function test()
    print("Hello")
end
test()
```
```

**Using file attachments:**
1. Type `.obf` in Discord
2. Attach a `.lua` or `.txt` file
3. Send the message
4. Click a preset button

**Get help:**
```
.help
```

## Example

**Input:**
```
.obf print("Hello, World!")
```

**Bot Response:**
Shows an embed with 4 buttons to choose preset (Weak, Medium, Strong, Minify)

**After clicking a button:**
Bot processes and returns the obfuscated code!

## Presets Explained

- **🟢 Weak**: Light obfuscation, good for testing, fastest processing
- **🟡 Medium**: Balanced obfuscation, recommended for most use cases
- **🔴 Strong**: Maximum obfuscation, slower but most secure
- **📦 Minify**: Reduces code size without heavy obfuscation

## Configuration

You can modify settings in `bot.py`:

- **`BOT_TOKEN`** (line 9): Your Discord bot token
- **Command prefix** (line 14): Change `.` to another prefix
- **Timeout** (line 79): Change 60-second timeout for obfuscation

## Troubleshooting

**Bot doesn't respond:**
- Make sure **Message Content Intent** is enabled in Discord Developer Portal
- Check that the bot has permission to read and send messages
- Verify your token is correct in `bot.py`

**"Token not configured" error:**
- Edit `bot.py` and replace `YOUR_BOT_TOKEN_HERE` with your actual token

**Lua command not found:**
- Ensure Lua is installed and added to PATH
- Try using full path to lua executable in bot.py (line 79)

**Obfuscation fails:**
- Check that your Lua code has no syntax errors
- Try simpler code first to test the bot
- Check if Prometheus files are in the same folder

**Buttons don't work:**
- Make sure you're clicking buttons on your own obfuscation request
- Buttons expire after 3 minutes

## File Structure

```
Prometheus-master/
├── bot.py              # Main bot file (edit token here!)
├── cli.lua             # Prometheus CLI
├── requirements.txt    # Python dependencies
├── start_bot.bat       # Windows launcher
├── start_bot.sh        # Linux/macOS launcher
├── BOT_README.md       # This file
└── src/                # Prometheus source files
```

## License

This bot uses the Prometheus obfuscator. See the main [LICENSE](LICENSE) file for details.

Based on Prometheus by Elias Oelschner, https://github.com/prometheus-lua/Prometheus
