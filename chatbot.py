import os
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from openai import OpenAI
import threading
from datetime import datetime
import json


class ChatBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ChatBot with API Process Monitor")
        self.root.geometry("1200x700")
        
        # Initialize API client
        api_key = os.getenv("DASHSCOPE_API_KEY")
        if not api_key:
            messagebox.showerror("Error", "Please set DASHSCOPE_API_KEY environment variable")
            self.root.destroy()
            return
        
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
        )
        self.model = "qwen-plus-latest"
        self.conversation_history = []
        
        # Create main container
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)
        
        # Left panel - Chat interface
        self.create_chat_panel(main_frame)
        
        # Right panel - API process information
        self.create_api_panel(main_frame)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
    
    def create_chat_panel(self, parent):
        """Create the chat interface panel"""
        chat_frame = ttk.LabelFrame(parent, text="Chat", padding="10")
        chat_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        chat_frame.columnconfigure(0, weight=1)
        chat_frame.rowconfigure(0, weight=1)
        
        # Chat display area
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            width=50,
            height=30,
            state=tk.DISABLED,
            font=("Arial", 10)
        )
        self.chat_display.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Input frame
        input_frame = ttk.Frame(chat_frame)
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))
        input_frame.columnconfigure(0, weight=1)
        
        # Message input
        self.message_entry = tk.Text(
            input_frame,
            height=3,
            wrap=tk.WORD,
            font=("Arial", 10)
        )
        self.message_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        # Send button
        send_button = ttk.Button(
            input_frame,
            text="Send",
            command=self.send_message
        )
        send_button.grid(row=0, column=1)
        
        # Bind Enter key (Ctrl+Enter to send, Shift+Enter for new line)
        self.message_entry.bind("<Control-Return>", lambda e: self.send_message())
        
        # Welcome message
        self.add_chat_message("system", "Welcome! I'm your AI assistant. How can I help you today?")
    
    def create_api_panel(self, parent):
        """Create the API process information panel"""
        api_frame = ttk.LabelFrame(parent, text="API Process Information", padding="10")
        api_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        api_frame.columnconfigure(0, weight=1)
        api_frame.rowconfigure(0, weight=1)
        
        # API process display area
        self.api_display = scrolledtext.ScrolledText(
            api_frame,
            wrap=tk.WORD,
            width=50,
            height=30,
            state=tk.DISABLED,
            font=("Consolas", 9),
            bg="#f5f5f5"
        )
        self.api_display.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Clear button
        clear_button = ttk.Button(
            api_frame,
            text="Clear Log",
            command=self.clear_api_log
        )
        clear_button.grid(row=1, column=0, pady=(10, 0))
        
        # Initial message
        self.add_api_log("System", "API Process Monitor initialized. Waiting for requests...")
    
    def add_chat_message(self, role, content):
        """Add a message to the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        
        # Format message based on role
        if role == "user":
            prefix = "You: "
            tag = "user"
        elif role == "assistant":
            prefix = "Assistant: "
            tag = "assistant"
        else:
            prefix = "System: "
            tag = "system"
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        message = f"[{timestamp}] {prefix}{content}\n\n"
        
        # Configure tags for different message types
        self.chat_display.tag_config("user", foreground="blue", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("assistant", foreground="green", font=("Arial", 10))
        self.chat_display.tag_config("system", foreground="gray", font=("Arial", 9, "italic"))
        
        self.chat_display.insert(tk.END, message, tag)
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def add_api_log(self, category, message, data=None):
        """Add a log entry to the API process display"""
        self.api_display.config(state=tk.NORMAL)
        
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        
        # Format log entry
        log_entry = f"[{timestamp}] [{category}] {message}\n"
        
        if data:
            try:
                formatted_data = json.dumps(data, indent=2, ensure_ascii=False)
                log_entry += f"{formatted_data}\n"
            except:
                log_entry += f"{str(data)}\n"
        
        log_entry += "\n"
        
        # Configure tags for different log categories
        self.api_display.tag_config("REQUEST", foreground="blue", font=("Consolas", 9, "bold"))
        self.api_display.tag_config("RESPONSE", foreground="green", font=("Consolas", 9, "bold"))
        self.api_display.tag_config("ERROR", foreground="red", font=("Consolas", 9, "bold"))
        self.api_display.tag_config("INFO", foreground="black", font=("Consolas", 9))
        self.api_display.tag_config("STATUS", foreground="purple", font=("Consolas", 9, "bold"))
        
        # Insert with appropriate tag
        tag = category.upper() if category.upper() in ["REQUEST", "RESPONSE", "ERROR", "INFO", "STATUS"] else "INFO"
        self.api_display.insert(tk.END, log_entry, tag)
        self.api_display.see(tk.END)
        self.api_display.config(state=tk.DISABLED)
    
    def clear_api_log(self):
        """Clear the API process log"""
        self.api_display.config(state=tk.NORMAL)
        self.api_display.delete(1.0, tk.END)
        self.api_display.config(state=tk.DISABLED)
        self.add_api_log("INFO", "Log cleared")
    
    def send_message(self):
        """Send a message to the API"""
        message = self.message_entry.get("1.0", tk.END).strip()
        if not message:
            return
        
        # Clear input
        self.message_entry.delete("1.0", tk.END)
        
        # Add user message to chat
        self.add_chat_message("user", message)
        
        # Add to conversation history
        self.conversation_history.append({"role": "user", "content": message})
        
        # Update status
        self.status_var.set("Sending request...")
        
        # Start API call in a separate thread
        thread = threading.Thread(target=self.call_api, args=(message,), daemon=True)
        thread.start()
    
    def call_api(self, user_message):
        """Make API call in a separate thread"""
        try:
            # Log request details
            request_data = {
                "model": self.model,
                "messages": self.conversation_history,
                "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1"
            }
            self.add_api_log("REQUEST", "Sending API request", request_data)
            
            # Update status
            self.root.after(0, lambda: self.status_var.set("Waiting for response..."))
            
            # Make API call
            start_time = datetime.now()
            self.add_api_log("STATUS", f"API call started at {start_time.strftime('%H:%M:%S.%f')[:-3]}")
            
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history
            )
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            # Log response
            response_data = {
                "model": completion.model,
                "usage": {
                    "prompt_tokens": completion.usage.prompt_tokens,
                    "completion_tokens": completion.usage.completion_tokens,
                    "total_tokens": completion.usage.total_tokens
                },
                "response_time": f"{duration:.3f}s",
                "finish_reason": completion.choices[0].finish_reason
            }
            self.add_api_log("RESPONSE", "Received API response", response_data)
            self.add_api_log("STATUS", f"API call completed in {duration:.3f} seconds")
            
            # Get assistant message
            assistant_message = completion.choices[0].message.content
            
            # Add to conversation history
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            # Update UI in main thread
            self.root.after(0, lambda: self.add_chat_message("assistant", assistant_message))
            self.root.after(0, lambda: self.status_var.set("Ready"))
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.add_api_log("ERROR", "API call failed", {"error": str(e), "type": type(e).__name__})
            self.root.after(0, lambda: self.status_var.set("Error occurred"))
            self.root.after(0, lambda: self.add_chat_message("system", f"Error: {str(e)}"))
            self.root.after(0, lambda: messagebox.showerror("API Error", str(e)))


def main():
    root = tk.Tk()
    app = ChatBotGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
