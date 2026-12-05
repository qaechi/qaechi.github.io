---
date:
  created: 2026-12-05T00:00:00+09:00
slug: security-threat-monitoring
image: assets/blog/security-threat-monitoring/og.png
title: "Security threat monitoring: what it means, and why noticing comes before blocking when AI automates attacks"
description: "Security threat monitoring counts attack signals and tells you when they look unusual. What we watch on a real Grafana setup, and how we respond."
authors: [taeyong]
categories: [Engineering]
tags: [security, monitoring, grafana, ssh, ai]
---

# Security threat monitoring: what it means, and why noticing comes before blocking when AI automates attacks

Security threat monitoring means counting the traces an attack leaves behind and telling a person when the numbers
stop looking normal. People also call it threat detection or security observability. It does a different job from
a firewall, which blocks things; more on that below.

<!-- more -->

This post is based on a security monitoring setup I built for a client's in-house system. A few dozen people use
it, and it handles money and personal data. Anything that could identify the client, and all IPs, are masked.

## How serious it has gotten

First, a look at what happened in the last three months.

**United States**

- **FBI, November 13, 2026:** a flash alert about ARTEX, an AI-driven intrusion tool. Some intrusions went from first contact to admin access in under three hours. [BleepingComputer](https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/)
- **CISA, November 30, 2026:** a warning that tools where AI agents walk through the attack steps on their own are being used against federal agencies and critical infrastructure. Its advice includes keeping logs where attackers can't tamper with them and watching for sudden bursts of activity or security tools being switched off. [TechTarget](https://www.techtarget.com/news/cisa-calls-for-faster-containment-of-agentic-ai-intrusions/876289/)

**South Korea**

