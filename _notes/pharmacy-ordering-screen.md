# Night pharmacy ordering screen: design notes

These notes explain every decision behind the ordering screen concept, so you can talk about it confidently and rebuild it in Figma. (This folder starts with `_`, so it isn't published on the website.)

- Clickable prototype: https://ninaralsaed.github.io/prototype/pharmacy/ (German: add `?lang=de`)
- Source: `prototype/pharmacy/index.html`. Images on the case study: `img/pharm-ui-*.png`

Honesty note: Claude built this concept for you. The site calls it "a concept" and doesn't say "by me". If you rebuild it in Figma and test it, it becomes your work and you can say so.

---

## 1. The problem it solves

Your test stage said what was missing: *"an ordering screen for customers and a way to keep the pharmacist in the loop."* So the screen has two jobs:

1. Let **Phyllis** order alone, at night, at a window.
2. Keep **Creed** in control without bringing back the constant task-switching that was burning him out.

## 2. Who it's designed for (from your own research)

| Persona | What the research said | What the design does about it |
|---|---|---|
| Phyllis, 68 | Limited fine motor control after a stroke; fiercely independent; needs an easy handover | Huge touch targets (rows ≥ 96 px, buttons 76–100 px tall); one decision per screen; nothing to type; a "Larger text" toggle; she never *needs* staff to finish an order |
| Creed, 62 | Night-shift fatigue; task-switching overload; anxious about liability when a machine is involved | He gets **one** step per order (the check), not five; every order still passes through him, which answers the liability worry; customers can call him from any screen, so he's not surprised |

## 3. The user flow

```
Start → Prescription or not?
          ├─ Yes → Insert e-card → Prescriptions (pre-selected) ─┐
          └─ No  → Choose a topic → Choose a product ────────────┤
                                                                 ↓
                         Check order → Pay by card → Pharmacist check → Collect at window → Done
```

Four numbered steps ("Step 1 of 4" and so on), so people always know how far they are.

## 4. Decision by decision (what to say in an interview)

**One decision per screen.**
Every screen asks exactly one question. This cuts down how much people have to keep in mind, which matters at night, when tired or unwell, and for older users. It's also why there are more screens rather than fewer, busier ones.

**Big targets and fixed positions.**
Primary buttons are 84–100 px tall, much more than the usual 44–48 px minimum, because of Phyllis's motor control. *Back* is always bottom-left and *Continue* is always bottom-right, so people don't have to look for them, and the two are far apart so they're never tapped by mistake.

**The e-card instead of typing.**
In Austria, e-prescriptions are attached to the e-card. Reading the card means Phyllis doesn't type anything, and her prescriptions arrive **already selected**. She removes what she doesn't want instead of having to find what she does. Defaults do the work.

**Prescription or not as the first question.**
It splits the two very different journeys straight away, and it's a question everyone can answer instantly.

**"Talk to the pharmacist" on every screen.**
This is a safety net. A kiosk can't answer everything, and the fear of getting stuck stops people from trying. It's in the top bar, in the highlight colour, so it's always findable but never in the way of the main task.

**The pharmacist check as a visible step.**
Instead of hiding the human approval, the screen shows it: "Creed checks that your medicines are safe to take together." This builds trust, because people see that a person is involved. It also explains the wait, and a progress bar plus "you don't need to do anything" keeps the waiting calm.

**Connecting the screen to the physical window.**
The last screen uses an arrow and an illustration to point *down* to the real window, and says the window opens when the box arrives and closes by itself. The screen's job at the end is to direct attention to the physical object. This kind of hardware and interface link is exactly what KISKA works on, like the KTM dashboard or Loxone.

**No time pressure.**
No countdowns while choosing. Only the final "Get well soon" screen resets by itself, so the next person doesn't see the previous customer's order, which is also a privacy decision.

**Plain language and two languages.**
Short sentences, no pharmacy jargon, German and English on the start screen. Your VR persona Pam was still learning German. The same reasoning applies here.

**Visual style.**
A calm, high-contrast, neutral palette, with one dark green for "go" actions (green means proceed, and red was avoided because it reads as danger or error). The red "A" is the Austrian pharmacy sign, so the kiosk is instantly recognisable as a pharmacy at night.

## 5. What I'd test next (and what to say when asked)

Test with 3–5 people aged 60+ (grandparents, neighbours), on a tablet held at standing height. Give them two tasks: "collect your prescription" and "buy something for a sore throat".

Watch for:
- Do they find "Talk to the pharmacist" when stuck?
- Do they understand the prescriptions are already selected?
- Does anyone miss the card slot or the window?
- How long is "too long" for the pharmacist check?

Write down one thing to change, change it, and you have a real **test → iterate** story, which KISKA's posting asks for.

## 6. Rebuilding it in Figma (suggested)

1. Make a 1024 × 768 frame. Create components: Top bar, Big choice, Product row (checked / unchecked), Primary button, Back button, Note.
2. Font: DM Sans. Colours: background #F7F5EF, card #FFFFFF, text #1D2433, secondary text #5B6475, lines #DCD8CC, go #0F5E5A, tint #E3EFE9, pharmacy red #C8102E.
3. Build the 10 screens from the flow above, then prototype them with "On tap → Navigate to".
4. Put your Figma screenshots in place of `img/pharm-ui-*.png` and ask Claude to update the text to say "I designed…".
