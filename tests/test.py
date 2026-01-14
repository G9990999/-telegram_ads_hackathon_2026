from utils.generator import generate_synthetic_dataset

def test_synthetic_generator():
    df = generate_synthetic_dataset(n_rows=100)
    assert len(df) == 100
    assert "CPM" in df.columns
    assert "VIEWS" in df.columns
