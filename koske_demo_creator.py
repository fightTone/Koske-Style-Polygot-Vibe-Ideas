#!/usr/bin/env python3
"""
Koske Attack Demo Creator - Educational Purpose Only
Creates a harmless demonstration of polyglot file technique used by Koske malware
For cybersecurity education and awareness training

WARNING: This is for educational demonstration only in controlled environments
"""

import os
import sys
import argparse
from pathlib import Path

class KoskeDemoCreator:
    def __init__(self):
        self.demo_payload = '''#!/bin/bash
# EDUCATIONAL DEMO - Harmless simulation of Koske behavior
# This script demonstrates the technique without actual malicious activity

echo "=== KOSKE MALWARE SIMULATION (EDUCATIONAL) ==="
echo "Timestamp: $(date)"
echo "Executed from: $0"
echo ""
echo "PHASE 1: Initial Execution"
echo "✓ Polyglot file successfully executed"
echo "✓ Script interpreter processed image file"
echo ""

echo "PHASE 2: System Information Gathering"
echo "Target OS: $(uname -s)"
echo "Architecture: $(uname -m)"
echo "User: $(whoami)"
echo "Home Directory: $HOME"
echo ""

echo "PHASE 3: Persistence Simulation (READ-ONLY DEMO)"
echo "Would create cron job: * * * * * /tmp/demo_persistence.sh"
echo "Would modify: ~/.bashrc (DEMO - NOT ACTUALLY MODIFIED)"
echo "Would create systemd service: koske-demo.service"
echo ""

echo "PHASE 4: C2 Communication Simulation"
echo "Would connect to: github.com/malicious-repo (DEMO ONLY)"
echo "Checking network connectivity..."
if ping -c 1 8.8.8.8 &> /dev/null; then
    echo "✓ Network connection available"
else
    echo "✗ Network connection unavailable"
fi
echo ""

echo "PHASE 5: Mining Simulation"
echo "Detecting hardware capabilities..."
if command -v nvidia-smi &> /dev/null; then
    echo "✓ GPU detected: Would deploy GPU miner"
else
    echo "✓ CPU only: Would deploy CPU miner"
fi
echo "Target cryptocurrencies: Monero, Ravencoin, Zano"
echo ""

echo "PHASE 6: Adaptive Behavior Simulation"
echo "Simulating C2 connectivity checks..."
for i in {1..3}; do
    echo "Attempt $i: Testing GitHub connectivity..."
    sleep 1
done
echo "✓ C2 connection established (simulated)"
echo ""

echo "=== DEMO COMPLETE ==="
echo "This was a harmless educational demonstration"
echo "In a real attack, this would:"
echo "- Install actual rootkits"
echo "- Modify system files"
echo "- Download cryptocurrency miners"
echo "- Establish persistent backdoors"
echo "- Generate revenue for attackers"
echo ""
echo "DEFENSE: This should have been blocked by proper scanning!"
'''

    def create_polyglot_demo(self, image_path, output_path):
        """Create a polyglot demo file that combines image and script"""
        
        print(f"🔧 Creating Koske demo polyglot from: {image_path}")
        
        # Validate input image
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image file not found: {image_path}")
        
        # Read the original image
        with open(image_path, 'rb') as img_file:
            image_data = img_file.read()
        
        # Validate it's a JPEG
        if not image_data.startswith(b'\xff\xd8'):
            raise ValueError("Input file is not a valid JPEG image")
        
        # Find JPEG end marker
        eoi_marker = b'\xff\xd9'
        if eoi_marker not in image_data:
            raise ValueError("Invalid JPEG - no end marker found")
        
        print("✓ Valid JPEG image confirmed")
        print(f"✓ Original image size: {len(image_data)} bytes")
        
        # Create the polyglot by appending our demo payload
        payload_bytes = self.demo_payload.encode('utf-8')
        polyglot_data = image_data + b'\n' + payload_bytes
        
        # Write the polyglot file
        with open(output_path, 'wb') as output_file:
            output_file.write(polyglot_data)
        
        # Make it executable (demonstrates the threat)
        os.chmod(output_path, 0o755)
        
        print(f"✓ Polyglot demo created: {output_path}")
        print(f"✓ Total file size: {len(polyglot_data)} bytes")
        print(f"✓ Appended payload size: {len(payload_bytes)} bytes")
        
        return output_path

    def demonstrate_execution(self, polyglot_path):
        """Show how the polyglot behaves differently with different interpreters"""
        
        print("\n" + "="*60)
        print("DEMONSTRATION: Polyglot File Behavior")
        print("="*60)
        
        print("\n1️⃣ VIEWING AS IMAGE:")
        print("   When opened with an image viewer, this shows a normal image")
        print("   Try: xdg-open " + polyglot_path)
        print("   Result: User sees innocent image content")
        
        print("\n2️⃣ EXECUTING AS SCRIPT:")
        print("   When executed by shell, hidden payload runs")
        print("   Command that would be dangerous: bash " + polyglot_path)
        print("   ⚠️  DO NOT RUN THIS COMMAND IN PRODUCTION!")
        
        return True

    def show_detection_points(self, polyglot_path):
        """Demonstrate how this attack can be detected"""
        
        print("\n" + "="*60)
        print("DETECTION DEMONSTRATION")
        print("="*60)
        
        # File size analysis
        file_size = os.path.getsize(polyglot_path)
        
        with open(polyglot_path, 'rb') as f:
            data = f.read()
        
        # Find JPEG end
        eoi_pos = data.find(b'\xff\xd9')
        if eoi_pos != -1:
            expected_size = eoi_pos + 2
            extra_data_size = file_size - expected_size
            
            print(f"\n🔍 FILE ANALYSIS:")
            print(f"   Total file size: {file_size} bytes")
            print(f"   JPEG data ends at: {expected_size} bytes")
            print(f"   Extra data size: {extra_data_size} bytes")
            
            if extra_data_size > 0:
                print(f"   🚨 THREAT DETECTED: {extra_data_size} bytes of suspicious data!")
                
                # Show the extra data
                extra_data = data[expected_size:expected_size + 100]  # First 100 bytes
                print(f"   Preview of extra data: {extra_data[:50]}...")
        
        print(f"\n🔍 EXECUTABLE DETECTION:")
        if os.access(polyglot_path, os.X_OK):
            print("   🚨 File has execute permissions!")
        
        print(f"\n🔍 CONTENT ANALYSIS:")
        with open(polyglot_path, 'rb') as f:
            content = f.read()
            if b'#!/bin/bash' in content:
                print("   🚨 Shell script shebang detected!")
            if b'echo' in content:
                print("   🚨 Shell commands detected!")

