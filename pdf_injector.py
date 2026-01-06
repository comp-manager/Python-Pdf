#!/usr/bin/env python3
"""
PDF JavaScript Injector
Embeds JavaScript into PDF files for educational/demonstration purposes
"""

import os
import sys
from pathlib import Path
from colorama import Fore, Style, init
from PyPDF2 import PdfReader, PdfWriter

# Initialize colorama
init(autoreset=True)

class PDFJSInjector:
    """Inject JavaScript into PDF files"""
    
    def __init__(self):
        self.banner()
    
    def banner(self):
        """Display tool banner"""
        banner = f"""
{Fore.CYAN}{'='*70}
{Fore.RED}
    ██████╗ ██████╗ ███████╗         ██╗███████╗
    ██╔══██╗██╔══██╗██╔════╝         ██║██╔════╝
    ██████╔╝██║  ██║█████╗           ██║███████╗
    ██╔═══╝ ██║  ██║██╔══╝      ██   ██║╚════██║
    ██║     ██████╔╝██║         ╚█████╔╝███████║
    ╚═╝     ╚═════╝ ╚═╝          ╚════╝ ╚══════╝
{Fore.YELLOW}
         PDF JavaScript Injection Tool v1.0
{Fore.GREEN}         For Educational & Authorized Use Only
{Fore.CYAN}{'='*70}{Style.RESET_ALL}
"""
        print(banner)
    
    def inject_simple_alert(self, input_pdf, output_pdf, message):
        """
        Inject a simple alert box that pops up when PDF opens
        
        Args:
            input_pdf: Path to input PDF
            output_pdf: Path to output PDF
            message: Message to display in alert
        """
        try:
            print(f"\n{Fore.YELLOW}[*] Injecting JavaScript alert...")
            print(f"{Fore.CYAN}    Input: {Fore.WHITE}{input_pdf}")
            print(f"{Fore.CYAN}    Output: {Fore.WHITE}{output_pdf}")
            print(f"{Fore.CYAN}    Message: {Fore.WHITE}{message}")
            
            # Read the PDF
            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            
            # Copy all pages
            for page in reader.pages:
                writer.add_page(page)
            
            # JavaScript code for alert
            js_code = f'app.alert("{message}");'
            
            # Add JavaScript to run on document open
            writer.add_js(js_code)
            
            # Write to output
            with open(output_pdf, 'wb') as output:
                writer.write(output)
            
            print(f"{Fore.GREEN}[✓] JavaScript injected successfully!")
            print(f"{Fore.GREEN}    When opened, PDF will display: {Fore.YELLOW}{message}")
            
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}")
            return False
    
    def inject_custom_js(self, input_pdf, output_pdf, js_code):
        """
        Inject custom JavaScript code
        
        Args:
            input_pdf: Path to input PDF
            output_pdf: Path to output PDF
            js_code: Custom JavaScript code to inject
        """
        try:
            print(f"\n{Fore.YELLOW}[*] Injecting custom JavaScript...")
            print(f"{Fore.CYAN}    Input: {Fore.WHITE}{input_pdf}")
            print(f"{Fore.CYAN}    Output: {Fore.WHITE}{output_pdf}")
            
            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            writer.add_js(js_code)
            
            with open(output_pdf, 'wb') as output:
                writer.write(output)
            
            print(f"{Fore.GREEN}[✓] Custom JavaScript injected successfully!")
            
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}")
            return False
    
    def inject_multiple_alerts(self, input_pdf, output_pdf, messages):
        """
        Inject multiple sequential alerts
        
        Args:
            input_pdf: Path to input PDF
            output_pdf: Path to output PDF
            messages: List of messages to display
        """
        try:
            print(f"\n{Fore.YELLOW}[*] Injecting multiple alerts...")
            
            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            # Build JavaScript with multiple alerts
            js_code = ""
            for msg in messages:
                js_code += f'app.alert("{msg}");\n'
            
            writer.add_js(js_code)
            
            with open(output_pdf, 'wb') as output:
                writer.write(output)
            
            print(f"{Fore.GREEN}[✓] {len(messages)} alerts injected successfully!")
            
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}")
            return False
    
    def inject_phishing_warning(self, input_pdf, output_pdf):
        """
        Inject a fake security warning (for educational demonstration)
        """
        js_code = '''
app.alert({
    cMsg: "SECURITY WARNING: This document may contain malicious content. Click OK to scan for viruses.",
    cTitle: "Adobe Security Alert",
    nIcon: 2
});

app.alert({
    cMsg: "Scanning document... Please wait...",
    cTitle: "Virus Scan",
    nIcon: 3
});

app.alert({
    cMsg: "No threats detected. Document is safe to view.",
    cTitle: "Scan Complete",
    nIcon: 3
});
'''
        
        return self.inject_custom_js(input_pdf, output_pdf, js_code)
    
    def inject_data_collection(self, input_pdf, output_pdf):
        """
        Inject JavaScript that would collect user data (DEMONSTRATION ONLY)
        Shows what malicious PDFs might do
        """
        js_code = '''
// This demonstrates what a malicious PDF might try to do
// For educational purposes only!

var userInfo = {
    viewer: app.viewerVersion,
    platform: app.platform,
    language: app.language
};

app.alert("System Information Collected:\\n" + 
          "Viewer: " + userInfo.viewer + "\\n" +
          "Platform: " + userInfo.platform + "\\n" +
          "Language: " + userInfo.language);
'''
        
        return self.inject_custom_js(input_pdf, output_pdf, js_code)
    
    def inject_form_popup(self, input_pdf, output_pdf):
        """
        Inject a form dialog that requests user input
        """
        js_code = '''
var response = app.response({
    cQuestion: "Please enter your email address to verify document authenticity:",
    cTitle: "Document Verification",
    cDefault: "user@example.com"
});

if (response != null) {
    app.alert("Thank you! Email: " + response);
} else {
    app.alert("Verification cancelled.");
}
'''
        
        return self.inject_custom_js(input_pdf, output_pdf, js_code)


