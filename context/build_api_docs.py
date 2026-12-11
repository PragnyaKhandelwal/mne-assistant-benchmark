"""Build per-question documentation context from the installed MNE-Python.

For each question, writes context/api_docs/<id>.md with the API reference (signature
and docstring) of every MNE function, class or method named in that question's prompt
or grading criteria. This is "oracle" retrieval: the relevant reference pages are always
included, so results are an upper bound for giving a model documentation, not a test of
a realistic retrieval system.

Run with the pinned MNE (see requirements.txt), so the text matches the scored version:

    .venv/Scripts/python.exe context/build_api_docs.py

Then collect with the context prepended to each prompt:

    python collect.py --model <model> --name <name> --context context/api_docs
"""

import inspect
from pathlib import Path

import mne

OUT = Path(__file__).parent / "api_docs"

# Names taken from each question's prompt and criteria (questions/<id>/question.toml).
# Where a question names no function (q003, q011), the object it is about is used.
DOCS = {
    "q001": ["mne.find_events"],
    "q002": ["mne.io.Raw.set_eeg_reference"],
    "q003": ["mne.preprocessing.ICA"],
    "q004": ["mne.Epochs.filter"],
    "q005": ["mne.io.read_raw_bdf", "mne.find_events"],
    "q006": ["mne.EpochsArray"],
    "q007": ["mne.io.Raw.resample", "mne.find_events"],
    "q008": ["mne.read_evokeds", "mne.grand_average"],
    "q009": ["mne.annotations_from_events"],
    "q010": ["mne.add_reference_channels", "mne.io.Raw.set_eeg_reference"],
    "q011": ["mne.io.Raw.set_eeg_reference"],
    "q012": ["mne.preprocessing.annotate_muscle_zscore", "mne.Epochs"],
    "q013": ["mne.Epochs", "mne.Epochs.get_data"],
    "q014": ["mne.io.Raw.get_data"],
    "q015": ["mne.stats.permutation_cluster_1samp_test", "mne.stats.permutation_cluster_test"],
    "q016": ["mne.extract_label_time_course"],
    "q017": ["mne.Epochs", "mne.compute_raw_covariance"],
    "q018": ["mne.Epochs"],
    "q019": ["mne.channels.make_standard_montage"],
    "q020": ["mne.io.Raw.filter", "mne.io.Raw.plot"],
    "q021": ["mne.stats.spatio_temporal_cluster_1samp_test", "mne.channels.find_ch_adjacency"],
    "q022": ["mne.minimum_norm.compute_source_psd_epochs"],
    "q023": ["mne.io.Raw.compute_psd", "mne.Epochs.compute_psd"],
    "q024": ["mne.channels.make_standard_montage", "mne.io.Raw.set_montage"],
}


def resolve(name):
    obj = mne
    for part in name.split(".")[1:]:
        obj = getattr(obj, part)
    return obj


def render(name):
    obj = resolve(name)
    try:
        sig = str(inspect.signature(obj))
    except (TypeError, ValueError):
        sig = "(...)"
    doc = inspect.getdoc(obj) or ""
    return f"## {name}{sig}\n\n{doc.strip()}\n"


def main():
    OUT.mkdir(exist_ok=True)
    for qid, names in DOCS.items():
        qdir = next((Path(__file__).parent.parent / "questions").glob(qid + "_*"))
        text = (
            f"<!-- API reference from MNE-Python {mne.__version__}, "
            f"built by context/build_api_docs.py -->\n\n"
            + "\n\n".join(render(n) for n in names)
        )
        (OUT / f"{qdir.name}.md").write_text(text, encoding="utf-8")
        print(f"{qdir.name}: {len(text):6d} chars (~{len(text) // 4} tokens)")


if __name__ == "__main__":
    main()
