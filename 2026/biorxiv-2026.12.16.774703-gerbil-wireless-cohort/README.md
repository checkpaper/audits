# Ultrasonic call-and-response in gerbils (bioRxiv 2026.12.16.774703): consistency check

The wireless auditory cortex recordings come from six animals in the Results, the Methods summary and Supplemental Figure 6, but the implantation paragraph in the Methods says four gerbils were implanted. Two in-text citations also carry a year that differs from the reference list.

## Paper

- Title: A cortical basis for ultrasonic call-and-response in gerbils
- bioRxiv: [10.64898/2026.12.16.774703v1](https://www.biorxiv.org/content/10.64898/2026.12.16.774703v1) (the version checked, sha256 `8218f849…c55ead87e`)
- CheckPaper report: [checkpaper.app/r/v2tquryrxs](https://checkpaper.app/r/v2tquryrxs)

Pages below are PDF pages.

## Findings

1. Number of implanted animals. Results, p. 5: "gerbils were implanted with 64-channel silicon probes and wireless recordings (n=6) were obtained". Methods, p. 8: "Neural analyses included 22 sessions across six animals". Supplemental Figure 6 (p. 29): decoders "trained separately for six gerbils". Methods, p. 12: "4 gerbils (2M, 2F) between the ages of P65–P125 were chronically implanted in core left AC with a 4-shank 64-channel silicon probe". Six and four cannot both describe the same cohort.
2. Citation years. The text cites "Carruthers et al., 2015" (pp. 2 and 6), and the only Carruthers entry in the reference list is Carruthers, Natan and Geffen (2013), J Neurophysiol 109, 1912–1927. The text cites "Ryan, 1979" (p. 2), and the reference list has Ryan, A., 1976, J Acoust Soc Am 59, 1222–1226.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.16.774703v1, checks its hash, quotes the four sentences on the cohort size, and compares the cited years for Carruthers et al. and Ryan with the reference list.

## Status

Asked the corresponding author by email on 2026-12-31.

## Author response

None yet.
