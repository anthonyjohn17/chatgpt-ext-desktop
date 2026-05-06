#!/usr/bin/env python3
"""
ChatGPT Configuration Manager
Manages ChatGPT extensions, desktop app connections, and API integrations.

Project: https://github.com/anthonyjohn17
"""

import os
import json
import requests
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

class ChatGPTConfigManager:
    def __init__(self):
        self.config_dir = Path.home() / ".chatgpt"
        self.config_file = self.config_dir / "config.json"
        self.env_file = Path.home() / ".chatgpt_env"
        self.config = self.load_config()
        
    def load_config(self) -> Dict:
        """Load configuration from file"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                return json.load(f)
        else:
            return self.get_default_config()
    
    def save_config(self):
        """Save configuration to file"""
        self.config_dir.mkdir(exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get_default_config(self) -> Dict:
        """Get default configuration"""
        return {
            "desktop_app": {
                "installed": False,
                "path": "/Applications/ChatGPT.app",
                "shortcuts": {
                    "open": "Cmd+Shift+L",
                    "new_chat": "Cmd+N"
                }
            },
            "extensions": {
                "installed": [],
                "available": [
                    "ChatGPT for Google",
                    "ChatGPT Sidebar", 
                    "WebChatGPT",
                    "ChatGPT Writer",
                    "ChatGPT Prompt Genius"
                ]
            },
            "api": {
                "key": "",
                "model": "gpt-4",
                "max_tokens": 4000,
                "temperature": 0.7
            },
            "contexts": {
                "trading": {
                    "name": "Quantitative Trading Analyst",
                    "prompt": "You are a quantitative trading analyst specializing in options flow analysis, IV analysis, Greeks, market structure, and risk management."
                },
                "writing": {
                    "name": "Professional Writer", 
                    "prompt": "You are a professional writer and content creator. Focus on clear, engaging, and well-structured content."
                },
                "coding": {
                    "name": "Senior Software Engineer",
                    "prompt": "You are a senior software engineer. Provide clean, efficient, and well-documented code solutions."
                },
                "research": {
                    "name": "Research Analyst",
                    "prompt": "You are a research analyst. Provide thorough analysis, cite sources, and present findings clearly."
                }
            },
            "integrations": {
                "notion": {
                    "enabled": False,
                    "token": "",
                    "database_id": ""
                },
                "trading_data": {
                    "enabled": False,
                    "providers": []
                }
            }
        }
    
    def setup_environment(self):
        """Setup environment variables and configuration"""
        print("🔧 Setting up ChatGPT environment...")
        
        # Create .env file if it doesn't exist
        if not self.env_file.exists():
            self.create_env_file()
        
        # Check if ChatGPT desktop app is installed
        self.check_desktop_app()
        
        # Setup Python environment
        self.setup_python_packages()
        
        print("✅ Environment setup complete!")
    
    def create_env_file(self):
        """Create .env file with template"""
        env_content = f"""# ChatGPT Configuration
OPENAI_API_KEY={self.config['api']['key']}
NOTION_TOKEN={self.config['integrations']['notion']['token']}
NOTION_DATABASE_ID={self.config['integrations']['notion']['database_id']}

# API Configuration
CHATGPT_MODEL={self.config['api']['model']}
CHATGPT_MAX_TOKENS={self.config['api']['max_tokens']}
CHATGPT_TEMPERATURE={self.config['api']['temperature']}