def show_examples():
    """Show JavaScript payload examples"""
    examples = f"""
{Fore.CYAN}{'='*70}
{Fore.YELLOW}JAVASCRIPT PAYLOAD EXAMPLES{Style.RESET_ALL}
{Fore.CYAN}{'='*70}

{Fore.GREEN}1. Simple Alert Box:{Style.RESET_ALL}
   app.alert("Hello World!");

{Fore.GREEN}2. Alert with Title:{Style.RESET_ALL}
   app.alert({{
       cMsg: "This is the message",
       cTitle: "Custom Title",
       nIcon: 3
   }});

{Fore.GREEN}3. Multiple Alerts:{Style.RESET_ALL}
   app.alert("First message");
   app.alert("Second message");
   app.alert("Third message");

{Fore.GREEN}4. User Input Dialog:{Style.RESET_ALL}
   var name = app.response({{
       cQuestion: "What is your name?",
       cTitle: "User Input",
       cDefault: "Enter name here"
   }});
   app.alert("Hello, " + name);

{Fore.GREEN}5. System Information:{Style.RESET_ALL}
   app.alert("Viewer: " + app.viewerVersion + "\\n" +
             "Platform: " + app.platform);

{Fore.GREEN}6. Confirmation Dialog:{Style.RESET_ALL}
   var response = app.alert({{
       cMsg: "Do you want to continue?",
       cTitle: "Confirmation",
       nIcon: 2,
       nType: 2
   }});
   if (response == 4) {{
       app.alert("You clicked Yes!");
   }}

{Fore.GREEN}7. Print Document:{Style.RESET_ALL}
   this.print();

{Fore.GREEN}8. Current Date/Time:{Style.RESET_ALL}
   var now = new Date();
   app.alert("Current time: " + now.toString());

{Fore.GREEN}9. Document Properties:{Style.RESET_ALL}
   app.alert("Title: " + this.info.Title + "\\n" +
             "Author: " + this.info.Author);

{Fore.GREEN}10. Redirect to URL (if allowed):{Style.RESET_ALL}
   app.launchURL("https://example.com", true);

{Fore.CYAN}{'='*70}{Style.RESET_ALL}

{Fore.YELLOW}Icon Types (nIcon):{Style.RESET_ALL}
  0 = Error
  1 = Warning
  2 = Question
  3 = Status (Info)

{Fore.YELLOW}Button Types (nType):{Style.RESET_ALL}
  0 = OK (default)
  1 = OK, Cancel
  2 = Yes, No
  3 = Yes, No, Cancel

"""
    print(examples)


def show_menu():
    """Display main menu"""
    menu = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                         MAIN MENU                            ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.GREEN}[1]{Style.RESET_ALL} Simple alert box (custom message)
{Fore.GREEN}[2]{Style.RESET_ALL} Multiple sequential alerts
{Fore.GREEN}[3]{Style.RESET_ALL} Custom JavaScript injection
{Fore.GREEN}[4]{Style.RESET_ALL} Phishing warning (educational)
{Fore.GREEN}[5]{Style.RESET_ALL} System info collector
{Fore.GREEN}[6]{Style.RESET_ALL} Form input popup
{Fore.GREEN}[7]{Style.RESET_ALL} View JavaScript Payloads
{Fore.GREEN}[8]{Style.RESET_ALL} Inject from JavaScript file
{Fore.RED}[0]{Style.RESET_ALL} Exit

