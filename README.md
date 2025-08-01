# Koske Malware Educational Tools

A comprehensive educational toolkit for understanding and defending against Koske-style polyglot malware attacks. These tools are designed for cybersecurity education, training, and awareness in controlled environments.

## ⚠️ Important Disclaimer

**FOR EDUCATIONAL PURPOSES ONLY**
- These tools are designed for cybersecurity education and training
- Use only in controlled, isolated environments
- Not intended for production systems
- Always delete demo files after educational sessions

## 🎯 Purpose

The Koske malware represents a sophisticated attack technique that uses polyglot files (JPEG images with hidden executable code) to bypass security measures. This toolkit helps security professionals and students understand:

- How polyglot attacks work
- Detection techniques for hidden payloads
- Real-time monitoring and prevention strategies
- Incident response procedures

## 📦 Tools Overview

### 1. Koske Demo Creator (`koske_demo_creator.py`)
Creates harmless educational demonstrations of polyglot file techniques used by Koske malware.

### 2. Koske Watchdog Scanner (`koske_watchdog_scanner.py`)
Real-time monitoring tool that scans image files for polyglot threats and suspicious content.

## 🚀 Installation

### Prerequisites

```bash
# Python 3.7 or higher required
python --version

# Install required dependencies
pip install watchdog python-magic
```

### System Requirements

- **Operating System**: Windows, Linux, or macOS
- **Python**: 3.7+
- **Memory**: 512MB RAM minimum
- **Storage**: 100MB free space

### Dependency Installation

```bash
# Install all required packages
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install manually:
```bash
pip install watchdog python-magic pathlib argparse
```

## 📖 Usage Guide

### Tool 1: Koske Demo Creator

#### Basic Usage
```bash
# Create a polyglot demo from a JPEG image
python koske_demo_creator.py input_image.jpg

# Specify custom output filename
python koske_demo_creator.py input_image.jpg -o my_demo.jpg

# Show execution demonstration
python koske_demo_creator.py input_image.jpg --demo

# Show detection points
python koske_demo_creator.py input_image.jpg --detect
```

#### Command Line Options
- `image_path`: Path to input JPEG image (required)
- `-o, --output`: Output polyglot file path (default: koske_demo.jpg)
- `--demo`: Show execution demonstration
- `--detect`: Show detection points and analysis

#### Example Session
```bash
# Create demo file
python koske_demo_creator.py sample.jpg -o educational_demo.jpg --demo --detect

# Expected output:
# ✓ Valid JPEG image confirmed
# ✓ Original image size: 45,231 bytes
# ✓ Polyglot demo created: educational_demo.jpg
# ✓ Total file size: 47,892 bytes
# ✓ Appended payload size: 2,661 bytes
```

### Tool 2: Koske Watchdog Scanner

#### Basic Usage
```bash
# Monitor current directory's downloads folder
python koske_watchdog_scanner.py

# Monitor specific directory
python koske_watchdog_scanner.py /path/to/monitor

# Scan existing files on startup
python koske_watchdog_scanner.py --scan-existing

# Create test directory if it doesn't exist
python koske_watchdog_scanner.py ./test_downloads --create-test-dir
```

#### Command Line Options
- `directory`: Directory to monitor (default: ./downloads)
- `--scan-existing`: Scan existing files in directory on startup
- `--create-test-dir`: Create test directory if it doesn't exist

#### Example Session
```bash
# Start monitoring with existing file scan
python koske_watchdog_scanner.py ./downloads --scan-existing --create-test-dir