- **Banks, October 3, 2026:** Shinhan, KB Kookmin, Hana and BNK Busan Bank were breached one after another. Shinhan alone lost data on about 25,000 customers, and security researchers pointed to a possible AI-driven intrusion tool. [Kukmin Ilbo](https://www.kmib.co.kr/article/view.asp?arcid=9000019467&code=11151100&sid1=eco)
- **Financial sector, November 6, 2026:** reported breaches grew to 40 incidents at 37 institutions, with about 473,000 personal records leaked. [News1](https://www.news1.kr/finance/general-finance/6343549)
- **HYBE, November 2, 2026:** internal documents leaked through a third-party document preview tool connected to its e-approval system. They included resident registration, passport and bank account numbers and medical information of current and former staff and partners. [ZDNet Korea](https://zdnet.co.kr/view/?no=20261102175121)

There's a pattern. Attacks got faster, the way in is often something you didn't build yourself, and the damage grows the later you notice.

## What security threat monitoring means

When people hear "monitoring" they think CPU and memory. Security monitoring uses the same tools to ask a
different question:

> Is someone touching this system in a way that isn't normal right now?

Two things have to be true for it to work.

- **Every attack technique needs a number.** Not "look when something feels off" but "look when it passes 20 in 10 minutes".
- **You also watch the thing that counts.** A zero while counting has stopped doesn't mean safe. It means you don't know.

Here's an example. Someone walks through document numbers one by one, trying to open other people's files. Most
tries fail, and each failure leaves a 404 or 403 line in the log. One line means nothing. Count them every five
minutes and draw a graph, and a line that sat at zero suddenly shoots up. That's the signal.

## Why notice first, block later

### AI made attacks cheap

You could already see this coming in a case Anthropic [published](https://www.anthropic.com/news/disrupting-AI-espionage) in November 2025: a hacking group used Claude Code against about thirty organizations, with AI doing 80–90% of the work. What stood out to me wasn't how clever it was. It was the price. When machines do the scouting and the retrying,
an attacker can sweep many targets instead of digging into one. A small company's unnamed server is now on that
list too.

A local attack case I was shown while designing this system looked the same: auth bypass, number guessing,
repeated lookups from rotating IPs, direct API calls. Nothing new. What changed is that it runs nonstop, from many
places, faster than any person watches.

No single control blocks all of that in advance. So I set the order like this:
**notice first, keep the evidence, then block.**

### On an in-house system, plain numbers are enough

On a public service, a 3 a.m. visit is nothing. On a system a few dozen employees use, it's a signal by itself.
That means fixed thresholds work fine without a fancy anomaly model, and that's an advantage for the defender.

![Attack signal row and trend graphs on the security screen](../../assets/blog/security-threat-monitoring/security-signals.png)

*One number per attack technique, and an alert threshold on each number.*

| Technique | Number on screen | Alert at |
|---|---|---|
| Breaking into logins | Auth failures + 403 | 50 in 10 min |
| Guessing IDs | 4xx on API paths with an ID | 20 in 10 min |
| Night-time automation | Requests outside business hours | 100 in 10 min |
| Spread-out lookups | Clients not seen in the last 30 days | 5 in 5 min |
| Direct API calls | API calls without a browser header | 20 in 10 min |
| Bulk exfiltration | Size of export responses | 50 MB in 1 hour |

"Direct API calls" is the one aimed at AI-driven automation. Browsers add a `Sec-Fetch-Site` header to every
request. A script calling the API directly usually doesn't. Employees only use a browser, so this sits near zero.
When it rises, someone is calling the API without going through the screens.

An alert isn't always an attack, of course. On the day I took the screenshot, the night-time alert was firing, and
that could just be overtime or a batch job. An alert means "go check", not "you're under attack".

I set the thresholds loose on purpose. When alerts fire too often, people end up muting them, and then you might as
well have no monitoring.

### Send numbers, not IPs

The question I spent longest on was what not to send.

The monitoring server is a single machine with 2 GB of memory. Tag metrics with IPs or user IDs and the data grows
with every user until the server falls over. On top of that, personal data piles up on the monitoring server.

So it only sends numbers, like "how many new clients". Who it was gets looked up in the raw logs after an alert.
The split looks like this:

- **Monitoring:** when, what, how much
- **Raw logs:** who

If the monitoring server is ever breached, all it loses is numbers.

### Attackers try the known holes first

When attacks are cheap, attackers open the cheapest door: vulnerabilities that are already public but not yet
patched. So the second row on the screen isn't about attacks at all. It's about the server itself.

![Server hygiene row: pending security updates, reboot required, failed SSH attempts, open ports, last collector run, PHP runtime](../../assets/blog/security-threat-monitoring/server-hygiene.png)

*Before anything gets in, count how many doors are open.*

- **Pending security updates:** an alert after three days.
- **Number of open ports:** an alert when it changes. It catches the debug port someone opened during a deploy and forgot.
- **PHP runtime:** this system doesn't use PHP, so if it shows up, that's the problem. The most dangerous program is the one you don't know is there.

Still, monitoring tells you exactly which door is open. It doesn't close it. If an alert doesn't come with "who, and by
when", it's just a record.

### A stopped counter is an alert too

If the security collector hasn't run for 20 minutes, an alert fires. The reason is simple: when counting stops,
every number reads zero, and zero looks calm. It's probably also the first thing an intruder would want to switch
off.

## Handling SSH brute force from around the world

![SSH brute force row: failed attempts per hour and top 10 source IPs](../../assets/blog/security-threat-monitoring/ssh-bruteforce.png)

*The second half of each source IP is masked.*

If port 22 is open to the internet, bots from all over the world will find the server, name or no name. The screen
above covers the 24 hours up to the afternoon of December 5, 2026.

- **Busiest hour:** 964 failed attempts from 19 IPs
- **One IP in one day:** 628 attempts
- **Last hour at capture time:** 92 attempts from 16 IPs

When I first brought this screen up, my reaction wasn't shock. It was "oh, so this is normal". Once a server is open
to the internet, these attempts are background noise that never stops. If you jump at every bit of it, you miss the
real incident.

Here's how I learned to read it:

| This | Means |
|---|---|
| 1,000 failures | Background noise. Watch the trend |
| 1 successful login at 3 a.m. | An incident. Check now |
| Log line count | Inflated. One attempt leaves 2–3 lines |
| Attempt count | The real number. One IP and port pair is one attempt |
| User name in the log | Typed by the attacker. Don't trust it |
| Many attempts, few IPs | A few stubborn bots |
| As many IPs as attempts | A distributed botnet. Blocking IPs won't help |
| Blocking IPs one by one | Never ends |
| Opening port 22 to admin IPs only | The actual fix |
| Auto-blocking IPs on every alert | Don't. Locking out staff is the bigger risk |
| Making an exception to a rule | Write down why, how far, and how to turn it off |

The last row comes from experience. The rule is "no IPs on metrics", but I made one exception and kept the top 10
SSH source IPs. I wanted to see which bots were coming until port 22 was narrowed. In return, I wrote down why, how
far it goes and how to switch it off, right in the config file. An exception nobody wrote down quietly becomes the
rule.

Once port 22 only opens to admin IPs, this panel should be empty. If a familiar IP shows up there, check the key
setup.

## Tools beyond Grafana

The setup is just three pieces:

- **Grafana:** screens and alerts
- **VictoriaMetrics:** stores the numbers
- **Grafana Alloy:** reads logs, turns them into numbers and ships them

It runs without Docker and uses about 1 GB on the 2 GB server. I first planned to add Loki for log search and Tempo
for request tracing, but dropped both to fit the server.

![Service status screen: external check, 5xx ratio, response time, certificate lifetime, security headers](../../assets/blog/security-threat-monitoring/service-overview.png)

*An outside probe connects every minute and also checks security headers and certificate expiry.*

That comes with a cost. You can't search raw logs on screen. You learn "something's off" right away, but "what
exactly happened" still means logging into the server and running grep.

With more room, these are worth adding:

| Tool | What it gives you | When to add it |
|---|---|---|
| Loki | Raw log search | When you keep grepping after alerts |
| Tempo, OpenTelemetry | Follow one request end to end | When you want to find slow requests on screen |
| ModSecurity + OWASP CRS | A free web firewall | When you need to stop SQL injection and scanners |
| CrowdSec | Blocks IPs other users have flagged | When some port has to stay open to the internet |
| Wazuh | Host intrusion detection, file tampering alerts | Several servers and audit requirements |
| auditd, osquery | Who ran which command | Several people log into the servers |
| Falco | Odd behavior inside containers | When you move to containers |
| Suricata, Zeek | Network traffic analysis | When you run the network edge yourself |
| ELK, OpenSearch | Full-text log search and analytics | When log analysis is the job. Needs a lot of memory |

My rule for picking a tool is one question: **does it show me something I can't see now?** Tools that show the
same numbers more nicely can wait.

## How it differs from firewalls and SIEM

| | Security monitoring | Firewall, WAF | SIEM |
|---|---|---|---|
| What it does | Counts, compares, alerts | Blocks what matches a rule | Collects and analyzes many logs |
| An attack it hasn't seen | Shows up when numbers jump | Gets through if no rule matches | Depends on the rules |
| Effort | Small | Small to medium | Large |
| Outcome | Alerts and evidence | Blocks | Investigations, audit reports |

None of them replaces the others. What happens after the firewall lets traffic in, an account taken over from an
allowed IP or an insider pulling data in bulk, is what monitoring has to catch.

## What the official guidance says

- **NIST, February 26, 2024:** the [Cybersecurity Framework 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) splits security work into six functions and keeps Protect and Detect apart. Even with blocking in place, you need a separate way to notice.
- **Anthropic, November 13, 2025:** while describing a case where AI did 80–90% of an attack, it argued the same abilities are needed for defense. If attacks move faster than people, noticing them can't rest on people's eyes alone.

## Check your own server right now

No monitoring stack needed. Stock Ubuntu commands will do.

### 1. How many SSH failures are coming in

Counts failures in the last hour. Dozens means port 22 is open to the internet.

```bash
journalctl -u ssh --since -1h | grep -c 'Failed password'
```

### 2. Who actually logged in

If you see an unknown IP or an odd hour, check it right away.

```bash
journalctl -u ssh --since -24h | grep Accepted
```

### 3. Is password login off

You want `no` on both.

```bash
sudo sshd -T | grep -E 'passwordauthentication|permitrootlogin'
```

### 4. Which ports are open

Only services you know should be there.

```bash
sudo ss -ltnp
```

### 5. Are security updates piling up

If it isn't zero, pick a day to apply them.

```bash
apt-get -s upgrade | grep '^Inst' | grep -ci security
```

### 6. How far the cloud firewall opens port 22

Not a command: check it in your cloud console. If port 22 allows `0.0.0.0/0`, narrow that before anything else.

## When an alert fires

Every alert message includes the screen to open, the command to run and the first step. Whoever gets paged at night
should be able to act without hunting for a document.

| Alert | First step |
|---|---|
| Auth failures spike | Find the source in the raw logs and consider blocking it |
| ID guessing spike | See which API it is and review its permission check |
| Direct API calls | If it's internal automation, add it to the allowlist. If not, go to the raw logs |
| Export spike | Find out who pulled it and consider ending the session |
| SSH failures spike | Look at the top 10 sources and review who port 22 allows |
| SSH login at 3 a.m. | Confirm it was them. If not, revoke the key and isolate the server |
| Security updates left 3 days | Apply outside business hours and check whether a reboot is needed |
| Collector stopped | Check cron and permissions. Don't trust the zeros in between |

And three things not to do:

- **Don't turn off a noisy alert.** Raising the threshold is fine. An alert you turn off never comes back on.
- **Don't auto-block IPs on every alert.** It does nothing against distributed bots, and if staff share an IP, the whole company gets locked out.
- **Don't pile raw logs and personal data onto the monitoring server.** You'd just be adding one more place that holds what you're trying to protect.

## In short

AI lets attackers knock on far more doors for far less effort. That doesn't mean a small system has to start by
buying expensive blocking gear. When I built these screens, the first three things I made sure of were:

- One number to count for each attack technique
- What to do when that number crosses a line
- An alert for when the watching itself stops

With those in place, you start to tell everyday noise apart from a real incident. And once you can, it gets
much clearer which tool is worth adding next.
