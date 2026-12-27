<img src="assets/banner.png" alt="Shivaganesh Gajavelli. Full-stack and AI engineer who ships." width="100%">

I'm the co-founder and CTO of [Next360](https://next360.in), where I lead a team of 12 building a multi-vendor organic marketplace. I've also freelanced since 2024, building web, mobile and AI products for clients.

I work mostly in Python and TypeScript, on the parts where mistakes cost money: payments, stock, permissions, and the rules around an LLM.

**Based in** Hyderabad, India (UTC+5:30) · **Open to** remote full-stack and AI engineering roles worldwide · [LinkedIn](https://linkedin.com/in/shivaganesh-gajavelli/)

## Products

The code for these is private. I'm happy to walk through any of them on a call.

**Next360** · Organic marketplace<br>
One order can hold products from several vendors, so each order is split per vendor, with separate delivery, refunds and payouts. I built the customer and delivery apps (84 screens) and lead work on the API (44 controllers, 54 database models).<br>
<sub>NestJS · Prisma · PostgreSQL · Redis · Expo · Next.js · Razorpay</sub>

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

Landing pages for made-up brands, built in Next.js to practise layout, type and motion. The code is public.

<table>
  <tr>
    <td width="50%"><a href="https://github.com/shivaganeshdev/arjun-photography"><img src="assets/arjun-photography.webp" alt="Arjun Studio landing page" width="100%"></a><br><a href="https://github.com/shivaganeshdev/arjun-photography">Arjun Studio</a>, product photographer</td>
    <td width="50%"><a href="https://github.com/shivaganeshdev/aura-interiors"><img src="assets/aura-interiors.webp" alt="Aura Interiors landing page" width="100%"></a><br><a href="https://github.com/shivaganeshdev/aura-interiors">Aura Interiors</a>, interior design studio</td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/shivaganeshdev/auracare-maternity"><img src="assets/auracare-maternity.webp" alt="AuraCare landing page" width="100%"></a><br><a href="https://github.com/shivaganeshdev/auracare-maternity">AuraCare</a>, maternity clinic</td>
    <td width="50%"><a href="https://github.com/shivaganeshdev/astrix"><img src="assets/astrix.webp" alt="Astrix landing page" width="100%"></a><br><a href="https://github.com/shivaganeshdev/astrix">Astrix</a>, space manufacturing</td>
  </tr>
</table>

## Stack

- **Backend:** FastAPI, NestJS, Node.js, PostgreSQL, Prisma, SQLAlchemy, Redis, BullMQ
- **Web and mobile:** React, Next.js, Expo / React Native, Tailwind CSS
- **AI:** Gemini, OpenAI and Claude APIs, Ollama, embeddings, ChromaDB, Pipecat
- **Delivery:** Docker, GitHub Actions, Vercel, Supabase, Turborepo
