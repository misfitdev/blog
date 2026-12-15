---
title: "Overkill, Until It Wasn't"
date: 2026-12-14
section: liner-notes
topics:
  - daisy
  - security
description: "Daisy's security was over-engineered on purpose. Then December happened."
draft: true
---

[Daisy](https://misfitdev.github.io/daisy/) lets one keyboard, one mouse, and one clipboard drive all the Macs on your desk. Push the pointer off the edge of one screen and it shows up on the next. Copy on one, paste on another.

It runs on your local network, between your own machines. The security only had to be solid. It did not have to be absurd.

I made it absurd anyway. Partly because it was fun and interesting. Partly because I figured overkill bought a long runway: if the protection was way more than needed, it would stay more than needed for years.

Daisy 0.1.0 shipped on September 28. The runway turned out to be about nine weeks long.

## The overkill

Here's what Daisy was already doing, minus the jargon.

**Sealed envelopes.** Everything one Mac sends another, every keystroke, every pointer move, every clipboard copy, travels in a sealed, tamper-evident envelope. Somebody on the same Wi-Fi sees noise. If they change a byte, the envelope fails to open. If they record a message and replay it later, it's rejected, because every envelope is numbered and each number is used once.

On a home network, that already beats most of what people run.

**A key that can't leave the building.** Every Apple silicon Mac has a small vault chip, the Secure Enclave. Daisy has the chip make a key that never leaves it. Not to the disk, not to backups, not to iCloud. When two Macs connect, each one has its vault sign a note about this exact conversation, and the other side checks the signature against the one it remembered when you paired them.

That means copying Daisy's files from one Mac to another gets you nothing. The files point to a key that only exists inside the original Mac's chip. You can't clone a Mac's place in the group.

**A pairing code you can't guess from the couch.** To pair two Macs, one shows a six-digit code and you type it on the other. Someone sitting in the middle of that conversation gets exactly one guess per attempt: one in a million. They can't record the exchange and try codes later, because the code never travels over the network in any form they can test against. Daisy also only accepts five tries every ten minutes.

**Trust that expires.** By default, a Mac you haven't connected to in four days is forgotten, and you pair again with a new code. You can pick "until this session ends" or "forever," but forever is something you have to choose on purpose.

**Small groups.** A group holds at most eight Macs. Forget one, and every other Mac forgets it too.

**Invisible on the network.** Daisy announces itself on the local network so your Macs can find each other, but the announcement is a fresh random tag every time. Your own Macs recognize it. Anyone else learns nothing: not your name, not your Mac's name, not whether it's the same Mac they saw yesterday.

**Signed updates.** Updates are signed with a key that's separate from the one that signs the app, and Apple checks the app itself before it ever runs.

For something that moves a mouse pointer across a desk, every one of those was more than enough.

## Then December happened

On December 2, the NSA told the operators of US national security systems to move to post-quantum cryptography *immediately*, citing undisclosed discoveries by AI companies. Britain's cyber agency put out its own urgent guidance the same day.

On December 3, Google said Chrome will stop trusting certificate authorities that use a very common kind of key, P-256, starting March 15, 2027. Microsoft said Edge and Windows would follow.

On December 5, Anthropic and OpenAI confirmed in a joint statement that researchers at both companies, working with unreleased models, separately found weaknesses in some of the cryptography that protects the internet.

Nobody has published an attack, and nobody official has said "P-256 is broken." Cryptographers mean something stricter by "broken" than the rest of us do. But respected people in the field, Filippo Valsorda among them, think the whole family of 256-bit elliptic curves is "likely broken or significantly weaker than we thought." That family includes P-256 and its popular cousin, Curve25519.

If that word salad means nothing to you, here's the version that matters: **every lock in the house turned out to be the same brand.** The envelopes, the vault key, the pairing code, and the update signatures were all built on 256-bit elliptic curves. Different locks, same brand, and the brand just got recalled.

## What that meant for Daisy

| The lock | What it protects | What a weaker curve allows |
|---|---|---|
| Sealed envelopes | Keystrokes, clipboard, files | Record now, read later. Someone who saved your traffic could open it once the math falls. |
| The vault key | That a Mac is the Mac you paired | Copy the house key. Work out a Mac's key from its public half and pretend to be it. |
| The pairing code | That you paired with the Mac you meant to | Recover the code mid-pairing and slip into the group. |
| Update signatures | That an update came from me | Forge an update. Apple's separate check on the app still stands in the way, so this one is the least urgent. |

"Record now, read later" is the one that keeps me up. Your clipboard has had passwords, addresses, and half-written emails on it. Daisy keeps password-manager copies on the Mac where you made them, but everything else crossed the network. Encryption that's fine today isn't fine if the recording outlives it.

Overkill had a runway. It ran out.

## The redo

<!-- verify vs release -->
So Daisy's crypto got a review and a redo. Honestly, it was fun.

<!-- verify vs release -->
**New locks, from a different maker.** The post-quantum standards that NIST finalized are built on completely different math: lattices, not curves. (The names are ML-KEM for sealing envelopes and ML-DSA for signatures.) As of macOS 26, the Secure Enclave can make and hold these keys too. Daisy already required macOS 26, so nobody gets left behind.

<!-- verify vs release -->
**Belt and suspenders.** The new locks don't replace the old ones. They sit next to them. Every envelope is sealed twice, once the old way and once the new way, and every Mac signs with two vault keys, so an attacker has to break both kinds of math. The new math is younger, and this way a surprise in either one isn't enough.

<!-- verify vs release -->
**Pairing became a fingerprint.** The six digits are no longer a secret. They're a fingerprint of the conversation the two Macs are actually having. The new Mac shows six digits, and you type them on the Mac that's already in your group. If anyone is in the middle, the two Macs are having different conversations, so the fingerprints don't match and pairing stops. Each side commits to its half before seeing the other's, so an attacker can't hunt for a matching fingerprint either. It's still one chance in a million per try, but now none of it rests on curves. Bluetooth pairing and encrypted phone calls have used the same idea for years.

<!-- verify vs release -->
**The vault key still can't leave the building.** The new keys live in the same chip under the same rules. Copying Daisy's files to another Mac still gets you nothing, and that now holds even if the old math falls.

<!-- verify vs release -->
**A bonus bug.** While checking all this, I noticed the library behind Daisy's envelopes had its own advisory this month (GHSA-hxgq-9wwm-g797): a failed handshake that got retried could reuse a key in a way it shouldn't. The patched version is in the same release.

<!-- verify vs release -->
**Updates are last in line.** Sparkle, the update framework Daisy uses, doesn't support post-quantum signatures yet. Its maintainers are working on it. Until then, an update has to pass both the old signature and Apple's own code-signing check, and Daisy moves to the new signatures when Sparkle ships them.

<!-- verify vs release -->
**Everybody pairs once more.** New locks mean new keys, so every group pairs again one time after updating.

## Overkill is cheap

The parts that looked silliest, a key that can't be copied, trust that runs out on its own, groups capped at eight, didn't need redoing. They're why this was a redo and not a rescue. A forgotten Mac doesn't linger, a copied file doesn't become a working identity, and nothing old sticks around long enough to be dangerous.

I still think Daisy's security was more than a mouse-sharing app needed. I just don't think "more than needed" lasts as long as it used to.

## Sources

- [Daisy security model](https://github.com/misfitdev/daisy/blob/main/docs/security-model.md) and [trust docs](https://github.com/misfitdev/daisy/blob/main/docs/trust.md)
- [postquantum.com: 256-bit elliptic curves broken? What to do next](https://postquantum.com/security-pqc/256-bit-elliptic-curves-broken/)
- [Bitsight: Is NIST P-256 broken?](https://www.bitsight.com/blog/is-nist-p-256-elliptic-curve-broken)
- [Keyfactor: What happened to P-256 and other small curves?](https://www.keyfactor.com/blog/what-happened-to-p-256-and-other-small-curves/)
- [Apple: SecureEnclave.MLDSA65](https://developer.apple.com/documentation/cryptokit/secureenclave/mldsa65)
- [Sparkle: post-quantum signature verification support](https://github.com/sparkle-project/Sparkle/issues/2970)
