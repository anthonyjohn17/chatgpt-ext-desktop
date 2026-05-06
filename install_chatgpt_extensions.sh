#!/bin/bash

# ChatGPT Extension & Desktop App Installation Script
# Automates setup for ChatGPT extensions and desktop integration on macOS.
# Project maintainer: https://github.com/anthonyjohn17

echo "🚀 Starting ChatGPT Extension & Desktop App Setup..."
echo "=================================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "${BLUE}[SETUP]${NC} $1"
}

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    print_error "This script is designed for macOS. Please adapt for your operating system."
    exit 1
fi

# Check if Homebrew is installed
check_homebrew() {
    if ! command -v brew &> /dev/null; then
        print_warning "Homebrew not found. Installing Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    else
        print_status "Homebrew is already installed"
    fi
}

# Install ChatGPT Desktop App
install_chatgpt_desktop() {
    print_header "Installing ChatGPT Desktop App..."
    
    # Check if ChatGPT app already exists
    if [ -d "/Applications/ChatGPT.app" ]; then
        print_status "ChatGPT Desktop App already installed"
        return
    fi
    
    # Download ChatGPT desktop app
    print_status "Downloading ChatGPT Desktop App..."
    curl -L -o ~/Downloads/ChatGPT.dmg "https://download.openai.com/desktop/mac/ChatGPT.dmg"
    
    if [ $? -eq 0 ]; then
        print_status "Download completed. Installing..."
        
        # Mount the DMG
        hdiutil attach ~/Downloads/ChatGPT.dmg
        
        # Copy to Applications
        cp -R "/Volumes/ChatGPT/ChatGPT.app" /Applications/
        
        # Unmount DMG
        hdiutil detach "/Volumes/ChatGPT"
        
        # Clean up
        rm ~/Downloads/ChatGPT.dmg
        
        print_status "ChatGPT Desktop App installed successfully!"
    else
        print_error "Failed to download ChatGPT Desktop App"
        exit 1
    fi
}

# Install alternative desktop apps
install_alternative_apps() {
    print_header "Installing Alternative Desktop Apps..."
    
    # Install ChatGPT Desktop (unofficial)
    print_status "Installing ChatGPT Desktop (unofficial)..."
    brew install --cask chatgpt-desktop 2>/dev/null || print_warning "ChatGPT Desktop not available via Homebrew"
    
    # Install other useful tools
    print_status "Installing additional tools..."
    brew install --cask rectangle  # Window management
    brew install --cask alfred     # Productivity launcher
}

# Setup Python environment
setup_python_env() {
    print_header "Setting up Python Environment..."
    
    # Check if Python is installed
    if ! command -v python3 &> /dev/null; then
        print_warning "Python3 not found. Installing via Homebrew..."
        brew install python3
    fi
    
    # Install required Python packages
    print_status "Installing Python packages..."
    pip3 install openai requests flask python-dotenv notion-client
    
    print_status "Python environment setup completed"
}

# Create configuration files
create_config_files() {
    print_header "Creating Configuration Files..."
    
    # Create .env file template
    cat > ~/.chatgpt_env << EOF
# ChatGPT Configuration
OPENAI_API_KEY=your_api_key_here
NOTION_TOKEN=your_notion_token_here
NOTION_DATABASE_ID=your_database_id_here

# API Configuration
CHATGPT_MODEL=gpt-4
CHATGPT_MAX_TOKENS=4000
CHATGPT_TEMPERATURE=0.7

# Desktop App Settings
CHATGPT_DESKTOP_SHORTCUT=Cmd+Shift+L
CHATGPT_NEW_CHAT_SHORTCUT=Cmd+N
EOF

    print_status "Created ~/.chatgpt_env template"
    print_warning "Please update ~/.chatgpt_env with your actual API keys"
    
    # Create quick access script
    cat > ~/bin/quick_chatgpt.sh << 'EOF'
#!/bin/bash
# Quick ChatGPT Access Script

case "$1" in
    "desktop")
        open -a "ChatGPT"
        ;;
    "web")
        open "https://chat.openai.com"
        ;;
    "trading")
        open -a "ChatGPT"
        # You can add specific trading context here
        ;;
    "research")
        open "https://chat.openai.com"
        ;;
    *)
        echo "Usage: quick_chatgpt.sh [desktop|web|trading|research]"
        ;;
