# Reprocess existing 1H spectra with a template

Use this mode only when an appropriate `.mnp` processing template has been separately prepared and supplied. Its scientific settings must fit the input experiments; this package does not supply a universal template. Open/import the experiments in Mnova 17.0.1 first and save a native copy before reprocessing.

Use Mnova's embedded **Tools > Run Script Python** panel, loading a `.py` file through its load button. The Mnova modules below belong to that interpreter, not a system Python installation. Python is preferred over Mnova's deprecated JavaScript engine.

This complete example adapts the [official processing-template example](https://mestrelab.com/downloads/mnova/manuals/latest/python-processing-templates.html), adding skip/failure reporting. Save it as a Python file, replace the absolute template path and load it in the panel. No working-directory convention is required. It traverses pages but processes only the **active spectrum** in each qualifying NMR item; it does not promise every trace of a stack.

```python
from MnovaDocument import DocumentPlugin
from MnovaNMR import NMRItem, NMRProcessingTemplate

TEMPLATE_PATH = r"C:\NMR\templates\appropriate_1H.mnp"  # replace

def main():
    document = DocumentPlugin().activeDocument
    if document is None:
        print("No active document found.")
        return

    processed = skipped = failed = 0
    for page_number, page in enumerate(document.pages(), 1):
        for item in page.items():
            label = f"Page {page_number}, item {item.name}"
            if item.name != "NMR Spectrum":
                print(f"Skipped {label}: not a recognized NMR item")
                skipped += 1
                continue
            try:
                spectrum = NMRItem(item).activeSpectrum
                if spectrum is None:
                    print(f"Skipped {label}: no active spectrum")
                    skipped += 1
                    continue
                if not (spectrum.lastD == 1
                        and spectrum.coords[1].nucleusStr == "1H"):
                    print(f"Skipped {label}: not 1D 1H")
                    skipped += 1
                    continue
                proc = spectrum.getProcessingTemplate()
                if proc.open(TEMPLATE_PATH) != NMRProcessingTemplate.OK:
                    print(f"Template load failed for {label}: {TEMPLATE_PATH}")
                    failed += 1
                    continue
                spectrum.setProcessingTemplate(proc)
                spectrum.process()
                processed += 1
                print(f"Processing call returned for {label}; inspect spectrum")
            except Exception as exc:
                failed += 1
                print(f"Failed {label}: {exc}")
    print(f"Processing calls returned: {processed}; skipped: {skipped}; "
          f"failed: {failed}")

if __name__ == "__main__":
    main()
```

Dimensions use **one-based** `coords[d]` indexing: `coords[1].nucleusStr` with `lastD == 1` selects a 1D proton spectrum. The item-name check follows the documented example; an item not named **NMR Spectrum** is skipped. Inspect skipped items rather than assuming they were processed.

Template loading must return **NMRProcessingTemplate.OK** before setting it. The subsequent calls mutate the existing spectrum in the active document. Processing-call counts mean only that the calls returned, not that referencing, baseline, integration or assignments are correct. Failures can leave earlier spectra changed; inspect the document before rerunning.

Review the panel output and each processed spectrum. A zero returned-call count means no processing call completed normally: check the active document, item names, dimensionality, nuclei and failure messages. A failed call may still have changed its spectrum. Return to the common workflow for reference/baseline checks, integration, multiplet review, native saving and exports. This example performs no import, integration, assignment or export automation.
