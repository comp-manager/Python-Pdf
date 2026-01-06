#!/usr/bin/env python3
"""
PDF Device Restriction Tool
Restricts PDF opening to specific devices (desktop/laptop only or mobile only)
"""

import os
import sys
from colorama import Fore, Style, init
from PyPDF2 import PdfReader, PdfWriter

init(autoreset=True)

class PDFDeviceLock:
    """Lock PDFs to specific device types"""
    
    def __init__(self):
        self.banner()
    
    def banner(self):
        """Display banner"""
        banner = f"""
{Fore.CYAN}{'='*70}
{Fore.RED}
    ██████╗ ███████╗██╗   ██╗██╗ ██████╗███████╗
    ██╔══██╗██╔════╝██║   ██║██║██╔════╝██╔════╝
    ██║  ██║█████╗  ██║   ██║██║██║     ███████╗
    ██║  ██║██╔══╝  ╚██╗ ██╔╝██║██║     ╚════██║
    ██████╔╝███████╗ ╚████╔╝ ██║╚██████╗███████║
    ╚═════╝ ╚══════╝  ╚═══╝  ╚═╝ ╚═════╝╚══════╝
{Fore.YELLOW}
            PDF Device Restriction Tool v1.0
{Fore.GREEN}        Restrict PDFs to Desktop or Mobile Only
{Fore.CYAN}{'='*70}{Style.RESET_ALL}
"""
        print(banner)
    
    def lock_to_desktop(self, input_pdf, output_pdf, custom_message=None):
        """
        Lock PDF to desktop/laptop only - blocks mobile devices
        
        Args:
            input_pdf: Input PDF file
            output_pdf: Output PDF file
            custom_message: Custom message to show on mobile (optional)
        """
        message = custom_message or "This document can only be opened on a desktop or laptop computer. Please use a PC to view this file."
        
        js_code = f'''
// Device detection and restriction
var platform = app.platform;
var isMobile = false;

// Detect mobile devices
// Platform values: WIN, MAC, UNIX (desktop)
// On mobile, platform might be different or app.platform might not work reliably
// So we use multiple detection methods

// Method 1: Check platform string
var platformStr = platform.toString().toLowerCase();
if (platformStr.indexOf("android") > -1 || 
    platformStr.indexOf("iphone") > -1 || 
    platformStr.indexOf("ipad") > -1 ||
    platformStr.indexOf("mobile") > -1) {{
    isMobile = true;
}}

// Method 2: Check viewer type (mobile readers often have different viewer versions)
var viewer = app.viewerVersion.toString();
if (viewer.indexOf("Mobile") > -1 || 
    viewer.indexOf("Android") > -1 ||
    viewer.indexOf("iOS") > -1) {{
    isMobile = true;
}}

// Method 3: Screen size check (mobile devices typically have smaller screens)
// Note: This is not always reliable but adds extra detection
var screenWidth = 0;
var screenHeight = 0;

try {{
    // Try to get screen dimensions if available
    screenWidth = screen.width || 0;
    screenHeight = screen.height || 0;
    
    // Mobile devices typically have screen width < 768px
    if (screenWidth > 0 && screenWidth < 768) {{
        isMobile = true;
    }}
}} catch(e) {{
    // Screen object not available, skip this check
}}

// If mobile device detected, show warning and close
if (isMobile) {{
    app.alert({{
        cMsg: "{message}",
        cTitle: "Device Not Supported",
        nIcon: 0,  // Error icon
        nType: 0   // OK button only
    }});
    
    // Try to close the document
    try {{
        this.closeDoc();
    }} catch(e) {{
        // If closeDoc fails, show another alert
        app.alert({{
            cMsg: "Please close this document manually. It is not supported on mobile devices.",
            cTitle: "Close Required",
            nIcon: 1
        }});
    }}
}} else {{
    // Desktop device - show welcome message
    app.alert({{
        cMsg: "Welcome! This document is optimized for desktop viewing.",
        cTitle: "Desktop Verified",
        nIcon: 3
    }});
}}
'''
        
        return self._inject_js(input_pdf, output_pdf, js_code, "DESKTOP ONLY")
    
    def lock_to_mobile(self, input_pdf, output_pdf, custom_message=None):
        """
        Lock PDF to mobile devices only - blocks desktop/laptop
        
        Args:
            input_pdf: Input PDF file
            output_pdf: Output PDF file
            custom_message: Custom message to show on desktop (optional)
        """
        message = custom_message or "This document can only be opened on mobile devices (phone or tablet). Please use a mobile device to view this file."
        
        js_code = f'''
// Device detection - Mobile Only
var platform = app.platform;
var isMobile = false;

// Detect mobile devices
var platformStr = platform.toString().toLowerCase();
if (platformStr.indexOf("android") > -1 || 
    platformStr.indexOf("iphone") > -1 || 
    platformStr.indexOf("ipad") > -1 ||
    platformStr.indexOf("mobile") > -1) {{
    isMobile = true;
}}

var viewer = app.viewerVersion.toString();
if (viewer.indexOf("Mobile") > -1 || 
    viewer.indexOf("Android") > -1 ||
    viewer.indexOf("iOS") > -1) {{
    isMobile = true;
}}

try {{
    var screenWidth = screen.width || 0;
    if (screenWidth > 0 && screenWidth < 768) {{
        isMobile = true;
    }}
}} catch(e) {{}}

// If DESKTOP detected, show warning and close
if (!isMobile) {{
    app.alert({{
        cMsg: "{message}",
        cTitle: "Device Not Supported",
        nIcon: 0,
        nType: 0
    }});
    
    try {{
        this.closeDoc();
    }} catch(e) {{
        app.alert({{
            cMsg: "Please close this document manually. It is only supported on mobile devices.",
            cTitle: "Close Required",
            nIcon: 1
        }});
    }}
}} else {{
    app.alert({{
        cMsg: "Welcome! This document is optimized for mobile viewing.",
        cTitle: "Mobile Verified",
        nIcon: 3
    }});
}}
'''
        
        return self._inject_js(input_pdf, output_pdf, js_code, "MOBILE ONLY")
    
    def lock_to_specific_os(self, input_pdf, output_pdf, allowed_os):
        """
        Lock PDF to specific operating system
        
        Args:
            input_pdf: Input PDF file
            output_pdf: Output PDF file
            allowed_os: 'WIN', 'MAC', or 'UNIX'
        """
        os_names = {
            'WIN': 'Windows',
            'MAC': 'macOS',
            'UNIX': 'Linux/Unix'
        }
        
        os_name = os_names.get(allowed_os.upper(), allowed_os)
        
        js_code = f'''
// OS-specific lock
var platform = app.platform;
var allowedPlatform = "{allowed_os.upper()}";

if (platform.toString().toUpperCase() != allowedPlatform) {{
    app.alert({{
        cMsg: "This document can only be opened on {os_name} systems.\\n\\nYour system: " + platform,
        cTitle: "Operating System Not Supported",
        nIcon: 0
    }});
    
    try {{
        this.closeDoc();
    }} catch(e) {{
        app.alert("Please close this document manually.");
    }}
}} else {{
    app.alert({{
        cMsg: "{os_name} system verified. Welcome!",
        cTitle: "System Check Passed",
        nIcon: 3
    }});
}}
'''
        
        return self._inject_js(input_pdf, output_pdf, js_code, f"{os_name} ONLY")
    
    def lock_with_password_by_device(self, input_pdf, output_pdf):
        """
        Show different passwords based on device type
        Desktop users get the password, mobile users are denied
        """
        js_code = '''
var platform = app.platform;
var isMobile = false;

var platformStr = platform.toString().toLowerCase();
if (platformStr.indexOf("android") > -1 || 
    platformStr.indexOf("iphone") > -1 || 
    platformStr.indexOf("ipad") > -1 ||
    platformStr.indexOf("mobile") > -1) {
    isMobile = true;
}

if (isMobile) {
    app.alert({
        cMsg: "This is a confidential document that can only be accessed from secure desktop computers.\\n\\nMobile access is prohibited for security reasons.",
        cTitle: "Access Denied - Security Policy",
        nIcon: 0
    });
    
    try {
        this.closeDoc();
    } catch(e) {}
} else {
    // Desktop - show password
    var password = app.response({
        cQuestion: "Enter the document password to continue:",
        cTitle: "Password Required",
        cDefault: ""
    });
    
    if (password == "SecureDesktop2024") {
        app.alert({
            cMsg: "Access granted. Welcome!",
            cTitle: "Authentication Successful",
            nIcon: 3
        });
    } else {
        app.alert({
            cMsg: "Incorrect password. Access denied.",
            cTitle: "Authentication Failed",
            nIcon: 0
        });
        
        try {
            this.closeDoc();
        } catch(e) {}
    }
}
'''
        
        return self._inject_js(input_pdf, output_pdf, js_code, "DESKTOP + PASSWORD")
    
    def advanced_device_check(self, input_pdf, output_pdf):
        """
        Advanced device detection with detailed logging
        Shows all device information before deciding
        """
        js_code = '''
// Advanced Device Detection
var deviceInfo = "";

// Collect all available information
deviceInfo += "Platform: " + app.platform + "\\n";
deviceInfo += "Viewer: " + app.viewerVersion + "\\n";
deviceInfo += "Language: " + app.language + "\\n";

// Screen info if available
try {
    deviceInfo += "Screen: " + screen.width + "x" + screen.height + "\\n";
} catch(e) {
    deviceInfo += "Screen: Not available\\n";
}

// Show collected info
app.alert({
    cMsg: "Device Information:\\n\\n" + deviceInfo + "\\nAnalyzing compatibility...",
    cTitle: "Device Detection",
    nIcon: 3
});

// Analyze platform
var platform = app.platform.toString().toUpperCase();
var isMobile = false;

if (platform.indexOf("ANDROID") > -1 || 
    platform.indexOf("IPHONE") > -1 || 
    platform.indexOf("IPAD") > -1 ||
    platform.indexOf("MOBILE") > -1) {
    isMobile = true;
}

// Check viewer string too
var viewer = app.viewerVersion.toString();
if (viewer.indexOf("Mobile") > -1 || 
    viewer.indexOf("Android") > -1 ||
    viewer.indexOf("iOS") > -1) {
    isMobile = true;
}

// Make decision
if (isMobile) {
    app.alert({
        cMsg: "MOBILE DEVICE DETECTED\\n\\nThis document is restricted to desktop computers only.\\n\\nDevice Type: Mobile\\nAccess: DENIED",
        cTitle: "Access Denied",
        nIcon: 0
    });
    try { this.closeDoc(); } catch(e) {}
} else {
    app.alert({
        cMsg: "DESKTOP DEVICE DETECTED\\n\\nAccess granted.\\n\\nDevice Type: Desktop/Laptop\\nAccess: ALLOWED",
        cTitle: "Access Granted",
        nIcon: 3
    });
}
'''
        
        return self._inject_js(input_pdf, output_pdf, js_code, "ADVANCED CHECK")
    
    def _inject_js(self, input_pdf, output_pdf, js_code, lock_type):
        """Helper method to inject JavaScript"""
        try:
            print(f"\n{Fore.YELLOW}[*] Applying device restriction: {lock_type}")
            print(f"{Fore.CYAN}    Input: {Fore.WHITE}{input_pdf}")
            print(f"{Fore.CYAN}    Output: {Fore.WHITE}{output_pdf}")
            
            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            writer.add_js(js_code)
            
            with open(output_pdf, 'wb') as output:
                writer.write(output)
            
            print(f"{Fore.GREEN}[✓] Device lock applied successfully!")
            print(f"{Fore.GREEN}    Restriction: {Fore.YELLOW}{lock_type}")
            
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}")
            return False


