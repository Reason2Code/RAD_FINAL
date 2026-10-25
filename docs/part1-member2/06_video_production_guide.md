# Section 2.6: Member 2 Video Assembly and Production Checklist

**Author**: Member 2 (Fulfillment Operations Lead / Video Production Lead)  
**Deliverable**: `TeamXX_Proposal_for_SaigonBite.mp4`  
**Max Duration**: **Under 10 Minutes** (Strict Rubric Penalty if Exceeded)  
**Distribution**:  
* Member 1 (Scope, Vision & Actors): ~3.0 – 3.2 minutes  
* Member 2 (SDLC, Roadmap, Iteration 1 Plan, Risks): ~3.0 – 3.2 minutes  
* Member 3 (Business Process Diagram, Packaging & Wrap-Up): ~3.0 – 3.2 minutes  
* Buffer / Transitions: ~0.4 minutes (Total Target: ~9:30 – 9:50)  

---

### 1. Video Timeline Architecture (Mermaid Model)

```mermaid
flowchart LR
    classDef title fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#fff;
    classDef m1 fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#fff;
    classDef m2 fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#fff;
    classDef m3 fill:#701a75,stroke:#f472b6,stroke-width:2px,color:#fff;
    classDef outro fill:#0f172a,stroke:#f59e0b,stroke-width:2px,color:#fff;

    T1["Title Card (8s)<br>SaigonBite OFDH<br>Team Roster & Roles"]:::title --> S1["Segment 1: Member 1 (~3m10s)<br>• System Vision & Problem<br>• Stakeholders & Actor Matrix<br>• Initial Assumptions & Q&A"]:::m1
    
    S1 --> S2["Segment 2: Member 2 (YOU) (~3m15s)<br>• SDLC (Iterative UP)<br>• 6-Iteration Roadmap (6 UCs)<br>• 6-Day Plan for Iteration 1<br>• Top 5 Project Risks"]:::m2

    S2 --> S3["Segment 3: Member 3 (~3m10s)<br>• Business Process Diagram<br>• Deliverable Packaging<br>• Presentation Wrap-Up"]:::m3

    S3 --> T2["Closing Card (10s)<br>Thank You & Q&A Sign-off<br>Total: ~9m50s (< 10 mins)"]:::outro
```

---

### 2. Recording Guidelines for All Team Members (Send to M1 & M3)

To ensure smooth stitching and a professional aesthetic, share these recording constraints with Member 1 and Member 3 before they record:

1. **Resolution & Aspect Ratio**: Record in 1080p (1920x1080) at 16:9 widescreen.
2. **Webcam & Audio**:
   * Position webcam in the top-right or bottom-right corner, ensuring it does not obscure text or diagrams on the slides.
   * Speak clearly into a headset/microphone with minimal background noise.
   * Leave a **2-second silence** at the start and end of your recording to enable clean audio cut points.
3. **Pacing & Timing**:
   * Every member must rehearse their script with a stopwatch.
   * **Do not exceed 3 minutes and 20 seconds** under any circumstances.
4. **File Naming**:
   * Member 1: `raw_m1_vision_and_scope.mp4`
   * Member 2: `raw_m2_sdlc_and_roadmap.mp4`
   * Member 3: `raw_m3_business_process.mp4`

---

### 3. Assembly & Editing Workflow (Step-by-Step for Member 2)

Member 2 can use free/open-source tools such as **CapCut Desktop**, **DaVinci Resolve**, **OBS Studio**, or **Clipchamp** (built into Windows 11):

#### Step 1: Ingest & Inspect Raw Clips
* Verify that all three raw `.mp4` clips are received and check their individual runtimes:
  $$\text{Runtime}_{M1} + \text{Runtime}_{M2} + \text{Runtime}_{M3} \le 9\text{ minutes } 45\text{ seconds}$$
* If any member exceeds 3:20, request a quick re-take or trim prolonged pauses.

#### Step 2: Timeline Assembly & Transitions
1. **Title Card (0:00 – 0:08)**:
   * Title: *SaigonBite — Online Food Delivery Hub Platform (OFDH)*
   * Course: *Requirements Analysis and Design (RAD - Sem01_2627)*
   * Instructor: *Mr. Trung Pham*
   * Team Name / Team ID and Member Roster (with Student IDs and Roles).
2. **Segment 1 — Member 1 (0:08 – ~3:15)**:
   * System Vision Document, Problem Statement, Expected Benefits, Stakeholder & Actor Matrix, Initial Assumption Log.
   * Transition: 0.5-second cross-fade.
3. **Segment 2 — Member 2 (YOU) (~3:15 – ~6:30)**:
   * SDLC Methodology (Iterative UP), 6-Iteration Roadmap, Iteration 1 Six-Day Plan, Top 5 Project Risks.
   * Transition: 0.5-second cross-fade.
4. **Segment 3 — Member 3 (~6:30 – ~9:40)**:
   * End-to-End SaigonBite Business Process Diagram, Deliverable Packaging, Conclusion.
5. **Closing Slide (~9:40 – 9:50)**:
   * Thank you message and Q&A sign-off.

#### Step 3: Audio Normalization
* Ensure audio volume across all three members is consistent. Apply a volume gain or normalize audio to approximately **-14 LUFS** (or between -3 dB and -6 dB peak) so the lecturer does not experience jarring volume shifts between speakers.

#### Step 4: Export Settings
* **Container**: MP4 (`.mp4`)
* **Video Codec**: H.264 / AVC
* **Resolution**: 1920x1080 (Full HD)
* **Framerate**: 30 fps
* **Audio Codec**: AAC, Stereo, 192 kbps, 48 kHz
* **Target File Size**: 150 MB – 450 MB (optimal for uploading to Google Drive / OneDrive).

---

### 4. Submission Verification Checklist

* [ ] Total video duration is strictly **under 10 minutes** (e.g., 9:45).
* [ ] All three members appear on webcam and speak clearly.
* [ ] Student ID and Full Name appear on screen for each presenter.
* [ ] Text and UML diagrams on slides are sharp and readable at 1080p.
* [ ] Uploaded to Google Drive / OneDrive (with viewing permissions set to **"Anyone with the link can view"**).
* [ ] Shareable video link tested in an Incognito/Private browser window.
* [ ] Video link placed into `Readme.txt` and submitted to Canvas per course guidelines.
