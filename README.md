# Face Dataset Tools

Build consent manifests and leakage-free subject splits for face datasets you own.

Part of the **Vision Labs** collection: small, auditable, local-first computer-vision tools.

## Consent, privacy and scope

This project is **local-first** and designed for images you are allowed to process.
It does not scrape the web, identify strangers, or upload data anywhere.

- Use only with informed, revocable consent from every subject.
- Keep embeddings and metadata on hardware you control.
- Run `face-bias-audit` before using any threshold on real people.
- Do not use this project for covert surveillance, law-enforcement targeting,
  or decisions that affect a person's rights, safety, or access to services.

## Install

```bash
pip install -e ".[test]"
```

## Quick start

```python
from face_dataset_tools.dataset import ConsentRecord, DatasetManifest

manifest = DatasetManifest()
manifest.add(ConsentRecord.create("alice", "photos/alice_01.jpg"))
train, test = manifest.split_by_subject(0.2)
```



## Test

```bash
pytest -q
```

## License

MIT — see [LICENSE](LICENSE).
