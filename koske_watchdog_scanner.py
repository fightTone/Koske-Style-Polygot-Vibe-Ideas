#!/usr/bin/env python3
"""
Koske Watchdog Scanner - Image File Security Monitor
Monitors download folder for new image files and scans for polyglot threats
Educational cybersecurity prevention tool

Author: Security Researcher
Purpose: Demonstrate real-time malware prevention
"""

import os
import sys
import time
import hashlib
import re
import threading
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import magic
import argparse
from datetime import datetime

class ThreatAnalyzer:
    """Analyzes files for Koske-style polyglot threats"""
    
    def __init__(self):
        self.threat_signatures = {
            'shell_shebang': rb'#!/bin/(?:bash|sh|dash|zsh)',
            'python_shebang': rb'#!/usr/bin/env python',
            'perl_shebang': rb'#!/usr/bin/perl',
            'elf_header': rb'\x7fELF',
            'mining_keywords': [
                b'monero', b'ravencoin', b'cryptocurrency', b'mining',
                b'stratum', b'pool', b'hashrate', b'xmrig'
            ],
            'koske_indicators': [
                b'serbian', b'github.com', b'proxy', b'iptables',
                b'systemd', b'crontab', b'persistence'
            ],
            'ai_generated_patterns': [
                b'# This function', b'# Initialize', b'# Main execution',
                b'# Error handling', b'# Configuration'
            ]
        }
    
    def analyze_jpeg_structure(self, file_path):
        """Analyze JPEG file structure for polyglot indicators"""
        results = {
            'is_valid_jpeg': False,
            'has_extra_data': False,
            'extra_data_size': 0,
            'suspicious_content': False,
            'threat_level': 'SAFE'
        }
        
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            
            # Check JPEG header
            if not data.startswith(b'\xff\xd8'):
                results['threat_level'] = 'SUSPICIOUS'
                return results
            
            results['is_valid_jpeg'] = True
            
            # Find JPEG end marker
            eoi_marker = b'\xff\xd9'
            eoi_position = data.find(eoi_marker)
            
            if eoi_position == -1:
                results['threat_level'] = 'SUSPICIOUS'
                return results
            
            # Check for extra data beyond JPEG
            expected_end = eoi_position + 2
            if len(data) > expected_end:
                results['has_extra_data'] = True
                results['extra_data_size'] = len(data) - expected_end
                
                # Analyze the extra data
                extra_data = data[expected_end:]
                threat_score = self.analyze_extra_data(extra_data)
                
                if threat_score > 0:
                    results['suspicious_content'] = True
                    if threat_score >= 3:
                        results['threat_level'] = 'HIGH'
                    elif threat_score >= 2:
                        results['threat_level'] = 'MEDIUM'
                    else:
                        results['threat_level'] = 'LOW'
        
        except Exception as e:
            results['error'] = str(e)
            results['threat_level'] = 'ERROR'
        
        return results
    
    def analyze_extra_data(self, data):
        """Analyze extra data for malicious indicators"""
        threat_score = 0
        
        # Check for executable signatures
        for sig_name, pattern in self.threat_signatures.items():
            if sig_name.endswith('_shebang') or sig_name == 'elf_header':
                if re.search(pattern, data, re.IGNORECASE):
                    threat_score += 3
                    break
        
        # Check for mining-related keywords
        mining_matches = 0
        for keyword in self.threat_signatures['mining_keywords']:
            if keyword in data.lower():
                mining_matches += 1
        
        if mining_matches >= 2:
            threat_score += 2
        elif mining_matches >= 1:
            threat_score += 1
        
        # Check for Koske-specific indicators
        koske_matches = 0
        for indicator in self.threat_signatures['koske_indicators']:
            if indicator in data.lower():
                koske_matches += 1
        
        if koske_matches >= 3:
            threat_score += 3
        elif koske_matches >= 2:
            threat_score += 2
        elif koske_matches >= 1:
            threat_score += 1
        
        # Check for AI-generated code patterns
        ai_matches = 0
        for pattern in self.threat_signatures['ai_generated_patterns']:
            if pattern in data:
                ai_matches += 1
        
        if ai_matches >= 3:
            threat_score += 1
        
        return threat_score
    
    def get_file_hash(self, file_path):
        """Calculate SHA256 hash of file"""
        sha256_hash = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256_hash.update(chunk)
        return sha256_hash.hexdigest()

