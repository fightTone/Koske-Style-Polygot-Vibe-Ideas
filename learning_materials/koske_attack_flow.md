# Koske Malware Attack Flow Diagram

## Phase 1: Initial Access
```
[Attacker] → [Scans for Vulnerable Services] → [Finds Misconfigured JupyterLab]
    ↓
[Exploits JupyterLab Instance] → [Gains Command Execution]
    ↓
[Serbian IP: 178.220.112.53] → [Establishes Foothold]
```

## Phase 2: Payload Delivery
```
[Attacker Downloads Two JPEG Files]
    ↓
[File 1: panda_image_1.jpg] ← [Shortened URL] → [File 2: panda_image_2.jpg]
    ↓                                               ↓
[Valid JPEG Header]                          [Valid JPEG Header]
[Panda Image Data]                           [Panda Image Data] 
[JPEG End Marker FFD9]                       [JPEG End Marker FFD9]
[+ Malicious C Code]                         [+ Malicious Shell Script]
```

## Phase 3: Polyglot File Structure
```
JPEG File Structure:
┌─────────────────────┐
│ JPEG Header (FFE0)  │ ← Image viewers read this
│ Image Data          │
│ JPEG End (FFD9)     │ ← Normal parsers stop here
├─────────────────────┤
│ MALICIOUS PAYLOAD   │ ← Hidden executable code
│ - C rootkit code    │
│ - Shell scripts     │ 
│ - Persistence logic │
└─────────────────────┘
```

## Phase 4: Execution & Memory Loading
```
[User/System Opens Image] → [Image Viewer Shows Cute Panda]
    ↓
[Script Interpreter Processes File] → [Reads Beyond JPEG Boundary]
    ↓
[Payload 1: C Code] → [Compiled to .so Rootkit] → [Loaded into Memory]
[Payload 2: Shell Script] → [Executed Directly] → [System Modifications]
```

## Phase 5: Persistence Establishment
```
[Rootkit Installation]
    ↓
[Modify System Files]
    ├── [Cron Jobs Created]
    ├── [Startup Scripts Modified] 
    ├── [Bash Configurations Altered]
    └── [systemd Services Added]
    ↓
[Ensure Reboot Survival] → [Hidden from Detection]
```

## Phase 6: Communication & Mining
```
[C2 Communication Setup]
    ↓
[Primary Connection Attempt] → [GitHub Repository]
    ↓ (if blocked)
[Adaptive Fallback Sequence]:
    ├── [Reset Proxy Settings]
    ├── [Remove iptables Rules]
    ├── [Change DNS Configuration]
    └── [Brute Force Proxy Discovery]
    ↓
[Successful C2 Connection] → [Download Mining Payloads]
    ↓
[System Analysis] → [CPU/GPU Detection] → [Select Optimal Miner]
    ↓
[Deploy Cryptocurrency Miners]
    ├── [Monero Mining]
    ├── [Ravencoin Mining]
    ├── [18+ Other Cryptocurrencies]
    └── [Resource Maximization]
```

## Phase 7: Stealth Operations
```
[Ongoing Operations]
    ├── [Hide Mining Processes]
    ├── [Evade Detection Systems]
    ├── [Monitor System Resources]
    └── [Maintain Persistence]
    ↓
[Profit Generation] → [Cryptocurrency Wallets] → [Attacker Revenue]
```

## Attack Timeline
```
T+0 min:  Initial exploitation of JupyterLab
T+1 min:  JPEG polyglot files downloaded
T+2 min:  Memory execution begins
T+3 min:  Rootkit installation complete
T+5 min:  Persistence mechanisms active
T+10 min: C2 communication established
T+15 min: Mining operations commence
T+∞:      Continuous cryptocurrency generation
```

## Key Technical Indicators
- **File Type**: JPEG polyglots with appended executable code
- **Execution**: Direct memory loading, no disk traces
- **Persistence**: Multiple redundant methods
- **Communication**: Adaptive with automated fallbacks
- **Purpose**: Multi-cryptocurrency mining operations
- **Origin**: AI-generated code with sophisticated logic