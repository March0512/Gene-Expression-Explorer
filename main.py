from pathlib import Path

from preprocessing import (
    extract_table,
    extract_metadata,
    write_csv,
    clean_expression,
)


def main():

    input_path = Path(input("Enter path to GEO SOFT file: "))

    output_path_raw = input_path.parent / "expression_raw.csv"
    output_path_clean = input_path.parent / "expression_clean.csv"
    output_path_metadata = input_path.parent / "sample_metadata.csv"

    table = extract_table(input_path)

    if table is not None:
        write_csv(table, output_path_raw)
        clean_expression(output_path_raw, output_path_clean)

    metadata_table = extract_metadata(input_path)

    if metadata_table is not None:
        write_csv(metadata_table, output_path_metadata)


if __name__ == "__main__":
    main()