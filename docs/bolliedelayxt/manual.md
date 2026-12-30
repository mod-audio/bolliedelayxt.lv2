# Bollie Delay XT — User Manual

**A stereo tempo delay with filters in the repeats.** A plugin by Bollie.

For Bollie Delay XT 1.0 · December 2026 edition

## 1. What Bollie Delay XT does

Bollie Delay XT is a **stereo delay that follows the tempo**. You don't set the delay in milliseconds: you choose a
**note value** (a quarter note, a dotted eighth, a sixteenth triplet…) and the plugin works out the time from the
tempo. The tempo comes from the pedalboard, so it can follow a tap tempo footswitch, or from the plugin's own
**User Tempo** knob.

It has **two channels**, left and right, and each has its own note value. Around them you have:

- **Feedback**, how many times the repeats come back, and **Crossfeed**, how much of each side's repeats goes into the
  other side.
- **Ping Pong**, where the repeats bounce from one side to the other.
- **Modulation**, a slow wobble of the delay time, for a chorus or tape-like shimmer in the repeats.
- **Four filters**: a high cut and a low cut on what goes **into** the delay, and a high cut and a low cut **inside the
  feedback loop**, so each repeat gets darker or thinner than the one before.
- **Dry** and **Wet** levels, and a bypass that fades the repeats out instead of cutting them.

> [!NOTE] Good to know
> Bollie Delay XT has two inputs and two outputs. Outside Ping Pong, the right channel's delay only hears input 2. With
> a mono instrument connected to input 1, the repeats come out on the left only, unless you raise **Crossfeed**, turn on
> **Ping Pong**, or connect your source to both inputs.

## 2. Quick start

1. **Add Bollie Delay XT** to a pedalboard after your instrument, with both outputs to the pedalboard outputs. Connect your
   source to both inputs if you play in mono.
2. **Leave Tempo Mode on MOD/Host.** The delay now follows the pedalboard's tempo (120 BPM to start with). The large
   display shows the tempo in use.
3. **Play.** With the starting values you hear one repeat per beat (quarter notes on both sides), each a little
   quieter than the one before (**Feedback** at 50%), behind your dry sound (**Wet** at −12 dB).
4. **Turn Div. Ch. 2 to 1/8.** (a dotted eighth). Left and right now repeat at different times: a wide stereo echo.
5. **Turn on HCF on (FB)**, the lower left switch, and turn its **Freq.** down to about 2000 Hz. Every repeat is now
   darker than the one before, as on a tape or analogue delay.
6. **Turn on Modulation** for a slight wobble in the repeats.

**The one idea to keep in mind:** the delay time is always **tempo × note value**. To change it, change the tempo
(tap it, or turn **User Tempo** in User mode) or the note value, never a time in milliseconds.

## 3. The controls

![The whole panel, controls 1 to 19](images/bollie-delay-xt-controls-overview.webp)

### Tempo

![Tempo (1 to 6)](images/bollie-delay-xt-controls-tempo.webp)

| # | Control | Range (default) | What it does |
| ----- | ----- | ----- | ----- |
| 1 | Tempo Mode | MOD/Host, User (MOD/Host) | **MOD/Host**: the delay follows the pedalboard's tempo. **User**: it follows **User Tempo** (2). |
| 2 | User Tempo | 20 to 1000 BPM (120) | The tempo in User mode. Ignored in MOD/Host mode. |
| 3 | Div. Ch. 1 | 15 note values (1/4) | The note value of the left channel's delay (list below). |
| 4 | Div. Ch. 2 | 15 note values (1/4) | The note value of the right channel's delay. |
| 5 | Ping Pong | off / on (off) | Off: two separate delays, one per side. On: the repeats bounce from side to side (see **Ping Pong**, below). |
| 6 | Cur. Tempo | display | Shows the tempo the delay is using now, from the pedalboard or from **User Tempo**. |

The note values, for **Div. Ch. 1** and **Div. Ch. 2**: **1/2**, **1/4**, **1/8**, **1/16** and **1/32**, each also
as a **triplet** (T, two thirds as long) and **dotted** (., one and a half times as long). At 120 BPM a quarter note is
500 ms, so 1/8. is 375 ms and 1/2 is one second.

### Delay and mix

![Delay and mix (7 to 10)](images/bollie-delay-xt-controls-mix.webp)

| # | Control | Range (default) | What it does |
| ----- | ----- | ----- | ----- |
| 7 | Dry | −97 to 12 dB (0) | The level of your own signal. At the bottom (below −96 dB) it is muted: only the repeats come out. |
| 8 | Wet | −97 to 12 dB (−12) | The level of the repeats. |
| 9 | Feedback | 0 to 99 % (50) | How much of each repeat comes back as the next one. At 0% you hear one repeat; near 99% they go on for a long time. Not used in Ping Pong. |
| 10 | Crossfeed | 0 to 99 % (5) | How much of each side's repeats is sent into the other side's delay. In Ping Pong it sets how long the repeats go on. |

### Modulation

![Modulation (11 to 14)](images/bollie-delay-xt-controls-modulation.webp)

