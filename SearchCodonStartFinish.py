def reading_frame(dna):
    dna = dna.upper()

    if not dna or any(base not in "ACGT" for base in dna):
        raise ValueError("Please use only DNA bases (A,C,G,T)")

    for start in range(len(dna) - 2):
        if dna[start:start + 3] == "ATG":

            for pos in range(start + 3, len(dna) - 2, 3):
                codon = dna[pos:pos + 3]

                if codon in ("TAA", "TAG", "TGA"):
                    return start + 1, pos + 3, dna[start:pos + 3]

    return None


def main():
    choice = input("Press 1. to type your sequence or 2. to upload a text file:").strip()

    if choice == "1":
        sequences = []

        while True:
            dna = input("Enter DNA: ").strip()

            if dna == "":
                break

            sequences.append(dna)

    elif choice == "2":
        filename = input("Filename: ").strip()

        try:
            with open(filename, encoding="utf-8") as file:
                sequences = file.read().split()

        except (OSError, UnicodeError) as error:
            print("Cannot read file:", error)
            return

    else:
        print("Choose 1 or 2.")
        return

    if not sequences:
        print("No DNA provided.")

    for number, dna in enumerate(sequences, 1):
        print("Sequence", number)

        try:
            result = reading_frame(dna)

        except ValueError as error:
            print(error)
            continue

        if result is None:
            print("No reading frame found.")

        else:
            start, end, sequence = result
            print("Start:", start, "End:", end, "Reading Frame:", sequence)


main()
