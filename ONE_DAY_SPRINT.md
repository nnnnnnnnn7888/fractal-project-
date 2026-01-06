# 🚨 ONE DAY SPRINT PLAN

## Complete This Project in 8 Hours!

---

## ⏰ HOUR-BY-HOUR SCHEDULE

### **Hour 1: Setup & First Run** (9:00-10:00 AM)
```bash
# Extract and install
unzip fractal_project.zip
cd fractal_project
pip install -r requirements.txt

# First launch
streamlit run src/fractal_app.py
```

**Tasks:**
- ✅ Get it running
- ✅ Play with all controls
- ✅ Generate 5-10 fractals
- ✅ Save your favorites

**Break**: 10 min

---

### **Hour 2: Customize & Test** (10:10-11:10 AM)
**Customize the code:**
```python
# In fractal_app.py, line 21:
# Change title to include your name
st.title("🎨 [Your Name]'s Fractal Art Generator")
```

**Test everything:**
- [ ] All three fractal types work
- [ ] All color schemes load
- [ ] Download button works
- [ ] Sliders are smooth

**Take screenshots** of your best fractals (you'll need these!)

**Break**: 10 min

---

### **Hour 3: Write README** (11:20-12:20 PM)
Use the template in `README.md`, fill in:
- [ ] Your name and student ID
- [ ] AI Usage Declaration (be honest!)
- [ ] Add your screenshots to assets/

**Quick lunch**: 30 min (12:20-12:50 PM)

---

### **Hour 4: Plan Videos** (12:50-1:50 PM)
**Write scripts:**

**Divulgation (5 mins):**
```
[0:00-0:30] Hook - Zoom animation
[0:30-1:30] What are fractals? Nature examples
[1:30-3:30] Demo the app
[3:30-4:30] Why it matters
[4:30-5:00] Try it yourself!
```

**Technical (5 mins):**
```
[0:00-1:00] Project overview
[1:00-2:30] Code walkthrough
[2:30-3:30] Design decisions
[3:30-4:30] ILO mapping
[4:30-5:00] Challenges/future
```

**Break**: 10 min

---

### **Hour 5: Record Divulgation Video** (2:00-3:00 PM)

**Setup:**
1. Clean your background
2. Good lighting (face the window)
3. Test your mic
4. Open the app in browser
5. Have your script handy

**Recording:**
- Use Zoom/OBS/Loom (FREE)
- Picture-in-picture: your face + screen
- 3-5 takes is normal!
- Keep best one

**Break**: 10 min

---

### **Hour 6: Record Technical Video** (3:10-4:10 PM)

**Setup:**
1. Open code in VS Code
2. Have README open
3. Have course slides handy (reference them!)

**Recording:**
- Show your face
- Share screen with code
- Explain your decisions
- Reference "Workshop 02", "Lecture 3", etc.

**Break**: 10 min

---

### **Hour 7: Polish & Review** (4:20-5:20 PM)

**Check everything:**
- [ ] Both videos 4-6 minutes (not 3:59 or 6:01!)
- [ ] Videos are MP4 format
- [ ] README complete
- [ ] AI declaration filled
- [ ] Code has no errors
- [ ] Screenshots included

**Convert videos to MP4 if needed:**
```bash
# If you have ffmpeg:
ffmpeg -i input.mov -vcodec h264 -acodec aac output.mp4
```

**Break**: 10 min

---

### **Hour 8: Final Package & Submit** (5:30-6:30 PM)

**Create submission folder:**
```
CO2109_Project_[YourName]/
├── src/
│   └── fractal_app.py
├── videos/
│   ├── divulgation_video.mp4
│   └── technical_video.mp4
├── assets/
│   └── screenshots/
├── README.md
└── requirements.txt
```

**ZIP it up:**
```bash
zip -r CO2109_Project_YourName.zip CO2109_Project_YourName/
```

**Upload to Blackboard BEFORE midnight!**

---

## 🎯 SUCCESS CHECKLIST

### Before You Start:
- [ ] Good internet connection
- [ ] Python 3.8+ installed
- [ ] Video recording software ready
- [ ] Quiet space for recording
- [ ] Phone on silent

### During:
- [ ] Take breaks (you'll think better!)
- [ ] Drink water
- [ ] Test as you go
- [ ] Save everything frequently

### Before Submit:
- [ ] Watch both videos completely
- [ ] Check audio quality
- [ ] Verify face is visible throughout
- [ ] Test ZIP file extracts correctly
- [ ] Submit BEFORE deadline!

---

## 💡 Pro Tips

### Video Recording:
1. **Do a test recording first** (30 seconds, check audio/video)
2. **Use script but don't read** - glance, then talk naturally
3. **Smile!** Enthusiasm is contagious
4. **Point to things on screen** - engage your audience
5. **It's OK to say "um"** - you're human, not a robot

### If Something Breaks:
1. **Don't panic** - you have the README for help
2. **Google the error** - Streamlit errors are well-documented
3. **Skip the broken part** - focus on what works
4. **Explain the issue in video** - shows problem-solving!

### Time Management:
- **Set phone alarms** for each hour
- **If running late**: Skip customization, use template as-is
- **Priority order**: 
  1. Working code
  2. Videos (required!)
  3. README
  4. Polish (nice-to-have)

---

## 🆘 Emergency Shortcuts

### If Hour 5 (Behind Schedule):
**Skip**: Custom color schemes, just use defaults
**Keep**: Working app, all three fractals

### If Hour 6 (Really Behind):
**Combine videos**: Make one 8-minute video covering both aspects
- First 4 mins: General audience
- Last 4 mins: Technical

**BUT**: Check if rubric allows this!

### If Hour 7 (Crisis Mode):
**Priority order:**
1. Working code ✅
2. Two videos with your face ✅
3. Basic README ✅
4. Submit SOMETHING ✅

Better to submit good-enough than nothing!

---

## 🎬 Quick Video Script Templates

### Divulgation Opening:
> "Hi, I'm [Name], and today I'm going to show you something amazing - infinite patterns created by simple math. Ever wondered how ferns always look like smaller ferns? That's a fractal!"

### Technical Opening:
> "For my CO2109 project, I created an interactive fractal generator using Python and Streamlit. I chose fractals because Workshop 02 introduced these concepts, and they perfectly demonstrate SciArt principles."

### Good Transitions:
- "Let me show you..."
- "Here's what happens when..."
- "The cool thing about this is..."
- "This connects to what we learned in..."

---

## 📊 Realistic Timeline

### Optimistic (If Everything Goes Smoothly):
✅ Done by 6 PM, time for dinner!

### Realistic (Normal Hiccups):
✅ Done by 8 PM, submitted with buffer

### Pessimistic (Murphy's Law):
✅ Done by 11 PM, still made deadline!

**The key**: Start NOW, stay focused, take breaks!

---

## 🎯 Your Minimal Viable Project

**If time is super tight, THIS is enough:**

✅ **Working Code**:
- Mandelbrot set generator
- 3 color schemes
- Basic zoom

✅ **Divulgation Video** (4 mins):
- What fractals are
- Demo the app
- Why they're cool

✅ **Technical Video** (4 mins):
- Code walkthrough
- ILO mapping
- Workshop 02 reference

✅ **README**:
- What it does
- How to run it
- AI usage (be honest: "Used template, customized myself")

**This gets you a passing grade. Everything else is bonus!**

---

## 🔥 MOTIVATION

You can do this!

- ✅ Code is already written
- ✅ It works out of the box
- ✅ Template README provided
- ✅ Clear timeline to follow
- ✅ 8 hours is plenty of time

**Thousands of students have completed projects in one day before you. You've got this!** 💪

---

## 📞 Quick Help

**App won't start?**
```bash
pip install --upgrade streamlit numpy matplotlib
```

**Video too large?**
- Compress: https://www.freeconvert.com/video-compressor
- Or lower resolution in recording settings

**Stuck?**
- Take a 5-minute walk
- Come back with fresh eyes
- Focus on what works, not perfection

---

**NOW GO! START HOUR 1!** ⏰

Timer starts... NOW! 🚀
