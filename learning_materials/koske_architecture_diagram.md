# Koske Malware: Attack vs Defense Architecture

## System Architecture Overview

```mermaid
graph TB
    C2[Command & Control<br/>Serbian C2 Server]
    PF[Payload Factory<br/>JPEG + Code Generator]
    DE[Detection Engine<br/>Polyglot Scanner]
    RS[Response System<br/>Threat Mitigation]
    VM[Victim Machine<br/>JupyterLab Host]
    
    C2 --> PF
    DE --> RS
    PF -.->|Attack| VM
    VM -.->|Monitor| DE
```

## Attack Architecture Flow

### Phase 1: Initial Compromise & Payload Delivery

```mermaid
graph TB
    SC2[Serbian C2 Node<br/>178.220.112.53]
    PF[Payload Factory]
    JC[JPEG Creator]
    VH[Vulnerable Host<br/>JupyterLab]
    P1[panda_image_1.jpg<br/>JPEG + C Rootkit]
    P2[panda_image_2.jpg<br/>JPEG + Shell Script]
    
    SC2 -.->|Scan & Exploit| VH
    SC2 --> PF
    PF --> JC
    JC -->|Generate| P1
    JC -->|Generate| P2
    P1 -.->|Download| VH
    P2 -.->|Execute| VH
```

### Phase 2: Polyglot File Structure

```mermaid
graph TB
    IV[Image Viewer]
    JH[JPEG Header FFE0]
    ID[Image Data]
    JE[JPEG End FFD9]
    STOP[Normal Image Display]
    
    SI[Script Interpreter]
    JH2[JPEG Header FFE0]
    ID2[Image Data]
    JE2[JPEG End FFD9]
    MP[Malicious Payload]
    EXEC[Code Execution]
    
    IV --> JH
    JH --> ID
    ID --> JE
    JE -.->|Stops Reading| STOP
    
    SI --> JH2
    JH2 --> ID2
    ID2 --> JE2
    JE2 --> MP
    MP --> EXEC
```

### Phase 3: Execution & Memory Loading

```mermaid
graph TB
    subgraph UI["User Interaction"]
        USER["User Opens File"]
        IMGV["Image Viewer Shows Panda"]
        SHELL["Shell Executes Hidden Code"]
    end
    
    subgraph MS["Memory Space"]
        CS["Code Segment<br/>Compiled C Rootkit"]
        ES["Execution Stack<br/>Shell Script Code"]
        HM["Heap Memory<br/>Mining Processes"]
    end
    
    USER --> IMGV
    USER --> SHELL
    SHELL --> CS
    SHELL --> ES
    SHELL --> HM
```

### Phase 4: Persistence & Communication

```mermaid
graph TB
    subgraph PL["PERSISTENCE LAYER"]
        CRON["Cron Jobs<br/>* * * * * /tmp/persist"]
        BASH["Startup Scripts<br/>~/.bashrc mods"]
        SYSTEMD["systemd Services<br/>koske-miner.service"]
        BOOT["Boot Scripts<br/>/etc/init.d/koske"]
    end
    
    subgraph C2C["C2 COMMUNICATION"]
        PRIMARY["Primary Channel<br/>GitHub Repository"]
        PROXY["Proxy Discovery"]
        DNS["DNS Manipulation"]
        IPTABLES["iptables Reset"]
        
        PRIMARY --> PROXY
        PROXY --> DNS
        DNS --> IPTABLES
    end
    
    subgraph MO["MINING OPERATIONS"]
        HW["Hardware Detection<br/>CPU/GPU Analysis"]
        SW["Mining Software<br/>Selection & Deploy"]
        POOLS["Pool Connections<br/>Monero, Ravencoin, 18+ Others"]
        
        HW --> SW
        SW --> POOLS
    end
    
    C2COMM["C2 Communication Hub"]
    
    CRON --> C2COMM
    BASH --> C2COMM
    SYSTEMD --> C2COMM
    BOOT --> C2COMM
    C2COMM --> PRIMARY
    C2COMM --> HW
```

## Defense Architecture Flow

### Phase 1: Prevention Layer

```mermaid
graph TB
    subgraph FSM["File System Monitoring"]
        KH["Kernel-Level Hooks<br/>sys_open, sys_execve"]
        FAC["File Access Control<br/>Permission Validation"]
        EP["Execution Prevention"]
    end
    
    subgraph NM["Network Monitoring"]
        DNS_MON["DNS Query Monitor"]
        GITHUB_MON["GitHub Access Patterns"]
        CRYPTO_MON["Crypto Pool Detection"]
        PROXY_MON["Proxy Discovery Detection"]
    end
    
    subgraph SP["Scanner Pipeline"]
        FSV["File Structure Validator"]
        CAE["Content Analysis Engine"]
        BM["Behavioral Monitor"]
    end
    
    KH --> FSV
    FAC --> CAE
    EP --> BM
    DNS_MON --> BM
    GITHUB_MON --> BM
    CRYPTO_MON --> BM
    PROXY_MON --> BM
```

### Phase 2: Detection Engine

