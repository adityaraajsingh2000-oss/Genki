#!/bin/bash
cd "$(dirname "$0")/.."; npx esbuild tools/camera_path.ts --bundle --platform=node --loader:.json=json --outfile=out/_cam.cjs --log-level=error && node out/_cam.cjs
