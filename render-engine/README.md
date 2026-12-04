# Render engine

The current Remotion entry point is `src/index.tsx`. `npm run render` renders the existing `CDS-Demo` smoke composition. GitHub Actions reads its workflow from `.github/workflows/render.yml` and publishes the demo MP4 as an artifact when the workflow succeeds.

For production work, use the timestamped edit decisions to build the composition or FFmpeg timeline. Remotion can animate frame-based graphics and FFmpeg can handle source prep, compositing where suitable, audio processing and export. Use the [MP4 checks](../quality-control/RENDER_CHECKLIST.md) on the final export.
