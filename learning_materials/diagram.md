# Koske Malware: Attack vs Defense Architecture

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           KOSKE MALWARE ECOSYSTEM                               │
│                                                                                 │
│  ┌─────────────────────────┐              ┌─────────────────────────┐          │
│  │    ATTACKER DOMAIN      │              │    DEFENDER DOMAIN      │          │
│  │                         │              │                         │          │
│  │  ┌─────────────────┐    │              │    ┌─────────────────┐  │          │
│  │  │ Command & Control│    │              │    │ Detection Engine│  │          │
│  │  │   (C2 Server)   │    │              │    │                 │  │          │
│  │  └─────────────────┘    │              │    └─────────────────┘  │          │
│  │           │              │              │              │          │          │
│  │           ▼              │              │              ▼          │          │
│  │  ┌─────────────────┐    │              │    ┌─────────────────┐  │          │
│  │  │ Payload Factory │    │              │    │ Response System │  │          │
│  │  └─────────────────┘    │              │    └─────────────────┘  │          │
│  └─────────────────────────┘              └─────────────────────────┘          │
│                                                                                 │
│                    ┌─────────────────────────┐                                 │
│                    │    TARGET SYSTEM        │                                 │
│                    │   (Victim Machine)      │                                 │
│                    └─────────────────────────┘                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Detailed Attack Architecture

