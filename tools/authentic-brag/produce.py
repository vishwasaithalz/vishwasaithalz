#!/usr/bin/env python3
"""Authentic website documentary renderer. Never uses fabricated interface screenshots."""
import asyncio, json, math, os, subprocess, sys, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np
from playwright.async_api import async_playwright

ROOT=Path("authentic-brag-output"); ROOT.mkdir(exist_ok=True)
W,H,FPS,SECONDS=1920,1080,24,18
SITES={
"netmirror": [
("https://netmirror.fit/","The next watch starts here","NetMirror brings legal streaming discovery together with curated films, series, anime and soundtrack exploration."),
("https://netmirror.fit/trending","Trending across providers","Explore what is trending, then open a title to see its dedicated information."),
("https://netmirror.fit/search?type=movie","Find a film","Search and explore movie records without endless tab switching."),
("https://netmirror.fit/search?type=tv","Find a series","Switch from films to television titles and discover more options."),
("https://netmirror.fit/browse/anime","Anime discovery","Anime has its own discovery path on NetMirror."),
("https://netmirror.fit/tools/movie-night-picker","Movie night picker","The movie night picker helps turn indecision into a plan for what to watch."),
("https://netmirror.fit/tools/binge-calculator","Binge calculator","Estimate the time commitment before beginning another series."),
("https://netmirror.fit/tools/movie-comparison","Movie comparison","Compare titles rather than trying to remember details across separate tabs."),
("https://netmirror.fit/tools/streaming-budget","Streaming budget","Explore subscription choices without pretending that entertainment is free."),
("https://netmirror.fit/soundtracks","The sound of cinema","Discover official soundtrack links and previews without hosting copyrighted music."),
("https://netmirror.fit/collections/retro-rewind","Retro rewind","Rediscover older favorites through curated collections."),
("https://netmirror.fit/guides/in/where-to-watch","India-first guides","The streaming guides focus on legal viewing options and region-aware research.")
],
"yinyangyo":[
("https://yinyangyohackers.blogspot.com/","Curiosity never expires","YinYangYo Hackers is an original technology blog archive that began in twenty thirteen."),
("https://yinyangyohackers.blogspot.com/2013/01/introduction-to-hacking.html","The first chapter","The early posts trace an interest in computing and the fundamentals of hacking."),
("https://yinyangyohackers.blogspot.com/2013/01/top-25-hack-codes-of-nokia.html","The Nokia era","Remember secret phone codes, dial pads and exploring what old phones could do."),
("https://yinyangyohackers.blogspot.com/2013/02/facebook-shortcut-keys.html","Old internet tricks","Classic keyboard shortcuts are a small time capsule of early social networking."),
("https://yinyangyohackers.blogspot.com/2013/02/top-5-reasons-for-pc-crash-avoid-this.html","Windows troubleshooting","Why do computers crash, and where do you start looking for a cause?"),
("https://yinyangyohackers.blogspot.com/2013/02/android-secret-codes-hacked.html","Android diagnostics","An archive of Android diagnostic codes and their risks, best read with modern caution."),
("https://yinyangyohackers.blogspot.com/2013/02/500-awsome-google-dorks.html","Search operators","Learn how search operators support legitimate research and safe open-source intelligence."),
("https://yinyangyohackers.blogspot.com/2013/02/trick-to-boost-buffering-speed-of.html","The buffering era","Slow internet inspired an entire generation of troubleshooting experiments."),
("https://yinyangyohackers.blogspot.com/2013/05/how-to-recover-lost-files-in-hard-disk.html","Recovering lost files","Storage recovery remains one of the most practical skills for everyday computer users."),
("https://yinyangyohackers.blogspot.com/2013/05/top-10-android-apps-that-turns-your.html","Mobile security history","The older Android security app scene illustrates how much the platform has changed."),
("https://yinyangyohackers.blogspot.com/2026/08/how-to-start-ethical-hacking-from.html","A modern roadmap","Ethical hacking starts with consent, foundations, practice labs and defensive thinking."),
("https://yinyangyohackers.blogspot.com/2026/08/basic-guide-to-android-tips-and-tricks.html","An archive still alive","The blog keeps original permalinks while adding modern guidance and research.")
],
"github":[
("https://github.com/vishwasaithalz","Bootdisk nineteen ninety five","This is Vishwas Aithal's developer profile, shaped by retro computers and practical software experiments."),
("https://github.com/vishwasaithalz?tab=repositories","The project universe","A collection of open-source projects across cybersecurity, automation and web development."),
("https://github.com/vishwasaithalz/CyberPlayground","CyberPlayground","Browser-based security learning explores headers, input handling and password entropy concepts."),
("https://github.com/vishwasaithalz/LogSentry","LogSentry","Explore a defensive-security project focused on understanding logs and suspicious activity."),
("https://github.com/vishwasaithalz/recon-lite","Recon lite","Reconnaissance can be educational when constrained to authorized targets."),
("https://github.com/vishwasaithalz/AI-Automation-Lab","AI automation lab","Tools and experiments explore how repeatable tasks can become useful workflows."),
("https://github.com/vishwasaithalz/flagship-api","Flagship API","An engineering repository representing service-oriented application development."),
("https://github.com/vishwasaithalz/nextjs-boilerplate","Next.js boilerplate","Reusable web foundations shorten the path from an idea to an implementation."),
("https://github.com/vishwasaithalz/Netmirror","NetMirror source","A streaming-discovery product also represented in the GitHub project portfolio."),
("https://github.com/vishwasaithalz/YYYH","Blog engineering","Source material for improvements to a long-running technology blog."),
("https://github.com/vishwasaithalz/KARMA-Ops-Monitor","KARMA operations","An experiment in bringing projects and monitoring into a cohesive digital workspace."),
("https://github.com/vishwasaithalz/vishwasaithalz","The living README","From an old Windows desktop to modern security labs, the same curiosity connects the work.")
]}
def run(*cmd): subprocess.run(list(map(str,cmd)),check=True,stdout=subprocess.DEVNULL)
def font(size,bold=False):
    f="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(f,size)