# Expected output:
# 🛡️  KOSKE WATCHDOG SCANNER INITIALIZED
# ================================================
# Monitoring for polyglot image threats...
# Image extensions monitored: .jpg, .jpeg, .png, .gif, .bmp, .tiff
# ================================================
# 👁️  Watching for new image files...
# Press Ctrl+C to stop monitoring
```

## 🔍 What to Expect During Execution

### Demo Creator Execution

1. **File Validation Phase**
   - Validates input JPEG file structure
   - Confirms file integrity and format
   - Reports original file size

2. **Polyglot Creation Phase**
   - Appends harmless educational payload
   - Creates executable permissions (demonstrates threat)
   - Reports final file size and payload size

3. **Educational Demonstration**
   - Shows how file appears as normal image
   - Explains execution behavior differences
   - Highlights detection opportunities

4. **Detection Analysis**
   - Performs file size analysis
   - Identifies suspicious content patterns
   - Shows executable permission detection

### Watchdog Scanner Execution

1. **Initialization Phase**
   ```
   🛡️  KOSKE WATCHDOG SCANNER INITIALIZED
   📁 Monitoring directory: /path/to/downloads
   🕐 Started at: 2024-01-15 14:30:25
   ```

2. **File Detection Phase**
   ```
   🔍 NEW FILE DETECTED: suspicious_image.jpg
      📁 Path: /downloads/suspicious_image.jpg
      📊 Size: 47,892 bytes
      🕐 Time: 2024-01-15 14:31:10
   ```

3. **Analysis Phase**
   ```
   🔬 Analyzing file structure...
   🔑 SHA256: a1b2c3d4e5f6789012345678901234567890...
   📋 ANALYSIS RESULTS:
      Valid JPEG: ✓
      Extra Data: ✓
      Extra Size: 2,661 bytes
      Threat Level: 🔴 HIGH
   ```

4. **Threat Response Phase**
   ```
   🚨 POLYGLOT THREAT DETECTED!
   🛠️  RECOMMENDED ACTIONS:
      1. 🚫 BLOCK file execution immediately
      2. 🔒 Quarantine file
      3. 🔍 Investigate source
      4. 📧 Alert security team
   ```

## 🎓 Educational Scenarios

### Scenario 1: Basic Polyglot Understanding
1. Create a demo polyglot file
2. Observe how it appears as a normal image
3. Analyze the file structure differences
4. Understand detection techniques

### Scenario 2: Real-time Threat Detection
1. Start the watchdog scanner
2. Download or copy image files to monitored directory
3. Observe real-time analysis and threat scoring
4. Practice incident response procedures

### Scenario 3: Advanced Threat Analysis
1. Create multiple demo files with different payloads
2. Compare threat detection scores
3. Analyze false positive scenarios
4. Develop custom detection rules

## 🔧 Troubleshooting

### Common Issues

#### "Module not found" errors
```bash
# Install missing dependencies
pip install watchdog python-magic

# On Ubuntu/Debian, you might need:
sudo apt-get install libmagic1
```

#### Permission errors
```bash
# Ensure proper file permissions
chmod +x koske_demo_creator.py
chmod +x koske_watchdog_scanner.py
```

#### Directory not found
```bash
# Create monitoring directory
mkdir -p ./downloads

# Or use the --create-test-dir flag
python koske_watchdog_scanner.py ./downloads --create-test-dir
```

### Performance Considerations

- **File Size**: Large images may take longer to analyze
- **Directory Size**: Monitoring directories with many files may impact performance
- **System Resources**: Scanner uses minimal CPU but monitors file system events

## 📊 Understanding Threat Levels

### Threat Level Indicators

- **🟢 SAFE**: Normal image file, no suspicious content
- **🟡 LOW**: Minor anomalies detected, monitoring recommended
- **🟠 MEDIUM**: Suspicious patterns found, manual analysis required
- **🔴 HIGH**: Clear polyglot threat detected, immediate action required
- **❌ ERROR**: Analysis failed, file may be corrupted

### Detection Criteria

1. **File Structure Analysis**
   - JPEG header validation
   - End-of-image marker detection
   - Extra data beyond image boundaries

2. **Content Analysis**
   - Executable code signatures
   - Shell script patterns
   - Mining-related keywords
   - AI-generated code patterns

3. **Behavioral Analysis**
   - Executable permissions on image files
   - Suspicious file access patterns
   - System modification attempts

## 🛡️ Security Best Practices

### During Educational Sessions

1. **Isolated Environment**: Use virtual machines or isolated networks
2. **File Cleanup**: Delete all demo files after sessions
3. **Access Control**: Limit tool access to authorized personnel
4. **Monitoring**: Log all tool usage for audit purposes

### Production Considerations

1. **Never run demo files in production environments**
2. **Implement proper file scanning in production systems**
3. **Regular security awareness training**
4. **Incident response plan development**

## 📚 Learning Resources

### Included Materials
- `learning_materials/koske_attack_flow.md`: Detailed attack methodology
- `learning_materials/koske_prevention_strategy.md`: Defense strategies
- `learning_materials/koske_architecture_diagram.md`: **Complete system architecture showing attacker vs defender perspectives**

### Architecture Overview
The architectural design document provides comprehensive diagrams showing:
- **Attack Architecture**: How Koske malware operates from initial compromise to cryptocurrency mining
- **Defense Architecture**: Multi-layered prevention, detection, and response systems
- **Educational Tool Integration**: How our demo tools fit into the learning framework
- **Timeline Comparisons**: Attack vs defense response timelines

### Additional Reading
- MITRE ATT&CK Framework: Polyglot File Techniques
- NIST Cybersecurity Framework
- OWASP Security Testing Guide

## 🤝 Contributing

This is an educational toolkit. If you have suggestions for improvements or additional educational scenarios, please contribute responsibly and ensure all additions maintain the educational focus.

## 📄 License

Educational use only. Not for commercial distribution or malicious purposes.

## 🆘 Support

For educational support or questions about cybersecurity training scenarios, consult with your cybersecurity instructor or training coordinator.

---

**Remember**: These tools are designed to educate about threats, not create them. Always use responsibly in controlled environments.