| # | Control | Range (default) | What it does |
| ----- | ----- | ----- | ----- |
| 11 | Modulation | off / on (off) | Switches the modulation on. It moves the delay time up and down a little, smoothly, so the repeats wobble in pitch. |
| 12 | Phase shift | off / on (off) | On: the two sides wobble in opposite directions, for a wider sound. The change takes effect at the start of the next wobble. |
| 13 | Depth | 0.1 to 5 ms (2) | How far the delay time moves. More depth, more pitch wobble. |
| 14 | Rate | 0.1 to 3 Hz (0.1) | How fast it moves, in times per second. |

### Filters

![Filters (15 to 18)](images/bollie-delay-xt-controls-filters.webp)

Each of the four filters has an **on** switch, a **Freq.** knob (the cutoff frequency) and a **Quality** knob (Q,
0.01 to 1.4, 0.71 to start with). A higher Quality makes the filter's edge sharper, with a small bump at the cutoff.

| # | Filter | Freq. (default) | What it does |
| ----- | ----- | ----- | ----- |
| 15 | High cut on | 200 to 22000 Hz (7500) | Cuts the highs of what goes **into** the delay. Your dry signal stays as it is; every repeat is equally darker. |
| 16 | Low cut on | 20 to 2000 Hz (20) | Cuts the lows of what goes into the delay. Keeps bass and low chords from muddying the repeats. |
| 17 | HCF on (FB) | 200 to 22000 Hz (7500) | A high cut **inside the feedback loop**. Each repeat goes through it again, so the repeats get darker one after the other. |
| 18 | LCF on (FB) | 20 to 2000 Hz (20) | A low cut inside the feedback loop. The repeats get thinner one after the other. |

![A high cut before the delay and one inside the feedback loop (illustration)](images/bollie-delay-xt-filters.webp)

### On / off

![On / off (19)](images/bollie-delay-xt-controls-on-off.webp)

| # | Control | What it does |
| ----- | ----- | ----- |
| 19 | On / off switch and light | Lever up and light on: the plugin works. Lever down: bypassed. The repeats fade out over 50 ms instead of stopping with a click, then your signal passes through at its own level. |

## 4. Special features

### Ping Pong

With **Ping Pong** on, both inputs are mixed (each at −3 dB) and sent into the **left** delay only. From there the
repeats travel across: each left repeat is sent into the right delay, and each right repeat back into the left one, at
the **Crossfeed** level.

![Ping Pong off, then on (illustration)](images/bollie-delay-xt-pingpong.webp)

So in Ping Pong:

- **Crossfeed** does the job of feedback: it sets how long the bouncing goes on. **Feedback** is not used.
- The first repeat comes on the left after **Div. Ch. 1**. The next one comes on the right, **Div. Ch. 2** later. Set
  both to the same note value for even bounces, or different values for an uneven, galloping rhythm.
- A mono source works as well as a stereo one, since both inputs go to the same place.

