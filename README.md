# Palmer Penguins ETL

This pipeline reads a fixed 344-row Palmer Penguins CSV, skips records with missing or invalid body mass or missing grouping fields, converts grams to kilograms, and calculates the mean body mass and number of usable records for each species and island. Mean mass is reported to three decimal places. Missing values in fields the summary does not use are retained for the purposes of counting usable observations.

## Run with Docker

From the repository root, build the image and create the output folder.

```bash
docker build -t palmer-penguins-etl .
mkdir -p output
```

Run all three stages. No credentials or environment variables are required.

```bash
docker run --rm -v "$PWD/output:/app/output" palmer-penguins-etl
```

The CSV persists at `output/penguin_summary.csv` on the host. The sample run reads 344 records, rejects 2, and writes 5 summary rows. See [expected output](expected/penguin_summary.csv).

### Extra Credit: Run the published image

Version '0.1.0' is available on GitHub Container Registry. With Docker running, use these commands to download and run the pipeline without building the image locally: 

```bash
mkdir -p output
docker run --pull=always --rm -v "$PWD/output:/app/output" \
  ghcr.io/gabbyk1006/palmer-penguins-etl:0.1.0
```

The pipeline saves the result to `output/penguin_summary.csv` on your computer. Compare it with the [expected output](expected/penguin_summary.csv).

If the package is private, sign in with `docker login ghcr.io` using a GitHub account that has access to the package.

## Tests

```bash
docker run --rm palmer-penguins-etl python -m unittest discover -s tests -v
```

## Architecture

![Palmer Penguins ETL architecture](assets/palmer-penguins-architecture.png)

## Extra Credit: Run Metrics

After building the image, run this pipeline:

```bash
mkdir -p output
docker run --rm -v "$PWD/output:/app/output" palmer-penguins-etl
```
This was the output from my run:

```text
Read 344 records, rejected 2, wrote 5 summary rows to output/penguin_summary.csv in 0.002 seconds.
```
Each summary row represents one species-and-island group. Elapsed time may vary between runs.

## Credits and licensing

Data comes from [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/) by Allison Horst, Alison Hill, and Kristen Gorman. The dataset is available under CC0. The [CSV](https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv) is bundled for reproducibility.

The code uses the Python standard library. See [LICENSE](LICENSE) for the code license.