esac
EOF

    chmod +x ~/bin/quick_chatgpt.sh
    print_status "Created quick access script at ~/bin/quick_chatgpt.sh"
}

# Setup browser extensions (manual instructions)
setup_browser_extensions() {
    print_header "Browser Extensions Setup Instructions"
    
    echo ""
    echo "Please manually install the following Chrome extensions:"
    echo ""
    echo "1. ChatGPT for Google:"
    echo "   https://chrome.google.com/webstore/detail/chatgpt-for-google/jgjaeacdkonaoafenlfkkkmbaopkbilf"
    echo ""
    echo "2. ChatGPT Sidebar:"
    echo "   https://chrome.google.com/webstore/detail/chatgpt-sidebar/ndjpnladcallmjemlbaebfadecfhkepb"
    echo ""
    echo "3. WebChatGPT:"
    echo "   https://chrome.google.com/webstore/detail/webchatgpt/lpfemeioodjbpieminkklglpmhlngfcn"
    echo ""
    echo "4. ChatGPT Writer:"
    echo "   https://chrome.google.com/webstore/detail/chatgpt-writer-ai-writing/algpgauacmjacaihehmchdpllfnpckp"
    echo ""
    echo "5. ChatGPT Prompt Genius:"
    echo "   https://chrome.google.com/webstore/detail/chatgpt-prompt-genius/jjdnakkfjnnbbckhifcfchagnpofjffo"
    echo ""
}

# Create automation scripts
create_automation_scripts() {
    print_header "Creating Automation Scripts..."
    
    # Create bin directory if it doesn't exist
    mkdir -p ~/bin
    
    # Context switcher script
    cat > ~/bin/chatgpt_context.py << 'EOF'
#!/usr/bin/env python3
"""
ChatGPT Context Switcher
Switches between different ChatGPT contexts for various use cases
"""

import os
import sys
import subprocess

def get_contexts():
    return {
        "trading": {
            "name": "Quantitative Trading Analyst",
            "context": "You are a quantitative trading analyst specializing in options flow analysis, IV analysis, Greeks, market structure, and risk management.",
            "shortcut": "Cmd+Shift+T"
        },
        "writing": {
            "name": "Professional Writer",
            "context": "You are a professional writer and content creator. Focus on clear, engaging, and well-structured content.",
            "shortcut": "Cmd+Shift+W"
        },
        "coding": {
            "name": "Senior Software Engineer",
            "context": "You are a senior software engineer. Provide clean, efficient, and well-documented code solutions.",
            "shortcut": "Cmd+Shift+C"
        },
        "research": {
            "name": "Research Analyst",
            "context": "You are a research analyst. Provide thorough analysis, cite sources, and present findings clearly.",
            "shortcut": "Cmd+Shift+R"
        }
    }

def switch_context(context_type):
    contexts = get_contexts()
    
    if context_type not in contexts:
        print(f"Unknown context: {context_type}")
        print(f"Available contexts: {', '.join(contexts.keys())}")
        return
    
    context = contexts[context_type]
    print(f"Switching to {context['name']} context...")
    
    # Open ChatGPT desktop app
    subprocess.run(["open", "-a", "ChatGPT"])
    
    # You could integrate with ChatGPT API here to set the context
    print(f"Context: {context['context']}")
    print(f"Shortcut: {context['shortcut']}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        switch_context(sys.argv[1])
    else:
        print("Usage: chatgpt_context.py [trading|writing|coding|research]")
        contexts = get_contexts()
        print("Available contexts:")
        for key, value in contexts.items():
            print(f"  {key}: {value['name']}")
EOF

    chmod +x ~/bin/chatgpt_context.py
    print_status "Created context switcher script"
    
    # Trading integration script
    cat > ~/bin/trading_chatgpt.py << 'EOF'
#!/usr/bin/env python3
"""
Trading ChatGPT Integration
Integrates ChatGPT with trading workflows
"""

import os
import json
import requests
from datetime import datetime

class TradingChatGPT:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            print("Warning: OPENAI_API_KEY not set")
        
        self.trading_context = """
        You are a quantitative trading analyst specializing in options flow analysis.
        Focus on: IV analysis, Greeks, market structure, and risk management.
        Provide clear, actionable insights with risk assessments.
        """
    
    def analyze_symbol(self, symbol):
        """Analyze a trading symbol with ChatGPT"""
        prompt = f"""
        Analyze {symbol} for trading opportunities:
        
        1. Current market structure
        2. IV analysis and Greeks
        3. Risk assessment
        4. Trade recommendations
        
        Provide a structured analysis.
        """
        
        return self.send_to_chatgpt(prompt)
    
    def send_to_chatgpt(self, message):
        """Send message to ChatGPT API"""
        if not self.api_key:
            return "Error: API key not configured"
        
        try:
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4",
                    "messages": [
                        {"role": "system", "content": self.trading_context},
                        {"role": "user", "content": message}
                    ],
                    "max_tokens": 2000
                }
            )
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                return f"API Error: {response.status_code}"
                
        except Exception as e:
            return f"Error: {str(e)}"