# Desktop App Settings
CHATGPT_DESKTOP_SHORTCUT={self.config['desktop_app']['shortcuts']['open']}
CHATGPT_NEW_CHAT_SHORTCUT={self.config['desktop_app']['shortcuts']['new_chat']}
"""
        
        with open(self.env_file, 'w') as f:
            f.write(env_content)
        
        print(f"📝 Created {self.env_file}")
        print("⚠️  Please update the API keys in the .env file")
    
    def check_desktop_app(self):
        """Check if ChatGPT desktop app is installed"""
        app_path = Path(self.config['desktop_app']['path'])
        if app_path.exists():
            self.config['desktop_app']['installed'] = True
            print("✅ ChatGPT Desktop App is installed")
        else:
            print("❌ ChatGPT Desktop App not found")
            print("   Download from: https://chat.openai.com/download")
    
    def setup_python_packages(self):
        """Install required Python packages"""
        packages = [
            "openai",
            "requests", 
            "flask",
            "python-dotenv",
            "notion-client"
        ]
        
        print("📦 Installing Python packages...")
        for package in packages:
            try:
                subprocess.run([sys.executable, "-m", "pip", "install", package], 
                             check=True, capture_output=True)
                print(f"   ✅ {package}")
            except subprocess.CalledProcessError:
                print(f"   ❌ Failed to install {package}")
    
    def install_desktop_app(self):
        """Install ChatGPT desktop app"""
        print("📱 Installing ChatGPT Desktop App...")
        
        try:
            # Download the app
            download_url = "https://download.openai.com/desktop/mac/ChatGPT.dmg"
            download_path = Path.home() / "Downloads" / "ChatGPT.dmg"
            
            print("   Downloading...")
            response = requests.get(download_url, stream=True)
            response.raise_for_status()
            
            with open(download_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            # Mount and install
            print("   Installing...")
            subprocess.run(["hdiutil", "attach", str(download_path)], check=True)
            subprocess.run(["cp", "-R", "/Volumes/ChatGPT/ChatGPT.app", "/Applications/"], check=True)
            subprocess.run(["hdiutil", "detach", "/Volumes/ChatGPT"], check=True)
            
            # Clean up
            download_path.unlink()
            
            self.config['desktop_app']['installed'] = True
            print("✅ ChatGPT Desktop App installed successfully!")
            
        except Exception as e:
            print(f"❌ Failed to install desktop app: {e}")
    
    def list_extensions(self):
        """List available and installed extensions"""
        print("🔌 ChatGPT Extensions:")
        print()
        
        for ext in self.config['extensions']['available']:
            status = "✅" if ext in self.config['extensions']['installed'] else "❌"
            print(f"   {status} {ext}")
    
    def install_extension(self, extension_name: str):
        """Install a specific extension (manual instructions)"""
        extension_urls = {
            "ChatGPT for Google": "https://chrome.google.com/webstore/detail/chatgpt-for-google/jgjaeacdkonaoafenlfkkkmbaopkbilf",
            "ChatGPT Sidebar": "https://chrome.google.com/webstore/detail/chatgpt-sidebar/ndjpnladcallmjemlbaebfadecfhkepb",
            "WebChatGPT": "https://chrome.google.com/webstore/detail/webchatgpt/lpfemeioodjbpieminkklglpmhlngfcn",
            "ChatGPT Writer": "https://chrome.google.com/webstore/detail/chatgpt-writer-ai-writing/algpgauaopmjacaihehmchdpllfnpckp",
            "ChatGPT Prompt Genius": "https://chrome.google.com/webstore/detail/chatgpt-prompt-genius/jjdnakkfjnnbbckhifcfchagnpofjffo"
        }
        
        if extension_name in extension_urls:
            url = extension_urls[extension_name]
            print(f"📥 Installing {extension_name}...")
            print(f"   Please visit: {url}")
            print("   Click 'Add to Chrome' to install")
            
            # Open browser
            subprocess.run(["open", url])
            
            # Mark as installed
            if extension_name not in self.config['extensions']['installed']:
                self.config['extensions']['installed'].append(extension_name)
                self.save_config()
        else:
            print(f"❌ Extension '{extension_name}' not found")
    
    def set_api_key(self, api_key: str):
        """Set OpenAI API key"""
        self.config['api']['key'] = api_key
        
        # Update .env file
        if self.env_file.exists():
            with open(self.env_file, 'r') as f:
                content = f.read()
            
            content = content.replace(
                "OPENAI_API_KEY=", 
                f"OPENAI_API_KEY={api_key}"
            )
            
            with open(self.env_file, 'w') as f:
                f.write(content)
        
        self.save_config()
        print("✅ API key updated")
    
    def test_api_connection(self):
        """Test OpenAI API connection"""
        if not self.config['api']['key']:
            print("❌ No API key configured")
            return
        
        try:
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.config['api']['key']}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-3.5-turbo",
                    "messages": [{"role": "user", "content": "Hello"}],
                    "max_tokens": 10
                }
            )
            
            if response.status_code == 200:
                print("✅ API connection successful")
            else:
                print(f"❌ API connection failed: {response.status_code}")
                
        except Exception as e:
            print(f"❌ API connection error: {e}")
    
    def open_chatgpt(self, interface: str = "desktop"):
        """Open ChatGPT interface"""
        if interface == "desktop":
            if self.config['desktop_app']['installed']:
                subprocess.run(["open", "-a", "ChatGPT"])
                print("🚀 Opening ChatGPT Desktop App")
            else:
                print("❌ Desktop app not installed")
                self.install_desktop_app()
        elif interface == "web":
            subprocess.run(["open", "https://chat.openai.com"])
            print("🌐 Opening ChatGPT Web")
        else:
            print("❌ Invalid interface. Use 'desktop' or 'web'")
    
    def switch_context(self, context_name: str):
        """Switch to a specific context"""
        if context_name in self.config['contexts']:
            context = self.config['contexts'][context_name]
            print(f"🔄 Switching to {context['name']} context...")
            print(f"   Prompt: {context['prompt']}")
            
            # Open ChatGPT with context
            self.open_chatgpt("desktop")
            
            # You could integrate with ChatGPT API here to set the context
            print("💡 Copy the context prompt above and paste it in ChatGPT")
        else:
            print(f"❌ Context '{context_name}' not found")
            print(f"   Available contexts: {', '.join(self.config['contexts'].keys())}")
    
    def show_status(self):
        """Show current configuration status"""
        print("📊 ChatGPT Configuration Status:")
        print()
        
        # Desktop app
        status = "✅" if self.config['desktop_app']['installed'] else "❌"
        print(f"   {status} Desktop App")
        
        # API key
        status = "✅" if self.config['api']['key'] else "❌"
        print(f"   {status} API Key")
        
        # Extensions
        installed_count = len(self.config['extensions']['installed'])
        total_count = len(self.config['extensions']['available'])
        print(f"   📦 Extensions: {installed_count}/{total_count} installed")
        
        # Integrations
        notion_status = "✅" if self.config['integrations']['notion']['enabled'] else "❌"
        print(f"   {notion_status} Notion Integration")
        
        trading_status = "✅" if self.config['integrations']['trading_data']['enabled'] else "❌"
        print(f"   {trading_status} Trading Data Integration")
    
    def interactive_setup(self):
        """Interactive setup wizard"""
        print("🎯 ChatGPT Interactive Setup Wizard")
        print("=" * 40)
        
        # API Key
        print("\n1. OpenAI API Key")
        api_key = input("Enter your OpenAI API key (or press Enter to skip): ").strip()
        if api_key:
            self.set_api_key(api_key)
        
        # Desktop App
        print("\n2. Desktop App")
        if not self.config['desktop_app']['installed']:
            install = input("Install ChatGPT Desktop App? (y/n): ").lower()
            if install == 'y':
                self.install_desktop_app()
        
        # Extensions
        print("\n3. Browser Extensions")
        self.list_extensions()
        install_ext = input("Install all extensions? (y/n): ").lower()
        if install_ext == 'y':
            for ext in self.config['extensions']['available']:
                self.install_extension(ext)
        
        # Test API
        if self.config['api']['key']:
            print("\n4. Testing API Connection")
            self.test_api_connection()
        
        print("\n✅ Setup complete!")
        self.show_status()

def main():
    """Main function"""
    manager = ChatGPTConfigManager()
    
    if len(sys.argv) < 2:
        print("ChatGPT Configuration Manager")
        print("=" * 30)
        print("Usage:")
        print("  setup              - Interactive setup wizard")
        print("  status             - Show configuration status")
        print("  install-desktop    - Install desktop app")
        print("  install-ext <name> - Install extension")
        print("  list-ext           - List extensions")
        print("  open <interface>   - Open ChatGPT (desktop/web)")
        print("  context <name>     - Switch context")
        print("  test-api           - Test API connection")
        print("  set-key <key>      - Set API key")
        return
    
    command = sys.argv[1]
    
    if command == "setup":
        manager.interactive_setup()
    elif command == "status":
        manager.show_status()
    elif command == "install-desktop":
        manager.install_desktop_app()
    elif command == "install-ext" and len(sys.argv) > 2:
        manager.install_extension(sys.argv[2])
    elif command == "list-ext":
        manager.list_extensions()
    elif command == "open" and len(sys.argv) > 2:
        manager.open_chatgpt(sys.argv[2])
    elif command == "context" and len(sys.argv) > 2:
        manager.switch_context(sys.argv[2])
    elif command == "test-api":
        manager.test_api_connection()
    elif command == "set-key" and len(sys.argv) > 2:
        manager.set_api_key(sys.argv[2])
    else:
        print("❌ Invalid command or missing arguments")

if __name__ == "__main__":
    main()
