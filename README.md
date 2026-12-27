<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="assets/hero-phone-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-phone.svg">
  <img src="assets/hero.svg" alt="Shivaganesh Gajavelli. Full-stack and AI engineer who ships." width="100%">
</picture>

I'm the co-founder and CTO of [Next360](https://next360.in), where I lead a team of 12 building a multi-vendor organic marketplace. I'm also a freelance developer, building web, mobile and AI products for clients since 2024.

I work mostly in Python and TypeScript, on the parts where mistakes cost money: payments, stock, permissions, and the rules around an LLM.

**Based in** Hyderabad, India (UTC+5:30) · **Open to** remote full-stack and AI engineering roles worldwide

<a href="https://linkedin.com/in/shivaganesh-gajavelli/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/linkedin-still.svg"><img src="assets/linkedin.svg" alt="LinkedIn" height="46"></picture></a>&nbsp;
<a href="https://next360.in"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/next360-still.svg"><img src="assets/next360.svg" alt="next360.in" height="46"></picture></a>

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="assets/stats-phone-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/stats-still.svg">
  <source media="(max-width: 640px)" srcset="assets/stats-phone.svg">
  <img src="assets/stats.svg" alt="Team of 12 led at Next360. 84 Expo screens built. 2,600+ tests across six projects. About 30 early customers." width="100%">
</picture>

## Products

The code for these is private. I'm happy to walk through any of them on a call.

**Next360** · Organic marketplace<br>
One order can hold products from several vendors, so each order is split per vendor, with separate delivery, refunds and payouts. I built the customer and delivery apps (84 screens) and lead work on the API (44 controllers, 54 database models).<br>
<sub>NestJS · Prisma · PostgreSQL · Redis · Expo · Next.js · Razorpay</sub>

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="assets/flow-phone-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/flow-still.svg">
  <source media="(max-width: 640px)" srcset="assets/flow-phone.svg">
  <img src="assets/flow.svg" alt="How a Next360 order works: one order is split per vendor, and each vendor has its own delivery, refund and payout." width="100%">
</picture>

**Slixo** · Billing and inventory for Indian pharmacies and retailers<br>
Every invoice posts to a double-entry ledger, and the earliest-expiring batch is sold first. It has 1,026 passing unit tests, daily backups and a weekly restore test.<br>
<sub>Next.js · NestJS · Prisma · PostgreSQL</sub>

**Nayak** · News desk for public offices<br>
Collects public sources every 3 hours, removes duplicate stories with embeddings, tags each one to a district and representative, and summarises it with Gemini.<br>
<sub>FastAPI · PostgreSQL · Gemini · React · Expo</sub>

**AI phone receptionist** · Pilot build for clinics, starting in Telugu<br>
Fixed rules run before the LLM, so emergency replies are never generated. Questions it can't answer become a callback.<br>
<sub>Python · Pipecat · Sarvam · Gemini · Plivo</sub>

**SlickSEO** · SEO automation, pre-launch<br>
Applies safe fixes by itself and holds risky changes until the client approves them.<br>
<sub>Next.js · Supabase · Inngest · n8n</sub>

**Proctored exams** · Internal tool for developer hiring<br>
The server holds the timer, code runs in a sandbox, and hidden tests never reach the browser.<br>
<sub>FastAPI · SQLAlchemy · WebSockets</sub>

## Front-end studies

Landing pages for made-up brands, built in Next.js to practise layout, type and motion. Click one for its code.

<p align="center">
  <a href="https://github.com/shivaganeshdev/arjun-photography"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/arjun-photography-still.svg"><img src="assets/arjun-photography.svg" alt="Arjun Studio, product photographer. Open the code." width="49%"></picture></a>
  <a href="https://github.com/shivaganeshdev/aura-interiors"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/aura-interiors-still.svg"><img src="assets/aura-interiors.svg" alt="Aura Interiors, interior design studio. Open the code." width="49%"></picture></a>
  <a href="https://github.com/shivaganeshdev/auracare-maternity"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/auracare-maternity-still.svg"><img src="assets/auracare-maternity.svg" alt="AuraCare, maternity clinic. Open the code." width="49%"></picture></a>
  <a href="https://github.com/shivaganeshdev/astrix"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/astrix-still.svg"><img src="assets/astrix.svg" alt="Astrix, space manufacturing. Open the code." width="49%"></picture></a>
</p>

## Stack

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="assets/stack-phone-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/stack-still.svg">
  <source media="(max-width: 640px)" srcset="assets/stack-phone.svg">
  <img src="assets/stack.svg" alt="FastAPI, NestJS, Next.js, React, Expo, PostgreSQL, Prisma, Redis, Gemini, OpenAI, Claude, Pipecat, Docker" width="100%">
</picture>

- **Backend:** FastAPI, NestJS, Node.js, PostgreSQL, Prisma, SQLAlchemy, Redis, BullMQ
- **Web and mobile:** React, Next.js, Expo / React Native, Tailwind CSS
- **AI:** Gemini, OpenAI and Claude APIs, Ollama, embeddings, ChromaDB, Pipecat
- **Delivery:** Docker, GitHub Actions, Vercel, Supabase, Turborepo
