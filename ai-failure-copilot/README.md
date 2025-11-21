## Overview

ForeSight is a [Next.js](https://nextjs.org) 16 application that analyzes structured logs, generates root-cause insights via a lightweight RAG workflow, and exposes helper API routes under `app/api`. The UI is built with the App Router, Tailwind 4, and Recharts.

## Prerequisites

- Node.js **≥ 18.18** (Next.js 16 requirement)
- npm 9+ (ships with Node 18)  
Optional: pnpm, yarn, or bun if you prefer those CLIs.

## 1. Install dependencies

```bash
npm install
```

The install will pull both runtime dependencies and the type packages brought in for `papaparse` and `string-similarity`.

## 2. Run the development server

```bash
npm run dev
```

Then browse to [http://localhost:3000](http://localhost:3000). Edits under `src/app` hot-reload automatically.

## 3. Lint, test, and type-check

```bash
npm run lint    # ESLint (Next.js config)
npm run build   # Includes TypeScript checking
```

> **Tip:** On Windows/OneDrive you may occasionally see `EPERM ... .next\*` errors when rebuilding. Removing the `.next` directory (`Remove-Item -Recurse -Force .next`) before re-running `npm run build` resolves locked-file issues.

## 4. Production build & start

```bash
npm run build   # Generates the optimized bundle
npm run start   # Serves the build on port 3000
```

## Available scripts

| Script | Purpose |
| ------ | ------- |
| `npm run dev` | Local dev server with hot reload |
| `npm run lint` | ESLint (Next.js rules) |
| `npm run build` | Production bundle + TypeScript checks |
| `npm run start` | Run the built app |

## Environment

The current codebase does not require custom environment variables. API routes operate entirely on request payloads.

## Troubleshooting

- **Type declarations:** Ensure `@types/papaparse` and `@types/string-similarity` are installed (see `package.json`).
- **ECMAScript target:** TypeScript must target at least `ES2018` for named capture groups; this is already configured in `tsconfig.json`.
- **Stale `.next` directory:** Delete it if builds fail on Windows due to locked files.

## Learn more

- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS v4 Preview](https://tailwindcss.com)
- [Vercel Deployment Guide](https://nextjs.org/docs/app/building-your-application/deploying)
