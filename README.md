# pdf-versions

Find earlier saved versions hidden inside a PDF, and write each one out as its own file.

## Incremental saves

Many PDF editors do not rewrite the whole file when you save it. They add the changes to the end of the file instead. This is called an *incremental update*. The earlier versions stay in the file unchanged, and a PDF viewer only shows the newest one.

Each save ends with a `%%EOF` marker. A file saved three times usually has three `%%EOF` markers, and cutting the file just after each marker gives you each version as a working PDF.

A linearised ("fast web view") file has one extra `%%EOF` near the start that is not a version. Both scripts allow for this.

## Why it matters for redaction

If text is removed, covered or redacted and the file is then saved incrementally, the original text is still in the file. Anyone can cut the file at an earlier `%%EOF` and open the version from before the redaction. The newest version can look properly redacted while an earlier one still holds the full text.

So before you publish or send a redacted PDF, check how many saved versions it has. If it has more than one, check the earlier ones, or remove them (see below).

## Usage

### Python (Windows, macOS, Linux)

Needs Python 3. No other packages.

```sh
python3 pdf_versions.py file.pdf                 # count saved versions
python3 pdf_versions.py --extract file.pdf       # also write file_version1.pdf, file_version2.pdf, ...
python3 pdf_versions.py a.pdf b.pdf              # several files at once
```

On Windows, use `py` instead of `python3`.

### PowerShell (Windows, no install needed)

1. Open PowerShell (Start menu, type "PowerShell").
2. Open [`pdf-versions.ps1`](pdf-versions.ps1), copy the whole function, paste it into the PowerShell window and press Enter.
3. Run:

```powershell
Get-PdfVersions C:\path\to\file.pdf             # count saved versions
Get-PdfVersions C:\path\to\file.pdf -Extract    # also write file_version1.pdf, file_version2.pdf, ...
```

The function lasts until you close the window. Pasting it avoids PowerShell's script execution policy, so it works without admin rights.

Example output:

```
file.pdf: 3 saved version(s)
  wrote file_version1.pdf
  wrote file_version2.pdf
  wrote file_version3.pdf
```

Extracted files are written next to the original. The last one is the version a viewer normally shows. With only one version, nothing is written.

## Try it

[`examples/sample.pdf`](examples/sample.pdf) is a made-up one-page PDF that was saved three times. A viewer shows only "Version 3: the final text".

```sh
python3 pdf_versions.py --extract examples/sample.pdf
```

```
examples/sample.pdf: 3 saved version(s)
  wrote examples/sample_version1.pdf
  wrote examples/sample_version2.pdf
  wrote examples/sample_version3.pdf
```

Open `sample_version1.pdf` and you will see "Version 1: the original text, before redaction". That text is still inside `sample.pdf` even though version 2 replaced it with "[redacted]".

The sample is built from scratch by [`examples/make_sample.py`](examples/make_sample.py), so you can check what it contains or rebuild it.

## Limits

These scripts only cut the file at each `%%EOF`. They do not parse the PDF. A count above one is a strong sign of incremental saves, but:

- A file can have content that is no longer used and still sits inside the newest version (for example, after some "optimise" tools). These scripts will not find it.
- An unusual or damaged file can have stray `%%EOF` markers that are not versions.

For a deeper look, use a full PDF tool such as `qpdf` or the one below.

## Removing earlier versions

In Adobe Acrobat Pro, open the PDF and choose the Redact tool:

1. If the file has redaction marks, click **Apply**. In the "Apply redactions" box, leave "Remove metadata and hidden document info" switched on and click **Confirm**.
2. Click **Sanitize Document** in the redaction toolbar, then **Remove all**.
3. Save under a **new** file name with **Save As**.

Then run this tool again on the new file. It should report 1 saved version.

It is untested whether the "Remove metadata and hidden document info" switch alone removes earlier versions. Running Sanitize Document and then checking again with this tool makes sure they are gone.

Any tool that rewrites the whole file also removes earlier versions, for example `qpdf in.pdf out.pdf`. This does not remove hidden data the way Sanitize does, and it does not apply redactions.

## Related tools

[pdfresurrect](https://github.com/enferex/pdfresurrect) is an established open-source tool that does the same job and more. Use it if you can install it. This repo is a minimal alternative for people who cannot install software: a short Python script, and a PowerShell function you can paste into a window on any Windows machine.

## Licence

[MIT](LICENSE)