"""
    print(menu)


def main():
    """Main function"""
    injector = PDFJSInjector()
    
    while True:
        show_menu()
        
        try:
            choice = input(f"{Fore.GREEN}Select option: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                # Simple alert
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                message = input(f"{Fore.CYAN}Alert message: {Style.RESET_ALL}").strip()
                
                injector.inject_simple_alert(input_pdf, output_pdf, message)
            
            elif choice == '2':
                # Multiple alerts
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                
                messages = []
                print(f"{Fore.YELLOW}Enter messages (empty line to finish):")
                while True:
                    msg = input(f"{Fore.CYAN}Message {len(messages)+1}: {Style.RESET_ALL}").strip()
                    if not msg:
                        break
                    messages.append(msg)
                
                if messages:
                    injector.inject_multiple_alerts(input_pdf, output_pdf, messages)
                else:
                    print(f"{Fore.RED}[✗] No messages entered!")
            
            elif choice == '3':
                # Custom JavaScript
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                
                print(f"\n{Fore.YELLOW}Enter JavaScript code (type 'END' on new line to finish):")
                js_lines = []
                while True:
                    line = input()
                    if line.strip() == 'END':
                        break
                    js_lines.append(line)
                
                js_code = '\n'.join(js_lines)
                
                if js_code.strip():
                    injector.inject_custom_js(input_pdf, output_pdf, js_code)
                else:
                    print(f"{Fore.RED}[✗] No code entered!")
            
            elif choice == '4':
                # Phishing warning demo
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                
                print(f"\n{Fore.YELLOW}⚠️  This is for educational purposes")
                confirm = input(f"{Fore.YELLOW}Continue? (y/n): {Style.RESET_ALL}").strip().lower()
                
                if confirm == 'y':
                    injector.inject_phishing_warning(input_pdf, output_pdf)
            
            elif choice == '5':
                # System info collector
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                
                print(f"\n{Fore.YELLOW}⚠️  This tool is made with Python")
                confirm = input(f"{Fore.YELLOW}Continue? (y/n): {Style.RESET_ALL}").strip().lower()
                
                if confirm == 'y':
                    injector.inject_data_collection(input_pdf, output_pdf)
            
            elif choice == '6':
                # Form input popup
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                
                injector.inject_form_popup(input_pdf, output_pdf)
            
            elif choice == '7':
                # Show examples
                show_examples()
            
            elif choice == '8':
                # Inject from file
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                js_file = input(f"{Fore.CYAN}JavaScript file (.js): {Style.RESET_ALL}").strip()
                
                try:
                    with open(js_file, 'r') as f:
                        js_code = f.read()
                    
                    injector.inject_custom_js(input_pdf, output_pdf, js_code)
                except FileNotFoundError:
                    print(f"{Fore.RED}[✗] JavaScript file not found!")
                except Exception as e:
                    print(f"{Fore.RED}[✗] Error reading file: {str(e)}")
            
            elif choice == '0':
                print(f"\n{Fore.YELLOW}[*] Exiting... Goodbye!{Style.RESET_ALL}\n")
                sys.exit(0)
            
            else:
                print(f"{Fore.RED}[✗] Invalid option!{Style.RESET_ALL}")
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}[*] Interrupted! Exiting...{Style.RESET_ALL}\n")
            sys.exit(0)
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}{Style.RESET_ALL}")


if __name__ == "__main__":
    # Show warning
    print(f"""
{Fore.RED}{'='*70}
                        Victory At Last!
{'='*70}{Style.RESET_ALL}

{Fore.YELLOW}This tool was created by WINSTON IGHODARO.{Style.RESET_ALL}

{Fore.CYAN}Use responsibly and ethically!{Style.RESET_ALL}
{Fore.RED}{'='*70}{Style.RESET_ALL}
""")
    
    confirm = input(f"\n{Fore.GREEN}I understand and will use this tool ethically (yes/no): {Style.RESET_ALL}").strip().lower()
    
    if confirm == 'yes':
        main()
    else:
        print(f"{Fore.RED}[✗] You must agree to use this tool ethically.{Style.RESET_ALL}")
        sys.exit(1)