> [!NOTE] Good to know
> This answers the question in the forum thread (#4): in Ping Pong, Feedback does nothing and Crossfeed does what
> feedback would do. This is by design.

### Tempo and tap tempo

In **MOD/Host** mode the delay follows the pedalboard's tempo. You set it in the **Transport** window:
click the BPM display in the bottom bar of the web interface. The transport does not need to be playing.

**To tap the tempo with a footswitch,** assign the pedalboard's tempo, not a control of the plugin:

1. Open the **Transport** window and assign its **BPM** control to a footswitch, as you would assign a plugin's knob.
2. Leave the plugin's **Tempo Mode** on **MOD/Host**.
3. Tap the footswitch a few times at a steady speed. **Cur. Tempo** and the repeats follow.

The pedalboard's tempo can also come from an external MIDI device (MIDI clock) or from Ableton Link. While one of these is
on, the BPM control cannot be assigned to a footswitch. See the MOD Wiki,
[Using Time Based Parameters](https://wiki.mod.audio/wiki/Tutorial:_Using_Time_Based_Parameters).

In **User** mode the delay ignores the pedalboard and uses the **User Tempo** knob, up to 1000 BPM. At such tempos the
delay times get very short, for slapback, doubling and comb-filter sounds.

### Trails

**Trails** has no switch on the panel: you find it in the plugin's settings. When it is on and you bypass the plugin, the delay stops taking in new sound
but lets the repeats already in it ring out. Your dry signal keeps its **Dry** level while they do, and the plugin goes
on working in the background.

When Trails is off (to start with), bypass fades the repeats out over 50 ms and lets your signal through unchanged.
When you switch the plugin on again, the delay starts empty: no old repeats come back. With Trails on, the repeats
still ringing when you switch it on again carry on.

### Repeats that stay under control

A limiter sits in the repeats, after the filters. When they get louder than about −1 dB it turns them down, so even
**Feedback** or **Crossfeed** near 99%, or a sharp filter Quality, does not make them run away into distortion.

## 5. Recipes

Each recipe is also a factory preset, so you can load it from the plugin's settings and go on from there. To build one
yourself, start from the **Default** preset and change only what the recipe says.

### A classic dark echo

Preset: **Dark Echo**. **Div. Ch. 1** and **Div. Ch. 2** at **1/4**, **Feedback** 40%, **Crossfeed** 0%, **Wet** −10 dB. Turn on **HCF on
(FB)** at about 2000 Hz. Each repeat is darker than the one before.

### Dotted-eighth rhythm delay

Preset: **Dotted Eighth**. **Div. Ch. 1** and **Div. Ch. 2** at **1/8.**, **Feedback** 30%, **Wet** −6 dB, **Low cut on** at 200 Hz. Play
straight eighth notes and the repeats fill the gaps between them. Tap the tempo to the song.

### Wide stereo

Preset: **Wide Stereo**. **Div. Ch. 1** at **1/4**, **Div. Ch. 2** at **1/8.**, **Crossfeed** 20%. Turn on **Modulation** and **Phase shift**,
**Depth** 1.5 ms, **Rate** 0.5 Hz.

### Ping pong

Preset: **Ping Pong**. Turn on **Ping Pong**. **Div. Ch. 1** and **Div. Ch. 2** at **1/8**, **Crossfeed** 60%. Raise Crossfeed for more
bounces.

### Slapback

Preset: **Slapback**. **Tempo Mode** on **User**, **User Tempo** at 500 BPM (a quarter note is then 120 ms), **Feedback** 0%, **Crossfeed** 0%, **Wet** −6
dB. One short repeat right behind each note.

### Ambient wash

Preset: **Ambient Wash**. **Div. Ch. 1** at **1/4.**, **Div. Ch. 2** at **1/4**, **Feedback** 60%, **Crossfeed** 22%,
**Wet** −9 dB. Turn on **Modulation** and **Phase shift**, **Depth** 2.5 ms, **Rate** 0.3 Hz. Turn on both filters in the
feedback loop: high cut at 3000 Hz, low cut at 150 Hz. Long, soft repeats that drift.

### Radio echo

Preset: **Radio Echo**. **Div. Ch. 1** and **Div. Ch. 2** at **1/8**, **Feedback** 55%, **Crossfeed** 0%, **Wet** −6 dB.
Turn on both filters on the input: high cut at 2500 Hz, low cut at 500 Hz, both with **Quality** 1.2. Thin repeats, as
from an old radio.

## 6. Tips

- **Start from Wet, not Feedback.** If the repeats are too loud, turn **Wet** down; if there are too many, turn
  **Feedback** down. They do different things.
- **High cut in the feedback loop** is what makes a delay sound "warm": try **HCF on (FB)** between 1500 and 4000 Hz.
- **Low cut on the input** keeps the repeats clear when you play low chords: 150 to 300 Hz.
- **Only the repeats you want.** With **Dry** at the bottom, only the repeats come out: useful in a parallel path
  where your dry signal goes another way.
- **Changing the note value while playing** glides the delay time to the new value, with a short pitch sweep in the
  repeats. Use it as an effect, or change values between phrases.

## 7. Questions & answers

### I hear the repeats on one side only.

Outside **Ping Pong**, each side's delay hears its own input. With your source on input 1 only, connect it to input 2
as well, raise **Crossfeed**, or turn on **Ping Pong**.

### Feedback does nothing.

**Ping Pong** is on. In Ping Pong, **Crossfeed** sets how long the repeats go on.

### The delay time doesn't follow my tap tempo.

Check that **Tempo Mode** is on **MOD/Host**. In **User** mode the delay uses the **User Tempo** knob. The footswitch must
be assigned to the **BPM** control in the **Transport** window, see [Tempo and tap tempo](#tempo-and-tap-tempo).

### Can I set the delay time in milliseconds?

Not directly. Put **Tempo Mode** on **User** and work it out: a quarter note lasts 60000 ÷ tempo ms. For 300 ms, set
**User Tempo** to 200 BPM and use 1/4.

### Can it do 5/8 or 7/8 delays?

No. The note values are the 15 in the list in section 3.

### How long can the delay be?

The longest note value is a dotted half (1/2.), three beats. At the lowest tempo, 20 BPM, that is 9 seconds.

## 8. Specifications

| | |
| ----- | ----- |
| Type | Stereo tempo delay |
| Inputs / outputs | 2 audio in, 2 audio out |
| Tempo | Pedalboard tempo (MOD/Host) or User Tempo, 20 to 1000 BPM |
| Note values | 1/2 to 1/32, straight, triplet and dotted (15) |
| Feedback, Crossfeed | 0 to 99% |
| Dry, Wet | −97 to +12 dB (below −96 dB: muted) |
| Modulation | Depth 0.1 to 5 ms, Rate 0.1 to 3 Hz, phase shift between sides |
| Filters | High cut 200 to 22000 Hz, low cut 20 to 2000 Hz, Quality 0.01 to 1.4, on the input and in the feedback loop |
| Bypass | 50 ms fade, or Trails |
| Version | 1.0 |
| Author | Bollie (Thomas Ebeling) |
| Licence | GPL-3.0 |
| Forum | [Bollie Delay XT](https://forum.mod.audio/t/bollie-delay-xt-getting-out-of-beta/9208) |