### Phase 1: Initial Compromise & Payload Delivery
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              ATTACK INITIATION                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [Attacker Infrastructure]                    [Target Environment]              │
│                                                                                 │
│  ┌─────────────────┐                         ┌─────────────────┐               │
│  │ Serbian C2 Node │                         │ Vulnerable Host │               │
│  │ 178.220.112.53  │                         │ (JupyterLab)    │               │
│  └─────────────────┘                         └─────────────────┘               │
│           │                                           │                         │
│           │ 1. Scan & Exploit                        │                         │
│           └──────────────────────────────────────────►│                         │
│                                                       │                         │
│  ┌─────────────────┐                                 │                         │
│  │ Payload Factory │                                 │                         │
│  │ ┌─────────────┐ │                                 │                         │
│  │ │ JPEG Creator│ │ 2. Generate Polyglots           │                         │
│  │ │ ┌─────────┐ │ │ ────────────────────────────────►│                         │
│  │ │ │Image+C  │ │ │                                 │                         │
│  │ │ │Code     │ │ │                                 │                         │
│  │ │ └─────────┘ │ │                                 │                         │
│  │ │ ┌─────────┐ │ │                                 │                         │
│  │ │ │Image+   │ │ │                                 │                         │
│  │ │ │Script   │ │ │                                 │                         │
│  │ │ └─────────┘ │ │                                 │                         │
│  │ └─────────────┘ │                                 │                         │
│  └─────────────────┘                                 │                         │
│                                                       │                         │
│                     3. Download & Execute             │                         │
│                     ┌─────────────────────────────────┼─────────────────┐       │
│                     │                                 ▼                 │       │
│                     │        ┌─────────────────┐                        │       │
│                     │        │ panda_image_1.jpg│                       │       │
│                     │        │ ┌─────────────┐ │                        │       │
│                     │        │ │JPEG Header  │ │                        │       │
│                     │        │ │Image Data   │ │                        │       │
│                     │        │ │JPEG End FFD9│ │                        │       │
│                     │        │ ├─────────────┤ │                        │       │
│                     │        │ │C Rootkit    │ │                        │       │
│                     │        │ │Code         │ │                        │       │
│                     │        │ └─────────────┘ │                        │       │
│                     │        └─────────────────┘                        │       │
│                     │                                                   │       │
│                     │        ┌─────────────────┐                        │       │
│                     │        │ panda_image_2.jpg│                       │       │
│                     │        │ ┌─────────────┐ │                        │       │
│                     │        │ │JPEG Header  │ │                        │       │
│                     │        │ │Image Data   │ │                        │       │
│                     │        │ │JPEG End FFD9│ │                        │       │
│                     │        │ ├─────────────┤ │                        │       │
│                     │        │ │Shell Script │ │                        │       │
│                     │        │ │Payload      │ │                        │       │
│                     │        │ └─────────────┘ │                        │       │
│                     │        └─────────────────┘                        │       │
│                     └─────────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Phase 2: Execution & Memory Loading Architecture
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           POLYGLOT EXECUTION FLOW                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [User/System Interaction]              [Memory Execution Environment]          │
│                                                                                 │
│  ┌─────────────────┐                   ┌─────────────────────────────────────┐  │
│  │ Image Viewer    │                   │        Process Memory Space        │  │
│  │ ┌─────────────┐ │                   │                                     │  │
│  │ │Shows Panda  │ │                   │  ┌─────────────────────────────┐    │  │
│  │ │Image Only   │ │                   │  │      Code Segment           │    │  │
│  │ └─────────────┘ │                   │  │ ┌─────────────────────────┐ │    │  │
│  └─────────────────┘                   │  │ │   Compiled C Rootkit    │ │    │  │
│           │                             │  │ │   (.so Library)         │ │    │  │
│           │ Reads JPEG portion only     │  │ └─────────────────────────┘ │    │  │
│           ▼                             │  └─────────────────────────────┘    │  │
│  ┌─────────────────┐                   │                                     │  │
│  │ Normal Image    │                   │  ┌─────────────────────────────┐    │  │
│  │ Display         │                   │  │      Execution Stack        │    │  │
│  └─────────────────┘                   │  │ ┌─────────────────────────┐ │    │  │
│                                         │  │ │   Shell Script Code     │ │    │  │
│  ┌─────────────────┐                   │  │ │   (Direct Execution)    │ │    │  │
│  │ Script          │                   │  │ └─────────────────────────┘ │    │  │
│  │ Interpreter     │                   │  └─────────────────────────────┘    │  │
│  │ ┌─────────────┐ │                   │                                     │  │
│  │ │Reads Entire │ │ ──────────────────► │  ┌─────────────────────────────┐    │  │
│  │ │File Beyond  │ │                   │  │      Heap Memory            │    │  │
│  │ │JPEG Boundary│ │                   │  │ ┌─────────────────────────┐ │    │  │
│  │ └─────────────┘ │                   │  │ │   Dynamic Allocations   │ │    │  │
│  └─────────────────┘                   │  │ │   (Mining Processes)    │ │    │  │
│           │                             │  │ └─────────────────────────┘ │    │  │
│           │ Executes hidden payload     │  └─────────────────────────────┘    │  │
│           ▼                             └─────────────────────────────────────┘  │
│  ┌─────────────────┐                                                            │
│  │ Malicious       │                                                            │
│  │ Execution       │                                                            │
│  └─────────────────┘                                                            │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Phase 3: Persistence & Communication Architecture
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        PERSISTENCE & C2 ARCHITECTURE                            │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [System Modification Layer]           [Communication Layer]                    │
│                                                                                 │
│  ┌─────────────────────────────────┐   ┌─────────────────────────────────────┐  │
│  │     Persistence Mechanisms      │   │        C2 Communication            │  │
│  │                                 │   │                                     │  │
│  │  ┌─────────────────────────┐    │   │  ┌─────────────────────────────┐    │  │
│  │  │ Cron Jobs               │    │   │  │ Primary Channel             │    │  │
│  │  │ * * * * * /tmp/persist  │    │   │  │ ┌─────────────────────────┐ │    │  │
│  │  └─────────────────────────┘    │   │  │ │ GitHub Repository       │ │    │  │
│  │                                 │   │  │ │ (Disguised as Code)     │ │    │  │
│  │  ┌─────────────────────────┐    │   │  │ └─────────────────────────┘ │    │  │
│  │  │ Startup Scripts         │    │   │  └─────────────────────────────┘    │  │
│  │  │ ~/.bashrc modifications │    │   │                                     │  │
│  │  └─────────────────────────┘    │   │  ┌─────────────────────────────┐    │  │
│  │                                 │   │  │ Fallback Mechanisms         │    │  │
│  │  ┌─────────────────────────┐    │   │  │ ┌─────────────────────────┐ │    │  │
│  │  │ systemd Services        │    │   │  │ │ Proxy Discovery         │ │    │  │
│  │  │ koske-miner.service     │    │   │  │ │ DNS Manipulation        │ │    │  │
│  │  └─────────────────────────┘    │   │  │ │ iptables Reset          │ │    │  │
│  │                                 │   │  │ └─────────────────────────┘ │    │  │
│  │  ┌─────────────────────────┐    │   │  └─────────────────────────────┘    │  │
│  │  │ Boot Scripts            │    │   │                                     │  │
│  │  │ /etc/init.d/koske       │    │   │  ┌─────────────────────────────┐    │  │
│  │  └─────────────────────────┘    │   │  │ Adaptive Behavior           │    │  │
│  └─────────────────────────────────┘   │  │ ┌─────────────────────────┐ │    │  │
│                                         │  │ │ Connection Testing      │ │    │  │
│                                         │  │ │ Retry Logic             │ │    │  │
│                                         │  │ │ Stealth Mode            │ │    │  │
│                                         │  │ └─────────────────────────┘ │    │  │
│                                         │  └─────────────────────────────┘    │  │
│                                         └─────────────────────────────────────┘  │
│                                                                                 │
│  [Mining Operations Layer]                                                      │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                    Cryptocurrency Mining Infrastructure                 │    │
│  │                                                                         │    │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │  │ Hardware        │  │ Mining Software │  │ Pool Connections│         │    │
│  │  │ Detection       │  │ Selection       │  │                 │         │    │
│  │  │ ┌─────────────┐ │  │ ┌─────────────┐ │  │ ┌─────────────┐ │         │    │
│  │  │ │CPU Cores    │ │  │ │CPU Miners   │ │  │ │Monero Pools │ │         │    │
│  │  │ │GPU Cards    │ │  │ │GPU Miners   │ │  │ │Ravencoin    │ │         │    │
│  │  │ │Memory       │ │  │ │Optimizers   │ │  │ │18+ Others   │ │         │    │
│  │  │ └─────────────┘ │  │ └─────────────┘ │  │ └─────────────┘ │         │    │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘         │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Detailed Defense Architecture

