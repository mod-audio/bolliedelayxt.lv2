# Bollie Delay XT — User Manual

**A stereo tempo delay with filters in the repeats.** A plugin by Bollie.

For Bollie Delay XT 0.2 · December 2026 edition · DRAFT

> [!NOTE] Draft for review
> Written from Bollie's code, TTL and README (`MrBollie/bolliedelayxt.lv2`, branch `develop`, `49c4885`, the store's
> pin), the forum thread (#1–#7) and the MOD Wiki (tempo). Tried on a MOD Dwarf only for loading, the switches and
> bypass, with no listening yet. The "To check" boxes mark what needs a unit or a listen.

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
> a single guitar connected to input 1, the repeats come out on the left only, unless you raise **Crossfeed**, turn on
> **Ping Pong**, or connect your source to both inputs.

## 2. Quick start

1. **Add Bollie Delay XT** to a pedalboard after your guitar, with both outputs to the pedalboard outputs. Connect your
   source to both inputs if you play in mono.
2. **Leave Tempo Mode on MOD/Host.** The delay now follows the pedalboard's tempo (120 BPM to start with). The large
   display shows the tempo in use.
3. **Play.** With the starting values you hear one repeat per beat (quarter notes on both sides), each a little
   quieter than the one before (**Feedback** at 50%), behind your dry sound (**Wet** at −12 dB).
4. **Turn Div. Ch. 2 to 1/8.** (a dotted eighth). Left and right now repeat at different times: a wide stereo echo.
5. **Turn on High cut (FB)**, the lower left switch, and turn its **Freq.** down to about 2000 Hz. Every repeat is now
   darker than the one before, as on a tape or analogue delay.
6. **Turn on Modulation** for a slight wobble in the repeats.

**The one idea to keep in mind:** the delay time is always **tempo × note value**. To change it, change the tempo
(tap it, or turn **User Tempo** in User mode) or the note value, never a time in milliseconds.

> [!NOTE] To check
> On a unit, by ear: steps 3 to 6 sound as written.

## 3. The controls

<figure class="annotated">
<div class="stage">
<img src="images/bollie-delay-xt-panel.webp" alt="The Bollie Delay XT panel, controls 1 to 19">
<span class="pin" style="--x:10.4%;--y:9.5%">1</span>
<span class="pin" style="--x:22.0%;--y:9.5%">2</span>
<span class="pin" style="--x:33.8%;--y:9.5%">3</span>
<span class="pin" style="--x:45.5%;--y:9.5%">4</span>
<span class="pin" style="--x:57.1%;--y:10.9%">5</span>
<span class="pin" style="--x:71.0%;--y:18.0%">6</span>
<span class="pin" style="--x:7.9%;--y:30.4%">7</span>
<span class="pin" style="--x:19.7%;--y:30.4%">8</span>
<span class="pin" style="--x:31.4%;--y:30.4%">9</span>
<span class="pin" style="--x:43.2%;--y:30.4%">10</span>
<span class="pin" style="--x:56.5%;--y:31.9%">11</span>
<span class="pin" style="--x:68.1%;--y:31.9%">12</span>
<span class="pin" style="--x:79.9%;--y:30.4%">13</span>
<span class="pin" style="--x:91.6%;--y:30.4%">14</span>
<span class="pin" style="--x:13.8%;--y:52.8%">15</span>
<span class="pin" style="--x:62.3%;--y:52.8%">16</span>
<span class="pin" style="--x:13.8%;--y:73.7%">17</span>
<span class="pin" style="--x:62.3%;--y:73.7%">18</span>
<span class="pin" style="--x:7.3%;--y:90.4%">19</span>
</div>
<figcaption>The panel as it starts: MOD/Host tempo, quarter notes on both sides, every switch off.</figcaption>
</figure>

### Tempo

| # | Control | What it does |
| ----- | ----- | ----- |
| 1 | **Tempo Mode** | **MOD/Host** (to start with): the delay follows the pedalboard's tempo. **User**: it follows **User Tempo** (2). |
| 2 | **User Tempo** | The tempo in User mode, 20 to 1000 BPM (120 to start with). Ignored in MOD/Host mode. |
| 3 | **Div. Ch. 1** | The note value of the left channel's delay (list below). 1/4 to start with. |
| 4 | **Div. Ch. 2** | The note value of the right channel's delay. 1/4 to start with. |
| 5 | **Ping Pong** | Off (to start with): two separate delays, one per side. On: the repeats bounce from side to side (see **Ping Pong**, below). |
| 6 | **Cur. Tempo** | Shows the tempo the delay is using now, from the pedalboard or from **User Tempo**. |

The note values, for **Div. Ch. 1** and **Div. Ch. 2**: **1/2**, **1/4**, **1/8**, **1/16** and **1/32**, each also
as a **triplet** (T, two thirds as long) and **dotted** (., one and a half times as long). At 120 BPM a quarter note is
500 ms, so 1/8. is 375 ms and 1/2 is one second.

### Delay and mix

| # | Control | What it does |
| ----- | ----- | ----- |
| 7 | **Dry** | The level of your own signal, −97 to +12 dB (0 dB to start with). At the bottom (below −96 dB) it is muted: only the repeats come out. |
| 8 | **Wet** | The level of the repeats, −97 to +12 dB (−12 dB to start with). |
| 9 | **Feedback** | How much of each repeat comes back as the next one, 0 to 99% (50% to start with). At 0% you hear one repeat; near 99% they go on for a long time. Not used in Ping Pong. |
| 10 | **Crossfeed** | How much of each side's repeats is sent into the other side's delay, 0 to 99% (5% to start with). In Ping Pong it sets how long the repeats go on. |

### Modulation

| # | Control | What it does |
| ----- | ----- | ----- |
| 11 | **Modulation** | Switches the modulation on. It moves the delay time up and down a little, smoothly, so the repeats wobble in pitch. |
| 12 | **Phase shift** | On: the two sides wobble in opposite directions, for a wider sound. The change takes effect at the start of the next wobble. |
| 13 | **Depth** | How far the delay time moves, 0.1 to 5 ms (2 ms to start with). More depth, more pitch wobble. |
| 14 | **Rate** | How fast it moves, 0.1 to 3 times per second (0.1 Hz to start with). |

### Filters

Each of the four filters has an **on** switch, a **Freq.** knob (the cutoff frequency) and a **Quality** knob (Q,
0.01 to 1.4, 0.71 to start with). A higher Quality makes the filter's edge sharper, with a small bump at the cutoff.

| # | Filter | What it does |
| ----- | ----- | ----- |
| 15 | **High cut on** | Cuts the highs of what goes **into** the delay, 200 to 22000 Hz (7500 Hz to start with). Your dry signal stays as it is; every repeat is equally darker. |
| 16 | **Low cut on** | Cuts the lows of what goes into the delay, 20 to 2000 Hz (20 Hz to start with). Keeps bass and low chords from muddying the repeats. |
| 17 | **HCF on (FB)** | A high cut **inside the feedback loop**, 200 to 22000 Hz (7500 Hz). Each repeat goes through it again, so the repeats get darker one after the other. |
| 18 | **LCF on (FB)** | A low cut inside the feedback loop, 20 to 2000 Hz (20 Hz). The repeats get thinner one after the other. |

### On / off

| # | Control | What it does |
| ----- | ----- | ----- |
| 19 | **On / off switch** and light | Lever up and light on: the plugin works. Lever down: bypassed. The repeats fade out over 50 ms instead of stopping with a click, then your signal passes through at its own level. |

> [!NOTE] To check
> The panel picture and pins: from a Dwarf on firmware 1.14.0, build `5fd4c1c` (lever up = on).

## 4. Special features

### Ping Pong

With **Ping Pong** on, both inputs are mixed (each at −3 dB) and sent into the **left** delay only. From there the
repeats travel across: each left repeat is sent into the right delay, and each right repeat back into the left one, at
the **Crossfeed** level.

So in Ping Pong:

- **Crossfeed** does the job of feedback: it sets how long the bouncing goes on. **Feedback** is not used.
- The first repeat comes on the left after **Div. Ch. 1**. The next one comes on the right, **Div. Ch. 2** later. Set
  both to the same note value for even bounces, or different values for an uneven, galloping rhythm.
- A mono source works as well as a stereo one, since both inputs go to the same place.

> [!NOTE] Good to know
> This answers the question in the forum thread (#4): in Ping Pong, Feedback does nothing and Crossfeed does what
> feedback would do. This is by design.

### Tempo and tap tempo

In **MOD/Host** mode the delay follows the pedalboard's tempo. You set the tempo in the **Transport** control at the
bottom of the web interface, or with a tap tempo footswitch: assign the plugin's tempo to a footswitch and tap it. The
pedalboard's tempo can also come from an external MIDI device or from Ableton Link. See the MOD Wiki,
[Using Time Based Parameters](https://wiki.mod.audio/wiki/Tutorial:_Using_Time_Based_Parameters).

In **User** mode the delay ignores the pedalboard and uses the **User Tempo** knob, up to 1000 BPM. At such tempos the
delay times get very short, for slapback, doubling and comb-filter sounds.

> [!NOTE] To check
> On a unit: the name of the tempo parameter in the footswitch assignment list, and that tapping it changes **Cur.
> Tempo** in MOD/Host mode (forum #7 says it works).

### Trails

**Trails** has no switch on the panel. When it is on and you bypass the plugin, the delay stops taking in new sound
but lets the repeats already in it ring out. Your dry signal keeps its **Dry** level while they do, and the plugin goes
on working in the background.

When Trails is off (to start with), bypass fades the repeats out over 50 ms and lets your signal through unchanged.
When you switch the plugin on again, the delay starts empty: no old repeats come back. With Trails on, the repeats
still ringing when you switch it on again carry on.

> [!NOTE] To check
> On a unit: where Trails can be set (the plugin's settings, or as a footswitch), and that the repeats ring out on
> bypass.

### Repeats that stay under control

A limiter sits in the repeats, after the filters. When they get louder than about −1 dB it turns them down, so even
**Feedback** or **Crossfeed** near 99%, or a sharp filter Quality, does not make them run away into distortion.

## 5. Recipes

Starting points to try. Start from the values the plugin has when you add it, then change only what the recipe says.

> [!NOTE] To check
> These recipes were written from what the controls do. Nobody has listened to them yet.

### A classic dark echo

**Div. Ch. 1** and **Div. Ch. 2** at **1/4**, **Feedback** 40%, **Crossfeed** 0%, **Wet** −10 dB. Turn on **HCF on
(FB)** at about 2000 Hz. Each repeat is darker than the one before.

### Dotted-eighth rhythm delay

**Div. Ch. 1** and **Div. Ch. 2** at **1/8.**, **Feedback** 30%, **Wet** −6 dB, **Low cut on** at 200 Hz. Play
straight eighth notes and the repeats fill the gaps between them. Tap the tempo to the song.

### Wide stereo

**Div. Ch. 1** at **1/4**, **Div. Ch. 2** at **1/8.**, **Crossfeed** 20%. Turn on **Modulation** and **Phase shift**,
**Depth** 1.5 ms, **Rate** 0.5 Hz.

### Ping pong

Turn on **Ping Pong**. **Div. Ch. 1** and **Div. Ch. 2** at **1/8**, **Crossfeed** 60%. Raise Crossfeed for more
bounces.

### Slapback

**Tempo Mode** on **User**, **User Tempo** at 500 BPM (a quarter note is then 120 ms), **Feedback** 0%, **Wet** −6
dB. One short repeat right behind each note.

## 6. Tips

- **Start from Wet, not Feedback.** If the repeats are too loud, turn **Wet** down; if there are too many, turn
  **Feedback** down. They do different things.
- **High cut in the feedback loop** is what makes a delay sound "warm": try **HCF on (FB)** between 1500 and 4000 Hz.
- **Low cut on the input** keeps the repeats clear when you play low chords: 150 to 300 Hz.
- **Only the repeats you want.** With **Dry** at the bottom, only the repeats come out: useful in a parallel path
  where your dry signal goes another way.
- **Changing the note value while playing** glides the delay time to the new value, with a short pitch sweep in the
  repeats. Use it as an effect, or change values between phrases.

> [!NOTE] To check
> The pitch sweep when the note value or the tempo changes (the delay time glides to its new value, from the code).

## 7. Questions & answers

### I hear the repeats on one side only.

Outside **Ping Pong**, each side's delay hears its own input. With your source on input 1 only, connect it to input 2
as well, raise **Crossfeed**, or turn on **Ping Pong**.

### Feedback does nothing.

**Ping Pong** is on. In Ping Pong, **Crossfeed** sets how long the repeats go on.

### The delay time doesn't follow my tap tempo.

Check that **Tempo Mode** is on **MOD/Host**. In **User** mode the delay uses the **User Tempo** knob.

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
| Version | 0.2 |
| Author | Bollie (Thomas Ebeling) |
| Licence | GPL-3.0 |
| Forum | [Bollie Delay XT](https://forum.mod.audio/t/bollie-delay-xt-getting-out-of-beta/9208) |