def plate(shot,path,name,title,num,total,scroll):
    im=Image.new("RGB",(W,H),(8,14,26)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((66,125,1855,970),radius=26,fill=(23,34,51),outline=(48,83,110),width=3)
    page=Image.open(shot).convert("RGB")
    page=ImageOps.contain(page,(1730,804),Image.Resampling.LANCZOS)
    im.paste(page,(95+(1720-page.width)//2,145+(790-page.height)//2))
    d.rectangle((0,0,W,105),fill=(8,18,31))
    d.text((85,24),name.upper().replace("YINYANGYO","YINYANGYO HACKERS"),font=font(42,True),fill=(38,223,218))
    d.text((85,991),title,font=font(36,True),fill=(246,249,255))
    d.text((1600,1010),f"{num:02d} / {total:02d}",font=font(24),fill=(131,169,192))
    d.rectangle((0,1075,int(W*num/total),1080),fill=(30,224,213))
    im.save(path,quality=92)
def bed(path,sec=30):
    rate=22050; t=np.arange(rate*sec,dtype=np.float32)/rate
    x=(.015*np.sin(2*np.pi*110*t)+.010*np.sin(2*np.pi*164.81*t)+.008*np.sin(2*np.pi*220*t))*(.8+.2*np.sin(2*np.pi*t/8))
    pcm=np.int16(np.clip(x,-1,1)*32767)
    with wave.open(str(path),"wb") as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(pcm.tobytes())
async def voice(text,path):
    try:
        import edge_tts
        await edge_tts.Communicate(text,voice="en-IN-NeerjaNeural",rate="-7%").save(str(path))
        return True
    except Exception as e:
        print("Voice service failed:",str(e)[:120])
        return False
async def capture(page,url,out):
    try:
        res=await page.goto(url,wait_until="domcontentloaded",timeout=40000)
        await page.wait_for_timeout(2200)
        if not res or res.status >= 400: raise RuntimeError(f"HTTP {res.status if res else 'none'}")
        await page.screenshot(path=str(out[0]),animations="disabled")
        await page.evaluate("window.scrollTo({top: Math.min(document.body.scrollHeight*.43,1400), behavior:'instant'})")
        await page.wait_for_timeout(1000)
        await page.screenshot(path=str(out[1]),animations="disabled")
        return True
    except Exception as e:
        print("CAPTURE FAILED",url,str(e)[:140]);return False
async def main():
    names=sys.argv[1:] or list(SITES)
    bedfile=ROOT/"original_ambient.wav";bed(bedfile)
    async with async_playwright() as p:
        browser=await p.chromium.launch(headless=True,args=["--no-sandbox","--disable-dev-shm-usage"])
        for name in names:
            if name not in SITES:continue
            directory=ROOT/name; directory.mkdir(parents=True,exist_ok=True)
            page=await browser.new_page(viewport={"width":1440,"height":900},device_scale_factor=1)
            stills=directory/"captures";stills.mkdir(exist_ok=True)
            scenes=[]
            for idx,(url,title,statement) in enumerate(SITES[name],1):
                pair=[stills/f"{idx:02d}_A.png",stills/f"{idx:02d}_B.png"]
                if await capture(page,url,pair):
                    scenes.extend([(pair[0],title,statement,url),(pair[1],title+" | In detail",statement,url)])
            await page.close()
            if len(scenes)<10:
                print("ABORT",name,"not enough genuine pages captured; no fake content will be rendered");continue
            clips=[];n=len(scenes)
            for i,(shot,title,statement,url) in enumerate(scenes,1):
                frame=directory/f"scene_{i:02d}.jpg";plate(shot,frame,name,title,i,n,False)
                narration=directory/f"voice_{i:02d}.mp3";hasvoice=await voice(statement,narration)
                out=directory/f"clip_{i:02d}.mp4"
                cmd=["ffmpeg","-y","-loglevel","error","-loop","1","-framerate",str(FPS),"-i",frame]
                if hasvoice:cmd+=["-i",narration]
                cmd+=["-stream_loop","-1","-i",bedfile]
                video=f"scale=2000:1125,crop=1920:1080:x='40+15*sin(t/5)':y='22+9*cos(t/6)',format=yuv420p,fade=t=in:st=0:d=0.35,fade=t=out:st={SECONDS-.35}:d=0.35[v]"
                audio=("[1:a]volume=1.7,apad,atrim=duration=18[voice];[2:a]volume=.10,atrim=duration=18[bg];[voice][bg]amix=inputs=2:duration=first[a]" if hasvoice else "[1:a]volume=.16,atrim=duration=18[a]")
                cmd+=["-filter_complex",video+";"+audio,"-map","[v]","-map","[a]","-t",str(SECONDS),"-r",str(FPS),"-c:v","libx264","-preset","veryfast","-crf","23","-c:a","aac","-b:a","128k","-movflags","+faststart",out]
                try:run(*cmd);clips.append(out)
                except Exception as e:print("RENDER FAILED",out,e)
            if len(clips)<10:continue
            concat=directory/"concat.txt";concat.write_text("".join("file '"+str(x.resolve()).replace("'","'\\''")+"'\n" for x in clips))
            final=directory/f"{name}_AUTHENTIC_BRAG_1080p.mp4"
            run("ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",concat,"-c","copy","-movflags","+faststart",final)
            meta=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_format","-show_streams","-of","json",str(final)]))
            (directory/"quality-check.json").write_text(json.dumps({"source":"Live browser captures only","urls":[u for _,_,_,u in scenes],"duration_seconds":meta["format"]["duration"],"streams":[{"codec":s["codec_name"],"width":s.get("width"),"height":s.get("height")} for s in meta["streams"]]},indent=2))
            print("COMPLETE",final,"seconds",meta["format"]["duration"])
        await browser.close()
if __name__=="__main__":asyncio.run(main())