### Phase 1: Prevention Layer Architecture
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           DEFENSE PREVENTION LAYER                              │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [File System Monitoring]              [Network Monitoring]                     │
│                                                                                 │
│  ┌─────────────────────────────────┐   ┌─────────────────────────────────────┐  │
│  │     Kernel-Level Hooks          │   │     Network Traffic Analysis       │  │
│  │                                 │   │                                     │  │
│  │  ┌─────────────────────────┐    │   │  ┌─────────────────────────────┐    │  │
│  │  │ sys_open() Intercept    │    │   │  │ DNS Query Monitoring        │    │  │
│  │  │ sys_openat() Hook       │    │   │  │ GitHub Access Patterns      │    │  │
│  │  │ sys_execve() Monitor    │    │   │  │ Crypto Pool Detection       │    │  │
│  │  └─────────────────────────┘    │   │  └─────────────────────────────┘    │  │
│  │                                 │   │                                     │  │
│  │  ┌─────────────────────────┐    │   │  ┌─────────────────────────────┐    │  │
│  │  │ File Access Control     │    │   │  │ Proxy Discovery Detection   │    │  │
│  │  │ Permission Validation   │    │   │  │ iptables Change Monitor     │    │  │
│  │  │ Execution Prevention    │    │   │  │ Suspicious Connection Block │    │  │
│  │  └─────────────────────────┘    │   │  └─────────────────────────────┘    │  │
│  └─────────────────────────────────┘   └─────────────────────────────────────┘  │
│                    │                                     │                      │
│                    ▼                                     ▼                      │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                        Scanner Pipeline                                │    │
│  │                                                                         │    │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │  │ File Structure  │  │ Content Analysis│  │ Behavioral      │         │    │
│  │  │ Validator       │  │ Engine          │  │ Monitor         │         │    │
│  │  │ ┌─────────────┐ │  │ ┌─────────────┐ │  │ ┌─────────────┐ │         │    │
│  │  │ │JPEG Parser  │ │  │ │Signature    │ │  │ │Process Tree │ │         │    │
│  │  │ │Size Check   │ │  │ │Detection    │ │  │ │Memory Watch │ │         │    │
│  │  │ │Boundary     │ │  │ │ML Classifier│ │  │ │Execution    │ │         │    │
│  │  │ │Validation   │ │  │ │Entropy Calc │ │  │ │Prevention   │ │         │    │
│  │  │ └─────────────┘ │  │ └─────────────┘ │  │ └─────────────┘ │         │    │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘         │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Phase 2: Detection Engine Architecture
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            DETECTION ENGINE CORE                                │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [Input Processing Layer]                                                       │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                        File Analysis Pipeline                          │    │
│  │                                                                         │    │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                 │    │
│  │  │File Input   │───►│JPEG Parser  │───►│Boundary     │                 │    │
│  │  │Validation   │    │& Validator  │    │Detection    │                 │    │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                 │    │
│  │         │                   │                   │                      │    │
│  │         ▼                   ▼                   ▼                      │    │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                 │    │
│  │  │Size Analysis│    │Header Check │    │Extra Data   │                 │    │
│  │  │& Comparison │    │& Structure  │    │Extraction   │                 │    │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                 │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
│                                    │                                            │
│                                    ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                      Threat Analysis Engine                            │    │
│  │                                                                         │    │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │  │ Signature       │  │ Machine Learning│  │ Behavioral      │         │    │
│  │  │ Matching        │  │ Classification  │  │ Analysis        │         │    │
│  │  │ ┌─────────────┐ │  │ ┌─────────────┐ │  │ ┌─────────────┐ │         │    │
│  │  │ │Shell Shebang│ │  │ │Code Pattern │ │  │ │Execution    │ │         │    │
│  │  │ │ELF Headers  │ │  │ │Recognition  │ │  │ │Attempts     │ │         │    │
│  │  │ │Mining Terms │ │  │ │AI Generated │ │  │ │Memory Alloc │ │         │    │
│  │  │ │Koske Markers│ │  │ │Detection    │ │  │ │System Mods  │ │         │    │
│  │  │ └─────────────┘ │  │ └─────────────┘ │  │ └─────────────┘ │         │    │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘         │    │
│  │           │                     │                     │                 │    │
│  │           └─────────────────────┼─────────────────────┘                 │    │
│  │                                 ▼                                       │    │
│  │  ┌─────────────────────────────────────────────────────────────────┐    │    │
│  │  │                    Threat Scoring Matrix                        │    │    │
│  │  │                                                                 │    │    │
│  │  │  Executable Signatures:     +3 points                          │    │    │
│  │  │  Mining Keywords (2+):      +2 points                          │    │    │
│  │  │  Koske Indicators (3+):     +3 points                          │    │    │
│  │  │  AI Code Patterns (3+):     +1 point                           │    │    │
│  │  │  Behavioral Anomalies:      +1-2 points                        │    │    │
│  │  │                                                                 │    │    │
│  │  │  SAFE:    0 points          LOW:     1-2 points                │    │    │
│  │  │  MEDIUM:  3-4 points        HIGH:    5+ points                 │    │    │
│  │  └─────────────────────────────────────────────────────────────────┘    │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Phase 3: Response & Mitigation Architecture
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         RESPONSE & MITIGATION SYSTEM                            │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [Immediate Response Layer]                                                     │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                        Threat Response Pipeline                         │    │
│  │                                                                         │    │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                 │    │
│  │  │Threat       │───►│Risk         │───►│Response     │                 │    │
│  │  │Detection    │    │Assessment   │    │Selection    │                 │    │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                 │    │
│  │         │                   │                   │                      │    │
│  │         ▼                   ▼                   ▼                      │    │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                 │    │
│  │  │Alert        │    │Severity     │    │Action       │                 │    │
│  │  │Generation   │    │Classification│   │Execution    │                 │    │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                 │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
│                                    │                                            │
│                                    ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                      Response Action Matrix                            │    │
│  │                                                                         │    │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │  │ HIGH Threat     │  │ MEDIUM Threat   │  │ LOW Threat      │         │    │
│  │  │ Response        │  │ Response        │  │ Response        │         │    │
│  │  │ ┌─────────────┐ │  │ ┌─────────────┐ │  │ ┌─────────────┐ │         │    │
│  │  │ │Block Execute│ │  │ │Prevent Exec │ │  │ │Monitor File │ │         │    │
│  │  │ │Quarantine   │ │  │ │Manual Review│ │  │ │Log Activity │ │         │    │
│  │  │ │Kill Process │ │  │ │Log Incident │ │  │ │Schedule Scan│ │         │    │
│  │  │ │Alert Team   │ │  │ │Notify Admin │ │  │ │Update Rules │ │         │    │
│  │  │ │Investigate  │ │  │ │Track Source │ │  │ └─────────────┘ │         │    │
│  │  │ └─────────────┘ │  │ └─────────────┘ │  └─────────────────┘         │    │
│  │  └─────────────────┘  └─────────────────┘                              │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
│                                                                                 │
│  [Recovery & Hardening Layer]                                                  │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                      System Recovery Pipeline                          │    │
│  │                                                                         │    │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │  │ Damage          │  │ System          │  │ Prevention      │         │    │
│  │  │ Assessment      │  │ Restoration     │  │ Hardening       │         │    │
│  │  │ ┌─────────────┐ │  │ ┌─────────────┐ │  │ ┌─────────────┐ │         │    │
│  │  │ │File System  │ │  │ │Clean Cron   │ │  │ │Update Rules │ │         │    │
│  │  │ │Process Tree │ │  │ │Restore      │ │  │ │Patch System │ │         │    │
│  │  │ │Network Conn │ │  │ │Scripts      │ │  │ │Train Users  │ │         │    │
│  │  │ │Config Mods  │ │  │ │Reset Network│ │  │ │Improve Scan │ │         │    │
│  │  │ └─────────────┘ │  │ │Remove       │ │  │ └─────────────┘ │         │    │
│  │  └─────────────────┘  │ │Services     │ │  └─────────────────┘         │    │
│  │                       │ └─────────────┘ │                              │    │
│  │                       └─────────────────┘                              │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Educational Tool Integration Architecture