def main():
    trader = TradingChatGPT()
    
    if len(sys.argv) > 1:
        symbol = sys.argv[1]
        analysis = trader.analyze_symbol(symbol)
        print(f"\n=== {symbol} Analysis ===\n")
        print(analysis)
    else:
        print("Usage: trading_chatgpt.py <SYMBOL>")
        print("Example: trading_chatgpt.py SPY")

if __name__ == "__main__":
    import sys
    main()
EOF

    chmod +x ~/bin/trading_chatgpt.py
    print_status "Created trading integration script"
}

# Setup keyboard shortcuts
setup_keyboard_shortcuts() {
    print_header "Setting up Keyboard Shortcuts..."
    
    # Create a script to set up keyboard shortcuts
    cat > ~/bin/setup_shortcuts.sh << 'EOF'
#!/bin/bash
# Setup keyboard shortcuts for ChatGPT

# This would require additional setup with macOS automation
# For now, we'll provide manual instructions

echo "To set up keyboard shortcuts:"
echo "1. Go to System Preferences > Keyboard > Shortcuts"
echo "2. Add custom shortcuts for:"
echo "   - Cmd+Shift+L: Open ChatGPT Desktop"
echo "   - Cmd+Shift+T: Trading Context"
echo "   - Cmd+Shift+W: Writing Context"
echo "   - Cmd+Shift+C: Coding Context"
echo "   - Cmd+Shift+R: Research Context"
EOF

    chmod +x ~/bin/setup_shortcuts.sh
    print_status "Created keyboard shortcuts setup script"
}

# Main installation process
main() {
    print_header "Starting ChatGPT Extension & Desktop App Installation"
    
    # Check prerequisites
    check_homebrew
    
    # Install components
    install_chatgpt_desktop
    install_alternative_apps
    setup_python_env
    create_config_files
    create_automation_scripts
    setup_keyboard_shortcuts
    
    # Manual steps
    setup_browser_extensions
    
    print_header "Installation Complete!"
    echo ""
    echo "Next steps:"
    echo "1. Update ~/.chatgpt_env with your API keys"
    echo "2. Install browser extensions manually"
    echo "3. Test the desktop app: open -a ChatGPT"
    echo "4. Test quick access: ~/bin/quick_chatgpt.sh desktop"
    echo "5. Test context switching: ~/bin/chatgpt_context.py trading"
    echo ""
    echo "For trading integration: ~/bin/trading_chatgpt.py SPY"
    echo ""
    echo "Happy ChatGPT-ing! 🚀"
}

# Run the main function
main
