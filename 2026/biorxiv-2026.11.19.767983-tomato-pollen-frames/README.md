# Tomato pollen heat-stress phenotyping (bioRxiv 2026.11.19.767983): consistency check

The imaging interval in the Methods does not match the frame counts given two pages later.

## Paper

- Title: High-throughput phenotyping reveals natural variation in tomato pollen responses to heat stress
- bioRxiv: [10.64898/2026.11.19.767983v1](https://www.biorxiv.org/content/10.64898/2026.11.19.767983v1) (the version checked, sha256 `ca1dd1f7…97bcc`)
- CheckPaper report: [checkpaper.app/r/qakpqdyp45](https://checkpaper.app/r/qakpqdyp45)

## Finding

Methods p. 14: "We acquired images of germinating pollen every two minutes for two hours, beginning 15 minutes after PGM addition."

Methods p. 17: "Because time series were acquired using two cameras operating at different frame rates, sequences from camera 2 (66 frames per time series) were rescaled by linear interpolation to match the frame number of camera 1 (83 frames per time series)."

- One frame every 2 min for 120 min gives 61 frames, for either camera.
- 83 frames over 120 min are 1.46 min apart, and 66 frames are 1.85 min apart. At 2 min apart, 83 frames would span 164 min and 66 frames 130 min.
- p. 17 also says the two cameras ran at different frame rates, while p. 14 gives a single interval.

So either the interval or the duration on p. 14 does not describe the image series that were analysed. Germination and growth times in the Results are given in minutes, so the interval per camera decides how frame numbers convert to time.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.11.19.767983v1, checks its hash, finds the quoted sentences on pp. 14 and 17, and recomputes the frame counts and intervals.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
