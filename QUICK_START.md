# ChatGPT Extension & Desktop App — Quick Start

Portfolio tooling by **[John Anthony](https://github.com/anthonyjohn17)**. See the [repository README](./README.md) for scope, security notes, and how to contribute.

## Get started quickly

### 1. Run the Installation Script
```bash
# From your clone of this repository
cd /path/to/chatgpt-ext-desktop

# Run the automated installation
chmod +x install_chatgpt_extensions.sh
./install_chatgpt_extensions.sh
```

### 2. Use the Configuration Manager
```bash
# Interactive setup wizard
python3 chatgpt_config_manager.py setup

# Or check status
python3 chatgpt_config_manager.py status
```

### 3. Quick Commands
```bash
# Open ChatGPT Desktop App
python3 chatgpt_config_manager.py open desktop

# Open ChatGPT Web
python3 chatgpt_config_manager.py open web

# Switch to trading context
python3 chatgpt_config_manager.py context trading

# Install a specific extension
python3 chatgpt_config_manager.py install-ext "ChatGPT for Google"
```

---

## 🎯 What You'll Get

### ✅ Desktop App
- **Official ChatGPT Desktop App** - Native macOS integration
- **Keyboard shortcuts** - Cmd+Shift+L to open instantly
- **Better performance** than web version
- **Offline access** to conversations

### ✅ Browser Extensions
- **ChatGPT for Google** - AI responses alongside search results
- **ChatGPT Sidebar** - AI panel on any website
- **WebChatGPT** - Web search integration
- **ChatGPT Writer** - AI writing assistance
- **ChatGPT Prompt Genius** - Save and organize prompts

### ✅ API Integration
- **OpenAI API setup** - For custom integrations
- **Trading context** - Specialized for your trading workflows
- **Context switching** - Different personas for different tasks
- **Automation scripts** - Quick access and workflow automation

---

## 🔧 Essential Setup Steps

### 1. Get Your OpenAI API Key
1. Visit [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Create a new API key
3. Set it in the configuration:
```bash
python3 chatgpt_config_manager.py set-key "your-api-key-here"
```

### 2. Install Browser Extensions
The script will open Chrome Web Store links automatically. Just click "Add to Chrome" for each:
- ChatGPT for Google
- ChatGPT Sidebar
- WebChatGPT
- ChatGPT Writer
- ChatGPT Prompt Genius

### 3. Test Everything
```bash
# Test API connection
python3 chatgpt_config_manager.py test-api

# Open desktop app
python3 chatgpt_config_manager.py open desktop

# Switch to trading context
python3 chatgpt_config_manager.py context trading
```

---

## 🎨 Custom Workflows

### Trading Intelligence Workflow
```bash
# Quick trading analysis
python3 chatgpt_config_manager.py context trading
# Then ask: "Analyze SPY options flow for today"

# Or use the trading script
~/bin/trading_chatgpt.py SPY
```

### Research Workflow
```bash
# Switch to research mode
python3 chatgpt_config_manager.py context research
# Then ask: "Research the latest AI developments in trading"
```

### Writing Workflow
```bash
# Switch to writing mode
python3 chatgpt_config_manager.py context writing
# Then ask: "Help me write a trading strategy report"
```

---

## 🔄 Cross-Platform Handoff

### Desktop → Web
- Use desktop for focused work
- Switch to web for research with extensions
- Use `Cmd+Shift+L` to open desktop quickly

### Web → Desktop
- Use web for quick questions with extensions
- Switch to desktop for long conversations
- Use `Cmd+N` for new chat in desktop

### Mobile → Desktop
- Continue conversations seamlessly
- Use mobile for on-the-go access
- Desktop syncs automatically

---

## 🛠 Troubleshooting

### Common Issues

**Desktop app won't open:**
```bash
python3 chatgpt_config_manager.py install-desktop
```

**API connection fails:**
```bash
python3 chatgpt_config_manager.py test-api
python3 chatgpt_config_manager.py set-key "your-key"
```

**Extensions not working:**
- Check Chrome Web Store installation
- Refresh the page
- Check extension permissions

### Performance Tips
- Use desktop app for heavy workloads
- Use web version for quick research
- Limit concurrent API calls
- Cache frequently used responses

---

## 📚 Next Steps

### Advanced Integration
1. **Notion Integration** - Sync conversations to Notion
2. **Trading Data APIs** - Connect market data feeds
3. **Custom GPTs** - Create specialized AI agents
4. **Automation Workflows** - Build custom scripts

### Explore Your Setup
```bash
# See what's installed
python3 chatgpt_config_manager.py status

# List available extensions
python3 chatgpt_config_manager.py list-ext

# Try different contexts
python3 chatgpt_config_manager.py context coding
python3 chatgpt_config_manager.py context writing
```

---

## 🎉 You're All Set!

You now have:
- ✅ ChatGPT Desktop App installed
- ✅ Browser extensions ready
- ✅ API integration configured
- ✅ Context switching available
- ✅ Trading workflows optimized

**Start using it:**
```bash
python3 chatgpt_config_manager.py open desktop
```

**Happy ChatGPT-ing! 🚀**
