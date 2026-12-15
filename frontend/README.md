# LIMS frontend

This directory contains the React + TypeScript single-page application for LIMS. The complete project guide, local setup, deployment notes, and production-readiness status are in the [root README](../README.md).

## Run locally

Create `frontend/.env.local` with the Django API origin:

```env
REACT_APP_API_BASE_URL=http://127.0.0.1:8000
```

Then, from this directory:

```powershell
npm ci
npm start
```

## Commands

| Command | Purpose |
| --- | --- |
| `npm start` | Start the development server at `http://localhost:3000` |
| `npm test` | Run the React test runner |
| `npm run build` | Create an optimized production build in `build/` |
| `npm exec cap sync android` | Copy the built web app and Capacitor configuration into Android |

`REACT_APP_API_BASE_URL` is embedded at build time. Set it to the deployed Django API origin before creating a production build.