### Demo Creator Integration
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        EDUCATIONAL DEMO CREATOR FLOW                            │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [Input Processing]          [Polyglot Creation]         [Educational Output]   │
│                                                                                 │
│  ┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐    │
│  │ JPEG Image      │────────►│ Payload         │────────►│ Educational     │    │
│  │ Validation      │         │ Appending       │         │ Polyglot        │    │
│  │ ┌─────────────┐ │         │ ┌─────────────┐ │         │ ┌─────────────┐ │    │
│  │ │Check Header │ │         │ │Harmless     │ │         │ │Safe Demo    │ │    │
│  │ │Verify Format│ │         │ │Shell Script │ │         │ │File Created │ │    │
│  │ │Size Analysis│ │         │ │Educational  │ │         │ │Executable   │ │    │
│  │ └─────────────┘ │         │ │Content      │ │         │ │Permissions  │ │    │
│  └─────────────────┘         │ └─────────────┘ │         │ └─────────────┘ │    │
│                               └─────────────────┘         └─────────────────┘    │
│                                        │                           │            │
│                                        ▼                           ▼            │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                    Educational Demonstration Layer                     │    │
│  │                                                                         │    │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │    │
│  │  │ Execution Demo  │  │ Detection Demo  │  │ Analysis Demo   │         │    │
│  │  │ ┌─────────────┐ │  │ ┌─────────────┐ │  │ ┌─────────────┐ │         │    │
│  │  │ │Show Image   │ │  │ │Size Check   │ │  │ │File Hash    │ │         │    │
│  │  │ │vs Script    │ │  │ │Extra Data   │ │  │ │Threat Score │ │         │    │
│  │  │ │Behavior     │ │  │ │Detection    │ │  │ │Learning     │ │         │    │
│  │  │ └─────────────┘ │  │ └─────────────┘ │  │ │Points       │ │         │    │
│  │  └─────────────────┘  └─────────────────┘  │ └─────────────┘ │         │    │
│  │                                            └─────────────────┘         │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Watchdog Scanner Integration
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        WATCHDOG SCANNER ARCHITECTURE                            │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  [File System Monitoring]    [Real-time Analysis]      [Educational Response]   │
│                                                                                 │
│  ┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐    │
│  │ Directory       │────────►│ Threat Analysis │────────►│ Learning        │    │
│  │ Watcher         │         │ Engine          │         │ Demonstration   │    │
│  │ ┌─────────────┐ │         │ ┌─────────────┐ │         │ ┌─────────────┐ │    │
│  │ │File Events  │ │         │ │Structure    │ │         │ │Threat Level │ │    │
│  │ │New/Modified │ │         │ │Analysis     │ │         │ │Explanation  │ │    │
│  │ │Image Filter │ │         │ │Content Scan │ │         │ │Response     │ │    │
│  │ └─────────────┘ │         │ │Scoring      │ │         │ │Actions      │ │    │
│  └─────────────────┘         │ └─────────────┘ │         │ └─────────────┘ │    │
│           │                  └─────────────────┘         └─────────────────┘    │
│           ▼                           │                           │            │
│  ┌─────────────────┐                 ▼                           ▼            │
│  │ Event Queue     │         ┌─────────────────┐         ┌─────────────────┐    │
│  │ Processing      │         │ Detection       │         │ Educational     │    │
│  │ ┌─────────────┐ │         │ Results         │         │ Output          │    │
│  │ │Batch Scan   │ │         │ ┌─────────────┐ │         │ ┌─────────────┐ │    │
│  │ │Existing     │ │         │ │Safe Files   │ │         │ │Color-Coded  │ │    │
│  │ │Files        │ │         │ │Suspicious   │ │         │ │Alerts       │ │    │
│  │ └─────────────┘ │         │ │Threats      │ │         │ │Detailed     │ │    │
│  └─────────────────┘         │ │Errors       │ │         │ │Analysis     │ │    │
│                               │ └─────────────┘ │         │ │Recommended  │ │    │
│                               └─────────────────┘         │ │Actions      │ │    │
│                                                           │ └─────────────┘ │    │
│                                                           └─────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Attack vs Defense Timeline Comparison

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           TIMELINE COMPARISON                                   │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Time    │ ATTACKER ACTIONS              │ DEFENDER RESPONSES                   │
│  ────────┼───────────────────────────────┼──────────────────────────────────────│
│  T+0 min │ Exploit JupyterLab            │ Network monitoring detects anomaly   │
│  T+1 min │ Download polyglot JPEGs       │ File system watcher triggers scan    │
│  T+2 min │ Execute hidden payloads       │ Polyglot detection engine activates  │
│  T+3 min │ Install rootkit components    │ Behavioral monitor flags execution   │
│  T+4 min │ Establish persistence         │ System modification alerts generated │
│  T+5 min │ Modify system configurations  │ Configuration change detection       │
│  T+10min │ Attempt C2 communication      │ Network traffic analysis blocks C2   │
│  T+15min │ Deploy mining operations      │ Process monitoring detects miners    │
│  T+20min │ Adaptive evasion attempts     │ ML classifier identifies patterns    │
│  T+∞     │ Continuous revenue generation │ Continuous monitoring & prevention   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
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