def main():
    parser = argparse.ArgumentParser(
        description="Koske Malware Educational Demo Creator",
        epilog="This tool creates harmless demonstrations for cybersecurity education"
    )
    parser.add_argument("image_path", help="Path to input JPEG image")
    parser.add_argument("-o", "--output", default="koske_demo.jpg", 
                       help="Output polyglot file path (default: koske_demo.jpg)")
    parser.add_argument("--demo", action="store_true", 
                       help="Show execution demonstration")
    parser.add_argument("--detect", action="store_true", 
                       help="Show detection points")
    
    args = parser.parse_args()
    
    print("🎓 KOSKE MALWARE EDUCATIONAL DEMONSTRATION")
    print("="*50)
    print("PURPOSE: Cybersecurity awareness and education")
    print("WARNING: For controlled educational environments only!")
    print("="*50)
    
    try:
        creator = KoskeDemoCreator()
        
        # Create the demo polyglot
        output_path = creator.create_polyglot_demo(args.image_path, args.output)
        
        if args.demo:
            creator.demonstrate_execution(output_path)
        
        if args.detect:
            creator.show_detection_points(output_path)
        
        print(f"\n✅ Educational demo created successfully!")
        print(f"📁 Demo file: {output_path}")
        print(f"\n📚 TEACHING POINTS:")
        print("   1. Images can contain hidden executable code")
        print("   2. File size analysis can detect polyglots")
        print("   3. Proper scanning prevents execution")
        print("   4. User education is critical for prevention")
        print("\n⚠️  Remember: Delete demo file after class!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
