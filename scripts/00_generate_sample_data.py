from pathlib import Path
from affective_reading.simulation import write_sample_data

if __name__ == "__main__":
    reading, lexicon = write_sample_data(Path("data/sample"))
    print(reading)
    print(lexicon)