```mermaid
graph TB
    subgraph IP["Input Processing"]
        FIV["File Input Validation"]
        JP["JPEG Parser & Validator"]
        BD["Boundary Detection"]
        
        FIV --> JP
        JP --> BD
    end
    
    subgraph AP["Analysis Pipeline"]
        SA["Size Analysis"]
        HC["Header Check"]
        EDE["Extra Data Extraction"]
        
        BD --> SA
        BD --> HC
        BD --> EDE
    end
    
    subgraph TA["Threat Analysis"]
        SM["Signature Matching<br/>Shell, ELF, Mining"]
        ML["Machine Learning<br/>Pattern Recognition"]
        BA["Behavioral Analysis<br/>Execution Attempts"]
        
        EDE --> SM
        EDE --> ML
        EDE --> BA
    end
    
    subgraph SM_MATRIX["Scoring Matrix"]
        SCORE["Threat Score Calculator<br/>SAFE: 0pts, LOW: 1-2pts<br/>MEDIUM: 3-4pts, HIGH: 5+pts"]
        
        SM --> SCORE
        ML --> SCORE
        BA --> SCORE
    end
```

### Phase 3: Response & Mitigation

```mermaid
graph TB
    subgraph IR["Immediate Response"]
        TD["Threat Detection"]
        RA["Risk Assessment"]
        RS["Response Selection"]
        
        TD --> RA
        RA --> RS
    end
    
    subgraph RA_ACTIONS["Response Actions"]
        HIGH_RESP["HIGH Threat Response<br/>Block, Quarantine, Kill, Alert"]
        MED_RESP["MEDIUM Threat Response<br/>Prevent, Review, Log, Notify"]
        LOW_RESP["LOW Threat Response<br/>Monitor, Log, Schedule Scan"]
        
        RS --> HIGH_RESP
        RS --> MED_RESP
        RS --> LOW_RESP
    end
    
    subgraph RP["Recovery Pipeline"]
        DA["Damage Assessment<br/>File System, Processes"]
        SR["System Restoration<br/>Clean, Restore, Reset"]
        PH["Prevention Hardening<br/>Update Rules, Patch"]
        
        HIGH_RESP --> DA
        DA --> SR
        SR --> PH
    end
```

## Educational Tool Integration

### Demo Creator Architecture

```mermaid
graph TB
    subgraph DCF["DEMO CREATOR FLOW"]
        INPUT["JPEG Image Input"]
        VALIDATE["File Validation<br/>Header, Format, Size"]
        APPEND["Payload Appending<br/>Harmless Educational Script"]
        OUTPUT["Educational Polyglot<br/>Safe Demo File"]
        
        INPUT --> VALIDATE
        VALIDATE --> APPEND
        APPEND --> OUTPUT
    end
    
    subgraph EF["Educational Features"]
        DEMO["Execution Demo<br/>Image vs Script Behavior"]
        DETECT["Detection Demo<br/>Size Check, Extra Data"]
        ANALYSIS["Analysis Demo<br/>Hash, Threat Score"]
        
        OUTPUT --> DEMO
        OUTPUT --> DETECT
        OUTPUT --> ANALYSIS
    end
```

### Watchdog Scanner Architecture

```mermaid
graph TB
    subgraph FSM_WS["File System Monitoring"]
        DW["Directory Watcher<br/>File Events Monitor"]
        IF["Image Filter<br/>.jpg, .png, .gif, etc"]
        EQ["Event Queue<br/>Processing Pipeline"]
        
        DW --> IF
        IF --> EQ
    end
    
    subgraph RTA["Real-time Analysis"]
        TAE["Threat Analysis Engine<br/>Structure + Content Scan"]
        TS["Threat Scoring<br/>SAFE/LOW/MEDIUM/HIGH"]
        RES["Results Processing<br/>Color-coded Alerts"]
        
        EQ --> TAE
        TAE --> TS
        TS --> RES
    end
    
    subgraph EO["Educational Output"]
        ALERTS["Detailed Alerts<br/>Threat Explanations"]
        ACTIONS["Recommended Actions<br/>Response Procedures"]
        LEARNING["Learning Points<br/>Detection Techniques"]
        
        RES --> ALERTS
        RES --> ACTIONS
        RES --> LEARNING
    end
```

## Attack vs Defense Timeline

```mermaid
gantt
    title Attack vs Defense Timeline
    dateFormat X
    axisFormat %M min
    
    section Attacker Actions
    Exploit JupyterLab        :0, 1
    Download Polyglots        :1, 2
    Execute Payloads          :2, 3
    Install Rootkit           :3, 4
    Establish Persistence     :4, 5
    Modify Configurations     :5, 10
    Attempt C2 Communication  :10, 15
    Deploy Mining Operations  :15, 20
    Adaptive Evasion          :20, 25
    
    section Defender Response
    Network Anomaly Detection :0, 2
    File System Alert         :1, 3
    Polyglot Detection        :2, 4
    Behavioral Flag           :3, 5
    Config Change Alert       :4, 6
    Traffic Analysis Block    :10, 12
    Process Monitor Detection :15, 17
    ML Pattern Recognition    :20, 22
```

## Key Architectural Insights

### Attack Sophistication Points
1. **Multi-stage Execution**: Separates image viewing from code execution
2. **Memory-only Operations**: Minimal disk footprint for stealth
3. **Adaptive Communication**: Multiple fallback mechanisms
4. **Persistence Redundancy**: Multiple survival mechanisms
5. **AI-generated Code**: Sophisticated, modular implementation

### Defense Critical Points
1. **File Boundary Validation**: Core detection mechanism
2. **Real-time Monitoring**: Immediate threat response
3. **Behavioral Analysis**: Catches execution attempts
4. **Network Traffic Control**: Prevents C2 communication
5. **System Integrity Protection**: Blocks persistence mechanisms

### Educational Value
1. **Demonstrates real-world attack techniques**
2. **Shows defense-in-depth strategies**
3. **Provides hands-on learning experience**
4. **Illustrates detection and response procedures**
5. **Builds cybersecurity awareness and skills**