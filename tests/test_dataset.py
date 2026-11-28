from face_dataset_tools.dataset import ConsentRecord, DatasetManifest

def manifest():
    m = DatasetManifest()
    for i in range(10):
        m.add(ConsentRecord.create("alice" if i < 5 else "bob", f"img{i}.jpg"))
    return m

def test_subject_split_has_no_leakage():
    train, test = manifest().split_by_subject(0.2)
    assert {r.subject_id for r in train}.isdisjoint({r.subject_id for r in test})

def test_checksum_is_stable():
    assert manifest().checksum() == manifest().checksum()
