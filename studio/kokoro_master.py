#!/usr/bin/env python3
"""Remaster authentic site videos with open-source Kokoro ONNX narration.

Source images are from the *successful* authentic screenshot workflow artifact.
Nothing here fabricates a screenshot, quotes customer data, or uploads to YouTube.
"""
import json, math, subprocess, sys, wave
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

INPUT=Path("input")
OUTPUT=Path("kokoro-master-output")
OUTPUT.mkdir(exist_ok=True)
SLOT=10.0
SAMPLE_RATE=24000
MODEL="models/kokoro-v1.0.int8.onnx"
VOICES="models/voices-v1.0.bin"

NARRATION={
"netmirror":[
("Another night, another endless search for something good to watch. NetMirror makes the discovery part feel exciting again.",
 "This is the real NetMirror homepage. Film, television, anime, and soundtracks live inside one entertainment discovery experience."),
("Start with what's trending. Explore the featured titles and follow the details that catch your attention.",
 "These are actual title cards from NetMirror, with dedicated pages to explore before choosing a streaming service."),
("Maybe you're in the mood for a film. The movie search helps narrow the choices without losing your evening.",
 "Rather than opening ten tabs at once, explore movies through a single, familiar discovery interface."),
("Prefer a series? Switch to television discovery and find something worth settling into for the weekend.",
 "NetMirror separates movies and series so you can browse in the format that suits your mood."),
("Anime has its own section. Browse exciting stories and discover favorites across different genres and eras.",
 "It's about discovery and context, not illegal streaming. NetMirror links out to official services where possible."),
("Here's a tool for a very modern problem: everyone wants movie night, but nobody wants to choose.",
 "The Movie Night Picker turns endless debate into a simpler starting point. Because browsing shouldn't be the whole movie."),
("Before promising to finish a new series in one weekend, check the actual time commitment.",
 "The Binge Calculator is a little reality check for viewers who keep saying, just one more episode."),
("Can't decide between two titles? Movie comparison helps put the options next to each other.",
 "Compare the alternatives, then make the call. Entertainment decisions don't need a spreadsheet."),
("Streaming subscriptions can add up. The budget tool makes it easier to think through your choices.",
 "Rather than inventing prices, NetMirror focuses on helping visitors reason about their streaming budget."),
("The experience isn't only about what you watch. It's also about the music you remember afterward.",
 "Explore soundtrack pages and follow links to official Spotify listening experiences. No copied music is hosted here."),
("Then travel backward through Retro Rewind. Some movies are connected to entire chapters of our lives.",
 "Curated collections make discovery feel personal: nostalgia, moods, and stories, not just a wall of thumbnails."),
("For viewers in India, the legal where-to-watch guides add useful regional context to streaming discovery.",
 "Visit NetMirror dot fit. Find the next film, series, or soundtrack worth your attention.")
],
"yinyangyo":[
("The year was twenty thirteen. The internet felt like an enormous playground, and every shortcut was worth exploring.",
 "YinYangYo Hackers started as a curious tech blog. Today, the original article archive still has a home."),
("The early blog explored what hacking means, long before cybersecurity became a mainstream career conversation.",
 "These original pages are part of the story, not a claim that every old technique is current or appropriate."),
("Remember Nokia phones with physical buttons? Secret codes made ordinary menus feel like hidden discoveries.",
 "Older phone diagnostics capture a different era of mobile technology. Modern devices deserve modern safety advice."),
("Social networks once had keyboard shortcuts that felt like discovering a secret level in a game.",
 "Old Facebook shortcuts are preserved here as a snapshot of how people used the early social web."),
("Windows crashes were a universal mystery. You restarted the machine and hoped for the best.",
 "The archive covers computer troubleshooting, including common causes of instability and practical first checks."),
("Android brought a new world of customization, menus, and diagnostic codes into our pockets.",
 "These archival Android tips are best viewed with caution: today's software, security models, and devices are different."),
("Search operators can make research much more precise. Used responsibly, they are a valuable technical skill.",
 "The Google Dorks article now frames these techniques around safe research and authorized open-source intelligence."),
("Remember waiting for a video to buffer? Watching the loading bar was practically a hobby.",
 "That article recalls the early internet's performance problems and the experiments people tried to fix them."),
("Losing files from a USB drive or memory card could feel like losing a little piece of history.",
 "The archive includes storage recovery topics. The priority today is safe backups and avoiding further damage."),
("Early Android security apps promised astonishing powers. Some were useful; others belonged to internet mythology.",
 "Revisit that mobile security era as historical context rather than treating old recommendations as modern instructions."),
("The newer ethical hacking roadmap puts the fundamentals first: networking, systems, responsible labs, and permission.",
 "Real cybersecurity learning builds defensively, tests carefully, and respects the systems and people involved."),
("The archive preserves twenty five original posts and their links, while newer guidance keeps the curiosity alive.",
 "Visit YinYangYo Hackers on Blogger. The technology has changed, but the urge to understand it hasn't.")
],
"github":[
("Before GitHub, there were Windows desktops, game folders, and that feeling when a program finally worked.",
 "Meet Vishwas Aithal, online as Vishwasaithalz: a builder bringing old-school computer curiosity into modern software."),
("His public repositories span defensive security, automation, web development, and experiments that people can inspect.",
 "This profile isn't a trophy shelf. It's a working collection of ideas, prototypes, lessons, and practical projects."),
("CyberPlayground introduces browser security concepts through small, safe, hands-on exercises.",
 "Explore HTTP headers, input handling, and password entropy without attacking websites or collecting private information."),
("LogSentry represents a different side of security: examining signals and understanding what systems are telling you.",
 "Defensive thinking starts with observation. Learn the patterns, investigate responsibly, and verify before making claims."),
("Recon Lite explores technical investigation in an educational context, with authorization as the baseline.",
 "Useful reconnaissance begins with clear boundaries, not scanning strangers or treating public data as permission."),
("AI Automation Lab explores what happens when repeatable work becomes a clear, tested workflow.",
 "Good automation removes friction without hiding how it works. The goal is to build tools people can understand."),
("Flagship API is another piece of the engineering portfolio, centered on building and organizing backend services.",
 "The interesting part of an API is not the buzzword. It's reliable behavior that other software can use."),
("Next.js Boilerplate focuses on reusable foundations for web applications and faster, cleaner starting points.",
 "Starting small and building carefully beats repeatedly reinventing the same setup whenever a new idea appears."),
("NetMirror also has a development home on GitHub, connecting web engineering with entertainment discovery.",
 "Visit the live product to see how search, tools, curated collections, and streaming guides come together."),
("The legacy blog work connects directly to that earlier curiosity. The archive dates back to twenty thirteen.",
 "Preserving old articles while improving design and usability is also engineering: protecting history while upgrading the experience."),
("The wider KARMA collection connects technical work, experimentation, and an evolving personal digital workspace.",
 "Some projects are mature, others are laboratories. The value is in building, testing, and learning in public."),
("Bootdisk nineteen ninety five is the profile's visual theme. A retro computer becomes a doorway into today's work.",
 "Explore github dot com slash Vishwasaithalz. The wallpaper changed. The curiosity didn't.")
]
}