def show_menu():
    """Display main menu"""
    menu = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                    DEVICE RESTRICTION MENU                   ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.GREEN}[1]{Style.RESET_ALL} Lock to DESKTOP/LAPTOP only (block mobile)
{Fore.GREEN}[2]{Style.RESET_ALL} Lock to MOBILE only (block desktop)
{Fore.GREEN}[3]{Style.RESET_ALL} Lock to specific OS (Windows/Mac/Linux)
{Fore.GREEN}[4]{Style.RESET_ALL} Desktop only + Password protection
{Fore.GREEN}[5]{Style.RESET_ALL} Advanced device detection (shows all info)
{Fore.GREEN}[6]{Style.RESET_ALL} Custom device restriction
{Fore.RED}[0]{Style.RESET_ALL} Exit

"""
    print(menu)


def main():
    """Main function"""
    locker = PDFDeviceLock()
    
    while True:
        show_menu()
        
        try:
            choice = input(f"{Fore.GREEN}Select option: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                # Desktop only
                input_pdf = input(f"{Fore.CYAN}Input PDF: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF: {Style.RESET_ALL}").strip()
                custom_msg = input(f"{Fore.CYAN}Custom message (Enter to use default): {Style.RESET_ALL}").strip()
                
                locker.lock_to_desktop(input_pdf, output_pdf, custom_msg if custom_msg else None)
            
            elif choice == '2':
                # Mobile only
                input_pdf = input(f"{Fore.CYAN}Input PDF: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF: {Style.RESET_ALL}").strip()
                custom_msg = input(f"{Fore.CYAN}Custom message (Enter to use default): {Style.RESET_ALL}").strip()
                
                locker.lock_to_mobile(input_pdf, output_pdf, custom_msg if custom_msg else None)
            
            elif choice == '3':
                # OS specific
                input_pdf = input(f"{Fore.CYAN}Input PDF: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF: {Style.RESET_ALL}").strip()
                
                print(f"\n{Fore.CYAN}Select Operating System:")
                print(f"{Fore.GREEN}1.{Style.RESET_ALL} Windows (WIN)")
                print(f"{Fore.GREEN}2.{Style.RESET_ALL} macOS (MAC)")
                print(f"{Fore.GREEN}3.{Style.RESET_ALL} Linux/Unix (UNIX)")
                
                os_choice = input(f"{Fore.CYAN}Choice: {Style.RESET_ALL}").strip()
                
                os_map = {'1': 'WIN', '2': 'MAC', '3': 'UNIX'}
                allowed_os = os_map.get(os_choice, 'WIN')
                
                locker.lock_to_specific_os(input_pdf, output_pdf, allowed_os)
            
            elif choice == '4':
                # Desktop + password
                input_pdf = input(f"{Fore.CYAN}Input PDF: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF: {Style.RESET_ALL}").strip()
                
                print(f"\n{Fore.YELLOW}Password will be: SecureDesktop2024")
                
                locker.lock_with_password_by_device(input_pdf, output_pdf)
            
            elif choice == '5':
                # Advanced detection
                input_pdf = input(f"{Fore.CYAN}Input PDF: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF: {Style.RESET_ALL}").strip()
                
                locker.advanced_device_check(input_pdf, output_pdf)
            
            elif choice == '6':
                # Custom
                input_pdf = input(f"{Fore.CYAN}Input PDF: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF: {Style.RESET_ALL}").strip()
                
                print(f"\n{Fore.YELLOW}Enter custom JavaScript (type 'END' on new line):")
                js_lines = []
                while True:
                    line = input()
                    if line.strip() == 'END':
                        break
                    js_lines.append(line)
                
                js_code = '\n'.join(js_lines)
                locker._inject_js(input_pdf, output_pdf, js_code, "CUSTOM")
            
            elif choice == '0':
                print(f"\n{Fore.YELLOW}Goodbye!{Style.RESET_ALL}\n")
                sys.exit(0)
            
            else:
                print(f"{Fore.RED}Invalid option!{Style.RESET_ALL}")
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Exiting...{Style.RESET_ALL}\n")
            sys.exit(0)
        except Exception as e:
            print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


if __name__ == "__main__":
    main()