class KoskeWatchdog(FileSystemEventHandler):
    """File system event handler for monitoring new image files"""
    
    def __init__(self, scan_existing=False):
        self.analyzer = ThreatAnalyzer()
        self.scanned_files = set()
        self.image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'}
        self.scan_existing = scan_existing
        
        print("🛡️  KOSKE WATCHDOG SCANNER INITIALIZED")
        print("="*50)
        print("Monitoring for polyglot image threats...")
        print("Image extensions monitored:", ', '.join(self.image_extensions))
        print("="*50)
    
    def on_created(self, event):
        """Handle new file creation events"""
        if not event.is_directory:
            self.scan_file(event.src_path, "NEW FILE DETECTED")
    
    def on_modified(self, event):
        """Handle file modification events"""
        if not event.is_directory:
            self.scan_file(event.src_path, "FILE MODIFIED")
    
    def scan_file(self, file_path, event_type):
        """Scan a specific file for threats"""
        try:
            # Skip if already scanned
            if file_path in self.scanned_files:
                return
            
            # Check if it's an image file
            file_ext = Path(file_path).suffix.lower()
            if file_ext not in self.image_extensions:
                return
            
            # Add to scanned files
            self.scanned_files.add(file_path)
            
            # Get file info
            file_size = os.path.getsize(file_path)
            file_name = Path(file_path).name
            
            print(f"\n🔍 {event_type}: {file_name}")
            print(f"   📁 Path: {file_path}")
            print(f"   📊 Size: {file_size:,} bytes")
            print(f"   🕐 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Perform threat analysis
            print("   🔬 Analyzing file structure...")
            analysis = self.analyzer.analyze_jpeg_structure(file_path)
            
            # Calculate file hash
            file_hash = self.analyzer.get_file_hash(file_path)
            print(f"   🔑 SHA256: {file_hash[:32]}...")
            
            # Report results
            self.report_analysis(file_path, analysis)
            
        except Exception as e:
            print(f"   ❌ Error scanning {file_path}: {e}")
    
    def report_analysis(self, file_path, analysis):
        """Report the analysis results"""
        threat_level = analysis.get('threat_level', 'UNKNOWN')
        
        print(f"   📋 ANALYSIS RESULTS:")
        print(f"      Valid JPEG: {'✓' if analysis.get('is_valid_jpeg') else '✗'}")
        print(f"      Extra Data: {'✓' if analysis.get('has_extra_data') else '✗'}")
        
        if analysis.get('has_extra_data'):
            print(f"      Extra Size: {analysis.get('extra_data_size', 0)} bytes")
        
        # Threat level with color coding
        threat_colors = {
            'SAFE': '✅',
            'LOW': '🟡',
            'MEDIUM': '🟠', 
            'HIGH': '🔴',
            'ERROR': '❌'
        }
        
        threat_icon = threat_colors.get(threat_level, '❓')
        print(f"      Threat Level: {threat_icon} {threat_level}")
        
        # If threat detected, provide detailed information
        if threat_level in ['LOW', 'MEDIUM', 'HIGH']:
            print(f"   🚨 POLYGLOT THREAT DETECTED!")
            print(f"      File: {Path(file_path).name}")
            print(f"      Threat Level: {threat_level}")
            print(f"      Suspicious Content: {'Yes' if analysis.get('suspicious_content') else 'No'}")
            
            # Recommended actions
            print(f"   🛠️  RECOMMENDED ACTIONS:")
            if threat_level == 'HIGH':
                print(f"      1. 🚫 BLOCK file execution immediately")
                print(f"      2. 🔒 Quarantine file")
                print(f"      3. 🔍 Investigate source")
                print(f"      4. 📧 Alert security team")
            elif threat_level == 'MEDIUM':
                print(f"      1. ⚠️  Prevent file execution")
                print(f"      2. 🔍 Manual analysis required")
                print(f"      3. 📝 Log incident")
            else:  # LOW
                print(f"      1. 👁️  Monitor file behavior")
                print(f"      2. 📝 Log for review")
        
        print("   " + "-"*40)
    
    def scan_existing_files(self, directory):
        """Scan existing files in the directory"""
        if not self.scan_existing:
            return
        
        print(f"\n🔄 Scanning existing files in: {directory}")
        image_files = []
        
        for file_path in Path(directory).glob('*'):
            if file_path.is_file() and file_path.suffix.lower() in self.image_extensions:
                image_files.append(str(file_path))
        
        print(f"Found {len(image_files)} existing image files")
        
        for file_path in image_files:
            self.scan_file(file_path, "EXISTING FILE SCAN")

def main():
    parser = argparse.ArgumentParser(
        description="Koske Watchdog Scanner - Real-time Image Polyglot Threat Detection"
    )
    parser.add_argument("directory", nargs='?', default="./downloads",
                       help="Directory to monitor (default: ./downloads)")
    parser.add_argument("--scan-existing", action="store_true",
                       help="Scan existing files in directory on startup")
    parser.add_argument("--create-test-dir", action="store_true",
                       help="Create test directory if it doesn't exist")
    
    args = parser.parse_args()
    
    # Validate directory
    monitor_dir = Path(args.directory).resolve()
    
    if not monitor_dir.exists():
        if args.create_test_dir:
            monitor_dir.mkdir(parents=True, exist_ok=True)
            print(f"✅ Created directory: {monitor_dir}")
        else:
            print(f"❌ Directory does not exist: {monitor_dir}")
            print("Use --create-test-dir to create it automatically")
            sys.exit(1)
    
    if not monitor_dir.is_dir():
        print(f"❌ Path is not a directory: {monitor_dir}")
        sys.exit(1)
    
    print("🛡️  KOSKE WATCHDOG SCANNER")
    print("="*50)
    print(f"📁 Monitoring directory: {monitor_dir}")
    print(f"🕐 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50)
    
    # Create event handler and observer
    event_handler = KoskeWatchdog(scan_existing=args.scan_existing)
    observer = Observer()
    observer.schedule(event_handler, str(monitor_dir), recursive=False)
    
    # Scan existing files if requested
    event_handler.scan_existing_files(monitor_dir)
    
    # Start monitoring
    observer.start()
    print(f"\n👁️  Watching for new image files...")
    print("Press Ctrl+C to stop monitoring")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n🛑 Stopping watchdog scanner...")
        observer.stop()
    
    observer.join()
    print("✅ Watchdog scanner stopped")

if __name__ == "__main__":
    # Check dependencies
    try:
        import watchdog
        import magic
    except ImportError as e:
        print("❌ Missing dependencies. Install with:")
        print("pip install watchdog python-magic")
        sys.exit(1)
    
    main()