def cmd(*args):
    subprocess.run(list(map(str,args)),check=True)

def generate_ambient(samples,rate):
    """Original ambient soundtrack with subtle musical changes, no borrowed recording."""
    t=np.arange(samples,dtype=np.float32)/rate
    # Soft melodic chord cycle and gentle pulse, mixed far beneath speech.
    chords=[(110,164.81,220),(130.81,196,261.63),(146.83,220,293.66),(123.47,185,246.94)]
    out=np.zeros(samples,dtype=np.float32)
    for i in range(0,samples,rate*8):
        k=(i//(rate*8))%len(chords);j=min(samples,i+rate*8)
        tt=t[i:j]; local=tt-tt[0]
        chord=np.zeros(len(local),dtype=np.float32)
        for f in chords[k]:chord+=np.sin(2*np.pi*f*tt)/3
        ramp=np.minimum(np.minimum(local,8-local),0.6)/0.6
        out[i:j]+=0.015*chord*np.clip(ramp,0,1)
    pulse=(np.sin(2*np.pi*1.7*t)**14)*0.004
    out+=pulse*np.sin(2*np.pi*68*t)
    return out

def main():
    tts=Kokoro(MODEL,VOICES)
    results=[]
    for project,paragraphs in NARRATION.items():
        scenes=sorted((INPUT/project).glob("scene_*.jpg"))
        if len(scenes)<10:
            raise RuntimeError(f"{project}: fewer than ten authentic screenshots; refusing fake montage")
        slots=len(scenes)
        samples=int(slots*SLOT*SAMPLE_RATE)
        speech=np.zeros(samples,dtype=np.float32)
        lines=[s for pair in paragraphs for s in pair]
        qc=[]
        for i in range(slots):
            line=lines[min(i,len(lines)-1)]
            audio,sr=tts.create(line,voice="af_heart",speed=1.12,lang="en-us")
            audio=np.asarray(audio,dtype=np.float32)
            if sr!=SAMPLE_RATE:
                import scipy.signal
                audio=scipy.signal.resample_poly(audio,SAMPLE_RATE,sr)
            original_duration=len(audio)/SAMPLE_RATE
            # At most 9.5 seconds with a 0.35 second lead-in and graceful last 0.25s fade.
            limit=int(9.35*SAMPLE_RATE)
            if len(audio)>limit:
                rate_adjust=len(audio)/limit
                temp=OUTPUT/f"temp_{project}_{i+1:02d}.wav"
                changed=temp.with_suffix(".fit.wav")
                sf.write(temp,audio,SAMPLE_RATE)
                cmd("ffmpeg","-y","-loglevel","error","-i",temp,"-af",f"atempo={rate_adjust:.5f}",changed)
                audio,_=sf.read(changed,dtype="float32")
                temp.unlink(missing_ok=True);changed.unlink(missing_ok=True)
            audio=audio[:limit]
            fade_n=min(len(audio),int(0.12*SAMPLE_RATE))
            audio[-fade_n:]*=np.linspace(1,0,fade_n,dtype=np.float32)
            start=int((i*SLOT+0.30)*SAMPLE_RATE)
            speech[start:start+len(audio)]+=audio*.74
            qc.append({"scene":i+1,"words":len(line.split()),"original_narration_seconds":round(original_duration,2),"text":line})
        ambient=generate_ambient(samples,SAMPLE_RATE)
        # Quiet bed with additional ducking under speaking, plus smooth overall fade
        activity=np.minimum(1,np.abs(speech)*20)
        window=np.ones(SAMPLE_RATE//2,dtype=np.float32)/(SAMPLE_RATE//2)
        # Efficient smoothing using convolution through scipy FFT
        from scipy.signal import fftconvolve
        duck=fftconvolve(activity,window,mode="same")
        mix=speech+ambient*(1-0.65*np.clip(duck*12,0,1))
        mix*=np.minimum(1,np.arange(samples)/(SAMPLE_RATE*.7))
        mix*=np.minimum(1,(samples-1-np.arange(samples))/(SAMPLE_RATE*1.4))
        mix=np.clip(mix,-.92,.92)
        outdir=OUTPUT/project;outdir.mkdir(exist_ok=True)
        wav=outdir/"voice_mix.wav";sf.write(wav,mix,SAMPLE_RATE,subtype="PCM_16")
        timeline=outdir/"timeline.txt"
        with timeline.open("w") as f:
            for s in scenes:
                f.write("file '"+str(s.resolve()).replace("'","'\\''")+"'\n")
                f.write(f"duration {SLOT}\n")
            f.write("file '"+str(scenes[-1].resolve()).replace("'","'\\''")+"'\n")
        mp4=outdir/(project+"_KOKORO_NARRATED_1080P.mp4")
        cmd("ffmpeg","-y","-hide_banner","-loglevel","error","-f","concat","-safe","0","-i",timeline,"-i",wav,
            "-vf","fps=24,scale=1920:1080:flags=lanczos,format=yuv420p",
            "-af","highpass=f=80,lowpass=f=11000,acompressor=threshold=-24dB:ratio=2:attack=12:release=130,loudnorm=I=-16:TP=-1.5:LRA=10",
            "-t",str(slots*SLOT),"-c:v","libx264","-preset","veryfast","-crf","24","-pix_fmt","yuv420p",
            "-threads","2","-c:a","aac","-b:a","192k","-movflags","+faststart",mp4)
        report=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(mp4)]))
        codecs=[s["codec_name"] for s in report["streams"]]
        if not {"h264","aac"}.issubset(codecs):raise RuntimeError("Invalid codecs: "+str(codecs))
        expected=slots*SLOT;actual=float(report["format"]["duration"])
        if abs(actual-expected)>0.4:raise RuntimeError(f"Duration mismatch {actual} vs {expected}")
        (outdir/"narration-script.json").write_text(json.dumps(qc,indent=2))
        results.append({"project":project,"duration_seconds":actual,"scenes":slots,"size_bytes":mp4.stat().st_size,"file":str(mp4),"voice":"Kokoro ONNX af_heart","source":"Authentic Playwright screenshots"})
        print("PASSED:",project,actual,"seconds",mp4.stat().st_size,flush=True)
    (OUTPUT/"QC_REPORT.json").write_text(json.dumps(results,indent=2))
    print("FINISHED ALL THREE",flush=True)

if __name__=="__main__":main()
